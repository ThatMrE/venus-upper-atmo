"""SPICAV UV: separate banded SO2 from smooth absorption below 320 nm (DOAS-style).
Level 1A counts have no radiometric calibration, so each orbit's mean ln spectrum is
removed (solar spectrum, instrument response). In each 20-s binned spectrum:
  ln-residual(lam) = poly3(lam) - N_SO2 * sigma_SO2(lam) + s * d(orbit mean)/dlam
fitted in 285-312 nm (SO2 band window). The banded part of sigma_SO2 pins N_SO2;
the cubic absorbs everything smooth. Then the smooth part is compared with what that
SO2 column predicts: if a smooth absorber other than SO2 varies with it (as Egan
et al. 2025 argue for ferric chloride), the observed smooth darkening at 300-313 nm
will exceed SO2's own smooth contribution.
Usage: python -I 09_spicav_doas.py WAVECAL_JSON SO2_TXT OUT_JSON FITS..."""
import sys, json, numpy as np
from astropy.io import fits
import os
wc, fso2, out = sys.argv[1:4]; files = sys.argv[4:]
USE_OFF = os.environ.get('OFFSET', '1') == '1'
W = json.load(open(wc)); lam_all = np.array(W['lam']); FW = W['fwhm']
px = np.arange(408); sel = (lam_all > 205) & (lam_all < 314) & (px >= 9) & (px <= 392)
lam = lam_all[sel]
a = np.loadtxt(fso2); xs, ys = a[::5, 0], a[::5, 1]; s_ = FW / 2.3548
so2 = np.array([np.sum(ys * np.exp(-0.5 * ((xs - w) / s_) ** 2)) / np.sum(np.exp(-0.5 * ((xs - w) / s_) ** 2)) if xs.min() + 5 < w < xs.max() - 5 else np.nan for w in lam])
win = (lam >= 285) & (lam <= 312)
x = (lam - 298) / 15.0
def smooth_part(v, k):  # cubic fitted to v over mask k
    c = np.polyfit(x[k], v[k], 3); return np.polyval(c, x)
so2_smooth = smooth_part(so2, win); so2_band = so2 - so2_smooth
NULL = os.environ.get('NULL', 'none')   # null tests: deliberately wrong band templates
if NULL.startswith('shift'):
    dl = float(NULL[5:]); o = np.argsort(lam); so2s = np.interp(lam + dl, lam[o], so2[o]); so2_band = so2s - smooth_part(so2s, win)
elif NULL == 'mirror':
    b = so2_band.copy(); b[win] = b[win][::-1]; so2_band = b
