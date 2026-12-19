# usage: python3 -I 18_expected.py
# Expected two-band differential A_X - A_S (dB) along a limb path vs tangent altitude, VEX frequencies.
# VIRA (low latitude) p, T; Akins et al. 2023 opacity laws (occ_lib); straight-line limb integration
# (ray bending lengthens the path near critical refraction, so values below ~47 km are underestimates).
import sys, numpy as np
sys.path.insert(0, '/home/user/venus_occultation'); import occ_lib as L
L.FS, L.FX = 2.2960, 8.4189
zt = np.array([30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80])
Tt = np.array([496.9, 455.5, 417.6, 385.4, 350.5, 302.3, 262.8, 243.2, 229.8, 215.4, 197.1])
pt = np.array([9.85, 5.92, 3.50, 1.99, 1.066, 0.5314, 0.2357, 0.09765, 0.0369, 0.01325, 0.00476])
R = 6051.8
def atm(z): return np.exp(np.interp(z, zt, np.log(pt))), np.interp(z, zt, Tt)
def so2(z):   # ppm: ~150 below the clouds, depleted through and above them
    return np.exp(np.interp(z, [30, 50, 57, 62, 70, 80], np.log([150, 150, 100, 10, 0.5, 0.1])))
def vap(z, qpk):   # ppm: sub-cloud H2SO4 vapor, peak near 40-44 km, ~0 above the cloud base
    return qpk * np.exp(np.interp(z, [30, 36, 40, 44, 47, 50, 52, 80], np.log([0.05, 0.5, 1, 1, 0.35, 0.08, 0.01, 1e-4])))
def kdiff(z, which, qpk=0):
    p, T = atm(z)
    if which == 'co2': return L.co2_abs(L.FX, p, T) - L.co2_abs(L.FS, p, T)
    if which == 'so2': return (L.so2_k('X', p, T) - L.so2_k('S', p, T)) * so2(z) * 1e-6
    if which == 'vap': return (L.h2so4_k('X', p, T) - L.h2so4_k('S', p, T)) * vap(z, qpk) * 1e-6
def limb(h0, which, qpk=0):
    s = np.linspace(0, 1500, 6001); r = np.sqrt((R + h0) ** 2 + s ** 2); z = r - R
    k = kdiff(z, which, qpk); return 2 * np.trapezoid(np.where(z < 80, k, 0), s)
if __name__ == '__main__':
    print('tangent  CO2    SO2    vapor(qpk=5)  (10)   (15)   total(10 ppm peak)   A_S/A_X ratios: vapor %.2f  SO2 %.3f  CO2 %.3f' % (
        L.h2so4_k('S', 2., 380) / L.h2so4_k('X', 2., 380), L.so2_k('S', 2., 380)[0] / L.so2_k('X', 2., 380)[0], (L.FS / L.FX) ** 2))
    for h in [62, 58.5, 55.5, 52.5, 49.5, 46.5, 44, 42, 40]:
        c, s2 = limb(h, 'co2'), limb(h, 'so2')[()] if np.ndim(limb(h, 'so2')) else limb(h, 'so2')
        v = [limb(h, 'vap', q) for q in (5, 10, 15)]
        print('%5.1f  %6.2f %6.2f  %8.2f %8.2f %6.2f   %8.2f' % (h, c, s2, v[0], v[1], v[2], c + s2 + v[1]))
