import sys, numpy as np
from scipy.signal import fftconvolve
T = np.load(sys.argv[1]); W = np.load(sys.argv[2]); S = np.load(sys.argv[3]); fw = float(sys.argv[4])
grid = T['grid']; p = T['params']; am = float(T['airmass'])
tau = p[0]*T['tau_H2O'] + p[1]*T['tau_CH4'] + p[2]*T['tau_CO2'] + T['tau_N2O']
s = fw/2.355/0.005; x = np.arange(-int(5*s)-1, int(5*s)+2); g = np.exp(-0.5*(x/s)**2)
Tc = fftconvolve(np.exp(-tau*am), g/g.sum(), 'same')
nu = W['nu']; star = S['spec']; sh = np.arange(-0.2, 0.2001, 0.002)
for k in range(4, 27):
    row = []
    for s0 in range(150, 1800, 110):
        xs = np.arange(s0, s0+140); tt = np.interp(nu[k, xs], grid, Tc)
        if 1 - tt.min() < 0.1: row.append('   .  '); continue
        y = star[k, xs]; y = y/np.polyval(np.polyfit(xs, y/np.maximum(tt, .05), 1), xs)
        cc = [np.corrcoef(y, np.interp(nu[k, xs]+d, grid, Tc))[0, 1] for d in sh]; j = int(np.argmax(cc))
        row.append('%+.3f' % sh[j] if cc[j] > 0.8 else '   ?  ')
    print('%2d' % k, ' '.join(row))
