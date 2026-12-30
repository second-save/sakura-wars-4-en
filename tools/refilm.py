"""Released disc with its films made again, nothing else touched: refilm.py KEY VERSION [KEY VERSION ..] -> build/GAME/KEY/disc.gdi
(patch of dist/*-vVERSION.zip on the Japanese disc, compared with dist/GAME-sha1.md; then every film the release had changed, made by its game's Edit)
VERSION - = go on with the disc in build/; ONLY=regex: only these films; JOBS=processes"""
import concurrent.futures, glob, hashlib, os, re, shlex, subprocess, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ex, sfd
from gdi import Gdi
ROOT = ex.ROOT
ZIP = {'sw1': 'sakura-wars-1', 'sw2': 'sakura-wars-2', 'sw3': 'sakura-wars-3', 'sw4': 'sakura-wars-4', 'og': 'struggles-of-ichiro-ogami'}


def released(key, ver):
    g = 'og' if key[:2] == 'og' else 'sw' + key[1]
    if ver == '-': return g, Gdi(ex.disc(key)), Gdi('%s/build/%s/%s/disc.gdi' % (ROOT, g, key))
    n = int(re.search(r'(?:d|og)(\d)$', key)[1]) if key != 's4' else 1
    src = ex.disc(key); o = '%s/build/%s/%s' % (ROOT, g, key); os.makedirs(o, exist_ok=True); L = open(src).read().splitlines(); new = L[:1]
    for l in filter(str.strip, L[1:]):
        p = shlex.split(l); a = os.path.join(os.path.dirname(src), p[4]); t = 'track%02d%s' % (int(p[0]), os.path.splitext(a)[1]); x = 'disc%d-track%02d.xdelta' % (n, int(p[0]))
        with zipfile.ZipFile('%s/dist/%s-en-v%s.zip' % (ROOT, ZIP[g], ver)) as z:
            if x in z.namelist():
                z.extract(x, o); subprocess.check_call(['xdelta3', '-d', '-f', '-s', a, o + '/' + x, o + '/' + t]); os.remove(o + '/' + x)
                assert hashlib.file_digest(open(o + '/' + t, 'rb'), 'sha1').hexdigest() in ''.join(open(f).read() for f in glob.glob('%s/dist/**/%s-sha1.md' % (ROOT, g), recursive=True)), t
            else: subprocess.check_call(['cp', '-c', a, o + '/' + t])
        new.append(' '.join(p[:4] + [t] + p[5:]))
    open(o + '/disc.gdi', 'w').write('\n'.join(new) + '\n'); return g, Gdi(src), Gdi(o + '/disc.gdi')


def film(g, name, raw):
    t = '%s/work/refilm-%s-%s-%d' % (ROOT, g, name, os.getpid()); open(t + '.in', 'wb').write(raw)
    if g == 'sw1': import sw1_movie as m; e = m.Edit(int(name[-3:]), t + '.in')
    elif g == 'sw2': import sw2_movie as m; e = m.Edit(int(name[-2:]), t + '.in')
    elif g == 'og': import og_movie as m; e = m.Edit(name, t + '.in')
    else: import sw3_movie as m; e = m.Edit(('S4_' if g == 'sw4' else '') + name, t + '.in')
    sfd.patch(t + '.in', t, e); b = open(t, 'rb').read(); os.remove(t); os.remove(t + '.in'); return b


if __name__ == '__main__':
    with concurrent.futures.ProcessPoolExecutor(int(os.environ.get("JOBS", 9))) as X:
        for (g, J, E), key in [(r.result(), k) for r, k in [(X.submit(released, k, v), k) for k, v in zip(sys.argv[1::2], sys.argv[2::2])]]:
            jobs = {}; same = 0
            for f in E.files:
                if f.endswith('.SFD') and f in J.files and re.search(os.environ.get('ONLY', ''), f):
                    raw = J.read(f)
                    if raw == E.read(f): same += 1
                    else: jobs[X.submit(film, g, os.path.basename(f)[:-4], raw)] = f
            for r in concurrent.futures.as_completed(jobs):
                b = r.result(); assert len(b) == E.files[jobs[r]][1]; E.write_at(E.files[jobs[r]][0], b)
            print(key, len(jobs), 'films made again,', same, 'as on the Japanese disc', flush=True)
