"""Post hoc 1D steady-state model: SO2 removed in the cloud droplets by O2 (SO2 + 1/2 O2 + H2O -> H2SO4), with O2 made
photochemically above the clouds and mixed down slowly. Not pre-registered: it illustrates the one mechanism the
Amendment 10A budget left standing. Optimistic by construction: every O2 molecule ends up oxidizing SO2 (zero O2 flux at
the bottom), and the droplet reaction is given whatever rate constant best fits the data.

Unknowns X (SO2 vmr), Y (O2 vmr) and their upward fluxes F = -K n dX/dz, 40 to 80 km.
  dF_X/dz = -k c(z) n X Y          (droplet oxidation; c = cloud liquid shape, 1 at 48 to 70 km)
  dF_Y/dz = P_O2(z) - 0.5 k c n X Y
BCs: X(40) = 130 ppm; F_Y(40) = 0; F_X(80) = upward SO2 flux lost to cloud-top photochemistry (7e11, H2SO4 production);
F_Y(80) = 0. P_O2: Gaussian at 72 km, sigma 6 km, column 5.8e12 cm-2 s-1 (Krasnopolsky 2012, total above 47 km).
K: 1e4 below 47 km, K_cloud at 50 to 60 km, 4e4 above 64 km, smooth (log) transitions. K_cloud scanned 1e2 to 1e6.
Observations (research_notes/so2_depletion.md): Vega 2 65 ppm at 52 km, Venera 14 10 ppm at 57 km, Venera 15 0.3 to 0.5 ppm
at 62 km, cloud top 0.02 to 0.4 ppm near 70 km; O2 above the clouds under 3 ppm.
Usage: python3 -I 02_slow_mixing_model.py out.json fig.png"""
import sys, json
import numpy as np
from scipy.integrate import solve_bvp
from scipy.optimize import minimize_scalar
zt = np.array([40, 45, 50, 55, 60, 65, 70, 75, 80.]); Tt = np.array([417, 385, 350, 302, 263, 243, 230, 215, 197.])
pt = np.array([3.5, 1.98, 1.07, 0.53, 0.236, 0.098, 0.037, 0.0139, 0.0047]) * 1e5  # Pa, VIRA order of magnitude
def n_of(z): return np.exp(np.interp(z, zt, np.log(pt))) / (1.380649e-23 * np.interp(z, zt, Tt)) * 1e-6
def sig(z, a, w=1.0): return 1 / (1 + np.exp(-(z - a) / w))
def K_of(z, Kc): return np.exp(np.log(1e4) + (np.log(Kc) - np.log(1e4)) * sig(z, 48.5) + (np.log(4e4) - np.log(Kc)) * sig(z, 62))
def c_of(z): return sig(z, 48, 0.7) * (1 - sig(z, 70, 1.0))
PO2col, Ftop, X0 = 5.8e12, 7e11, 130e-6
def P_of(z): return PO2col * np.exp(-0.5 * ((z - 72) / 6) ** 2) / (6e5 * np.sqrt(2 * np.pi))
S = 1e12  # flux scale
from scipy.linalg import solve_banded
zc = np.arange(40.1, 80, 0.2); dz = 0.2e5; zf = np.arange(40.0, 80.01, 0.2)  # cell centres, faces (km); dz in cm
nc = n_of(zc); nf = n_of(zf)
def solve(Kc, k, steps=4000):
    """Pseudo-time march to steady state, implicit diffusion, linearized implicit chemistry. Returns object with .sol(z)."""
    Kf = K_of(zf, Kc); D = Kf * nf / dz  # face conductance (cm^-2 s^-1 per unit vmr per cm) x dz
    cc = c_of(zc); P = P_of(zc); N = zc.size
    X = 130e-6 * np.exp(-np.clip(zc - 48, 0, None) / 3) + 1e-9; Y = np.full(N, 1e-6)
    tau = dz * dz / (Kc + 1e2) * 0.5
    for it in range(steps):
        dt = min(1e11, tau * 1.05 ** min(it, 400))
        for which in (0, 1):
            V = X if which == 0 else Y
            L = k * cc * (Y if which == 0 else 0.5 * X)          # first-order loss rate (s^-1)
            src = np.zeros(N) if which == 0 else P / nc
            ab = np.zeros((3, N)); rhs = V + dt * src
            lo, hi = D[:-1] / (nc * dz), D[1:] / (nc * dz)
            ab[1] = 1 + dt * (lo + hi + L); ab[0, 1:] = -dt * hi[:-1]; ab[2, :-1] = -dt * lo[1:]
            if which == 0:  # bottom Dirichlet X0 via ghost face, top flux Ftop out
                rhs[0] += dt * lo[0] * X0; rhs[-1] -= dt * Ftop / (nc[-1] * dz)
            else:           # zero flux both ends for O2
                ab[1, 0] -= dt * lo[0]; ab[1, -1] -= dt * hi[-1]
            if which == 1: pass
            else: ab[1, -1] -= dt * hi[-1]
            Vn = np.clip(solve_banded((1, 1), ab, rhs), 1e-15, None)
            if which == 0: X = Vn
            else: Y = Vn
    class W: pass
    w = W(); w.status = 0
    F = -D[1:-1] * np.diff(X)  # interior face fluxes
    w.sol = lambda z: np.array([np.interp(z, zc, X) * 1e6, np.interp(z, zf[1:-1], F), np.interp(z, zc, Y) * 1e6, 0 * np.asarray(z)])
    return w

