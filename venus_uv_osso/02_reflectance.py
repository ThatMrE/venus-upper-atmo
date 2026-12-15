"""Convert VIRS radiance to I/F, select good dayside footprints, and build
(1) mean reflectance and (2) the airmass-regression spectrum: the per-airmass
slope of ln(I/F) vs m = 1/mu0 + 1/mu, which isolates absorption above the
cloud tops from the gray photometric part (after normalising at 650 nm).
Usage: python -I 02_reflectance.py VIS_NPZ SOLAR_CSV OUT_NPZ"""
import sys, numpy as np
vis, sol, out = sys.argv[1:4]
d = np.load(vis)
wl = d['wl'][0].astype(float); ok = wl < 1e30
wl = wl[ok]; rad = d['rad'][:, ok]; noise = d['noise'][:, ok]
inc, emi, pha = d['inc'], d['emi'], d['pha']
# solar spectrum: TSIS-1 HSRS, W m-2 nm-1 at 1 AU; VIRS radiance W m-2 sr-1 um-1
s = np.genfromtxt(sol, delimiter=',', skip_header=1, usecols=(0, 1))
sw, sf = s[:, 0], s[:, 1]
FWHM = 5.0  # nm, approximate VIRS visible resolution
sig = FWHM / 2.3548
F = np.array([np.sum(sf[m] * np.exp(-0.5 * ((sw[m] - w) / sig) ** 2)) / np.sum(np.exp(-0.5 * ((sw[m] - w) / sig) ** 2))
              for w in wl for m in [np.abs(sw - w) < 4 * sig]]) * 1000.0  # -> W m-2 um-1
R_AU = 0.7205  # Venus heliocentric distance 2007-06-05 (approx; scales I/F only)
IF = np.pi * rad / (F / R_AU ** 2)
sel = (inc < 75) & (emi < 70) & np.all(np.isfinite(IF[:, (wl > 280) & (wl < 900)]), axis=1) & (np.abs(IF[:, wl.searchsorted(650)]) < 5)
mu0, mu = np.cos(np.radians(inc[sel])), np.cos(np.radians(emi[sel]))
m = 1 / mu0 + 1 / mu
Y = np.log(np.clip(IF[sel], 1e-4, None))
i650 = np.argmin(np.abs(wl - 650))
Yn = Y - Y[:, [i650]]  # colour relative to 650 nm
A = np.vstack([np.ones_like(m), m]).T
coef, *_ = np.linalg.lstsq(A, Yn, rcond=None)
res = Yn - A @ coef
s2 = np.sum(res ** 2, axis=0) / (len(m) - 2)
cov = np.linalg.inv(A.T @ A)
slope, slope_err = coef[1], np.sqrt(s2 * cov[1, 1])
mean_IF = np.median(IF[sel] / (mu0[:, None]), axis=0)  # Lambert-normalised
print('selected', sel.sum(), 'of', len(inc), '; airmass range', m.min().round(2), m.max().round(2))
for w in [300, 320, 340, 365, 380, 400, 420, 450, 500, 550, 600, 700]:
    j = np.argmin(np.abs(wl - w))
    print(f'{w} nm  I/F/mu0 {mean_IF[j]:.3f}  dln(R/R650)/dm {slope[j]:+.4f} +- {slope_err[j]:.4f}')
np.savez(out, wl=wl, IF=IF[sel], inc=inc[sel], emi=emi[sel], pha=pha[sel], m=m, slope=slope, slope_err=slope_err,
         mean_IF=mean_IF, Yn=Yn, noise=noise[sel], rad=rad[sel], F=F)
