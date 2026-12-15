# usage: python3 -I 33_hga2_pointing.py BEND_ALL_NPZ MODEL_RETT_NPZ OUT_NPZ
# HGA2 mispointing correction. In the 2007 quadrature passes (Sun-Venus-Earth 81-90 deg: 0112, 0114, 0117, 0123)
# Venus Express used the 0.3 m HGA2, X band only, 3 dB beamwidth about 8 deg, with NO limb-tracking slews: the
# boresight stayed on the Earth line of sight, so the pointing error is about the bending angle (Oschlisniok thesis,
# Cologne, sections 3.1 and 6.3). Loss for a Gaussian main lobe: L = 12 (delta / theta_3dB)^2 dB.
# 0102 (71.6 deg, outside the 75-95 deg window) is assumed to be HGA1 with slews and is not corrected.
import sys, numpy as np
d = np.load(sys.argv[1], allow_pickle=True); m = np.load(sys.argv[2]); PL = m['PL']; TH = 8.0
out = {'PL': PL}
for lab in [k for k in m.files if k != 'PL']:
    r = m[lab].copy(); p = d['p_' + lab]; al = np.degrees(np.abs(d['al_' + lab]))
    dl = np.array([np.median(al[(p > pl / 1.12) & (p < pl * 1.12)]) if ((p > pl / 1.12) & (p < pl * 1.12)).sum() else np.nan for pl in PL])
    L = 0 * dl if lab.startswith('0102') else 12 * (dl / TH) ** 2
    print(lab, '  '.join('%.2f bar: delta %.1f deg, loss %.2f dB' % (a, b, c) for a, b, c in zip(PL, dl, L) if np.isfinite(b)))
    r[:, 1] = r[:, 1] - L; out[lab] = r
np.savez(sys.argv[3], **out)
