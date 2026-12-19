"""Optimize cis- and trans-OSSO (S2O2) ground states and compute harmonic frequencies and normal modes.
Method: CAM-B3LYP / aug-cc-pVDZ by default (PySCF, density fitting); aug-cc-pVTZ was too slow for the time budget, geomeTRIC optimizer, analytic RKS Hessian
(falls back to central finite differences of analytic gradients if the Hessian is not available).
Writes osso_modes.json (geometry in Angstrom, frequencies in cm-1, mass-weighted normal modes).
Usage: python3 01_osso_opt_freq.py [basis] [xc]"""
import sys, json, time, numpy as np
from pyscf import gto, dft
from pyscf.geomopt.geometric_solver import optimize
from pyscf.hessian import thermo
basis = sys.argv[1] if len(sys.argv) > 1 else 'aug-cc-pvdz'
xc = sys.argv[2] if len(sys.argv) > 2 else 'camb3lyp'
def start(dih):
    # O1-S1-S2-O2, S-S 2.02, S-O 1.46, angle 112 deg, dihedral dih
    rss, rso, a = 2.02, 1.46, np.radians(112.0)
    S1 = np.array([0, 0, 0.0]); S2 = np.array([rss, 0, 0.0])
    O1 = S1 + rso * np.array([np.cos(a), np.sin(a), 0])
    d = np.radians(dih)
    O2 = S2 + rso * np.array([-np.cos(a), np.sin(a) * np.cos(d), np.sin(a) * np.sin(d)])
    return [('O', O1), ('S', S1), ('S', S2), ('O', O2)]
out = {'basis': basis, 'xc': xc}
for name, dih in (('cis', 0.0), ('trans', 180.0)):
    t0 = time.time()
    mol = gto.M(atom=start(dih + (2.0 if dih == 0 else -2.0)), basis=basis, unit='Angstrom', verbose=0)
    mf = dft.RKS(mol).density_fit(); mf.xc = xc; mf.conv_tol = 1e-10; mf.grids.level = 3
    mol_eq = optimize(mf, maxsteps=100)
    mf = dft.RKS(mol_eq).density_fit(); mf.xc = xc; mf.conv_tol = 1e-11; mf.grids.level = 3; e = mf.kernel()
    try:
        H = mf.Hessian().kernel(); how = 'analytic'
    except Exception as ex:
        print('analytic Hessian failed:', ex); how = 'finite-difference'
        g = mf.nuc_grad_method(); x0 = mol_eq.atom_coords(); n = len(x0); h = 0.005
        H = np.zeros((n, 3, n, 3))
        for i in range(n):
            for k in range(3):
                gg = []
                for s in (1, -1):
                    x = x0.copy(); x[i, k] += s * h; m2 = mol_eq.set_geom_(x, unit='Bohr', inplace=False)
                    mf2 = dft.RKS(m2).density_fit(); mf2.xc = xc; mf2.conv_tol = 1e-11; mf2.grids.level = 3; mf2.kernel()
                    gg.append(mf2.nuc_grad_method().kernel())
                H[i, k] = (gg[0] - gg[1]) / (2 * h)
        H = 0.5 * (H + H.transpose(2, 3, 0, 1)).transpose(0, 2, 1, 3)
    freq = thermo.harmonic_analysis(mol_eq, H)
    w = np.array(freq['freq_wavenumber']); modes = np.array(freq['norm_mode'])  # modes: (nmode, natm, 3), mass-weighted, normalized
    xyz = mol_eq.atom_coords(unit='Angstrom')
    rss = np.linalg.norm(xyz[1] - xyz[2]); rso = np.linalg.norm(xyz[0] - xyz[1])
    v1, v2 = xyz[0] - xyz[1], xyz[2] - xyz[1]; ang = np.degrees(np.arccos(v1 @ v2 / np.linalg.norm(v1) / np.linalg.norm(v2)))
    b1, b2, b3 = xyz[1] - xyz[0], xyz[2] - xyz[1], xyz[3] - xyz[2]
    n1, n2 = np.cross(b1, b2), np.cross(b2, b3); dihed = np.degrees(np.arctan2(np.dot(np.cross(n1, n2), b2 / np.linalg.norm(b2)), n1 @ n2))
    print(f'{name}: E {e:.6f} Eh, S-S {rss:.3f} S-O {rso:.3f} A, OSS {ang:.1f} deg, dihedral {dihed:.1f}; freq ({how}) {np.round(w, 1)}; {time.time()-t0:.0f} s')
    out[name] = {'energy_Eh': float(e), 'symbols': [mol_eq.atom_symbol(i) for i in range(4)], 'xyz_A': xyz.tolist(),
                 'freq_cm1': np.real(w).tolist(), 'modes_mw': np.real(modes).tolist(), 'hessian': how,
                 'r_SS': float(rss), 'r_SO': float(rso), 'angle_OSS': float(ang), 'dihedral': float(dihed)}
json.dump(out, open('osso_modes.json', 'w'), indent=1)
