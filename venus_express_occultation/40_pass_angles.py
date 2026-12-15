# usage: python3 -I 40_pass_angles.py SCREEN_TXT KDIR > table
# Sun-Venus-Earth angle at each screened event (quadrature, 75 to 95 deg, means HGA2: X only, no limb slews).
import sys, glob, numpy as np, spiceypy as sp
for k in sorted(glob.glob(sys.argv[2] + '/*.BSP') + glob.glob(sys.argv[2] + '/*.TLS') + glob.glob(sys.argv[2] + '/*.TPC')): sp.furnsh(k)
for ln in open(sys.argv[1]):
    s = ln.split()
    if len(s) < 8 or s[4] not in ('in', 'eg'): continue
    et = sp.str2et(s[5]); v = np.array(sp.spkpos('SUN', et, 'J2000', 'NONE', 'VENUS')[0]); e = np.array(sp.spkpos('EARTH', et, 'J2000', 'NONE', 'VENUS')[0])
    print(' '.join(s), '%.1f' % np.degrees(np.arccos(v @ e / np.linalg.norm(v) / np.linalg.norm(e))))
