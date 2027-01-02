"""Pre-registered INMS fit (see PREREGISTRATION.md, Amendments 1 and 2).

Usage:
  python3 -I 01_fit.py <flyby_id> <mode> <out.json> <L1A csv> [more L1A csv ...]
  flyby_id: T, E21, E14, E17, E18;  mode: csn or osnb

Fits the window-minus-background mass spectrum with non-negative least squares
against species cracking patterns (flight calibration table first, NIST otherwise),
bootstraps over mass scans, and tests extra species by delta BIC.
"""
import sys, os, json, csv, re
import numpy as np, pandas as pd
from scipy.optimize import nnls

HERE = os.path.dirname(os.path.abspath(__file__))
flyby, mode, out = sys.argv[1], sys.argv[2], sys.argv[3]
files = sys.argv[4:]
SRC = 'OS' if mode == 'osnb' else 'CS'
MASSES = np.arange(1, 61)
RNG = np.random.default_rng(20270102)

# ---------------- cracking patterns and sensitivities ----------------
XS = json.load(open(os.path.join(HERE, 'xs70.json')))
def read_cal():
    rows = list(csv.reader(open(os.path.join(HERE, '2004001_CAL_01.CSV'))))
    hdr = rows[0]; cal = {}
    for r in rows[1:]:
        d = dict(zip(hdr, r))
        if d['Source'] != SRC or d['El_En'] != '70' or d['Filament'] != 'Primary':
            continue
        f = d['Formula'].strip()
        if '(' in f:       # isotopologue rows
            continue
        pat = {}
        for k in range(1, 40):
            m, fr = d.get(f'Mass_{k}', ''), d.get(f'Frac_{k}', '')
            if m and fr:
                pat[int(float(m))] = float(fr)
        # prefer the flight calibration row over the NIST row copied into the table
        if f in cal and d['File'] == 'NIST':
            continue
        cal[f] = dict(pat=pat, sens_major=float(d['Sens']), major=int(float(d['MajPk'])), file=d['File'])
    return cal
CAL = read_cal()

NISTNAME = {'H2O': 'H2O', 'NH3': 'NH3', 'H2S': 'H2S', 'CH3OH': 'CH3OH', 'H2CO': 'H2CO', 'C3H6': 'C3H6',
            'CH4': 'CH4', 'CO2': 'CO2', 'HCN': 'HCN', 'C2H6': 'C2H6', 'C2H2': 'C2H2', 'C2H4': 'C2H4',
            'CO': 'CO', 'N2': 'N2', 'H2': 'H2', 'O2': 'O2', 'DMS': 'DMS', 'CH3SH': 'CH3SH', 'PH3': 'PH3',
            'CH3COOH': 'CH3COOH'}
def read_jdx(name):
    txt = open(os.path.join(HERE, 'nist', name + '.jdx')).read()
    body = txt.split('##PEAK TABLE=(XY..XY)')[1].split('##END')[0]
    pat = {}
    for m, i in re.findall(r'(\d+),(\d+)', body):
        pat[int(m)] = float(i)
    mx = max(pat.values())
    return {m: v / mx for m, v in pat.items()}

def species(name):
    """Pattern normalised to sum 1 over MASSES, and sensitivity for the total ion rate."""
    if name in CAL:
        c = CAL[name]; pat = c['pat']
        v = np.array([pat.get(int(m), 0.0) for m in MASSES])
        fmaj = pat.get(c['major'], 0) / v.sum()
        sens_tot = c['sens_major'] / fmaj
        src = 'flight calibration (' + c['file'] + ')'
    else:
        pat = read_jdx(NISTNAME[name])
        v = np.array([pat.get(int(m), 0.0) for m in MASSES])
        n2 = CAL['N2']; v2 = np.array([n2['pat'].get(int(m), 0) for m in MASSES])
        sens_n2_tot = n2['sens_major'] / (n2['pat'][28] / v2.sum())
        if name in XS:
            sens_tot = sens_n2_tot * XS[name] / XS['N2']; src = 'NIST pattern, BEB cross-section scaling'
        elif name == 'HCN' and SRC == 'OS':
            sens_tot = None; src = 'NIST pattern, Amendment 1.2'
        else:
            sens_tot = None; src = 'NIST pattern, sensitivity = H2O (Amendment 1.1, factor-2 systematic)'
    return v / v.sum(), sens_tot, src

