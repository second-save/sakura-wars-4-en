"""Put back the game files the tools read from work/ (deleted to save space): restore.py [OUTDIR=work]. List: tools/data/extracted.txt, 'dir/path' per line;
a path pfs/ARCHIVE/MEMBER is a member of ARCHIVE.PFS on that disc."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ex, pfs
from gdi import Gdi

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else ex.ROOT + '/work'; G = {}; A = {}
    for l in open(ex.ROOT + '/tools/data/extracted.txt').read().split('\n')[:-1]:
        d, n = l.split('/', 1); g = G[d] = G.get(d) or Gdi(ex.disc('s4' if d == 's4d1' else d))
        if n.startswith('pfs/'):
            _, a, m = n.split('/')
            if (d, a) not in A: A[d, a] = pfs.members(g.read(next(f for f in g.files if f.endswith('/' + a + '.PFS') or f == a + '.PFS')))
            b = A[d, a][m]
        else: b = g.read(n)
        p = '%s/%s/%s' % (out, d, n); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(b)
