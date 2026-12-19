# usage: python3 -I 13_rsr_invert.py XONLY_NPZ S_EGRESS_NPZ S_FREE_NPZ KDIR T0 T1 OUTNPZ
# Open-loop one-way egress inversion (DSS-43, 2007-06-09). X: bending -> Abel -> N, p, T; defocusing.
# Absorption: X from 0.1 s power, S from X-aided 4 s line power. Both referenced to free space after relock.
import sys, glob, numpy as np, spiceypy as sp
XN, SE, SFR, KD, T0, T1, OUT = sys.argv[1:8]; T0, T1 = float(T0), float(T1)
for k in glob.glob(KD + '/*.BSP') + glob.glob(KD + '/*.TLS') + glob.glob(KD + '/*.BPC') + glob.glob(KD + '/*.TPC'):
    sp.furnsh(k)
R = 6051.8; C = 299792.458
x = np.load(XN); T, fxb, FsX, Kx, px = x['T'], x['fxb'], x['FsubX'], float(x['Kx']), x['px']
t = T - T[0]; sky = Kx - FsX + fxb
doy0 = int(T[0] // 86400); et0 = sp.str2et('2007-01-01T00:00:00') + (doy0 - 1) * 86400.0
ET = et0 + (T - doy0 * 86400)
m = (t >= T0) & (t <= T1); ETm, skym, pxm, tm = ET[m][::2], sky[m][::2], px[m][::2], t[m][::2]   # 5 Hz
n = len(ETm); P = np.empty(n); Dl = np.empty(n); VY = np.empty(n); RR = np.empty(n)
for i, e_ in enumerate(ETm):
    st, lt = sp.spkezr('-248', e_, 'J2000', 'CN', 'DSS-43'); RR[i] = np.dot(st[:3], st[3:]) / np.linalg.norm(st[:3])
    tt = e_ - lt
    sv = sp.spkezr('-248', tt, 'J2000', 'NONE', 'VENUS')[0]
    ve = np.array(sp.spkpos('VENUS', tt, 'J2000', 'NONE', 'SSB')[0]); gs = np.array(sp.spkpos('DSS-43', e_, 'J2000', 'NONE', 'SSB')[0])
    e = gs - ve; e /= np.linalg.norm(e); r, v = np.array(sv[:3]), np.array(sv[3:])
    lat = r - (r @ e) * e; P[i] = np.linalg.norm(lat); Dl[i] = -(r @ e); VY[i] = v @ (lat / P[i])
h_sl = P - R
# one-way model: sky = f0 (1 - rr/c) + c0 + c1 (t - t_top). f0 from the top 5 s; c0, c1 chosen so that the
# bending-predicted defocusing matches the observed X power loss where X absorption is negligible (h_sl > 0).
def smooth(y, w):
    return np.convolve(np.pad(y, w // 2, mode='edge'), np.ones(w) / w, mode='valid')
top5 = tm > tm.max() - 5
f0 = np.median(skym[top5] / (1 - RR[top5] / C)); ttop = tm.max()
Xfree = np.median(pxm[top5]) * 10 ** 0  # placeholder, replaced below by free-space reference after relock
xfr = x['px'][(t > 3610) & (t < 3800)]; Xfree = np.median(xfr)
LossX_all = 10 * np.log10(np.clip(pxm, 1e-12, None) / Xfree)
def solve(c0, c1, full=False):
    res = skym - f0 * (1 - RR / C) - c0 - c1 * (tm - ttop)
    al = res * C / (8.4197e9 * VY)
    if np.median(al[h_sl < -50]) < 0: al = -al
    a = P + Dl * np.tan(al)
    ok = LossX_all > -45
    o = np.argsort(a[ok]); A_ = a[ok][o]; Pp = P[ok][o]; Als = smooth(al[ok][o], 9)
    dadp = smooth(np.gradient(A_) / np.where(np.gradient(Pp) == 0, 1e-9, np.gradient(Pp)), 25)
    Phi = 10 * np.log10(np.clip(A_ / Pp * dadp, 1e-6, None))
    Lx = smooth(LossX_all[ok][o], 21); hs = Pp - R
    sel = hs > 0
    cost = np.mean((Phi[sel] - Lx[sel]) ** 2)
    if not full: return cost
    return A_, Pp, Als, Phi, Lx, tm[ok][o], pxm[ok][o]
best = (1e9, 0, 0)
for c0 in np.arange(-60, 60.1, 2.0):
    for c1 in np.arange(-1.0, 1.01, 0.05):
        cst = solve(c0, c1)
        if cst < best[0]: best = (cst, c0, c1)
cst, c0, c1 = best
for c0b in np.arange(c0 - 2, c0 + 2.01, 0.2):
    for c1b in np.arange(c1 - 0.05, c1 + 0.051, 0.005):
        cc = solve(c0b, c1b)
        if cc < best[0]: best = (cc, c0b, c1b)
cst, c0, c1 = best
print('segment h_sl %.0f..%.0f km; D %.0f km; vy %.2f km/s; calibration c0 %.1f Hz c1 %.3f Hz/s; rms(defocus - X loss, h_sl>0) %.2f dB' % (h_sl.min(), h_sl.max(), np.median(Dl), np.median(VY), c0, c1, np.sqrt(cst)))
A_, Pp, Als, Phi, LossX, Tt, Px = solve(c0, c1, True)
lnn = np.array([np.trapezoid(Als[i:], np.arccosh(np.clip(A_[i:] / A_[i], 1, None))) / np.pi if i < len(A_) - 2 else 0 for i in range(len(A_))])
nn = np.exp(lnn); r0 = A_ / nn; h = r0 - R; N = (nn - 1) * 1e6
nd = N / (0.965 * 449.0 / 2.687e25 + 0.035 * 298.0 / 2.687e25)
mm = 43.45 * 1.6605e-27; kB = 1.380649e-23; g = 3.24859e14 / (r0 * 1e3) ** 2
oo = np.argsort(h)[::-1]; pr = np.empty(len(h)); pr[oo[0]] = max(nd[oo[0]], 0) * kB * 200
for j in range(1, len(oo)):
    i, ip = oo[j], oo[j - 1]
    pr[i] = pr[ip] + 0.5 * (nd[i] * g[i] + nd[ip] * g[ip]) * mm * (h[ip] - h[i]) * 1e3
Tk = pr / (nd * kB)
xf = np.load(SFR); Sfree = np.median(xf['sig']); se = np.load(SE)
# S: 4 s blocks; map block centre times to h via the X solution
sb_h = np.interp(se['tb'], Tt[np.argsort(Tt)], h[np.argsort(Tt)])
sb_phi = np.interp(se['tb'], Tt[np.argsort(Tt)], Phi[np.argsort(Tt)])
sb_lossX = np.interp(se['tb'], Tt[np.argsort(Tt)], smooth(LossX, 21)[np.argsort(Tt)])
sb_noise_ref = np.median(xf['noise'])
LossS = 10 * np.log10(np.clip(se['sig'], 1e-12, None) / Sfree)
S_err = 10 * np.log10(1 + se['noise'] * 3 / np.clip(se['sig'], 1e-12, None))   # rough 1-sigma in dB from radiometer noise
np.savez(OUT, h=h, N=N, p=pr, T=Tk, a=A_, pl=Pp, alpha=Als, Phi=Phi, LossX=LossX, AbsX=Phi - LossX, t=Tt,
         sb_t=se['tb'], sb_h=sb_h, sb_phi=sb_phi, LossS=LossS, AbsS=sb_phi - LossS, sb_lossX=sb_lossX, S_err=S_err,
         sb_snr=se['snr'])
for hh in [90, 80, 75, 70, 65, 60, 55, 50, 45, 40, 35]:
    i = np.argmin(abs(h - hh))
    if abs(h[i] - hh) < 1.5:
        print('h %5.1f  N %6.1f  p %.3f bar  T %4.0f K  alpha %5.2f mrad  defocus %6.1f dB  X loss %6.1f dB  X abs %5.2f dB' % (
            h[i], N[i], pr[i] / 1e5, Tk[i], Als[i] * 1e3, Phi[i], LossX[i], Phi[i] - LossX[i]))
print('S blocks (t, h, S SNR, S loss, defocus, S abs, X abs):')
for i in range(len(se['tb'])):
    print('%6.0f %6.1f km %6.1f dB  S loss %6.1f  defoc %6.1f  S abs %6.1f  X abs %6.1f' % (
        se['tb'][i], sb_h[i], se['snr'][i], LossS[i], sb_phi[i], sb_phi[i] - LossS[i], sb_phi[i] - sb_lossX[i]))
