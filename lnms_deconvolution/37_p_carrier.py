"""Amendment 10C: phosphorus carrier tests in LNMS.
(1) Instrument-source test: Spearman of P+(30.973)/CO2 with n78/CO2 over post-clear 70 eV scans.
(2) P4 and PCl3 pattern tests (if NIST JCAMP files are given): predicted counts at P4+ 123.920, P2+ 61.977,
    PCl+ 65.961, PCl2+ 100.990 scaled to the P+ counts, against 95% Poisson upper limits of observed counts.
Usage: python3 -I 37_p_carrier.py gas_samples.csv out.json [p4.jdx] [pcl3.jdx]"""
import sys, csv, json
import numpy as np
from scipy import stats
r = list(csv.reader(open(sys.argv[1]))); h = r[0]
rows = [x for x in r[1:] if x[h.index('alt')].strip() and x[h.index('eV')].strip() and x[h.index('30.973')].strip()]
z = np.array([float(x[h.index('alt')]) for x in rows]); ev = np.array([int(x[h.index('eV')]) for x in rows])
c = lambda k: np.array([float(x[h.index(k)] or 'nan') for x in rows])
P, co2, n78 = c('30.973'), c('43.991'), c('78.053')
post = (ev == 70) & (z <= 25.9)
rho = stats.spearmanr(P[post] / co2[post], n78[post] / co2[post], nan_policy='omit')[0]
rho62 = stats.spearmanr(c('61.977')[post] / co2[post], n78[post] / co2[post], nan_policy='omit')[0]
out = {'instrument_test': dict(rho=float(rho), rho_62_vs_78=float(rho62), verdict='instrument source indicated' if rho > 0.6 else 'not indicated')}
ch = {'P4+': ('123.920', 124), 'P2+': ('61.977', 62), 'PCl+': ('65.961', 66), 'PCl2+': ('100.990', 101)}
out['scans'] = [dict(alt=float(z[i]), eV=int(ev[i]), P=float(P[i]), **{k: float(c(v[0])[i]) for k, v in ch.items()}) for i in range(len(z))]
print(out['instrument_test'])
print('alt  eV     P+   P4+  P2+  PCl+ PCl2+')
for s in out['scans']:
    if s['alt'] > 64.5: continue
    print('%5.1f %3d %6.0f %5.0f %5.0f %5.0f %5.0f' % (s['alt'], s['eV'], s['P'], s['P4+'], s['P2+'], s['PCl+'], s['PCl2+']))
def jdx(f):
    pk = {}
    for line in open(f):
        if line[:1].isdigit():
            for p in line.split(): m, i = p.split(','); pk[int(float(m))] = float(i)
    return pk
tests = {}
for name, f, ions in (('P4', sys.argv[3] if len(sys.argv) > 3 else None, ('P4+', 'P2+')),
                      ('PCl3', sys.argv[4] if len(sys.argv) > 4 else None, ('PCl+', 'PCl2+'))):
    if not f: continue
    pk = jdx(f); res = []
    for s in out['scans']:
        if s['eV'] != 70 or s['P'] < 5: continue
        e = dict(alt=s['alt'])
        for ion in ions:
            m = ch[ion][1]; pred = s['P'] * pk.get(m, 0) / pk[31]; ul = stats.chi2.ppf(0.95, 2 * (s[ion] + 1)) / 2
            e[ion] = dict(pred=pred, obs=s[ion], ul95=ul, excluded=bool(pred > 3 * ul))
        e['excluded'] = any(e[i]['excluded'] for i in ions); res.append(e)
    tests[name] = dict(ratios={str(m): pk.get(m, 0) / pk[31] for m in (31, 62, 66, 101, 124)}, scans=res)
    print(name, tests[name]['ratios']); [print(' ', json.dumps(e, default=float)) for e in res]
out['pattern_tests'] = tests
json.dump(out, open(sys.argv[2], 'w'), indent=1, default=float)
