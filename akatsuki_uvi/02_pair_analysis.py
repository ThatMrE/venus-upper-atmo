"""Akatsuki UVI 283 nm (SO2 band) against 365 nm (unknown absorber): band ratio by latitude, contrast correlation, and
the change over the mission (2015 to 2020 sample of image pairs taken 3 to 4 min apart).
Per image: I/F = pi L / (F_sun / d^2), with F_sun the TSIS-1 HSRS irradiance under a Gaussian filter (centre 283 or 365 nm,
FWHM 14 nm; Yamazaki et al. 2018), d = S_DISTVS. Pixels with incidence and emission < 60 deg and phase < 90 deg are used,
divided by mu0 (Lambert), and binned onto a 2 x 2 deg latitude-longitude grid (cloud-top geometry at 70 km from the
geometry files). Per pair:
  ratio(lat)       = median (I/F 283) / (I/F 365) in 10 deg latitude bins: the band shape between the two absorbers
  contrast r       = Pearson r between 283 and 365 contrasts, contrast = cell / zonal-median at that latitude - 1
  slope            = regression slope d283 / d365 (orthogonal regression)
Usage: python3 -I 02_pair_analysis.py pairdir solar_csv out.json"""
import sys, glob, os, json, numpy as np
from astropy.io import fits
D, SOL, OUT = sys.argv[1:4]
s = np.genfromtxt(SOL, delimiter=',', skip_header=1, usecols=(0, 1)); sw, sf = s[:, 0], s[:, 1]
def fsun(c, fw=14.0):
    w = np.exp(-0.5 * ((sw - c) / (fw / 2.3548)) ** 2); return float((sf * w).sum() / w.sum())      # W m-2 nm-1 at 1 AU
FS = {283: fsun(283.0), 365: fsun(365.0)}
AU = 1.495978707e8
def geo(f):
    import re as _re
    a = _re.sub(r'_l2b_v\d+\.fit$', '_geo.fit', f); b = _re.sub(r'_l2b_', '_geo_', f)
    return a if os.path.exists(a) else b
def load(f):
    h = fits.open(f); L = h[1].data.astype(float); H = h[1].header
    g = fits.open(geo(f)); lat, lon, lt, ph, inc, emi = (g[i].data.astype(float) for i in range(1, 7))
    band = int(H['FILTER'].split()[0]); d = float(H['S_DISTVS']) / AU
    IF = np.pi * L * 1e-9 / (FS[band] / d ** 2)                                          # W m-2 sr-1 m-1 -> per nm
    ok = np.isfinite(IF) & np.isfinite(lat) & (inc < 60) & (emi < 60) & (ph < 90) & (IF > 0)
    R = IF / np.cos(np.radians(inc))
    return band, H['DATE-OBS'], float(H['S_SSCPHA']), lat[ok], lon[ok], lt[ok], R[ok]
def grid(lat, lon, R):
    i = np.floor((lat + 90) / 2).astype(int); j = np.floor((lon % 360) / 2).astype(int); k = i * 180 + j
    s = np.bincount(k, R, 90 * 180); n = np.bincount(k, None, 90 * 180)
    G = np.full(90 * 180, np.nan); G[n >= 3] = s[n >= 3] / n[n >= 3]; return G.reshape(90, 180)
res = []
for f283 in sorted(glob.glob(D + '/uvi_*_283_l2b_v*.fit')):
    day = os.path.basename(f283)[4:12]
    c365 = sorted(glob.glob(D + f'/uvi_{day}_*_365_l2b_v*.fit'))
    if not c365 or not os.path.exists(geo(f283)): continue
    f365 = c365[0]
    if not os.path.exists(geo(f365)): continue
    try:
        b1, t1, ph1, la1, lo1, lt1, R1 = load(f283); b2, t2, ph2, la2, lo2, lt2, R2 = load(f365)
    except Exception as e:
        print('skip', f283, e); continue
    G1, G2 = grid(la1, lo1, R1), grid(la2, lo2, R2); m = np.isfinite(G1) & np.isfinite(G2)
    if m.sum() < 200: print('skip (overlap)', day); continue
    latc = np.arange(-89, 90, 2.0)[:, None] * np.ones((1, 180))
    rat = G1 / G2; prof = {}
    for lo in range(-60, 60, 10):
        q = m & (latc >= lo) & (latc < lo + 10)
        prof[str(lo + 5)] = float(np.median(rat[q])) if q.sum() >= 20 else None
    zm1 = np.nanmedian(np.where(m, G1, np.nan), axis=1, keepdims=True); zm2 = np.nanmedian(np.where(m, G2, np.nan), axis=1, keepdims=True)
    c1, c2 = (G1 / zm1 - 1)[m], (G2 / zm2 - 1)[m]; keep = (np.abs(latc[m]) < 60) & np.isfinite(c1) & np.isfinite(c2)
    c1, c2 = c1[keep], c2[keep]; r = float(np.corrcoef(c1, c2)[0, 1])
    C = np.cov(np.vstack([c2, c1])); ev, evec = np.linalg.eigh(C); v = evec[:, -1]; slope = float(v[1] / v[0])
    eq = m & (np.abs(latc) < 30)
    row = dict(date=t1, phase=ph1, n_cells=int(m.sum()), IF365_eq=float(np.median(G2[eq])), IF283_eq=float(np.median(G1[eq])),
               ratio_eq=float(np.median(rat[eq])), ratio_by_lat=prof, contrast_r=r, contrast_slope_283_per_365=slope,
               contrast_sd_283=float(c1.std()), contrast_sd_365=float(c2.std()))
    res.append(row)
    print('%s phase %5.1f cells %5d  I/F/mu0 eq 283 %.3f 365 %.3f ratio %.3f  contrast r %.2f slope %.2f  sd283 %.3f sd365 %.3f' %
          (t1[:10], ph1, m.sum(), row['IF283_eq'], row['IF365_eq'], row['ratio_eq'], r, slope, row['contrast_sd_283'], row['contrast_sd_365']))
json.dump(res, open(OUT, 'w'), indent=1)
if res:
    rr = np.array([x['contrast_r'] for x in res]); print('\n%d pairs; contrast r median %.2f (range %.2f to %.2f)' % (len(res), np.median(rr), rr.min(), rr.max()))
    for lat in ['-55', '-35', '-15', '5', '25', '45']:
        v = [x['ratio_by_lat'][lat] for x in res if x['ratio_by_lat'].get(lat)]
        if v: print('lat %4s ratio 283/365 median %.3f (sd %.3f, n %d)' % (lat, np.median(v), np.std(v), len(v)))
