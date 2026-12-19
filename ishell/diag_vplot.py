import sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
M = np.load(sys.argv[1], allow_pickle=True); out = sys.argv[2]; n = len(M)
sel = [int(i) for i in sys.argv[3].split(',')] if len(sys.argv) > 3 else list(range(0, n, max(1, n // 6)))[:6]
f, ax = plt.subplots(len(sel), 1, figsize=(14, 2.6 * len(sel)))
for a, i in zip(np.atleast_1d(ax), sel):
    x, d, m, mm = [np.asarray(v, float) for v in M[i]]; mm = mm.astype(bool); s = np.nanmedian(m)
    a.plot(x, d / s, 'b', lw=.6); a.plot(x, m / s, 'r', lw=.6); a.plot(x[~mm], d[~mm] / s, 'c.', ms=1)
    a.plot(x, (d - m) / s - 0.3, 'k', lw=.5); a.set_title('index %d' % i, fontsize=8)
plt.tight_layout(); plt.savefig(out, dpi=80)
