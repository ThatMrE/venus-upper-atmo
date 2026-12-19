# usage: python3 -I 22a_doppler_diag.py XONLY_NPZ KDIR STATION OUTNPZ
# 1 Hz observed X sky frequency vs one-way relativistic predicted Doppler (SSB frame, light-time solved by SPICE),
# plus straight-line ray height. Prints a coarse residual table to locate mode switches and the occultation.
import sys, glob, numpy as np, spiceypy as sp
XN, KD, ST, OUT = sys.argv[1:5]
for k in sorted(glob.glob(KD + '/*.BSP') + glob.glob(KD + '/*.TLS') + glob.glob(KD + '/*.BPC') + glob.glob(KD + '/*.TPC') + glob.glob(KD + '/*.TF')):
    sp.furnsh(k)
R = 6051.8; C = 299792.458
GM = {'SUN': 1.32712440018e11, 'VENUS': 3.24859e5, 'EARTH': 3.986004418e5, 'MOON': 4902.8}
x = np.load(XN); T, fxb, FsX, Kx, px = x['T'], x['fxb'], x['FsubX'], float(x['Kx']), x['px']
sky = Kx - FsX + fxb
n = len(T) // 10 * 10
T1 = T[:n].reshape(-1, 10).mean(1); sky1 = sky[:n].reshape(-1, 10).mean(1); p1 = px[:n].reshape(-1, 10).mean(1)
doy0 = int(T[0] // 86400); et0 = sp.str2et('2007-01-01T00:00:00') + (doy0 - 1) * 86400.0
def U(pos, bodies, et):
    u = 0.0
    for b in bodies:
        bp = np.array(sp.spkpos(b, et, 'J2000', 'NONE', 'SSB')[0]); u += GM[b] / np.linalg.norm(pos - bp)
    return u
ratio = np.empty(len(T1)); hsl = np.empty(len(T1)); D = np.empty(len(T1)); vperp = np.empty(len(T1)); vpar = np.empty(len(T1))
for i, tt in enumerate(T1):
    et = et0 + (tt - doy0 * 86400)
    # receive at station at et; transmit time via converged light time (CN+S not used: we want geometric, Shapiro handled below)
    st_r = np.array(sp.spkezr(ST, et, 'J2000', 'NONE', 'SSB')[0])
    st, lt = sp.spkezr('-248', et, 'J2000', 'CN', ST)
    ett = et - lt
    st_t = np.array(sp.spkezr('-248', ett, 'J2000', 'NONE', 'SSB')[0])
    nvec = st_r[:3] - st_t[:3]; nvec /= np.linalg.norm(nvec)
    vt, vr = st_t[3:], st_r[3:]
    Ut = U(st_t[:3], ['SUN', 'VENUS'], ett); Ur = U(st_r[:3], ['SUN', 'EARTH', 'MOON'], et)
    # Shapiro delay rate is small (<0.01 Hz) except near solar conjunction: ignored
    ratio[i] = (1 - nvec @ vr / C) / (1 - nvec @ vt / C) * (1 - Ur / C**2 - vr @ vr / (2 * C**2)) / (1 - Ut / C**2 - vt @ vt / (2 * C**2))
    # geometry relative to Venus at transmit time
    sv = np.array(sp.spkezr('-248', ett, 'J2000', 'NONE', 'VENUS')[0]); r, v = sv[:3], sv[3:]
    e = -nvec   # unit vector from station to spacecraft direction reversed: points from s/c toward Earth is nvec
    e = nvec
    lat = r - (r @ e) * e; P = np.linalg.norm(lat); hsl[i] = P - R; D[i] = -(r @ e)
    vperp[i] = v @ (lat / P); vpar[i] = v @ e
np.savez(OUT, T=T1, sky=sky1, px=p1, ratio=ratio, hsl=hsl, D=D, vperp=vperp, vpar=vpar)
t = T1 - T[0]
# f0 from first 100 s, report residuals
f0 = np.median(sky1[:100] / ratio[:100])
res = sky1 - f0 * ratio
for j in range(0, len(T1), 50):
    s = slice(j, j + 50)
    print('t %6.0f  hsl %8.0f  D %6.0f  X %6.1f dB  res %10.3f Hz  sd %.3f  sky %.1f' % (t[j], hsl[j], D[j], 10 * np.log10(max(np.median(p1[s]), 1e-12)), np.median(res[s]), np.std(np.diff(res[s])) / 1.414, sky1[j]))
