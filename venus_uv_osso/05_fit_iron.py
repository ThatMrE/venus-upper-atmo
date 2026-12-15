"""Fit measured ferric chloride / ferric sulfate spectra (Egan et al. 2025,
Zenodo 10.5281/zenodo.15364165, CC BY 4.0) to the MESSENGER VIRS spectra,
with the same continuum model and targets as 03_fit_osso.py.
Molar absorptivity eps (L/mol/cm) -> cross-section per Fe: sigma = eps*ln(10)*1000/N_A.
Usage: python -I 05_fit_iron.py REFL_NPZ RESULTS_JSON FIG5_CSV FIG7_CSV OUT_JSON"""
import sys, csv, json, numpy as np
from scipy.optimize import nnls
refl, resj, f5, f7, out = sys.argv[1:6]
d = np.load(refl); R = json.load(open(resj))
wl = np.array(R['wl']); fit = (wl > 300) & (wl < 700)  # 300 nm: start of several lab spectra
pc1 = np.array(R['pc1_spec']); y = np.log(d['mean_IF'])
x = (wl - 500) / 100.0; ray = (500 / wl) ** 4
EPS2SIG = np.log(10) * 1000 / 6.02214e23
def rows(f):
    r = list(csv.reader(open(f, encoding='utf-8-sig'))); return r[0], r[1:]
def col(rr, i):
    v = []
    for row in rr:
        try: v.append(float(row[i]))
        except (ValueError, IndexError): v.append(np.nan)
    return np.array(v)
def onto(xs, ys, fw=5.0):
    k = np.isfinite(xs) & np.isfinite(ys); xs, ys = xs[k], ys[k]; o = np.argsort(xs); xs, ys = xs[o], ys[o]
    s = fw / 2.3548
    v = np.array([np.sum(ys * np.exp(-0.5 * ((xs - w) / s) ** 2)) / np.sum(np.exp(-0.5 * ((xs - w) / s) ** 2))
                  if xs.min() <= w <= xs.max() else 0.0 for w in wl])
    return v
h5, r5 = rows(f5); h7, r7 = rows(f7)
w5 = col(r5, 0)
shapes = {}
for i, lab in ((13, 'FeCl3, 1.54 M HCl'), (10, 'FeCl3, 4.15 M HCl'), (1, 'FeCl3, 12.2 M HCl'),
               (16, 'ferric sulfate, 80.3 wt% H2SO4'), (28, 'ferric sulfate, 73.1 wt% H2SO4')):
    shapes[lab] = onto(w5, col(r5, i)) * EPS2SIG          # cm2 per Fe
w7 = col(r7, 12)
for i, lab in ((13, 'Egan mixed sample, day 1 (82% chloride)'), (14, 'Egan fitted chloride part, day 1'), (15, 'Egan mixed sample, day 18')):
    shapes[lab] = onto(w7, col(r7, i)) * 1e-17            # normalised: arbitrary units
ph = onto(col(r7, 0), col(r7, 1)) * 1e-17
shapes['Perez-Hoyos 2018 absorber (MESSENGER-derived)'] = ph

def solve(yv, absorbers, signed):
    base = [np.ones_like(wl), x, ray]
    cols = base + [-a * 1e17 for a in absorbers]
    M = np.vstack(cols).T[fit]; yy = yv[fit]
    # absorber amounts are held >= 0 in every fit (PC1 is oriented so more absorber = negative)
    nb = 3; M2 = np.hstack([M[:, :nb], -M[:, :nb], M[:, nb:]]); q, _ = nnls(M2, yy)
    p = np.concatenate([q[:nb] - q[nb:2 * nb], q[2 * nb:]])
    mdl = np.vstack(cols).T @ p
    return p[3:] * 1e17, mdl, float(np.sqrt(np.mean((yv - mdl)[fit] ** 2)))
res = {'single': {}, 'pairs': {}}
for lab, s in shapes.items():
    Np, mp, rp = solve(pc1, [s], True); Nm, mm, rm = solve(y, [s], False)
    res['single'][lab] = {'rms_pc1': rp, 'rms_mean': rm, 'N_mean': float(Nm[0]), 'model_pc1': mp.tolist(), 'model_mean': mm.tolist(),
                          'sigma': s.tolist(), 'units': 'cm2 per Fe' if ('FeCl3' in lab or 'sulfate' in lab) else 'normalised'}
pairs = [('FeCl3, 1.54 M HCl', 'ferric sulfate, 80.3 wt% H2SO4'), ('FeCl3, 4.15 M HCl', 'ferric sulfate, 80.3 wt% H2SO4'),
         ('FeCl3, 12.2 M HCl', 'ferric sulfate, 80.3 wt% H2SO4'), ('FeCl3, 1.54 M HCl', 'FeCl3, 12.2 M HCl')]
for a, b in pairs:
    Np, mp, rp = solve(pc1, [shapes[a], shapes[b]], True); Nm, mm, rm = solve(y, [shapes[a], shapes[b]], False)
    res['pairs'][a + ' + ' + b] = {'rms_pc1': rp, 'rms_mean': rm, 'coef_pc1': Np.tolist(), 'N_mean': Nm.tolist(), 'model_pc1': mp.tolist()}
def gauss(c, fw): return np.exp(-0.5 * ((wl - c) / (fw / 2.3548)) ** 2) * 1e-17
osso = {'cis+trans OSSO as calculated': [np.array(R['sigma']['cis']), np.array(R['sigma']['trans'])],
        'cis+trans OSSO, bands 1.5x broader': [np.array(R['mean_broad15']['sigma_cis']), np.array(R['mean_broad15']['sigma_trans'])]}
