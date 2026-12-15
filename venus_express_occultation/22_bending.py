# usage: python3 -I 22_bending.py OUTNPZ SEGSPEC [SEGSPEC ...]
#   SEGSPEC = label:DIAG_NPZ:XONLY_NPZ:S_SEG_NPZ:S_FREE_NPZ:T0:T1:REF0:REF1:REFDEG:XF0:XF1:XN0:XN1[:ALIGN_LABEL]
# Bending-angle inversion of the open-loop X-band Doppler, per segment:
#   residual Doppler  df = sky - f_ref * ratio(t) - baseline(t)    (ratio: one-way relativistic Doppler from 22a)
#   bending angle     (f/c) [ v_par (cos a - 1) + v_perp sin a ] = df          (Earth at infinity, KF = 1)
#   impact parameter  a = P cos(alpha) + D sin(alpha)
#   Abel              ln n(a0) = (1/pi) int_a0^inf alpha da / sqrt(a^2 - a0^2);  r0 = a0 / n
#   p, T              hydrostatic integration downward (CO2 96.5% / N2 3.5%), T = p / (n k)
#   defocusing        phi = (a / P) (da / dP)          (both bands, non-dispersive)
#   absorption        A_band = -10 log10( (P_band / P_free) / phi )
# Baseline: polynomial of degree REFDEG fitted over REF0..REF1 (free space, same mode). If REFDEG < 0 the segment has no
# free-space window in its own mode: its constant offset is set by matching alpha(a) to segment ALIGN_LABEL over 64-72 km.
# (A constant offset barely affects phi, which depends on d alpha / dP.)
# Per 4 s S block: X and S ratios to free space (as 17_rsr_stack.py), divided by phi, binned by RETRIEVED ray altitude.
# Two-band split per bin: A_X = V + Q, A_S = rV V + rQ Q  (V: H2SO4 vapor; Q: SO2 + CO2, which scale alike with frequency).
import sys, importlib.util, numpy as np
sys.path.insert(0, '/home/user/venus_occultation'); import occ_lib as L
spec_ = importlib.util.spec_from_file_location('exp18', '/home/user/venus_express_occultation/18_expected.py')
E = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(E)
OUT, SPECS = sys.argv[1], sys.argv[2:]
R = 6051.8; C = 299792.458; FX = 8.4189e9
def smooth(y, w):
    w = max(1, int(w) // 2 * 2 + 1)
    return np.convolve(np.pad(y, w // 2, mode='edge'), np.ones(w) / w, mode='valid')

segs = {}
for spec in SPECS:
    f = spec.split(':'); lab, DG, XN, SE, SF = f[:5]
    T0, T1, RF0, RF1 = map(float, f[5:9]); DEG = int(f[9]); XF0, XF1, XN0, XN1 = map(float, f[10:14])
    ALIGN = f[14] if len(f) > 14 else None
    d = np.load(DG); t = d['T'] - np.load(XN)['T'][0]
    x = np.load(XN); tx = x['T'] - x['T'][0]; px = x['px']
    Xf = np.median(px[(tx > XF0) & (tx < XF1)]); Xn = np.median(px[(tx > XN0) & (tx < XN1)])
    ref = (t > RF0) & (t < RF1)
    fref = np.median(d['sky'][ref] / d['ratio'][ref]) if ref.sum() else np.median(d['sky'] / d['ratio'])
    res = d['sky'] - fref * d['ratio']
    if DEG >= 0:
        cb = np.polyfit(t[ref] - RF0, res[ref], DEG); base = np.polyval(cb, t - RF0)
        print('%-7s baseline deg %d over %.0f-%.0f s: rms %.3f Hz (%d s)' % (lab, DEG, RF0, RF1, np.std(res[ref] - base[ref]), ref.sum()))
    else:
        base = np.zeros_like(t)
    df = res - base
    m = (t >= T0) & (t <= T1)
    P = d['hsl'][m] + R; D = d['D'][m]; vp = d['vperp'][m]; vq = d['vpar'][m]; dfm = df[m]; tm = t[m]
    xr1 = (d['px'][m] - Xn) / (Xf - Xn)
    def alpha_of(dfv, vp=vp, vq=vq):
        al = np.arcsin(np.clip(dfv * C / (FX * vp), -1, 1))
        for _ in range(4):   # include the v_par (cos a - 1) term
            al = np.arcsin(np.clip((dfv * C / FX - vq * (np.cos(al) - 1)) / vp, -1, 1))
        return al
    segs[lab] = dict(t=tm, P=P, D=D, df=dfm, alpha_of=alpha_of, xr=xr1, Xf=Xf, Xn=Xn, SE=SE, SF=SF, ALIGN=ALIGN, x=(tx, px))

def invert(s, offset=0.0):
    al = s['alpha_of'](s['df'] - offset)
    a = s['P'] * np.cos(al) + s['D'] * np.sin(al)
    ok = s['xr'] > 10 ** (-3.5)          # keep the X carrier more than ~5 dB above noise (35 dB below free space)
    o = np.argsort(a[ok])[::-1]          # descending impact parameter
    return dict(a=a[ok][o], P=s['P'][ok][o], al=al[ok][o], t=s['t'][ok][o], xr=s['xr'][ok][o], al_all=al, a_all=a)

def abel(a, al):
    asc = a[::-1]; als = al[::-1]; lnn = np.zeros(len(asc))
    for i in range(len(asc) - 2):
        lnn[i] = np.trapezoid(als[i:], np.arccosh(np.clip(asc[i:] / asc[i], 1, None))) / np.pi
    return lnn[::-1]

out = {}
for lab, s in segs.items():
    off = 0.0
    if s['ALIGN']:
        ref = out[s['ALIGN']]
        best = None
        for o_ in np.arange(-80, 80.01, 0.5):
            r = invert(s, o_); h_ = r['a'] - R      # compare alpha at equal impact-parameter height
            mm = (h_ > 64 + 3) & (h_ < 72 + 3)
            if mm.sum() < 5: continue
            refal = np.interp(h_[mm], (ref['a'] - R)[::-1], ref['al'][::-1])
            c = np.mean((r['al'][mm] - refal) ** 2)
            if best is None or c < best[0]: best = (c, o_)
        off = best[1]; print('%-7s offset aligned to %s: %.1f Hz' % (lab, s['ALIGN'], off))
    r = invert(s, off)
    a, Pp, al, tt = r['a'], r['P'], smooth(r['al'], 5), r['t']
    # keep the monotonic part (a decreasing with time into the atmosphere)
    lnn = abel(a, al); n = np.exp(lnn); r0 = a / n; h = r0 - R; N = (n - 1) * 1e6
    nd = N / (0.965 * 449.0 / 2.687e25 + 0.035 * 298.0 / 2.687e25)
    mm_ = 43.45 * 1.6605e-27; kB = 1.380649e-23; g = 3.24859e14 / (r0 * 1e3) ** 2
    pr = np.empty(len(h)); pr[0] = max(nd[0], 0) * kB * 190
    for j in range(1, len(h)):
        pr[j] = pr[j - 1] + 0.5 * (nd[j] * g[j] + nd[j - 1] * g[j - 1]) * mm_ * (h[j - 1] - h[j]) * 1e3
    Tk = pr / np.where(nd > 0, nd, np.nan) / kB
    # defocusing: phi = (a/P) da/dP, derivative from a local linear fit in time (both a and P smooth in t)
    import os
    W = int(os.environ.get('W', '9')); MODE = os.environ.get('DEFOC', 'grad')
    if MODE == 'grad':
        dadt = np.gradient(smooth(a, W), tt); dPdt = np.gradient(smooth(Pp, W), tt)
        phi = np.clip(a / Pp * dadt / dPdt, 1e-6, None)
    else:
        # smoothing spline of ln(alpha) vs a (ascending), then P(a) = (a - D sin al) / cos al and phi = (a/P) / (dP/da)
        from scipy.interpolate import UnivariateSpline
        Dm = np.interp(tt, segs[lab]['t'], segs[lab]['D'])
        asc = a[::-1]; la = np.log(np.clip(al[::-1], 1e-7, None)); Da = Dm[::-1]
        keep = np.r_[True, np.diff(asc) > 1e-3]; asc, la, Da = asc[keep], la[keep], Da[keep]
        wgt = np.clip(np.exp(la) / 2e-5, 0.05, 1.0)          # down-weight alpha below ~2e-5 rad (Doppler noise ~1 Hz)
        spl = UnivariateSpline(asc, la, w=wgt, s=float(os.environ.get('SPL', '1.0')) * len(asc) * 0.01)
        alf = np.exp(spl(asc)); Pm = (asc - Da * np.sin(alf)) / np.cos(alf)
        dPda = np.gradient(Pm, asc); phia = np.clip(asc / Pm / dPda, 1e-6, None)
        phi = np.interp(a, asc, phia)
    out[lab] = dict(a=a, P=Pp, al=al, t=tt, h=h, N=N, p=pr, T=Tk, phi=phi, xr=r['xr'], off=off)
    print('%-7s %d samples, ray altitude %.1f..%.1f km, alpha max %.1f mrad, D %.0f km' % (lab, len(h), h.min(), h.max(), al.max() * 1e3, np.median(s['D'])))
    print('   h(km)    N     p(bar)  T(K)   VIRA T  defocus  X loss  A_X(1 s)')
    for hh in [90, 80, 75, 70, 65, 62, 60, 58, 56, 54, 52, 50, 48, 46, 44, 42, 40]:
        i = np.argmin(abs(h - hh))
        if abs(h[i] - hh) < 0.6:
            sm = slice(max(i - 3, 0), i + 4)
            print('  %5.1f %7.1f %8.4f %6.0f %6.0f %7.2f %7.2f %7.2f' % (h[i], N[i], pr[i] / 1e5, Tk[i], np.interp(h[i], E.zt, E.Tt),
                  10 * np.log10(phi[i]), 10 * np.log10(max(np.mean(r['xr'][sm]), 1e-9)), -10 * np.log10(max(np.mean(r['xr'][sm] / phi[sm]), 1e-9))))

# ---- per 4 s block, two bands ----
rows = []
for lab, s in segs.items():
    o = out[lab]; srt = np.argsort(o['t'])
    se, sf = np.load(s['SE']), np.load(s['SF']); Sf = np.median(sf['sig'] - sf['ctrl'])
    ssd = np.std(se['ctrl']) / Sf * np.sqrt(1.25)
    tx, px = s['x']
    for i, tb in enumerate(se['tb']):
        if tb - 2 < o['t'].min() or tb + 2 > o['t'].max(): continue
        tq = np.linspace(tb - 1.95, tb + 1.95, 40)
        ph = np.interp(tq, o['t'][srt], o['phi'][srt]).mean(); hb = np.interp(tb, o['t'][srt], o['h'][srt])
        mx = (tx >= tb - 2) & (tx < tb + 2)
        xr = (px[mx].mean() - s['Xn']) / (s['Xf'] - s['Xn']); sr = (se['sig'][i] - se['ctrl'][i]) / Sf
        xsd = np.std(px[(tx > 2300) & (tx < 2800)] if lab.startswith('0112') else px[(tx > 2000) & (tx < 3000)]) / np.sqrt(40) / (s['Xf'] - s['Xn'])
        rows.append((lab, tb, hb, ph, xr, xsd, sr, ssd))
L_ = np.array([r[0] for r in rows]); B = np.array([r[1:] for r in rows], float)

# frequency-scaling ratios A_S/A_X at representative conditions (1.5 bar, 370 K ~ 47 km; 0.6 bar, 310 K ~ 54 km)
L.FS, L.FX = 2.2960, 8.4189
rV = L.h2so4_k('S', 1.5, 370) / L.h2so4_k('X', 1.5, 370)
rQ = (L.so2_k('S', 1.5, 370) / L.so2_k('X', 1.5, 370)).item()
rC = L.co2_abs(L.FS, 1.5, 370) / L.co2_abs(L.FX, 1.5, 370)
print('\nA_S/A_X ratios: H2SO4 vapor %.3f  SO2 %.3f  CO2 %.3f' % (rV, rQ, rC))

def kband(z, band, qpk=0, so2s=1.0):
    p, T = E.atm(z); f = L.FX if band == 'X' else L.FS
    return dict(co2=L.co2_abs(f, p, T), so2=np.ravel(L.so2_k(band, p, T))[0] * E.so2(z) * 1e-6 * so2s if np.ndim(z) == 0 else L.so2_k(band, p, T) * E.so2(z) * 1e-6 * so2s,
                vap=L.h2so4_k(band, p, T) * E.vap(z, qpk) * 1e-6)
def limbband(h0, band, qpk):
    s_ = np.linspace(0, 1500, 6001); z = np.sqrt((R + h0) ** 2 + s_ ** 2) - R
    k = kband(z, band, qpk); return {g: 2 * np.trapezoid(np.where(z < 80, np.ravel(k[g]), 0), s_) for g in k}

bins = [(66, 80), (62, 66), (58, 62), (55, 58), (52, 55), (49, 52), (46, 49), (43, 46), (38, 43)]
print('\nBinned by retrieved ray altitude (all segments, inverse-variance in linear ratio):')
print(' bin        n   A_X (dB)        A_S (dB)        vapor part V of A_X   SO2+CO2 part Q of A_X   | expected (VIRA, 150 ppm SO2, 10 ppm vapor): A_X  V   Q')
res_rows = []
for lo, hi in bins:
    m = (B[:, 1] >= lo) & (B[:, 1] < hi)
    if m.sum() < 2: continue
    X = B[m, 3] / B[m, 2]; S = B[m, 5] / B[m, 2]
    ex = B[m, 4] / B[m, 2]; es = B[m, 6] / B[m, 2]
    wx, ws = 1 / ex ** 2, 1 / es ** 2
    Xm, Sm = np.sum(wx * X) / wx.sum(), np.sum(ws * S) / ws.sum()
    # scatter-inflated errors
    sxm = max(1 / np.sqrt(wx.sum()), np.std(X) / np.sqrt(m.sum())); ssm = max(1 / np.sqrt(ws.sum()), np.std(S) / np.sqrt(m.sum()))
    AX = -10 * np.log10(max(Xm, 1e-6)); AS = -10 * np.log10(max(Sm, 1e-6))
    eAX = 4.343 * sxm / max(Xm, 1e-6); eAS = 4.343 * ssm / max(Sm, 1e-6)
    V = (AS - rQ * AX) / (rV - rQ); Q = AX - V
    eV = np.sqrt(eAS ** 2 + (rQ * eAX) ** 2) / (rV - rQ); eQ = np.sqrt(eAX ** 2 * (rV / (rV - rQ)) ** 2 + (eAS / (rV - rQ)) ** 2)
    hc = 0.5 * (lo + hi); ex_ = {b: limbband(hc, b, 10) for b in 'XS'}
    eX = sum(ex_['X'].values()); eQx = ex_['X']['co2'] + ex_['X']['so2']
    print(' %2d-%2d km %4d  %6.2f +- %4.2f   %6.2f +- %4.2f   %6.2f +- %4.2f          %6.2f +- %4.2f            | %6.2f %6.2f %6.2f' % (
        lo, hi, m.sum(), AX, eAX, AS, eAS, V, eV, Q, eQ, eX, ex_['X']['vap'], eQx))
    res_rows.append((lo, hi, m.sum(), AX, eAX, AS, eAS, V, eV, Q, eQ, eX, ex_['X']['vap'], eQx, ex_['X']['co2']))
np.savez(OUT, B=B, L=L_, bins=np.array(res_rows), rV=rV, rQ=rQ,
         **{k + '_' + lab: v for lab, o in out.items() for k, v in o.items() if k != 'off'})
