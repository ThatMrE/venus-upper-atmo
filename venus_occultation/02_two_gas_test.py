"""Two-frequency test on Magellan occultation absorptivity (orbits 3212-3214, 5-6 Oct 1991, ~65 N).
Usage: python3 -I 02_two_gas_test.py <dir with mgn_abs.dat, mgn_rtpd.dat> <out.json>"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from occ_lib import *
d, outp = sys.argv[1], sys.argv[2]
A = load(os.path.join(d, 'mgn_abs.dat'), 12); R = load(os.path.join(d, 'mgn_rtpd.dat'), 16)
edges = np.arange(35.0, 56.0, 1.0); zc = 0.5 * (edges[:-1] + edges[1:])
res = {}
for orb in (3212, 3213, 3214):
    r = np.array([x[2:] for x in R if x[0] == 'S' and x[1] == orb]); r = r[np.argsort(r[:, 0])]
    T = np.interp(zc, r[:, 0], r[:, 3]); P = np.interp(zc, r[:, 0], r[:, 5])
    o = dict(z=zc, T=T, P=P)
    for b, f in (('S', FS), ('X', FX)):
        a = np.array([x[2:] for x in A if x[0] == b and x[1] == orb])
        al = np.full(len(zc), np.nan); sd = al.copy(); qarch = al.copy()
        for i in range(len(zc)):
            m = (a[:, 0] >= edges[i]) & (a[:, 0] < edges[i+1])
            if m.sum() >= 3:
                al[i] = a[m, 1].mean(); sd[i] = a[m, 2].mean(); qarch[i] = a[m, 3].mean()   # sd not reduced: samples correlated
        o[b] = al - co2_abs(f, P, T); o[b+'sd'] = sd; o[b+'arch'] = qarch
        o['kh'+b] = h2so4_k(b, P, T); o['ks'+b] = so2_k(b, P, T)
    # single-gas retrievals (ppm)
    o['qS'] = 1e6 * o['S'] / o['khS']; o['qSsd'] = 1e6 * o['Ssd'] / o['khS']
    o['qX'] = 1e6 * o['X'] / o['khX']; o['qXsd'] = 1e6 * o['Xsd'] / o['khX']
    # joint H2SO4 + SO2 from the two bands
    det = o['khS'] * o['ksX'] - o['khX'] * o['ksS']
    o['jh'] = 1e6 * (o['S'] * o['ksX'] - o['X'] * o['ksS']) / det
    o['js'] = 1e6 * (o['khS'] * o['X'] - o['khX'] * o['S']) / det
    o['jhsd'] = 1e6 * np.hypot(o['Ssd'] * o['ksX'], o['Xsd'] * o['ksS']) / abs(det)
    o['jssd'] = 1e6 * np.hypot(o['khS'] * o['Xsd'], o['khX'] * o['Ssd']) / abs(det)
    res[orb] = o
def wmean(v, s):
    m = np.isfinite(v) & np.isfinite(s) & (s > 0); w = 1 / s[m]**2
    mu = (v[m] * w).sum() / w.sum(); return mu, w.sum()**-0.5, float((((v[m]-mu)/s[m])**2).sum()), int(m.sum())
print('Per-altitude, three-orbit weighted means (ppm). arch = archived 1994 value')
print(' z   T    P  | H2SO4 from S   from X   (X-S)/sd | archS | joint H2SO4   joint SO2')
tab = []
for i, z in enumerate(zc):
    g = lambda k: np.array([res[o][k][i] for o in res])
    qs = wmean(g('qS'), g('qSsd')); qx = wmean(g('qX'), g('qXsd')); jh = wmean(g('jh'), g('jhsd')); js = wmean(g('js'), g('jssd'))
    tens = (qx[0]-qs[0]) / np.hypot(qx[1], qs[1])
    tab.append(dict(z=float(z), T=float(res[3212]['T'][i]), P=float(res[3212]['P'][i]), qS=qs[0], qSsd=qs[1], qX=qx[0], qXsd=qx[1],
                    tension=float(tens), arch=float(np.nanmean(g('Sarch'))), jh=jh[0], jhsd=jh[1], js=js[0], jssd=js[1],
                    scatS=float(np.nanstd(g('qS'), ddof=1))))
    print('%4.1f %4.0f %4.2f | %5.2f+-%4.2f  %5.2f+-%4.2f  %5.1f | %5.1f | %5.2f+-%4.2f  %6.0f+-%4.0f' % (
        z, tab[-1]['T'], tab[-1]['P'], qs[0], qs[1], qx[0], qx[1], tens, tab[-1]['arch'], jh[0], jh[1], js[0], js[1]))
def layer(lo, hi, key, skey):
    v = np.concatenate([res[o][key][(zc > lo) & (zc < hi)] for o in res]); s = np.concatenate([res[o][skey][(zc > lo) & (zc < hi)] for o in res])
    return wmean(v, s)
summ = {}
for name, lo, hi in (('35-38 km (below vapour peak)', 35, 38), ('38-48 km (vapour layer)', 38, 48), ('48-55 km (lower cloud)', 48, 55), ('35-55 km (all)', 35, 55)):
    js = layer(lo, hi, 'js', 'jssd'); jh = layer(lo, hi, 'jh', 'jhsd')
    summ[name] = dict(so2=js[0], so2_sd=js[1], chi2=js[2], n=js[3], h2so4=jh[0], h2so4_sd=jh[1])
    print('%-30s joint SO2 = %6.0f +- %3.0f ppm (chi2 %.0f / %d)   joint H2SO4 = %.2f +- %.2f ppm' % (name, js[0], js[1], js[2], js[3], jh[0], jh[1]))
# band consistency of the H2SO4-only hypothesis
t = np.array([r['tension'] for r in tab]); m = np.isfinite(t)
print('H2SO4-only: sum of (X-S)^2/var over altitude bins = %.1f for %d bins; mean signed tension %.2f' % ((t[m]**2).sum(), m.sum(), t[m].mean()))
ratio = np.array([r['qX']/r['qS'] for r in tab if 38 < r['z'] < 48])
print('ratio X-derived / S-derived H2SO4 in 38-48 km: mean %.2f sd %.2f' % (ratio.mean(), ratio.std(ddof=1)))
pk = max(tab, key=lambda r: r['qS'] if np.isfinite(r['qS']) else -1)
print('peak S-band H2SO4 %.2f ppm at %.1f km; archived peak %.1f ppm' % (pk['qS'], pk['z'], max(r['arch'] for r in tab if np.isfinite(r['arch']))))
json.dump(dict(table=tab, layers=summ, per_orbit={str(o): {k: np.asarray(v).tolist() for k, v in res[o].items()} for o in res}), open(outp, 'w'), indent=1)
