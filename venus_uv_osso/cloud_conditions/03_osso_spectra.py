"""Build temperature-dependent nuclear-ensemble cross sections of cis- and trans-OSSO from 02_osso_ensemble_td.py output.
Temperature: the geometries were drawn at proposal widths (T_p); each target temperature T (0, 230, 300 K) gets
importance weights w = prod_k N(Q_k; s_k(T)) / N(Q_k; s_k(T_p)), s_k^2(T) = (hbar / 2 omega_k) coth(hbar omega_k / 2kT).
Using the same geometries for every T removes sampling noise from the T differences.
Cross section (Crespo-Otero and Barbatti 2012 form):
  sigma(E) = (pi e^2 hbar / 2 m_e c eps0) / E * sum_i w_i sum_j dE_ij f_ij g(E - dE_ij),  constant = 1.0976e-16 cm2 eV,
  g = normalized Gaussian, FWHM delta = 0.1 eV (the value used by Frandsen et al. 2020); 0.05 and 0.15 eV as checks.
Calibration: each isomer's energies are shifted so that the bright state at the equilibrium geometry sits at the CC3
value of Frandsen et al. 2016 (cis 316 nm, trans 364 nm); oscillator strengths are scaled by f_CC3 / f_TDDFT(eq)
(cis 0.077, trans 0.074) when the two differ by more than 20%. Both factors are recorded.
Usage: python3 03_osso_spectra.py osso_modes.json ens_cis ens_trans ../results.json out_prefix"""
import sys, json, numpy as np
fm, pc, pt, fres, outp = sys.argv[1:6]
M = json.load(open(fm)); R = json.load(open(fres))
C = 1.0976e-16; HC = 1239.842; KB_CM = 0.6950348
CC3 = {'cis': (316.0, 0.077), 'trans': (364.0, 0.074)}
ALT2020 = {'cis': 333.0, 'trans': 374.0}  # Frandsen 2020, EOM-CCSD at the CCSD(T) equilibrium geometry
TS = (0.0, 230.0, 300.0)
def var_Q(w, T): v0 = 16.8576 / w; return v0 if T <= 0 else v0 / np.tanh(w / (2 * KB_CM * T))
Eg = np.linspace(1.6, 6.5, 4901); wlo = np.arange(250, 601, 1.0)
def spec(E, F, wt, delta):
    s = delta / 2.3548; out = np.zeros_like(Eg)
    for e, f, ww in zip(E, F, wt):
        out += ww * np.sum((e * f)[None, :] * np.exp(-0.5 * ((Eg[:, None] - e[None, :]) / s) ** 2), axis=1) / (s * np.sqrt(2 * np.pi))
    return C / Eg * out / wt.sum()
def metrics(sg):
    win = (Eg > HC / 600) & (Eg < 5.5); i = np.argmax(np.where(win, sg, 0)); pk = sg[i]; h = pk / 2
    lo = i
    while lo > 0 and sg[lo] > h: lo -= 1
    hi = i
    while hi < len(Eg) - 1 and sg[hi] > h: hi += 1
    return dict(peak_eV=float(Eg[i]), peak_nm=float(HC / Eg[i]), peak_sigma=float(pk), fwhm_eV=float(Eg[hi] - Eg[lo]),
                fwhm_nm=float(HC / Eg[lo] - HC / Eg[hi]), half_red_nm=float(HC / Eg[lo]), half_blue_nm=float(HC / Eg[hi]))
