"""Run Amendment 15 tests 15A to 15H with the operational rules committed in 7542b19.
Inputs: published values gathered after that commit (research_notes/amendment15_timeseries.md and
amendment15_insitu.md, JSON blocks) and yearly F10.7 (so2_budget/f107_yearly.json).
Outputs: so2_budget/amendment15_results.json, amendment15_data.json, and a log on stdout."""
import json, re, math, os
import numpy as np
from scipy import stats

H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..', 'research_notes')
def jblock(f):
    return json.loads(re.findall(r'```json\n(.*?)```', open(os.path.join(R, f)).read(), re.S)[-1])
TS = jblock('amendment15_timeseries.md'); IS = jblock('amendment15_insitu.md')
F107 = {int(k): v for k, v in json.load(open(os.path.join(H, 'f107_yearly.json')))['yearly'].items()}
res = {}

# 15A cloud water at 60 to 65 km
rows = [r for r in TS['top_h2o_60_70'] if isinstance(r['alt_km'], (int, float)) and 60 <= r['alt_km'] <= 65]
ge1 = [r for r in rows if r['ppm'] >= 1]
res['15A'] = dict(n_retrievals=len(rows), n_ge_1ppm=len(ge1),
    values=[(r['alt_km'], r['ppm'], r['year'], r['tag'], r['src'][:60]) for r in rows],
    verdict='LIGHT and STORE disfavoured as the main sink' if ge1 else ('DRY and PHOTO disfavoured' if rows else 'not testable'))

# 15B water and SO2 in time: years with both top SO2 and dated below-cloud H2O
deep_h2o_years = sorted({int(r['year']) for r in TS['deep_h2o'] if r['year']})
top_years = sorted({int(r['year']) for r in TS['top_so2']})
both = [y for y in deep_h2o_years if y in top_years]
res['15B'] = dict(deep_h2o_years=deep_h2o_years, years_with_both=both,
    verdict='not testable' if len(both) < 6 else 'run')

# 15C amplification between dated below-cloud SO2 epochs
deep = [(r['year'], r['ppm'], r['err']) for r in TS['deep_so2'] if isinstance(r['ppm'], (int, float)) and r['year'] >= 2006 and 'VeRa' not in r['src']]
def series(key):
    return sorted((r['year'], r['ppb']) for r in TS['top_so2'] if key in r['src'])
m13 = series('Marcq et al. 2013'); m20 = series('EPSC-DPS2019-253')
def nearest(s, y): return min(s, key=lambda p: abs(p[0] - y))
def window(s, y0, y1):
    v = [p[1] for p in s if y0 - 0.35 <= p[0] <= y1 + 0.35]; return max(v) / min(v) if v else None
pairs = []
for i in range(len(deep)):
    for j in range(i + 1, len(deep)):
        (y0, d0, e0), (y1, d1, e1) = deep[i], deep[j]
        dl = math.log(d1 / d0)
        p = dict(y0=y0, y1=y1, deep=(d0, d1), dln_deep=round(dl, 3))
        for nm, s in (('marcq2013', m13), ('marcq2020', m20)):
            if s[0][0] - 0.5 <= y0 and y1 <= s[-1][0] + 0.5:
                a, b = nearest(s, y0)[1], nearest(s, y1)[1]
                p[nm] = dict(top_pair=(a, b), dln_top=round(math.log(b / a), 3),
                             A_nominal=round(math.log(b / a) / dl, 1) if abs(dl) > 1e-9 else None,
                             top_max_over_min_in_window=round(window(s, y0, y1), 1))
        pairs.append(p)
flat = [p for p in pairs if abs(p['dln_deep']) < 0.15]
strict = any(abs(p[k]['dln_top']) > math.log(3) for p in flat for k in ('marcq2013', 'marcq2020') if k in p)
inwin = any(p[k]['top_max_over_min_in_window'] > 3 for p in flat for k in ('marcq2013', 'marcq2020') if k in p)
res['15C'] = dict(deep_epochs=deep, pairs=pairs, top_change_gt3_at_epoch_pairs=strict,
    top_change_gt3_within_flat_deep_window=inwin,
    verdict=('deep SO2 forcing excluded as the driver of the top variation; A unbounded, no class assigned'
             if (strict or inwin) and flat else 'class from A'),
    note='Strict epoch matching and the within-window reading are both reported; the rule text says "while the top changes by more than 3 times".')

