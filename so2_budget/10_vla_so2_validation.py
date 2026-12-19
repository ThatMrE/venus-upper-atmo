"""Amendment 16F / 16F-1 validation: retrieve deep SO2 from the published Perley and Butler VLA disk Tb points
(as compiled in Dahal et al. 2023, Table 2), with the registered nuisance grid. Usage:
python3 -I 10_vla_so2_validation.py <dir with JPL c018003.cat and c064002.cat> <out json>"""
import sys, json, itertools, numpy as np
cat_dir, out = sys.argv[1], sys.argv[2]
c2, kB = 1.4388, 1.380649e-23
lam_mm = np.array([11.6, 13.4, 17.1, 20.0]); Tb_obs = np.array([477, 496, 528, 554.]); err = np.array([5.5, 5.8, 5.8, 4.7])
nu = 299.792458 / lam_mm; nucm = nu / 29.9792458
z = np.arange(0, 100.01, 0.25); dz = 0.25e5
g, M, R = 8.87, 0.04345, 8.314

def atmos(dT):
    T = np.where(z <= 48, 735 - 7.95 * z, np.where(z <= 60, 353.4 - (353.4 - 263) / 12 * (z - 48),
                 np.maximum(263 - (263 - 190) / 30 * (z - 60), 170))) + dT * (z <= 60)
    P = np.empty_like(z); P[0] = 92.1
    for i in range(1, len(z)):
        P[i] = P[i - 1] * np.exp(-0.25 / (R * 0.5 * (T[i] + T[i - 1]) / (M * g) / 1000))
    return T, P

def read_cat(f, fmax_mhz=3.0e6):
    L = []
    for l in open(f):
        try: L.append((float(l[0:13]), float(l[21:29]), float(l[31:41])))
        except ValueError: continue
    a = np.array([r for r in L if r[0] < fmax_mhz])
    return a[:, 0] / 29979.2458, 10 ** a[:, 1] / 2.99792458e18, a[:, 2]
SO2CAT = read_cat(f"{cat_dir}/c064002.cat")

def so2_alpha(T, P, gamma300, ngam=0.85, chunk=4000):
    nu0, S300, El = SO2CAT; Patm = P / 1.01325; n = P * 1e5 / (kB * T) * 1e-6
    a = np.zeros((len(z), len(nu)))
    for s in range(0, len(nu0), chunk):
        v0, S0, E = nu0[s:s + chunk], S300[s:s + chunk], El[s:s + chunk]; Tz = T[:, None]
        S = S0 * (300 / Tz) ** 1.5 * np.exp(-c2 * E * (1 / Tz - 1 / 300)) * \
            (1 - np.exp(-c2 * v0 / Tz)) / (1 - np.exp(-c2 * v0 / 300))
        gam = (gamma300 * Patm[:, None] * (300 / Tz) ** ngam)[:, :, None]
        v = nucm[None, None, :]; vv0 = v0[None, :, None]
        F = (v / vv0) ** 2 / np.pi * (gam / ((v - vv0) ** 2 + gam ** 2) + gam / ((v + vv0) ** 2 + gam ** 2))
        a += np.einsum('zl,zlv->zv', S, F)
    return a * n[:, None]                                    # per unit mixing ratio, cm-1

def cia(T, P, qn2=0.035):
    qc = 1 - qn2; Patm = P / 1.01325
    return 1.15e8 * nu[None, :] ** 2 * Patm[:, None] ** 2 * T[:, None] ** -5 * \
        (qc ** 2 + 0.25 * qc * qn2 + 0.0054 * qn2 ** 2) / 8.686 / 1e5

mu = np.linspace(0.02, 1, 50); wmu = np.gradient(mu)
def tb(alpha, T, eps):
    dtau = alpha * dz; tau_above = np.cumsum(dtau[::-1], axis=0)[::-1] - dtau
    o = np.zeros(len(nu))
    for m, w in zip(mu, wmu):
        o += 2 * m * w * ((T[:, None] * (1 - np.exp(-dtau / m)) * np.exp(-tau_above / m)).sum(0)
                          + eps * T[0] * np.exp(-dtau.sum(0) / m))
    return o

