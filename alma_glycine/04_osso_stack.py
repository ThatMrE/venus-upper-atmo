"""OSSO (cis-S2O2) search in the ACA cubes of 2018.1.00879.S, the project built to find it, with SO as a control.
Matched filter over every catalogued line inside the 11 windows: residual spectra (cubic baseline per window, line
positions masked) in units of the nominal disc continuum; model depth of line i = Neff * sigma_i, where sigma_i is the
peak cross-section (cm^2) at T for a Gaussian of FWHM FW, and Neff = N x (1 - Tex/Tb) is the column times the line
contrast against the continuum. Fitted Neff at velocity shift u; null distribution from |u| > 6 km/s; injections at
random shifts. Q(T) scaled from 300 K as a rigid rotor (T^1.5 for S2O2, T for SO).
REGION=template uses the continuum-weighted spectrum (corrects for the interferometer filtering a disc-wide line like the disc).
Usage: [REGION=template] python3 -I 04_osso_stack.py spectra.npz CATDIR results_osso.json"""
import sys, os, json, numpy as np
from numpy.polynomial import legendre as Lg
import os as _o; REG = _o.environ.get('REGION', 'whole disc'); z = np.load(sys.argv[1]); CAT = sys.argv[2]; C = 299792.458; NOM = float(z['NOM']); rng = np.random.default_rng(5)
spws = [str(s) for s in z['spws']]
def cat(tag):
    L = []
    for s in open(os.path.join(CAT, f'c{tag}.cat')):
        try: L.append((float(s[0:13]) * 1e6, float(s[21:29]), float(s[31:41]) * 1.4388))
        except ValueError: pass
    return np.array(L)
def sigma(L, T, fw, qexp):
    nu, lg, El = L.T; hk = 6.62607e-34 * nu / 1.380649e-23
    I = 10 ** lg * 1e-8 * (300 / T) ** qexp * np.exp(-El / T + El / 300) * (1 - np.exp(-hk / T)) / (1 - np.exp(-hk / 300))
    return I * 0.9394 / (fw / C * nu)
MOL = {'cis-OSSO': ('096501', 1.5, 230.0), 'SO': ('048501', 1.0, 190.0)}
lines = {m: cat(t) for m, (t, q, T) in MOL.items()}
allpos = []                                                           # mask every OSSO and SO line position
for m in lines: allpos += list(lines[m][:, 0])
allpos = np.array(allpos)
res, sd, nus = {}, {}, {}
for s in spws:
    nu = z[s + '_nu']; y = z[s + '|' + REG] / NOM; x = (nu - nu.mean()) / np.ptp(nu) * 2
    near = np.zeros(nu.size, bool)
    for p in allpos[(allpos > nu.min() - 5e6) & (allpos < nu.max() + 5e6)]: near |= np.abs((nu - p) / p * C) < 2.0
    r = y - Lg.legval(x, Lg.legfit(x[~near], y[~near], 3))
    res[s], sd[s], nus[s] = r, r[~near].std(), nu
def matched(m, u, fw, extra=None):
    """Least-squares Neff for molecule m shifted by u km/s; box-averaged over +-fw/2 around each line."""
    tag, qx, T = MOL[m]; L = lines[m]; sg = sigma(L, T, fw, qx); num = den = 0.0; nl = 0
    for s in spws:
        nu = nus[s]; r = res[s] if extra is None else res[s] + extra[s]
        k = np.where((L[:, 0] > nu.min()) & (L[:, 0] < nu.max()))[0]
        for i in k:
            c = L[i, 0] * (1 - u / C); v = (c - nu) / c * C; b = np.abs(v) <= fw / 2
            if b.sum() < 2 or not (nu.min() < c < nu.max()): continue
            prof = np.exp(-4 * np.log(2) * (v[b] / fw) ** 2).mean()        # mean model profile in the box
            d = -r[b].mean(); e = sd[s] / np.sqrt(b.sum())
            a = sg[i] * prof; num += a * d / e ** 2; den += a ** 2 / e ** 2; nl += 1
    return (num / den, 1 / np.sqrt(den), nl) if den else (np.nan, np.nan, 0)
def model(m, Neff, u, fw):
    tag, qx, T = MOL[m]; L = lines[m]; sg = sigma(L, T, fw, qx); out = {}
    for s in spws:
        nu = nus[s]; d = np.zeros(nu.size)
        for i in np.where((L[:, 0] > nu.min() - 2e7) & (L[:, 0] < nu.max() + 2e7))[0]:
            c = L[i, 0] * (1 - u / C); d -= Neff * sg[i] * np.exp(-4 * np.log(2) * (((c - nu) / c * C) / fw) ** 2)
        out[s] = d
    return out
