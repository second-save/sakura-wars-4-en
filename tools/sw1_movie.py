"""English for the Sakura 1 movies (.SFD): subtitles from text/sw1/movies.tsv, redrawn preview headings, title cards, "1917, Russia", plane sign.
  sw1_movie.py NNN SRC.SFD DST.SFD          write the English movie
  sw1_movie.py NNN SRC.SFD --preview OUT.png SEC..   sheet of edited frames instead
Preview cards: the picture behind the letters is blurred, so letters are found by detail, filled in from around, and the change
(English card - Japanese card) is added in proportion to how visible the card is, which also covers the dissolves.
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sfd
from sw1_gfx import inpaint, F

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SERIF = F + 'DMSerifDisplay-Regular.ttf'
TITLES = {23: ('Episode 2', 'The Enemy Is the', 'Black Nest Society'), 24: ('Episode 3', 'Am I Unfit', 'to Be Captain!?'),
          25: ('Episode 4', 'Runaway! Runaway!', 'Great Runaway!'), 26: ('Episode 5', 'Bloom, with a', "Maiden's Pride!"),
          27: ('Episode 6', 'The Imperial Capital', 'Collapses!?'), 28: ('Episode 7', 'Decisive Battle:', 'With All Our Lives!'),
          29: ('Episode 8', 'Peaceful Days', 'Are for Dating!'), 116: ('Episode 9', 'The Ultimate Weapon', 'Revealed'),
          117: ('Episode 10', 'The Last Judgment')}
# letter colour (left, right), outline colour
INK = {23: ((8, 8, 8), (8, 8, 8), (250, 250, 250)), 24: ((60, 55, 95), (30, 30, 50), (250, 250, 250)), 25: ((168, 160, 20), (168, 160, 20), (255, 255, 250)),
       26: ((70, 30, 170), (150, 10, 20), (255, 255, 255)), 27: ((150, 10, 10), (150, 10, 10), (250, 250, 250)), 28: ((255, 255, 255), (255, 255, 255), (40, 140, 250)),
       29: ((250, 100, 180), (250, 100, 180), (255, 255, 255)), 116: ((8, 8, 8), (8, 8, 8), (250, 250, 250)), 117: ((8, 8, 8), (8, 8, 8), (250, 250, 250))}


def subs(num):
    out = []
    for l in open(os.path.join(ROOT, 'text/sw1/movies.tsv'), encoding='utf-8'):
        if l[0] != '#' and int(l.split('\t')[0]) == num:
            _, a, b, t = l.rstrip('\n').split('\t'); out.append((float(a), float(b), t))
    return out


def wide(w, h):
    """Screen width of the picture at its own height: the game shows 384x288 films in a 576x288 box, the 256x240 ones full screen"""
    return 576 if w == 384 else h * 4 // 3


def layer(lines, f, y, step, stroke, w, h):
    """4x drawn lines, centred, in screen proportions -> (ink, ink+outline) maps 0..1 of the film's size"""
    W = wide(w, h); m, o = Image.new('L', (W * 4, h * 4)), Image.new('L', (W * 4, h * 4))
    for k, l in enumerate(lines):
        x = (W * 4 - f.getlength(l)) / 2
        assert x > 20, l
        ImageDraw.Draw(m).text((x, (y + k * step) * 4), l, 255, font=f, anchor='ls')
        ImageDraw.Draw(o).text((x, (y + k * step) * 4), l, 255, font=f, anchor='ls', stroke_width=round(stroke * 4))
    return [np.asarray(i.resize((w, h), Image.LANCZOS), np.float32)[..., None] / 255 for i in (m, o)]


def draw(fr, L, ink, edge):
    m, o = L
    return fr * (1 - o) + (np.asarray(edge, np.float32) * (1 - m) + np.asarray(ink, np.float32) * m) * o


