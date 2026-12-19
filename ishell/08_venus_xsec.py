"""Amendment 17/17A/17B, step 8: per-layer unit optical depths for the Venus night-side forward model.
Atmosphere: project profile (so2_budget/09_venus_22ghz_model.py): T = 735 - 7.95 z (z <= 48 km), 353.4 -> 263 K over
48-60 km; P0 92.1 bar, g 8.87, M 0.04345. Layers 0-60 km every 2 km (column-weighted T, P).
Output per layer (optical depth for volume mixing ratio 1, vertical path):
  CO2 pieces: H1lo (HITRAN 626, nu0 < 4000), H1hi (HITRAN 626, nu0 >= 4000), Hmin (HITRAN 636/628/627), U1 (UCL-4000
  626, nu0 >= 4000); each split into 'near' (|dnu| <= 3) and 'far' (|dnu| > 3, x chi_b; b = 20, and 14/26 for HITRAN).
  CO, SO2, OCS, H2O (HDO x 120): Lorentz, 1.3 x air broadening, cut 25 cm-1. CIA: 3.5e-8 cm-1 amagat-2 (x n_amagat^2 x
  dz, per unit CO2 fraction squared).
Grid: 3975-4450 cm-1 at 0.01; layers with P > 3 atm are computed at 0.05 (P > 15 atm: 0.2) and interpolated.
Usage: python3 -I 08_venus_xsec.py <hitran dir> <ucl npz> <out npz> [top km, default 60]"""
import sys, os, re, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lbl import read_par, strength, c2
hd, uf, out = sys.argv[1:4]; ZT = float(sys.argv[4]) if len(sys.argv) > 4 else 60.0   # top (km); 70 for Amendment 19
grid = np.arange(3975, 4450.0001, 0.01)
kB = 1.380649e-23; g0, M, R = 8.87, 0.04345, 8.314
zf = np.arange(0, ZT + 0.001, 0.05)
Tf = np.where(zf <= 48, 735 - 7.95 * zf, np.where(zf <= 60, 353.4 - (353.4 - 263) / 12 * (zf - 48), 263 - (263 - 190) / 30 * (zf - 60)))  # above 60 km as so2_budget/09
Pf = np.empty_like(zf); Pf[0] = 92.1
for i in range(1, len(zf)): Pf[i] = Pf[i - 1] * np.exp(-0.05 / (R * 0.5 * (Tf[i] + Tf[i - 1]) / (M * g0) / 1000))
nf = Pf * 1e5 / (kB * Tf) * 1e-6                      # cm-3
zb = np.arange(0, ZT + 0.001, 2.0); LT, LP, LN, LA2 = [], [], [], []
for a, b in zip(zb[:-1], zb[1:]):
    m = (zf >= a - 1e-9) & (zf <= b + 1e-9); w = nf[m]
    LN.append(np.trapezoid(w, zf[m]) * 1e5); LT.append((Tf[m] * w).sum() / w.sum()); LP.append((Pf[m] * w).sum() / w.sum() / 1.01325)
    LA2.append(np.trapezoid((nf[m] / 2.6867811e19) ** 2, zf[m]) * 1e5)   # amagat^2 cm
LT, LP, LN, LA2 = map(np.array, (LT, LP, LN, LA2)); NL = len(LT)
print('layers: z %s' % zb[:-1]); print('T', np.round(LT, 1)); print('P atm', np.round(LP, 3))
def chi(d, b): return np.where(d <= 3, 1.0, np.exp(-(d - 3) / b))
def layer_tau(nu0, S, g, col, step, wings, chunk=300, cut=25.0, thresh=1e-9):
    """returns dict name->tau on `grid` for one layer. wings: list of (name, kind, b) with kind 'all','near','far'."""
    gl = np.arange(grid[0] - 0.5, grid[-1] + 0.5 + step, step); res = {w[0]: np.zeros_like(gl) for w in wings}
    keep = (S * col > thresh) & (nu0 > gl[0] - cut) & (nu0 < gl[-1] + cut); nu0, S, g = nu0[keep], S[keep], g[keep]
    o = np.argsort(nu0); nu0, S, g = nu0[o], S[o], g[o]
    for s in range(0, len(nu0), chunk):
        v, Sv, gv = nu0[s:s + chunk], S[s:s + chunk], g[s:s + chunk]
        i0 = max(0, np.searchsorted(gl, v[0] - cut)); i1 = min(len(gl), np.searchsorted(gl, v[-1] + cut) + 1)
        dn = np.abs(gl[None, i0:i1] - v[:, None]); prof = Sv[:, None] * gv[:, None] / np.pi / (dn ** 2 + gv[:, None] ** 2)
        prof[dn > cut] = 0
        for name, kind, b in wings:
            if kind == 'all': res[name][i0:i1] += prof.sum(0)
            elif kind == 'near': res[name][i0:i1] += (prof * (dn <= 3)).sum(0)
            else: res[name][i0:i1] += (prof * (dn > 3) * np.exp(-(np.maximum(dn, 3) - 3) / b)).sum(0)
    return {k: np.interp(grid, gl, v) * col for k, v in res.items()}
