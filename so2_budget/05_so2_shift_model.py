"""POST HOC 1D time-dependent model of SO2 in and around the clouds (40 to 80 km) with the sinks left open by the
Amendment 10 to 13 work. Purpose: (1) find what each sink needs to reproduce the observed SO2 drop; (2) predict how
SO2 shifts in time and space under each, so the sinks can be told apart by future data.

Tracers (volume mixing ratios): X = SO2, W = H2O, R = reagent stored in the droplets (base, NH3 or organic).
  dX/dt = d/dz(K n dX/dz)/n - kR c X R - J(z) X W/(W + Wk)
  dR/dt = diffusion - nuR kR c X R
  dW/dt = diffusion - wR kR c X R - wG J(z) X W/(W + Wk)
Sinks:
  STORE: SO2 stored without oxidation by a reagent mixed up from below: route B ammonium pyrosulfite (nuR = 1, wR = 0.5),
         and STORE-dry, a water-free variant (wR = 0: oxide or carbonate dust, polysulfone).
  LIGHT: light- or life-driven disproportionation 3 SO2 + 2 H2O -> 2 H2SO4 + S (route G: wG = 2/3), rate J(z) = J0 c(z)
         exp(-(70 - z)/Hl), Hl = 4 km (sunlight attenuation through the cloud), water-limited with Wk = 1 ppm.
  PHOTO: cloud-top photochemistry only (fixed SO2 and H2O loss fluxes at 80 km, both 7e11 cm-2 s-1: SO3 + H2O).
Acid rain return: every H2SO4 made (top photochemistry and LIGHT) falls and evaporates at the cloud base, releasing its
H2O there (Gaussian at 46 km, sigma 1 km). Water bound in STORE salts is not returned.
BCs: X(40) = 130 ppm, W(40) = 30 ppm, R(40) = R0; R zero flux at top.
K: 1e4 below 47 km, Kc in the cloud (1e3 or 1e4), 4e4 above 64 km. c(z): cloud liquid shape, 48 to 70 km.
Fit target: SO2 65 ppm at 52 km (Vega 2), 10 at 57 (Venera 14), 0.4 at 62 (Venera 15), 0.15 at 70 (cloud top).
Checks: H2O 1 to 3 ppm at 70 km (SOIR/SPICAV) and water left in the cloud at 62 km; deposition of solids.
Usage: python3 -I 05_so2_shift_model.py out.json profiles.npz"""
import sys, json
import numpy as np
from scipy.linalg import solve_banded
from scipy.optimize import minimize_scalar
yr = 3.156e7
zt = np.array([40, 45, 50, 55, 60, 65, 70, 75, 80.]); Tt = np.array([417, 385, 350, 302, 263, 243, 230, 215, 197.])
pt = np.array([3.5, 1.98, 1.07, 0.53, 0.236, 0.098, 0.037, 0.0139, 0.0047]) * 1e5
def n_of(z): return np.exp(np.interp(z, zt, np.log(pt))) / (1.380649e-23 * np.interp(z, zt, Tt)) * 1e-6
def sig(z, a, w=1.0): return 1 / (1 + np.exp(-(z - a) / w))
def K_of(z, Kc): return np.exp(np.log(1e4) + (np.log(Kc) - np.log(1e4)) * sig(z, 48.5) + (np.log(4e4) - np.log(Kc)) * sig(z, 62))
def c_of(z): return sig(z, 48, 0.7) * (1 - sig(z, 70, 1.0))
dzk = 0.25; zc = np.arange(40 + dzk / 2, 80, dzk); zf = np.arange(40, 80 + 1e-9, dzk); dz = dzk * 1e5
nc, nf = n_of(zc), n_of(zf); N = zc.size; cc = c_of(zc)
light = cc * np.exp(-np.clip(70 - zc, 0, None) / 4.0)
X0, W0, FX, FW, Wk = 130e-6, 30e-6, 7e11, 7e11, 1e-6
ret = np.exp(-0.5 * ((zc - 46) / 1.0) ** 2); ret /= ret.sum() * dz  # per cm
nuR, wR, wG = 1.0, 0.5, 2 / 3.
OBS = [(52, 65), (57, 10), (62, 0.4), (70, 0.15)]

