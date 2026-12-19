"""Amendment 19, cloud optics. 75 wt% H2SO4 droplets (Palmer and Williams 1975, HITRAN aerosol file
palmer_williams_h2so4.dat, 75% column), log-normal modes with the Pollack et al. 1993 number-median radii and
widths: mode 1 0.30 um / 1.56, mode 2 1.0 / 1.29, mode 2' 1.4 / 1.23, mode 3 3.65 / 1.28.
Vertical number densities: Knollenberg and Hunten 1980 (JGR 85, 8039), Table 4, LCPS data (the probe data on
which the Pollack et al. nominal profiles are based; the Pollack/Haus tables could not be retrieved). Mode 1 from
the N1 column; the N2 column is mode 2 above 56.2 km (upper cloud) and mode 2' at and below it (middle and lower
cloud, Pollack's convention); mode 3 from the N3 column. Table rows are used piecewise constant on their ranges.
The three middle-cloud rows with misprinted ranges are spread evenly over 52.80-51.10 km, and the unlabelled
extra row after 50.60-50.10 km is not used. Above 66.1 km (top of the LCPS data) modes 1 and 2 decay with a 3.5 km
scale height (assumption). Below 31 km: no particles.
Usage: python3 -I cloud_optics.py <palmer_williams_h2so4.dat> <out.npz>"""
import sys, numpy as np
import miepython

pwf, out = sys.argv[1:3]
L = open(pwf).read().splitlines()
def block(start):
    rows = []
    for s in L[start:]:
        p = s.split()
        if len(p) == 8:
            try: rows.append([float(v) for v in p])
            except ValueError:
                if rows: break
        elif rows: break
    return np.array(rows)
i_re = next(i for i, s in enumerate(L) if s.strip().startswith('Real indices'))
i_im = next(i for i, s in enumerate(L) if s.strip().startswith('Imaginary indices'))
re = block(i_re + 1); im = block(i_im + 1)
nu_pw = re[:, 0]; n75 = re[:, 5]; k75 = np.interp(nu_pw, im[:, 0], im[:, 5])
NUC = np.arange(3950, 4476, 25.0)
n_c = np.interp(NUC, nu_pw, n75); k_c = np.interp(NUC, nu_pw, k75)
MODES = {'m1': (0.30, 1.56), 'm2': (1.0, 1.29), 'm2p': (1.4, 1.23), 'm3': (3.65, 1.28)}
def mode_xs(rg, sg, nu, n, k):
    """per-particle extinction, scattering cross sections (cm2) and g, log-normal number distribution"""
    lr = np.linspace(np.log(rg) - 4 * np.log(sg), np.log(rg) + 4 * np.log(sg), 400); r = np.exp(lr)
    wgt = np.exp(-0.5 * ((lr - np.log(rg)) / np.log(sg)) ** 2); wgt /= wgt.sum()
    lam = 1e4 / nu                                  # um
    qe, qs, qb, g = miepython.efficiencies(complex(n, -k), 2 * r, lam)
    A = np.pi * (r * 1e-4) ** 2
    se = (wgt * qe * A).sum(); ss = (wgt * qs * A).sum(); gg = (wgt * qs * A * g).sum() / ss
    return se, ss, gg
XS = {}
for m, (rg, sg) in MODES.items():
    XS[m] = np.array([mode_xs(rg, sg, v, a, b) for v, a, b in zip(NUC, n_c, k_c)])   # (Nc, 3)
    print(m, 'at 4300 cm-1: sigma_ext %.3e cm2  w %.5f  g %.3f' % (np.interp(4300, NUC, XS[m][:, 0]),
          np.interp(4300, NUC, XS[m][:, 1] / XS[m][:, 0]), np.interp(4300, NUC, XS[m][:, 2])))
# Knollenberg and Hunten 1980 Table 4: (top, bottom, N1, N2, N3) cm-3, None where not given
KH = [(66.10, 65.20, 181, 9, 0), (65.20, 63.80, 211, 22, 0), (63.80, 62.50, 336, 41, 0), (62.50, 61.25, 521, 53, 0),
      (61.25, 60.20, 544, 64, 0), (60.20, 59.00, 608, 71, 0), (59.00, 58.15, 348, 63, 0), (58.15, 57.10, 197, 58, 0),
      (57.10, 56.20, 54, 29, 0), (56.20, 55.40, 69, 30, 17), (55.40, 54.80, 69, 31, 30), (54.80, 54.30, 69, 30, 37),
      (54.30, 53.90, 86, 32, 32), (53.90, 53.25, 72, 38, 50), (53.25, 52.80, 99, 37, 38),
      (52.80, 52.233, 112, 44, 35), (52.233, 51.667, 122, 54, 48), (51.667, 51.10, 110, 56, 40),
      (51.10, 50.60, 121, 52, 39), (50.60, 50.10, 93, 46, 14), (50.10, 49.70, 144, 0, 0),
      (49.70, 49.25, 528, 57, 126), (49.25, 48.75, 563, 71, 177), (48.75, 48.30, 404, 75, 72), (48.30, 47.75, 233, 59, 33),
      (47.75, 47.50, 474, 111, 0), (47.50, 46.45, 128, 0, 0), (46.45, 46.30, 179, 34, 0), (46.30, 43.25, 218, 0, 0),
      (43.25, 38.70, 41, 0, 0), (38.70, 31.00, 46, 0, 0)]
zf = np.arange(0, 70.001, 0.01); N = {m: np.zeros_like(zf) for m in MODES}
for top, bot, n1, n2, n3 in KH:
    s = (zf >= bot) & (zf < top)
    N['m1'][s] = n1; N['m3'][s] = n3
    if bot >= 56.2 - 1e-9: N['m2'][s] = n2
    else: N['m2p'][s] = n2
up = zf >= 66.10
N['m1'][up] = 181 * np.exp(-(zf[up] - 66.10) / 3.5); N['m2'][up] = 9 * np.exp(-(zf[up] - 66.10) / 3.5)
zb = np.arange(0, 70.001, 2.0); col = {}
for m in MODES:
    col[m] = np.array([np.trapezoid(np.where((zf >= a) & (zf <= b), N[m], 0), zf) * 1e5 for a, b in zip(zb[:-1], zb[1:])])
tau_ext = sum(col[m][:, None] * XS[m][None, :, 0] for m in MODES)
i43 = np.argmin(abs(NUC - 4300))
print('layer cloud tau_ext at 4300 cm-1:', dict(zip(zb[:-1].astype(int).tolist(), np.round(tau_ext[:, i43], 3).tolist())))
print('total cloud tau_ext at 4300 cm-1 = %.2f' % tau_ext[:, i43].sum())
np.savez(out, nuc=NUC, n=n_c, k=k_c, zb=zb, modes=list(MODES), **{'xs_' + m: XS[m] for m in MODES}, **{'col_' + m: col[m] for m in MODES})
