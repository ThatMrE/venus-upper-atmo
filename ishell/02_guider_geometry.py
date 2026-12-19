"""Amendment 17, step 2: Venus disk centre in each iSHELL guider (ike) image, slit bar position, and slit
latitude on the disk. Usage: python3 -I 02_guider_geometry.py <out.json> <Venus diameter arcsec, 0 = fit radius> <ike fits ...>"""
import sys, json, numpy as np
from astropy.io import fits
from scipy import ndimage, optimize
out, RDIAM_ARCSEC, files = sys.argv[1], float(sys.argv[2]), sys.argv[3:]
res = []
for f in files:
    h = fits.getheader(f); d = fits.getdata(f).astype(float)
    sm = ndimage.median_filter(d, 5)
    sky = np.percentile(sm, 20); hi = np.percentile(sm, 99.5)
    mask = sm > sky + 0.35 * (hi - sky)                     # bright crescent only
    lab, n = ndimage.label(mask); sizes = ndimage.sum(mask, lab, range(1, n + 1))
    mask = ndimage.binary_fill_holes(lab == (1 + int(np.argmax(sizes))))
    edge = mask ^ ndimage.binary_erosion(mask)
    yy, xx = np.nonzero(edge)
    R = RDIAM_ARCSEC / 2 / 0.1 if RDIAM_ARCSEC else None
    def resid(p, xx, yy):
        rad = p[2] if R is None else R
        return np.hypot(xx - p[0], yy - p[1]) - rad
    # start from the crescent centroid shifted away from the bright side is unknown: try a ring of starts
    best = None
    cx, cy = xx.mean(), yy.mean()
    for ang in np.linspace(0, 2 * np.pi, 12, endpoint=False):
        p0 = [cx + 60 * np.cos(ang), cy + 60 * np.sin(ang), 127.0]
        sol = optimize.least_squares(resid, p0, args=(xx, yy), loss='cauchy', f_scale=1.5)
        good = np.abs(sol.fun) < 2
        if best is None or good.sum() > best[1]: best = (sol.x, good.sum())
    p = best[0]; s = float(np.std(resid(p, xx, yy)[np.abs(resid(p, xx, yy)) < 2])); keep = np.abs(resid(p, xx, yy)) < 2
    res.append(dict(file=f.split('/')[-1], time=h['TIME_OBS'], xc=float(p[0]), yc=float(p[1]), r_px=float(p[2]), rms=float(s), nedge=int(keep.sum())))
json.dump(res, open(out, 'w'), indent=1)
for r in res[::10]: print(r)
