"""Fit the mass-47 excess below the clouds as a mixture of sulfur organics that all give CH3S+ (46.996) at m/z 47.
Components (NIST electron-impact spectra, intensities relative to m/z 47): methanethiol CH3SH, dimethyl sulfide (CH3)2S,
ethanethiol C2H5SH, dimethyl disulfide CH3SSCH3. Optional fifth component 'none': CH3S+ (or any ion at 47.000) with no companions.
Model over the 20 scans at 70 eV from 23.0 to 0.9 km:
  47.000  = known CO2 isotopologues (script 20) + a_i * resp(CH3S+)                       a_i >= 0 free per scan
  47.966  = background + rho * SO2+ amplitude * resp(SO+) + a_i * sum_j w_j r_j(48) * resp(CH4S+)   rho free (SO+/SO2+)
  upper-bound channels (another unmodelled source may add counts, so only a shortfall costs likelihood):
    61.977 C2H6S+ 62.019, 60.968 C2H5S+ 61.011, 35.005 H3S+ 34.995, 78.924 CH3S2+ 78.968, 93.920 C2H6S2+ 93.991,
    29.039 C2H5+ 29.039 (ethanethiol only), 33.992 H2S+ 33.988
  r_j(m) = I_j(m) / I_j(47); w_j = share of the CH3S+ signal from compound j (sum 1).
Outputs: best mixture, profile ranges of each share (simplex grid, step 0.05; 0.1 with 'none'), the fit with every companion
free for comparison, toy calibration of the mixture against that free fit, and a 22 eV check (scan 40, 8.2 km) of the m/z 48
companion with the SO+ fall at 22 eV as a stated parameter.
Usage: python3 -I 28_sulfur_organic_mix.py gas_samples.csv calibration_fits.csv outdir nist_dir [ntoys]"""
import sys, json, re, itertools, numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.stats import poisson, chi2
df = pd.read_csv(sys.argv[1]); cal = pd.read_csv(sys.argv[2]); out = sys.argv[3]; nist = sys.argv[4]
NTOY = int(sys.argv[5]) if len(sys.argv) > 5 else 50
bk = df.iloc[0:4].mean(numeric_only=True); CO2 = '44.991'; O18, O17, C13 = 0.002005, 0.000381, 0.01124
def med(c): return np.nanmedian(cal[c])
def eps_R(i, m):
    g = lambda c: cal[c][i] if np.isfinite(cal[c][i]) else med(c)
    if m <= 40: f = (m - 15) / 25; return (g('eps15_ppm') + f * (g('eps40_ppm') - g('eps15_ppm'))) * 1e-6, g('R15') + f * (g('R40') - g('R15'))
    f = (m - 40) / 96; return (g('eps40_ppm') + f * (g('eps136_ppm') - g('eps40_ppm'))) * 1e-6, g('R40') + f * (g('R136') - g('R40'))
def resp(ch, m, i): e, R = eps_R(i, m); return float(np.exp(-4 * np.log(2) * ((float(ch) - m * (1 + e)) / (m / R)) ** 2))
def amp(ch, m, i): return (df.loc[i, ch] - bk[ch]) / resp(ch, m, i)
def pred47(i):
    a46 = amp('45.995', 45.99243, i); r47 = (2 * C13 * O18 + 2 * O17 * O18) / (2 * O18 + 2 * C13 * O17)
    return bk['47.000'] + a46 * r47 * resp('47.000', 46.99742, i)
def nist_pat(f):
    t = open(f).read(); body = t.split('##PEAK TABLE=')[1] if '##PEAK TABLE=' in t else t.split('##XYDATA=')[1]
    pk = {int(a): int(b) for a, b in re.findall(r'(\d+),(\d+)', body)}; mx = max(pk.values()); return {k: v / mx for k, v in pk.items()}
