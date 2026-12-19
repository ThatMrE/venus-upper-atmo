"""Copy of 13_layered_rt.py with temperature-dependent OSSO cross sections (cloud_conditions/03_osso_spectra.py) added as
absorber options, plus the Frandsen et al. 2016 Lorentzian (CC3 positions and f, FWHM 0.6 eV) for comparison.
The RT model and fit are unchanged. Column: N = tau_abs_peak / max(sigma_cis + sigma_trans) (per isomer, cis:trans 1:1
per molecule as in 13), i.e. the absorber column inside the chosen layer.

Original docstring of 13:
Layered radiative-transfer fit of the MESSENGER VIRS mean dayside spectrum (300 to 700 nm) with each absorber
candidate placed at a chosen height, in place of the Beer-Lambert-plus-continuum fits of scripts 03 and 05.
Model (two-stream, diffuse, delta-Eddington scaled; layers added from the top):
  1. CO2 Rayleigh above the cloud tops, tau_R = 0.015 (365/lambda)^4, omega 1, g 0
  2. upper haze, tau_h free (0 to 2), omega 1, g 0.7
  3. upper cloud, tau 10 (scattering), g 0.75
  4. lower cloud, semi-infinite, co-albedo eps free (wavelength-flat darkening)
  absorber column N (per candidate cross section) placed in the haze (2), the upper cloud (3) or the lower cloud (4).
  I/F = c exp(a x) x R_total, x = (lambda - 500)/100; c and a free (photometry, calibration tilt), matching the
  linear continuum term of the empirical fits.
Fit: least squares in ln(I/F) over 300 to 700 nm; parameters c, a, tau_h, eps, N (N >= 0).
Compared: the calculated cis+trans OSSO pair (fixed 1:1 per molecule), each ferric chloride laboratory spectrum, and
the Perez-Hoyos 2018 empirical absorber, against the empirical fits of scripts 03 and 05.
Usage: python3 -I 14_layered_rt_osso_T.py refl.npz results.json results_iron.json osso_xs_T.npz out.json"""
import sys, json, numpy as np
from scipy.optimize import least_squares
d = np.load(sys.argv[1]); R = json.load(open(sys.argv[2])); I = json.load(open(sys.argv[3])); X = np.load(sys.argv[4]); OUT = sys.argv[5]
wl = np.array(R['wl']); y = np.log(np.where(d['mean_IF'] > 0, d['mean_IF'], np.nan)); fit = (wl > 300) & (wl < 700) & np.isfinite(y)
def layer(tau, w, g):
    w = np.clip(w, 0, 1 - 1e-9); f = g * g; tau = tau * (1 - w * f); w = w * (1 - f) / (1 - w * f); g = (g - f) / (1 - f)
    k = 2 * np.sqrt((1 - w) * (1 - w * g)); rinf = (np.sqrt(1 - w * g) - np.sqrt(1 - w)) / (np.sqrt(1 - w * g) + np.sqrt(1 - w))
    e = np.exp(-k * tau); Rl = rinf * (1 - e * e) / (1 - rinf ** 2 * e * e); Tl = (1 - rinf ** 2) * e / (1 - rinf ** 2 * e * e)
    return Rl, Tl
def semi(w, g):
    w = np.clip(w, 0, 1 - 1e-9); f = g * g; w = w * (1 - f) / (1 - w * f); g = (g - f) / (1 - f)
    return (np.sqrt(1 - w * g) - np.sqrt(1 - w)) / (np.sqrt(1 - w * g) + np.sqrt(1 - w))
