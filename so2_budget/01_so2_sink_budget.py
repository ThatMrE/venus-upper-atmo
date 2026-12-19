"""Amendment 10A: SO2 sink budget. phi = Kzz * n * dX/dz across the 50 to 57 km gradient (Venera 14 UV: 50 ppm at 50 km,
10 ppm at 57 km, via Krasnopolsky 2012), compared with each mechanism's maximum supply (research_notes/so2_depletion.md,
Amendment 4 iron supply). Stoichiometric sink 'capable' if supply >= min phi over the literature Kzz range.
Usage: python3 -I 01_so2_sink_budget.py out.json"""
import sys, json
import numpy as np
kB = 1.380649e-23
p, T = 6.5e4, 320.0                       # Pa, K near 53.5 km (VeRa/VIRA order of magnitude)
n = p / (kB * T) * 1e-6                   # cm^-3
dXdz = (50e-6 - 10e-6) / 7e5              # per cm
coef = n * dXdz                           # phi = coef * Kzz
kzz = {'Rimmer 2021 trap (min)': 1e2, 'Bierson & Zhang 2020 cloud case': 1e3, 'Krasnopolsky 2012 / Bains 2021': 1e4,
       'radio scintillation 60 km': 4e4, 'Lefevre turbulence low': 1e6, 'Dai 2023 VeRa H2SO4 (max)': 5e8}
phi = {k: coef * v for k, v in kzz.items()}
pmin, pmin2 = min(phi.values()), phi['Bierson & Zhang 2020 cloud case']
# max supply in SO2 removed per cm2 per s
sup = {
 'meteoric Fe (stoichiometric, 1 SO2 per Fe)': (1.56e5, 'stoich'),
 'best Fe supply, Amendment 4': (3.4e6, 'stoich'),
 'exogenous hydroxide salts (Rimmer 2021 delivery)': (1e-17 * 6.022e23, 'stoich'),
 'photochemical O2 above 47 km, 2 SO2 per O2 (Krasnopolsky 2012)': (2 * 5.8e12, 'oxidant'),
 'polysulfur aerosol flux (Krasnopolsky 2012)': (5.5e8, 'stoich'),
 'NH3 (Bains 2021)': (None, 'no independent supply bound'),
 'Fe/Mn catalysed autoxidation': (None, 'catalytic, no rate law in 75 to 98 wt% acid'),
 'physical dissolution and rain-out': (None, 'see notes: dissolved S(IV) 1e-5 to 1e-4 M vs about 1 to 40 M needed'),
}
out = dict(n_cm3=n, dXdz_per_cm=dXdz, phi_over_kzz=coef, phi=phi, mechanisms={})
print('phi = %.3g x Kzz' % coef); [print('  %-36s Kzz %.0e  phi %.2e' % (k, kzz[k], v)) for k, v in phi.items()]
for k, (s, kind) in sup.items():
    if s is None: v = dict(verdict='untestable', reason=kind)
    else:
        kmax = s / coef
        v = dict(supply=s, kzz_max_allowed=kmax, ratio_to_min_phi=s / pmin, ratio_to_phi_kzz1e3=s / pmin2,
                 verdict='capable' if s >= pmin else 'not capable')
    out['mechanisms'][k] = v
    print('%-62s %s' % (k, v['verdict'] + ('' if s is None else '  supply %.2e, works only if Kzz < %.2g (x%.2g of min phi)' % (s, v['kzz_max_allowed'], v['ratio_to_min_phi']))))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
