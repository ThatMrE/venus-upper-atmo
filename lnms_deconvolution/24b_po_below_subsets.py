"""Altitude-subset bounds for script 24 (toy-calibrated). Usage: python3 -I 24b_po_below_subsets.py gas_samples.csv calibration_fits.csv outdir 24_po_below.py"""
import sys
src = open(sys.argv[4]).read().split('rng = np.random.default_rng(3)')[0]; sys.argv = sys.argv[:4]; g = {}; exec(src, g)
import numpy as np
from scipy.stats import chi2
S = g['S']
def q(sc, k): return 2 * max(sum(g['fitA'](s, k)[0] - g['nll1'](s) for s in sc), 0)
rng = np.random.default_rng(5)
def toys(sc, k, q0, n=2000):
    A = [g['fitA'](s, k)[1] for s in sc]; c = 0
    for _ in range(n):
        sim = [{**s, 'nP': rng.poisson(s['bP'] + a * s['rP']), 'n47': rng.poisson(s['b47'] + k * a * s['rPO'] + max(s['n47'] - s['b47'] - k * a * s['rPO'], 0))} for s, a in zip(sc, A)]
        c += q(sim, k) >= q0
    return (c + 1) / (n + 1)
for lab, alts in [('23.0 to 19.1 km (first 3 scans)', (19, 24)), ('12.2 to 6.2 km (22 eV reference scans)', (6, 12.5)), ('4.5 to 0.9 km', (0, 5))]:
    sc = [s for s in S if alts[0] <= s['alt'] <= alts[1]]
    line = []
    for k in [1, 2, 3, 4, 6, 8, 10, 12]:
        qq = q(sc, k); line.append('%g: %.3g' % (k, toys(sc, k, qq) if qq > 0.5 else 0.5))
    print('%-40s PO+/P+ -> toy p  %s' % (lab, '; '.join(line)))
sc = S
for k in [8, 9, 10]:
    qq = q(sc, k); print('all 20 scans k %g: toys (2000) %.3g' % (k, toys(sc, k, qq)))