def step(V, L, dt, D, bot, topflux, zero_top=False, src=None):
    lo, hi = D[:-1] / (nc * dz), D[1:] / (nc * dz)
    ab = np.zeros((3, N)); rhs = V.copy() + (0 if src is None else dt * src)
    ab[1] = 1 + dt * (lo + hi + L); ab[0, 1:] = -dt * hi[:-1]; ab[2, :-1] = -dt * lo[1:]
    rhs[0] += dt * lo[0] * bot; ab[1, -1] -= dt * hi[-1]
    if not zero_top: rhs[-1] -= dt * topflux / (nc[-1] * dz)
    return np.clip(solve_banded((1, 1), ab, rhs), 1e-16, None)

class Model:
    def __init__(s, Kc, kR=0.0, J0=0.0, R0=0.0, wR=0.5):
        s.Kc, s.kR, s.J0, s.R0, s.wR = Kc, kR, J0, R0, wR
        s.D = K_of(zf, Kc) * nf / dz
        s.X = X0 * np.exp(-np.clip(zc - 48, 0, None) / 3) + 1e-9; s.W = np.full(N, W0) * np.exp(-np.clip(zc - 48, 0, None) / 10)
        s.R = np.full(N, max(R0, 1e-16))
    def advance(s, dt, X0t=X0, W0t=W0, R0t=None):
        R0t = s.R0 if R0t is None else R0t
        fw = s.W / (s.W + Wk); LG = s.J0 * light * fw
        LX = s.kR * cc * s.R + LG
        Xn = step(s.X, LX, dt, s.D, X0t, FX)
        LR = nuR * s.kR * cc * Xn
        Rn = step(s.R, LR, dt, s.D, R0t, 0.0, zero_top=True) if s.kR > 0 else s.R
        LW = (s.wR * s.kR * cc * Xn * Rn + wG * LG * Xn) / np.maximum(s.W, 1e-16)
        acid = FX + float(np.sum(wG * LG * Xn * nc) * dz)   # H2SO4 column production (cm-2 s-1)
        Wn = step(s.W, LW, dt, s.D, W0t, FW, src=acid * ret / nc)
        s.X, s.R, s.W = Xn, Rn, Wn
    def steady(s, steps=3000):
        for it in range(steps): s.advance(min(3e9, 1e5 * 1.02 ** it))
        return s
    def at(s, v, z): return float(np.interp(z, zc, v)) * 1e6
    def misfit(s): return float(np.sqrt(np.mean([(np.log10(max(s.at(s.X, z), 1e-6)) - np.log10(v)) ** 2 for z, v in OBS])))
    def diag(s):
        storeR = s.kR * cc * s.X * s.R * nc; lightR = s.J0 * light * s.W / (s.W + Wk) * s.X * nc
        col = lambda r: float(np.sum(r) * dz)
        tauG = 1 / np.maximum(s.J0 * light * s.W / (s.W + Wk), 1e-30)
        rate = s.kR * cc * s.R + s.J0 * light * s.W / (s.W + Wk); loss = rate * s.X * nc
        tau_w = float(np.sum(loss / np.maximum(rate, 1e-30)) / max(np.sum(loss), 1e-30)) / 86400 if loss.sum() > 0 else float('inf')
        z_sink = float(np.sum(zc * loss) / loss.sum()) if loss.sum() > 0 else float('nan')
        return dict(misfit=s.misfit(), so2={str(z): s.at(s.X, z) for z, _ in OBS}, h2o_52=s.at(s.W, 52), h2o_62=s.at(s.W, 62),
                    h2o_70=s.at(s.W, 70), h2o_46=s.at(s.W, 46), reagent_57=s.at(s.R, 57), store_col=col(storeR), light_col=col(lightR),
                    sulfur_dep_g_m2_yr=col(lightR) / 3 * 32 / 6.022e23 * 1e4 * yr,
                    salt_dep_g_m2_yr=col(storeR) * 91 / 6.022e23 * 1e4 * yr,
                    so2_lifetime_light_57_days=float(np.interp(57, zc, tauG)) / 86400,
                    so2_lifetime_light_62_days=float(np.interp(62, zc, tauG)) / 86400,
                    sink_weighted_lifetime_days=tau_w, sink_centroid_km=z_sink,
                    water_ok=bool(1 <= s.at(s.W, 70) <= 3 and s.at(s.W, 62) >= 1))