summary = {'method': 'TDA CAM-B3LYP/' + M['basis'] + ' on Wigner ensembles; see docstring'}; xs = {'wl_nm': wlo}
rng = np.random.default_rng(1); NBOOT = int(sys.argv[6]) if len(sys.argv) > 6 else 200
for iso, pre in (('cis', pc), ('trans', pt)):
    meta = json.load(open(pre + '_meta.json')); rows = [json.loads(l) for l in open(pre + '.jsonl')]
    eq = [r for r in rows if r['i'] < 0][0]; rows = sorted([r for r in rows if r['i'] >= 0 and r['scf_ok']], key=lambda r: r['i'])
    w = np.array(M[iso]['freq_cm1']); Q = np.array([r['Q'] for r in rows])
    E = np.array([r['E_eV'] for r in rows]); F = np.array([r['f'] for r in rows])
    BIDX = [rng.integers(0, len(rows), len(rows)) for _ in range(NBOOT)]; BOOT = {}  # same resamples for every T (paired)
    Eeq, feq = np.array(eq['E_eV']), np.array(eq['f']); jb = int(np.argmax(np.where(HC / Eeq > 250, feq, 0)))
    lam_cc3, f_cc3 = CC3[iso]; shift = HC / lam_cc3 - Eeq[jb]; fr = f_cc3 / feq[jb]; fscale = fr if abs(fr - 1) > 0.2 else 1.0
    Es, Fs = E + shift, F * fscale
    S = {'n_geom': len(rows), 'n_td_not_converged': int(sum(not r['td_ok'] for r in rows)), 'T_proposal': meta['T_proposal'],
         'freq_cm1': w.tolist(), 'eq_bright_state': jb + 1, 'eq_E_eV_tddft': float(Eeq[jb]), 'eq_lambda_nm_tddft': float(HC / Eeq[jb]),
         'eq_f_tddft': float(feq[jb]), 'eq_all_states_nm': (HC / Eeq).tolist(), 'eq_all_f': feq.tolist(),
         'shift_eV': float(shift), 'f_ratio_cc3_over_tddft': float(fr), 'f_scale_applied': float(fscale), 'T': {}}
    for T in TS:
        lw = -0.5 * np.sum(Q ** 2 * (1 / var_Q(w, T) - 1 / var_Q(w, meta['T_proposal'])), axis=1) - 0.5 * np.sum(np.log(var_Q(w, T) / var_Q(w, meta['T_proposal'])))
        wt = np.exp(lw - lw.max()); ess = wt.sum() ** 2 / np.sum(wt ** 2)
        sg = spec(Es, Fs, wt, 0.1); m = metrics(sg)
        # bright-state statistics (state with max f at each geometry, 250 to 600 nm)
        jb_i = np.argmax(np.where(HC / Es > 250, Fs, 0), axis=1); eb = Es[np.arange(len(Es)), jb_i]
        mu = np.sum(wt * eb) / wt.sum(); sd = np.sqrt(np.sum(wt * (eb - mu) ** 2) / wt.sum())
        boot = []
        for k in BIDX[:NBOOT]:
            bm = metrics(spec(Es[k], Fs[k], wt[k], 0.1)); mb = np.sum(wt[k] * eb[k]) / wt[k].sum()
            bm['bright_fwhm_gauss_eV'] = 2.3548 * np.sqrt(np.sum(wt[k] * (eb[k] - mb) ** 2) / wt[k].sum()); bm['bright_mean_eV'] = mb; boot.append(bm)
        BOOT[T] = boot
        m['ess'] = float(ess); m['bright_mean_eV'] = float(mu); m['bright_mean_nm'] = float(HC / mu); m['bright_sd_eV'] = float(sd)
        m['bright_fwhm_gauss_eV'] = float(2.3548 * sd)
        m['boot_sd'] = {k: float(np.std([bb[k] for bb in boot])) for k in ('peak_nm', 'fwhm_eV', 'peak_sigma', 'bright_fwhm_gauss_eV', 'bright_mean_eV')}
        m['fwhm_eV_delta0.05'] = metrics(spec(Es, Fs, wt, 0.05))['fwhm_eV']; m['fwhm_eV_delta0.15'] = metrics(spec(Es, Fs, wt, 0.15))['fwhm_eV']
        S['T'][str(int(T))] = m
        xs[f'{iso}_{int(T)}K'] = np.interp(HC / wlo, Eg, sg)
        if T == 230.0:  # sensitivity: calibrate to the equilibrium EOM-CCSD value of Frandsen et al. 2020 instead of CC3 2016
            alt = HC / ALT2020[iso] - Eeq[jb]; S['alt_shift_eV_to_eomccsd2020'] = float(alt)
            sa = spec(E + alt, Fs, wt, 0.1); xs[f'{iso}_230K_alt2020shift'] = np.interp(HC / wlo, Eg, sa); S['alt_230K'] = metrics(sa)
        print(f"{iso} {int(T):3d} K: peak {m['peak_nm']:.1f}+/-{m['boot_sd']['peak_nm']:.1f} nm, sigma {m['peak_sigma']:.2e}, FWHM {m['fwhm_eV']:.3f}+/-{m['boot_sd']['fwhm_eV']:.3f} eV "
              f"({m['half_blue_nm']:.0f} to {m['half_red_nm']:.0f} nm), bright-state mean {m['bright_mean_nm']:.1f} nm sd {sd:.3f} eV, ESS {ess:.0f}/{len(Es)}")
    # Frandsen 2016 style Lorentzian (CC3 position and f, FWHM 0.6 eV), sigma = C f L(E)
    G = 0.6; L = (G / 2 / np.pi) / ((Eg - HC / lam_cc3) ** 2 + (G / 2) ** 2); sl = C * f_cc3 * L
    S['lorentzian_0.6eV'] = metrics(sl); xs[f'{iso}_lorentz2016'] = np.interp(HC / wlo, Eg, sl)
    # Frandsen 2020 ensemble (as used in 03/13), on the VIRS grid
    wv = np.array(R['wl']); sf = np.array(R['sigma'][iso]); k = np.argmax(np.where((wv > 250) & (wv < 600), sf, 0))
    above = np.where(sf > sf[k] / 2)[0]; S['frandsen2020_virs_grid'] = dict(peak_nm=float(wv[k]), peak_sigma=float(sf[k]))
    for T in ('230', '300'):
        a, b = S['T']['0'], S['T'][T]
        pb = {q: [bb[q] - b0[q] for bb, b0 in zip(BOOT[float(T)], BOOT[0.0])] for q in ('peak_nm', 'fwhm_eV', 'bright_fwhm_gauss_eV', 'bright_mean_eV')}
        S['T'][T]['change_vs_0K_paired_boot_sd'] = {q: float(np.std(v)) for q, v in pb.items()}
        S['T'][T]['change_vs_0K_bright'] = dict(dmean_eV=b['bright_mean_eV'] - a['bright_mean_eV'], dfwhm_gauss_eV=b['bright_fwhm_gauss_eV'] - a['bright_fwhm_gauss_eV'],
                                                 fwhm_gauss_ratio=b['bright_fwhm_gauss_eV'] / a['bright_fwhm_gauss_eV'])
        S['T'][T]['change_vs_0K'] = dict(dpeak_nm=b['peak_nm'] - a['peak_nm'], dpeak_eV=b['peak_eV'] - a['peak_eV'], dfwhm_eV=b['fwhm_eV'] - a['fwhm_eV'],
                                         fwhm_ratio=b['fwhm_eV'] / a['fwhm_eV'], peak_sigma_ratio=b['peak_sigma'] / a['peak_sigma'])
    for lam in (400, 450, 500):
        j = int(lam - 250); S.setdefault('wing_ratio_to_peak', {})[str(lam)] = {
            'this_work_230K': float(xs[f'{iso}_230K'][j] / S['T']['230']['peak_sigma']), 'lorentz_0.6eV': float(xs[f'{iso}_lorentz2016'][j] / S['lorentzian_0.6eV']['peak_sigma'])}
    summary[iso] = S
json.dump(summary, open(outp + '_summary.json', 'w'), indent=1)
np.savez(outp + '.npz', **xs)
keys = [k for k in xs if k != 'wl_nm']
with open(outp + '.csv', 'w') as fo:
    fo.write('# OSSO absorption cross sections, cm2 per molecule, 1 nm grid. Columns <isomer>_<T>K: this work (nuclear ensemble, TDA CAM-B3LYP, '
             'shifted to CC3 and f-scaled, see osso_xs_T_summary.json). <isomer>_lorentz2016: Frandsen et al. 2016 Lorentzian (CC3, FWHM 0.6 eV).\n')
    fo.write('wavelength_nm,' + ','.join(keys) + '\n')
    for j, lam in enumerate(wlo): fo.write(f'{lam:.0f},' + ','.join(f'{xs[k][j]:.4e}' for k in keys) + '\n')