rows = []
for f in files:
    h = fits.open(f); d = h[0].data.astype(float); fl = h[1].data
    d[(fl >= 1) & (fl <= 4)] = np.nan
    ti = h[2].data['ALL_TI'].astype(float); g = h[5].data
    s = np.nanmean(d, axis=0)[:, sel] / ti[:, None]
    nb = 20; n = (s.shape[0] // nb) * nb
    S = np.nanmean(s[:n].reshape(-1, nb, s.shape[1]), axis=1)
    inc = g['SOLARINCIDENCE'][:n].reshape(-1, nb).mean(1); emi = g['ANGLENORMALOBSERVER'][:n].reshape(-1, nb).mean(1)
    lat = g['LAT'][:n].reshape(-1, nb).mean(1)
    ok = np.all(np.isfinite(S[:, win]) & (S[:, win] > 0), axis=1) & (inc < 75)
    if ok.sum() < 10: continue
    L = np.log(S[ok][:, win]); mean = L.mean(0); R = L - mean
    dm = np.gradient(mean, lam[win])                                 # wavelength-shift term
    off = np.exp(-mean); off = off / off.mean()                      # additive count offset (stray light, dark residual): d ln S = c / S
    m = 1 / np.cos(np.radians(inc[ok])) + 1 / np.cos(np.radians(emi[ok]))
    for i in range(len(R)):
        M = np.vstack([x[win] ** 3, x[win] ** 2, x[win], np.ones(win.sum()), -so2_band[win] * 1e19, dm] + ([off] if USE_OFF else [])).T
        p, *_ = np.linalg.lstsq(M, R[i], rcond=None)
        resid = R[i] - M @ p
        # smooth darkening between 300-313 and 285-292 nm from the cubic, minus SO2's own smooth part
        cub = np.polyval(p[:4], x[win])
        lw = lam[win]
        tilt = cub[(lw > 300)].mean() - cub[(lw < 292)].mean()
        rows.append(dict(orbit=f.split('/')[-1][9:13], lat=float(lat[ok][i]), m=float(m[i]), N=float(p[4]),
                         shift=float(p[5]), tilt=float(tilt), rms=float(np.sqrt(np.mean(resid ** 2))), off=float(p[6]) if USE_OFF else 0.0))
N = np.array([r['N'] for r in rows]); T = np.array([r['tilt'] for r in rows]); rms = np.array([r['rms'] for r in rows])
orb = np.array([r['orbit'] for r in rows]); lat = np.array([r['lat'] for r in rows])
# SO2 alone predicts a smooth tilt of -dN * (smooth sigma(300-313) - smooth sigma(285-292)) for a column change dN
lw = lam[win]; ss = so2_smooth[win] * 1e19
k_so2 = -(ss[lw > 300].mean() - ss[lw < 292].mean())
# within-orbit regression of tilt on N (both relative to orbit means)
dN = N.copy(); dT = T.copy()
for o in np.unique(orb):
    k = orb == o; dN[k] -= N[k].mean(); dT[k] -= T[k].mean()
slope = np.polyfit(dN, dT, 1)[0]
# bootstrap by orbit
rng = np.random.default_rng(2); U = np.unique(orb); bs = []
for _ in range(500):
    pick = rng.choice(U, len(U)); idx = np.concatenate([np.where(orb == o)[0] for o in pick])
    bs.append(np.polyfit(dN[idx], dT[idx], 1)[0])
lo, hi = np.percentile(bs, [2.5, 97.5])
# smooth tilt variance not explained by SO2
resT = dT - slope * dN
# SNR of SO2 band detection per spectrum: compare fitted N scatter to its formal error
out_d = dict(n=len(rows), n_orbits=len(U), so2_N_pct=np.percentile(N, [5, 50, 95]).tolist(),
             dN_std=float(dN.std()), rms_med=float(np.median(rms)), tilt_std=float(dT.std()),
             slope_tilt_per_N=float(slope), slope_ci95=[float(lo), float(hi)], so2_predicted_slope=float(k_so2),
             tilt_resid_std=float(resT.std()), corr=float(np.corrcoef(dN, dT)[0, 1]),
             rows=rows, lam=lw.tolist(), so2_band=(so2_band[win]).tolist(), so2_smooth=(so2_smooth[win]).tolist())
# formal error of N from residual rms and design
Mx = np.vstack([x[win] ** 3, x[win] ** 2, x[win], np.ones(win.sum()), -so2_band[win] * 1e19]).T  # approx (no shift/offset terms)
covN = np.linalg.inv(Mx.T @ Mx)[4, 4]
out_d['N_formal_err_med'] = float(np.median(rms) * np.sqrt(covN))
json.dump(out_d, open(out, 'w'))
print("offset term:", USE_OFF, " null:", NULL)
print(f"{len(rows)} spectra, {len(U)} orbits")
print(f"SO2 slant column from bands (1e19 x cm-2 units... i.e. N in 1e19 cm-2): 5/50/95% {np.round(out_d['so2_N_pct'],4)}; within-orbit scatter {dN.std():.4f}; formal error per spectrum {out_d['N_formal_err_med']:.4f}")
print(f"fit residual rms {np.median(rms):.4f}")
print(f"smooth tilt (300-313 minus 285-292 nm, ln units): within-orbit std {dT.std():.4f}")
print(f"tilt per unit SO2 column: observed {slope:+.3f} (95% {lo:+.3f} to {hi:+.3f}); SO2 alone predicts {k_so2:+.3f}; corr {out_d['corr']:+.2f}")
print(f"tilt scatter left after removing the SO2-correlated part: {resT.std():.4f}")
