"""Amendment 4A steps 2 and 3: meteoric vs volcanic iron delivery to the cloud deck, Monte Carlo, plus
equilibrium FeCl3 / Fe2Cl6 / FeCl2 vapour at the surface (NIST-JANAF).
Volcanic cloud-reach probability p_cloud (see NOTES.md deviation): 'prereg' = 0 (01_plume.py: all columns collapse
for 1300 K, 200 m/s vents), 'lefevre' = log-uniform 0.025 to 0.11 (Lefevre et al. 2025), 'bound' = 1.
Usage: python3 -I 03_budget_mc.py janaf_dir out.json"""
import sys, json
import numpy as np
JD, OUT = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(20261216)
A = 4.6e18; NA = 6.022e23; YR = 3.156e7
def lu(lo, hi, n=None): return np.exp(rng.uniform(np.log(lo), np.log(hi), n))
def kg_to_col(kg): return kg * 1e3 / 55.85 * NA / A   # Fe atoms per cm2, planet-wide

NDRAW, YEARS, DT = 10000, 1000, 1 / 12.0
nt = int(YEARS / DT); spin = int(50 / DT); win = int(46 / DT)
def stats(col, Nreq):
    c = col[spin:]; ptime = np.mean(c >= Nreq)
    s = rng.integers(0, len(c) - win); pers = np.mean(c[s:s + win] >= Nreq) >= 0.95
    return ptime, pers

res = {}
# ---------- meteoric ----------
pt, pp, tneed = [], [], []
for i in range(NDRAW):
    Nreq = lu(1e16, 1e17); tau = lu(30 / 365.25, 3.0)
    tpd = max(rng.normal(31.0, 15.5), 1.0); F = kg_to_col(tpd * 1e3 * 0.185 * 365.25)   # per cm2 per yr
    col = np.full(nt, F * tau)   # steady flux: steady column
    a, b = stats(col, Nreq); pt.append(a); pp.append(b); tneed.append(3e16 / F)
F0 = kg_to_col(31e3 * 0.185 * 365.25)
res['meteoric'] = dict(P_time=float(np.mean(pt)), P_persist=float(np.mean(pp)), flux_per_cm2_s=F0 / YR,
                       column_at_tau_1yr=F0, tau_needed_for_3e16_yr=float(np.median(tneed)))
# ---------- volcanic ----------
b_, vmin, vmax = 0.7, 1e-3, 1e3
meanV = ((vmax ** (1 - b_) - vmin ** (1 - b_)) / (1 - b_)) / ((vmin ** -b_ - vmax ** -b_) / b_)
def draw_V(n):  # pdf ~ V^-(1+b) on [vmin, vmax]
    u = rng.uniform(size=n); return (vmin ** -b_ - u * (vmin ** -b_ - vmax ** -b_)) ** (-1 / b_)
def volcanic(mode, vlo, vhi):
    pt, pp, flux = [], [], []
    decay_all = None
    for i in range(NDRAW):
        Nreq = lu(1e16, 1e17); tau = lu(30 / 365.25, 3.0)
        Vtot = lu(vlo, vhi); fexp = lu(0.01, 0.2); ffine = lu(0.05, 0.5); fleach = lu(0.1, 1.0)
        pc = 0.0 if mode == 'prereg' else (lu(0.025, 0.11) if mode == 'lefevre' else 1.0)
        lam = Vtot * fexp / meanV; n = rng.poisson(lam * YEARS)
        dep = np.zeros(nt)
        if n and pc > 0:
            V = draw_V(n); hit = rng.uniform(size=n) < pc
            idx = rng.integers(0, nt, n)
            kg = V * 1e9 * 2900 * ffine * 0.078 * fleach * hit
            np.add.at(dep, idx, kg_to_col(kg))
        flux.append(kg_to_col(Vtot * fexp * 1e9 * 2900 * ffine * 0.078 * fleach * pc))
        if dep.any():
            k = np.exp(-DT / tau); col = np.empty(nt); c = 0.0
            # recursive decay, vectorised via filter
            from scipy.signal import lfilter
            col = lfilter([1.0], [1.0, -k], dep)
        else:
            col = dep
        a, b = stats(col, Nreq); pt.append(a); pp.append(b)
    return dict(P_time=float(np.mean(pt)), P_persist=float(np.mean(pp)),
                mean_flux_median_per_cm2_yr=float(np.median(flux)), mean_flux_p95_per_cm2_yr=float(np.percentile(flux, 95)),
                tau_needed_for_3e16_yr_median=float(3e16 / max(np.median(flux), 1e-30)))
