# Our own analysis results (computed in this session, not literature)
Source: /home/user/venus_express_occultation (scripts 09-21, NOTES.md). Data: ESA PSA Venus Express VeRa DSN RSR open-loop recordings.

## Data and method
- Passes: NMP-0112 (25 May 2007, DSS-43, ingress + egress, S 8 ksps / X 16 ksps), NMP-0123 (9 June 2007, egress, 2 ksps), NMP-0114 (27 May 2007; X good, S carrier not found at the X-predicted frequency for any drift, only a broad weak feature drifting 6 Hz/s about 3 kHz away; excluded).
- Method: X carrier tracked; S detected by X-aided counter-rotation (S sky = 3/11 X sky + slow drift 0.10-0.16 Hz/s), 4 s blocks. Model-free differential: S loss - X loss = A_X - A_S (refractive defocusing is identical at both bands and cancels).
- Fixes discovered: (1) median-based noise estimator biased S by +0.003 of free-space power, corrected per block with off-line control windows; (2) the S line broadens in the atmosphere (S and X scintillate differently): a +-0.6 Hz window held only 25-80 percent of S power there versus about 97 percent in free space, which mimics X absorption by 1-2 dB; all results use +-5 Hz. The earlier single-pass 0123 result (+1.1 / +3.0 dB) was partly this artifact plus a ~1.4 dB link-mode/reference offset.
- Altitudes from a VIRA-like refractivity model (thin-screen, per-block spacecraft-limb distance), not from a bending inversion (uncertainty about +-2 km).

## Stacked result (3 segments, anchored so each segment's 57-80 km bins average zero; errors include sqrt(chi2/dof) inflation)
| ray altitude (km) | A_X - A_S (dB) | expected, CO2 + 150 ppm SO2 + 10 ppm vapor peak, anchored |
|---|---|---|
| 60-64 | +0.17 +- 0.34 | ~0 |
| 57-60 | +0.27 +- 0.41 | ~0.1 |
| 54-57 | -0.31 +- 0.49 | +0.55 |
| 51-54 | -0.05 +- 0.26 | +1.12 |
| 48-51 | +3.0 +- 0.8 | +2.2 |
| 45-48 | +7.2 +- 1.4 | +5.1 |
| below 45 (super-refraction) | +23.0 +- 1.7 | +11 to +23 |
- Least-squares, 0.5 dB systematic floor: SO2 scale s < 0.71 (2 sigma) at 51-57 km; data even ~0.5 dB below CO2-only, indicating a systematic of that size.

## AI / simulation-based inference applied (sbi 0.28, neural posterior estimation, 20,000 simulations)
- Simulator: limb-path opacity model (Akins et al. 2023 laws, VEX frequencies 2.296/8.419 GHz, VIRA p-T) with parameters SO2 scale s U(0,2), H2SO4 vapor peak q U(0,40) ppm, bending path stretch P U(1,2.5) below 50 km, altitude shift dh U(-2,2) km; noise = measured error + 0.5 dB systematic; bins 45-64 km.
- Posterior: s median 0.63 (68%: 0.25-1.16; 95%: 0.06-1.68), P(s<1)=0.76; q median 15.7 ppm (68%: 7.1-27.8); P 1.70 (1.23-2.21); dh +0.87 km (-0.46..1.61).
- Calibration on 200 held-out simulations: 68% intervals cover truth 60% (s), 67% (q), 71% (P), 62% (dh): slightly overconfident for s and dh.
- Posterior-predictive anomaly check: p = 0.46; largest residual 51-54 km at -1.5 sigma. The data lie fully within what an abiotic CO2 + SO2 + H2SO4 atmosphere produces: no out-of-distribution signal.
- Interpretation: S/X radio occultation measures broadband opacity only; it cannot see metabolic molecules (PH3, NH3 at ppb-ppm contribute negligible 2-8 GHz opacity). Its life-relevant role is constraining the in-cloud SO2 sink (depletion) and H2SO4 vapor; with altitude uncertainty marginalized, the depletion hint is about 1 sigma.
- Note the S/X absorption ratio differs by gas (A_S/A_X: H2SO4 vapor 0.27, SO2 0.074, CO2 0.074), so measuring A_S and A_X separately (needs a successful bending inversion for defocusing) could separate vapor from SO2.
