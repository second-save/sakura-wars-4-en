"""Sofdec (.SFD = MPEG-1 program stream, 2048-byte packs) video patching without remuxing.

Only the GOPs whose frames change are re-encoded. Every new picture takes the exact place of the one it replaces (zeros fill the rest) and keeps its
type, number and buffer delay; GOP headers and timestamps are not touched. The game's player needs all of that: with new GOPs that only had
the right total size (v1.0: time codes at 0, missing timestamps, other picture types), films ran at double speed, then froze.

  patch(src, dst, edit)   edit(n, frame HxWx3 uint8 array) -> new array, or None when frame n is unchanged
"""
import ctypes, os, re, subprocess
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); _C = None
W, H, TICK, FPS = 480, 336, 3000, 30   # set per movie by info(); TICK = one frame in 90 kHz units


def video_slots(d):
    """[(payload_off, payload_len, ts_off, ts_len)] of every video PES packet (MPEG-1 packet header)."""
    out, i = [], 0
    while i < len(d) - 6:
        if d[i:i + 3] != b'\0\0\1':
            i += 1; continue
        sid = d[i + 3]
        if sid == 0xba:
            i += 12; continue
        if sid < 0xbb:
            i += 1; continue
        ln = int.from_bytes(d[i + 4:i + 6], 'big')
        if sid == 0xe0:
            p = i + 6
            while d[p] == 0xff:
                p += 1
            if d[p] & 0xc0 == 0x40:
                p += 2
            tl = 5 if d[p] & 0xf0 == 0x20 else 10 if d[p] & 0xf0 == 0x30 else 1
            out.append((p + tl, i + 6 + ln - p - tl, p, tl))
        i += 6 + ln
    return out


def info(d):
    """(width, height, frames per second) from the first sequence header; also sets the module's values"""
    global W, H, TICK, FPS
    d, i = next(d[o:o + n] for o, n, _, _ in video_slots(d) if n > 8), 0      # the audio may contain header look-alikes
    assert d[:4] == b'\0\0\1\xb3'
    W, H = d[i + 4] << 4 | d[i + 5] >> 4, (d[i + 5] & 15) << 8 | d[i + 6]
    FPS = {1: 24000 / 1001, 2: 24, 3: 25, 4: 30000 / 1001, 5: 30}[d[i + 7] & 15]; TICK = 90000 / FPS
    return W, H, FPS


def gops(es):
    """[(byte_start, byte_end, first_display_index, n_pictures)] and the picture list [(pos, display_index)]."""
    marks = [(m.start(), es[m.start() + 3]) for m in re.finditer(rb'\x00\x00\x01[\x00\xb3\xb8]', es)]
    starts, pics, cur = [], [], None
    for k, (pos, code) in enumerate(marks):
        if code == 0xb3 or (code == 0xb8 and not (k and marks[k - 1][1] == 0xb3)):
            cur = [pos, 0, len(pics)]                 # start, n pictures, pictures coded before this GOP
            starts.append(cur)
        elif code == 0:
            # every earlier GOP displays first (an open GOP's leading Bs follow the previous GOP's last P)
            pics.append((pos, cur[2] + (es[pos + 4] << 2 | es[pos + 5] >> 6)))
            cur[1] += 1
    out = []
    for k, (pos, n, cum) in enumerate(starts):
        out.append((pos, starts[k + 1][0] if k + 1 < len(starts) else len(es), cum, n))
    return out, pics


def frames(path):
    # passthrough: one output frame per coded picture, whatever the timestamps say
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.wait()


def matrices(hdr):
    """(intra, non_intra) quantiser matrices loaded by a sequence header (None = default), in bitstream order."""
    bits = ''.join(format(x, '08b') for x in hdr[11:11 + 130])
    pos, out = 6, []
    for _ in range(2):
        if bits[pos] == '1':
            out.append([int(bits[pos + 1 + 8 * k:pos + 9 + 8 * k], 2) for k in range(64)])
            pos += 513
        else:
            out.append(None)
            pos += 1
    return out


