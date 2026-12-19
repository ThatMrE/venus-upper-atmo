"""Amendment 21: highest O2 at which the NO-free HCHO carbon flux still reaches 4e8 C/cm2/s. Usage: python3 -I o2_threshold.py <out_dir>"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import hcho_no as m
o2s = np.logspace(-11, np.log10(3e-7), 40); res = []
for h2s in (1e-9, 1e-8, 1e-7):
    for j in (1e-6, 1e-5, 1e-4, 1e-3):
        for no in (0.0, 5.5e-9):
            f = [2 * sum(m.steady(z, h2s, j, o2, 0, no)['P_HCHO'] for z in m.LEVELS) * 5e5 * 10 / 15 for o2 in o2s]
            ok = [o2 for o2, v in zip(o2s, f) if v >= 4e8]
            res.append(dict(h2s=h2s, j=j, no=no, max_flux=max(f), o2_max_ppb=(max(ok) * 1e9 if ok else None)))
json.dump(res, open(f'{sys.argv[1]}/o2_threshold.json', 'w'), indent=1)
for r in res: print(r)
