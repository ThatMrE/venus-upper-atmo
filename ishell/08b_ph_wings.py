"""Amendment 20: CO2 far-wing absorption with the Perrin and Hartmann 1989 chi factor, per layer.
chi = 1 (|d| < 3); exp(-B1 (|d| - 3)) to 30; exp(-27 B1 - B2 (|d| - 30)) to 120; exp(-27 B1 - 90 B2 - B3 (|d| - 120));
constant beyond 300 cm-1; lines cut at 500 cm-1. B1 = 0.0888 - 0.160 exp(-0.0041 T), B2 = 0.0526 exp(-0.00152 T),
B3 = 0.0232. Variants: nominal, B x 1.3 ('lo', less wing) and B x 0.7 ('hi', more wing).
Output: the wing part |d| > 3 cm-1 only (the |d| <= 3 core comes from 08 *_near, unchanged), on the 08 grid.
  3 < |d| <= 25: lines within the grid +/- 25 cm-1, on the 08 fine step for the layer pressure;
  25 < |d| <= 500: all lines 3450-4950 cm-1, on a 0.5 cm-1 grid (smooth), then interpolated.
Line sets: 'H' = HITRAN 2020, all isotopologues. 'U' = 12C16O2 from UCL-4000 for 4000-4460 cm-1 (as 08 U1) and from
HITRAN elsewhere; other isotopologues from HITRAN. Broadening as 08 (HITRAN self widths; UCL takes the HITRAN mean
at its lower-state J). Layers, T, P, columns from the 08 run with top 70 km.
Usage: python3 -I 08b_ph_wings.py <CO2_ph.data (3450-4950)> <ucl npz> <xsec70.npz> <out.npz>"""
import sys, os, re, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lbl import read_par, strength, c2
pf, uf, xf, out = sys.argv[1:5]
X = np.load(xf); grid = X['grid']; LT, LP, LN = X['T'], X['P'], X['col']; NL = len(LT)
co2 = read_par(pf); L = open(pf).read().splitlines()
Jl = np.array([int(m.group(1)) if (m := re.search(r'[PQR]\s*(\d+)', l[112:127])) else -1 for l in L])
i1 = co2['iso'] == '1'
gJ = np.full(200, np.nan); nJ = np.full(200, np.nan)
for j in range(200):
    m = i1 & (Jl == j)
    if m.sum() >= 3: gJ[j] = co2['gself'][m].mean(); nJ[j] = co2['nair'][m].mean()
ok = np.isfinite(gJ); J = np.arange(200); gJ = np.interp(J, J[ok], gJ[ok]); nJ = np.interp(J, J[ok], nJ[ok])
U = np.load(uf); Uq = lambda T: np.interp(T, U['pfT'], U['pfQ'])
um = U['nu'] >= 4000; Unu, US, UE, UJ = U['nu'][um], U['S296'][um], U['E'][um], np.clip(U['J'][um].astype(int), 0, 199)
def sub(a, m): return {k: v[m] for k, v in a.items()}
keepH_for_U = ~(i1 & (co2['nu'] >= 4000) & (co2['nu'] <= 4460))
def lines(case, T, P):
    a = co2 if case == 'H' else sub(co2, keepH_for_U)
    S = strength(a, T); g = a['gself'] * P * (296.0 / T) ** a['nair']; nu = a['nu'] + a['dair'] * P
    if case == 'U':
        SU = US * Uq(296.0) / Uq(T) * np.exp(-c2 * UE * (1 / T - 1 / 296.0)) * (1 - np.exp(-c2 * Unu / T)) / (1 - np.exp(-c2 * Unu / 296.0))
        nu = np.concatenate([nu, Unu]); S = np.concatenate([S, SU]); g = np.concatenate([g, gJ[UJ] * P * (296.0 / T) ** nJ[UJ]])
    return nu, S, g
def chi(d, T, f):
    B1 = f * (0.0888 - 0.160 * np.exp(-0.0041 * T)); B2 = f * 0.0526 * np.exp(-0.00152 * T); B3 = f * 0.0232
    d = np.minimum(d, 300.0)
    return np.where(d < 3, 1.0, np.where(d < 30, np.exp(-B1 * (d - 3)), np.where(d < 120, np.exp(-27 * B1 - B2 * (d - 30)),
                    np.exp(-27 * B1 - 90 * B2 - B3 * (d - 120)))))
VAR = {'nom': 1.0, 'lo': 1.3, 'hi': 0.7}
def wing(nu0, S, g, col, T, gl, dmin, dmax, chunk, thresh=1e-9):
    res = {v: np.zeros_like(gl) for v in VAR}
    k = (S * col > thresh) & (nu0 > gl[0] - dmax) & (nu0 < gl[-1] + dmax); nu0, S, g = nu0[k], S[k], g[k]
    o = np.argsort(nu0); nu0, S, g = nu0[o], S[o], g[o]
    for s in range(0, len(nu0), chunk):
        v, Sv, gv = nu0[s:s + chunk], S[s:s + chunk], g[s:s + chunk]
        i0 = max(0, np.searchsorted(gl, v[0] - dmax)); i1_ = min(len(gl), np.searchsorted(gl, v[-1] + dmax) + 1)
        if i1_ <= i0: continue
        d = np.abs(gl[None, i0:i1_] - v[:, None]); prof = Sv[:, None] * gv[:, None] / np.pi / (d ** 2 + gv[:, None] ** 2)
        prof[(d <= dmin) | (d > dmax)] = 0
        for name, f in VAR.items(): res[name][i0:i1_] += (prof * chi(d, T, f)).sum(0)
    return res
OUT = {f'{c}_ph_{v}': np.zeros((NL, len(grid)), np.float32) for c in ('H', 'U') for v in VAR}
gc = np.arange(grid[0] - 1, grid[-1] + 1.5, 0.5)
for l in range(NL):
    T, P, col = LT[l], LP[l], LN[l]; step = 0.01 if P < 3 else (0.05 if P < 15 else 0.2)
    gf = np.arange(grid[0] - 0.5, grid[-1] + 0.5 + step, step)
    for c in ('H', 'U'):
        nu0, S, g = lines(c, T, P)
        rf = wing(nu0, S, g, col, T, gf, 3.0, 25.0, 300)
        rc = wing(nu0, S, g, col, T, gc, 25.0, 500.0, 2000)
        for v in VAR: OUT[f'{c}_ph_{v}'][l] = (np.interp(grid, gf, rf[v]) + np.interp(grid, gc, rc[v])) * col
    j = np.argmin(abs(grid - 4250))
    print('layer %2d T %5.1f P %7.3f  H wing tau at 4250: nom %.3g lo %.3g hi %.3g | U nom %.3g | old far20 %.3g' % (
        l, T, P, OUT['H_ph_nom'][l, j], OUT['H_ph_lo'][l, j], OUT['H_ph_hi'][l, j], OUT['U_ph_nom'][l, j],
        X['H1lo_far20'][l, j] + X['H1hi_far20'][l, j] + X['Hmin_far20'][l, j]), flush=True)
np.savez(out, grid=grid, **OUT)