obs = [(52, 65), (57, 10), (62, 0.4), (70, 0.15)]
def misfit(r): return float(np.sqrt(np.mean([(np.log10(max(r.sol(z)[0], 1e-6)) - np.log10(v)) ** 2 for z, v in obs])))
res = {}; zz = np.linspace(40, 80, 161); keep = {}
for Kc in (1e2, 1e3, 3e3, 1e4, 3e4, 1e5, 1e6):
    best = None
    for lk in np.arange(-6, 2.01, 0.5):
        r = solve(Kc, 10 ** lk)
        if r.status == 0:
            m = misfit(r)
            if best is None or m < best[0]: best = (m, lk)
    if best is None: res[Kc] = dict(converged=False); continue
    o = minimize_scalar(lambda lk: misfit(solve(Kc, 10 ** lk)),
                        bounds=(best[1] - 0.5, best[1] + 0.5), method='bounded', options=dict(xatol=0.02))
    r = solve(Kc, 10 ** o.x); u = r.sol(zz)
    n65 = n_of(zz[zz >= 65]); colO2 = float(np.trapezoid(u[2][zz >= 65] * 1e-6 * n65, zz[zz >= 65] * 1e5))
    FX47 = float(r.sol(47)[1])
    res[Kc] = dict(converged=True, log10k=float(o.x), misfit_dex=misfit(r), so2_ppm={str(z): float(r.sol(z)[0]) for z, _ in obs},
                   so2_flux_47km=FX47, o2_ppm_70=float(r.sol(70)[2]), o2_ppm_55=float(r.sol(55)[2]), o2_col_above65=colO2,
                   o2_ok=bool(r.sol(70)[2] < 3 and colO2 < 8e17))
    keep[Kc] = u
    print('Kcloud %.0e  k 10^%.2f  misfit %.2f dex  SO2 52/57/62/70: %s ppm  flux47 %.2e  O2 55/70 %.2f/%.2f ppm  O2col>65 %.1e  %s' % (
        Kc, o.x, res[Kc]['misfit_dex'], ' '.join('%.3g' % v for v in res[Kc]['so2_ppm'].values()), FX47,
        res[Kc]['o2_ppm_55'], res[Kc]['o2_ppm_70'], colO2, 'O2 within limits' if res[Kc]['o2_ok'] else 'O2 exceeds limits'))
json.dump(dict(setup=__doc__.split('Usage')[0], obs=obs, results={str(k): v for k, v in res.items()}), open(sys.argv[1], 'w'), indent=1)
np.savez(sys.argv[1].replace('.json', '_profiles.npz'), z=zz, **{('K%.0e' % k): v for k, v in keep.items()})
