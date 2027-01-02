"""S7 (PREREGISTRATION.md, Amendment 11): propene Bayes factors against base + a catch-all heavy component.

Usage:
  python3 -I 07_catchall.py <inms_data_dir> <out.json>

Reuses 05_posterior.py (spectra, likelihood, sampler) unchanged. S6 results are read from results/S6_posterior.json.
"""
import sys, os, json, importlib.util
import numpy as np
from scipy.optimize import nnls
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
DATA, OUT = sys.argv[1], sys.argv[2]
sys.argv = ['05_posterior.py', DATA, os.devnull]
spec = importlib.util.spec_from_file_location('s6', os.path.join(HERE, '05_posterior.py'))
s6 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s6)
ENC, SEED = s6.ENC, s6.SEED + 7000
N_NULL, N_INJ = s6.N_NULL, s6.N_INJ
S6 = json.load(open(os.path.join(HERE, 'results', 'S6_posterior.json')))


def heavy(fb, y):
    """Amendment 11: HEAVY pattern and its prior bound R_H from a weighted NNLS base fit."""
    d = s6.D[fb]; names = d['base']
    A = np.array([d['sens'][n] / d['sens'][d['ref']] * d['pats'][n] for n in names]).T
    c, _ = nnls(A / d['sig'][:, None], y / d['sig'])
    res = y - A @ c
    hv = np.array([m >= 43 for m in d['masses']])
    pat = np.where(hv, np.clip(res, 0, None), 0.0)
    a_w = c[names.index(d['ref'])]
    if pat.sum() <= 0 or a_w <= 0:
        return np.zeros_like(y), 1e-6
    return pat / pat.sum(), 10 * pat.sum() / a_w


def run(job):
    """job: (flyby, extras tuple, y or None, heavy pattern or None, R_H, seed)."""
    fb, extras, y, hp, rh, seed = job
    d = s6.D[fb]
    base0 = [n for n in d['base'] if n not in ('HEAVY', 'CH3SH', 'DMS')]
    add = [x for x in extras if x != 'C3H6']
    d['base'] = base0 + add
    if hp is not None:
        d['pats']['HEAVY'] = np.asarray(hp); d['sens']['HEAVY'] = d['sens'][d['ref']]
        s6.R_BASE['HEAVY'] = rh
    s6.R_BASE['CH3SH'] = s6.R_BASE['DMS'] = 0.01
    extra = 'C3H6' if 'C3H6' in extras else None
    r = s6.run((fb, extra, 0.01, y, seed))
    r['extras'] = list(extras)
    return r


