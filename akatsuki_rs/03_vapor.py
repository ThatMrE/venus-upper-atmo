"""H2SO4 vapor from the Akatsuki X-band absorption (01_absorption.py), with the Venus Express absorption model
(venus_express_occultation/31_model_retrievedT.py and 18_expected.py, occ_lib laws: CO2 collision-induced, SO2 and
H2SO4 vapor after Akins et al.) run on each profile's own retrieved T(p) from the L4 file.
  A_model(h) = CO2 + SO2 (150 ppm below the clouds, 18_expected profile) + q/5 x vapor(5 ppm peak shape)
  q fitted per profile from the 48-51 and 45-48 km bins (least squares, q >= 0 not imposed).
Usage: python3 -I 03_vapor.py absorption.json l4dir occ_lib_dir exp18.py out.json"""
import sys, glob, json, importlib.util, numpy as np
AB, L4, LIB, E18, OUT = sys.argv[1:6]
sys.path.insert(0, LIB); import occ_lib as L
sp_ = importlib.util.spec_from_file_location('exp18', E18); E = importlib.util.module_from_spec(sp_); sp_.loader.exec_module(E)
R = 6051.8; FX = 8.4189
zeq = lambda p: np.interp(-np.log(p), -np.log(E.pt), E.zt)
def limb(atm, h0, q):
    s_ = np.linspace(0, 1500, 6001); z = np.sqrt((R + h0) ** 2 + s_ ** 2) - R; pp, TT = atm(z); zz = zeq(pp)
    k = dict(co2=L.co2_abs(FX, pp, TT), so2=np.ravel(L.so2_k('X', pp, TT)) * E.so2(zz) * 1e-6, vap=L.h2so4_k('X', pp, TT) * E.vap(zz, q) * 1e-6)
    return {g: 2 * np.trapezoid(np.where(z < 90, v, 0), s_) for g, v in k.items()}
P = json.load(open(AB)); out = []
for p in P:
    f = glob.glob(f"{L4}/{p['stem']}_l4_a{p['kind']}_v10.tab")
    if not f: continue
    d = np.loadtxt(f[0], usecols=(3, 10, 16), ndmin=2); ok = (d[:, 1] > 0) & (d[:, 2] > 100) & (d[:, 2] < 800)
    z = d[ok, 0] - R; pr = d[ok, 1] / 1e5; T = d[ok, 2]; o = np.argsort(z); z, pr, T = z[o], pr[o], T[o]
    if z.size < 20 or z.min() > 47: continue
    H = 4.0
    def atm(zq, z=z, pr=pr, T=T):
        lp = np.interp(zq, z, np.log(pr), left=np.nan, right=np.nan); tq = np.interp(zq, z, T)
        top = zq > z[-1]; lp[top] = np.log(pr[-1]) - (zq[top] - z[-1]) / (8.314 * T[-1] / 0.04401 / 8.87 / 1000)
        bot = zq < z[0]; lp[bot] = np.log(pr[0]) - (zq[bot] - z[0]) / (8.314 * T[0] / 0.04401 / 8.87 / 1000)
        return np.exp(lp), tq
    meas, mod = [], []
    for lo in (48, 45):
        A = [x for h, x in zip(p['h'], p['A_dB']) if x is not None and lo <= h < lo + 3]
        if len(A) < 2: continue
        m = limb(atm, lo + 1.5, 5.0); meas.append(np.mean(A)); mod.append((m['co2'] + m['so2'], m['vap']))
    if len(meas) < 1: continue
    y = np.array(meas) - np.array([a for a, _ in mod]); xv = np.array([b for _, b in mod])
    q = float(5.0 * (xv @ y) / (xv @ xv))
    out.append(dict(stem=p['stem'], kind=p['kind'], date=p['date'], lat=p['lat'], meas=meas, co2_so2=[a for a, _ in mod], vap5=[b for _, b in mod], q_ppm=q))
    print('%s %s lat %6.1f  meas %s  CO2+SO2 %s  vapor(5 ppm) %s  -> q %.1f ppm' % (p['stem'], p['kind'], p['lat'] if p['lat'] is not None else np.nan,
          ' '.join('%.2f' % v for v in meas), ' '.join('%.2f' % a for a, _ in mod), ' '.join('%.2f' % b for _, b in mod), q))
json.dump(out, open(OUT, 'w'), indent=1)
q = np.array([o['q_ppm'] for o in out]); lat = np.array([abs(o['lat']) if o['lat'] is not None else np.nan for o in out])
for nm, m in [('|lat|<30', lat < 30), ('30-60', (lat >= 30) & (lat < 60)), ('|lat|>60', lat >= 60)]:
    if m.any(): print('%-9s n %3d  q median %.1f ppm (16-84%% %.1f to %.1f)' % (nm, m.sum(), np.median(q[m]), np.percentile(q[m], 16), np.percentile(q[m], 84)))
