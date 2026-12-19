"""Joint 70 and 22 eV PO+ fit near 8 km, below the clouds.
70 eV scans: P+ ~ Poisson(bP + A_i rP); 47.000 ~ Poisson(CO2 isotopologues + k A_i rPO + c E_i + d H2O_i) (script 25's water model).
22 eV scan (8.2 km, scan 40): the 70 eV-equivalent P+ amplitude and 'rest' at 8.2 km are interpolated per CO2 between the
70 eV scans at 10.2 and 7.0 km, then scaled by energy yields:
  P+ = bP + RP x A70(8.2) rP;  47.000 = CO2 isotopologues + k x RPO x A70(8.2) rPO + Rr x rest70(8.2).
RP >= 0 is free (held by the P+ counts). PO+ cases: 'coupled SO2-like' RPO <= 2.97 x RP (PO+/P+ rises at 22 eV at most as
SO+/S+ does); 'SO+-like' RPO <= 0.67 (falls no less than SO+ from SO2, whatever P+ does); 'parent-like' RPO <= 1.1.
Rest cases: 'water' (the rest of 47 follows water vapour, using the H2O+ counts measured in the 22 eV scan itself, plus a
CO2-like part rising at most 1.1), Rr <= 1.1 (largest non-hydride parent rise on this instrument) or Rr <= 2.35 (H2S+, the largest rise seen).
Tests k = 0 (toys) and gives the profile and 95% upper limit for k. Two 70 eV sets: the five scans 12.2 to 6.2 km, and all 20.
Reuses 24_po_below.py and 25_po_water.py set-up.
Usage: python3 -I 26_po_joint22.py gas_samples.csv calibration_fits.csv outdir 24_po_below.py 25_po_water.py"""
import sys, json
src = open(sys.argv[5]).read().split('res = {}')[0].replace("sys.argv = sys.argv[:4]", "sys.argv = sys.argv[:5]")
g = {}; exec(src, g)
np, poisson, minimize, scan, chi2 = g['np'], g['poisson'], g['minimize'], g['scan'], g['chi2']
from scipy.special import gammaln
S40 = scan(40); S38, S41 = scan(38), scan(41); w = (S38['alt'] - S40['alt']) / (S38['alt'] - S41['alt'])   # weight on scan 41
SETS = {'five scans 12.2 to 6.2 km': [scan(i) for i in [36, 37, 38, 41, 42]], 'all 20 scans': g['REGS']['below clouds']}
H2Osc = {k: np.mean([s['H2O'] for s in v]) for k, v in SETS.items()}
print('22 eV scan at %.1f km: P+ %d (background %.1f); 47.000 %d (CO2 isotopologues %.1f, excess %.1f)' % (S40['alt'], S40['nP'], S40['bP'], S40['n47'], S40['b47'], S40['n47'] - S40['b47']))
def make(S, pocase, rrmax, setname):
    N = len(S); i38 = [s['i'] for s in S].index(38); i41 = [s['i'] for s in S].index(41); hs = H2Osc[setname]
    a = {q: np.array([s[q] for s in S], float) for q in ['nP', 'bP', 'rP', 'n47', 'b47', 'rPO', 'E', 'H2O']}; a['E'] *= 1e-6; a['H2O'] /= hs
    E40 = S40['E'] * 1e-6
    # params: k, c, d, A_1..N, RP, t (PO+ yield parameter in [0,1]), Rr
    def model(p, k=None):
        if k is None: k = p[0]
        c, d = p[1], p[2]; A = p[3:3 + N]; RP, t, Rr = p[3 + N:]
        muP = a['bP'] + A * a['rP']; rest = c * a['E'] + d * a['H2O']; mu = a['b47'] + k * A * a['rPO'] + rest
        perE_A = (1 - w) * A[i38] / a['E'][i38] + w * A[i41] / a['E'][i41]; perE_r = (1 - w) * rest[i38] / a['E'][i38] + w * rest[i41] / a['E'][i41]
        A70 = perE_A * E40; r70 = perE_r * E40
        RPO = t * (2.97 * RP if pocase == 'coupled SO2-like' else (0.67 if pocase == 'SO+-like' else 1.1))
        if rrmax == 'water':   # rest follows water vapour itself: its 22 eV part is d x the H2O+ counts measured in scan 40, plus a CO2-like part (rise <= 1.1)
            rest40 = Rr * c * E40 + d * S40['H2O'] / hs
        else: rest40 = Rr * r70
        muP40 = S40['bP'] + RP * A70 * S40['rP']; mu40 = S40['b47'] + k * RPO * A70 * S40['rPO'] + rest40
        return muP, mu, muP40, mu40
    def nll(p, k=None, data=None):
        nP, n47, nP40, n4740 = data if data is not None else (a['nP'], a['n47'], S40['nP'], S40['n47'])
        muP, mu, muP40, mu40 = model(p, k); muP = np.maximum(muP, 1e-9); mu = np.maximum(mu, 1e-9)
        return (np.sum(muP - nP * np.log(muP) + gammaln(nP + 1)) + np.sum(mu - n47 * np.log(mu) + gammaln(n47 + 1))
                + muP40 - nP40 * np.log(max(muP40, 1e-9)) + gammaln(nP40 + 1) + mu40 - n4740 * np.log(max(mu40, 1e-9)) + gammaln(n4740 + 1))
    ex = np.maximum(a['n47'] - a['b47'], 1)
    SC = np.r_[5.0, ex.mean() / a['E'].mean(), ex.mean(), np.maximum(a['nP'] - a['bP'], 1) / a['rP'], 0.3, 0.5, 1.0]
    RRM = 1.1 if rrmax == 'water' else rrmax
    bnds = [(0, 40), (0, None), (0, None)] + [(0, None)] * N + [(0, 5), (0, 1), (0, RRM)]
    zb = [(lo / sc if lo is not None else None, hi / sc if hi is not None else None) for (lo, hi), sc in zip(bnds, SC)]
    def starts(data):
        nPd = data[0] if data is not None else a['nP']
        A0 = np.maximum(nPd - a['bP'], 1) / a['rP']
        for k0 in [0.0, 2.0, 6.0, 12.0]:
            for c0, d0 in [(0.8, 0.0), (0.0, 0.8), (0.4, 0.4)]:
                for t0, rr0 in [(0.5, 0.5 * RRM), (1.0, 0.2 * RRM), (0.0, RRM)]:
                    yield np.r_[k0, c0 * SC[1], d0 * SC[2], A0, 0.05, t0, rr0]
    def fit(kfix=None, data=None, warm=None):
        best = None
        cand = list(starts(data)) if warm is None else [warm] + list(starts(data))[::6]
        for p0 in cand:
            p0 = p0.copy()
            if kfix is not None: p0[0] = kfix
            zb2 = list(zb); 
            if kfix is not None: zb2[0] = (kfix / SC[0], kfix / SC[0])
            z0 = np.clip(p0 / SC, [b[0] if b[0] is not None else -np.inf for b in zb2], [b[1] if b[1] is not None else np.inf for b in zb2])
            r = minimize(lambda z: nll(z * SC, data=data), z0, method='L-BFGS-B', bounds=zb2, options={'maxiter': 5000})
            r = minimize(lambda z: nll(z * SC, data=data), r.x, method='Powell', bounds=zb2, options={'maxiter': 20000, 'xtol': 1e-6, 'ftol': 1e-10})
            if best is None or r.fun < best.fun: best = r
        return best.fun, best.x * SC
    def profile(grid):
        L, p = fit(); prof = {}; warm = p
        for k in grid:
            Lk, pk = fit(kfix=k, warm=warm); prof[k] = Lk; warm = pk
        for k in grid[::-1]:   # backward sweep, keep the better
            Lk, pk = fit(kfix=k, warm=warm)
            if Lk < prof[k]: prof[k] = Lk
            warm = pk
        Lmin = min([L] + list(prof.values()))
        return Lmin, p, {k: 2 * (v - Lmin) for k, v in prof.items()}
    def simulate(p, rng):
        muP, mu, muP40, mu40 = model(p)
        return rng.poisson(muP), rng.poisson(mu), rng.poisson(muP40), rng.poisson(mu40)
    return fit, simulate, profile