so2_grid = np.arange(0, 301, 5) * 1e-6
slab = ((z >= 40) & (z < 48)).astype(float); slab /= slab.sum() * dz   # unit column optical depth
def fit(dT, ciaf, bro, tau22, eps):
    T, P = atmos(dT); A_s = so2_alpha(T, P, 0.25 * bro); A_c = ciaf * cia(T, P)
    A_h = tau22 * (nu / 22.0) ** 2 * slab[:, None]
    chi = []
    for q in so2_grid:
        m = tb(A_c + A_h + q * A_s, T, eps)
        # analytic minimum over common flux scale s with prior N(1, 0.03)
        w = 1 / err ** 2; sp = 0.03
        s = (np.sum(w * Tb_obs * m) + 1 / sp ** 2) / (np.sum(w * m * m) + 1 / sp ** 2)
        chi.append(float(np.sum(w * (Tb_obs - s * m) ** 2) + ((s - 1) / sp) ** 2))
    chi = np.array(chi); i = int(chi.argmin()); ok = so2_grid[chi <= chi[i] + 1]
    return dict(best_ppm=round(so2_grid[i] * 1e6, 1), lo_ppm=round(ok.min() * 1e6, 1), hi_ppm=round(ok.max() * 1e6, 1),
                chi2=round(chi[i], 2), chi2_dof=round(chi[i] / 3, 2))

res = dict(data=dict(lam_mm=lam_mm.tolist(), nu_GHz=nu.round(3).tolist(), Tb=Tb_obs.tolist(), err=err.tolist()), grid=[])
for dT in (0, 4, 8):
    for ciaf, bro, tau22, eps in itertools.product((0.9, 1.0, 1.1), (0.7, 1.0, 1.3), (0, 0.015, 0.03), (0.8, 0.9)):
        r = fit(dT, ciaf, bro, tau22, eps); r.update(dT=dT, ciaf=ciaf, bro=bro, tau22=tau22, eps=eps); res['grid'].append(r)
    print('done dT', dT, flush=True)
def summ(rows):
    return dict(n=len(rows), best_min=min(r['best_ppm'] for r in rows), best_max=max(r['best_ppm'] for r in rows),
                envelope_lo=min(r['lo_ppm'] for r in rows), envelope_hi=max(r['hi_ppm'] for r in rows),
                chi2_dof_min=min(r['chi2_dof'] for r in rows), chi2_dof_median=float(np.median([r['chi2_dof'] for r in rows])))
reg = [r for r in res['grid'] if r['dT'] == 0]
nom = [r for r in reg if r['ciaf'] == 1 and r['bro'] == 1 and r['tau22'] == 0.015 and r['eps'] == 0.85] or \
      [r for r in reg if r['ciaf'] == 1 and r['bro'] == 1 and r['tau22'] == 0.015]
res['nominal'] = nom; res['registered_envelope'] = summ(reg)
res['posthoc_dT4'] = summ([r for r in res['grid'] if r['dT'] == 4]); res['posthoc_dT8'] = summ([r for r in res['grid'] if r['dT'] == 8])
E = res['registered_envelope']
overlap = E['envelope_lo'] <= 105 and E['envelope_hi'] >= 35
fitok = min(r['chi2_dof'] for r in reg if 35 <= r['best_ppm'] <= 105) < 3 if any(35 <= r['best_ppm'] <= 105 for r in reg) else E['chi2_dof_min'] < 3
res['validation'] = dict(overlap_35_105=bool(overlap), chi2_ok=bool(fitok), verdict='PASS' if overlap and fitok else 'FAIL')
json.dump(res, open(out, 'w'), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != 'grid'}, indent=1))