# ---------------- data ----------------
def load(fs):
    parts = []
    for f in fs:
        d = pd.read_csv(f, skipinitialspace=True, low_memory=False)
        d.columns = [c.strip().upper() for c in d.columns]
        d = d[d['SOURCE'].astype(str).str.strip().str.lower() != 'source'].copy()
        parts.append(d)
    d = pd.concat(parts, ignore_index=True)
    for c in ['TIME_CA', 'ALT_T', 'MASS_PER_CHARGE', 'C1COUNTS', 'C2COUNTS', 'C1RATE', 'C2RATE',
              'DATA_RELIABILITY', 'SCLK', 'UTTIME']:
        if c in d: d[c] = pd.to_numeric(d[c], errors='coerce')
    d['SOURCE'] = d['SOURCE'].astype(str).str.strip().str.lower()
    tca = d['TIME_CA']
    d['t'] = tca / 1000.0 if np.nanmax(np.abs(tca)) > 1e5 else tca   # Amendment 2.4
    if 'C1RATE' not in d:   # version-05 files: rate = counts / 31.1 ms integration (Amendment 3)
        d['C1RATE'] = d['C1COUNTS'] / 0.0311; d['C2RATE'] = d['C2COUNTS'] / 0.0311
    return d

d = load(files)
d = d[(d.DATA_RELIABILITY == 0) & (d.SOURCE == mode)]
d = d[np.isfinite(d.MASS_PER_CHARGE) & (np.abs(d.MASS_PER_CHARGE - np.round(d.MASS_PER_CHARGE)) < 0.01)].copy()
d['m'] = np.round(d.MASS_PER_CHARGE).astype(int)

# Step 1: C1, or scaled C2 when C1 saturates
ok = (d.C1COUNTS > 1e3) & (d.C1COUNTS < 5e4) & (d.C2COUNTS > 0)
k = float(np.median(d.C1COUNTS[ok] / d.C2COUNTS[ok])) if ok.sum() > 20 else np.nan
d['rate'] = d.C1RATE
sat = (d.C1COUNTS > 5e5) | ((d.C1COUNTS == 0) & (d.C2COUNTS >= 50))   # Amendments 4 and 5
if sat.any():
    d.loc[sat, 'rate'] = d.loc[sat, 'C2RATE'] * k

if flyby == 'T':
    win = d[d.ALT_T < 1100]
else:
    win = d[np.abs(d.t) <= 60]
bg = d[(np.abs(d.t) >= 600) & (np.abs(d.t) <= 1800)]

# scans: a new scan starts each time the mass drops
def scan_ids(x):
    m = x.m.to_numpy(); s = np.zeros(len(m), int)
    s[1:] = np.cumsum(np.diff(m) < 0)
    return s
win = win.sort_values('t', kind='stable').copy(); win['scan'] = scan_ids(win)
bgm = bg.groupby('m').rate.mean()

# per-scan sums and counts for a fast bootstrap over scans
_sc = win.groupby(['scan', 'm']).rate.agg(['sum', 'size']).unstack('m')
SCANS = _sc.index.to_numpy()
_S = np.zeros((len(SCANS), len(MASSES))); _N = np.zeros((len(SCANS), len(MASSES)))
for j, m in enumerate(MASSES):
    if ('sum', m) in _sc.columns:
        _S[:, j] = _sc[('sum', m)].fillna(0).to_numpy(); _N[:, j] = _sc[('size', m)].fillna(0).to_numpy()
BGV = np.array([bgm[m] if m in bgm.index else 0.0 for m in MASSES])
def spectrum_idx(idx):
    n = _N[idx].sum(0)
    with np.errstate(invalid='ignore', divide='ignore'):
        y = _S[idx].sum(0) / n - BGV
    y[n == 0] = np.nan
    return y
def spectrum(w):
    return spectrum_idx(np.arange(len(SCANS)))
def boot_idx():
    return RNG.integers(0, len(SCANS), len(SCANS))

y0 = spectrum(win)
sampled = np.isfinite(y0)
res = dict(flyby=flyby, mode=mode, n_rows=int(len(win)), n_scans=int(win.scan.nunique()),
           masses_sampled=[int(m) for m in MASSES[sampled]], c2_scale=k, n_saturated=int(sat.sum()),
           alt_range_km=[float(win.ALT_T.min()), float(win.ALT_T.max())],
           masses_without_background=[int(m) for m in MASSES[sampled] if m not in bgm.index])

