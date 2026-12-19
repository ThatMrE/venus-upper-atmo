"""Measure Venus's silhouette in Nobeyama Radioheliograph 17 GHz transit images.
Usage: python3 -I 01_measure_venus.py <dir_of_ifa_files> <out.json> <AU_distance>
Per frame: locate the dark disc, fit (uniform disc convolved with Gaussian beam) on a
tilted-plane background; free: centre, radius R, beam FWHM, depth, plane. Also the
model-free integrated deficit in an aperture."""
import sys, glob, json, os
import numpy as np
from astropy.io import fits
from scipy.ndimage import gaussian_filter
from scipy.optimize import least_squares

d, out, dist_au = sys.argv[1], sys.argv[2], float(sys.argv[3])
R_SOLID = 6051.8 / (dist_au * 1.495978707e8) * 206264.806   # arcsec
OS = 5  # oversampling for disc rasterisation

def model(p, xx, yy, pix):
    x0, y0, R, fwhm, depth, a, bx, by = p
    n = xx.shape[0]
    # oversampled grid
    sub = (np.arange(OS) + 0.5) / OS - 0.5
    X = (xx[:, :, None, None] + sub[None, None, None, :])
    Y = (yy[:, :, None, None] + sub[None, None, :, None])
    disc = (((X - x0) ** 2 + (Y - y0) ** 2) <= (R / pix) ** 2).mean(axis=(2, 3))
    sm = gaussian_filter(disc, fwhm / pix / 2.3548, mode='nearest')
    return a + bx * (xx - x0) + by * (yy - y0) - depth * sm

rows = []
for f in sorted(glob.glob(os.path.join(d, 'ifa*'))):
    h = fits.getheader(f); img = fits.getdata(f).astype(float)
    pix = h['CDELT1']; rs = h['SOLR'] / pix
    ny, nx = img.shape
    yy, xx = np.mgrid[0:ny, 0:nx]
    rr = np.hypot(xx - (h['CRPIX1'] - 1), yy - (h['CRPIX2'] - 1))
    sm = gaussian_filter(img, 2.0)
    inside = rr < 0.93 * rs
    if not inside.any(): continue
    cand = np.where(inside, sm, np.inf)
    iy, ix = np.unravel_index(np.argmin(cand), cand.shape)
    if sm[iy, ix] > 5000:   # no deep dark disc -> Venus not fully on the Sun
        continue
    if rr[iy, ix] > 0.85 * rs:   # too near limb for a clean background
        continue
    hw = 22
    sl = (slice(iy - hw, iy + hw + 1), slice(ix - hw, ix + hw + 1))
    cut, cx, cy = img[sl], xx[sl].astype(float), yy[sl].astype(float)
    r0 = np.hypot(cx - ix, cy - iy)
    # mask bright active-region pixels in the cutout
    med = np.median(cut[r0 > 12]); good = cut < med + 4000
    p0 = [ix, iy, R_SOLID, 12.0, med - 500, med, 0, 0]
    def res(p):
        return ((model(p, cx, cy, pix) - cut) * good).ravel()
    fit = least_squares(res, p0, x_scale=[1, 1, 1, 1, 1000, 1000, 10, 10])
    p = fit.x
    resid = res(p).reshape(cut.shape)
    rms = float(np.sqrt((resid[good] ** 2).mean()))
    # model-free integrated deficit: background plane from annulus, aperture 1.7 R
    rfit = np.hypot(cx - p[0], cy - p[1]) * pix
    ann = (rfit > 2.0 * R_SOLID) & (rfit < 3.4 * R_SOLID) & good
    A = np.c_[np.ones(ann.sum()), cx[ann] - p[0], cy[ann] - p[1]]
    coef, *_ = np.linalg.lstsq(A, cut[ann], rcond=None)
    bg = coef[0] + coef[1] * (cx - p[0]) + coef[2] * (cy - p[1])
    ap = rfit < 1.7 * R_SOLID
    deficit = float(((bg - cut)[ap]).sum() * pix ** 2)      # K arcsec^2
    rows.append(dict(file=os.path.basename(f), time=h['DATE-OBS'] + 'T' + h['TIME-OBS'],
                     x=float(p[0]), y=float(p[1]), R=float(p[2]), fwhm=float(p[3]),
                     depth=float(p[4]), bg=float(p[5]), Tmin=float(p[5] - p[4]),
                     rms=rms, deficit=deficit, bg_ann=float(coef[0]),
                     ann_rms=float((cut[ann] - A @ coef).std()),
                     r_sun_frac=float(rr[iy, ix] / rs), alt=h.get('ALTITUDE'),
                     ncompo=h.get('NCOMPO'), dskbr=h.get('DSKBR')))
json.dump(dict(R_solid=R_SOLID, pix=pix, rows=rows), open(out, 'w'), indent=1)
print('R_solid arcsec', round(R_SOLID, 3), 'frames', len(rows))
for r in rows:
    print(r['file'], 'R=%.2f fwhm=%.1f depth=%.0f bg=%.0f Tmin=%.0f rms=%.0f def=%.3e rsun=%.2f alt=%.0f' % (
        r['R'], r['fwhm'], r['depth'], r['bg'], r['Tmin'], r['rms'], r['deficit'], r['r_sun_frac'], r['alt']))