def main():
    for fb in ENC:
        s6.D[fb] = s6.build(fb)
    res = dict(amendment=11)
    hp_real = {fb: heavy(fb, s6.D[fb]['y']) for fb in ENC}
    res['heavy_real'] = {fb: dict(R_H=hp_real[fb][1], pattern={m: float(v) for m, v in zip(s6.D[fb]['masses'], hp_real[fb][0]) if v > 0})
                         for fb in ENC}
    with Pool(4) as pool:
        jobs = []
        for fb in ENC:
            hp, rh = hp_real[fb]
            jobs += [(fb, ('HEAVY',), None, hp.tolist(), rh, SEED + 1), (fb, ('HEAVY', 'C3H6'), None, hp.tolist(), rh, SEED + 2),
                     (fb, ('CH3SH', 'DMS'), None, None, 0, SEED + 3), (fb, ('CH3SH', 'DMS', 'C3H6'), None, None, 0, SEED + 4)]
        out = pool.map(run, jobs)
        real = {(r['flyby'], tuple(r['extras'])): r for r in out}
        res['real'] = out
        lnbf = {fb: real[(fb, ('HEAVY', 'C3H6'))]['logz'] - real[(fb, ('HEAVY',))]['logz'] for fb in ENC}
        lnbf_sens = {fb: real[(fb, ('CH3SH', 'DMS', 'C3H6'))]['logz'] - real[(fb, ('CH3SH', 'DMS'))]['logz'] for fb in ENC}
        res['lnBF_C3H6_heavy'] = lnbf; res['lnBF_C3H6_CH3SH_DMS'] = lnbf_sens
        print('real', json.dumps(lnbf), json.dumps(lnbf_sens), flush=True)

        f6 = S6['sims_sd0.2']['summary']['per_flyby']
        scale = {fb: max(1.0, 10 ** (real[(fb, ('HEAVY',))]['log10f'][1] - f6[fb]['null_median_log10f'])) for fb in ENC}
        res['pattern_sd'] = {fb: 0.2 * scale[fb] for fb in ENC}
        r_inj = S6['r_inject']
        jobs, meta = [], []
        for fi, fb in enumerate(ENC):
            d = s6.D[fb]; hp, rh = hp_real[fb]
            d['pats']['HEAVY'] = hp; d['sens']['HEAVY'] = d['sens'][d['ref']]
            d['base'] = [n for n in d['base'] if n != 'HEAVY'] + ['HEAVY']
            p = np.array(real[(fb, ('HEAVY',))]['median_params']); others = s6.model_names(fb, None)
            for i in range(N_NULL + N_INJ):
                rng = np.random.default_rng([SEED, fi, i])
                pp = s6.perturbed(fb, rng, res['pattern_sd'][fb])
                mu = s6.mu_of(fb, p, others, pp)
                inj = i >= N_NULL
                if inj:
                    mu = mu + r_inj * 10 ** p[0] * d['sens']['C3H6'] / d['sens'][d['ref']] * pp['C3H6']
                y = mu + rng.normal(0, d['sig'])
                d['base'] = [n for n in d['base'] if n != 'HEAVY']
                hps, rhs = heavy(fb, y)
                d['base'] = d['base'] + ['HEAVY']
                for ex in (('HEAVY',), ('HEAVY', 'C3H6')):
                    jobs.append((fb, ex, y.tolist(), hps.tolist(), rhs, SEED + 100 + i))
                    meta.append((fb, i, inj, ex))
            d['base'] = [n for n in d['base'] if n != 'HEAVY']
        out = pool.map(run, jobs)
    rows = {}
    for (fb, i, inj, ex), r in zip(meta, out):
        rows.setdefault((fb, i, inj), {})[len(ex)] = r
    table = []
    for (fb, i, inj), v in rows.items():
        truth = real[(fb, ('HEAVY',))]['post']['CH4'][1]; ch4 = v[1]['post']['CH4']
        table.append(dict(flyby=fb, i=i, injected=inj, lnBF=v[2]['logz'] - v[1]['logz'], log10f=v[1]['log10f'][1],
                          ch4_covered=bool(ch4[0] <= truth <= ch4[2])))
    s = {}
    for fb in ENC:
        nl = [t['lnBF'] for t in table if t['flyby'] == fb and not t['injected']]
        ij = [t['lnBF'] for t in table if t['flyby'] == fb and t['injected']]
        p = (1 + sum(x >= lnbf[fb] for x in nl)) / (1 + len(nl))
        s[fb] = dict(lnBF_obs=lnbf[fb], null_lnBF=sorted(nl), false_alarm_p=p,
                     null_median_log10f=float(np.median([t['log10f'] for t in table if t['flyby'] == fb and not t['injected']])),
                     real_log10f=real[(fb, ('HEAVY',))]['log10f'][1],
                     injected_recovered=int(sum(x > np.log(20) for x in ij)), n_injected=len(ij),
                     supported=bool(lnbf[fb] > np.log(20) and p < 0.05))
    nulls = [t for t in table if not t['injected']]
    sums = [sum(t['lnBF'] for t in nulls if t['i'] == i) for i in range(N_NULL)]
    res['sims'] = dict(table=table, per_flyby=s, C2_ch4_coverage_68=float(np.mean([t['ch4_covered'] for t in nulls])),
                       joint=dict(lnBF_sum_obs=sum(lnbf.values()), null_sums=sorted(sums),
                                  exceeds_all_nulls=bool(sum(lnbf.values()) > max(sums))))
    res['survives_heavy'] = bool(any(v > np.log(20) for v in lnbf.values()))
    json.dump(res, open(OUT, 'w'), indent=1, default=float)
    print('done S7', flush=True)


if __name__ == '__main__':
    main()
