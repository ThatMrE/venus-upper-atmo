import sys, numpy as np, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from occ_lib import *
d = sys.argv[1]
A = load(os.path.join(d, 'mgn_abs.dat'), 12); R = load(os.path.join(d, 'mgn_rtpd.dat'), 16)
for orb in (3212, 3213, 3214):
    r = np.array([x[2:] for x in R if x[0] == 'S' and x[1] == orb]); r = r[np.argsort(r[:, 0])]
    out = {}
    for b, f in (('S', FS), ('X', FX)):
        a = np.array([x[2:] for x in A if x[0] == b and x[1] == orb]); a = a[np.argsort(a[:, 0])]
        T = np.interp(a[:, 0], r[:, 0], r[:, 3]); P = np.interp(a[:, 0], r[:, 0], r[:, 5])
        out[b] = dict(z=a[:, 0], al=a[:, 1], sd=a[:, 2], q=a[:, 3], qsd=a[:, 4], T=T, P=P, co2=co2_abs(f, P, T))
    print('orbit', orb, 'S z %.1f-%.1f  X z %.1f-%.1f' % (out['S']['z'].min(), out['S']['z'].max(), out['X']['z'].min(), out['X']['z'].max()))
    print('  z    T     P    aS      sdS     co2S    qS    | aX      sdX     co2X    qX   | resX/resS  K_S=res/q  K_X')
    for z in np.arange(35, 56, 1.0):
        v = {}
        for b in 'SX':
            o = out[b]; v[b] = [np.interp(z, o['z'], o[k]) for k in ('al', 'sd', 'co2', 'q', 'T', 'P')]
        rs, rx = v['S'][0]-v['S'][2], v['X'][0]-v['X'][2]
        print('  %2d %6.1f %5.2f %.5f %.5f %.5f %5.2f | %.5f %.5f %.5f %5.2f | %6.2f  %9.5f %9.5f' % (
            z, v['S'][4], v['S'][5], v['S'][0], v['S'][1], v['S'][2], v['S'][3], v['X'][0], v['X'][1], v['X'][2], v['X'][3],
            rx/rs if abs(rs) > 1e-6 else np.nan, rs/v['S'][3] if v['S'][3] > 0.3 else np.nan, rx/v['X'][3] if v['X'][3] > 0.3 else np.nan))
