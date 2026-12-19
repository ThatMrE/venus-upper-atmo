# usage: python3 -I 29_s_track.py S_NPZ GEO_NPZ
# Diagnostic: where is the S line in each 4 s block spectrum (from 26_s_native.py)? Prints 60 s summaries.
import sys, numpy as np
s = np.load(sys.argv[1]); g = np.load(sys.argv[2]); F = s['fgrid']; S = s['spec']
k = np.ones(5) / 5; Sm = np.array([np.convolve(r, k, 'same') for r in S])   # 1.25 Hz boxcar
pk = F[np.argmax(Sm, 1)]; pv = Sm.max(1)
hs = np.interp(s['T'], g['T'], g['hsl']); D = np.interp(s['T'], g['T'], g['D'])
for t0 in np.arange(s['T'][0], s['T'][-1], 60):
    m = (s['T'] >= t0) & (s['T'] < t0 + 60)
    if m.sum() == 0: continue
    print('t %6.0f hsl %7.0f D %6.0f  n %2d  peak val med %5.1f  peak off med %6.2f  sd %5.2f' % (t0 - s['T'][0], np.median(hs[m]), np.median(D[m]), m.sum(), np.median(pv[m]), np.median(pk[m]), np.std(pk[m])))
