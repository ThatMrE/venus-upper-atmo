"""Profile the silhouette radius: for each frame refit with R fixed on a grid, sum chi2 over frames.
Usage: python3 -I 02_radius_grid.py <dir> <res.json from 01> <out.json>"""
import sys, json, os, importlib.util
import numpy as np
from astropy.io import fits
from scipy.optimize import least_squares
spec = importlib.util.spec_from_file_location('m', os.path.join(os.path.dirname(os.path.abspath(__file__)), '01_model.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
d, resf, out = sys.argv[1:4]
res = json.load(open(resf)); RS = res['R_solid']
grid = np.arange(22.0, 36.01, 1.0)
tab = []
for r in res['rows']:
    f = os.path.join(d, r['file']); h = fits.getheader(f); img = fits.getdata(f).astype(float)
    pix = h['CDELT1']; ix, iy = int(round(r['x'])), int(round(r['y'])); hw = 22
    yy, xx = np.mgrid[iy-hw:iy+hw+1, ix-hw:ix+hw+1].astype(float)
    cut = img[iy-hw:iy+hw+1, ix-hw:ix+hw+1]
    good = cut < r['bg'] + 4000
    chi = []; fw = []; dep = []
    for R in grid:
        p0 = [r['x'], r['y'], r['fwhm'], r['depth'], r['bg'], 0, 0]
        fn = lambda p: ((m.model([p[0], p[1], R, p[2], p[3], p[4], p[5], p[6]], xx, yy, pix) - cut) * good).ravel()
        ft = least_squares(fn, p0, x_scale=[1, 1, 1, 1000, 1000, 10, 10], diff_step=1e-3)
        chi.append(float((ft.fun ** 2).sum())); fw.append(float(ft.x[2])); dep.append(float(ft.x[3]))
    tab.append(dict(file=r['file'], chi=chi, fwhm=fw, depth=dep, n=int(good.sum())))
    k = int(np.argmin(chi)); print(r['file'], 'best R', grid[k], 'fwhm', round(fw[k], 1), 'depth', round(dep[k]))
json.dump(dict(grid=grid.tolist(), R_solid=RS, tab=tab), open(out, 'w'))
best = np.array([grid[int(np.argmin(t['chi']))] for t in tab])
# parabola-refined per-frame minimum
ref = []
for t in tab:
    c = np.array(t['chi']); k = int(np.argmin(c))
    if 0 < k < len(grid) - 1:
        a = np.polyfit(grid[k-1:k+2], c[k-1:k+2], 2); ref.append(-a[1] / (2 * a[0]))
ref = np.array(ref)
print('per-frame best R: n=%d mean=%.2f median=%.2f sd=%.2f sem=%.2f  (solid %.2f)' % (len(ref), ref.mean(), np.median(ref), ref.std(ddof=1), ref.std(ddof=1)/np.sqrt(len(ref)), RS))
