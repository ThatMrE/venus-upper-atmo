"""Spectrum extraction and baseline-recipe functions, copied from
/home/user/alma_injection_recovery/01_extract_spectra.py and 02_injection_recovery.py (image-plane test)
so that the visibility-plane numbers are directly comparable. Logic unchanged; only wrapped as functions."""
import numpy as np
from numpy.polynomial import legendre as L
from astropy.io import fits
C = 299792.458; REST = 266.9445e9; W = 40.0
ORDERS = [1, 3, 6, 8, 12]; HALFW = [2.5, 5.0, 8.0]
def masks(cont):
    """Disc mask (>0.3 of peak), 4 latitude regions and the 4x4 patches, as in 01_extract_spectra.py."""
    pk = np.nanmax(cont); disc = np.nan_to_num(cont) > 0.3 * pk
    yy, xx = np.indices(cont.shape); y0 = (yy * disc).sum() / disc.sum(); x0 = (xx * disc).sum() / disc.sum()
    R = np.sqrt(disc.sum() / np.pi); dy = (yy - y0) / R; dx = (xx - x0) / R
    regions = {'whole disc': disc, 'equatorial (|y|<0.26R)': disc & (abs(dy) < 0.26),
               'mid (0.26R<|y|<0.87R)': disc & (abs(dy) >= 0.26) & (abs(dy) < 0.87), 'polar (|y|>0.87R)': disc & (abs(dy) >= 0.87)}
    patches = {}
    for i in range(4):
        for j in range(4):
            m = disc & (dx >= -1 + 0.5 * i) & (dx < -0.5 + 0.5 * i) & (dy >= -1 + 0.5 * j) & (dy < -0.5 + 0.5 * j)
            if m.sum() > 150: patches[f'patch {i}{j}'] = m
    return regions, patches, dict(peak=float(pk), x0=float(x0), y0=float(y0), R_px=float(R))
def spectra(cubefile, contfile, maskcont=None):
    """Line-to-continuum spectra, sorted by velocity. maskcont: continuum image used to define the masks (default contfile)."""
    cont = np.squeeze(fits.getdata(contfile)); mc = cont if maskcont is None else np.squeeze(fits.getdata(maskcont))
    regions, patches, info = masks(mc)
    h = fits.getheader(cubefile); cube = np.squeeze(fits.getdata(cubefile))
    nu = h['CRVAL3'] + (np.arange(cube.shape[0]) + 1 - h['CRPIX3']) * h['CDELT3']; v = C * (REST - nu) / REST
    o = np.argsort(v); out = {'v': v[o]}
    for grp in (regions, patches):
        for k, m in grp.items(): out[k] = (np.nanmean(cube[:, m], axis=1) / np.nanmean(cont[m]))[o]
    info['cont_mean_disc'] = float(np.nanmean(cont[regions['whole disc']])); info['nchan'] = int(cube.shape[0])
    return out, list(regions), list(patches), info
def operators(v, v0, order, w):
    x = (v - v0) / W; band = np.abs(x) <= 1; inn = np.abs(v - v0) < w; fit = band & ~inn
    V = L.legvander(x[band], order); P = V @ np.linalg.pinv(L.legvander(x[fit], order))
    return band, inn[band], fit[band], P
def recover(S, band, inn, fit, P):
    Sb = S[:, band]; res = Sb - Sb[:, fit] @ P.T
    depth = res[:, inn].mean(1); sig = res[:, fit].std(1)
    return depth, depth * np.sqrt(inn.sum()) / sig
def gauss(v, v0, fwhm, depth): return -depth * np.exp(-4 * np.log(2) * ((v - v0) / fwhm) ** 2)
