# usage: python3 -I 30_two_band_v2.py BEND_ALL_NPZ OUTNPZ SEG:GEO_NPZ:S_NPZ ...
# Two-band split with the S calibration fixed.
#  S power   : per 4 s block from 26_s_native.py spectra, integrated +-5 Hz around a TRACKED line centre
#              (running median of block peaks where S is strong, interpolated), noise bins subtracted.
#  X power   : native 1 s carrier power (geo pc) averaged over the same 4 s block.
#  Calibration: both bands are normalised in the free-space blocks right at the limb (defocusing phi > 0.95,
#              |straight-line height| < 600 km, D > 0, nearest 40 blocks). This removes the S/X normalisation
#              mismatch and any antenna-pointing loss that differs between bands (X beam is 3.7x narrower) and is
#              present at the limb. The pointing trend itself (X/S ratio drift across the reference window) is reported.
#  Errors    : S block-to-block scintillation measured in the edge window (fractional), plus radiometer noise.
#  Output    : per pressure bin A_X, A_S, Delta = A_X - A_S (independent of defocusing), and the split V, Q.
import sys, numpy as np
d = np.load(sys.argv[1], allow_pickle=True); OUT = sys.argv[2]
rV, rQ = 0.264, 0.070
PB = [(0.1, 0.3), (0.3, 0.5), (0.5, 0.8), (0.8, 1.2), (1.2, 1.8), (1.8, 2.6), (2.6, 3.6)]
res = {}
for spec in sys.argv[3:]:
    seg, gf, sf = spec.split(':'); g = np.load(gf); s = np.load(sf)
    F, SP, nbin, TS = s['fgrid'], s['spec'], s['nbin'], s['T']
    raw = np.array([r[np.abs(F) <= 5].sum() - (np.abs(F) <= 5).sum() for r in SP])
    pk = F[np.argmax(np.array([np.convolve(r, np.ones(5) / 5, 'same') for r in SP]), 1)]
    strong = raw > 50
    cen = np.zeros(len(TS))
    if strong.sum() > 5:
        ts_, pk_ = TS[strong], pk[strong]
        med = np.array([np.median(pk_[np.abs(ts_ - t_) <= 40]) for t_ in ts_]); cen = np.interp(TS, ts_, med)
    w = lambda c: np.array([SP[i][np.abs(F - c[i]) <= 5].sum() for i in range(len(TS))]) - (np.abs(F) <= 5).sum()
    Sp = w(cen) * nbin; Sn = np.sqrt((np.abs(F) <= 5).sum()) * nbin          # power and 1-sigma radiometer noise
    Xp = np.array([np.mean(g['pc'][np.abs(g['T'] - t_) <= 2]) for t_ in TS])
    # segment geometry (sorted in time)
    t = d['t_' + seg] + float(d['T0_' + seg]); o = np.argsort(t); t, p, phi = t[o], d['p_' + seg][o], d['phi_' + seg][o]
    phib = np.where((TS >= t[0]) & (TS <= t[-1]), np.interp(TS, t, phi), 1.0)
    pb_ = np.where((TS >= t[0]) & (TS <= t[-1]), np.interp(TS, t, p), np.nan)
    hs = np.interp(TS, g['T'], g['hsl']); Dk = np.interp(TS, g['T'], g['D'])
    tc = t[np.argmin(np.abs(p - 0.01))]                                       # limb crossing time
    side = (TS < tc) if seg.endswith('in') else (TS > tc)
    edge = side & (phib > 0.95) & (np.abs(hs) < 600) & (Dk > 0) & (raw > 50)
    ei = np.where(edge)[0]; ei = ei[np.argsort(np.abs(TS[ei] - tc))][:40]
    S0, X0 = np.mean(Sp[ei]), np.mean(Xp[ei]); scS = np.std(Sp[ei] / S0); scX = np.std(Xp[ei] / X0)
    # pointing trend: X/S over the far part of the reference window vs at the edge
    far = side & (np.abs(hs) > 600) & (np.abs(hs) < 3000) & (Dk > 0) & (raw > 50)
    trend = 10 * np.log10(np.mean(Xp[far]) / np.mean(Sp[far]) / (X0 / S0)) if far.sum() > 10 else np.nan
    Sr, Xr = Sp / S0, Xp / X0; eSr = np.hypot(scS * Sr, Sn / S0)
    # check: above the clouds (p < 0.1 bar) both should give ~0 dB after defocusing
    rows = []
    for lo, hi in PB:
        k = (pb_ >= lo) & (pb_ < hi)
        if k.sum() < 3: rows.append([lo, hi, k.sum()] + [np.nan] * 10); continue
        X = np.sum(Xr[k]) / np.sum(phib[k]); S = np.sum(Sr[k]) / np.sum(phib[k])
        eX = np.sqrt(np.sum((scX * Xr[k]) ** 2)) / np.sum(phib[k]); eS = np.sqrt(np.sum(eSr[k] ** 2)) / np.sum(phib[k])
        if X <= 0 or S <= 2 * eS: rows.append([lo, hi, k.sum()] + [np.nan] * 10); continue
        AX, AS = -10 * np.log10(X), -10 * np.log10(S); eAX, eAS = 4.343 * eX / X, 4.343 * eS / S
        Dl = AX - AS; eD = np.hypot(eAX, eAS)
        V = (AS - rQ * AX) / (rV - rQ); eV = np.hypot(eAS, rQ * eAX) / (rV - rQ)
        rows.append([lo, hi, k.sum(), AX, eAX, AS, eAS, Dl, eD, V, eV, np.nanmean(pb_[k]), 0])
    rows = np.array(rows, float); res[seg] = rows
    print('%s  edge blocks %d  S scint %.2f  X scint %.2f  S centre range %.1f..%.1f Hz  X/S pointing trend far->edge %+.2f dB' % (seg, len(ei), scS, scX, cen.min(), cen.max(), -trend))
    for r in rows:
        if r[2] < 3 or np.isnan(r[3]): print('  %.1f-%.1f bar n%3d  (S below 2 sigma or no data)' % (r[0], r[1], r[2])); continue
        print('  %.1f-%.1f bar n%3d  A_X %5.2f+-%4.2f  A_S %5.2f+-%4.2f  Delta %5.2f+-%4.2f  V %6.1f+-%5.1f (stat)' % tuple(r[:11]))
np.savez(OUT, **res, rV=rV, rQ=rQ)
