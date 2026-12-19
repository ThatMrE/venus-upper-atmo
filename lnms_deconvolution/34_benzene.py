"""Amendment 8A to 8D: benzene in the Pioneer Venus LNMS gas samples.
Usage: python3 -I 34_benzene.py gas_samples.csv benzene.jdx out.json"""
import sys, csv, json
import numpy as np
from scipy import stats
r = list(csv.reader(open(sys.argv[1]))); h = r[0]
pk = {}
for line in open(sys.argv[2]):
    if line[:1].isdigit():
        for p in line.split(): m, i = p.split(','); pk[int(m)] = float(i)
rows = [x for x in r[1:] if x[h.index('alt')].strip() and x[h.index('eV')].strip() and x[h.index('78.053')].strip()]
z = np.array([float(x[h.index('alt')]) for x in rows]); ev = np.array([int(x[h.index('eV')]) for x in rows])
T = np.array([float(x[h.index('T(DEG K)')]) for x in rows])
c = lambda k: np.array([float(x[h.index(k)]) for x in rows])
c78, co2 = c('78.053'), c('43.991'); e70 = ev == 70
bg = e70 & (z >= 25.9) & (z <= 64.2)
frag = {'77.040': 77, '62.994': 63, '51.980': 52, '50.969': 51, '49.974': 50}
out = {'8A': {}, '8A_lowE': [], '8B': {}, '8C': {}, '8D': {}}
use = e70 & (c78 > 1000); n78 = c78 - c78[bg].mean()
ok = 0
for k, m in frag.items():
    q = (c(k) - c(k)[bg].mean())[use] / n78[use]; ref = pk[m] / pk[78]
    cv = q.std() / q.mean(); fac = q.mean() / ref; good = cv < 0.3 and 1 / 3 <= fac <= 3; ok += good
    out['8A'][k] = dict(nist=ref, mean=q.mean(), cv=cv, obs_over_nist=fac, pass_=bool(good))
out['8A']['verdict'] = 'benzene pattern consistent' if ok >= 4 else 'benzene pattern not consistent'
out['8A']['n_scans'] = int(use.sum())
# low electron energy: 77/78 vs nearest two 70 eV scans
i70 = np.where(e70)[0]; lowok = []
for i in np.where((ev != 70) & (z <= 25.9))[0]:
    nn = i70[np.argsort(abs(z[i70] - z[i]))[:2]]
    rl = c('77.040')[i] / c78[i]; rh = np.mean(c('77.040')[nn] / c78[nn])
    out['8A_lowE'].append(dict(alt=z[i], eV=int(ev[i]), r77_78=rl, r77_78_70eV=rh, c78=c78[i])); lowok.append(rl < rh)
out['8A_lowE_verdict'] = 'consistent (less fragmentation at low energy)' if all(lowok) else 'not consistent'
reg = {'above cloud 55.4-64.2': e70 & (z >= 55.4) & (z <= 64.2), 'clogged 32.3-48.4': e70 & (z >= 32.3) & (z <= 48.4),
       'after clearing <=25.9': e70 & (z <= 25.9)}
for k, m in reg.items(): out['8B'][k] = dict(ratio78_co2=c78[m].sum() / co2[m].sum(), c78=c78[m].sum(), co2=co2[m].sum())
rv = [v['ratio78_co2'] for v in out['8B'].values()]
out['8B']['verdict'] = ('ambient gas' if max(rv) / min(rv) <= 3 else
                        'inlet source' if out['8B']['clogged 32.3-48.4']['ratio78_co2'] > 10 * out['8B']['above cloud 55.4-64.2']['ratio78_co2'] else 'neither rule met')
post = e70 & (z <= 25.9); idx = np.where(post)[0][np.argsort(-z[post])]
on = next(i for i in idx if n78[i] > 100); ip = idx[np.argmax(n78[idx])]
out['8C'] = dict(onset_alt=z[on], onset_T_K=T[on], onset_T_C=T[on] - 273.15, peak_alt=z[ip], peak_T_K=T[ip], peak_T_C=T[ip] - 273.15,
                 clear_scan_25p9_T_K=float(T[e70 & (abs(z - 25.9) < 0.05)][0]))
m = reg['above cloud 55.4-64.2']; C = c78[m].sum(); ul = stats.chi2.ppf(0.95, 2 * (C + 1)) / 2
fbz = pk[78] / sum(pk.values()); fco2 = 0.75
mix = lambda counts: (counts / fbz / 16.0) / (co2[m].sum() / fco2 / 3.5) * 0.965
out['8D'] = dict(counts78=C, ul95_counts=ul, co2_counts=co2[m].sum(), f_parent_benzene=fbz, mixing_ratio_ul95=mix(ul), mixing_ratio_central=mix(C))
print(json.dumps(out, indent=1, default=float))
json.dump(out, open(sys.argv[3], 'w'), indent=1, default=float)
