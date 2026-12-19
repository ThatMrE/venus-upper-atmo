"""Nuclear-ensemble TDDFT vertical excitations for cis- and trans-OSSO.
Geometries are drawn from ONE harmonic Wigner position distribution per isomer, built with the thermal widths of a
proposal temperature T_p (default 350 K, broader than every target), so that the 0 K, 230 K and 300 K ensembles can be
obtained afterwards by importance reweighting of the same geometries (03_osso_spectra.py). Each normal mode Q_k
(mass-weighted, amu^1/2 A) is Gaussian with variance (hbar / 2 omega_k) coth(hbar omega_k / 2 k T).
Excitations: TDA, CAM-B3LYP / aug-cc-pVDZ (density fitting), 6 singlet states; index -1 is the equilibrium geometry.
Results are appended line by line to <out>.jsonl so a partial run is usable.
Usage: python3 02_osso_ensemble_td.py osso_modes.json isomer N seed out_prefix [nproc] [T_proposal]"""
import os, sys, json
os.environ['OMP_NUM_THREADS'] = '1'
import numpy as np, multiprocessing as mp
fm, iso, N, seed, outp = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
nproc = int(sys.argv[6]) if len(sys.argv) > 6 else 4
Tp = float(sys.argv[7]) if len(sys.argv) > 7 else 350.0
M = json.load(open(fm)); D = M[iso]
xyz0 = np.array(D['xyz_A']); w = np.array(D['freq_cm1']); L = np.array(D['modes_mw']); sym = D['symbols']
KB_CM = 0.6950348  # cm-1 per K
def var_Q(w, T):  # amu A^2; 16.8576 / w is hbar/(2 omega) in amu A^2 with w in cm-1
    v0 = 16.8576 / w
    return v0 if T <= 0 else v0 / np.tanh(w / (2 * KB_CM * T))
rng = np.random.default_rng(seed); Z = rng.standard_normal((N, len(w)))
Q = Z * np.sqrt(var_Q(w, Tp))
def job(i):
    from pyscf import gto, dft, tddft
    x = xyz0 if i < 0 else xyz0 + np.einsum('k,kai->ai', Q[i], L)
    mol = gto.M(atom=[(s, p) for s, p in zip(sym, x)], basis=M['basis'], unit='Angstrom', verbose=0)
    mf = dft.RKS(mol).density_fit(); mf.xc = M['xc']; mf.grids.level = 2; mf.conv_tol = 1e-8; mf.kernel()
    td = tddft.TDA(mf); td.nstates = 6; td.conv_tol = 1e-4; td.kernel()
    return dict(i=int(i), Q=(Q[i].tolist() if i >= 0 else [0.0] * len(w)), E_eV=(np.array(td.e) * 27.211386).tolist(),
                f=np.array(td.oscillator_strength()).tolist(), scf_ok=bool(mf.converged), td_ok=bool(np.all(td.converged)))
if __name__ == '__main__':
    done = set()
    if os.path.exists(outp + '.jsonl'):
        for l in open(outp + '.jsonl'): done.add(json.loads(l)['i'])
    json.dump(dict(isomer=iso, N=N, seed=seed, T_proposal=Tp, freq_cm1=w.tolist(), basis=M['basis'], xc=M['xc']), open(outp + '_meta.json', 'w'))
    todo = [i for i in [-1] + list(range(N)) if i not in done]
    with mp.Pool(nproc) as pool, open(outp + '.jsonl', 'a') as fo:
        for r in pool.imap_unordered(job, todo):
            fo.write(json.dumps(r) + '\n'); fo.flush()