res['volcanic'] = {}
for mode in ('prereg', 'lefevre', 'bound'):
    res['volcanic'][mode] = volcanic(mode, 0.01, 1.0)
    res['volcanic'][mode + '_10km3'] = volcanic(mode, 0.01, 10.0)
# ---------- gas channel ----------
def dfG(name, T):
    rows = []
    for l in open(f'{JD}/{name}.txt').read().splitlines()[2:]:
        p = l.split('\t')
        try: rows.append((float(p[0]), float(p[6])))
        except (ValueError, IndexError): pass
    r = np.array(rows); return np.interp(T, r[:, 0], r[:, 1]) * 1e3
T, P = 740.0, 92.0; xHCl, xH2O = 0.5e-6, 30e-6; R = 8.314
sp = {'Fe2O3': 'Fe-030', 'Fe3O4': 'Fe-032', 'HCl': 'Cl-026', 'H2O': 'H-064', 'FeCl3': 'Cl-137', 'Fe2Cl6': 'Cl-186',
      'FeCl2': 'Cl-084'}
G = {k: dfG(v, T) for k, v in sp.items()}
pH, pW = xHCl * P, xH2O * P
gas = {}
# Fe2O3 + 6 HCl = 2 FeCl3 + 3 H2O
K = np.exp(-(2 * G['FeCl3'] + 3 * G['H2O'] - G['Fe2O3'] - 6 * G['HCl']) / (R * T)); p = np.sqrt(K * pH ** 6 / pW ** 3)
gas['FeCl3'] = dict(K=float(K), p_bar=float(p), x=float(p / P), Fe_per_molecule=1)
K = np.exp(-(G['Fe2Cl6'] + 3 * G['H2O'] - G['Fe2O3'] - 6 * G['HCl']) / (R * T)); p = K * pH ** 6 / pW ** 3
gas['Fe2Cl6'] = dict(K=float(K), p_bar=float(p), x=float(p / P), Fe_per_molecule=2)
# Fe3O4 + 8 HCl = FeCl2 ... ferrous route: Fe3O4 + 2 HCl = FeCl2 + Fe2O3 + H2O  (magnetite-hematite buffered)
K = np.exp(-(G['FeCl2'] + G['Fe2O3'] + G['H2O'] - G['Fe3O4'] - 2 * G['HCl']) / (R * T)); p = K * pH ** 2 / pW
gas['FeCl2 (Fe3O4 + 2HCl = FeCl2 + Fe2O3 + H2O)'] = dict(K=float(K), p_bar=float(p), x=float(p / P), Fe_per_molecule=1)
n0, Kz, H = 9.5e20, 1e4, 15e5
for k, v in gas.items():
    v['Fe_flux_per_cm2_s'] = v['x'] * v['Fe_per_molecule'] * n0 * Kz / H
    v['column_tau_1yr'] = v['Fe_flux_per_cm2_s'] * YR
    v['x_needed_for_3e16_tau_1yr'] = 3e16 / YR / (n0 * Kz / H) / v['Fe_per_molecule']
res['gas'] = gas
def verdict(p): return 'able' if p > 0.5 else 'marginal' if p > 0.05 else 'unable'
print(f"meteoric: P_time {res['meteoric']['P_time']:.3g}  P_persist {res['meteoric']['P_persist']:.3g} -> {verdict(res['meteoric']['P_persist'])};"
      f" flux {res['meteoric']['flux_per_cm2_s']:.2e} Fe/cm2/s; column at tau 1 yr {F0:.2e}; tau needed for 3e16: {res['meteoric']['tau_needed_for_3e16_yr']:.0f} yr")
for k, v in res['volcanic'].items():
    print(f"volcanic {k:16s}: P_time {v['P_time']:.3g}  P_persist {v['P_persist']:.3g} -> {verdict(v['P_persist'])};"
          f" median mean flux {v['mean_flux_median_per_cm2_yr']:.2e}/cm2/yr (p95 {v['mean_flux_p95_per_cm2_yr']:.2e}); tau needed {v['tau_needed_for_3e16_yr_median']:.3g} yr")
for k, v in gas.items():
    print(f"gas {k:44s}: K {v['K']:.2e}  x {v['x']:.2e}  Fe flux {v['Fe_flux_per_cm2_s']:.2e}/cm2/s  column(tau 1 yr) {v['column_tau_1yr']:.2e}; x needed {v['x_needed_for_3e16_tau_1yr']:.1e}")
res['verdicts'] = {'meteoric': verdict(res['meteoric']['P_persist']), **{f'volcanic_{k}': verdict(v['P_persist']) for k, v in res['volcanic'].items()}}
json.dump(res, open(OUT, 'w'), indent=1)