# 15D (i) latitude ratio at the level nearest 57 to 62 km
lat = [r for r in TS['lat_so2'] if isinstance(r['alt_km'], (int, float))]
best = min(lat, key=lambda r: 0 if 57 <= r['alt_km'] <= 62 else min(abs(r['alt_km'] - 57), abs(r['alt_km'] - 62)))
rat = best['ratio_high_over_eq']
res['15D_lat'] = dict(used=best, all=[(r['alt_km'], r['ratio_high_over_eq'], r['period']) for r in lat],
    verdict='LIGHT consistent' if rat > 1.2 else ('LIGHT inconsistent' if rat < 0.8 else 'indeterminate'))

# 15D (ii) solar cycle: yearly ln(top SO2) per instrument; pooled anomalies (instrument mean removed)
def yearly(key):
    d = {}
    for r in TS['top_so2']:
        if key in r['src'] and r['ppb'] > 0: d.setdefault(int(r['year']), []).append(math.log(r['ppb']))
    return {y: float(np.mean(v)) for y, v in d.items()}
inst = {'SPICAV Marcq2013': yearly('Marcq et al. 2013'), 'SPICAV Marcq2020': yearly('EPSC-DPS2019-253'),
        'TEXES EGU24': yearly('EGU24-4022'), 'Akatsuki UVI': yearly('Iwanaka')}
def corr(d, lag):
    ys = [y for y in d if (y - lag) in F107]
    if len(ys) < 4: return None
    x = [F107[y - lag] for y in ys]; v = [d[y] for y in ys]
    r, p = stats.pearsonr(x, v); return dict(n=len(ys), r=round(r, 3), p=round(p, 4), p_bonf=round(min(1, 3 * p), 4))
solar = {}
for nm, d in inst.items(): solar[nm] = {lag: corr(d, lag) for lag in (3, 4, 5)}
# pooled: Marcq2020 (2006 to 2014) + TEXES + UVI anomalies (Marcq2013 is the same instrument as Marcq2020, left out)
pool = {}
for nm in ('SPICAV Marcq2020', 'TEXES EGU24', 'Akatsuki UVI'):
    mu = np.mean(list(inst[nm].values()))
    for y, v in inst[nm].items(): pool.setdefault(y, []).append(v - mu)
pool = {y: float(np.mean(v)) for y, v in pool.items()}
solar['pooled anomalies'] = {lag: corr(pool, lag) for lag in (3, 4, 5)}
hit = [(nm, lag) for nm, dd in solar.items() for lag, c in dd.items() if c and c['r'] <= -0.5 and c['p_bonf'] < 0.05]
prim = solar['pooled anomalies']
res['15D_solar'] = dict(correlations=solar, primary='pooled anomalies', passing=hit,
    verdict='LIGHT consistent' if any(c and c['r'] <= -0.5 and c['p_bonf'] < 0.05 for c in prim.values())
            else 'no evidence for LIGHT from the solar cycle')

# 15E Vega profiles
def vega(probe, lo, hi):
    return [r['ppm'] for r in IS['vega_so2'] if r.get('probe') == probe and isinstance(r.get('alt_km'), (int, float)) and lo <= r['alt_km'] <= hi and 'ppm' in r]
ve = {}
for pr in ('ISAV1', 'ISAV2'):
    up, dn = vega(pr, 50, 52), vega(pr, 42, 45)
    ve[pr] = dict(at_50_52=up, at_42_45=dn, ratio_range=(round(min(up) / max(dn), 2), round(max(up) / min(dn), 2)))
