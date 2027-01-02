"""S6 (PREREGISTRATION.md, Amendment 7): per-flyby Bayesian posteriors with a model-error term,
Bayes factors for the extra species, and null and injection simulations for propene.

Usage:
  python3 -I 05_posterior.py <inms_data_dir> <out.json> [--iso] [--titan-only]

--iso: S6b (Amendment 9), add the calibration-table isotopologue rows of the base species.
--titan-only: run only the Titan control (S6b runs it first as a gate).

The spectra, errors and patterns come from 01_fit.py itself: its source is run up to the base NNLS fit,
so the processing is identical. The script stops if it does not reproduce chi2_base in results/*_csn.json.
"""
import sys, os, json, glob
import numpy as np
from multiprocessing import Pool
import dynesty

HERE = os.path.dirname(os.path.abspath(__file__))
DATA, OUT = sys.argv[1], sys.argv[2]
ISO, TITAN_ONLY = '--iso' in sys.argv, '--titan-only' in sys.argv
FLYBYS = {'T': '20051061', 'E14': '20112741', 'E17': '20120871', 'E18': '20121051', 'E21': '20153011'}
ENC = ['E14', 'E17', 'E18', 'E21']
R_BASE = {'H2': 0.2, 'CO2': 0.05, 'CO': 0.05, 'CH4': 0.02, 'NH3': 0.02, 'N2': 0.02,
          'HCN': 0.01, 'C2H2': 0.01, 'C2H4': 0.01, 'C2H6': 0.01, 'Ar': 0.01}
R_TITAN = {'CH4': 0.1, 'H2': 0.05}
R_BASE.update({'N2(ISO)': 0.05, 'CH4(ISO)': 0.01, 'CO(iso)': 0.01, 'Ar(iso)': 0.01})   # Amendment 9
ISO_OF = {'N2': 'N2(ISO)', 'CH4': 'CH4(ISO)', 'CO': 'CO(iso)', 'Ar': 'Ar(iso)'}
N_NULL, N_INJ, SEED = 40, 20, 20270102
SAMPLE = 'rslice'   # Amendment 8


def build(flyby):
    files = sorted(glob.glob(os.path.join(DATA, FLYBYS[flyby] + '*.CSV')))
    src = open(os.path.join(HERE, '01_fit.py')).read()
    cut = src.index('mix0 = mixing(a0, BASE)')
    argv = sys.argv
    sys.argv = ['01_fit.py', flyby, 'csn', os.devnull] + files
    g = {'__file__': os.path.join(HERE, '01_fit.py'), '__name__': 's6'}
    exec(compile(src[:cut], '01_fit.py', 'exec'), g)
    sys.argv = argv
    ref = json.load(open(os.path.join(HERE, 'results', f'{flyby}_csn.json')))['chi2_base']
    if abs(g['chi0'] / ref - 1) > 1e-3:
        sys.exit(f'{flyby}: chi2 {g["chi0"]} does not reproduce {ref}; S6 stops')
    use = g['use']
    SP = g['SP']; REF = g['REF']
    sref = SP[REF][1]
    pats = {n: SP[n][0][use] for n in SP}
    sens = {n: (SP[n][1] if SP[n][1] is not None else sref) for n in SP}
    return dict(y=g['y0'][use], sig=g['sig0'][use], pats=pats, sens=sens, ref=REF,
                base=list(g['BASE']), extra=list(g['EXTRA']), a_ref=float(g['a0'][g['BASE'].index(REF)]),
                masses=[int(m) for m in g['MASSES'][use]], files=[os.path.basename(f) for f in files])


def add_isotopologues(d):
    """Amendment 9: calibration-table isotopologue rows (closed source, 70 eV, primary), built as in 01_fit.species()."""
    import csv
    rows = list(csv.reader(open(os.path.join(HERE, '2004001_CAL_01.CSV'))))
    hdr = rows[0]
    masses_all = np.arange(1, 61); use = np.isin(masses_all, d['masses'])
    for r in rows[1:]:
        c = dict(zip(hdr, r))
        if c['Source'] != 'CS' or c['El_En'] != '70' or c['Filament'] != 'Primary':
            continue
        name = c['Formula'].strip()
        parent = [p for p, i in ISO_OF.items() if i == name]
        if not parent or parent[0] not in d['base']:
            continue
        pat = {}
        for k in range(1, 40):
            m, fr = c.get(f'Mass_{k}', ''), c.get(f'Frac_{k}', '')
            if m and fr:
                pat[int(float(m))] = float(fr)
        v = np.array([pat.get(int(m), 0.0) for m in masses_all])
        fmaj = pat.get(int(float(c['MajPk'])), 0) / v.sum()
        d['pats'][name] = (v / v.sum())[use]
        d['sens'][name] = float(c['Sens']) / fmaj
        d['base'].append(name)
    return d


D = {}


