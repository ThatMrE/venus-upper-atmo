"""Amendment 9A: do SO2+, SO+ and SO3+ rise and fall with the mass-78 transient?
Usage: python3 -I 35_so2_corelease.py gas_samples.csv out.json"""
import sys, csv, json
import numpy as np
from scipy import stats
r = list(csv.reader(open(sys.argv[1]))); h = r[0]
rows = [x for x in r[1:] if x[h.index('alt')].strip() and x[h.index('eV')].strip() == '70' and x[h.index('78.053')].strip()]
z = np.array([float(x[h.index('alt')]) for x in rows]); c = lambda k: np.array([float(x[h.index(k)]) for x in rows])
bg = (z >= 25.9) & (z <= 64.2); post = z <= 25.9
co2 = c('43.991'); n78 = c('78.053') - c('78.053')[bg].mean(); xx = (n78 / co2)[post]
out = {'n_scans': int(post.sum())}
for k, lab in (('63.962', 'SO2+'), ('47.966', 'SO+'), ('79.958', 'SO3+')):
    y = (c(k) / co2)[post]; rho = stats.spearmanr(y, xx)[0]
    v = 'co-release indicated' if rho > 0.6 else 'not indicated' if rho < 0.3 else 'unclear'
    e = dict(label=lab, rho=float(rho), verdict=v, counts=c(k)[post].tolist())
    if k == '63.962':
        b = np.polyfit(xx, y, 1)[0]; rng = np.random.default_rng(9); bs = []
        for _ in range(5000):
            i = rng.integers(0, len(xx), len(xx)); bs.append(np.polyfit(xx[i], y[i], 1)[0])
        lo, hi = np.percentile(bs, [2.5, 97.5])
        e.update(b=float(b), b_ci=[float(lo), float(hi)], predicted=0.47,
                 stoich='consistent' if (hi >= 0.16 and lo <= 1.4) else 'not consistent')
    out[k] = e
out['alt'] = z[post].tolist(); out['n78_over_co2'] = xx.tolist()
for k in ('63.962', '47.966', '79.958'): print(k, {q: v for q, v in out[k].items() if q != 'counts'})
print('alt   n78/CO2    SO2/CO2   SO/CO2   SO3 counts')
for i, a in enumerate(out['alt']):
    print('%5.1f %9.2e %9.2e %9.2e %6.0f' % (a, xx[i], out['63.962']['counts'][i] / co2[post][i], out['47.966']['counts'][i] / co2[post][i], out['79.958']['counts'][i]))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
