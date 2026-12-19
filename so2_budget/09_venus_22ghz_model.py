"""Amendment 16E forward model: Venus disk-averaged brightness at VLA K band (18 to 26.5 GHz).
Signature of deep H2O (22.235 GHz line plus continuum) against CO2/N2 CIA and SO2. Usage:
python3 -I 09_venus_22ghz_model.py <dir with JPL c018003.cat and c064002.cat> <out json>"""
import sys, json, numpy as np
cat_dir, out = sys.argv[1], sys.argv[2]
c2, kB = 1.4388, 1.380649e-23
# atmosphere: simple VIRA-like profile
z = np.arange(0, 100.01, 0.25)
T = np.where(z <= 48, 735 - 7.95 * z, np.where(z <= 60, 353.4 - (353.4 - 263) / 12 * (z - 48),
             np.maximum(263 - (263 - 190) / 30 * (z - 60), 170)))
g, M, R = 8.87, 0.04345, 8.314
P = np.empty_like(z); P[0] = 92.1
for i in range(1, len(z)):
    H = R * 0.5 * (T[i] + T[i - 1]) / (M * g) / 1000
    P[i] = P[i - 1] * np.exp(-0.25 / H)                     # bar
Patm = P / 1.01325
n = P * 1e5 / (kB * T) * 1e-6                               # cm-3
nu = np.linspace(18.0, 26.5, 69)                            # GHz
nucm = nu / 29.9792458

def read_cat(f, fmax_mhz):
    L = []
    for l in open(f):
        try:
            fr, I, El = float(l[0:13]), float(l[21:29]), float(l[31:41])
        except ValueError:
            continue
        if fr < fmax_mhz: L.append((fr, I, El))
    a = np.array(L); return a[:, 0] / 29979.2458, 10 ** a[:, 1] / 2.99792458e18, a[:, 2]

def lines_alpha(f, q, gamma300, ngam, fmax_mhz=3.0e6, chunk=2000):
    """absorption (cm-1) on (z, nu) grid; VVW shape; JPL intensities at 300 K"""
    nu0, S300, El = read_cat(f, fmax_mhz)
    a = np.zeros((len(z), len(nu)))
    for s in range(0, len(nu0), chunk):
        v0, S0, E = nu0[s:s + chunk], S300[s:s + chunk], El[s:s + chunk]
        Tz = T[:, None]
        S = S0 * (300 / Tz) ** 1.5 * np.exp(-c2 * E * (1 / Tz - 1 / 300)) * \
            (1 - np.exp(-c2 * v0 / Tz)) / (1 - np.exp(-c2 * v0 / 300))
        gam = (gamma300 * Patm[:, None] * (300 / Tz) ** ngam)[:, :, None]
        v = nucm[None, None, :]; vv0 = v0[None, :, None]
        F = (v / vv0) ** 2 / np.pi * (gam / ((v - vv0) ** 2 + gam ** 2) + gam / ((v + vv0) ** 2 + gam ** 2))
        a += np.einsum('zl,zlv->zv', S, F)
    return a * (n * q)[:, None]

dB2np = 1 / 8.686
def cia(qn2=0.035):
    qc = 1 - qn2
    a = 1.15e8 * nu[None, :] ** 2 * Patm[:, None] ** 2 * T[:, None] ** -5 * (qc ** 2 + 0.25 * qc * qn2 + 0.0054 * qn2 ** 2)
    return a * dB2np / 1e5                                  # dB/km -> cm-1
def h2o_cont(q, kf):
    e = P * 100 * q; p = P * 100 * (1 - q); th = 300 / T      # kPa
    Npp = nu[None, :] * ((1.40e-6 * kf * p + 5.41e-5 * e * th ** 4.5) * e * th ** 3)[:, None]
    return 0.1820 * nu[None, :] * Npp * dB2np / 1e5

A_cia = cia()
A_w1 = lines_alpha(f"{cat_dir}/c018003.cat", 1.0, 0.17, 0.7)   # per unit mixing ratio
A_s1 = lines_alpha(f"{cat_dir}/c064002.cat", 1.0, 0.25, 0.85)
dz = 0.25e5
mu = np.linspace(0.02, 1, 50); wmu = np.gradient(mu)
def tb(alpha, eps=0.85):
    dtau = alpha * dz                                       # layer optical depth (z, nu)
    tau_above = np.cumsum(dtau[::-1], axis=0)[::-1] - dtau  # from top to layer top
    out = np.zeros(len(nu))
    for m, w in zip(mu, wmu):
        trans = np.exp(-tau_above / m)
        em = (T[:, None] * (1 - np.exp(-dtau / m)) * trans).sum(0)
        tot = np.exp(-(dtau.sum(0)) / m)
        out += 2 * m * w * (em + eps * T[0] * tot)
    return out

def total(h2o, so2, kf=1.0, ciaf=1.0):
    return ciaf * A_cia + h2o * A_w1 + h2o_cont(h2o, kf) + so2 * A_s1

res = {}
base = tb(total(0, 150e-6))
res['Tb_base_H2O0_SO2_150'] = dict(nu=nu[::8].round(2).tolist(), Tb=base[::8].round(2).tolist())
def sig(d):
    c = np.polyfit(nu, d, 2); r = d - np.polyval(c, nu)
    return dict(abs_mean_K=round(float(d.mean()), 3), abs_frac=round(float(d.mean() / base.mean()), 5),
                quad_resid_max_K=round(float(np.abs(r).max()), 4), quad_resid_frac=round(float(np.abs(r).max() / base.mean()), 6))
for h, kf in ((30e-6, 1), (30e-6, 3), (60e-6, 3)):
    res[f'H2O_{int(h*1e6)}ppm_kf{kf}'] = sig(tb(total(h, 150e-6, kf)) - base)
res['H2O_30ppm_line_only'] = sig(tb(total(0, 150e-6) + 30e-6 * A_w1) - base)
res['SO2_150_vs_0'] = sig(base - tb(total(0, 0)))
res['CIA_plus10pct'] = sig(tb(total(0, 150e-6, ciaf=1.1)) - base)
# opacity share at the level where the weighting peaks (unit optical depth at nadir)
tau = np.cumsum((total(30e-6, 150e-6) * dz)[::-1], axis=0)[::-1]
iv = np.argmin(abs(nu - 22.235)); k1 = np.argmin(abs(tau[:, iv] - 1))
for nm, a in (('cia', A_cia), ('h2o_line', 30e-6 * A_w1), ('h2o_cont_kf3', h2o_cont(30e-6, 3)), ('so2', 150e-6 * A_s1)):
    res.setdefault('opacity_at_tau1_22GHz', {})[nm] = float(a[k1, iv] * 1e5)
res['tau1_level'] = dict(z_km=float(z[k1]), P_bar=round(float(P[k1]), 2), T_K=round(float(T[k1]), 1))
lim = dict(abs=0.09, spec=0.015)
passes = any(v['abs_frac'] >= lim['abs'] or v['quad_resid_frac'] >= lim['spec'] for k, v in res.items() if k.startswith('H2O_30ppm'))
res['verdict'] = 'testable' if passes else 'not testable by design'
json.dump(res, open(out, 'w'), indent=1)
print(json.dumps(res, indent=1))
