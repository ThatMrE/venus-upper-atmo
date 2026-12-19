"""Spectra for the sets added in Amendment 1 (PREREGISTRATION.md): TP21, ACA21 (2021.2.00096.S) and TP16 (2016.1.01489.T).

Total power (TP21, TP16): the archive cubes have the continuum removed. Venus (10.9 to 16.2 arcsec) is smaller than
the TP beam (27 to 30 arcsec), so the spectrum is the mean of the 3 x 3 pixels at the ephemeris position (reference
pixel), and l:c = spectrum / NOM, where NOM is the Jy/beam a uniform disc of brightness temperature 240 K gives at the
beam centre (Gaussian beam, Planck). Diameters from JPL Horizons at the observation date.
7 m (ACA21): continuum-weighted template, l:c = sum(cont x cube) / sum(cont^2) over the disc, as for the ACA glycine set.
Frequencies are in the SOURCE (Venus) frame as written by the pipeline.

Usage: python3 -I 03_build_extra.py <TP21 dir> <ACA21 dir> <TP16 dir> out.npz
"""
import sys, glob
import numpy as np
from astropy.io import fits

tp21, aca21, tp16, outf = sys.argv[1:5]
h_, k_, c_ = 6.62607e-34, 1.380649e-23, 2.99792458e8
DIAM = {'TP21': 16.159, 'ACA21': 10.889, 'TP16': 15.711}          # arcsec, JPL Horizons (geocentre)
TB = 240.0


def axis(h):
    ax = [i for i in range(1, h['NAXIS'] + 1) if 'FREQ' in str(h.get(f'CTYPE{i}'))][0]
    n = h[f'NAXIS{ax}']
    return h[f'CRVAL{ax}'] + (np.arange(n) + 1 - h[f'CRPIX{ax}']) * h[f'CDELT{ax}']


def nom_tp(h, nu, D):
    """Jy/beam at beam centre for a uniform disc of diameter D (arcsec) at TB, Gaussian beam BMAJ x BMIN."""
    pix = 0.05
    r = np.arange(-D / 2, D / 2 + 1e-9, pix)
    X, Y = np.meshgrid(r, r); disc = np.hypot(X, Y) <= D / 2
    bmaj, bmin = h['BMAJ'] * 3600, h['BMIN'] * 3600
    G = np.exp(-4 * np.log(2) * ((X / bmaj) ** 2 + (Y / bmin) ** 2))
    dOm = (pix / 206265.0) ** 2
    B = 2 * h_ * nu ** 3 / c_ ** 2 / (np.exp(h_ * nu / (k_ * TB)) - 1)
    return B * np.sum(G[disc]) * dOm / 1e-26


out = {}
for S, d, pat in (('TP21', tp21, '*Venus_sci.spw*.cubesource.I.sd.fits'), ('TP16', tp16, '*Venus_sci.spw*.cube.I.manual.*lowres.fits')):
    f_, y_, s_ = [], [], []
    for j, f in enumerate(sorted(glob.glob(d + '/**/' + pat, recursive=True))):
        h = fits.getheader(f); cube = np.squeeze(fits.getdata(f)).astype(float); nu = axis(h)
        x0, y0 = int(round(h['CRPIX1'] - 1)), int(round(h['CRPIX2'] - 1))
        spec = np.nanmean(cube[:, y0 - 1:y0 + 2, x0 - 1:x0 + 2], axis=(1, 2))
        NOM = nom_tp(h, np.mean(nu), DIAM[S])
        o = np.argsort(nu); ok = np.isfinite(spec[o])
        f_.append(nu[o][ok] / 1e6); y_.append(spec[o][ok] / NOM); s_.append(np.full(ok.sum(), j))
        print(f"{S} {f.split('Venus_sci.')[1][:6]}: {nu.min()/1e9:.4f}..{nu.max()/1e9:.4f} GHz, NOM {NOM:.0f} Jy/beam, "
              f"centre px ({x0},{y0}) of {cube.shape[2]}x{cube.shape[1]}, l:c rms {np.nanstd(spec)/NOM:.1e}")
    out[S + '_f'] = np.concatenate(f_); out[S + '_y'] = np.concatenate(y_); out[S + '_seg'] = np.concatenate(s_)

# 7 m template
fc = glob.glob(aca21 + '/**/*Venus_sci*cont.I.pbcor.fits', recursive=True)[0]
cont = np.squeeze(fits.getdata(fc)).astype(float); hc = fits.getheader(fc); pix = abs(hc['CDELT2']) * 3600
yy, xx = np.indices(cont.shape); x0, y0 = hc['CRPIX1'] - 1, hc['CRPIX2'] - 1
disc = (np.hypot(xx - x0, yy - y0) <= DIAM['ACA21'] / 2 / pix + 1.5) & np.isfinite(cont)
cw = np.nan_to_num(cont[disc])
print(f'ACA21 continuum over disc: mean {cont[disc].mean():.2f}, max {cont[disc].max():.2f} Jy/beam, {disc.sum()} px')
f_, y_, s_ = [], [], []
for j, f in enumerate(sorted(glob.glob(aca21 + '/**/*Venus_sci.spw*.cube.I.pbcor.fits', recursive=True))):
    h = fits.getheader(f); cube = np.squeeze(fits.getdata(f)).astype(float); nu = axis(h)
    t = np.nansum(cube[:, disc] * cw, axis=1) / np.sum(cw ** 2)
    o = np.argsort(nu); ok = np.isfinite(t[o]) & (t[o] != 0)
    f_.append(nu[o][ok] / 1e6); y_.append(t[o][ok]); s_.append(np.full(ok.sum(), j))
    print(f"ACA21 {f.split('Venus_sci.')[1][:6]}: {nu.min()/1e9:.4f}..{nu.max()/1e9:.4f} GHz, l:c rms {np.nanstd(t):.1e}")
out['ACA21_f'] = np.concatenate(f_); out['ACA21_y'] = np.concatenate(y_); out['ACA21_seg'] = np.concatenate(s_)
np.savez(outf, **out)
