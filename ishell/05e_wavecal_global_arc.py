"""Amendment 17, step 5e: global echelle solution from arc peaks (05d *_peaks.json) and NIST lines.
Grating equation: nu(k, x) = m_k * G(x), m_k = M0 + s*k, G(x) = g0 + g1 x' + g2 x'^2 (x' = x - 1024).
Hough vote: every (arc-peak pair, NIST pair) in an order gives (d1, nu_c); for each trial M0, s these map to
(g1 = d1/m, g0 = nu_c/m). The true (M0, s, g0, g1) collects votes from all orders. Then least-squares refine
with iterative matching (tolerance 0.05 cm-1), fitting g0, g1, g2 plus per-order small offsets disallowed.
Usage: python3 -I 05e_wavecal_global_arc.py <peaks.json> <nist dir> <out.json>"""
import sys, json, csv, glob, numpy as np
pf, nd, out = sys.argv[1:4]
LO, HI = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (3880, 4470)
MR = range(int(sys.argv[6]), int(sys.argv[7])) if len(sys.argv) > 7 else range(195, 236)
def readnist(f):
    L = []
    for r in csv.reader(open(f)):
        try: L.append(float(r[1].strip('="')))
        except (ValueError, IndexError): pass
    return L
lnu = np.array(sorted(sum([readnist(f) for f in glob.glob(nd + '/*.txt')], [])))
P = json.load(open(pf)); nord = len(P)
xs = [np.array(P[str(o)]['x']) - 1024 for o in range(nord)]
G0 = np.arange(18.6, 19.8, 0.0004); G1 = np.r_[np.arange(-1.3e-4, -1.6e-5, 2e-7), np.arange(1.6e-5, 1.3e-4, 2e-7)]
best = []
for s in (1, -1):
    for M0 in MR:
        H = np.zeros((len(G1) - 1, len(G0) - 1))
        for o in range(nord):
            m = M0 + s * o
            if m < 150 or m > 260 or len(xs[o]) < 2: continue
            x = xs[o]; i, j = np.triu_indices(len(x), 1); dx = x[j] - x[i]
            lo, hi = LO, HI
            t = lnu[(lnu > lo) & (lnu < hi)]
            a, b = np.triu_indices(len(t), 1); dt = t[b] - t[a]; sel = dt < 45; a, b, dt = a[sel], b[sel], dt[sel]
            D = dt[None, :] / dx[:, None]
            ok = (np.abs(D) > 0.0045) & (np.abs(D) < 0.028)
            ii, aa = np.nonzero(ok); d1 = D[ii, aa]; nc = t[a][aa] - d1 * x[i][ii]   # signed dispersion
            h, _, _ = np.histogram2d(d1 / m, nc / m, bins=[G1, G0]); H += h
        H[:3] = 0; H[-3:] = 0; mid = len(G1) // 2; H[mid - 4:mid + 3] = 0   # drop range-edge pile-up bins
        q = np.unravel_index(np.argmax(H), H.shape)
        best.append((float(H[q]), s, M0, float(G1[q[0]]), float(G0[q[1]])))
    print('s', s, 'done', sorted(best, reverse=True)[:3], flush=True)
best.sort(reverse=True)
print('TOP', best[:8])
json.dump(dict(top=best[:20]), open(out, 'w'), indent=1)
