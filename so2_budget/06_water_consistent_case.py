"""POST HOC follow-up to 05: find the cloud mixing (Kc) at which cloud-top water is 1 to 3 ppm, then fit the water-free
storage sink (STORE-dry, R0 = 300 ppm) and the light-driven sink (LIGHT) there. Model code executed from 05 (not retyped).
Usage: python3 -I 06_water_consistent_case.py 05_so2_shift_model.py out.json"""
import sys, json
import numpy as np
src = open(sys.argv[1]).read(); src = src[:src.index("out = dict(setup")]
g = {'__name__': 'm05'}; exec(src, g); Model = g['Model']
from scipy.optimize import minimize_scalar
res = {}
for Kc in (4e3, 5e3, 6e3, 7e3):
    M = Model(Kc).steady(); res[Kc] = dict(photo=M.diag())
    print('Kc %.0e PHOTO only: H2O 62/70 %.2f/%.2f ppm, SO2 70 %.3g' % (Kc, M.at(M.W, 62), M.at(M.W, 70), M.at(M.X, 70)))
for Kc in (5e3, 6e3):
    for name, mk, lo, hi in (('STORE-dry R0 300', lambda p: Model(Kc, kR=10 ** p, R0=300e-6, wR=0.0), -6, -1),
                             ('LIGHT', lambda p: Model(Kc, J0=10 ** p), -7, -3)):
        o = minimize_scalar(lambda p: mk(p).steady().misfit(), bounds=(lo, hi), method='bounded', options=dict(xatol=0.03))
        M = mk(o.x).steady(); d = M.diag(); d['log10_param'] = float(o.x); res[Kc][name] = d
        print('Kc %.0e %-17s misfit %.2f SO2 %s | H2O 52/62/70 %.1f/%.2f/%.2f | water ok %s | salt %.0f S %.0f g/m2/yr' % (
            Kc, name, d['misfit'], ' '.join('%.3g' % v for v in d['so2'].values()), d['h2o_52'], d['h2o_62'], d['h2o_70'],
            d['water_ok'], d['salt_dep_g_m2_yr'], d['sulfur_dep_g_m2_yr']))
json.dump({str(k): v for k, v in res.items()}, open(sys.argv[2], 'w'), indent=1, default=float)