def hit_lines(a, T, P, gfac, broad, scale=None):
    S = strength(a, T) * (scale if scale is not None else 1)
    gm = (a['gself'] if broad == 'self' else a['gair']) * gfac * P * (296.0 / T) ** a['nair']
    return a['nu'] + a['dair'] * P, S, gm
co2 = read_par(f'{hd}/CO2_k.data'); L = open(f'{hd}/CO2_k.data').read().splitlines()
Jl = np.array([int(m.group(1)) if (m := re.search(r'[PQR]\s*(\d+)', l[112:127])) else -1 for l in L])
i1 = co2['iso'] == '1'
Jtab = np.arange(0, 200); gJ = np.full(200, np.nan); nJ = np.full(200, np.nan)
for j in Jtab:
    m = i1 & (Jl == j)
    if m.sum() >= 3: gJ[j] = co2['gself'][m].mean(); nJ[j] = co2['nair'][m].mean()
ok = np.isfinite(gJ); gJ = np.interp(Jtab, Jtab[ok], gJ[ok]); nJ = np.interp(Jtab, Jtab[ok], nJ[ok])
U = np.load(uf); Uq = lambda T: np.interp(T, U['pfT'], U['pfQ'])
um = U['nu'] >= 4000; Unu, US, UE, UJ = U['nu'][um], U['S296'][um], U['E'][um], np.clip(U['J'][um].astype(int), 0, 199)
def sub(a, m): return {k: v[m] for k, v in a.items()}
H1lo = sub(co2, i1 & (co2['nu'] < 4000)); H1hi = sub(co2, i1 & (co2['nu'] >= 4000)); Hmin = sub(co2, ~i1)
oth = {}
for name, fn in [('CO', 'CO_k'), ('SO2', 'SO2_k'), ('OCS', 'OCS_k'), ('H2O', 'H2O_k')]: oth[name] = read_par(f'{hd}/{fn}.data')
hdo = np.where(oth['H2O']['iso'] == '4', 120.0, 1.0)
OUT = {k: np.zeros((NL, len(grid)), np.float32) for k in
       ['H1lo_near', 'H1lo_far20', 'H1lo_far14', 'H1lo_far26', 'H1hi_near', 'H1hi_far20', 'H1hi_far14', 'H1hi_far26',
        'Hmin_near', 'Hmin_far20', 'Hmin_far14', 'Hmin_far26', 'U1_near', 'U1_far20', 'CO', 'SO2', 'OCS', 'H2O']}
W_H = [('near', 'near', 0), ('far20', 'far', 20.), ('far14', 'far', 14.), ('far26', 'far', 26.)]
for l in range(NL):
    T, P, col = LT[l], LP[l], LN[l]; step = 0.01 if P < 3 else (0.05 if P < 15 else 0.2)
    for nm, a in [('H1lo', H1lo), ('H1hi', H1hi), ('Hmin', Hmin)]:
        r = layer_tau(*hit_lines(a, T, P, 1.0, 'self'), col, step, W_H)
        for k, v in r.items(): OUT[f'{nm}_{k}'][l] = v
    SU = US * Uq(296.0) / Uq(T) * np.exp(-c2 * UE * (1 / T - 1 / 296.0)) * (1 - np.exp(-c2 * Unu / T)) / (1 - np.exp(-c2 * Unu / 296.0))
    gU = gJ[UJ] * P * (296.0 / T) ** nJ[UJ]
    r = layer_tau(Unu, SU, gU, col, step, W_H[:2])
    OUT['U1_near'][l] = r['near']; OUT['U1_far20'][l] = r['far20']
    for name, a in oth.items():
        r = layer_tau(*hit_lines(a, T, P, 1.3, 'air', hdo if name == 'H2O' else None), col, step, [('all', 'all', 0)], thresh=1e-13)
        OUT[name][l] = r['all']
    print('layer %2d z %4.1f T %5.1f P %7.3f step %.2f  CO2(H) max %.3g  U1 max %.3g  SO2 max %.3g' %
          (l, zb[l], T, P, step, (OUT['H1hi_near'][l] + OUT['H1hi_far20'][l]).max(), (OUT['U1_near'][l]).max(), OUT['SO2'][l].max()), flush=True)
np.savez(out, grid=grid, zb=zb, T=LT, P=LP, col=LN, cia=LA2 * 3.5e-8, **OUT)
print('saved', out)
