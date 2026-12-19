"""Amendment 18, step 2: VIRTIS-H band-ratio indices, 2011 (test) against 2006-2007 (reference).
Reads the per-spectrum window means from 01_extract.py. Steps, as registered:
1. Quality: if the 2011 median relative noise (2.20-2.27 um) > 3x the reference median, 2011 is "not usable".
2. Bins: 10 deg latitude x emission 0-30 / 30-60 deg; only bins present in both sets (>= MINN spectra each).
3. Index per bin R = mean(feature window) / mean(reference window) over the spectra in the bin; d = ln R(a) - ln R(b);
   error from 1000 bootstrap resamples of spectra (each set resampled within the bin); combined over bins by
   inverse-variance weighting.
4. Null tests (must pass first): reference 2006 vs 2007, |d| < 2 sigma for SO2 and H2O; control index (CO)
   2011 vs reference, |d| < 2 sigma.
5. Conversion (only if all null tests pass): ln(q2011/q0) = d / s, s in [s/F, s*F]; SO2 = 130 exp(d/s) (+/-50),
   H2O = 31 exp(d/s) (+/-2). The error combines the d error, the anchor error and the s range (half the spread of the
   values at s/F and s*F, added in quadrature).
MINN (minimum spectra per bin per set) = 20 is an implementation choice made before the indices were computed.
Usage: python3 -I 02_indices.py <test.npz> <ref.npz> <s_so2> <s_h2o> <F> <out.json>"""
import sys, json, numpy as np
tf, rf, s_so2, s_h2o, F, outj = sys.argv[1:7]; s_so2, s_h2o, F = float(s_so2), float(s_h2o), float(F)
MINN, NB = 20, 1000; rng = np.random.default_rng(18)
import os; POSTHOC = os.environ.get('A18_POSTHOC_DROP_NONPOS') == '1'   # post hoc diagnostic only: drop bins with a non-positive window mean
T = dict(np.load(tf)); Rf = dict(np.load(rf))
IDX = {'so2': ('so2_f', 'so2_r'), 'h2o': ('h2o_f', 'h2o_r'), 'co': ('co_f', 'co_r')}
def subset(D, m): return {k: v[m] for k, v in D.items()}
def year(D): return np.array([str(x)[:4] for x in D['date']])
def bins(D):
    lb = np.floor(D['lat'] / 10).astype(int); eb = (D['em'] >= 30).astype(int); return lb * 10 + eb
def compare(A, Bd, idx):
    fa, ra = IDX[idx]; ka, kb = bins(A), bins(Bd); rows = []
    for b in sorted(set(ka) & set(kb)):
        ia = np.where(ka == b)[0]; ib = np.where(kb == b)[0]
        if len(ia) < MINN or len(ib) < MINN: continue
        def lnR(D, i): return np.log(D[fa][i].mean() / D[ra][i].mean())
        if POSTHOC and min(A[fa][ia].mean(), A[ra][ia].mean(), Bd[fa][ib].mean(), Bd[ra][ib].mean()) <= 0: continue
        d = lnR(A, ia) - lnR(Bd, ib)
        bs = [lnR(A, rng.choice(ia, len(ia))) - lnR(Bd, rng.choice(ib, len(ib))) for _ in range(NB)]
        rows.append(dict(bin_lat=int(b // 10) * 10, em_bin='30-60' if b % 10 else '0-30', na=len(ia), nb=len(ib), d=float(d), err=float(np.std(bs))))
    if not rows: return dict(n_bins=0)
    d = np.array([r['d'] for r in rows]); e = np.array([r['err'] for r in rows]); w = 1 / e ** 2
    dm = float((w * d).sum() / w.sum()); em = float(1 / np.sqrt(w.sum()))
    chi2 = float((((d - dm) / e) ** 2).sum())
    return dict(n_bins=len(rows), d=dm, err=em, z=dm / em, chi2_between_bins=chi2, dof=len(rows) - 1, bins=rows)
out = {}
# 1. quality
nt, nr = float(np.median(T['noise'])), float(np.median(Rf['noise']))
out['n_spectra'] = dict(test=int(len(T['lat'])), ref=int(len(Rf['lat'])))
out['noise_median'] = dict(test=nt, ref=nr, ratio=nt / nr); out['usable'] = bool(nt <= 3 * nr)
# 4. null tests
yr = year(Rf); out['ref_years'] = {y: int((yr == y).sum()) for y in sorted(set(yr))}
A6, A7 = subset(Rf, yr == '2006'), subset(Rf, yr == '2007')
out['null_2006_vs_2007'] = {i: compare(A6, A7, i) for i in ('so2', 'h2o', 'co')}
out['control_co_2011_vs_ref'] = compare(T, Rf, 'co')
def ok(r): return r.get('n_bins', 0) > 0 and abs(r['d']) < 2 * r['err']
out['pass_null'] = dict(so2_06_07=ok(out['null_2006_vs_2007']['so2']), h2o_06_07=ok(out['null_2006_vs_2007']['h2o']),
                        co_2011_ref=ok(out['control_co_2011_vs_ref']))
out['validated'] = bool(out['usable'] and all(out['pass_null'].values()))
# 3. test comparison (computed in all cases; reported as a measurement only if validated)
out['test_2011_vs_ref'] = {i: compare(T, Rf, i) for i in ('so2', 'h2o')}
# 5. conversion
def conv(r, s, q0, eq0):
    if r.get('n_bins', 0) == 0: return None
    d, e = r['d'], r['err']; q = q0 * np.exp(d / s)
    qs = [q0 * np.exp(d / (s / F)), q0 * np.exp(d / (s * F))]
    ed = q * e / abs(s); ea = eq0 * np.exp(d / s); es = 0.5 * abs(qs[0] - qs[1])
    tot = float(np.sqrt(ed ** 2 + ea ** 2 + es ** 2))
    return dict(value=float(q), err=tot, err_d=float(ed), err_anchor=float(ea), err_s=float(es), s=s, F=F,
                frac_err=tot / float(q), use_for_16B=bool(tot / q <= 0.5))
out['conversion'] = dict(so2_ppm=conv(out['test_2011_vs_ref']['so2'], s_so2, 130.0, 50.0),
                         h2o_ppm=conv(out['test_2011_vs_ref']['h2o'], s_h2o, 31.0, 2.0),
                         reported_as_measurement=out['validated'])
out['posthoc_drop_nonpositive_bins'] = POSTHOC
print(json.dumps({k: v for k, v in out.items() if k not in ('null_2006_vs_2007', 'control_co_2011_vs_ref', 'test_2011_vs_ref')}, indent=1))
for k in ('null_2006_vs_2007',):
    for i, r in out[k].items(): print(k, i, {x: r.get(x) for x in ('n_bins', 'd', 'err', 'z', 'chi2_between_bins', 'dof')})
for k in ('control_co_2011_vs_ref',): print(k, {x: out[k].get(x) for x in ('n_bins', 'd', 'err', 'z', 'chi2_between_bins', 'dof')})
for i, r in out['test_2011_vs_ref'].items(): print('test', i, {x: r.get(x) for x in ('n_bins', 'd', 'err', 'z', 'chi2_between_bins', 'dof')})
json.dump(out, open(outj, 'w'), indent=1)
