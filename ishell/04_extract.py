"""Amendment 17, step 4: sky-subtracted, flat-fielded 1D spectra per echelle order for a group of Venus frames.
Usage: python3 -I 04_extract.py <orders.npz> <out.npz> --sky <sky fits ...> --obj <venus fits ...>
Counts are per second (raw / DIVISOR / (ITIME x CO_ADDS)). Flat pixels < 5% of median are masked; non-finite
columns and isolated spikes are repaired by interpolation. Spectra: sum over the central 80% of each order's slit."""
import sys, numpy as np
from astropy.io import fits
from scipy.ndimage import map_coordinates, median_filter
a = sys.argv; o = np.load(a[1]); out = a[2]
sky = a[a.index('--sky') + 1:a.index('--obj')]; obj = a[a.index('--obj') + 1:]
def rate(f):
    h = fits.getheader(f); return fits.getdata(f).astype(float) / h.get('DIVISOR', 1) / (h['ITIME'] * h['CO_ADDS'])
S = np.median([rate(f) for f in sky], axis=0)
frames = [rate(f) - S for f in obj]
F = o['flat']; nx = F.shape[1]; X = np.arange(nx)
NS = 24
specs, errs, prof = [], [], []
for cb, ct in zip(o['cb'], o['ct']):
    yb, yt = np.polyval(cb, X), np.polyval(ct, X)
    fr = np.linspace(0.1, 0.9, NS)
    YY = yb[None, :] + fr[:, None] * (yt - yb)[None, :]; XX = np.broadcast_to(X, YY.shape)
    fl = map_coordinates(F, [YY, XX], order=1)
    fl /= np.median(fl); fl[fl < 0.05] = np.nan   # dead/unilluminated flat pixels -> masked
    rect = np.array([map_coordinates(im, [YY, XX], order=1) for im in frames]) / fl[None]
    # cosmic/bad pixel rejection across frames
    med = np.median(rect, axis=0); mad = 1.4826 * np.median(np.abs(rect - med), axis=0) + 1e-3
    bad = np.abs(rect - med) > 6 * mad
    rect = np.where(bad, med[None], rect)
    mean = np.nanmean(rect, 0)
    sp = mean.sum(0)
    # repair: non-finite columns and isolated spikes (> 8 MAD from a 15 px running median) by interpolation
    from scipy.ndimage import median_filter as _mf
    good = np.isfinite(sp)
    if good.any():
        sp = np.where(good, sp, np.interp(X, X[good], sp[good])); rm = _mf(sp, 15); dv = sp - rm
        mad = 1.4826 * np.median(np.abs(dv)) + 1e-9; spike = np.abs(dv) > 8 * mad
        spike = spike & ~(np.convolve(spike, np.ones(5), 'same') > 2)   # keep real lines (several px wide)
        good = good & ~spike; sp = np.where(good, sp, np.interp(X, X[good], sp[good])); er = rect.sum(1).std(0) / np.sqrt(len(frames)) if len(frames) > 1 else np.full(nx, np.nan)
    specs.append(sp); errs.append(er); prof.append(np.median(mean, axis=1))
np.savez(out, spec=np.array(specs), err=np.array(errs), prof=np.array(prof), nframes=len(frames))
for k in range(len(specs)):
    print(k, 'median %.2f  snr %.1f' % (np.median(specs[k]), np.nanmedian(specs[k] / errs[k])))
