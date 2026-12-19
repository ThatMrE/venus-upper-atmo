"""SPICAV UV below-320 nm test. Level 1A data are not radiometrically calibrated,
so only variations are used: within each orbit, ln(counts) minus the orbit mean
cancels the solar spectrum and instrument response. The pooled variations are
decomposed (PCA) and each spectrum is fitted with smooth terms + SO2 (banded) +
one candidate smooth absorber. If a ferric chloride (or OSSO) component varies
below 320 nm, adding it should reduce the misfit beyond SO2 alone.
Usage: python -I 08_spicav_contrast.py WAVECAL_JSON SO2_TXT FIG5_CSV CIS TRANS OUT_NPZ FITS..."""
import sys, csv, json, numpy as np
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d
wc, fso2, f5, fcis, ftrans, out = sys.argv[1:7]; files = sys.argv[7:]
W = json.load(open(wc)); lam_all = np.array(W['lam']); FW = W['fwhm']
sel = (lam_all > 205) & (lam_all < 313) & (np.arange(408) >= 9) & (np.arange(408) <= 392)
lam = lam_all[sel]
def conv(x, y):
    o = np.argsort(x); x, y = x[o], y[o]; s = FW / 2.3548
    return np.array([np.sum(y * np.exp(-0.5 * ((x - w) / s) ** 2)) / np.sum(np.exp(-0.5 * ((x - w) / s) ** 2)) if x.min() < w < x.max() else 0 for w in lam])
a = np.loadtxt(fso2); xs = a[::5, 0]; ys = a[::5, 1]           # Blackie 2011, 198 K (thinned 5x, still << PSF)
so2 = conv(xs, ys)
# SO2 below 212 nm is not in this file: restrict the fit window to >= 213 nm
r5 = list(csv.reader(open(f5, encoding='utf-8-sig')))[1:]
def col(i): return np.array([float(r[i]) if r[i] not in ('',) else np.nan for r in r5])
w5 = col(0); EPS = np.log(10) * 1000 / 6.02214e23
cand = {'FeCl3, 1.54 M HCl': conv(w5, col(13) * EPS), 'FeCl3, 4.15 M HCl': conv(w5, col(10) * EPS),
        'FeCl3, 12.2 M HCl': conv(w5, col(1) * EPS), 'ferric sulfate, 80.3 wt% H2SO4': conv(w5, col(16) * EPS)}
for lab, f in (('cis-OSSO', fcis), ('trans-OSSO', ftrans)):
    b = np.loadtxt(f); v = conv(b[:, 0], b[:, 1]); v[lam < b[:, 0].min()] = 0; cand[lab] = v