out = dict(setup=__doc__.split('Usage')[0], cases={}); prof = {}
def fit(name, Kc, make, lo, hi):
    grid = [(m, make(10 ** m).steady().misfit()) for m in np.arange(lo, hi + 1e-9, 0.5)]
    m0 = min(grid, key=lambda t: t[1])[0]
    o = minimize_scalar(lambda m: make(10 ** m).steady().misfit(), bounds=(m0 - 0.5, m0 + 0.5), method='bounded', options=dict(xatol=0.03))
    M = make(10 ** o.x).steady(); d = M.diag(); d['log10_param'] = float(o.x); out['cases'][name] = d; prof[name] = (M.X.copy(), M.W.copy(), M.R.copy())
    print('%-26s log10 par %6.2f misfit %.2f dex | SO2 52/57/62/70 %s | H2O 46/52/62/70 %.1f/%.1f/%.2f/%.2f ppm | R57 %.3g ppm | store %.2e light %.2e | S %.1f salt %.1f g/m2/yr | sink at %.1f km, lifetime %.3g d | water ok %s' % (
        name, o.x, d['misfit'], ' '.join('%.3g' % v for v in d['so2'].values()), d['h2o_46'], d['h2o_52'], d['h2o_62'], d['h2o_70'],
        d['reagent_57'], d['store_col'], d['light_col'], d['sulfur_dep_g_m2_yr'], d['salt_dep_g_m2_yr'], d['sink_centroid_km'], d['sink_weighted_lifetime_days'], d['water_ok']))
    return M
for Kc in (1e3, 3e3, 1e4):
    M = Model(Kc).steady(); d = M.diag(); out['cases']['PHOTO only, Kc %.0e' % Kc] = d; prof['PHOTO only, Kc %.0e' % Kc] = (M.X.copy(), M.W.copy(), M.R.copy())
    print('%-26s misfit %.2f dex | SO2 52/57/62/70 %s | H2O 70 %.2f' % ('PHOTO only, Kc %.0e' % Kc, d['misfit'], ' '.join('%.3g' % v for v in d['so2'].values()), d['h2o_70']))
    fit('LIGHT, Kc %.0e' % Kc, Kc, lambda J: Model(Kc, J0=J), -10, -2)
    for R0 in (30e-6, 100e-6, 300e-6):
        fit('STORE R0 %d ppm, Kc %.0e' % (R0 * 1e6, Kc), Kc, lambda k, R0=R0: Model(Kc, kR=k, R0=R0), -6, 4)
    for R0 in (100e-6, 300e-6):
        fit('STORE-dry R0 %d ppm, Kc %.0e' % (R0 * 1e6, Kc), Kc, lambda k, R0=R0: Model(Kc, kR=k, R0=R0, wR=0.0), -6, 4)

# ---- time-dependent experiments at Kc = 1e4 (predictions)
def run(M, years, forcing, dt=5e5):
    t, ts = 0.0, []
    while t < years * yr:
        kw = forcing(t / yr); M.advance(dt, **kw); t += dt
        ts.append((t / yr, M.at(M.X, 57), M.at(M.X, 62), M.at(M.X, 70), M.at(M.W, 62), M.at(M.W, 70)))
    return np.array(ts)