def model_names(fb, extra):
    d = D[fb]
    others = [n for n in d['base'] if n != d['ref']] + ([extra] if extra else [])
    return others


def mu_of(fb, p, others, pats=None):
    d = D[fb]; pats = pats or d['pats']
    a_ref = 10 ** p[0]
    mu = a_ref * pats[d['ref']]
    for r, n in zip(p[1:-1], others):
        mu = mu + r * a_ref * d['sens'][n] / d['sens'][d['ref']] * pats[n]
    return mu


def run(job):
    """job: (flyby, extra or None, R_extra, y or None, seed) -> evidence and posterior summary."""
    fb, extra, rx, y, seed = job
    d = D[fb]
    y = d['y'] if y is None else np.asarray(y)
    sig2 = d['sig'] ** 2
    others = model_names(fb, extra)
    M = np.array([d['sens'][n] / d['sens'][d['ref']] * d['pats'][n] for n in others]).T   # masses x species
    Pref = d['pats'][d['ref']]
    rmax = np.array([(rx if n == extra else (R_TITAN.get(n, R_BASE.get(n, 0.01)) if fb == 'T' else R_BASE.get(n, 0.01)))
                     for n in others])
    lo = np.log10(d['a_ref']) - 1

    def pt(u):
        x = np.empty_like(u)
        x[0] = lo + 2 * u[0]
        x[1:-1] = rmax * u[1:-1]
        x[-1] = -3 + 3 * u[-1]
        return x

    def lnl(p):
        mu = 10 ** p[0] * (Pref + M @ p[1:-1])
        s2 = sig2 + (10 ** p[-1] * mu) ** 2
        return -0.5 * np.sum((y - mu) ** 2 / s2 + np.log(2 * np.pi * s2))

    s = dynesty.NestedSampler(lnl, pt, len(others) + 2, nlive=400, sample=SAMPLE, rstate=np.random.default_rng(seed))
    s.run_nested(dlogz=0.1, print_progress=False)
    r = s.results
    w = r.importance_weights(); smp = r.samples

    def q(i):
        o = np.argsort(smp[:, i]); c = np.cumsum(w[o])
        return [float(np.interp(x, c, smp[o, i])) for x in (0.16, 0.5, 0.84)]
    post = {n: q(i + 1) for i, n in enumerate(others)}
    print('done', fb, extra, rx, 'sim' if y is not d['y'] else 'real', flush=True)
    return dict(flyby=fb, extra=extra, R_extra=rx, logz=float(r.logz[-1]), logzerr=float(r.logzerr[-1]),
                post=post, log10f=q(len(others) + 1), log10A_ref=q(0),
                median_params=[q(i)[1] for i in range(len(others) + 2)])


def perturbed(fb, rng, sd=0.2):
    out = {}
    for n, p in D[fb]['pats'].items():
        v = p * np.exp(rng.normal(0, sd, p.size))
        out[n] = v / v.sum() * p.sum()
    return out


