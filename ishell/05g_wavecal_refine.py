"""Amendment 17, step 5g: final wavelength solution. Coarse solution from 05f (wide cross-correlation of star
orders 3, 8, 17 with a Mauna Kea telluric template): m_k = 207 + k, nu(k, x) = m_k * G(x), G(1024) = 18.97 cm-1,
dG/dx = 7.7e-5 cm-1/px (d1 = 0.0156-0.0166 cm-1/px), nu increasing with x.
Refinement: each order is cut into 6 segments of 256 px; each segment is cross-correlated with the template
within +/-0.6 cm-1 of the coarse prediction; segments with NCC >= CCMIN give (k, x, nu) points. A global
least-squares fit nu = m_k * (g0 + g1 x' + g2 x'^2 + g3 x'^3) + (a0 + a1 k) [the last term absorbs a small
order-dependent tilt] with 3-sigma clipping gives the solution and its residual RMS.
Usage: python3 -I 05g_wavecal_refine.py <template_T.npy (05f)> <star spec.npz> <out.json> [CCMIN=0.5]"""
import sys, json, numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d
tf, spf, out = sys.argv[1:4]; CCMIN = float(sys.argv[4]) if len(sys.argv) > 4 else 0.5
grid = np.arange(3800, 5400, 0.005); T = np.load(tf) - 1
spec = np.load(spf)['spec']; nord = len(spec); M = 207 + np.arange(nord)
G = lambda xp: 18.97 + 7.7e-5 * xp
pts = []
for k in range(nord):
    y = np.nan_to_num(spec[k]); c = uniform_filter1d(maximum_filter1d(y, 101), 101); r = np.where(c > 0, y / np.where(c > 0, c, 1) - 1, 0)
    for s0 in range(130, 1830, 256):
        xs = np.arange(s0, min(s0 + 300, 1900)); xp = xs - 1024.0
        seg = r[xs]
        if seg.std() < 0.01: continue
        nu0 = M[k] * G(xp)
        best = (-1, 0)
        for sh in np.arange(-0.6, 0.6, 0.002):
            t = np.interp(nu0 + sh, grid, T)
            if t.std() < 1e-3: continue
            cc = np.corrcoef(seg, t)[0, 1]
            if cc > best[0]: best = (cc, sh)
        if best[0] >= CCMIN:
            xc = float(xs.mean()); pts.append((k, xc, float(M[k] * G(xc - 1024) + best[1]), float(best[0])))
pts = np.array(pts); print('segments kept', len(pts), 'of', nord * 7)
k, x, nu, w = pts.T; xp = x - 1024.0
def design(k, xp):
    m = 207 + k; return np.vstack([m, m * xp, m * xp ** 2, m * xp ** 3, np.ones_like(k), k]).T
ok = np.ones(len(k), bool)
for it in range(6):
    A = design(k[ok], xp[ok]); p, *_ = np.linalg.lstsq(A * w[ok, None], nu[ok] * w[ok], rcond=None)
    res = nu - design(k, xp) @ p; sd = 1.4826 * np.median(np.abs(res[ok]))
    ok = np.abs(res) < 3 * max(sd, 0.003)
print('params', p.tolist()); print('rms (cm-1)', float(np.std(res[ok])), 'n', int(ok.sum()))
print('per-order kept:', {int(q): int(((k == q) & ok).sum()) for q in range(nord)})
json.dump(dict(params=p.tolist(), model='nu = m*(g0+g1 x+g2 x^2+g3 x^3) + a0 + a1 k, m=207+k, x=pix-1024',
               rms=float(np.std(res[ok])), n=int(ok.sum()), points=pts.tolist(), kept=ok.tolist()), open(out, 'w'), indent=1)
