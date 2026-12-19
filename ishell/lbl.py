"""Shared line handling for the Amendment 17 iSHELL retrieval: HITRAN .par reader, line strengths at T,
and Lorentz/Voigt-free absorption on a wavenumber grid (Lorentz, valid below about 65 km on Venus)."""
import numpy as np
c2 = 1.4387769
def read_par(fn):
    L = open(fn).read().splitlines()
    a = dict(mol=np.array([int(l[0:2]) for l in L]), iso=np.array([l[2] for l in L]),
             nu=np.array([float(l[3:15]) for l in L]), S=np.array([float(l[15:25]) for l in L]),
             gair=np.array([float(l[35:40]) for l in L]), gself=np.array([float(l[40:45]) for l in L]),
             E=np.array([float(l[45:55]) for l in L]), nair=np.array([float(l[55:59]) for l in L]),
             dair=np.array([float(l[59:67]) for l in L]))
    return a
_Q = {}
def Qratio(mol, iso, T):
    import hapi
    key = (mol, iso, round(T, 1))
    if key not in _Q:
        isoi = int(iso) if iso.strip().isdigit() else 10 + 'ABCDEF'.index(iso.strip()) if iso.strip() else 1
        if iso.strip() == '0': isoi = 10
        _Q[key] = hapi.partitionSum(mol, isoi, 296.0) / hapi.partitionSum(mol, isoi, T)
    return _Q[key]
def strength(a, T):
    q = np.array([Qratio(m, i, T) for m, i in zip(a['mol'], a['iso'])]) if len(set(zip(a['mol'], a['iso']))) > 1 else \
        np.full(len(a['nu']), Qratio(a['mol'][0], a['iso'][0], T))
    return a['S'] * q * np.exp(-c2 * a['E'] * (1 / T - 1 / 296.0)) * (1 - np.exp(-c2 * a['nu'] / T)) / (1 - np.exp(-c2 * a['nu'] / 296.0))
def lorentz_tau(grid, a, T, P_atm, column, broad='air', gfac=1.0, wing=None, cut=25.0, chunk=400):
    """optical depth on grid for a column (molecules cm-2) at T, P; gamma from HITRAN (air or self) x gfac.
    wing: function of |dnu| giving a far-wing multiplier (chi factor), or None."""
    S = strength(a, T)
    g = (a['gself'] if broad == 'self' else a['gair']) * gfac * P_atm * (296.0 / T) ** a['nair']
    nu0 = a['nu'] + a['dair'] * P_atm
    tau = np.zeros_like(grid)
    sel = (nu0 > grid[0] - cut) & (nu0 < grid[-1] + cut) & (S > 0)
    nu0, S, g = nu0[sel], S[sel], g[sel]
    for s in range(0, len(nu0), chunk):
        dn = grid[None, :] - nu0[s:s + chunk, None]
        prof = g[s:s + chunk, None] / np.pi / (dn ** 2 + g[s:s + chunk, None] ** 2)
        if wing is not None: prof = prof * wing(np.abs(dn))
        prof[np.abs(dn) > cut] = 0
        tau += (S[s:s + chunk, None] * prof).sum(0)
    return tau * column