sup = [pr for pr, v in ve.items() if v['ratio_range'][1] < 0.5]
res['15E'] = dict(profiles=ve, supporting=sup,
    verdict='cloud-base sink supported' if sup else 'not supported',
    caveats=['ISAV1 does not show the drop (ratio above 1)', 'ISAV2 values are secondary (Vandaele 2017 Table 1)',
             'Mogul 2025 proposes ISAV inlet clogging from about 52 km', 'PV LNMS reanalysis: 3 ppm at 51.3 km (also a clogged inlet)'])

# 15F mode 3 settling mass flux
g, T, P = 8.87, 350.0, 1.07e5
mu = 1.50e-5 * (T / 293.0) ** 0.8              # CO2 viscosity, Pa s (about 1.5e-5 at 293 K)
rho_p, r = 2000.0, 3.6e-6
lam = mu / P * math.sqrt(math.pi * 8.314 * T / (2 * 0.044))
Cc = 1 + lam / r * (1.257 + 0.4 * math.exp(-1.1 * r / lam))
v = 2 / 9 * rho_p * g * r ** 2 / mu * Cc
sg = math.log(1.29); v_mass = v * math.exp(2 * 3 * sg ** 2 + 2 * sg ** 2)   # r^2 moment of the mass distribution
yr = 3.156e7
fl = {f'{M} mg/m3': dict(stokes_median=round(M * 1e-6 * v * yr, 2), mass_weighted=round(M * 1e-6 * v_mass * yr, 2)) for M in (6.7, 15, 20)}
allv = [x for d in fl.values() for x in d.values()]
res['15F'] = dict(mu_Pa_s=mu, v_cm_s=round(v * 100, 3), v_mass_weighted_cm_s=round(v_mass * 100, 3), Cc=round(Cc, 3),
    flux_kg_m2_yr=fl, model=(0.7, 2.1), window=(0.23, 6.3),
    verdict='consistent' if all(0.23 <= x <= 6.3 for x in allv) else ('partly consistent' if any(0.23 <= x <= 6.3 for x in allv) else 'inconsistent'))

# 15G reagent
nh = [r for r in IS['nh3'] if r['alt_km_hi'] >= 40 and r['alt_km_lo'] <= 48]
allow = [r for r in nh if (r['kind'] == 'detection' and r.get('value_ppm') and (max(r['value_ppm']) if isinstance(r['value_ppm'], list) else r['value_ppm']) >= 100)
         or (r['kind'] == 'upper_limit' and r['limit_ppm'] >= 100)]
tight = [r for r in nh if r['kind'] == 'upper_limit' and r['limit_ppm'] < 100]
res['15G'] = dict(in_range=[(r['alt_km_lo'], r['alt_km_hi'], r.get('value_ppm', r.get('limit_ppm')), r['kind'], r['src'][:50]) for r in nh],
    verdict='consistent' if allow and not tight else ('disfavoured' if tight else 'not testable'),
    note='The allowing values are a tentative Venera 8 indicator result and a 500 ppm mass-spectrometer limit: no real constraint.')

# 15H mixing
lo, hi = [], []
for r in IS['kzz']:
    a = r['alt_km']; a = a if isinstance(a, list) else ([a, a] if isinstance(a, (int, float)) else None)
    if not a or a[1] < 45 or a[0] > 60: continue
    k = r['kzz_cm2s']; k = k if isinstance(k, list) else [k, k]
    lo.append(k[0]); hi.append(k[1])
res['15H'] = dict(n=len(lo), min=min(lo), max=max(hi), verdict='consistent' if min(lo) <= 4e3 <= max(hi) else 'inconsistent',
    note='LES estimates at 50 to 56 km (2e5 to 1e8) are far above 4e3; 4e3 is inside the range only via the 45 km and 60 km values and 1D model choices.')

json.dump(res, open(os.path.join(H, 'amendment15_results.json'), 'w'), indent=1, default=str)
json.dump(dict(timeseries=TS, insitu=IS, f107=F107), open(os.path.join(H, 'amendment15_data.json'), 'w'), indent=1)
for k, v in res.items():
    print('==', k, ':', v['verdict'])
    for kk, vv in v.items():
        if kk != 'verdict': print('   ', kk, json.dumps(vv, default=str)[:600])
