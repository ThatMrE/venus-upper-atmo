# usage: python3 -I 19_so2_fit.py STACK_NPZ
# Fit the in-cloud SO2 scale s using the anchored two-band differential at 51-57 km.
# Model (same anchoring as the data): d(h) = E(h) - mean(E over 57-64 km), E = CO2 + s * SO2(150 ppm profile) + vapor(10 ppm peak).
# Bins below 51 km are dominated by H2SO4 vapor and are fitted separately for the vapor peak.
import sys, numpy as np
sys.argv_ = sys.argv; sys.argv = ['x']
exec(open('/home/user/venus_express_occultation/18_expected.py').read().split("if __name__")[0])
import os
SYS = float(os.environ.get('SYS', 0))          # systematic floor (dB) added in quadrature per bin
sm = np.load(sys.argv_[1])['anchored'].copy()  # rows: lo, hi, d, sd, nseg, chi2
sm[:, 3] = np.sqrt(sm[:, 3] ** 2 + SYS ** 2); print('systematic floor %.2f dB per bin' % SYS)
def E(h, s, q): return limb(h, 'co2') + s * limb(h, 'so2') + limb(h, 'vap', q)
def model(lo, hi, s, q):
    hh = np.linspace(lo, hi, 7); top = np.mean([E(h, s, q) for h in np.linspace(57, 64, 8)])
    return np.mean([E(h, s, q) for h in hh]) - top
cl = [r for r in sm if r[0] >= 51 and r[1] <= 57]
print('in-cloud bins used:', [(int(r[0]), int(r[1]), round(r[2], 2), round(r[3], 2)) for r in cl])
S = np.linspace(-2, 3, 501); chi = np.array([sum(((r[2] - model(r[0], r[1], s, 10)) / r[3]) ** 2 for r in cl) for s in S])
b = S[np.argmin(chi)]; ok = S[chi <= chi.min() + 1]; ok2 = S[chi <= chi.min() + 4]
print('SO2 scale s (1 = 150 ppm below 50 km, 100 ppm at 57 km): best %.2f, 1-sigma %.2f..%.2f, 2-sigma upper %.2f, chi2min %.1f'
      % (b, ok.min(), ok.max(), ok2.max(), chi.min()))
for r in cl:
    print('  %d-%d km: observed %+.2f +- %.2f   model s=0 %+.2f   s=1 %+.2f   best %+.2f' % (r[0], r[1], r[2], r[3], model(r[0], r[1], 0, 10), model(r[0], r[1], 1, 10), model(r[0], r[1], b, 10)))
dp = [r for r in sm if r[1] <= 51]
Q = np.linspace(0, 40, 401); chq = np.array([sum(((r[2] - model(r[0], r[1], 1, q)) / r[3]) ** 2 for r in dp if r[0] >= 45) for q in Q])
okq = Q[chq <= chq.min() + 1]
print('H2SO4 vapor peak (straight-path, s=1), from 45-51 km bins: best %.1f ppm, 1-sigma %.1f..%.1f' % (Q[np.argmin(chq)], okq.min(), okq.max()))
for r in dp: print('  %d-%d km: observed %+.2f +- %.2f   model q=5 %+.2f  q=10 %+.2f  q=15 %+.2f' % (r[0], r[1], r[2], r[3], *[model(r[0], r[1], 1, q) for q in (5, 10, 15)]))
