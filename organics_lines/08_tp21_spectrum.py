"""Amendment 3B: whole-disc spectrum from the TP21 cubes made without baseline subtraction (07_tp21_raw.py).
Mean of the 3 x 3 pixels at the ephemeris centre (reference pixel), y = S / median(S) - 1 per spw.
Frequencies are in the SOURCE (Venus) frame as written by tsdimaging (specmode cubesource).
Usage: python3 -I 08_tp21_spectrum.py <fits dir> out.npz"""
import sys, glob
import numpy as np
from astropy.io import fits
d, outf = sys.argv[1:3]
f_, y_, s_ = [], [], []
for j, f in enumerate(sorted(glob.glob(d + '/tp21raw.spw*.fits'))):
    h = fits.getheader(f); cube = np.squeeze(fits.getdata(f)).astype(float)
    ax = [i for i in range(1, h['NAXIS'] + 1) if 'FREQ' in str(h.get(f'CTYPE{i}'))][0]
    nu = h[f'CRVAL{ax}'] + (np.arange(h[f'NAXIS{ax}']) + 1 - h[f'CRPIX{ax}']) * h[f'CDELT{ax}']
    x0, y0 = int(round(h['CRPIX1'] - 1)), int(round(h['CRPIX2'] - 1))
    spec = np.nanmean(cube[:, y0 - 1:y0 + 2, x0 - 1:x0 + 2], axis=(1, 2))
    peak = np.unravel_index(np.nanargmax(np.nanmean(cube, 0)), cube.shape[1:])
    ok = np.isfinite(spec) & (spec != 0)
    y = spec / np.median(spec[ok]) - 1
    # band edges: the total-power filter rolls off over ~100 channels at each end (y down to -1.5). Keep the range
    # where |y| < 0.05 and trim 30 more channels on each side (deviation from Amendment 3B, recorded in NOTES.md).
    good = np.where(ok & (np.abs(y) < 0.05))[0]
    lo, hi = good.min() + 30, good.max() - 30
    ok &= (np.arange(ok.size) >= lo) & (np.arange(ok.size) <= hi)
    y = spec / np.median(spec[ok]) - 1
    o = np.argsort(nu); ok = ok[o]
    f_.append(nu[o][ok] / 1e6); y_.append(y[o][ok]); s_.append(np.full(ok.sum(), j))
    print(f"{f.split('/')[-1]}: {nu.min()/1e9:.4f}..{nu.max()/1e9:.4f} GHz, SPECSYS {h.get('SPECSYS')}, centre px ({x0},{y0}), "
          f"brightest px {peak[::-1]}, median {np.median(spec[o][ok]):.3g} {h.get('BUNIT')}, y rms {np.std(y[o][ok]):.2e}")
np.savez(outf, TP21RAW_f=np.concatenate(f_), TP21RAW_y=np.concatenate(y_), TP21RAW_seg=np.concatenate(s_))