Kc = 1e4; cL = out['cases']['LIGHT, Kc 1e+04']; cS = out['cases']['STORE R0 300 ppm, Kc 1e+04']
T = {}
mk = lambda: Model(Kc, J0=10 ** cL['log10_param']).steady()
T['LIGHT: deep H2O -20% for 20 yr'] = run(mk(), 60, lambda y: dict(W0t=W0 * (0.8 if 10 <= y < 30 else 1.0)))
T['LIGHT: sunlight -20% for 20 yr'] = None
M = mk(); J = M.J0
def fl(y, M=M): M.J0 = J * (0.8 if 10 <= y < 30 else 1.0); return {}
T['LIGHT: sunlight -20% for 20 yr'] = run(M, 60, fl)
mk2 = lambda: Model(Kc, kR=10 ** cS['log10_param'], R0=300e-6).steady()
T['STORE: reagent -20% for 20 yr'] = run(mk2(), 60, lambda y: dict(R0t=300e-6 * (0.8 if 10 <= y < 30 else 1.0)))
T['STORE: deep H2O -20% for 20 yr'] = run(mk2(), 60, lambda y: dict(W0t=W0 * (0.8 if 10 <= y < 30 else 1.0)))
T['LIGHT: deep SO2 +20% for 20 yr'] = run(mk(), 60, lambda y: dict(X0t=X0 * (1.2 if 10 <= y < 30 else 1.0)))
T['STORE: deep SO2 +20% for 20 yr'] = run(mk2(), 60, lambda y: dict(X0t=X0 * (1.2 if 10 <= y < 30 else 1.0)))
cD = out['cases']['STORE-dry R0 300 ppm, Kc 1e+04']
mk3 = lambda: Model(Kc, kR=10 ** cD['log10_param'], R0=300e-6, wR=0.0).steady()
T['DRY: reagent -20% for 20 yr'] = run(mk3(), 60, lambda y: dict(R0t=300e-6 * (0.8 if 10 <= y < 30 else 1.0)))
T['DRY: deep H2O -20% for 20 yr'] = run(mk3(), 60, lambda y: dict(W0t=W0 * (0.8 if 10 <= y < 30 else 1.0)))
T['DRY: deep SO2 +20% for 20 yr'] = run(mk3(), 60, lambda y: dict(X0t=X0 * (1.2 if 10 <= y < 30 else 1.0)))
T['LIGHT: deep SO2 -20% for 20 yr'] = run(mk(), 60, lambda y: dict(X0t=X0 * (0.8 if 10 <= y < 30 else 1.0)))
T['DRY: deep SO2 -20% for 20 yr'] = run(mk3(), 60, lambda y: dict(X0t=X0 * (0.8 if 10 <= y < 30 else 1.0)))
T['PHOTO: deep SO2 +20% for 20 yr'] = run(Model(Kc).steady(), 60, lambda y: dict(X0t=X0 * (1.2 if 10 <= y < 30 else 1.0)))
out['transients'] = {}
for k, a in T.items():
    base = a[a[:, 0] < 10][-1]; mid = a[(a[:, 0] > 25) & (a[:, 0] < 30)][-1]; post = a[-1]
    r = lambda i: float(mid[i] / base[i]) if base[i] > 1e-6 else float('nan')
    # e-folding response time of SO2 at 70 km after the step
    s = a[(a[:, 0] >= 10) & (a[:, 0] < 30)]; tgt = base[3] + (1 - np.exp(-1)) * (mid[3] - base[3])
    idx = np.argmax((s[:, 3] - tgt) * np.sign(mid[3] - base[3]) >= 0); tresp = float(s[idx, 0] - 10)
    out['transients'][k] = dict(ratio_so2_57=r(1), ratio_so2_62=r(2), ratio_so2_70=r(3), ratio_h2o_62=r(4), ratio_h2o_70=r(5), response_yr_70=tresp)
    print('%-34s SO2 x57 %.2f x62 %.2f x70 %.2f | H2O x62 %.2f x70 %.2f | response %.2f yr' % (k, r(1), r(2), r(3), r(4), r(5), tresp))
json.dump(out, open(sys.argv[1], 'w'), indent=1, default=float)
np.savez(sys.argv[2], z=zc, **{k.replace(' ', '_').replace(',', '').replace('+', 'p'): np.array(v) for k, v in prof.items()},
         **{('T_' + k.split(':')[0] + '_' + k.split(':')[1].strip().replace(' ', '_').replace('%', 'pct').replace('+', 'p')): v for k, v in T.items()})
