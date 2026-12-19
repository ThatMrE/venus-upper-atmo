# usage: python3 -I 38_screen_passes.py VRA_D2X_TXT KDIR [KDIR ...] > table
# Screen VeRa volumes for Earth occultations seen from New Norcia: for each volume, step through the
# recorded span (first X Doppler file stamp yyDDDhhmm, 6 min per file) every 10 s and find straight-line
# ingress / egress (ray tangent height crossing 0 with the spacecraft behind Venus). Tangent latitude at each.
import sys, glob, numpy as np, spiceypy as sp
for kd in sys.argv[2:]:
    for k in sorted(glob.glob(kd + '/*.BSP') + glob.glob(kd + '/*.TLS') + glob.glob(kd + '/*.BPC') + glob.glob(kd + '/*.TPC') + glob.glob(kd + '/*.TF')):
        sp.furnsh(k)
R = 6051.8
vols = {}
for ln in open(sys.argv[1]):
    s = ln.split(); v, ch, n, st = s[0].replace('.tab', ''), s[1], int(s[2]), s[3]
    if st[:2] not in ('08', '09', '10', '11', '12'): continue
    if v not in vols or ch == 'ICL2': vols[v] = (ch, n, st)
def geo(et):
    lt = sp.spkezr('-248', et, 'J2000', 'CN', 'NEW_NORCIA')[1]; ett = et - lt
    r = np.array(sp.spkpos('-248', ett, 'J2000', 'NONE', 'VENUS')[0])
    e = np.array(sp.spkpos('NEW_NORCIA', et, 'J2000', 'NONE', 'SSB')[0]) - np.array(sp.spkpos('-248', ett, 'J2000', 'NONE', 'SSB')[0]); e /= np.linalg.norm(e)
    D = -(r @ e); tp = r + D * e; h = np.linalg.norm(tp) - R
    _, lo, la = sp.reclat(sp.pxform('J2000', 'IAU_VENUS', ett) @ tp)
    return h, D, np.degrees(la), np.linalg.norm(r)
print('# volume chain nfiles start  event utc lat D(km)')
for v, (ch, n, st) in sorted(vols.items()):
    yy, ddd, hh, mm = int(st[:2]), int(st[2:5]), int(st[5:7]), int(st[7:9])
    et0 = sp.str2et('20%02d-01-01T00:00:00' % yy) + (ddd - 1) * 86400 + hh * 3600 + mm * 60
    ts = et0 + np.arange(0, n * 360 + 1, 10.0)
    try: G = np.array([geo(t) for t in ts])
    except Exception as ex: print(v, ch, n, st, 'nokernel'); continue
    occ = (G[:, 0] < 0) & (G[:, 1] > 0); ev = []
    for i in range(1, len(ts)):
        if occ[i] and not occ[i - 1]: ev.append(('in', i))
        if occ[i - 1] and not occ[i]: ev.append(('eg', i - 1))
    if not ev: print(v, ch, n, st, 'none'); continue
    for k, i in ev:
        print(v, ch, n, st, k, sp.et2utc(ts[i], 'ISOC', 0), '%.1f' % G[i, 2], '%.0f' % G[i, 1])