def add(R1, T1, R2): return R1 + T1 * T1 * R2 / (1 - R1 * R2)
def model(p, sig, where):
    lc, th, le, lN, a = p; c, eps, N = np.exp(lc), np.exp(le), np.exp(lN); ta = N * sig
    tR = 0.015 * (365 / wl) ** 4
    def lay(ts, g, absorb): tt = ts + (ta if absorb else 0); return layer(tt, ts / tt, g)
    Rb = semi(1 - eps - (ta / 10.0 if where == 'lower' else 0), 0.75)
    R3, T3 = lay(10.0, 0.75, where == 'upper'); Rt = add(R3, T3, Rb)
    th = max(th, 1e-6); R2, T2 = lay(th, 0.7, where == 'haze'); Rt = add(R2, T2, Rt)
    R1, T1 = layer(tR, np.ones_like(wl), 0.0); Rt = add(R1, T1, Rt)
    return np.log(c * Rt) + a * (wl - 500) / 100
def fitone(sig, where):
    sig = np.clip(np.nan_to_num(sig), 0, None); s = sig / max(sig[fit].max(), 1e-30)
    best = None
    for lN in (-6, -3, -1, 0.5):
        for th in (0.05, 0.5):
            r = least_squares(lambda p: (model(p, s, where) - y)[fit], [0.0, th, np.log(1e-3), lN, 0.0],
                              bounds=([-5, 0, np.log(1e-7), -15, -2], [5, 2, np.log(0.2), 6, 2]))
            if best is None or r.cost < best.cost: best = r
    rms = float(np.sqrt(np.mean(best.fun ** 2))); p = best.x
    return dict(rms=rms, tau_haze=float(p[1]), eps=float(np.exp(p[2])), tau_abs_peak=float(np.exp(p[3])), c=float(np.exp(p[0])), tilt=float(p[4]))
cand = {'cis+trans OSSO (calculated)': np.array(R['sigma']['cis']) + np.array(R['sigma']['trans'])}
HC = 1239.842; C16 = 1.0976e-16
def lor(lam0, f, G=0.6): E = HC / wl; return C16 * f * (G / 2 / np.pi) / ((E - HC / lam0) ** 2 + (G / 2) ** 2)
cand['cis+trans OSSO (Frandsen 2016 Lorentzian 0.6 eV)'] = lor(316.0, 0.077) + lor(364.0, 0.074)
def onwl(v): return np.interp(wl, X['wl_nm'], v, left=0.0, right=0.0)
for T in ('0K', '230K', '300K', '230K_alt2020shift'):
    cand[f'cis+trans OSSO (this work, {T})'] = onwl(X['cis_' + T]) + onwl(X['trans_' + T])
for k, v in I['single'].items():
    if 'FeCl3, 12.2' in k or 'Perez' in k: cand[k] = np.array(v['sigma'])
emp = {'cis+trans OSSO (calculated)': I['osso']['cis+trans OSSO as calculated']['rms_mean']}
emp.update({k: I['single'][k]['rms_mean'] for k in cand if k in I['single']})
res = {}
base = fitone(np.zeros_like(wl) + 1e-30, 'upper'); res['no absorber'] = base
print('no absorber: rms %.4f' % base['rms'])
for k, s in cand.items():
    res[k] = {}
    for where in ('haze', 'upper', 'lower'):
        res[k][where] = fitone(s, where)
    b = min(res[k], key=lambda w: res[k][w]['rms'])
    for w_ in res[k]: res[k][w_]['column_per_isomer_cm2'] = res[k][w_]['tau_abs_peak'] / float(np.nanmax(np.clip(s, 0, None)[fit]))
    res[k]['sigma_peak_fit_range'] = float(np.nanmax(np.clip(s, 0, None)[fit])); res[k]['best'] = b
    print('%-45s rms haze %.4f upper %.4f lower %.4f | best %-5s tau_abs(peak) %.3f haze tau %.2f | empirical fit rms %.4f' %
          (k, res[k]['haze']['rms'], res[k]['upper']['rms'], res[k]['lower']['rms'], b, res[k][b]['tau_abs_peak'], res[k][b]['tau_haze'], emp.get(k, np.nan)))
    print('   best-layer column per isomer %.2e cm-2 (peak sigma %.2e)' % (res[k][b]['column_per_isomer_cm2'], res[k]['sigma_peak_fit_range']))
res['empirical_rms'] = emp
json.dump(res, open(OUT, 'w'), indent=1)