win = (lam >= 213)
spectra, meta = [], []
for f in files:
    h = fits.open(f); d = h[0].data.astype(float); fl = h[1].data
    d[(fl >= 1) & (fl <= 4)] = np.nan
    ti = h[2].data['ALL_TI'].astype(float)
    g = h[5].data; inc = g['SOLARINCIDENCE']; emi = g['ANGLENORMALOBSERVER']; lat = g['LAT']
    s = np.nanmean(d, axis=0)[:, sel] / ti[:, None]            # mean of 5 bands, per unit exposure
    nb = 20; n = (s.shape[0] // nb) * nb
    S = np.nanmean(s[:n].reshape(-1, nb, s.shape[1]), axis=1)
    m = 1 / np.cos(np.radians(inc[:n].reshape(-1, nb).mean(1))) + 1 / np.cos(np.radians(emi[:n].reshape(-1, nb).mean(1)))
    la = lat[:n].reshape(-1, nb).mean(1)
    ok = np.all(np.isfinite(S) & (S > 0), axis=1) & np.isfinite(m) & (m < 6)
    if ok.sum() < 10: continue
    Y = np.log(S[ok]); Y = Y - Y.mean(0)                        # remove orbit mean: solar, response, gain
    mm = m[ok] - m[ok].mean()
    spectra.append(Y); meta += [(f.split('/')[-1], mm[i], la[ok][i]) for i in range(ok.sum())]
Y = np.vstack(spectra); mm = np.array([x[1] for x in meta]); la = np.array([x[2] for x in meta])
print('spectra', Y.shape, 'orbits', len(spectra))
# remove gray offset and airmass trend (per wavelength)
A = np.vstack([np.ones(len(mm)), mm]).T
Yg = Y - Y[:, win].mean(1, keepdims=True)
cA, *_ = np.linalg.lstsq(A, Yg, rcond=None); Res = Yg - A @ cA
U, Sv, Vt = np.linalg.svd(Res[:, win], full_matrices=False)
varfrac = Sv ** 2 / np.sum(Sv ** 2)
print('PC variance fractions', np.round(varfrac[:5], 3))
x = (lam - 260) / 50
def fit(yv, extra):
    cols = [np.ones_like(lam), x, -so2 * 1e19] + [-e * 1e18 for e in extra]
    M = np.vstack(cols).T[win]; p, *_ = np.linalg.lstsq(M, yv[win], rcond=None)
    mdl = np.vstack(cols).T @ p; r = (yv - mdl)[win]
    return p, mdl, float(np.sqrt(np.mean(r ** 2)))
res = {'lam': lam.tolist(), 'win': win.tolist(), 'varfrac': varfrac[:6].tolist(), 'so2': so2.tolist(),
       'cand': {k: v.tolist() for k, v in cand.items()}, 'pcs': {}}
for k in range(3):
    pc = np.zeros_like(lam); pc[win] = Vt[k]
    if np.dot(pc[win], so2[win]) < 0: pc = -pc          # orient: more SO2 = more absorption (negative)
    pc = -pc
    base = fit(pc, [])
    r = {'spec': pc.tolist(), 'rms_so2_only': base[2], 'so2_coef': float(base[0][2]), 'model_so2_only': base[1].tolist(), 'cand': {}}
    for lab, v in cand.items():
        p, mdl, rms = fit(pc, [v]); r['cand'][lab] = {'rms': rms, 'coef': float(p[3]), 'model': mdl.tolist()}
    res['pcs'][f'PC{k+1}'] = r
    print(f'PC{k+1} ({varfrac[k]*100:.1f}%): smooth+SO2 rms {base[2]:.4f} (SO2 coef {base[0][2]:+.3f})')
    for lab, v in r['cand'].items(): print(f'      + {lab:32s} rms {v["rms"]:.4f}  coef {v["coef"]:+.3f}')
# per-spectrum fits: how much does each candidate improve on SO2 alone, and with which sign?
per = {}
noise = np.std(np.diff(Res[:, win], axis=1), axis=1) / np.sqrt(2)
base_rms = np.array([fit(Res[i], [])[2] for i in range(len(Res))])
for lab, v in cand.items():
    cf, rr = [], []
    for i in range(len(Res)):
        p, _, rms = fit(Res[i], [v]); cf.append(p[3]); rr.append(rms)
    cf = np.array(cf); rr = np.array(rr)
    per[lab] = {'median_rms_gain': float(np.median(1 - rr / base_rms)), 'frac_positive': float(np.mean(cf > 0)),
                'coef_pct': np.percentile(cf, [16, 50, 84]).tolist()}
    print(f'per-spectrum {lab:32s} median rms gain {per[lab]["median_rms_gain"]*100:5.1f}%  positive amount in {per[lab]["frac_positive"]*100:4.0f}%  coef 16/50/84 {np.round(per[lab]["coef_pct"],3)}')
res['per'] = per; res['n_spectra'] = int(len(Res)); res['n_orbits'] = len(spectra); res['noise_med'] = float(np.median(noise))
res['base_rms_med'] = float(np.median(base_rms))
print('median per-spectrum rms smooth+SO2', np.median(base_rms).round(4), ' median pixel noise', np.median(noise).round(4))
json.dump(res, open(out, 'w'))