rng = np.random.default_rng(13); res = {}
GRID = [0, 1, 2, 3, 4, 6, 8, 10, 12, 15]
for setname, S in SETS.items():
    print('\n70 eV set: %s' % setname)
    for pocase in ['coupled SO2-like', 'SO+-like', 'parent-like']:
        for rrmax in ['water', 1.1, 2.35]:
            fit, simulate, profile = make(S, pocase, rrmax, setname)
            L, p, prof = profile(GRID)
            N = len(S); RP, t, Rr = p[3 + N:]
            q0 = prof[0]; pk0 = None
            if q0 > 1:
                _, p0 = fit(kfix=0); c = 0; nt = 100
                for _ in range(nt):
                    d = simulate(p0, rng); Lf, _ = fit(data=d); Lz, _ = fit(kfix=0, data=d); c += 2 * max(Lz - Lf, 0) >= q0
                pk0 = (c + 1) / (nt + 1)
            up = max([k for k in GRID if prof[k] <= 2.71] + [0])
            key = '%s | %s | rest %s' % (setname, pocase, rrmax)
            res[key] = {'k_hat': p[0], 'RP22': RP, 'RPO_param_t': t, 'Rr': Rr, 'profile': prof, 'k95_asym': up, 'q_k0': q0, 'p_k0_toys': pk0}
            print('  PO+ %-17s rest %-5s: best PO+/P+ %5.2f (P+ yield at 22 eV %.2f, rest/CO2-part rise %.2f); k = 0 costs %.1f%s; 95%% upper about %s; profile %s'
                  % (pocase, str(rrmax), p[0], RP, Rr, q0, (' (toys p %.3f)' % pk0) if pk0 is not None else '', up,
                     ' '.join('%g:%.1f' % (k, v) for k, v in prof.items())), flush=True)
json.dump(res, open(sys.argv[3] + '/po_joint22.json', 'w'), indent=1, default=float)