def blur(a, r):
    return np.stack([np.asarray(Image.fromarray(a[..., c].astype(np.float32)).filter(ImageFilter.BoxBlur(r))) for c in range(3)], -1) if 0 else \
        np.asarray(Image.fromarray(a.clip(0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(r)), np.float32)


def card(fr, num):
    """Japanese title card -> English one"""
    h, w = fr.shape[:2]
    d = np.abs(fr.astype(np.float32) - blur(fr, 9)).max(-1); d[:34] = 0; d[252:] = 0
    m = Image.fromarray(((d > 22) * 255).astype('uint8')).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MaxFilter(5))
    if num == 28:
        m = Image.new('L', (w, h)); m.paste(255, (0, 40, w, 200))
    im = Image.fromarray(fr).convert('RGBA'); hole = np.asarray(m) > 0
    im = fill(np.asarray(im.convert('RGB')), hole)
    ep, *t = TITLES[num]
    a, b, edge = INK[num]
    ink = np.linspace(a, b, w)[None]
    big = next(ImageFont.truetype(SERIF, z) for z in range(54 * 4, 40, -2) if max(ImageFont.truetype(SERIF, z).getlength(x) for x in t) < (wide(w, h) - 28) * 4)
    out = draw(im, layer([ep], ImageFont.truetype(SERIF, 34 * 4), 82, 0, 2, w, h), ink, edge)
    return draw(out, layer(t, big, 136 if len(t) > 1 else 158, 54, 2.4, w, h), ink, edge)


def fill(a, hole):
    """Fill the hole from its surroundings, coarse to fine (background there is blurred)"""
    a = a.astype(np.float32); know = (~hole).astype(np.float32); out = a * know[..., None]
    lv = [(out, know)]
    while min(lv[-1][1].shape) > 2:
        o, k = lv[-1]; h, w = k.shape[0] // 2 * 2, k.shape[1] // 2 * 2
        s = lambda x: x[:h:2, :w:2] + x[1:h:2, :w:2] + x[:h:2, 1:w:2] + x[1:h:2, 1:w:2]
        K = s(k); O = s(o); n = np.minimum(K, 1); lv.append((O * (n / np.maximum(K, 1e-6))[..., None], n))
    cur = lv[-1][0] / np.maximum(lv[-1][1], 1e-6)[..., None]
    for o, k in lv[-2::-1]:
        up = np.stack([np.asarray(Image.fromarray(cur[..., c]).resize(k.shape[::-1], Image.BILINEAR)) for c in range(3)], -1)
        cur = o + up * (1 - k)[..., None]
    f = np.where(hole[..., None], blur(cur, 4), a)
    return f


