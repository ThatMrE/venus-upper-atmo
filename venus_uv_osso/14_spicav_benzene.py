"""Amendment 8E: benzene 1B2u band (235 to 265 nm) in SPICAV UV nadir spectra (Level 1A, as 09_spicav_doas.py).
Each orbit's mean ln spectrum is removed (solar spectrum, instrument response), so only within-orbit changes are
seen. Per 20 s binned spectrum: residual = cubic + SO2 band term + benzene band term (template minus its cubic)
+ wavelength-shift term + count offset. A benzene layer above the cloud tops gives a slant column that grows with
airmass m = 1/cos(inc) + 1/cos(emi); the vertical column is the within-orbit slope dN/dm (deviation from the
pre-registered 'mean column', which is zero by construction after removing orbit means).
Null templates: benzene shifted by +3 and -3 nm, and mirrored in the window.
Usage: python3 -I 14_spicav_benzene.py WAVECAL_JSON SO2_TXT BENZENE_TXT OUT_JSON FITS..."""
import sys, json
import numpy as np
from astropy.io import fits
wc, fso2, fbz, out = sys.argv[1:5]; files = sys.argv[5:]
W = json.load(open(wc)); lam_all = np.array(W['lam']); FW = W['fwhm']
px = np.arange(408); sel = (lam_all > 205) & (lam_all < 314) & (px >= 9) & (px <= 392); lam = lam_all[sel]
def rd(f):
    a = []
    for l in open(f, errors='replace'):
        p = l.replace(',', ' ').split()
        try: a.append([float(p[0]), float(p[1])])
        except (ValueError, IndexError): pass
    a = np.array(a); return a[np.argsort(a[:, 0])]
def conv(a, shift=0.0):
    xs, ys = a[:, 0] + shift, a[:, 1]; s_ = FW / 2.3548
    return np.array([np.sum(ys * np.exp(-0.5 * ((xs - w) / s_) ** 2)) / np.sum(np.exp(-0.5 * ((xs - w) / s_) ** 2))
                     if xs.min() + 5 < w < xs.max() - 5 else np.nan for w in lam])
so2 = conv(rd(fso2)[::5]); B = rd(fbz)
win = (lam >= 235) & (lam <= 265); x = (lam - 250) / 15.0
def band(v):
    c = np.polyfit(x[win], v[win], 3); return v - np.polyval(c, x)
so2b = band(so2)
tmpl = {'benzene': band(conv(B)), 'shift+3': band(conv(B, 3.0)), 'shift-3': band(conv(B, -3.0))}
mir = tmpl['benzene'].copy(); mir[win] = mir[win][::-1]; tmpl['mirror'] = mir
res = {k: [] for k in tmpl}; nspec = 0
for f in files:
    h = fits.open(f); d = h[0].data.astype(float); fl = h[1].data; d[(fl >= 1) & (fl <= 4)] = np.nan
    ti = h[2].data['ALL_TI'].astype(float); g = h[5].data
    s = np.nanmean(d, axis=0)[:, sel] / ti[:, None]; nb = 20; n = (s.shape[0] // nb) * nb
    S = np.nanmean(s[:n].reshape(-1, nb, s.shape[1]), axis=1)
    inc = g['SOLARINCIDENCE'][:n].reshape(-1, nb).mean(1); emi = g['ANGLENORMALOBSERVER'][:n].reshape(-1, nb).mean(1)
    ok = np.all(np.isfinite(S[:, win]) & (S[:, win] > 0), axis=1) & (inc < 75)
    if ok.sum() < 10: continue
    L = np.log(S[ok][:, win]); mean = L.mean(0); R = L - mean
    dm = np.gradient(mean, lam[win]); off = np.exp(-mean); off /= off.mean()
    m = 1 / np.cos(np.radians(inc[ok])) + 1 / np.cos(np.radians(emi[ok]))
    nspec += len(R)
    for k, t in tmpl.items():
        M = np.vstack([x[win] ** 3, x[win] ** 2, x[win], np.ones(win.sum()), -so2b[win] * 1e19, -t[win] * 1e17, dm, off]).T
        P = np.linalg.lstsq(M, R.T, rcond=None)[0]; Nb = P[5] * 1e17          # slant column change, molecules cm-2
        if np.ptp(m) < 0.2: continue
        slope = np.polyfit(m - m.mean(), Nb, 1)[0]
        res[k].append(dict(orbit=f.split('/')[-1][9:13], slope=float(slope), dm=float(np.ptp(m)), n=int(len(R))))
outd = {'n_spectra': nspec, 'peak_sigma_cm2': float(np.nanmax(conv(B)[win]))}
for k, v in res.items():
    sl = np.array([r['slope'] for r in v]); outd[k] = dict(n_orbits=len(sl), mean_vertical_column=float(sl.mean()),
                                                           se=float(sl.std(ddof=1) / np.sqrt(len(sl))), orbits=v)
b = outd['benzene']; z = b['mean_vertical_column'] / b['se']
nulls = max(abs(outd[k]['mean_vertical_column']) for k in ('shift+3', 'shift-3', 'mirror'))
det = z > 3 and nulls < abs(b['mean_vertical_column']) / 3
outd['verdict'] = 'detected' if det else 'not detected'
outd['ul3_vertical_column'] = float(max(b['mean_vertical_column'], 0) + 3 * b['se'])
print('%d spectra; benzene peak sigma (convolved) %.2e cm2' % (nspec, outd['peak_sigma_cm2']))
for k in tmpl: print('%-8s orbits %2d  vertical column %+.3e +- %.3e' % (k, outd[k]['n_orbits'], outd[k]['mean_vertical_column'], outd[k]['se']))
print('z = %.2f; verdict %s; 3 sigma upper limit %.2e cm-2' % (z, outd['verdict'], outd['ul3_vertical_column']))
json.dump(outd, open(out, 'w'), indent=1)
