"""BHMIE Mie extinction (Bohren & Huffman) and sulfuric acid optical constants.
Importable module. load_pw(path) reads Palmer & Williams 1975 n,k tables.
"""
import numpy as np

def bhmie_qext_qabs(x, m):
    """Return Qext, Qsca for size parameter x and complex index m (m = n + ik)."""
    nstop = int(x + 4.05 * x ** (1 / 3) + 2)
    y = m * x
    nmx = int(max(nstop, abs(y)) + 15)
    D = np.zeros(nmx + 1, dtype=complex)
    for n in range(nmx, 0, -1):
        D[n - 1] = n / y - 1 / (D[n] + n / y)
    psi0, psi1 = np.cos(x), np.sin(x)
    chi0, chi1 = -np.sin(x), np.cos(x)
    xi1 = complex(psi1, -chi1)
    qext = qsca = 0.0
    for n in range(1, nstop + 1):
        psi = (2 * n - 1) * psi1 / x - psi0
        chi = (2 * n - 1) * chi1 / x - chi0
        xi = complex(psi, -chi)
        a = ((D[n] / m + n / x) * psi - psi1) / ((D[n] / m + n / x) * xi - xi1)
        b = ((D[n] * m + n / x) * psi - psi1) / ((D[n] * m + n / x) * xi - xi1)
        qext += (2 * n + 1) * (a.real + b.real)
        qsca += (2 * n + 1) * (abs(a) ** 2 + abs(b) ** 2)
        psi0, psi1 = psi1, psi
        chi0, chi1 = chi1, chi
        xi1 = complex(psi1, -chi1)
    return 2 * qext / x ** 2, 2 * qsca / x ** 2

def load_pw(path):
    lines = open(path).read().splitlines()
    blocks, cur = [], None
    for ln in lines:
        if 'cm-1' in ln and 'microns' in ln:
            cur = []; blocks.append(cur); continue
        if cur is None: continue
        p = ln.split()
        if len(p) == 8:
            try: cur.append([float(v) for v in p])
            except ValueError: pass
    re_, im_ = np.array(blocks[0]), np.array(blocks[1])
    conc = np.array([25, 38, 50, 75, 84.5, 95.6])
    return re_[:, 0], re_[:, 2:], im_[:, 2:], conc

def acid_nk(path, wn, wt):
    """n, k at wavenumbers wn (cm-1) for acid weight percent wt (linear in wt)."""
    w, n, k, conc = load_pw(path)
    o = np.argsort(w); w, n, k = w[o], n[o], k[o]
    nn = np.array([np.interp(wn, w, n[:, j]) for j in range(6)])
    kk = np.array([np.interp(wn, w, k[:, j]) for j in range(6)])
    nw = np.array([np.interp(wt, conc, nn[:, i]) for i in range(len(np.atleast_1d(wn)))])
    kw = np.array([np.interp(wt, conc, kk[:, i]) for i in range(len(np.atleast_1d(wn)))])
    return nw, kw

def lognormal_sigma_ext(wn, m_arr, rg, sg, nr=60):
    """Extinction cross-section per particle (um^2) for lognormal rg (um), sigma sg,
    at wavenumbers wn (cm-1) with indices m_arr. Also returns absorption part."""
    lnr = np.linspace(np.log(rg) - 3.5 * np.log(sg), np.log(rg) + 3.5 * np.log(sg), nr)
    r = np.exp(lnr)
    wgt = np.exp(-0.5 * ((lnr - np.log(rg)) / np.log(sg)) ** 2); wgt /= wgt.sum()
    ext = np.zeros(len(wn)); ab = np.zeros(len(wn))
    for i, (v, m) in enumerate(zip(wn, m_arr)):
        lam = 1e4 / v
        for rj, wj in zip(r, wgt):
            qe, qs = bhmie_qext_qabs(2 * np.pi * rj / lam, m)
            ext[i] += wj * qe * np.pi * rj ** 2
            ab[i] += wj * (qe - qs) * np.pi * rj ** 2
    return ext, ab

def bhmie_vec(x, m):
    """Vectorized over size parameters x (1-D array) for one complex index m.
    Returns Qext, Qsca arrays."""
    x = np.asarray(x, float)
    nstop = (x + 4.05 * x ** (1 / 3) + 2).astype(int)
    NS = nstop.max()
    y = m * x
    nmx = int(max(NS, np.abs(y).max()) + 15)
    D = np.zeros((nmx + 1, len(x)), dtype=complex)
    for n in range(nmx, 0, -1):
        D[n - 1] = n / y - 1 / (D[n] + n / y)
    psi0, psi1 = np.cos(x), np.sin(x)
    chi0, chi1 = -np.sin(x), np.cos(x)
    xi1 = psi1 - 1j * chi1
    qe = np.zeros(len(x)); qs = np.zeros(len(x))
    for n in range(1, NS + 1):
        psi = (2 * n - 1) * psi1 / x - psi0
        chi = (2 * n - 1) * chi1 / x - chi0
        xi = psi - 1j * chi
        a = ((D[n] / m + n / x) * psi - psi1) / ((D[n] / m + n / x) * xi - xi1)
        b = ((D[n] * m + n / x) * psi - psi1) / ((D[n] * m + n / x) * xi - xi1)
        on = n <= nstop
        qe += np.where(on, (2 * n + 1) * (a.real + b.real), 0)
        qs += np.where(on, (2 * n + 1) * (abs(a) ** 2 + abs(b) ** 2), 0)
        psi0, psi1 = psi1, psi
        chi0, chi1 = chi1, chi
        xi1 = psi1 - 1j * chi1
    return 2 * qe / x ** 2, 2 * qs / x ** 2

def ext_table(wn, m_arr, rgs, sg, nr=40):
    """sigma_ext (um^2) table [len(rgs), len(wn)] for lognormal distributions."""
    out = np.zeros((len(rgs), len(wn)))
    lo = np.log(min(rgs)) - 3.5 * np.log(sg); hi = np.log(max(rgs)) + 3.5 * np.log(sg)
    lnr = np.linspace(lo, hi, 400); r = np.exp(lnr)
    W = np.exp(-0.5 * ((lnr[None, :] - np.log(np.asarray(rgs))[:, None]) / np.log(sg)) ** 2)
    W /= W.sum(1, keepdims=True)
    for i, (v, m) in enumerate(zip(wn, m_arr)):
        qe, qs = bhmie_vec(2 * np.pi * r * v / 1e4, m)
        out[:, i] = W @ (qe * np.pi * r ** 2)
    return out
