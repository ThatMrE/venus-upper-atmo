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

## Unblinded result (single run after commit cb7fba6, 2026-12-15 21:10 UTC)

Decision rule (one-sided global p <= 0.01): **no detection in any dataset.**

| Dataset | Obs kept | One-sided p | Two-sided p | Depth at PH3, cubic, +/-5 km/s (mK) | Continuum (K) | Nights with absorption sign |
|---|---|---|---|---|---|---|
| D1 2017 (paper set) | 8 | 1.00 | 0.62 | -47 +/- 9 (emission sign) | removed by pipeline | 1 of 5 |
| D1all 2017 | 9 | 1.00 | 0.32 | -45 +/- 10 | removed | 1 of 6 |
| D2 2020 | 20 | 0.09 | 0.11 | -45 +/- 11 | removed | 0 of 2 |
| D3 Feb 2022 | 227 | 0.45 | 0.80 | +92 +/- 17 | 184.5 | 19 of 20 |
| D4 May to Sep 2023 | 257 | 0.55 | 0.78 | -1.4 +/- 1.3 | 166.6 | 21 of 38 |
| D5 Apr 2025 | 109 | 0.24 | 0.20 | +93 +/- 15 | 182.3 | 9 of 9 |

(Depth errors are naive white-noise errors; the surrogate p-values are the calibrated measure.)

Reading
- 2017 discovery data: with the pre-registered recipes the PH3 position shows no absorption at all; every one of the
  15 recipes gives an emission-signed residual (naive SNR -2 to -7), typical of this spectrum's ripple. Three of the
  paper's 11 observations are missing from the archive's reduced products, and the pipeline products already have
  baselines removed, so this is not an exact rerun of the paper's reduction.
- 2022 and 2025: absorption-signed dips of about 90 mK (line-to-continuum about 5e-4), consistent from night to
  night, but part of a baseline ripple of +/-150 mK with a period of about 30 to 40 km/s; line-free positions give
  statistics as large or larger (p 0.45 and 0.24). Night-to-night consistency is expected for ripple, because the
  receiver did not track Venus and the ripple stays at fixed sky frequency, while Venus's range rate changed by only
  4.5 km/s (2022) and 1.8 km/s (2025) over each run.
- 2023, the cleanest and largest set (Venus range rate runs from -13.7 to +12.2 km/s over the campaign, which smears
  instrumental ripple relative to Venus-frame lines): nothing at the PH3 position, -1.4 +/- 1.3 mK, against a
  positive-control sensitivity of 14 mK (FWHM 5 to 8 km/s) and 28 mK (FWHM 2 km/s), i.e. line-to-continuum about
  8e-5 and 1.7e-4. A disc-average line like the 2022 and 2025 dips (5e-4) would have been about 6 times above this
  sensitivity. So either the dips are ripple, as the surrogate test says, or the absorber was absent in 2023.
- SO2 check (Section 7) was not triggered.