B70 = [i for i in [27, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 41, 42, 43, 44, 45, 46, 47, 48, 49] if np.isfinite(df.loc[i, CO2])]
NS = len(B70)
COMP = [('methanethiol', 'C74931'), ('dimethyl sulfide', 'C75183'), ('ethanethiol', 'C75081'), ('dimethyl disulfide', 'C624920')]
PAT = {nm: nist_pat('%s/%s.jdx' % (nist, f)) for nm, f in COMP}
# upper-bound companion channels: (channel, nominal m/z, exact ion mass, label, compounds it applies to or None for all)
UB = [('61.977', 62, 62.01902, 'C2H6S+', None), ('60.968', 61, 61.01120, 'C2H5S+', None), ('35.005', 35, 34.99500, 'H3S+', None),
      ('78.924', 79, 78.96762, 'CH3S2+', None), ('93.920', 94, 93.99109, 'C2H6S2+', None), ('29.039', 29, 29.03913, 'C2H5+', ['ethanethiol']),
      ('33.992', 34, 33.98772, 'H2S+', None)]
UB = [u for u in UB if u[0] in df.columns]
def ratio(nm, m): return PAT[nm].get(m, 0.0) / PAT[nm][47]
print('Companion intensities per m/z 47 (NIST):')
for nm, _ in COMP:
    print('  %-18s 48 %.3f | ' % (nm, ratio(nm, 48)) + ', '.join('%d %.3f' % (u[1], ratio(nm, u[1]) if (u[4] is None or nm in u[4]) else 0) for u in UB))
# data arrays
n47 = df.loc[B70, '47.000'].to_numpy(float); b47 = np.array([pred47(i) for i in B70]); g47 = np.array([resp('47.000', 46.99555, i) for i in B70])
n48 = df.loc[B70, '47.966'].to_numpy(float); b48 = bk['47.966']; so2 = np.array([amp('63.962', 63.96202, i) * resp('47.966', 47.96699, i) for i in B70])
g48 = np.array([resp('47.966', 48.00337, i) for i in B70])
nU = np.array([df.loc[B70, u[0]].to_numpy(float) for u in UB]); bU = np.array([[bk[u[0]]] * NS for u in UB])
gU = np.array([[resp(u[0], u[2], i) for i in B70] for u in UB])
print('Channel responses (median over scans): 47 %.3f, 48 %.3f, ' % (np.median(g47), np.median(g48)) + ', '.join('%s %.3f' % (u[3], np.median(g)) for u, g in zip(UB, gU)))
A0 = np.maximum((n47 - b47) / g47, 5.0)       # scale of the per-scan amplitudes
NAMES = [c[0] for c in COMP]
def coefs(w, f48=None):
    """per-unit-amplitude companions for share vector w over NAMES (+ 'none' if len 5)."""
    c48 = sum(w[j] * ratio(nm, 48) for j, nm in enumerate(NAMES)) if f48 is None else f48
    cU = np.array([sum(w[j] * ratio(nm, u[1]) for j, nm in enumerate(NAMES) if (u[4] is None or nm in u[4])) for u in UB]) if f48 is None else np.zeros(len(UB))
    return c48, cU
def make_nll(N47, N48, NU):
    c47 = N47 * np.log(np.maximum(N47, 1e-300)) - N47; cU0 = NU * np.log(np.maximum(NU, 1e-300)) - NU
    def f(p, c48, cU):
        s = p[:NS]; rho = p[NS]; a = s * A0
        m47 = np.maximum(b47 + a * g47, 1e-9); m48 = np.maximum(b48 + rho * so2 + a * c48 * g48, 1e-9); mU = np.maximum(bU + a[None, :] * cU[:, None] * gU, 1e-9)
        L = np.sum(m47 - N47 * np.log(m47)) + np.sum(m48 - N48 * np.log(m48))
        over = mU > NU; L += np.sum(np.where(over, mU - NU * np.log(mU) + cU0, 0.0))
        r47 = 1 - N47 / m47; r48 = 1 - N48 / m48; rU = np.where(over, 1 - NU / mU, 0.0)
        ga = r47 * g47 + r48 * c48 * g48 + np.sum(rU * cU[:, None] * gU, axis=0)
        return L, np.append(ga * A0, np.sum(r48 * so2))
    return f
def fit(f, c48, cU, x0=None, rho=None):
    x0 = np.append(np.ones(NS), 0.6 if rho is None else rho) if x0 is None else x0
    r = minimize(f, x0, args=(c48, cU), jac=True, method='L-BFGS-B', bounds=[(0, 50)] * NS + [(0, 3) if rho is None else (rho, rho)])
    return r.fun, r.x
def simplex(k, step):
    m = int(round(1 / step))
    for c in itertools.product(range(m + 1), repeat=k - 1):
        if sum(c) <= m: yield np.array(list(c) + [m - sum(c)]) / m
