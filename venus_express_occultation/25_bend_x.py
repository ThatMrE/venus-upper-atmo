# usage: python3 -I 25_bend_x.py OUTNPZ label:GEO_NPZ:KIND [label:GEO_NPZ:KIND ...]     KIND = in | eg
# X-band bending inversion for any one-way open-loop segment, from 22b_geom.py output (native sky with G = -1).
#   baseline : ingress, quadratic over free space with straight-line height 150-3000 km before the occultation;
#              egress, linear over 120-800 km after it (D > 0). Residual df = sky - f_ref ratio - baseline.
#   bending  : (f/c)[v_par (cos a - 1) + v_perp sin a] = df ;  a = P cos(al) + D sin(al)
#   Abel -> n, N, p (hydrostatic, CO2/N2), T ; defocusing phi = (a/P)(da/dP) from time derivatives smoothed over W s
#   X power  : carrier power in +-5 Hz (noise removed) / free-space median ; A_X = -10 log10(ratio / phi)
# Samples are kept while the carrier is present: SNR > SNRMIN (env, default 22 dB) and a continuous frequency track.
import sys, os, numpy as np
OUT = sys.argv[1]; R = 6051.8; C = 299792.458; FX = 8.4189e9; W = int(os.environ.get('W', '15'))
def smooth(y, w):
    w = max(1, int(w) // 2 * 2 + 1); return np.convolve(np.pad(y, w // 2, mode='edge'), np.ones(w) / w, mode='valid')
res = {}
for spec in sys.argv[2:]:
    lab, GN, KIND = spec.split(':'); g = np.load(GN); t = g['T'] - g['T'][0]
    hsl, D = g['hsl'], g['D']; occ = (D > 0) & (hsl < 0)
    # carrier present: SNR > 22 dB and the sky frequency continuous (second difference < 15 Hz) over 3 neighbours
    if os.environ.get('GAPAWARE'):   # irregular sampling (closed-loop dropouts removed): time-based second difference of the detrended sky
        r0 = g['sky'] - g['sky'][0] / g['ratio'][0] * g['ratio']; d2 = np.abs(np.gradient(np.gradient(r0, g['T']), g['T']))
    else:
        d2 = np.abs(np.gradient(np.gradient(g['sky'])))
    good = (g['snr'] > float(os.environ.get('SNRMIN', '22'))) & (d2 < float(os.environ.get('D2MAX', '15')))
    good = good & np.r_[good[1:], False] & np.r_[False, good[:-1]]
    i0 = np.where(occ)[0]
    if KIND == 'in':
        ic = i0[0]; ref = (np.arange(len(t)) < ic) & (hsl > 150) & (hsl < 3000) & (D > 0); deg = 2
        seg = np.arange(len(t)) >= np.where((np.arange(len(t)) < ic) & (hsl > 250))[0][-1]
        lost = np.where(seg & ~good & (np.arange(len(t)) > ic))[0]
        seg &= np.arange(len(t)) < (lost[0] if len(lost) else len(t))
    else:
        ic = i0[-1]; ref = (np.arange(len(t)) > ic) & (hsl > 120) & (hsl < 800) & (D > 0); deg = 1
        after = np.where((np.arange(len(t)) > ic) & ((hsl > 250) | (D < 500)))[0]; iend = after[0] if len(after) else len(t)
        seg = np.arange(len(t)) <= iend
        lost = np.where(seg & ~good & (np.arange(len(t)) < ic) & (np.arange(len(t)) > ic - 2500))[0]
        seg &= np.arange(len(t)) > (lost[-1] if len(lost) else 0)
    fref = np.median(g['sky'][ref] / g['ratio'][ref]); r_ = g['sky'] - fref * g['ratio']
    cb = np.polyfit(t[ref] - t[ref][0], r_[ref], deg); df = r_ - np.polyval(cb, t - t[ref][0])
    brms = np.std(df[ref]); pfree = np.median(g['pc'][ref])
    m = seg; vp, vq = g['vperp'][m], g['vpar'][m]
    al = np.arcsin(np.clip(df[m] * C / (FX * vp), -1, 1))
    for _ in range(4): al = np.arcsin(np.clip((df[m] * C / FX - vq * (np.cos(al) - 1)) / vp, -1, 1))
    P = hsl[m] + R; a = P * np.cos(al) + D[m] * np.sin(al); tt = t[m]; xr = g['pc'][m] / pfree
    o = np.argsort(a)[::-1]; a, P, al, tt, xr = a[o], P[o], smooth(al[o], 5), tt[o], xr[o]
    asc, als = a[::-1], al[::-1]; lnn = np.zeros(len(asc))
    for i in range(len(asc) - 2):
        lnn[i] = np.trapezoid(als[i:], np.arccosh(np.clip(asc[i:] / asc[i], 1, None))) / np.pi
    lnn = lnn[::-1]; n = np.exp(lnn); r0 = a / n; h = r0 - R; N = (n - 1) * 1e6
    nd = N / (0.965 * 449.0 / 2.687e25 + 0.035 * 298.0 / 2.687e25)
    mm_ = 43.45 * 1.6605e-27; kB = 1.380649e-23; gg = 3.24859e14 / (r0 * 1e3) ** 2
    pr = np.empty(len(h)); pr[0] = max(nd[0], 0) * kB * 190
    for j in range(1, len(h)): pr[j] = pr[j - 1] + 0.5 * (nd[j] * gg[j] + nd[j - 1] * gg[j - 1]) * mm_ * (h[j - 1] - h[j]) * 1e3
    Tk = pr / np.where(nd > 0, nd, np.nan) / kB
    ot = np.argsort(tt); dadt = np.gradient(smooth(a[ot], W), tt[ot]); dPdt = np.gradient(smooth(P[ot], W), tt[ot])
    phi = np.empty(len(a)); phi[ot] = np.clip(a[ot] / P[ot] * dadt / dPdt, 1e-6, None)
    lat = np.nanmean(g['lat'][max(ic - 60, 0):ic + 60]); lst = np.nanmean(g['lst'][max(ic - 60, 0):ic + 60])
    res[lab] = dict(t=tt, a=a, P=P, al=al, h=h, N=N, p=pr / 1e5, T=Tk, phi=phi, xr=xr, lat=lat, lst=lst, D=np.median(D[m]), T0=g['T'][0])
    print('%-7s %s lat %4.0f LST %4.1f D %6.0f km | baseline deg %d rms %.3f Hz (%d s) | %d samples, h %.1f..%.1f km, alpha max %.1f mrad' % (
        lab, KIND, lat, lst, np.median(D[m]), deg, brms, ref.sum(), m.sum(), h.min(), min(h.max(), 999), al.max() * 1e3))
np.savez(OUT, labels=np.array(list(res)), **{k + '_' + lab: v for lab, d in res.items() for k, v in d.items()})
# table: T and A_X at pressure levels
zt = np.array([40, 45, 50, 55, 60, 65]); pt = np.array([3.5, 1.99, 1.066, 0.5314, 0.2357, 0.09765]); Tv = np.array([417.6, 385.4, 350.5, 302.3, 262.8, 243.2])
print('\nTemperature (K) and 1 s-binned A_X (dB) at VIRA pressure levels (VIRA T in header):')
print('%-8s' % 'seg' + ''.join('  %5.2f bar (%3.0f K)   ' % (p_, T_) for p_, T_ in zip(pt, Tv)))
for lab, d in res.items():
    s = '%-8s' % lab
    for p_ in pt:
        mk = (d['p'] > p_ / 1.12) & (d['p'] < p_ * 1.12)
        if mk.sum() < 2: s += '        .              '; continue
        ax = -10 * np.log10(max(np.mean(d['xr'][mk] / d['phi'][mk]), 1e-6))
        s += '  T %4.0f  A_X %6.2f   ' % (np.nanmedian(d['T'][mk]), ax)
    print(s)
