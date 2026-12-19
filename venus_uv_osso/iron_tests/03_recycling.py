"""Amendment 5, step 3 (H1): 1D steady-state settling-diffusion model of iron-bearing particles, 0 to 70 km.
Constant downward Fe flux F enters at 70 km; in the cloud (48 to 70 km) Fe rides in droplets, below 48 km in dry
residues. Flux balance: K n_a dq/dz + w n_a q = F (q = Fe per air molecule). Surface: perfect sink (q = 0) or
settling only (no diffusive flux into the ground); a deposition velocity of 0.01 to 0.1 cm/s is added as a deviation.
tau_eff = in-cloud Fe column / F. Also: altitude below which Fe2(SO4)3 is unstable (JANAF).
Usage: python3 -I 03_recycling.py janaf_dir out.json"""
import sys, json, itertools
import numpy as np
JD, OUT = sys.argv[1], sys.argv[2]
kB = 1.380649e-23; YR = 3.156e7
VIRA = np.array([[0, 735.3, 92.10], [5, 697, 66.65], [10, 658, 47.39], [15, 621, 33.04], [20, 579.7, 22.52],
                 [25, 539.2, 14.93], [30, 496.9, 9.851], [35, 453.7, 5.917], [40, 417.6, 3.501], [45, 377.0, 1.979],
                 [50, 350.5, 1.066], [55, 302.3, 0.5314], [60, 262.8, 0.2357], [65, 243.2, 0.09765], [70, 229.8, 0.03690]])
z = np.linspace(0, 70e3, 7001)   # m
T = np.interp(z / 1e3, VIRA[:, 0], VIRA[:, 1]); p = np.exp(np.interp(z / 1e3, VIRA[:, 0], np.log(VIRA[:, 2]))) * 1e5
na = p / (kB * T) * 1e-6          # air molecules per cm3
mu = 1.5e-5 * (T / 300.0) ** 0.9  # CO2 viscosity, Pa s
mfp = mu / p * np.sqrt(np.pi * kB * T / (2 * 44 * 1.6605e-27))
def wset(r, rho):                 # Stokes-Cunningham, cm/s
    Kn = mfp / r; Cc = 1 + Kn * (1.257 + 0.4 * np.exp(-1.1 / Kn))
    return 2 * r * r * rho * 8.87 / (9 * mu) * Cc * 100
cloud = z >= 48e3
def run(Kc, Kb, rdrop, rres, bc):
    w = np.where(cloud, wset(rdrop, 1800.0), wset(rres, 2500.0))
    K = np.where(cloud, Kc, Kb); F = 1.0
    if bc == 'sink': q0 = 0.0
    elif bc == 'settling': q0 = F / (w[0] * na[0])
    else: q0 = F / ((w[0] + bc) * na[0])            # deposition velocity bc (cm/s) at the ground
    # integrate dq/dz = (F - w na q)/(K na) upward; stiff for large w -> implicit Euler
    q = np.empty_like(z); q[0] = q0; dz = (z[1] - z[0]) * 100
    for i in range(1, len(z)):
        a = K[i] * na[i] / dz; q[i] = (F + a * q[i - 1]) / (a + w[i] * na[i])
    n = q * na
    col_cloud = np.trapezoid(n[cloud], z[cloud] * 100); col_tot = np.trapezoid(n, z * 100)
    return col_cloud / F / YR, col_tot / F / YR
grid = []
for Kc, Kb, rd, rr, bc in itertools.product((1e3, 1e4, 1e5), (1e3, 1e4, 1e5), (1e-6, 3.5e-6), (1e-7, 3e-7, 1e-6),
                                           ('sink', 'settling', 0.01, 0.1)):
    tc, tt = run(Kc, Kb, rd, rr, bc)
    grid.append(dict(Kc=Kc, Kb=Kb, r_drop_um=rd * 1e6, r_res_um=rr * 1e6, surface=bc, tau_eff_cloud_yr=tc, tau_total_yr=tt))
need = 3e16 / 3.4e6 / YR
pre = [g for g in grid if g['surface'] in ('sink', 'settling')]
tmax = max(g['tau_eff_cloud_yr'] for g in pre); tmin = min(g['tau_eff_cloud_yr'] for g in pre)
verdict = 'alive' if tmax >= need else ('dead' if tmax < need / 10 else 'marginal')
print('needed tau_eff %.0f yr; pre-registered grid: tau_eff from %.3g to %.3g yr -> H1 %s' % (need, tmin, tmax, verdict))
for bc in ('sink', 'settling', 0.01, 0.1):
    v = [g['tau_eff_cloud_yr'] for g in grid if g['surface'] == bc]
    print('  surface %-9s: tau_eff %.3g to %.3g yr (median %.3g)' % (bc, min(v), max(v), np.median(v)))
best = max(pre, key=lambda g: g['tau_eff_cloud_yr']); print('  best point:', best)
# droplet-only in-cloud residence (no recycling): w_drop only
for rd in (1e-6, 3.5e-6):
    print('  droplet fall time through 48-70 km, r %.1f um: %.2f yr' % (rd * 1e6, np.trapezoid(1 / wset(rd, 1800.0)[cloud], z[cloud] * 100) / YR))
# ---- Fe2(SO4)3 stability: Fe2(SO4)3 = Fe2O3 + 3 SO3 ----
def dfG(name, TT):
    rows = []
    for l in open(f'{JD}/{name}.txt').read().splitlines()[2:]:
        s = l.split('\t')
        try: rows.append((float(s[0]), float(s[6])))
        except (ValueError, IndexError): pass
    r = np.array(rows); return np.interp(TT, r[:, 0], r[:, 1]) * 1e3
Tg = np.linspace(300, 800, 501)
dG = dfG('Fe-030', Tg) + 3 * dfG('O-058', Tg) - dfG('Fe-031', Tg)
lnK = -dG / (8.314 * Tg)
dec = {}
for x in (1e-6, 1e-5):
    pSO3 = x * np.interp(Tg, T[::-1], p[::-1] / 1e5)  # bar at the altitude where T = Tg (troposphere monotonic)
    unstable = 3 * np.log(pSO3) < lnK
    Tdec = float(Tg[np.argmax(unstable)]) if unstable.any() else None
    zdec = float(np.interp(Tdec, T[::-1], z[::-1]) / 1e3) if Tdec else None
    dec[str(x)] = dict(T_K=Tdec, z_km=zdec)
    print('  Fe2(SO4)3 unstable below %s km (T %s K) for SO3 = %.0e' % (None if zdec is None else round(zdec, 1), Tdec, x))
json.dump(dict(grid=grid, needed_yr=need, verdict_preregistered=verdict, decomposition=dec), open(OUT, 'w'), indent=1)