def scan_grid(f, k, step):
    rows = []; x = None
    for w in simplex(k, step):
        L, x = fit(f, *coefs(w), x0=x if x is not None else None); rows.append((L, w, x))
    return rows
def free_fit(f):
    best = None
    for f48 in np.linspace(0, 1.5, 31):
        L, x = fit(f, *coefs(None, f48)); best = (L, f48, x) if best is None or L < best[0] else best
    r = minimize(lambda q: fit(f, *coefs(None, q[0]), x0=best[2])[0], [best[1]], bounds=[(0, 3)], method='L-BFGS-B')
    return r.fun, r.x[0]
f0 = make_nll(n47, n48, nU)
res = {'ratios': {nm: {'48': ratio(nm, 48), **{str(u[1]): ratio(nm, u[1]) for u in UB}} for nm in NAMES}}
Lfree, f48free = free_fit(f0)
print('\nFree fit (m/z 48 companion free, other companions not required): f48 %.2f per 47' % f48free)
res['free'] = {'nll': Lfree, 'f48': f48free}
for label, k, step in [('forced', 4, 0.05), ('with_none', 5, 0.1)]:
    G = scan_grid(f0, k, step); Ls = np.array([g[0] for g in G]); W = np.array([g[1] for g in G]); ib = Ls.argmin()
    nmz = NAMES + (['none'] if k == 5 else [])
    wb, xb = W[ib], G[ib][2]; d = 2 * (Ls[ib] - Lfree)
    print('\n%s mixture (%s): best shares %s; SO+/SO2+ %.3f; 2dlnL against free fit %.1f'
          % (label, 'sum of sulfur organics = 1' if k == 4 else "plus a 'none' share", ', '.join('%s %.2f' % (a, b) for a, b in zip(nmz, wb)), xb[NS], d))
    prof = {}
    for j, nm in enumerate(nmz):
        vals = np.unique(W[:, j]); pl = np.array([Ls[W[:, j] == v].min() for v in vals]); ok = vals[pl - Ls[ib] <= 1.92]
        prof[nm] = [float(ok.min()), float(ok.max())]; print('  %-18s share 95%% range %.2f to %.2f' % (nm, *prof[nm]))
    # per-channel cost at the best fit
    c48, cU = coefs(wb); a = xb[:NS] * A0; mU = bU + a[None, :] * cU[:, None] * gU
    short = {u[3]: float(np.sum(np.where(mU[k_] > nU[k_], 2 * (mU[k_] - nU[k_] - nU[k_] * np.log(np.maximum(mU[k_], 1e-9) / np.maximum(nU[k_], 1e-9))), 0))) for k_, u in enumerate(UB)}
    print('  cost by upper-bound channel (2dlnL): ' + ', '.join('%s %.1f' % kv for kv in short.items()) + '; m/z 48 per 47 %.2f' % c48)
    res[label] = {'best': dict(zip(nmz, map(float, wb))), 'rho': float(xb[NS]), '2dlnL_vs_free': float(d), 'profile95': prof, 'channel_cost': short, 'f48': float(c48)}
    if label == 'forced':
        # single-compound fits
        for j, nm in enumerate(NAMES):
            w = np.eye(4)[j]; L, _ = fit(f0, *coefs(w)); res[label]['only_' + nm] = float(2 * (L - Ls[ib]))
            print('  %-18s alone: 2dlnL against best mixture %.1f' % (nm, 2 * (L - Ls[ib])))
        Wforced, Lforced, xforced = wb, Ls[ib], xb
# ---- the m/z 48 companion rests on the SO+ subtraction: fix SO+/SO2+ at values across the clog range (0.50 to 0.69)
print('\nm/z 48 companion with SO+/SO2+ held fixed (clog scans range 0.50 to 0.69):')
res['rho_fixed'] = {}
for rho in [0.50, 0.55, 0.60, 0.65, 0.69]:
    best = min((fit(f0, *coefs(None, q), rho=rho)[0], q) for q in np.linspace(0, 1.5, 61))
    L0 = fit(f0, *coefs(None, 0.0), rho=rho)[0]; Lm = fit(f0, *coefs(None, ratio('methanethiol', 48)), rho=rho)[0]
    res['rho_fixed'][str(rho)] = {'f48': best[1], '2dlnL_f48_0': 2 * (L0 - best[0]), '2dlnL_MeSH_0.90': 2 * (Lm - best[0])}
    print('  SO+/SO2+ %.2f: best f48 %.2f; f48 = 0 costs 2dlnL %.1f; methanethiol-only 0.90 costs %.1f' % (rho, best[1], 2 * (L0 - best[0]), 2 * (Lm - best[0])))
