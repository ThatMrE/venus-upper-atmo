# usage: python3 -I 07_sband_reach.py DATADIR
# For each pass: deepest straight-line height where each band has valid Doppler AND carrier >= noise+6 dB.
import sys, os, glob, numpy as np
D = sys.argv[1]; R = 6051.8
def utc_s(u):  # seconds of day from ISO string (passes do not cross midnight in this check)
    t = u.split('T')[1]; hh, mm, ss = t.split(':'); return int(hh) * 3600 + int(mm) * 60 + float(ss)
def load(pat, cols):
    o = []
    for f in glob.glob(pat):
        for ln in open(f):
            p = ln.split()
            if len(p) > max(cols):
                try: o.append([utc_s(p[1])] + [float(p[c]) for c in cols])
                except (ValueError, IndexError): pass
    a = np.array(o); return a[np.argsort(a[:, 0])] if len(a) else a
for v in sorted(os.listdir(D)):
    ax = load(f'{D}/{v}/*ICL2L1B_AG1*.TAB', (4,))
    if len(ax) == 0: print(v, 'no X carrier file'); continue
    nx = np.percentile(ax[:, 1], 2); on = ax[:, 1] > nx + 6
    on = np.convolve(on, np.ones(51), mode='same') > 25          # debounce
    ev = ax[np.where(np.diff(on.astype(int)) != 0)[0], 0]
    win = lambda t: np.any(np.abs(np.asarray(t)[:, None] - ev[None, :]) < 300, axis=1) if len(ev) else np.zeros(len(t), bool)
    out = [v + ' (%d X events)' % len(ev)]
    for band, dpat, apat in (('X', '*ICL2L02_D2X*', '*ICL2L1B_AG1*'), ('S', '*ICL3L02_D2S*', '*ICL3L1B_AG1*')):
        dp = load(f'{D}/{v}/{dpat}.TAB', (4, 11)); ag = load(f'{D}/{v}/{apat}.TAB', (4,))
        if len(dp) == 0 or len(ag) == 0: out.append(f'{band}: no data'); continue
        noise = np.percentile(ag[:, 1], 2); free = np.median(ag[:, 1][ag[:, 1] > np.percentile(ag[:, 1], 90) - 3])
        lv = np.interp(dp[:, 0], ag[:, 0], ag[:, 1])
        ok = (np.abs(dp[:, 2]) < 1e5) & (lv > noise + 6) & (dp[:, 1] - R < 300) & win(dp[:, 0])
        hmin = (dp[ok, 1] - R).min() if ok.any() else np.nan
        out.append(f'{band}: free {free:6.1f} noise {noise:6.1f} margin {free - noise:4.1f} dB  deepest h_sl {hmin:8.1f} km')
    print('  |  '.join(out))
