# usage: [YEAR=2008] python3 -I 22b_geom.py NATIVE_NPZ KDIR STATION OUTNPZ   (T is day-of-year based; YEAR defaults to 2007)
# Geometry for native 1 s samples (from 24_rsr_native_sky.py): one-way relativistic Doppler ratio, straight-line height,
# spacecraft-limb distance D, velocity components; tangent-point latitude and local solar time. Output keeps sky and power.
import sys, glob, numpy as np, spiceypy as sp
NN, KD, ST, OUT = sys.argv[1:5]
for k in sorted(glob.glob(KD + '/*.BSP') + glob.glob(KD + '/*.TLS') + glob.glob(KD + '/*.BPC') + glob.glob(KD + '/*.TPC') + glob.glob(KD + '/*.TF')):
    sp.furnsh(k)
R = 6051.8; C = 299792.458
GM = {'SUN': 1.32712440018e11, 'VENUS': 3.24859e5, 'EARTH': 3.986004418e5, 'MOON': 4902.8}
n = np.load(NN); T = n['T']
doy0 = int(T[0] // 86400); et0 = sp.str2et('%s-01-01T00:00:00' % __import__('os').environ.get('YEAR', '2007')) + (doy0 - 1) * 86400.0
def U(pos, bodies, et):
    return sum(GM[b] / np.linalg.norm(pos - np.array(sp.spkpos(b, et, 'J2000', 'NONE', 'SSB')[0])) for b in bodies)
cols = {k: np.empty(len(T)) for k in ('ratio', 'ratio_up', 'hsl', 'D', 'vperp', 'vpar', 'lat', 'lst')}
for i, tt in enumerate(T):
    et = et0 + (tt - doy0 * 86400)
    st_r = np.array(sp.spkezr(ST, et, 'J2000', 'NONE', 'SSB')[0])
    lt = sp.spkezr('-248', et, 'J2000', 'CN', ST)[1]; ett = et - lt
    st_t = np.array(sp.spkezr('-248', ett, 'J2000', 'NONE', 'SSB')[0])
    e = st_r[:3] - st_t[:3]; e /= np.linalg.norm(e); vt, vr = st_t[3:], st_r[3:]
    Ut = U(st_t[:3], ['SUN', 'VENUS'], ett); Ur = U(st_r[:3], ['SUN', 'EARTH', 'MOON'], et)
    cols['ratio'][i] = (1 - e @ vr / C) / (1 - e @ vt / C) * (1 - Ur / C**2 - vr @ vr / (2 * C**2)) / (1 - Ut / C**2 - vt @ vt / (2 * C**2))
    # up leg for a two-way (coherent) link: station transmits at ett - lt_up, spacecraft receives at ett
    lt2 = sp.spkezr(ST, ett, 'J2000', 'CN', '-248')[1]; st_u = np.array(sp.spkezr(ST, ett - lt2, 'J2000', 'NONE', 'SSB')[0])
    eu = st_t[:3] - st_u[:3]; eu /= np.linalg.norm(eu)
    cols['ratio_up'][i] = (1 - eu @ vt / C) / (1 - eu @ st_u[3:] / C)
    sv = np.array(sp.spkezr('-248', ett, 'J2000', 'NONE', 'VENUS')[0]); r, v = sv[:3], sv[3:]
    lat = r - (r @ e) * e; P = np.linalg.norm(lat)
    cols['hsl'][i] = P - R; cols['D'][i] = -(r @ e); cols['vperp'][i] = v @ (lat / P); cols['vpar'][i] = v @ e
    if i % 20 == 0:
        tp = r + cols['D'][i] * e; M = sp.pxform('J2000', 'IAU_VENUS', ett); q = M @ tp; _, lo, la = sp.reclat(q)
        sun = M @ np.array(sp.spkpos('SUN', ett, 'J2000', 'LT+S', 'VENUS')[0])
        cols['lat'][i] = np.degrees(la); cols['lst'][i] = (12 + np.degrees(lo - np.arctan2(sun[1], sun[0])) / 15) % 24
    else:
        cols['lat'][i] = np.nan; cols['lst'][i] = np.nan
np.savez(OUT, T=T, sky=n['sky'], fbb=n['fbb'], pc=n['pc'], pn=n['pn'], snr=n['snr'], **cols)
