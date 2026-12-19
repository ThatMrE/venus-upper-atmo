"""Power check for step 2 (not pre-registered; NOTES.md): rms as a function of the forced ratio rho, to see whether the
MESSENGER spectrum constrains the 315 nm band once SO2 is free.
Usage: python3 -I 02b_power.py refl.npz results.json results_iron.json so2.txt  (writes power.json)"""
import sys, json, importlib.util, os, io, contextlib
import numpy as np
from scipy.optimize import least_squares
spec = importlib.util.spec_from_file_location('br', os.path.join(os.path.dirname(os.path.abspath(__file__)), '02_band_ratio.py'))
br = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0]] + sys.argv[1:5] + ['/dev/null']
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(br)
S = [br.U315, br.U362, br.so2 / br.so2[br.fit].max()]
def forced(rho):
    best = None
    for l0 in (-6, -3, -1, 0.5):
        for th in (0.05, 0.5):
            p0 = [0.0, th, np.log(1e-3), l0, l0, 0.0]; lo = [-5, 0, np.log(1e-7), -15, -15, -2]; hi = [5, 2, np.log(0.2), 6, 6, 2]
            f = lambda p: (br.model(p[0], p[1], p[2], np.exp(p[3]) * (rho * br.lab_ratio * S[0] + S[1]) + np.exp(p[4]) * S[2], p[-1], 'upper') - br.y)[br.fit]
            r = least_squares(f, p0, bounds=(lo, hi))
            if best is None or r.cost < best.cost: best = r
    return float(np.sqrt(np.mean(best.fun ** 2)))
out = {}
for rho in (0.0, 0.25, 0.5, 1.0, 2.0, 4.0):
    out[rho] = forced(rho); print('rho %.2f rms %.4f' % (rho, out[rho]))
json.dump({str(k): v for k, v in out.items()}, open('power.json', 'w'), indent=1)
