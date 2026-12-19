"""Amendment 17, step 1: trace iSHELL echelle orders on the flat and save edge polynomials.
Usage: python3 -I 01_trace_orders.py <out.npz> <flat1.fits> [flat2.fits ...]"""
import sys, numpy as np
from astropy.io import fits
out, flats = sys.argv[1], sys.argv[2:]
F = np.median([fits.getdata(f).astype(float) / fits.getheader(f).get('DIVISOR', 1) for f in flats], axis=0)
ny, nx = F.shape
xs = np.arange(64, nx - 64, 32)
edges = []          # list per column of (bottom, top) pairs
for x in xs:
    p = np.median(F[:, x - 8:x + 8], axis=1)
    p = np.convolve(p, np.ones(3) / 3, mode='same')
    lev = 0.5 * np.maximum.accumulate(p)  # placeholder, replaced below
    # local normalisation with a running max over 60 px
    from scipy.ndimage import maximum_filter1d
    m = maximum_filter1d(p, 61); lev = 0.5 * m
    on = p > lev
    on &= m > 0.05 * np.nanmax(m)
    d = np.diff(on.astype(int))
    b = np.where(d == 1)[0] + 0.5; t = np.where(d == -1)[0] + 0.5
    pairs = [(bb, t[t > bb][0]) for bb in b if np.any(t > bb)]
    pairs = [q for q in pairs if 15 < q[1] - q[0] < 80]
    edges.append(pairs)
# link orders across columns starting from the central column
ic = len(xs) // 2
ref = edges[ic]
orders = []
for (b0, t0) in ref:
    pts = {ic: (b0, t0)}
    for direction in (1, -1):
        cb, ct = b0, t0; i = ic + direction
        while 0 <= i < len(xs):
            cand = [q for q in edges[i] if abs(q[0] - cb) < 6 and abs(q[1] - ct) < 6]
            if cand:
                cb, ct = cand[0]; pts[i] = (cb, ct)
            i += direction
    ii = np.array(sorted(pts)); X = xs[ii]; B = np.array([pts[i][0] for i in ii]); T = np.array([pts[i][1] for i in ii])
    if len(X) < 0.6 * len(xs): continue
    cb = np.polyfit(X, B, 3); ct = np.polyfit(X, T, 3)
    orders.append(dict(cb=cb, ct=ct, n=len(X), rmsb=float(np.std(B - np.polyval(cb, X))), rmst=float(np.std(T - np.polyval(ct, X)))))
orders.sort(key=lambda o: np.polyval(o['cb'], nx / 2))
np.savez(out, cb=np.array([o['cb'] for o in orders]), ct=np.array([o['ct'] for o in orders]), flat=F)
for k, o in enumerate(orders):
    print(k, 'y_mid %.1f..%.1f' % (np.polyval(o['cb'], nx / 2), np.polyval(o['ct'], nx / 2)), 'n', o['n'], 'rms %.2f %.2f' % (o['rmsb'], o['rmst']))
