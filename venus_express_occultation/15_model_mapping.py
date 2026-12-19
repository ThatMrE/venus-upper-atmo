# usage: python3 -I 15_model_mapping.py DIFF_NPZ D_KM
# Approximate ray altitude for each block using a VIRA-like refractivity model (N = 370 at 50 km, piecewise scale heights),
# thin-screen geometry: h_sl = a - D*alpha(a). Also predicted defocusing to compare with the observed X loss.
import sys, numpy as np
rows = np.load(sys.argv[1])['rows']; D = float(sys.argv[2]); R = 6051.8
hz = np.arange(30, 120, 0.05)
# VIRA mid-latitude-like number density scale heights: ~6.2 km below 55 km, ~5.0 km 55-70, ~4.2 km above
H = np.interp(hz, [30, 50, 60, 70, 120], [6.4, 6.0, 5.2, 4.6, 4.2])   # smooth scale height (km)
lnN = np.log(370.0) - np.cumsum(np.r_[0, np.diff(hz) / H[1:]]); N = np.exp(lnN - (lnN[np.argmin(abs(hz - 50))] - np.log(370.0)))
n = 1 + N * 1e-6; r = R + hz; a = n * r
dlnn_dx = np.gradient(np.log(n), a)          # x = n r = a along the profile
alpha = np.empty(len(a))
for i in range(len(a)):
    u = np.arccosh(np.clip(a[i:] / a[i], 1, None))  # dx / sqrt(x^2 - a^2) = du removes the singularity
    alpha[i] = -2 * a[i] * np.trapezoid(dlnn_dx[i:], u)
p = a - D * np.tan(alpha); hsl = p - R
dpda = np.gradient(p, a); Phi = 10 * np.log10(np.clip((a / p) / dpda, 1e-9, None))
ok = (hz > 44.5)
print('model: ray altitude at which h_sl = 0: %.1f km; critical refraction below %.1f km' % (np.interp(0, hsl[ok], hz[ok]), hz[np.argmax(dpda > 0)] if (dpda <= 0).any() else hz[0]))
print(' t(s)  h_sl   ray alt(model)  defocus(model)  X loss(obs)   S-X (obs)')
for t_, hs, LX, sr, ss, snr in rows:
    hh = np.interp(hs, hsl[ok], hz[ok]); ph = np.interp(hs, hsl[ok], Phi[ok])
    LS = 10 * np.log10(max(sr, 1e-6))
    print('%6.0f %6.0f %8.1f %12.1f %12.1f %10.1f%s' % (t_, hs, hh, ph, LX, LS - LX, '' if sr > 0.12 else '   (S at noise floor)'))
