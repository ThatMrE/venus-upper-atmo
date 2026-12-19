"""Amendment 5, step 1 (H2): minimum Fe column N_min = tau365 / sigma365(per Fe). tau365 floor from the layered fits
(results_layered.json, placements within 0.005 rms of each shape's best). Cross-sections: ours (results_iron.json)
and published values collected in research_notes/iron_uv_cross_sections.md (sources there). Where only a band-maximum
epsilon is known, it is used as an upper bound on epsilon(365) and flagged.
Usage: python3 -I 01_min_iron.py results_layered.json results_iron.json results.json out.json"""
import sys, json
import numpy as np
L = json.load(open(sys.argv[1])); I = json.load(open(sys.argv[2])); wl = np.array(json.load(open(sys.argv[3]))['wl'])
NA = 6.022e23; fit = (wl > 300) & (wl < 700); i365 = np.argmin(abs(wl - 365))
taus = {}
for k in ('FeCl3, 12.2 M HCl', 'Perez-Hoyos 2018 absorber (MESSENGER-derived)'):
    s = np.clip(np.nan_to_num(np.array(I['single'][k]['sigma'])), 0, None); r = s[i365] / s[fit].max()
    best = min(v['rms'] for v in L[k].values())
    for w, v in L[k].items():
        if v['rms'] <= best + 0.005: taus[f'{k} / {w}'] = v['tau_abs_peak'] * r
tau = min(taus.values()); print('accepted tau365:', {k: round(v, 3) for k, v in taus.items()}, '-> floor %.3f' % tau)
def eps2sig(e): return e * 2303 / NA          # M^-1 cm^-1 per Fe -> cm2 per Fe
# hematite small-particle absorption in a medium of index 1.43 (Rayleigh limit), per Fe atom
def rayleigh_per_fe(n, k, nFe, nm=1.43, lam=365e-7):
    m = complex(n, k) / nm; a = 6 * np.pi * nm / lam * ((m * m - 1) / (m * m + 2)).imag   # cm-1 per unit volume fraction
    return a / nFe
nFe_hem = 2 * 5.26 / 159.69 * NA; nFe_lim = 3.8 / 88.85 * NA
rows = [  # name, sigma365 per Fe (cm2), basis
    ('FeCl4- (ours, 12.2 M HCl)', I['single']['FeCl3, 12.2 M HCl']['sigma'][i365], 'measured at 365'),
    ('Fe(III) in 80.3 wt% H2SO4 (ours)', I['single']['ferric sulfate, 80.3 wt% H2SO4']['sigma'][i365], 'measured at 365'),
    ('Fe(III) in 73.1 wt% H2SO4 (ours)', I['single']['ferric sulfate, 73.1 wt% H2SO4']['sigma'][i365], 'measured at 365'),
    ('FeOH2+', eps2sig(1985), 'band max 297-300 nm (upper bound)'),
    ('FeSO4+', eps2sig(2200), 'band max ~300 nm (upper bound)'),
    ('Fe(SO4)2-', eps2sig(3000), 'band max ~289 nm (upper bound)'),
    ('FeCl2+ (dichloro)', eps2sig(3000), 'figure, ~365 nm'),
    ('hematite, small particles in acid (Sokolik & Toon n,k)', rayleigh_per_fe(2.379, 1.149, nFe_hem), 'n,k at 365, Rayleigh'),
    ('hematite, Querry ordinary ray', rayleigh_per_fe(2.45, 1.17, nFe_hem), 'n,k at 365, Rayleigh'),
    ('limonite (goethite stand-in)', rayleigh_per_fe(2.37, 0.014, nFe_lim), 'n,k at 365, Rayleigh'),
    ('[2Fe-2S] ferredoxin', eps2sig(5000), 'band max 420 nm (upper bound)'),
    ('[4Fe-4S] cluster', eps2sig(3750), 'band max ~400 nm (upper bound)'),
    ('Fe(III)-enterobactin', eps2sig(5600), 'band max 495 nm (upper bound)'),
    ('Fe-desferrioxamine B', eps2sig(2300), 'band max ~429 nm (upper bound)'),
    ('Prussian blue', eps2sig(9000), 'band max ~700 nm, unit unclear (upper bound)'),
    ('oxyhemoglobin (heme)', eps2sig(22300), 'measured at 364-366'),
    ('deoxyhemoglobin (heme)', eps2sig(34400), 'measured at 365'),
    ('heme Soret maximum (if it sat at 365 nm)', eps2sig(131000), 'band max 414 nm (upper bound)'),
]
missing = ['Fe2(OH)2 4+', 'ferrihydrite / schwertmannite', 'jarosite', 'ferrioxalate', 'FeSCN2+', 'goethite proper']
out = []; print('%-55s %10s %10s  basis' % ('species', 'sigma365', 'N_min'))
for name, s, basis in rows:
    N = tau / s; out.append(dict(species=name, sigma365=s, eps_per_Fe=s * NA / 2303, N_min=N, basis=basis))
    print('%-55s %10.2e %10.2e  %s' % (name, s, N, basis))
at365 = [o for o in out if 'upper bound' not in o['basis']]
below = [o['species'] for o in at365 if o['N_min'] < 1e15]
below_ub = [o['species'] for o in out if o['N_min'] < 1e15]
verdict = 'dead for iron' if not below else 'survives for: ' + ', '.join(below)
print('pre-registered rule (sigma at 365 nm): H2', verdict)
print('species under 1e15 even using band-maximum upper bounds:', below_ub or 'none')
print('no data:', ', '.join(missing))
json.dump(dict(tau365_floor=tau, accepted=taus, species=out, verdict=verdict, under_1e15_with_upper_bounds=below_ub,
               missing=missing, eps_needed_per_Fe=tau / 1e15 * NA / 2303), open(sys.argv[4], 'w'), indent=1)
