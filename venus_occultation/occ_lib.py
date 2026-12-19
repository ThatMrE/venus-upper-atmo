"""Opacity models, all in dB/km with p in atm, T in K, q as volume fraction.
Coefficients from Akins et al. 2023 (arXiv:2304.02006) Tables 1, 4, 5, which summarise
Ho et al. 1966, Kolodner & Steffes 1998, Fahd & Steffes 1992."""
import numpy as np
FS, FX = 2.298, 8.426   # Magellan carrier frequencies, GHz
ATM = 1.01325
def load(path, ncol):
    rows = []
    for ln in open(path):
        p = ln.split()
        if len(p) == ncol and p[0] in ('S', 'X'):
            rows.append((p[0], int(p[1])) + tuple(float(v) for v in p[2:]))
    return rows
def co2_abs(f, p_bar, T, qco2=0.965, qn2=0.035):
    p = p_bar / ATM
    return 1.15e8 * (qco2**2 + 0.25*qco2*qn2 + 0.0054*qn2**2) * f**2 * p**2 * T**-5
def h2so4_k(band, p_bar, T):
    """dB/km per unit volume fraction. Lab frequencies 2.26 / 8.39 GHz, scaled to the carrier by f^1.15 (small)."""
    p = p_bar / ATM; th = 553.0 / T
    if band == 'S': return 106.58 * p**1.333 * th**3.2 * (FS/2.26)**1.15
    return 451.76 * p**1.283 * th**3.0 * (FX/8.39)**1.15
def so2_k(band, p_bar, T):
    p = np.atleast_1d(p_bar / ATM).astype(float); th = 300.0 / np.atleast_1d(T).astype(float)
    if band == 'S':
        k = np.where(p >= 1.5, 1.36 * p**1.18 * th**2.74, 1.36 * p**1.19 * th**2.65) * (FS/2.26)**2
    else:
        k = np.where(p >= 1.5, 19.10 * p**1.15 * th**2.72, 21.68 * p**0.89 * th**2.48) * (FX/8.39)**2
    return k