json.dump(res, open(out + '/sulfur_organic_mix.json', 'w'), indent=1, default=float)
# ---- toy calibration: is the best forced mixture an acceptable description relative to the free fit?
rng = np.random.default_rng(28); c48, cU = coefs(Wforced); a = xforced[:NS] * A0
m47 = b47 + a * g47; m48 = b48 + xforced[NS] * so2 + a * c48 * g48; mU = np.maximum(bU + a[None, :] * cU[:, None] * gU, nU)
T = []
for t in range(NTOY):
    N47, N48, NU = rng.poisson(m47), rng.poisson(m48), rng.poisson(mU); f = make_nll(N47, N48, NU)
    Lf, _ = free_fit(f); Lm = min(g[0] for g in scan_grid(f, 4, 0.1)); T.append(2 * (Lm - Lf))
T = np.array(T); dobs = 2 * (Lforced - Lfree); p = (np.sum(T >= dobs - 1e-9) + 1) / (len(T) + 1)
print('\nToys (%d, upper-bound channels drawn at max(best fit, observed); toy grid step 0.1): observed 2dlnL %.1f, toy median %.1f, p %.3f'
      % (len(T), dobs, np.median(T), p))
res['toys'] = {'n': len(T), 'obs': dobs, 'median': float(np.median(T)), 'p': float(p)}
# ---- 22 eV check, scan 40 (8.2 km): m/z 48 companion against SO+ with a stated fall of SO+/SO2+ from 70 to 22 eV
i = 40; a47 = amp('47.000', 46.99555, i) - (pred47(i) - bk['47.000']) / resp('47.000', 46.99555, i)
so2_40 = amp('63.962', 63.96202, i) * resp('47.966', 47.96699, i); N = df.loc[i, '47.966']; g = resp('47.966', 48.00337, i)
rho70 = res['forced']['rho']; k0 = (N - b48) / (rho70 * so2_40)
print('\n22 eV (8.2 km): 47.966 holds %d counts, background %.1f, SO2+-based SO+ at the 70 eV ratio %.0f; CH3S+ amplitude %.0f'
      % (N, b48, rho70 * so2_40, a47))
print('  SO+/SO2+ fall (22 eV / 70 eV) that leaves no room for m/z 48: %.2f' % k0)
res['22eV'] = {'counts': float(N), 'SO_at_70eV_ratio': float(rho70 * so2_40), 'a47': float(a47), 'k_zero_room': float(k0), 'cases': []}
for k in [0.4, 0.5, 0.6, 0.67, 0.8, 1.0]:
    base = b48 + k * rho70 * so2_40
    for lab, f48, G in [('best forced mixture, flat ratio', res['forced']['f48'], 1.0), ('best forced mixture, parent rises 1.6x vs CH3S+', res['forced']['f48'], 1.62),
                        ('methanethiol alone', ratio('methanethiol', 48), 1.0), ('methanethiol alone, parent rises 1.6x', ratio('methanethiol', 48), 1.62)]:
        mu = base + f48 * G * a47 * g; pl = poisson.cdf(N, mu); res['22eV']['cases'].append({'k': k, 'case': lab, 'expected': mu, 'p_low': pl})
    fz = max((N - base) / (a47 * g), 0); res['22eV']['cases'].append({'k': k, 'case': 'implied f48', 'value': fz})
    print('  fall %.2f: SO+ %.0f, implied m/z 48 per 47 %.2f | expected counts: mix %.0f (p_low %.2g), mix rising %.0f (%.2g), MeSH %.0f (%.2g), MeSH rising %.0f (%.2g)'
          % (k, k * rho70 * so2_40, fz, *[v for c in res['22eV']['cases'][-5:-1] for v in (c['expected'], c['p_low'])]))
json.dump(res, open(out + '/sulfur_organic_mix.json', 'w'), indent=1, default=float)
