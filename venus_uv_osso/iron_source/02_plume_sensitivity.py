"""Deviation from Amendment 4A (recorded in NOTES.md): extreme vent conditions from Lefevre et al. 2025
(exit 1600 K, 340 m/s; 7 wt% H2O; vent 8 km) and a hotter pyroclast heat capacity 1600 J/kg/K.
Usage: python3 -I 02_plume_sensitivity.py out.json"""
import sys, json, importlib.util, os
import numpy as np
spec = importlib.util.spec_from_file_location('pl', os.path.join(os.path.dirname(os.path.abspath(__file__)), '01_plume.py'))
pl = importlib.util.module_from_spec(spec); spec.loader.exec_module(pl)
Qs = np.logspace(5, 11, 25); out = {'Q_grid': Qs.tolist(), 'cases': {}}
for cs in (1100.0, 1600.0):
    pl.CS = cs
    for T0, u0 in ((1300, 200), (1600, 340)):
        for zv in (1e3, 8e3):
            hs = [pl.column(Q, pl.venus, pl.G_V, pl.RA_V, pl.cpa_v, zv=zv, n0=0.07, T0=T0, u0=u0) / 1e3 for Q in Qs]
            k = f'Cs{cs:.0f}_T{T0}_u{u0}_zv{zv/1e3:.0f}'; out['cases'][k] = hs
            hs_ = np.array(hs); i = np.where(hs_ >= 48)[0]
            print(f'{k}: max top {hs_.max():.1f} km at Q {Qs[hs_.argmax()]:.1e}; Q to 48 km {Qs[i[0]] if len(i) else None}')
json.dump(out, open(sys.argv[1], 'w'), indent=1)
