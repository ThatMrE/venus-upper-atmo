"""Amendment 21: reduced HCHO photochemistry at 60-70 km, with and without NO.
Usage: python3 -I hcho_no.py <out_dir>"""
import sys, json, itertools
import numpy as np
from scipy.integrate import solve_ivp

kB = 1.380649e-16
LEVELS = {60: (263.0, 0.236), 65: (243.0, 0.098), 70: (230.0, 0.036)}  # VIRA T(K), p(bar)
EFF = 2.5  # CO2 third-body efficiency relative to N2
J_HNO = 1e-3; J_HCHO_R = 1.2e-5; J_HCHO_M = 1.8e-5
CO_MR = 35e-6

def troe(k0, kinf, M):
    k0M = k0 * M
    return k0M / (1 + k0M / kinf) * 0.6 ** (1 / (1 + np.log10(k0M / kinf) ** 2))

def rates(T, M):
    return dict(
        HCO_f=troe(5.3e-34 * np.exp(-370 / T) * EFF, 1.96e-13 * np.exp(-1366 / T), M),
        HCO_d=6.0e-11 * np.exp(-7721 / T) * EFF * M,
        H_H2S=1.5e-11 * np.exp(-850 / T), H_SH=2.5e-11, SH_SH=1.5e-11,
        H_HCO=1.5e-10, HCO2_HCHO=3.0e-11, HCO2_CO=2.0e-11,
        HCO_O2=5.2e-12, H_O2=troe(4.4e-32 * (T / 300) ** -1.3 * EFF, 7.5e-11, M),
        HCO_NO=1.2e-11, H_NO=troe(1.34e-31 * (T / 300) ** -1.32 * EFF, 2.4e-10, M),
        H_HNO=3.0e-11 * np.exp(-500 / T), HCO_Cl2=7.0e-12,
        H_HCHO=2.1e-16 * T ** 1.62 * np.exp(-1090 / T))

def steady(z, h2s, jh2s, o2, cl2, no):
    T, p = LEVELS[z]
    M = p * 1e6 / (kB * T)
    k = rates(T, M)
    CO, H2S, O2, CL2, NO = CO_MR * M, h2s * M, o2 * M, cl2 * M, no * M
    def f(t, y):
        H, HCO, HCHO, SH, HNO = np.exp(y)
        PH = jh2s * H2S + J_HNO * HNO + J_HCHO_R * HCHO + k['HCO_d'] * HCO
        LH = (k['HCO_f'] * CO + k['H_H2S'] * H2S + k['H_SH'] * SH + k['H_HCO'] * HCO + k['H_O2'] * O2
              + k['H_NO'] * NO + k['H_HNO'] * HNO + k['H_HCHO'] * HCHO) * H
        PHCO = k['HCO_f'] * CO * H + J_HCHO_R * HCHO + k['H_HCHO'] * H * HCHO
        LHCO = (k['HCO_d'] + k['H_HCO'] * H + 2 * (k['HCO2_HCHO'] + k['HCO2_CO']) * HCO + k['HCO_O2'] * O2
                + k['HCO_NO'] * NO + k['HCO_Cl2'] * CL2) * HCO
        PHCHO = k['HCO2_HCHO'] * HCO ** 2
        LHCHO = (J_HCHO_R + J_HCHO_M + k['H_HCHO'] * H) * HCHO
        PSH = jh2s * H2S + k['H_H2S'] * H * H2S
        LSH = (k['H_SH'] * H + 2 * k['SH_SH'] * SH) * SH
        PHNO = k['H_NO'] * H * NO + k['HCO_NO'] * HCO * NO
        LHNO = (J_HNO + k['H_HNO'] * H) * HNO
        return np.array([PH - LH, PHCO - LHCO, PHCHO - LHCHO, PSH - LSH, PHNO - LHNO]), \
            np.array([PH + LH, PHCO + LHCO, PHCHO + LHCHO, PSH + LSH, PHNO + LHNO])
    def g(t, y):  # linear space, clipped at zero
        return f(t, np.log(np.maximum(y, 1e-30)))[0]
    sol = solve_ivp(g, (0, 3e9), np.full(5, 1e-3), method='LSODA', rtol=1e-10, atol=1e-8)
    x = np.log(np.maximum(sol.y[:, -1], 1e-30))
    from scipy.optimize import root
    def rel(x):
        d, s_ = f(0, np.clip(x, -200, 200))
        r = d / np.maximum(s_, 1e-300)
        if NO == 0:
            r[4] = 0.0  # HNO has no source without NO
        return r
    rr = root(rel, x, method='hybr', options=dict(xtol=1e-13))
    if np.max(np.abs(rel(rr.x))) < np.max(np.abs(rel(x))):
        x = rr.x
    y = np.exp(x)
    resid = float(np.max(np.abs(rel(x))))  # fractional production-loss imbalance
    H, HCO, HCHO, SH, HNO = y
    return dict(H=H, HCO=HCO, HCHO=HCHO, HCHO_ppt=HCHO / M * 1e12, HCO_mr=HCO / M,
                P_HCHO=k['HCO2_HCHO'] * HCO ** 2, resid_frac=resid, M=M)

def main(out):
    grid = dict(h2s=[1e-9, 1e-8, 1e-7], jh2s=[1e-6, 1e-5, 1e-4, 1e-3], o2=[0, 1e-9, 1e-8, 1e-7, 3e-7], cl2=[0, 1e-11])
    rows = []
    for h2s, jh2s, o2, cl2 in itertools.product(*grid.values()):
        r = dict(h2s=h2s, jh2s=jh2s, o2=o2, cl2=cl2)
        col = {0: 0.0, 5.5e-9: 0.0}
        for z in LEVELS:
            a = steady(z, h2s, jh2s, o2, cl2, 0.0); b = steady(z, h2s, jh2s, o2, cl2, 5.5e-9)
            r[f'z{z}'] = dict(HCHO_ppt_noNO=a['HCHO_ppt'], HCHO_ppt_NO=b['HCHO_ppt'],
                              HCHO_gain=a['HCHO'] / b['HCHO'], HCO_gain=a['HCO'] / b['HCO'],
                              P_HCHO_noNO=a['P_HCHO'], P_HCHO_NO=b['P_HCHO'],
                              resid=max(a['resid_frac'], b['resid_frac']))
            col[0] += a['P_HCHO'] * 5e5; col[5.5e-9] += b['P_HCHO'] * 5e5  # 3 levels x 5 km ~ 60-70 km (crude)
        r['colP_noNO'] = col[0] * (10 / 15); r['colP_NO'] = col[5.5e-9] * (10 / 15)
        z = r['z65']
        inrange = (1 <= z['HCHO_ppt_noNO'] <= 50) or (1 <= z['HCHO_ppt_NO'] <= 50)
        r['paper_like'] = bool(inrange and 25 <= z['HCHO_gain'] <= 100 and 5 <= z['HCO_gain'] <= 20)
        rows.append(r)
    json.dump(rows, open(f'{out}/hcho_no_grid.json', 'w'), indent=1)
    return rows

if __name__ == '__main__':
    rows = main(sys.argv[1])
    pl = [r for r in rows if r['paper_like']]
    print('grid points', len(rows), 'paper-like', len(pl))
    print('max residual', max(r[f'z{z}']['resid'] for r in rows for z in LEVELS))
