# usage: python3 -I 27_two_band_multi.py BEND_ALL_NPZ OUTNPZ SEG:GEO_NPZ:S_NPZ ...
# Two-band (X, S) absorption per segment, defocusing from the X bending inversion, binned by pressure.
# Split A_X = V + Q, A_S = rV V + rQ Q (V: H2SO4 vapor, Q: SO2 + CO2). A_X - A_S is free of defocusing.
import sys, numpy as np
d = np.load(sys.argv[1], allow_pickle=True); OUT = sys.argv[2]
rV, rQ, SYS = 0.264, 0.070, 1.5
PB = [(0.4, 0.7), (0.7, 1.2), (1.2, 2.0), (2.0, 3.5)]
res = {}
for spec in sys.argv[3:]:
    seg, gf, sf = spec.split(':'); g = np.load(gf); s = np.load(sf)
    t, p, phi, xr = d['t_' + seg] + float(d['T0_' + seg]), d['p_' + seg], d['phi_' + seg], d['xr_' + seg]
    o = np.argsort(t); t, p, phi, xr = t[o], p[o], phi[o], xr[o]
    hs = np.interp(s['T'], g['T'], g['hsl']); Dk = np.interp(s['T'], g['T'], g['D'])
    free = (hs > 1500) & (Dk > 0) & (s['snr'] > 15)
    S0 = np.median(s['sig'][free]); Sfree_sd = np.std(s['sig'][free] / S0)
    rows = []
    for lo, hi in PB:
        m = (p >= lo) & (p < hi)
        if m.sum() < 8: rows.append([lo, hi, 0] + [np.nan] * 8); continue
        t0, t1 = t[m].min() - 2, t[m].max() + 2
        k = (s['T'] >= t0) & (s['T'] <= t1)
        if k.sum() < 2: rows.append([lo, hi, m.sum()] + [np.nan] * 8); continue
        ph = np.interp(s['T'][k], t, phi); xb = np.array([np.mean(xr[np.abs(t - tc) <= 2]) if np.any(np.abs(t - tc) <= 2) else np.nan for tc in s['T'][k]])
        Sr = (s['sig'][k] - s['ctrl'][k]) / S0
        X = np.nanmean(xb / ph); S = np.mean(Sr / ph)
        eX = np.nanstd(xb / ph) / np.sqrt(k.sum()); eS = np.hypot(np.std(Sr / ph) / np.sqrt(k.sum()), Sfree_sd / np.sqrt(k.sum()))
        AX = -10 * np.log10(X); AS = -10 * np.log10(max(S, 1e-3)); eAX = 4.343 * eX / X; eAS = 4.343 * eS / max(S, 1e-3)
        V = (AS - rQ * AX) / (rV - rQ); eV = np.hypot(eAS, rQ * eAX) / (rV - rQ)
        rows.append([lo, hi, k.sum(), AX, eAX, AS, eAS, AX - AS, np.hypot(eAX, eAS), V, eV])
    rows = np.array(rows, float); res[seg] = rows
    print('%s  S free-space block scatter %.2f (frac)' % (seg, Sfree_sd))
    for r in rows:
        print('  %.1f-%.1f bar n%3d  A_X %5.2f+-%4.2f  A_S %6.2f+-%5.2f  A_X-A_S %6.2f+-%5.2f  V %6.1f +-%5.1f stat +-%4.1f sys' % (*r[:11], SYS * (1 - rQ) / (rV - rQ)))
np.savez(OUT, **res, rV=rV, rQ=rQ, SYS=SYS)
