"""Amendment 5, step 4: H1's predicted Fe mass density (best step-3 grid point, supply 3.4e6 Fe/cm2/s) against
published in-cloud and lower-haze Fe (research_notes/venus_cloud_iron_insitu.md).
Usage: python3 -I 04_reservoir.py janaf_dir out.json"""
import sys, json, importlib.util, os, io, contextlib
import numpy as np
spec = importlib.util.spec_from_file_location('rc', os.path.join(os.path.dirname(os.path.abspath(__file__)), '03_recycling.py'))
rc = importlib.util.module_from_spec(spec); sys.argv = [sys.argv[0], sys.argv[1], '/dev/null', sys.argv[2]]
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(rc)
OUT = sys.argv[3]; F = 3.4e6; NA = 6.022e23
best = dict(Kc=1e5, Kb=1e3, rdrop=1e-6, rres=1e-7, bc='settling')
w = np.where(rc.cloud, rc.wset(best['rdrop'], 1800.0), rc.wset(best['rres'], 2500.0)); K = np.where(rc.cloud, best['Kc'], best['Kb'])
q = np.empty_like(rc.z); q[0] = F / (w[0] * rc.na[0]); dz = (rc.z[1] - rc.z[0]) * 100
for i in range(1, len(rc.z)):
    a = K[i] * rc.na[i] / dz; q[i] = (F + a * q[i - 1]) / (a + w[i] * rc.na[i])
rho = q * rc.na * 55.85 / NA * 1e9
def band(lo, hi): m = (rc.z >= lo * 1e3) & (rc.z <= hi * 1e3); return float(np.mean(rho[m]))
pred = {'48-51 km': band(48, 51), 'lower haze 31-47 km': band(31, 47), 'upper cloud 57-70 km': band(57, 70)}
meas = {'48-51 km (Mogul et al. 2027, PV LNMS reanalysis)': (0.8, 0.5),
        'Vega 2 site, 47-52 km (Krasnopolsky 1989: FeCl3 ~1% of column mass loading)': None}
ratio = 0.8 / pred['48-51 km']
verdict = 'supported (Fe reported above the prediction)' if 0.8 - 0.5 >= pred['48-51 km'] else 'inconclusive'
print('H1 best-case predicted Fe (mg/m3):', {k: '%.2e' % v for k, v in pred.items()})
print('Mogul et al. 0.8 +/- 0.5 mg/m3 at 48-51 km = %.1e times the H1 best case -> rule: %s' % (ratio, verdict))
col = 0.8e-9 * 3e5 / 55.85 * NA
print('Mogul Fe as a column over 48-51 km: %.1e Fe/cm2 (UV fits need 1e16 to 1e17)' % col)
json.dump(dict(predicted_mg_m3=pred, mogul_mg_m3=[0.8, 0.5], ratio_measured_to_predicted=ratio, verdict=verdict,
               mogul_column=col), open(OUT, 'w'), indent=1)
