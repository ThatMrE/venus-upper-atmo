"""Post hoc estimate: (1) dye absorption strength anchored on measured protonated crotonaldehyde and TD-DFT oscillator
strengths; (2) Arrhenius extrapolation of glycolic acid colour formation to cloud temperatures.
Usage: python3 -I glycolic_cold.py <repo_root> <out_dir>"""
import sys, json, numpy as np
root, out = sys.argv[1], sys.argv[2]
R = 8.314
# (1) absorption strength
f = {n: json.load(open(f'{root}/venus_uv_osso/enal_tddft/enal_n{n}_q1.json'))['f'][0] for n in (1, 2, 3, 4)}
wl = {n: json.load(open(f'{root}/venus_uv_osso/enal_tddft/enal_n{n}_q1.json'))['wl_nm'][0] for n in (1, 2, 3, 4)}
eps_n1_meas = 20400.0  # protonated crotonaldehyde in H2SO4, 256 nm (Brenninger 2018 Scheme 20, Zalewski and Dunn data)
anch = {n: eps_n1_meas * f[n] / f[1] for n in f}  # same band width in wavenumber assumed
def eps_from_f(fv, fwhm_cm):  # Gaussian band: f = 4.32e-9 * 1.064 * eps_max * fwhm
    return fv / (4.32e-9 * 1.064 * fwhm_cm)
direct = {n: (eps_from_f(f[n], 6000), eps_from_f(f[n], 4500)) for n in f}
a375 = 1278.0; C_avail = 1.4e-4
need = {}
for n, nc in ((2, 6), (3, 8)):
    for label, e in (('anchored', anch[n]), ('tddft_broad', direct[n][0]), ('tddft_narrow', direct[n][1])):
        conc = a375 / e
        need[f'n{n}_{label}'] = dict(eps=e, conc_M=conc, carbon_M=conc * nc, gap=conc * nc / C_avail)
# (2) Arrhenius: Spacek et al. 2026 summarise colour formation from glycolic acid in H2SO4 as
# "weeks at room temperature, hours at 100 C" (lab: 10 to 100 mM in 85 wt%).
cases = []
for t298_days in (7, 28):
    for t373_h in (2, 24):
        k_ratio = (t298_days * 24) / t373_h
        Ea = R * np.log(k_ratio) / (1 / 298.15 - 1 / 373.15)
        times = {T: t298_days * np.exp(Ea / R * (1 / T - 1 / 298.15)) for T in (250, 263, 270, 280, 300)}
        cases.append(dict(t298_days=t298_days, t373_h=t373_h, Ea_kJ=Ea / 1e3, days_at_T=times))
res = dict(f=f, wl_nm=wl, eps_anchored=anch, eps_tddft_6000_4500=direct, need=need, arrhenius=cases,
           notes='colour time at lab concentration; a second-order step at 0.1 to 1 mM would be 10 to 1000 times slower')
json.dump(res, open(f'{out}/dye_eps_glycolic_cold.json', 'w'), indent=1)
for k, v in need.items(): print(k, {a: f'{b:.3g}' for a, b in v.items()})
for c in cases: print(f"t298 {c['t298_days']} d, t373 {c['t373_h']} h: Ea {c['Ea_kJ']:.0f} kJ/mol;", {T: f'{d:.0f} d' for T, d in c['days_at_T'].items()})