res['osso'] = {}
for lab, ss in osso.items():
    Np, mp, rp = solve(pc1, ss, True); Nm, mm, rm = solve(y, ss, False)
    res['osso'][lab] = {'rms_pc1': rp, 'rms_mean': rm, 'coef_pc1': Np.tolist(), 'N_mean': Nm.tolist(), 'model_pc1': mp.tolist()}
best = None
for c in np.arange(280, 431, 5):
    for fw in np.arange(40, 241, 10):
        o = solve(pc1, [gauss(c, fw)], True)
        if best is None or o[2] < best[2]: best = (o[0], o[1], o[2], c, fw)
res['gauss'] = {'rms_pc1': best[2], 'center': float(best[3]), 'fwhm': float(best[4]), 'model_pc1': best[1].tolist(),
                'rms_mean': solve(y, [gauss(best[3], best[4])], False)[2]}
res['none'] = {'rms_pc1': solve(pc1, [], True)[2], 'rms_mean': solve(y, [], False)[2]}
ref = {k: (v['rms_pc1'], v['rms_mean']) for k, v in res['osso'].items()}
ref[f"one Gaussian band ({res['gauss']['center']:.0f} nm, FWHM {res['gauss']['fwhm']:.0f})"] = (res['gauss']['rms_pc1'], res['gauss']['rms_mean'])
ref['no absorber'] = (res['none']['rms_pc1'], res['none']['rms_mean'])
res['reference'] = ref
# where does each shape miss? band residuals on PC1
bands = ((290, 330), (330, 400), (400, 440), (440, 560))
for lab, v in list(res['single'].items()):
    rr = pc1 - np.array(v['model_pc1']); v['band_resid'] = {f'{lo}-{hi}': float(rr[(wl > lo) & (wl < hi)].mean()) for lo, hi in bands}
json.dump(res, open(out, 'w'))
print(f"{'shape':52s} rms PC1   rms mean   N_eff (per cm2, mean spectrum)")
for k, (a, b) in ref.items(): print(f'{k:52s} {a:.4f}    {b:.4f}')
for k, v in res['single'].items():
    n = f"{v['N_mean']:.2e} Fe" if v['units'] == 'cm2 per Fe' else ''
    print(f"{k:52s} {v['rms_pc1']:.4f}    {v['rms_mean']:.4f}   {n}   ", {b: round(r, 4) for b, r in v['band_resid'].items()})
for k, v in res['pairs'].items():
    print(f"{k:52s} {v['rms_pc1']:.4f}    {v['rms_mean']:.4f}   N mean {np.array(v['N_mean'])}  PC1 coef {np.array(v['coef_pc1'])}")

# ---------- deep-cloud mode ----------
# In a semi-infinite, nearly conservative cloud, ln R falls roughly as sqrt(1 - omega),
# i.e. as sqrt(absorber absorption), not linearly. So test sqrt(sigma) shapes too.
# For two-component mixtures sqrt(a*s1 + b*s2) is scanned over the mixing fraction.
def sq(v): return np.sqrt(np.clip(v, 0, None) / np.max(v)) * 1e-17
res['deep'] = {}
cands = dict(shapes)
cands['cis+trans OSSO as calculated'] = None; cands['cis+trans OSSO, bands 1.5x broader'] = None
for lab in cands:
    if lab in osso:
        a, b = [s / s.max() for s in osso[lab]]
        best = min(((solve(pc1, [sq(f * a + (1 - f) * b)], True)[2], f) for f in np.linspace(0, 1, 21)))
        rp, frac = best; mp = solve(pc1, [sq(frac * a + (1 - frac) * b)], True)[1]
    else:
        _, mp, rp = solve(pc1, [sq(cands[lab])], True); frac = None
    res['deep'][lab] = {'rms_pc1': rp, 'model_pc1': mp.tolist(), 'cis_fraction_of_peak_norm': frac}
best = None
for c in np.arange(280, 431, 5):
    for fw in np.arange(40, 301, 10):
        o = solve(pc1, [sq(gauss(c, fw))], True)
        if best is None or o[2] < best[0]: best = (o[2], c, fw, o[1])
res['deep']['one Gaussian band'] = {'rms_pc1': best[0], 'center': float(best[1]), 'fwhm': float(best[2]), 'model_pc1': best[3].tolist()}
best = None
for f in np.linspace(0, 1, 21):  # chloride + sulfate mixtures in deep mode
    for cl in ('FeCl3, 1.54 M HCl', 'FeCl3, 4.15 M HCl', 'FeCl3, 12.2 M HCl'):
        s1 = shapes[cl] / shapes[cl].max(); s2 = shapes['ferric sulfate, 80.3 wt% H2SO4'] / shapes['ferric sulfate, 80.3 wt% H2SO4'].max()
        o = solve(pc1, [sq(f * s1 + (1 - f) * s2)], True)
        if best is None or o[2] < best[0]: best = (o[2], cl, f, o[1])
res['deep']['best chloride + sulfate mix'] = {'rms_pc1': best[0], 'chloride': best[1], 'chloride_fraction_of_peak_norm': best[2], 'model_pc1': best[3].tolist()}
json.dump(res, open(out, 'w'))
print('\nDEEP-CLOUD MODE (ln R ~ sqrt of absorption), rms on PC1:')
for k, v in sorted(res['deep'].items(), key=lambda kv: kv[1]['rms_pc1']):
    extra = {kk: vv for kk, vv in v.items() if kk not in ('rms_pc1', 'model_pc1') and vv is not None}
    print(f"  {k:52s} {v['rms_pc1']:.4f}  {extra if extra else ''}")