if mode == 'osnb':
    # Amendment 2.1: ratios from masses 2, 18, 44 only
    pH2O, sH2O, _ = species('H2O'); pH2, sH2, _ = species('H2'); pCO2, sCO2, _ = species('CO2')
    def ratios(y):
        i2, i18, i44 = 1, 17, 43
        tot_h2o = y[i18] / pH2O[i18]
        h2_rate = (y[i2] - tot_h2o * pH2O[i2]) / pH2[i2]
        co2_rate = y[i44] / pCO2[i44]
        return (h2_rate / sH2) / (tot_h2o / sH2O), (co2_rate / sCO2) / (tot_h2o / sH2O)
    r0 = ratios(y0)
    bs = []
    scans = win.scan.unique()
    for _ in range(1000):
        bs.append(ratios(spectrum_idx(boot_idx())))
    bs = np.array(bs)
    res.update(H2_over_H2O=r0[0], CO2_over_H2O=r0[1],
               H2_over_H2O_p16_p84=np.nanpercentile(bs[:, 0], [16, 84]).tolist(),
               CO2_over_H2O_p16_p84=np.nanpercentile(bs[:, 1], [16, 84]).tolist(),
               spectrum={int(m): float(v) for m, v in zip(MASSES[sampled], y0[sampled])})
    json.dump(res, open(out, 'w'), indent=1); print(json.dumps(res, indent=1)); sys.exit()

# ---------------- full fit (CSN) ----------------
BASE = (['N2', 'CH4', 'H2', 'Ar', 'HCN', 'C2H2', 'C2H4', 'C2H6'] if flyby == 'T' else
        ['H2O', 'CO2', 'CH4', 'NH3', 'H2', 'CO', 'N2', 'HCN', 'C2H2', 'C2H4', 'C2H6'])
EXTRA = [] if flyby == 'T' else ['CH3OH', 'H2CO', 'C3H6', 'H2S', 'O2', 'PH3', 'CH3SH', 'DMS', 'CH3COOH']
REF = 'N2' if flyby == 'T' else 'H2O'
SP = {n: species(n) for n in BASE + EXTRA + [REF]}

use = sampled & (MASSES >= 1)
def sigma_of(w):
    # per-mass standard error of the mean rate, with Poisson floor
    g = w.groupby('m').rate.agg(['std', 'size', 'mean'])
    s = np.full(len(MASSES), np.nan)
    for i, m in enumerate(MASSES):
        if m in g.index:
            s[i] = np.sqrt(max(g.loc[m, 'std'] ** 2, abs(g.loc[m, 'mean']) + 1.0) / g.loc[m, 'size'])
    return s
sig0 = sigma_of(win)

def fit(y, names, sig):
    A = np.array([SP[n][0] for n in names]).T[use]
    W = 1 / sig[use]
    a, rn = nnls(A * W[:, None], y[use] * W)
    chi2 = rn ** 2
    return a, chi2

def mixing(a, names):
    sref = SP[REF][1]
    out = {}
    for ai, n in zip(a, names):
        s = SP[n][1] if SP[n][1] is not None else sref
        out[n] = (ai / s) / (a[names.index(REF)] / sref) if a[names.index(REF)] > 0 else np.nan
    return out

a0, chi0 = fit(y0, BASE, sig0)
mix0 = mixing(a0, BASE)
nobs = int(use.sum())
bic0 = chi0 + len(BASE) * np.log(nobs)
scans = win.scan.unique()
boots = []
for _ in range(1000):
    a, _ = fit(spectrum_idx(boot_idx()), BASE, sig0)
    boots.append([mixing(a, BASE)[n] for n in BASE])
boots = np.array(boots)
res['base'] = {n: dict(mixing_ratio=mix0[n], p16_p84=np.nanpercentile(boots[:, i], [16, 84]).tolist(),
                       sd=float(np.nanstd(boots[:, i])), source=SP[n][2]) for i, n in enumerate(BASE)}
res['chi2_base'] = float(chi0); res['n_masses'] = nobs

extra = {}
for e in EXTRA:
    names = BASE + [e]
    a, chi = fit(y0, names, sig0)
    bic = chi + len(names) * np.log(nobs)
    bs = []
    for _ in range(300):
        aa, _ = fit(spectrum_idx(boot_idx()), names, sig0)
        bs.append(aa[-1])
    sd = float(np.std(bs))
    mix = mixing(a, names)[e]
    extra[e] = dict(dBIC=float(bic0 - bic), amp=float(a[-1]), amp_sd=sd,
                    amp_over_sd=float(a[-1] / sd) if sd > 0 else None, mixing_ratio=mix,
                    needed=bool((bic0 - bic) > 10 and sd > 0 and a[-1] / sd > 3), source=SP[e][2])
res['extra'] = extra
res['residual_top'] = sorted(
    [(int(m), float(r)) for m, r in zip(MASSES[use], ((y0 - np.array([SP[n][0] for n in BASE]).T @ a0) / sig0)[use])],
    key=lambda x: -abs(x[1]))[:10]
json.dump(res, open(out, 'w'), indent=1, default=float)
print(json.dumps(res, indent=1, default=float))
