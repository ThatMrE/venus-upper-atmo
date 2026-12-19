"""Fit OSSO (cis, trans) absorption shapes to MESSENGER VIRS Venus spectra.
Two targets:
  (a) mean Lambert-normalised reflectance, ln(I/F/mu0)
  (b) the leading contrast spectrum: PC1 of ln(I/F) colour residuals across
      footprints, after removing an airmass trend. Variations in UV-absorber
      amount from place to place drive it, so its shape is the absorber's shape.
Model: ln R = a + b*x + c*(500/lam)^4 - sum_k N_k sigma_k(lam), N_k >= 0 for
absorbers (in (b) signs are free because PC sign is arbitrary).
Usage: python -I 03_fit_osso.py REFL_NPZ CIS_TXT TRANS_TXT SO2_TXT OUT_JSON"""
import sys, json, numpy as np
from scipy.optimize import nnls
refl, fcis, ftrans, fso2, out = sys.argv[1:6]
d = np.load(refl); wl = d['wl']
def conv(f, fw=5.0):
    a = np.loadtxt(f); x, y = a[:, 0], a[:, 1]; s = fw / 2.3548
    v = np.array([np.trapezoid(y * np.exp(-0.5 * ((x - w) / s) ** 2), x) / np.trapezoid(np.exp(-0.5 * ((x - w) / s) ** 2), x)
                  if (w > x.min() + 3 * s and w < x.max() - 3 * s) else 0.0 for w in wl])
    return v
sig = {'cis': conv(fcis), 'trans': conv(ftrans), 'SO2': conv(fso2)}
fit = (wl > 285) & (wl < 700)
x = (wl - 500) / 100.0
ray = (500 / wl) ** 4
def gauss(c, fw): return np.exp(-0.5 * ((wl - c) / (fw / 2.3548)) ** 2) * 1e-17

def solve(y, absorbers, w=None, signed=False):
    base = [np.ones_like(wl), x, ray]
    cols = base + [-absorbers[k] * 1e17 for k in absorbers]  # scaled: N in units of 1e17 cm-2
    M = np.vstack(cols).T[fit]; yy = y[fit]
    if w is not None: M = M * w[fit, None]; yy = yy * w[fit]
    if signed:
        p, *_ = np.linalg.lstsq(M, yy, rcond=None)
    else:
        # base terms free: split into +/- pairs for NNLS
        nb = len(base)
        M2 = np.hstack([M[:, :nb], -M[:, :nb], M[:, nb:]])
        q, _ = nnls(M2, yy); p = np.concatenate([q[:nb] - q[nb:2 * nb], q[2 * nb:]])
    model = np.vstack(cols).T @ p
    p = np.concatenate([p[:len(base)], p[len(base):] * 1e17])
    r = (y - model)[fit]
    return p, model, float(np.sqrt(np.mean(r ** 2)))

results = {}
# ---------- (a) mean spectrum ----------
y = np.log(d['mean_IF'])
def best_gauss(y, extra, signed=False):
    best = None
    for c in np.arange(280, 431, 5):
        for fw in np.arange(40, 241, 10):
            ab = dict(extra); ab['G'] = gauss(c, fw)
            p, mdl, rms = solve(y, ab, signed=signed)
            if best is None or rms < best[2]: best = (p, mdl, rms, c, fw)
    return best
models = {'continuum+SO2': {'SO2': sig['SO2']},
          'cis OSSO': {'SO2': sig['SO2'], 'cis': sig['cis']},
          'trans OSSO': {'SO2': sig['SO2'], 'trans': sig['trans']},
          'cis+trans OSSO': {'SO2': sig['SO2'], 'cis': sig['cis'], 'trans': sig['trans']}}
A = {}
for name, ab in models.items():
    p, mdl, rms = solve(y, ab)
    A[name] = {'rms': rms, 'N': {k: float(v) for k, v in zip(ab, p[3:])}, 'model': mdl.tolist()}
g = best_gauss(y, {'SO2': sig['SO2']})
A['generic Gaussian'] = {'rms': g[2], 'center': float(g[3]), 'fwhm': float(g[4]), 'N': {'SO2': float(g[0][3]), 'G': float(g[0][4])}, 'model': g[1].tolist()}
g2 = best_gauss(y, {'SO2': sig['SO2'], 'cis': sig['cis'], 'trans': sig['trans']})
A['cis+trans+Gaussian'] = {'rms': g2[2], 'center': float(g2[3]), 'fwhm': float(g2[4]),
                          'N': {'SO2': float(g2[0][3]), 'cis': float(g2[0][4]), 'trans': float(g2[0][5]), 'G': float(g2[0][6])}, 'model': g2[1].tolist()}