# natural position of the k-th zigzag coefficient
ZZ = sorted(range(64), key=lambda i: (i // 8 + i % 8, (i // 8 if (i // 8 + i % 8) % 2 else i % 8)))


def lib():
    global _C
    if _C is None:
        so = ROOT + '/work/mpgenc.so'; src = ROOT + '/tools/mpgenc.c'
        if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(src):
            L = ['libavcodec', 'libavutil', 'libswscale']; t = '%s.%d' % (so, os.getpid())       # several films are made at the same time
            subprocess.check_call(['cc', '-O2', '-shared', '-fPIC', '-o', t, src] + subprocess.check_output(['pkg-config', '--cflags', '--libs'] + L, text=True).split()); os.replace(t, so)
        _C = ctypes.CDLL(so)
    return _C


def encode(yuv, types, q, mats):
    """pictures in display order -> [bytes of each picture from its start code on], in coded order"""
    run = [0]
    for x in types: run.append(run[-1] + 1 if x == 3 else 0)
    if max(run) > 16:                                     # libavcodec's limit; B pictures don't need each other: every second one at a time, with the same anchors
        F = W * H * 3 // 2; o = {}
        for half in 0, 1:
            at = [i for i, x in enumerate(types) if x != 3 or run[i + 1] % 2 == half]; code = sorted(at, key=lambda i: (next((j for j in range(i, len(types)) if types[j] != 3), i), types[i] == 3, i))
            o.update(zip(code, encode(b''.join(yuv[i * F:i * F + F] for i in at), [types[i] for i in at], [q[i] for i in at], mats)))
        return [o[i] for i in sorted(o, key=lambda i: (next((j for j in range(i, len(types)) if types[j] != 3), i), types[i] == 3, i))]
    n = len(types); cap = 1 << 23; out = ctypes.create_string_buffer(cap); size = (ctypes.c_int * n)()
    m = [(ctypes.c_uint16 * 64)(*(x[ZZ.index(i)] for i in range(64))) if x else None for x in mats]      # streams store zigzag order, the encoder takes rows
    r = lib().enc(W, H, n, yuv, bytes(types), (ctypes.c_int * n)(*q), m[0], m[1], out, cap, size); assert r > 0, r
    d, o, a = out.raw[:r], [], 0
    for s in size: o.append(d[d.index(b'\0\0\1\0', a):a + s]); a += s
    return o


def fit(chunk, plain, before, old, mats):
    """Pictures of one GOP, each no bigger than the one it replaces and with its type, number and place in the order.
    chunk: new pictures in display order; plain: the original ones; before: the last anchor of the GOP before, or None; old: the original's bytes of each picture, in coded order"""
    ref = [o[4] << 2 | o[5] >> 6 for o in old]; kind = [o[5] >> 3 & 7 for o in old]; n = len(old); lead = kind[ref.index(0)] == 3
    # a few bytes = "same as the picture before" (or, for a B, one of its neighbours): kept as it is, so it repeats the new picture
    same = [len(o.rstrip(b'\0')) < 200 and kind[k] != 1 for k, o in enumerate(old)]
    flat = [plain[r].reshape(-1, 3).std(0).max() < 4 for r in ref]; flash = [False] * n
    part = [0. if s else 1. for s in same]                # share of the change shown; less when a picture is too big even with the coarsest quantiser
    low = [2] * n; q = [31 if s else 6 for s in same]; best = buf = None; found = 0
    for turn in range(120):
        if buf is None:
            ctx = lead or kind[0] == 2; fr = [before] * ctx; anchor = before; types = [1] * ctx + [kind[ref.index(k)] for k in range(n)]
            for i, c in enumerate(chunk):
                k = ref.index(i); a = part[k]; f = plain[i] if flash[k] else c
                if a < 1 and not flash[k]: f = (anchor + a * (c.astype(np.float32) - anchor)).astype(np.uint8)
                if kind[k] != 3: anchor = f
                fr.append(f)
            raw = b''.join(f.tobytes() for f in fr); buf = ctypes.create_string_buffer(len(raw) // 2); assert lib().yuv(W, H, len(fr), raw, buf) == 0
        new = encode(buf, types, [2] * ctx + [q[ref.index(k)] for k in range(n)], mats)[ctx:]
        big = [k for k in range(n) if len(new[k]) > len(old[k]) and not same[k]]; stuck = [k for k in big if q[k] == 31]
        if not big: found += 1; best = min(best or (sum(q), new), (sum(q), new), key=lambda b: b[0])
        if found > 3: break
        assert all(part[k] > 0 for k in stuck), 'pictures %s do not fit: %s > %s' % (stuck, [len(new[k]) for k in stuck], [len(old[k]) for k in stuck])
        for k in stuck:
            buf = best = None; found = 0
            if flat[k]: flash[k] = same[k] = True; q[k] = 31                                 # one-coloured flash without room for letters: the original's own bytes
            elif kind[k] == 1 and before is not None: kind[k] = 2; low[k] = q[k] = 2          # blank full picture without room for letters: predicted from the one before instead
            else: part[k] = max(0, part[k] - .25)
        for k in set(big) - set(stuck): low[k] = min(31, q[k] + 1)
        q = [31 if same[k] else min(31, max(low[k], round(q[k] * (len(new[k]) / len(old[k])) ** .9 + .3))) for k in range(n)]
    assert best, 'no quantisers found'; new = best[1]
    out = []
    for k in range(n):
        if same[k]: out.append(old[k]); continue
        b = bytearray(new[k]); assert b[5] >> 3 & 7 == kind[k] and len(b) <= len(old[k]), (k, kind)
        b[4:8] = old[k][4:5] + bytes([old[k][5] & 0xc7 | kind[k] << 3, old[k][6]]) + bytes([old[k][7] & 0xf8 | b[7] & 7]); out.append(bytes(b).ljust(len(old[k]), b'\0'))      # number and buffer delay of the original
    return b''.join(out), [(k, a) for k, a in enumerate(part) if a < 1 and not same[k] or flash[k]], [k for k in range(n) if kind[k] != old[k][5] >> 3 & 7]


def patch(src, dst, edit):
    d = bytearray(open(src, 'rb').read()); info(d)
    slots = video_slots(d)
    es = bytearray(b''.join(d[o:o + n] for o, n, _, _ in slots)); orig = bytes(es)
    gl, pics = gops(orig); assert orig[:4] == b'\0\0\1\xb3'; mats = matrices(orig[:160])
    ppos = [p for p, _ in pics]; end = orig.rfind(b'\0\0\1\xb7'); done = c0 = 0; src_frames = frames(src); last = None; leans = False; less = []; ip = []
    for ga, gb, first_disp, cnt in gl:
        chunk, plain, changed = [], [], False
        for k in range(cnt):
            fr = next(src_frames, None)
            if fr is None: break
            new = edit(first_disp + k, fr); changed |= new is not None; chunk.append(fr if new is None else new); plain.append(fr)
        if len(chunk) < cnt: break
        at = ppos[c0:c0 + cnt] + [end if ga < end < gb else gb]; c0 += cnt; old = [orig[a:b] for a, b in zip(at, at[1:])]
        kind = {o[4] << 2 | o[5] >> 6: o[5] >> 3 & 7 for o in old}; assert sorted(kind) == list(range(cnt))
        if changed or leans and kind[0] == 3:              # the first B pictures lean on the GOP before
            es[at[0]:at[-1]], soft, pred = fit(chunk, plain, last, old, mats); done += 1; ip += [c0 - cnt + k for k in pred]; less += [(c0 - cnt + k, a) for k, a in soft]
        last, leans = chunk[max(k for k in kind if kind[k] != 3)], changed
    a = 0
    for o, n, _, _ in slots: d[o:o + n] = es[a:a + n]; a += n
    def head(e):                                                  # place, code and content of every header; the type of a picture is left out (see fit)
        for m in re.finditer(rb'\x00\x00\x01[\x00\xb3\xb7\xb8]', e):
            h = bytearray(e[m.start() + 3:m.start() + 8])
            if h[0] == 0: h[2] &= 0xc7; h[4] &= 0xf8
            yield m.start(), bytes(h)
    assert len(es) == len(orig) and list(head(es)) == list(head(orig))       # the player must not see any difference but the pictures
    open(dst, 'wb').write(d)
    print('re-encoded %d of %d GOPs -> %s; pictures with part of the change: %d %s, full ones made predicted: %d %s' % (done, len(gl), dst, len(less), less, len(ip), ip), flush=True)
