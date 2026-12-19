"""Amendment 17, step 5h: final line-based wavelength solution. Star absorption line centroids (FWHM 4-40 px)
are predicted with the 05g model and matched to the nearest template minimum (05f template, prominence >= 0.05)
within TOL; the global model nu = m*(g0+g1 x+g2 x^2+g3 x^3) + a0 + a1 k (m = 207+k, x = pix-1024) is refit with
3-sigma clipping; matching and fitting are iterated with TOL shrinking 0.10 -> 0.03 cm-1.
Usage: python3 -I 05h_wavecal_lines_final.py <template_T.npy> <star spec.npz> <05g json> <out.json>"""
import sys, json, numpy as np
from scipy.signal import find_peaks
from scipy.ndimage import maximum_filter1d, uniform_filter1d
tf, spf, gf, out = sys.argv[1:5]
grid = np.arange(3800, 5400, 0.005); T = np.load(tf)
tm, tp = find_peaks(-T, prominence=0.05); tnu = grid[tm]; tdep = tp['prominences']
spec = np.load(spf)['spec']; nord = len(spec); p = np.array(json.load(open(gf))['params'])
def design(k, xp):
    m = 207 + k; return np.vstack([m, m * xp, m * xp ** 2, m * xp ** 3, np.ones_like(k), k]).T
K, X, D = [], [], []
for k in range(nord):
    y = np.nan_to_num(spec[k]); c = uniform_filter1d(maximum_filter1d(y, 101), 101); r = np.where(c > 0, y / np.where(c > 0, c, 1), 1)
    pk, pr = find_peaks(-r, prominence=0.05, width=(4, 40)); pk = pk[(pk > 140) & (pk < 1890)]
    for i in pk:
        s = slice(i - 5, i + 6); d = np.clip(1 - r[s], 0, None)
        if d.sum() <= 0: continue
        K.append(k); X.append((np.arange(s.start, s.stop) * d).sum() / d.sum() - 1024.0); D.append(pr['prominences'][list(pk).index(i)])
K, X, D = map(np.array, (K, X, D)); print('star lines', len(K))
for tol in (0.10, 0.07, 0.05, 0.04, 0.03, 0.03):
    pred = design(K, X) @ p; j = np.searchsorted(tnu, pred).clip(1, len(tnu) - 1)
    jj = np.where(np.abs(tnu[j] - pred) < np.abs(tnu[j - 1] - pred), j, j - 1); ref = tnu[jj]
    ok = np.abs(ref - pred) < tol
    for it in range(4):
        A = design(K[ok], X[ok]); p, *_ = np.linalg.lstsq(A, ref[ok], rcond=None)
        res = ref - design(K, X) @ p; sd = 1.4826 * np.median(np.abs(res[ok])); ok = ok & (np.abs(res) < 3 * sd)
    print('tol %.2f matched %d rms %.4f cm-1' % (tol, ok.sum(), np.std(res[ok])))
# random-match control: shift template line list by +0.37 cm-1 and count matches at final tolerance
pred = design(K, X) @ p
def nmatch(tl):
    j = np.searchsorted(tl, pred).clip(1, len(tl) - 1); return int((np.minimum(np.abs(tl[j] - pred), np.abs(tl[j - 1] - pred)) < 0.03).sum())
ctrl = [nmatch(tnu + s) for s in (0.37, -0.41, 0.83, -0.77)]
print('matches real %d, shifted-template controls %s' % (nmatch(tnu), ctrl))
print('per order matched:', {int(q): int(((K == q) & ok).sum()) for q in range(nord)})
json.dump(dict(params=p.tolist(), model='nu = m*(g0+g1 x+g2 x^2+g3 x^3) + a0 + a1 k, m=207+k, x=pix-1024',
               rms=float(np.std(res[ok])), n=int(ok.sum()), controls=ctrl, real=nmatch(tnu)), open(out, 'w'), indent=1)