class Edit:
    def __init__(s, num, src):
        s.num, s.t0 = num, 0
        s.w, s.h, s.fps = sfd.info(open(src, 'rb').read())
        z = 23 if s.w > 300 else 15; SUB = ImageFont.truetype(F + 'MPLUSRounded1c-Medium.ttf', z * 4)
        s.white = 146 if num == 120 else 250        # 120 is 130 prepared for blending: white is mid grey there
        s.subs = [(round(a * s.fps), round(b * s.fps), layer(t.split('|'), SUB, s.h - 11 - (z + 3) * t.count('|'), z + 3, 2, s.w, s.h)) for a, b, t in subs(num)]
        s.card = s.head = None
        if num in TITLES:
            n0 = round(17.2 * s.fps)
            fr = []
            for n, f in enumerate(sfd.frames(src)):
                if n == round(1.8 * s.fps):
                    s.head = f.astype(np.float32)
                if n0 <= n < n0 + 8:
                    fr.append(f.astype(np.float32))
                if n > n0 + 8:
                    break
            jp = np.mean(fr, 0); s.card = (jp, card(jp.astype('uint8'), num) - jp)
            hp = lambda a: a - blur(a, 6)
            s.hp, s.hj = hp, hp(jp); s.top = slice(38, 200)
            f = ImageFont.truetype(SERIF, 178 * 4); s.en = np.zeros((4, s.h, s.w), np.float32)
            for k, c in enumerate(('NE', 'XT', 'TI', 'ME')):        # the four characters appear one after the other
                l, t, r, b = f.getbbox(c); g = Image.new('L', (r - l + 8, b - t + 8)); ImageDraw.Draw(g).text((4 - l, 4 - t), c, 255, font=f)
                x, y = k % 2 * s.w // 2, k // 2 * s.h // 2
                s.en[k, y + 6:y + s.h // 2 - 6, x + 5:x + s.w // 2 - 5] = np.asarray(g.resize((s.w // 2 - 10, s.h // 2 - 12), Image.LANCZOS)) / 255
            M = s.head.max(-1) > 128; q = np.linspace(0, s.w, 5).astype(int)
            s.jq = [(M & (np.arange(s.w)[None] >= q[k]) & (np.arange(s.w)[None] < q[k + 1])) for k in range(4)]
            s.off = ~np.asarray(Image.fromarray((M * 255).astype('uint8')).filter(ImageFilter.MaxFilter(9))).astype(bool)
            s.core = [np.asarray(Image.fromarray((j * 255).astype('uint8')).filter(ImageFilter.MinFilter(3))) > 0 for j in s.jq]

    def heading(s, fr):
        bg = np.median(fr[s.off], 0)
        if np.abs(fr[s.off] - bg).mean() > 6:       # the film has started
            return None
        out = np.broadcast_to(bg, fr.shape).copy()
        for k in range(4):
            ink = np.median(fr[s.core[k]], 0)
            out = out * (1 - s.en[k][..., None]) + ink * s.en[k][..., None]
        return out

    def __call__(s, n, fr):
        new, f = None, None
        if s.card and n < 3 * s.fps:                  # the card stays 2.9 s; heading() sees when the film starts
            new = s.heading(fr.astype(np.float32))
        elif s.card and 14.5 * s.fps < n < 21.5 * s.fps:
            f = fr.astype(np.float32); a = float((s.hp(f)[s.top] * s.hj[s.top]).sum() / (s.hj[s.top] ** 2).sum())
            col = np.abs(f - s.card[0])[30:220].mean((0, 2)) < 7         # shutters close over the card: only its open columns change
            if n > 18 * s.fps and col.any():
                new = f + s.card[1] * np.asarray(Image.fromarray((col * 255).astype('uint8')[None]).filter(ImageFilter.MaxFilter(3)))[0][None, :, None] / 255
            elif n < 18 * s.fps and a > .06:
                new = f + s.card[1] * min(a, 1)
        elif s.num == 10 and n < 4 * s.fps:
            y = slice(s.h * 195 // 288, s.h * 266 // 288); g = fr[y]
            if (g.min(-1) > 200).mean() > .08 and np.median(fr) < 30:                       # caption on falling snow: snow from higher up covers it
                new = fr.astype(np.float32); new[y] = new[y.start - 100:y.stop - 100]
                new = draw(new, layer(['1917, Russia'], ImageFont.truetype(SERIF, 60 * 4), 248, 0, 0, s.w, s.h), (240, 240, 240), (0, 0, 0))
        elif s.num == 113 and 3 * s.fps < n < 7 * s.fps:
            new = s.sign(fr)
        for a, b, L in s.subs:
            if a <= n < b and not (s.card and new is not None and n < 3 * s.fps):
                new = draw(fr.astype(np.float32) if new is None else new, L, (s.white,) * 3, (10, 10, 10))
        return None if new is None else new.clip(0, 255).astype(np.uint8)

    def sign(s, fr):
        new = fr.astype(np.float32); red, wood = new[140:160, 30:55].mean((0, 1)), np.median(new[60:180, 90:300], (0, 1))
        if not (red[0] > 130 and red[0] > red[1] + 40 and wood.min() > 120):
            return None
        for x0, y0, x1, y1 in ((132, 54, 262, 106), (80, 110, 315, 192)):
            c = new[y0:y1, x0:x1]
            d = np.asarray(Image.fromarray(((c[..., 0] < wood[0] - 45) * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5))) > 0
            new[y0:y1, x0:x1] = fill(c, d)
        if getattr(s, 'sl', None) is None:
            a = layer(["Kohran's Plane"], ImageFont.truetype(SERIF, 38 * 4), 97, 0, 0, s.w, s.h); b = layer(['Tokyo \u2013 Beijing'], ImageFont.truetype(SERIF, 46 * 4), 156, 0, 0, s.w, s.h)
            s.sl = [np.maximum(p, q) for p, q in zip(a, b)]
        return draw(new, s.sl, (95, 45, 15), (95, 45, 15))


if __name__ == '__main__':
    num, src, dst = int(sys.argv[1]), sys.argv[2], sys.argv[3]
    e = Edit(num, src)
    if dst != '--preview':
        sfd.patch(src, dst, e)
    else:
        want = {round(float(x) * e.fps) for x in sys.argv[5:]}; I = []
        for n, f in enumerate(sfd.frames(src)):
            if n in want:
                r = e(n, f); I.append(f if r is None else r)
        c = min(4, len(I)); sh = Image.new('RGB', (c * e.w, -(-len(I) // c) * e.h))
        for k, i in enumerate(I):
            sh.paste(Image.fromarray(i), (k % c * e.w, k // c * e.h))
        sh.save(sys.argv[4])
