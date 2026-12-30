"""Patches of a finished game: release.py sw1 1.0 -> dist/sakura-wars-1-en-vX.zip (xdelta + README) and dist/sw1-sha1.md
Every patch is applied again and compared with the build."""
import hashlib, os, subprocess, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ex
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAMES = {'sw1': ('sakura-wars-1', ('s1d1', 's1d2')), 'sw2': ('sakura-wars-2', ('s2d1', 's2d2', 's2d3')), 'sw3': ('sakura-wars-3', ('s3d1', 's3d2', 's3d3')), 'sw4': ('sakura-wars-4', ('s4',)),
         'og': ('struggles-of-ichiro-ogami', ('og1', 'og2')), 'kn': ('sakura-wars-kinematron', ('kn',)), 'on': ('sakura-wars-online', ('ont', 'onp'))}


def tracks(gdi):
    return {l.split()[0]: os.path.join(os.path.dirname(gdi), l.split()[4]) for l in open(gdi).read().splitlines()[1:] if l.strip()}


def sha(p):
    return hashlib.file_digest(open(p, 'rb'), 'sha1').hexdigest()


game, ver = sys.argv[1:3]; name, discs = GAMES[game]
out = ROOT + '/dist'; os.makedirs(out, exist_ok=True); z = '%s/%s-en-v%s.zip' % (out, name, ver); f = zipfile.ZipFile(z, 'w', zipfile.ZIP_STORED); table = ['| disc | track | Japanese SHA-1 | patched SHA-1 |', '|---|---|---|---|']
for n, k in enumerate(discs, 1):
    a, b = tracks(ex.disc(k)), tracks('%s/build/%s/%s/disc.gdi' % (ROOT, game, k))
    assert a.keys() == b.keys()
    for t in a:
        ha, hb = sha(a[t]), sha(b[t])
        if ha == hb:
            continue
        os.makedirs('%s/tmp-%s' % (out, game), exist_ok=True); x = '%s/tmp-%s/disc%d-track%02d.xdelta' % (out, game, n, int(t))          # own folder: several games at the same time
        subprocess.check_call(['xdelta3', '-e', '-9', '-S', 'lzma', '-f', '-A', '-s', a[t], b[t], x])      # -A: no local file names inside
        q = subprocess.Popen(['xdelta3', '-d', '-c', '-s', a[t], x], stdout=subprocess.PIPE); h = hashlib.sha1()             # not written: the disk is small
        while c := q.stdout.read(1 << 22): h.update(c)
        assert q.wait() == 0 and h.hexdigest() == hb, x
        f.write(x, os.path.basename(x)); os.remove(x); table.append('| %d | %s | `%s` | `%s` |' % (n, os.path.basename(a[t]), ha, hb)); print(k, t, 'patched')
open('%s/%s-sha1.md' % (out, game), 'w').write('\n'.join(table) + '\n')
f.write('%s/docs/release/%s.txt' % (ROOT, game), 'README.txt'); f.close(); os.rmdir('%s/tmp-%s' % (out, game))
print(z, os.path.getsize(z) >> 20, 'MB')
