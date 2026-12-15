"""Wavelength scale for SPICAV UV (level 1A has none): match high-passed ln(counts)
to the high-passed ln(solar spectrum), lambda = l0 + b*(pixel - 200), Gaussian PSF.
Usage: python -I 07_spicav_wavecal.py FITS SOLAR_CSV OUT_JSON"""
import sys, json, numpy as np
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d
f, sol, out = sys.argv[1:4]
d = fits.open(f)[0].data.astype(float)          # (band, record, pixel)
spec = np.nanmedian(d[2], axis=0)
ok = np.isfinite(spec) & (spec > 0)
spec = np.interp(np.arange(408), np.arange(408)[ok], spec[ok])   # fill isolated bad columns
s = np.genfromtxt(sol, delimiter=',', skip_header=1, usecols=(0, 1)); sw, sf = s[:, 0], s[:, 1]
k = (sw > 195) & (sw < 420); sw, sf = sw[k], sf[k]
LS = {fw: np.log(gaussian_filter1d(sf, fw / 2.3548 / 0.025)) for fw in (1.0, 1.5, 2.0, 2.5, 3.0)}  # smoothed once
pix = np.arange(408); use = (pix >= 12) & (pix <= 215)  # good-signal part, about 200 to 320 nm
def hp(v, w=6): return v - gaussian_filter1d(v, w)
obs = hp(np.log(np.clip(spec, 1, None)))[use]
best = None
for b in np.arange(-0.62, -0.46, 0.002):
    for l0 in np.arange(195, 285, 0.1):
        lam = l0 + b * (pix - 200)
        if lam[use].min() < sw.min() + 5 or lam[use].max() > sw.max() - 5: continue
        for fw, ls in LS.items():
            m = hp(np.interp(lam, sw, ls))[use]
            c = np.corrcoef(obs, m)[0, 1]
            if best is None or c > best[0]: best = (c, l0, b, fw)
c, l0, b, fw = best
lam = l0 + b * (pix - 200)
print(f'corr {c:.3f}  lambda(px200)={l0:.2f} nm  dispersion {b:.4f} nm/px  PSF FWHM {fw} nm  range used {lam[use].min():.1f}-{lam[use].max():.1f} nm')
json.dump({'l0': l0, 'b': b, 'fwhm': fw, 'corr': c, 'lam': lam.tolist()}, open(out, 'w'))
