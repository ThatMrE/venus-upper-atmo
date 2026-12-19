"""Amendment 11B: vertical excitations of all-trans enals CH3-(CH=CH)n-CHO, n = 1 to 4, neutral and O-protonated.
Start geometry: planar zigzag, 120 deg angles, C=C 1.35, C-C 1.45, C-CH3 1.50, C=O 1.22, C-H 1.09, O-H 0.98.
Geometry B3LYP/def2-SVP with density fitting (geomeTRIC, gas phase); TD-CAM-B3LYP/def2-SVP with PCM (eps 24.5 neutral,
100 cation, non-equilibrium), 6 states. Deviation from the pre-registration: density fitting added for speed.
Usage: python3 01_enal_tddft.py n charge out.json"""
import sys, json, time
import numpy as np
from pyscf import gto, dft, tddft
from pyscf.geomopt.geometric_solver import optimize
n, q = int(sys.argv[1]), int(sys.argv[2])
# heavy atoms: C(methyl), C1..C2n (alternating double/single), C(carbonyl), O
el = ['C'] + ['C'] * (2 * n) + ['C', 'O']
bl = [1.50] + [1.35 if i % 2 == 0 else 1.45 for i in range(2 * n - 1)] + [1.45, 1.22]
th = np.deg2rad(30.0); P = [np.zeros(3)]
for i, L in enumerate(bl):
    s = 1 if i % 2 == 0 else -1
    P.append(P[-1] + L * np.array([np.cos(th), s * np.sin(th), 0.0]))
A = [[e, p] for e, p in zip(el, P)]
def H(at, v, d=1.09): A.append(['H', P[at] + d * v / np.linalg.norm(v)])
# methyl: one H in plane pointing away, two out of plane
v0 = P[0] - P[1]; v0 /= np.linalg.norm(v0); perp = np.array([-v0[1], v0[0], 0.0])
H(0, v0 + 0.0 * perp); H(0, -0.33 * (-v0) + 0.94 * (0.5 * perp + np.array([0, 0, 0.87]))); H(0, -0.33 * (-v0) + 0.94 * (0.5 * perp - np.array([0, 0, 0.87])))
for i in range(1, len(el) - 1):  # sp2 carbons get one H on the bisector outward
    v = (P[i] - P[i - 1]) / np.linalg.norm(P[i] - P[i - 1]) + (P[i] - P[i + 1]) / np.linalg.norm(P[i] - P[i + 1]); H(i, v)
if q == 1:  # O-H anti to the chain, 120 deg at O
    iO = len(el) - 1; u = (P[iO] - P[iO - 1]) / 1.22; rot = np.array([[np.cos(np.deg2rad(60)), -np.sin(np.deg2rad(60)), 0], [np.sin(np.deg2rad(60)), np.cos(np.deg2rad(60)), 0], [0, 0, 1]])
    cands = [rot @ u, rot.T @ u]; hC = A[-1][1] if False else None
    v = max(cands, key=lambda c: np.linalg.norm(P[iO] + c - P[iO - 2])); H(iO, v, 0.98)
t0 = time.time()
mol = gto.M(atom=[[a, tuple(p)] for a, p in A], basis='def2-svp', charge=q, verbose=0)
mf = dft.RKS(mol).density_fit(); mf.xc = 'b3lyp'
mol_eq = optimize(mf, maxsteps=60)
mf2 = dft.RKS(mol_eq).density_fit(); mf2.xc = 'camb3lyp'; mf2 = mf2.PCM(); mf2.with_solvent.eps = 100.0 if q else 24.5; mf2.kernel()
td = tddft.TDDFT(mf2); td.nstates = 6; td.with_solvent.equilibrium_solvation = False
e = td.kernel()[0]; f = td.oscillator_strength()
wl = 1239.84193 / (np.array(e) * 27.211386)
res = dict(n=n, charge=q, wl_nm=wl.tolist(), f=list(map(float, f)), seconds=time.time() - t0,
           geom=[[a, list(c)] for a, c in zip([x[0] for x in A], mol_eq.atom_coords(unit='Angstrom').tolist())])
print(n, q, '%.0fs' % res['seconds'], ' '.join('%.0f(%.2f)' % (a, b) for a, b in zip(wl, f)))
json.dump(res, open(sys.argv[3], 'w'), indent=1)
