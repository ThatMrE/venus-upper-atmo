"""Amendment 4A step 1: 1D steady buoyant eruption column (after Woods 1988), no fallout, no wind (upper bound).
Validated against Mastin et al. 2009 on Earth, then run in the VIRA Venus atmosphere.
Usage: python3 -I 01_plume.py out.json"""
import sys, json
import numpy as np
from scipy.integrate import solve_ivp

G_E, G_V = 9.81, 8.87
RA_E, RA_V, RV = 287.0, 8.314 / 0.0434, 461.5
SIG = 2500.0; CS = 1100.0; CV = 2000.0
# VIRA (Seiff et al. 1985), equatorial: z km, T K, p bar
VIRA = np.array([[0, 735.3, 92.10], [5, 697, 66.65], [10, 658, 47.39], [15, 621, 33.04], [20, 579.7, 22.52],
                 [25, 539.2, 14.93], [30, 496.9, 9.851], [35, 453.7, 5.917], [40, 417.6, 3.501], [45, 377.0, 1.979],
                 [50, 350.5, 1.066], [55, 302.3, 0.5314], [60, 262.8, 0.2357], [65, 243.2, 0.09765],
                 [70, 229.8, 0.03690], [80, 196.6, 0.00476], [90, 170.6, 0.000397],
                 [100, 175.4, 2.66e-5], [120, 205.0, 2.6e-7]])
def venus(z):
    zk = z / 1e3; T = np.interp(zk, VIRA[:, 0], VIRA[:, 1]); p = np.exp(np.interp(zk, VIRA[:, 0], np.log(VIRA[:, 2]))) * 1e5
    return T, p
def earth(z):  # US standard 1976 to 47 km
    zk = z / 1e3; lay = [(0, 288.15, -6.5), (11, 216.65, 0), (20, 216.65, 1.0), (32, 228.65, 2.8), (47, 270.65, 0)]
    p = 101325.0; T = 288.15
    for i, (z0, T0, L) in enumerate(lay):
        z1 = lay[i + 1][0] if i + 1 < len(lay) else 1e9; top = min(zk, z1)
        if L == 0: p = p * np.exp(-G_E * (top - z0) * 1e3 / (RA_E * T0)); T = T0
        else:
            T = T0 + L * (top - z0); p = p * (T / T0) ** (-G_E / (RA_E * L * 1e-3))
        if zk <= z1: break
    return T, p
def cpa_v(T): return 1000.0 * (T / 460.0) ** 0.35
def cpa_e(T): return 1004.0

def column(Q0, atm, g, Ra, cpa, zv=0.0, n0=0.045, T0=1300.0, u0=200.0, eps=0.09):
    Ta0, pa0 = atm(zv)
    rho0 = 1.0 / (n0 * RV * T0 / pa0 + (1 - n0) / SIG)
    b0 = np.sqrt(Q0 / (np.pi * rho0 * u0))
    Qs, Qv = (1 - n0) * Q0, n0 * Q0
    def state(Q, M, E):
        Qa = Q - Qs - Qv; u = M / Q
        # solve T from E = (Qs CS + Qv CV + Qa cpa(T)) T
        T = E / (Qs * CS + Qv * CV + Qa * cpa(1000.0))
        for _ in range(4): T = E / (Qs * CS + Qv * CV + Qa * cpa(T))
        return Qa, u, T
    def rhs(z, s):
        Q, M, E = s; Ta, pa = atm(zv + z); rhoa = pa / (Ra * Ta)
        Qa, u, T = state(Q, M, E)
        vol = (Qv * RV + Qa * Ra) * T / pa / Q + (Qs / Q) / SIG; rho = 1 / vol
        b = np.sqrt(Q / (np.pi * rho * u))
        dQ = 2 * np.pi * rhoa * eps * u * b
        dM = np.pi * g * (rhoa - rho) * b * b
        dE = (cpa(Ta) * Ta + 0.5 * u * u) * dQ - np.pi * rhoa * u * b * b * g
        return [dQ, dM, dE]
    def stop(z, s): return s[1] / s[0] - 1.0
    stop.terminal = True
    E0 = (Qs * CS + Qv * CV) * T0
    sol = solve_ivp(rhs, [0, 120e3 - zv], [Q0, Q0 * u0, E0], events=stop, max_step=100.0, rtol=1e-6)
    ztop = sol.t[-1] + zv
    # collapse: did density ever exceed ambient while momentum fell? record buoyancy reversal at low level
    Q, M, E = sol.y[:, 0]
    return ztop

def mastin(Q): return 2.00 * (Q / SIG) ** 0.241

if __name__ == '__main__':
    out = {'earth_validation': [], 'venus': {}}
    print('Earth validation (US standard atmosphere, vent at sea level, 5 wt% H2O, 1300 K, 200 m/s):')
    ok = True
    for Q in (1e6, 1e7, 1e8, 1e9):
        h = column(Q, earth, G_E, RA_E, cpa_e, n0=0.05) / 1e3; m = mastin(Q); dev = h / m - 1
        ok &= abs(dev) <= 0.30
        out['earth_validation'].append(dict(Q=Q, model_km=h, mastin_km=m, dev=dev))
        print(f'  Q {Q:.0e} kg/s: model {h:5.1f} km, Mastin {m:5.1f} km, deviation {dev:+.0%}')
    out['validated'] = bool(ok); print('validation', 'PASSED' if ok else 'FAILED')
    Qs = np.logspace(5, 11, 25)
    for zv in (1e3, 4e3, 8e3):
        for n0 in (0.02, 0.045, 0.07):
            hs = [column(Q, venus, G_V, RA_V, cpa_v, zv=zv, n0=n0) / 1e3 for Q in Qs]
            out['venus'][f'zv{zv/1e3:.0f}_h2o{n0*100:.1f}'] = hs
            def need(H):
                hs_ = np.array(hs); i = np.where(hs_ >= H)[0]
                return float(Qs[i[0]]) if len(i) else None
            print(f'Venus vent {zv/1e3:.0f} km, H2O {n0*100:.1f} wt%: top at 1e7 {hs[8]:.1f} km, 1e9 {hs[16]:.1f} km, 1e11 {hs[-1]:.1f} km;'
                  f' Q to 48 km {need(48)}, to 57 km {need(57)}')
    out['Q_grid'] = Qs.tolist()
    json.dump(out, open(sys.argv[1], 'w'), indent=1)
