"""Amendment 17A: extract the ExoMol UCL-4000 12C16O2 lines for 3965 to 4460 cm-1 into a compact table.
Keeps lines with S(735 K) > 1e-29 cm/molecule (abundance 0.9842 included) or S(296 K) > 1e-30. Stores nu, S296,
E_lower, J_lower and the partition function table so line strengths can be evaluated at any layer temperature.
Usage: python3 -I 07_ucl4000_extract.py <states.bz2> <trans.bz2> <pf> <out.npz>"""
import sys, bz2, numpy as np, pandas as pd
sf, tf, pf, out = sys.argv[1:5]
st = pd.read_csv(sf, sep=r'\s+', header=None, usecols=[0, 1, 2, 3], names=['i', 'E', 'g', 'J'], compression='bz2', engine='c')
N = int(st.i.max()) + 1; E = np.full(N, np.nan); G = np.zeros(N); J = np.zeros(N)
E[st.i.values] = st.E.values; G[st.i.values] = st.g.values; J[st.i.values] = st.J.values
PF = np.loadtxt(pf); Q = lambda T: np.interp(T, PF[:, 0], PF[:, 1])
c2 = 1.4387769; C = 1 / (8 * np.pi * 2.99792458e10); ab = 0.9842
def S(nu, A, gu, El, T): return ab * C * gu * A / nu ** 2 * np.exp(-c2 * El / T) * (1 - np.exp(-c2 * nu / T)) / Q(T)
keep = []; n = 0
for ch in pd.read_csv(tf, sep=r'\s+', header=None, names=['u', 'l', 'A'], compression='bz2', chunksize=5_000_000, engine='c'):
    u, l, A = ch.u.values, ch.l.values, ch.A.values; nu = E[u] - E[l]; n += len(ch)
    m = (nu > 3965) & (nu < 4460)
    if not m.any(): continue
    u, l, A, nu = u[m], l[m], A[m], nu[m]
    s735 = S(nu, A, G[u], E[l], 735.0); s296 = S(nu, A, G[u], E[l], 296.0)
    k = (s735 > 1e-29) | (s296 > 1e-30)
    keep.append(np.vstack([nu[k], s296[k], E[l][k], J[l][k]]).T)
    print('read %d M transitions, kept so far %d' % (n // 1_000_000, sum(len(x) for x in keep)), flush=True)
K = np.vstack(keep); K = K[np.argsort(K[:, 0])]
np.savez(out, nu=K[:, 0], S296=K[:, 1], E=K[:, 2], J=K[:, 3], pfT=PF[:, 0], pfQ=PF[:, 1])
print('lines', len(K))