def main():
    for fb in (['T'] if TITAN_ONLY else FLYBYS):
        D[fb] = build(fb)
        if ISO:
            add_isotopologues(D[fb])
        print(fb, 'spectrum rebuilt, chi2 reproduced; files', D[fb]['files'], flush=True)
    res = dict(spectra={fb: dict(files=D[fb]['files'], masses=D[fb]['masses']) for fb in D})
    if TITAN_ONLY:
        r = run(('T', None, None, None, SEED))
        t = r['post']
        r['C1_titan'] = dict(CH4_N2=t['CH4'], H2_N2=t['H2'],
                             passed=bool(0.01 <= t['CH4'][1] <= 0.04 and 0.001 <= t['H2'][1] <= 0.01))
        if 'N2(ISO)' in t:
            r['14N_15N'] = [2 / x if x > 0 else None for x in t['N2(ISO)'][::-1]]
        r['species'] = D['T']['base']
        json.dump(r, open(OUT, 'w'), indent=1, default=float)
        print(json.dumps({k: r[k] for k in ('C1_titan', 'log10f', 'species')} | {'14N_15N': r.get('14N_15N')}), flush=True)
        return
    with Pool(4) as pool:
        # 1. real data
        jobs = [('T', None, None, None, SEED)]
        for fb in ENC:
            jobs.append((fb, None, None, None, SEED + 1))
            for x in D[fb]['extra']:
                jobs.append((fb, x, 0.01, None, SEED + 2))
                jobs.append((fb, x, 0.001, None, SEED + 3))
        real = pool.map(run, jobs)
        res['real'] = real
        base = {r['flyby']: r for r in real if r['extra'] is None}
        bf = {}
        for r in real:
            if r['extra'] is None:
                continue
            k = (r['flyby'], r['extra'], r['R_extra'])
            bf[k] = r['logz'] - base[r['flyby']]['logz']
        res['lnBF'] = {f'{a}|{b}|{c}': v for (a, b, c), v in bf.items()}
        t = base['T']['post']
        res['C1_titan'] = dict(CH4_N2=t['CH4'], H2_N2=t['H2'],
                               passed=bool(0.01 <= t['CH4'][1] <= 0.04 and 0.001 <= t['H2'][1] <= 0.01))
        print('real done', json.dumps(res['C1_titan']), flush=True)
        for fb in ENC:
            print(fb, 'lnBF C3H6', round(bf[(fb, 'C3H6', 0.01)], 2), 'log10 f', base[fb]['log10f'], flush=True)

        # 2. null and injection simulations
        r_inj = [r for r in real if r['flyby'] == 'E14' and r['extra'] == 'C3H6' and r['R_extra'] == 0.01][0]['post']['C3H6'][1]
        res['r_inject'] = r_inj

        def sims(scales):
            jobs, meta = [], []
            for fi, fb in enumerate(ENC):
                d = D[fb]; p = np.array(base[fb]['median_params']); others = model_names(fb, None)
                for i in range(N_NULL + N_INJ):
                    rng = np.random.default_rng([SEED, fi, i, int(scales[fb] * 1000)])
                    pp = perturbed(fb, rng, 0.2 * scales[fb])
                    mu = mu_of(fb, p, others, pp)
                    inj = i >= N_NULL
                    if inj:
                        mu = mu + r_inj * 10 ** p[0] * d['sens']['C3H6'] / d['sens'][d['ref']] * pp['C3H6']
                    y = mu + rng.normal(0, d['sig'])
                    for x in (None, 'C3H6'):
                        jobs.append((fb, x, 0.01, y.tolist(), SEED + 100 + i))
                        meta.append((fb, i, inj, x))
            out = pool.map(run, jobs)
            rows = {}
            for (fb, i, inj, x), r in zip(meta, out):
                rows.setdefault((fb, i, inj), {})[x] = r
            table = []
            for (fb, i, inj), v in rows.items():
                truth = base[fb]['post']['CH4'][1]
                ch4 = v[None]['post']['CH4']
                table.append(dict(flyby=fb, i=i, injected=inj, lnBF=v['C3H6']['logz'] - v[None]['logz'],
                                  log10f=v[None]['log10f'][1], ch4_covered=bool(ch4[0] <= truth <= ch4[2])))
            return table

        def summarise(table, scales):
            s = dict(pattern_sd={fb: 0.2 * scales[fb] for fb in ENC}, per_flyby={})
            for fb in ENC:
                nl = [t for t in table if t['flyby'] == fb and not t['injected']]
                ij = [t for t in table if t['flyby'] == fb and t['injected']]
                obs = bf[(fb, 'C3H6', 0.01)]
                s['per_flyby'][fb] = dict(
                    lnBF_obs=obs, null_lnBF=sorted(t['lnBF'] for t in nl),
                    false_alarm_p=(1 + sum(t['lnBF'] >= obs for t in nl)) / (1 + len(nl)),
                    null_median_log10f=float(np.median([t['log10f'] for t in nl])),
                    real_log10f=base[fb]['log10f'][1],
                    injected_recovered=int(sum(t['lnBF'] > np.log(20) for t in ij)), n_injected=len(ij),
                    supported=bool(obs > np.log(20) and (1 + sum(t['lnBF'] >= obs for t in nl)) / (1 + len(nl)) < 0.05))
            nulls = [t for t in table if not t['injected']]
            s['C2_ch4_coverage_68'] = float(np.mean([t['ch4_covered'] for t in nulls]))
            sums = [sum(t['lnBF'] for t in nulls if t['i'] == i) for i in range(N_NULL)]
            obs_sum = sum(bf[(fb, 'C3H6', 0.01)] for fb in ENC)
            s['joint'] = dict(lnBF_sum_obs=obs_sum, null_sums=sorted(sums),
                              exceeds_all_nulls=bool(obs_sum > max(sums)))
            return s

        one = {fb: 1.0 for fb in ENC}
        tab = sims(one)
        res['sims_sd0.2'] = dict(table=tab, summary=summarise(tab, one))
        print('sims done', json.dumps({k: v for k, v in res['sims_sd0.2']['summary'].items() if k != 'per_flyby'})[:400], flush=True)
        # pre-registered rerun if real f exceeds twice the null median f
        pf = res['sims_sd0.2']['summary']['per_flyby']
        ratio = {fb: float(10 ** (pf[fb]['real_log10f'] - pf[fb]['null_median_log10f'])) for fb in ENC}
        res['f_ratio_real_over_null'] = ratio
        if max(ratio.values()) > 2:
            sc = {fb: (ratio[fb] if ratio[fb] > 2 else 1.0) for fb in ENC}
            tab2 = sims(sc)
            res['sims_rescaled'] = dict(table=tab2, summary=summarise(tab2, sc))
    json.dump(res, open(OUT, 'w'), indent=1, default=float)


if __name__ == '__main__':
    main()