O = {}
for m in MOL:
    tag, qx, T = MOL[m]; L = lines[m]
    inband = [(s, L[i, 0], sigma(L[i:i + 1], T, 1.0, qx)[0]) for s in spws for i in np.where((L[:, 0] > nus[s].min()) & (L[:, 0] < nus[s].max()))[0]]
    O[m] = dict(T=T, lines_in_band=len(inband), strongest=sorted([(s, f / 1e9, sg) for s, f, sg in inband], key=lambda t: -t[2])[:6])
    for fw in (0.5, 1.0, 2.0):
        N0, e0, n0 = matched(m, 0.0, fw)
        U = np.array([u for u in np.arange(-25, 25.01, 0.5) if abs(u) > 6])
        null = np.array([matched(m, u, fw)[0] / matched(m, u, fw)[1] for u in U]); null = null[np.isfinite(null)]
        scale = null.std()                                            # empirical SNR scale (ripple inflates formal errors)
        inj = {}
        for k in (1, 2, 3, 5):
            det = []
            for _ in range(60):
                u = rng.choice([-1, 1]) * rng.uniform(8, 20); Ni = k * e0 * scale
                N1, e1, _ = matched(m, u, fw, model(m, Ni, u, fw)); det.append(N1 / e1 / scale > 3)
            inj[str(k)] = float(np.mean(det))
        lim = 3 * e0 * scale
        O[m][f'fw{fw}'] = dict(Neff=float(N0), err_formal=float(e0), snr=float(N0 / e0 / scale), lines_used=n0, null_sd_formal=float(scale),
                               null_fp3=float(np.mean(np.abs(null) / scale > 3)), limit3=float(lim), inj_det_at_k_sigma=inj)
        print(f"{m:8s} FWHM {fw:.1f} km/s: {n0} lines | Neff {N0:+.2e} cm^-2, SNR {N0/e0/scale:+.1f} (null scaled by {scale:.2f}) | 3-sigma limit Neff < {lim:.1e} | injected at 3/5 sigma found {inj['3']:.2f}/{inj['5']:.2f}")
    print('   strongest in-band lines (spw, GHz, sigma_peak at FWHM 1 km/s):', ', '.join(f'{s} {f:.4f} {sg:.1e}' for s, f, sg in O[m]['strongest'][:4]))
# convert: N = Neff / (1 - Tex/Tb)
for m, Tex in (('cis-OSSO', 230.0), ('SO', 190.0)):
    lim = O[m]['fw1.0']['limit3']
    O[m]['N_limit_by_contrast'] = {f'Tb {Tb:.0f} K': float(lim / (1 - Tex / Tb)) for Tb in (250.0, 300.0, 350.0)}
    print(f"{m}: 3-sigma column limit (FWHM 1 km/s, Tex {Tex:.0f} K) for continuum Tb 250/300/350 K: " + ', '.join(f'{v:.1e}' for v in O[m]['N_limit_by_contrast'].values()))
# scans and stacked spectra for the figure (FWHM 1 km/s)
for m in MOL:
    sc = O[m]['fw1.0']['null_sd_formal']; U = np.arange(-25, 25.01, 0.25); S_ = []
    for u in U:
        N_, e_, _ = matched(m, u, 1.0); S_.append(N_ / e_ / sc)
    tag, qx, T = MOL[m]; L = lines[m]; sg = sigma(L, T, 1.0, qx); V = np.arange(-15, 15.01, 0.25); num = np.zeros(V.size); den = np.zeros(V.size)
    for s in spws:
        nu = nus[s]
        for i in np.where((L[:, 0] > nu.min()) & (L[:, 0] < nu.max()))[0]:
            v = (L[i, 0] - nu) / L[i, 0] * C; o = np.argsort(v); ok = (V > v.min()) & (V < v.max())
            ri = np.interp(V, v[o], -res[s][o]); w = sg[i] / sd[s] ** 2
            num[ok] += w * ri[ok] / sg[i] * sg[i]; den[ok] += w * sg[i]
    O[m]['scan_u'] = U.tolist(); O[m]['scan_snr'] = [float(x) for x in S_]; O[m]['stack_v'] = V.tolist(); O[m]['stack_Neff'] = (num / np.where(den > 0, den, np.nan)).tolist()
json.dump(O, open(sys.argv[3], 'w'), indent=1)
