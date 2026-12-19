# ALMA 2018.A.00023.S: visibility-plane injection test

Status: both execution blocks (X10526, X10f75) imported from the raw ASDMs in scan batches, calibrated with the
observatory's stored tables, self-calibrated, imaged. All 8 queued cases finished: base, and lines injected at
FWHM 2/5/10 km/s depth 1e-4 at v=0, FWHM 5 km/s at v=-20 and v=+20 km/s, FWHM 5 km/s at depths 5e-5 and 2e-5.
(The v=+20 and depth 5e-5 cases were completed on 2026-12-15 after the earlier run stopped.)

Checks
- Checkpoint A: my whole-disc spectrum vs the archive QA3 cube: r = 0.997, slope 0.97, rms difference 5e-6.
- Commutation test: injecting before or after calibration gives the same visibilities (max mean-profile diff 3.5e-4 of depth).
- Self-calibration gains barely change with an injected line (amp ratio < 0.35%, phase < 6 deg).

Results (whole disc)
- Pipeline response: a disc-uniform line of l:c depth d appears in the archive-style product (cube over cleaned
  continuum) at 0.15 d (0.17 d with baselines > 33 m). Width and centre are preserved. This matches the ratio of dirty
  to cleaned continuum (0.17): the interferometer and the shallow cube clean recover only ~15% of disc-wide structure.
  Consequence: archive-cube depths understate a disc-wide absorption by ~6.6x; significance is unaffected (noise is in the same units).
- Baseline recipes remove the same share of the line as in the image-plane test (relative recovery 0.27..1.02, worst for
  10 km/s lines at high polynomial order). So the image-plane recovery table carries over.
- At the phosphine frequency the 15 recipes give naive SNR -16 to +8; at line-free offsets of -20 and +20 km/s they give
  +1 to +15 and +1 to +18. Off-line positions show line-sized features as large as on-line ones: no detection.

- Final two cases: v=+20 km/s gives response 0.151 (0.169 > 33 m), centre 20.00 km/s, FWHM 5.02; depth 5e-5 gives
  0.151 (0.169), centre 0.00, FWHM 5.02. The response is linear in depth (2e-5, 5e-5, 1e-4 all ~0.15) and the same
  at -20, 0 and +20 km/s, so it is a fixed property of the imaging, not of the line position or strength.

Caveats: two antenna-baseline variants only;
whether published abundances already correct for the 0.15 response was not checked.
Raw/intermediate data were in the session scratchpad (vis_work) and are not preserved.

Surrogate-calibrated probabilities (09_surrogate_pvalues.py -> surrogate_pvalues.json, item 2)
- Statistic: naive absorption SNR from each of the 15 recipes at v0 = 0 against the same statistic at line-free centres 8 <= |v0| <= 25 km/s (63 surrogates, heavily overlapping; effective n about 2 to 7 per recipe).
- One-sided (absorption only), whole disc, all baselines: best SNR 16.3, global p < 0.02. 9 of 15 recipes have p <= 0.02; orders 8 and 12 give 0.47 to 1.0.
- Two-sided (any line-sized feature, either sign): global p 0.17 (all baselines), 0.22 (> 33 m). Surrogates reach SNR -20.6 (emission-like) and +9.3.
- Reading: the spectrum has a broad wave: humps at 8 to 25 km/s and a trough at the phosphine position. Whether that trough is unusual depends entirely on assuming the sign in advance. As a feature of any sign, it is typical of this spectrum.
- Positive control (surrogate_injection.log): injected disc-uniform lines of depth 1e-4 (FWHM 2, 5, 10 km/s) give global two-sided p 0.07 to 0.15. Depth 2e-5 gives 0.17. So this data set cannot confirm a disc-wide line of 1e-4 depth by a two-sided test; the ripple is the limit.
