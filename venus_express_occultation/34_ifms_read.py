# usage: python3 -I 34_ifms_read.py IFMS_DIR CHAIN DPTYPE AGTYPE OUTNPZ      e.g. ICL2 D2X AG1
# IFMS closed-loop Level 1B reader (ESA New Norcia). Doppler TAB: unwrapped NCO phase (cycles) at 10 Hz;
# the NCO frequency is its time derivative. AGC TAB: carrier level in dBm at 10 Hz.
# T = day-of-year * 86400 + UTC seconds of day (ground receive), the convention used by 22b_geom.py.
import sys, glob, numpy as np
D, CH, DP, AG, OUT = sys.argv[1:6]
def rd(pat, cols):
    T, V = [], []
    for f in sorted(glob.glob('%s/V32%sL1B_%s_*.TAB' % (D, CH, pat))):
        Tf, Vf = [], []
        for ln in open(f):
            s = ln.split()
            if len(s) < 6: continue
            hh, mm, ss = s[1][11:].split(':'); Tf.append(int(float(s[2])) * 86400 + int(hh) * 3600 + int(mm) * 60 + float(ss))
            Vf.append([float(s[3])] + [float(s[c]) for c in cols])
        if not Tf: continue
        Tf = np.array(Tf); Vf = np.array(Vf)
        if pat.startswith('D'):
            # Doppler files: exact sample times from the 17.5 MHz NCO clock count (later files round ET to 1 ms too)
            cc = Vf[:, 1] / 17.5e6; Tf = np.median(Tf - cc) + cc; Vf[:, 0] = np.nan
        T.extend(Tf); V.extend(Vf)
    T = np.array(T); V = np.array(V)
    # AGC: time strings are truncated to ms; use the ET column (constant ET - UTC offset within the day)
    if np.isfinite(V[:, 0]).all(): T = V[:, 0] - np.median(V[:, 0] - T)
    V = V[:, 1:]; o = np.argsort(T); T, V = T[o], V[o]; k = np.r_[True, np.diff(T) > 0]
    return T[k], V[k]
Td, Vd = rd(DP, [4, 5, 6, 7]); Ta, Va = rd(AG, [4, 5])
cnt, ph, spur, dd = Vd.T
# NCO frequency from the phase difference over the clock count interval (17.5 MHz NCO clock)
dt_c = np.diff(cnt) / 17.5e6; dt_t = np.diff(Td)
fr = np.diff(ph) / dt_t; Tm = 0.5 * (Td[1:] + Td[:-1])
ok = (np.abs(dt_t - 0.1) < 1e-4)
print('%s %s: %d Doppler samples %s..%s  gaps>0.1s %d  count dt median %.6f s  NCO f range %.1f..%.1f Hz  spurious %d' % (
    CH, DP, len(Td), Td[0] % 86400 / 3600, Td[-1] % 86400 / 3600, (~ok).sum(), np.median(dt_c), fr[ok].min(), fr[ok].max(), int(spur.sum())))
print('%s %s: %d AGC samples' % (CH, AG, len(Ta)))
agc = np.interp(Tm, Ta, Va[:, 0], left=np.nan, right=np.nan)
np.savez(OUT, T=Tm[ok], nco=fr[ok], agc=agc[ok], dd=0.5 * (dd[1:] + dd[:-1])[ok], spur=spur[1:][ok], Ta=Ta, agc_raw=Va[:, 0])
