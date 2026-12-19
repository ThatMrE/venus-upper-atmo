# usage: python3 -I 36_ifms_sky.py GEO_NPZ OUTNPZ
# Map the IFMS NCO frequency to sky frequency. Fit NCO = c0 + c1 t + c2 t^2 + k (ratio - 1) over free space
# (before ingress if 60 s or more are recorded there, else after egress). k gives the sign (positive on every pass
# so far) and checks the one-way scale (k / 8.4184e9 near 1). The drift terms absorb oscillator drift and the
# smooth Doppler residuals seen on some 2008+ passes; 25_bend_x.py fits its own baseline afterwards.
# sky = sign(k) (NCO - median NCO) + 8.4184e9.
import sys, numpy as np
g = dict(np.load(sys.argv[1])); T, h, D = g['T'], g['hsl'], g['D']
occ = np.where((D > 0) & (h < 0))[0]; ix = np.arange(len(T))
ref = (ix < occ[0]) & (h > 150) & (D > 0); side = 'pre'
if ref.sum() < 60: ref = (ix > occ[-1]) & (h > 150) & (h < 5000) & (D > 0); side = 'post'
t = (T[ref] - T[ref].mean()) / 600
A = np.c_[np.ones(ref.sum()), t, t * t, g['ratio'][ref] - 1]; c = np.linalg.lstsq(A, g['sky'][ref], rcond=None)[0]
A1 = A[:, [0, 3]]; c1 = np.linalg.lstsq(A1, g['sky'][ref], rcond=None)[0]
print('free-space fit (%s, %d s): k = %.6e (k/F %.4f), rms %.3f Hz with drift; without drift k/F %.4f rms %.3f Hz' % (
    side, ref.sum(), c[3], c[3] / 8.4184e9, np.std(g['sky'][ref] - A @ c), c1[1] / 8.4184e9, np.std(g['sky'][ref] - A1 @ c1)))
g['nco'] = g['sky'].copy(); g['sky'] = np.sign(c[3]) * (g['sky'] - np.median(g['sky'])) + 8.4184e9
g['fit_kF'] = np.array([c[3] / 8.4184e9, c1[1] / 8.4184e9, np.std(g['sky'][ref] * 0 + (g['nco'][ref] - A1 @ c1))])
np.savez(sys.argv[2], **g)