results['mean'] = A
# absorption that each OSSO-only fit leaves at 420-500 nm and 330-400 nm
# empirical absorber optical depth: continuum from the full model minus absorbers
p, mdl, _ = solve(y, {'SO2': sig['SO2'], 'cis': sig['cis'], 'trans': sig['trans'], 'G': gauss(g2[3], g2[4])})
cont = p[0] + p[1] * x + p[2] * ray
tau_obs = cont - y  # effective optical depth of everything absorbing
results['tau_obs'] = tau_obs.tolist()
results['cont'] = cont.tolist()
# ---------- (b) PC1 contrast spectrum ----------
Yn = d['Yn']; m = d['m']
Am = np.vstack([np.ones_like(m), m, m ** 2]).T
c, *_ = np.linalg.lstsq(Am, Yn, rcond=None)
R = Yn - Am @ c
Rf = R[:, fit]
U, S, Vt = np.linalg.svd(Rf - Rf.mean(0), full_matrices=False)
pc1 = np.zeros_like(wl); pc1[fit] = Vt[0]
if pc1[np.argmin(np.abs(wl - 360))] > 0: pc1 = -pc1   # dark-UV direction: more absorber = negative
results['pc_var_frac'] = (S ** 2 / np.sum(S ** 2))[:4].tolist()
B = {}
for name, ab in models.items():
    p, mdl, rms = solve(pc1, ab, signed=True)
    B[name] = {'rms': rms, 'coef': {k: float(v) for k, v in zip(ab, p[3:])}, 'model': mdl.tolist()}
gb = best_gauss(pc1, {'SO2': sig['SO2']}, signed=True)
B['generic Gaussian'] = {'rms': gb[2], 'center': float(gb[3]), 'fwhm': float(gb[4]), 'model': gb[1].tolist()}
results['pc1'] = B
results['pc1_spec'] = pc1.tolist()
# bootstrap the PC1 fit rms ratios over footprints
rng = np.random.default_rng(1)
boot = []
for _ in range(200):
    idx = rng.integers(0, len(m), len(m))
    Rb = Rf[idx]; _, _, Vb = np.linalg.svd(Rb - Rb.mean(0), full_matrices=False)
    v = np.zeros_like(wl); v[fit] = Vb[0]
    if v[np.argmin(np.abs(wl - 360))] > 0: v = -v
    r = {n: solve(v, ab, signed=True)[2] for n, ab in models.items()}
    r['G'] = solve(v, {'SO2': sig['SO2'], 'G': gauss(gb[3], gb[4])}, signed=True)[2]
    boot.append(r)
results['pc1_boot'] = {k: [float(np.percentile([b[k] for b in boot], q)) for q in (16, 50, 84)] for k in boot[0]}
results['wl'] = wl.tolist(); results['fit_mask'] = fit.tolist()
results['sigma'] = {k: v.tolist() for k, v in sig.items()}
json.dump(results, open(out, 'w'))
print('MEAN SPECTRUM rms of ln R residual (285-700 nm):')
for k, v in A.items(): print(f'  {k:22s} {v["rms"]:.4f}', {a: f'{b:.2e}' for a, b in v['N'].items()}, v.get('center', ''), v.get('fwhm', ''))
print('PC variance fractions', np.round(results['pc_var_frac'], 3))
print('PC1 rms:')
for k, v in B.items(): print(f'  {k:22s} {v["rms"]:.4f}', v.get('center', ''), v.get('fwhm', ''))
print('PC1 bootstrap rms 16/50/84', results['pc1_boot'])

# ---------- (c) allow calculated band positions to be off ----------
# TD-DFT excitation energies carry ~0.2-0.3 eV errors, so shift each isomer's
# cross-section rigidly in photon energy (independently) and broaden it.
def load(f): a = np.loadtxt(f); return a[:, 0], a[:, 1]
def shifted(f, dE, broad=1.0, fw=5.0):
    x, y = load(f); E = 1239.84 / x
    Ec = np.sum(E * y) / np.sum(y)
    E2 = Ec + (E - Ec) * broad + dE
    x2 = 1239.84 / E2; o = np.argsort(x2); x2, y2 = x2[o], y[o] / broad
    s = fw / 2.3548
    return np.array([np.trapezoid(y2 * np.exp(-0.5 * ((x2 - w) / s) ** 2), x2) / np.trapezoid(np.exp(-0.5 * ((x2 - w) / s) ** 2), x2)
                     if (w > x2.min() + 3 * s and w < x2.max() - 3 * s) else 0.0 for w in wl])
