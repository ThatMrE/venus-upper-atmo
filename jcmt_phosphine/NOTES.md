# Pre-registered JCMT phosphine test: notes

Pre-registration: `PREREGISTRATION.md`, commit f06a7ff (2026-12-15 20:45 UTC), pushed before any spectrum was downloaded.

Scripts
- `00_linelist.py catdir linelist.json`: JPL catalogue lines near PH3 1-0.
- `01_index.py fitsdir index.json`: header index, dataset assignment, Venus topocentric range rate (JPL Horizons, site 568).
- `02_test.py fitsdir index.json linelist.json out.json [--unblind]`: the test. Blinded unless `--unblind`.

Data: 692 per-observation reduced spectra (CADC calibration level 2, `_obs_` products covering 266.9445 GHz):
D1 8, D1all 9, D2 20, D3 227, D4 309, D5 109 files. Downloads are in the session scratchpad and are not preserved;
`01_index.py` and the CADC query in `../research_notes/Open items December 2026/jcmt_phosphine_data.md` recreate them.

## Deviations from the pre-registration (all decided on blinded data, before unblinding)

1. Doppler keyword. The reduced files carry two barycentric velocity keywords. The primary `VELOSYS` does not
   reproduce the tuned sky frequency (errors up to 47 km/s); the alternate `VELOSYSA` reproduces LO + IF to 0.02 km/s
   with f_topo = f_bary (1 - VELOSYSA / c), and matches astropy's barycentric correction. `VELOSYSA` is used.
   This implements step 1 as intended rather than changing it.
2. Stacking. The 2022 to 2025 products keep the Venus continuum (median 167 to 184 K) and have 0.55 km/s channels,
   so some 0.5 km/s bins are empty, at different places in each observation. A plain weighted stack then averages
   different subsets of spectra bin to bin, with jumps of tens of K. Fix: (a) fill single empty bins by linear
   interpolation; (b) subtract from each observation its first-order level fitted exactly as in step 4
   (15 <= |v| <= 100 km/s, catalogue masks), which leaves anything within |v| < 15 untouched; (c) stack only bins
   where every kept observation has data. The continuum used for line-to-continuum ratios is measured before (b).
3. Positive control pool. Surrogates next to the blinded window are distorted by blinding (fits run into the masked
   channels; T up to about 1000). The injection control therefore uses only surrogates whose 80 km/s window does
   not touch |v| < 15 (|v0| >= 55), both for injection centres and for the comparison set (excluding surrogates within
   45 km/s of the injected line). With this pool the p floor is 0.011 to 0.021, above 0.01, so the sensitivity is
   reported as the smallest injected depth whose median p reaches max(0.01, floor). The main unblinded test uses the
   full pre-registered surrogate set.
4. D1 has 8 of the 11 observations used by Greaves et al. 2020: observations 52, 55 and 59 of 2017-06-16 have no
   reduced product in the archive. The raw-data fallback was not run for them (it needs the Starlink ACSIS chain).
5. `linelist.json` label: catalogue 64008 is DNO3, not SO2; it was mislabelled "SO2 (other)" in the committed list.
   It was never in the mask species set, so the masks are unchanged.

## Blinded checks (before unblinding)

- Quality cut: D4 keeps 257 of 309 observations; all others keep all.
- Stacked rms after a first-order fit (dominated by smooth baseline curvature, not noise), K:
  D1 0.085, D1all 0.106, D2 0.41, D3 0.41, D4 0.028, D5 1.18. D5 has a 3 K step at +112 km/s (the junction of the
  two receiver subbands at the band centre), far from the PH3 position.
- Positive control, smallest disc-average depth recovered at the p floor (FWHM 2 / 5 / 8 km/s), K:
  D1 0.68 / 0.34 / 0.34; D2 0.82 / 0.82 / 0.82; D3 1.64 / 0.82 / 0.82; D4 0.028 / 0.014 / 0.014; D5 1.18 / 0.59 / 0.59.
