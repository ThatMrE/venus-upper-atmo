"""Amendment 17, step 5j: per-order refinement of the 05i wavenumber grid. Each order (pixels 150 to 1890) is cut
into 7 overlapping segments of 400 px; each segment of the star spectrum is cross-correlated with the 05f telluric
template (0.09 cm-1 smoothing) over shifts of +/-0.3 cm-1 around the current grid. Segments with NCC >= 0.6 and a
template line depth >= 0.1 inside the segment are kept; a per-order correction dnu = c0 + c1 (x - 1024) is fitted
(c0 only if fewer than 3 segments; none if fewer than 1). Usage:
python3 -I 05j_wavecal_perorder.py <template_T.npy> <star.npz> <wavegrid.npz> <out wavegrid.npz>"""
import sys, numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d
tf, sf, wf, out = sys.argv[1:5]
grid = np.arange(3800, 5400, 0.005); T = np.load(tf); star = np.load(sf)['spec']; W = np.load(wf); nu = W['nu'].copy()
def norm(y): c = uniform_filter1d(maximum_filter1d(y, 101), 101); return y / c
shifts = np.arange(-0.3, 0.3001, 0.002); new = nu.copy(); rep = []
for k in range(nu.shape[0]):
    y = norm(star[k]); pts = []
    for s0 in range(150, 1500, 225):
        xs = np.arange(s0, min(s0 + 400, 1890)); seg = y[xs] - y[xs].mean()
        tt = np.interp(nu[k, xs], grid, T)
        if 1 - tt.min() < 0.1 or seg.std() < 0.01: continue
        cc = [np.corrcoef(seg, np.interp(nu[k, xs] + s, grid, T))[0, 1] for s in shifts]
        j = int(np.argmax(cc))
        if cc[j] >= 0.6 and 0 < j < len(shifts) - 1:
            a, b, c = cc[j - 1], cc[j], cc[j + 1]; d = 0.5 * (a - c) / (a - 2 * b + c)   # parabolic peak
            pts.append((xs.mean() - 1024, shifts[j] + d * 0.002, cc[j]))
    pts = np.array(pts)
    if len(pts) >= 3: c1, c0 = np.polyfit(pts[:, 0], pts[:, 1], 1, w=pts[:, 2])
    elif len(pts) >= 1: c1, c0 = 0.0, float(np.average(pts[:, 1], weights=pts[:, 2]))
    else: c1, c0 = 0.0, 0.0
    # sign: template at nu + s matches the star, so the star's true wavenumber is nu + s
    new[k] = nu[k] + c0 + c1 * (np.arange(2048) - 1024)
    rs = (pts[:, 1] - (c0 + c1 * pts[:, 0])).std() if len(pts) >= 3 else np.nan
    rep.append((k, len(pts), round(c0, 4), round(c1 * 1000, 4), round(float(rs), 4)))
    print(k, 'segments', len(pts), 'c0 %.4f cm-1  c1 %.4f cm-1/1000px  scatter %.4f' % (c0, c1 * 1000, rs))
np.savez(out, nu=new, m=W['m'], params=W['params'], perorder=np.array(rep))