grid = np.round(np.arange(-0.4, 0.41, 0.05), 2)
cache_c = {(e, b): shifted(fcis, e, b) for e in grid for b in (1.0, 1.5)}
cache_t = {(e, b): shifted(ftrans, e, b) for e in grid for b in (1.0, 1.5)}
C = {}
for tgt, yv, sg in (('pc1', pc1, True), ('mean', y, False)):
    best = None
    for kc, sc in cache_c.items():
        for kt, st in cache_t.items():
            p, mdl, rms = solve(yv, {'SO2': sig['SO2'], 'cis': sc, 'trans': st}, signed=sg)
            if best is None or rms < best[0]: best = (rms, kc, kt, p, mdl)
    C[tgt] = {'rms': best[0], 'cis_dE_broad': list(best[1]), 'trans_dE_broad': list(best[2]),
              'N': [float(v) for v in best[3][3:]], 'model': best[4].tolist()}
    print(f'shifted cis+trans OSSO, {tgt}: rms {best[0]:.4f} cis dE,broad {best[1]} trans dE,broad {best[2]} N {np.array(best[3][3:])}')
results['shifted'] = C
# misfit by band for PC1
for name, mdl in (('cis+trans OSSO', B['cis+trans OSSO']['model']), ('shifted OSSO', C['pc1']['model']), ('Gaussian', B['generic Gaussian']['model'])):
    r = pc1 - np.array(mdl)
    for lo, hi in ((290, 330), (330, 400), (400, 440), (440, 560), (560, 700)):
        k = (wl > lo) & (wl < hi)
        print(f'  {name:16s} {lo}-{hi} nm mean resid {r[k].mean():+.4f}  rms {np.sqrt(np.mean(r[k]**2)):.4f}')
json.dump(results, open(out, 'w'))

# ---------- (d) rms vs allowed band-position error ----------
scan = []
for lim in (0.0, 0.1, 0.2, 0.3, 0.4):
    for common in (True, False):
        best = None
        for (ec, bc), sc in cache_c.items():
            for (et, bt), st in cache_t.items():
                if abs(ec) > lim + 1e-9 or abs(et) > lim + 1e-9: continue
                if common and (ec != et or bc != bt): continue
                rms = solve(pc1, {'SO2': sig['SO2'], 'cis': sc, 'trans': st}, signed=True)[2]
                if best is None or rms < best[0]: best = (rms, ec, bc, et, bt)
        scan.append({'lim_eV': lim, 'common_shift': common, 'rms': best[0], 'cis': [best[1], best[2]], 'trans': [best[3], best[4]]})
        print(f'  |dE|<={lim:.1f} eV common={common!s:5s} rms {best[0]:.4f}  cis {best[1]:+.2f}/{best[2]}  trans {best[3]:+.2f}/{best[4]}')
results['shift_scan'] = scan
results['gauss_pc1_rms'] = B['generic Gaussian']['rms']
json.dump(results, open(out, 'w'))

# ---------- (e) columns from the mean spectrum for the preferred OSSO shape ----------
sc, st = cache_c[(0.0, 1.5)], cache_t[(0.0, 1.5)]
p, mdl, rms = solve(y, {'SO2': sig['SO2'], 'cis': sc, 'trans': st})
cont = p[0] + p[1] * x + p[2] * ray
tau = cont - y
j365 = np.argmin(np.abs(wl - 365))
results['mean_broad15'] = {'rms': rms, 'N_SO2': float(p[3]), 'N_cis': float(p[4]), 'N_trans': float(p[5]), 'model': mdl.tolist(),
                           'tau_eff_365': float(tau[j365]), 'cont': cont.tolist(),
                           'sigma_cis': sc.tolist(), 'sigma_trans': st.tolist(), 'median_airmass': float(np.median(m))}
print(f'mean spectrum, calculated positions, 1.5x broadened: rms {rms:.4f}, N_eff cis {p[4]:.2e} trans {p[5]:.2e} cm-2, tau_eff(365) {tau[j365]:.2f}, median airmass {np.median(m):.2f}')
pb, mb, rb = solve(pc1, {'SO2': sig['SO2'], 'cis': sc, 'trans': st}, signed=True)
results['pc1_broad15'] = {'rms': rb, 'model': mb.tolist(), 'ratio_trans_to_cis': float(pb[5] / pb[4])}
print(f'PC1 with same shapes: rms {rb:.4f}, trans/cis column ratio {pb[5]/pb[4]:.2f}')
json.dump(results, open(out, 'w'))
