# usage: python3 -I 21_sbi_retrieval.py STACK_NPZ OUTPREFIX
# Simulation-based inference (sbi 0.28, neural posterior estimation with a normalizing flow) on the stacked,
# anchored S/X differential (bins 45-64 km). Simulator = limb-path opacity model of 18_expected.py with:
#   s     SO2 scale (1 = 150 ppm sub-cloud, 100 ppm at 57 km)       prior U(0, 2)
#   q     H2SO4 vapor peak (ppm)                                      prior U(0, 40)
#   P     path stretch from ray bending, applied smoothly below 50 km prior U(1, 2.5)
#   dh    altitude-scale shift of the model mapping (km)             prior U(-2, 2)
# Noise per bin: measured statistical error plus 0.5 dB systematic. Then: posterior, coverage check on held-out
# simulations, and an out-of-distribution (anomaly) score of the real data against the posterior predictive.
import sys, numpy as np, torch
argv = sys.argv; sys.argv = ['x']
exec(open('/home/user/venus_express_occultation/18_expected.py').read().split("if __name__")[0])
from sbi.inference import NPE
from sbi.utils import BoxUniform
torch.manual_seed(0); np.random.seed(0)
sm = np.load(argv[1])['anchored']; sm = sm[sm[:, 0] >= 45]
lo, hi, xo, sd = sm[:, 0], sm[:, 1], sm[:, 2], np.sqrt(sm[:, 3] ** 2 + 0.5 ** 2)
# component tables on a fine grid (vapor per 1 ppm peak; all linear in their amplitudes)
hg = np.arange(42.5, 66.6, 0.25)
co2 = np.array([limb(h, 'co2') for h in hg]); so2t = np.array([float(np.atleast_1d(limb(h, 'so2'))[0]) for h in hg]); vp1 = np.array([limb(h, 'vap', 1.0) for h in hg])
def sim_mean(th):
    s, q, P, dh = th
    def E(h):
        f = 1 + (P - 1) * np.clip((50 - h) / 5, 0, 1)
        return f * np.interp(h + dh, hg, co2 + s * so2t + q * vp1)
    top = np.mean([E(h) for h in np.linspace(57, 64, 8)])
    return np.array([np.mean([E(h) for h in np.linspace(a, b, 7)]) - top for a, b in zip(lo, hi)])
prior = BoxUniform(low=torch.tensor([0., 0., 1., -2.]), high=torch.tensor([2., 40., 2.5, 2.]))
N = 20000; th = prior.sample((N,)); X = np.array([sim_mean(t.numpy()) for t in th]) + np.random.randn(N, len(xo)) * sd
inf = NPE(prior=prior); inf.append_simulations(th, torch.tensor(X, dtype=torch.float32)); est = inf.train(show_train_summary=False)
post = inf.build_posterior(est)
smp = post.sample((20000,), x=torch.tensor(xo, dtype=torch.float32), show_progress_bars=False).numpy()
names = ['SO2 scale s', 'H2SO4 vapor peak q (ppm)', 'path stretch P', 'altitude shift dh (km)']
print('observed bins:', ', '.join('%d-%d: %+.2f+-%.2f' % (a, b, x, e) for a, b, x, e in zip(lo, hi, xo, sd)))
for i, n in enumerate(names):
    p = np.percentile(smp[:, i], [2.5, 16, 50, 84, 97.5]); print('%-26s median %6.2f  68%% %6.2f..%6.2f  95%% %6.2f..%6.2f' % (n, p[2], p[1], p[3], p[0], p[4]))
print('P(s < 0.5) = %.2f   P(s < 1) = %.2f   P(s > 1) = %.2f' % ((smp[:, 0] < 0.5).mean(), (smp[:, 0] < 1).mean(), (smp[:, 0] > 1).mean()))
# coverage check: 200 held-out simulations, fraction whose true s falls in the 68% interval
cov = []
for k in range(200):
    t0 = prior.sample((1,))[0].numpy(); x0 = sim_mean(t0) + np.random.randn(len(xo)) * sd
    ss = post.sample((1000,), x=torch.tensor(x0, dtype=torch.float32), show_progress_bars=False).numpy()
    cov.append([np.percentile(ss[:, i], 16) <= t0[i] <= np.percentile(ss[:, i], 84) for i in range(4)])
print('68%% interval empirical coverage on held-out simulations:', ', '.join('%s %.2f' % (n.split()[0], c) for n, c in zip(names, np.mean(cov, 0))))
# anomaly score: chi2 of the observation vs posterior-predictive draws (abiotic-chemistry simulator)
pp = np.array([sim_mean(t) for t in smp[:2000]]); chi_obs = np.sum(((xo - pp) / sd) ** 2, 1)
rep = pp + np.random.randn(*pp.shape) * sd; chi_rep = np.sum(((rep - pp) / sd) ** 2, 1)
pval = (chi_rep >= chi_obs).mean()
print('posterior-predictive check: p = %.2f (small p = data outside what the abiotic CO2+SO2+H2SO4 simulator can produce)' % pval)
resid = xo - np.median(pp, 0)
print('per-bin residuals vs posterior median (dB):', ', '.join('%d-%d %+.2f (%.1f sigma)' % (a, b, r, r / e) for a, b, r, e in zip(lo, hi, resid, sd)))
np.savez(argv[2] + '.npz', samples=smp, names=np.array(names), pval=pval, resid=resid)
