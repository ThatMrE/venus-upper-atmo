"""Extract line-to-continuum spectra from the ALMA archive cubes of 2018.1.00879.S (ACA, 8 Jan 2019, the data
behind the glycine claim). Cubes are continuum-subtracted; spectra are mean Jy/beam over each region (see below for why not l:c).
Frequencies are in the SOURCE (Venus) frame as written by the pipeline.
Usage: python3 -I 01_extract_spectra.py <dir with product FITS> spectra.npz"""
import sys, glob, numpy as np
from astropy.io import fits
D = sys.argv[1]
fc = glob.glob(D + '/**/*Venus_sci*cont.I.pbcor.fits', recursive=True)[0]
cont = np.squeeze(fits.getdata(fc)); hc = fits.getheader(fc); pix = abs(hc['CDELT2']) * 3600
# The ACA resolves out most of a 24.5 arcsec disc (largest recoverable scale ~16 arcsec), so the continuum image is a
# bright limb plus negative bowls and cannot be used to normalise. Use the ephemeris-tracked phase centre and the
# known diameter instead, and keep spectra in Jy/beam. NOM = nominal disc brightness per beam (Tb 240 K) for l:c scaling.
yy, xx = np.indices(cont.shape); x0, y0 = hc['CRPIX1'] - 1, hc['CRPIX2'] - 1; R = 12.25 / pix
disc = (np.hypot(xx - x0, yy - y0) <= R) & np.isfinite(cont)
lam = 2.998e8 / 261.88e9; Tb = 240.0
NOM = 2 * 1.380649e-23 * Tb / lam ** 2 * (np.pi / 4 / np.log(2) * (hc['BMAJ'] * np.pi / 180) * (hc['BMIN'] * np.pi / 180)) / 1e-26
print(f'disc: centre ({x0:.1f},{y0:.1f}) px, radius {R:.1f} px, {disc.sum()} px; continuum image over disc mean {np.nanmean(cont[disc]):.1f}, min {np.nanmin(cont[disc]):.0f}, max {np.nanmax(cont[disc]):.0f} Jy/beam; nominal disc {NOM:.0f} Jy/beam')
dy = (yy - y0) / R; dx = (xx - x0) / R
regions = {'whole disc': disc, 'equatorial (|y|<0.26R)': disc & (abs(dy) < 0.26),
           'mid (0.26R<|y|<0.87R)': disc & (abs(dy) >= 0.26) & (abs(dy) < 0.87), 'polar (|y|>0.87R)': disc & (abs(dy) >= 0.87)}
patches = {}
for i in range(4):
    for j in range(4):
        m = disc & (dx >= -1 + 0.5 * i) & (dx < -0.5 + 0.5 * i) & (dy >= -1 + 0.5 * j) & (dy < -0.5 + 0.5 * j)
        if m.sum() > 40: patches[f'patch {i}{j}'] = m
out = {}
for f in sorted(glob.glob(D + '/**/*Venus_sci.spw*.cube.I.pbcor.fits', recursive=True)):
    spw = f.split('Venus_sci.')[1].split('.')[0]; h = fits.getheader(f); cube = np.squeeze(fits.getdata(f))
    nu = h['CRVAL3'] + (np.arange(cube.shape[0]) + 1 - h['CRPIX3']) * h['CDELT3']
    o = np.argsort(nu); out[spw + '_nu'] = nu[o]; out[spw + '_rest'] = h['RESTFRQ']
    for grp in (regions, patches):
        for k, m in grp.items():
            out[f'{spw}|{k}'] = np.nanmean(cube[:, m], axis=1)[o]
    # template spectrum: a disc-uniform line:continuum ratio x appears in the image as x * continuum image, so the least-squares
    # x per channel is sum(cont*cube)/sum(cont^2) over the disc; stored times NOM so it has the same units as the region means
    cw = np.nan_to_num(cont[disc]); out[f'{spw}|template'] = (np.nansum(cube[:, disc] * cw, axis=1) / np.sum(cw ** 2) * NOM)[o]
    s = out[f'{spw}|whole disc']
    print(f'{spw}: {nu.min()/1e9:.4f}..{nu.max()/1e9:.4f} GHz, {len(nu)} ch of {abs(h["CDELT3"])/1e3:.1f} kHz, whole-disc rms {np.nanstd(s):.3f} Jy/beam ({np.nanstd(s)/NOM:.1e} of nominal continuum), nan ch {np.isnan(s).sum()}')
out['NOM'] = NOM; out['region_names'] = np.array(list(regions)); out['patch_names'] = np.array(list(patches))
out['spws'] = np.array(sorted({k.split('_')[0] for k in out if k.startswith('spw') and k.endswith('_nu')}))
print('regions px:', {k: int(m.sum()) for k, m in regions.items()}, 'patches', len(patches))
np.savez(sys.argv[2], **out)
