"""Amendment 5, step 6: predicted Fe/S atom ratio in upper-cloud particles (57 to 70 km) for (a) an iron absorber and
(b) supply-limited iron. H2SO4 mass loading 0.3 to 3 mg/m3 of 80 wt% acid. Usage: python3 -I 06_probe_prediction.py out.json"""
import sys, json
import numpy as np
NA = 6.022e23; H = 13e5
out = {}
for L in (0.3, 1.0, 3.0):
    S = L * 1e-9 * H * 0.8 / 98.08 * NA          # S atoms per cm2 in 57-70 km
    for lab, N in (('iron absorber low', 1.5e16), ('iron absorber high', 9e16), ('supply-limited', 1e14)):
        out[f'{lab}, {L} mg/m3'] = dict(S_column=S, Fe_column=N, Fe_per_S=N / S, Fe_mass_ppm_of_acid=N * 55.85 / NA / (L * 1e-9 * H) * 1e6)
for k, v in out.items(): print(f"{k:34s} Fe/S {v['Fe_per_S']:.1e}   Fe in particle mass {v['Fe_mass_ppm_of_acid']:.3g} ppm")
json.dump(out, open(sys.argv[1], 'w'), indent=1)
