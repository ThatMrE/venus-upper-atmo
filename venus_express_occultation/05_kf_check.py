# usage: python3 -I 05_kf_check.py VOL DATADIR KDIR1 KDIR2 SEG
# Near critical refraction a ~ const, so alpha ~ (a - p)/D and d(res)/dp = -KF f vy/(c D).
# Fits the deep linear part of the residual to measure the effective two-way factor KF.
import sys, os, runpy, numpy as np
sys.argv = ['04_invert.py', sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], '/dev/null', '/tmp/claude-0/s/021007630995/scratchpad/kf.npz', sys.argv[5]]
os.environ['KF'] = '2'
g = runpy.run_path('/home/user/venus_express_occultation/04_invert.py')
h_sl, res, Dl, VY, Lx, nz = g['h_sl'], g['res'], g['Dl'], g['VY'], g['Lx'], g['Lx_noise']
for lo, hi in [(-150, -50), (-100, -20), (-60, 0), (0, 40)]:
    m = (h_sl > lo) & (h_sl < hi) & (Lx > nz + 12)
    if m.sum() < 30: print(lo, hi, 'too few'); continue
    s = np.polyfit(h_sl[m], res[m], 1)[0]
    kf = -s * g['C'] * np.median(Dl[m]) / (g['FXHZ'] * np.median(VY[m]))
    print('h_sl %d..%d: slope %.2f Hz/km  D=%.0f km  vy=%.3f km/s  -> KF_est=%.2f (lower bound)' % (lo, hi, s, np.median(Dl[m]), np.median(VY[m]), abs(kf)))
