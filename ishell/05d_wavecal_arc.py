"""Amendment 17, step 5d: wavelength solution from the ThAr arc (K3, 1.5" slit) against NIST Th I/Th II/Ar I/Ar II
vacuum wavenumbers. Per order: arc emission peaks (centroids) are matched to NIST lines by pair voting over
(dispersion, centre, pixel direction); then all orders are fitted together with the echelle model
nu(m, x) = (P(x)) / m with m = M0 - k (k = traced order index; M0 searched), P a cubic in x.
Usage: python3 -I 05d_wavecal_arc.py <arc spec.npz> <nist dir> <out.json>"""
import sys, json, csv, glob, numpy as np
from scipy.signal import find_peaks, peak_widths
from scipy.ndimage import median_filter
spf, nd, out = sys.argv[1:4]
def readnist(f):
    L = []
    for r in csv.reader(open(f)):
        try: L.append((float(r[1].strip('="')), float(r[2].strip('="') or 0)))
        except (ValueError, IndexError): pass
    return L
lines = np.array(sorted(sum([readnist(f) for f in glob.glob(nd + '/*.txt')], [])))
lnu = lines[:, 0]; lint = lines[:, 1]
spec = np.nan_to_num(np.load(spf)['spec']); nord = len(spec)
X = []
for o in range(nord):
    y = spec[o] - median_filter(spec[o], 101); y[:40] = 0; y[-40:] = 0
    nz = 1.4826 * np.median(np.abs(y - np.median(y)))
    pk, pr = find_peaks(y, height=8 * nz, distance=8, width=(3, 40))
    w = peak_widths(y, pk, 0.5)[0]
    cx = []
    for i in pk:
        s = slice(i - 6, i + 7); d = np.clip(y[s], 0, None); cx.append((np.arange(s.start, s.stop) * d).sum() / d.sum())
    X.append(dict(x=np.array(cx), h=pr['peak_heights'], w=w))
    print(o, 'arc peaks', len(pk), 'median FWHM px %.1f' % (np.median(w) if len(w) else np.nan), flush=True)
json.dump({str(o): dict(x=X[o]['x'].round(2).tolist(), h=X[o]['h'].round(1).tolist(), w=X[o]['w'].round(2).tolist()) for o in range(nord)},
          open(out.replace('.json', '_peaks.json'), 'w'))
res = {}
for o in range(nord):
    xs = X[o]['x'] - 1024
    if len(xs) < 3: res[o] = None; print(o, 'too few'); continue
    i, j = np.triu_indices(len(xs), 1); a, b = np.triu_indices(len(lnu), 1)
    dx = xs[j] - xs[i]; dt = lnu[b] - lnu[a]
    sel = (dt < 45); a, b, dt = a[sel], b[sel], dt[sel]
    D = dt[None, :] / dx[:, None]; ok = (np.abs(D) > 0.006) & (np.abs(D) < 0.024)
    ii, aa = np.nonzero(ok); d1 = D[ii, aa]; nc = lnu[a][aa] - d1 * xs[i][ii]
    cands = []
    for sg in (1, -1):
        m = (np.sign(d1) == sg) & (nc > 3880) & (nc < 4460)
        H, xe, ye = np.histogram2d(np.abs(d1[m]), nc[m], bins=[np.arange(0.006, 0.024, 0.00005), np.arange(3880, 4460, 0.2)])
        for q in np.argsort(H.ravel())[::-1][:5]:
            u, v = np.unravel_index(q, H.shape); dd, cc = xe[u] + 2.5e-5, ye[v] + 0.1
            nu = cc + sg * dd * xs; jj = np.searchsorted(lnu, nu).clip(1, len(lnu) - 1)
            r = np.minimum(np.abs(lnu[jj] - nu), np.abs(lnu[jj - 1] - nu))
            cands.append((int((r < 0.06).sum()), sg, float(dd), float(cc)))
    cands.sort(key=lambda z: -z[0]); res[o] = dict(npk=len(xs), top=cands[:4])
    print(o, len(xs), [(c[0], c[1], round(c[2], 5), round(c[3], 2)) for c in cands[:4]], flush=True)
json.dump(res, open(out, 'w'), indent=1)
