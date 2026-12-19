# Pre-registered test for phosphine 1-0 absorption in public JCMT Venus spectra

Written 2026-12-15, before any JCMT spectrum was downloaded or viewed. Only archive metadata (project IDs, dates,
instruments, product names, release dates) and the JPL line catalogue had been looked at. This file is committed and
pushed before the data download starts; the commit hash and time are the timestamp.

The author of this test has previously analysed the ALMA 2019 data (report Section 2.3), where the result depended on
whether the sign of the line was fixed in advance. Every choice below is fixed now so that this cannot happen again.

## 1. Hypothesis

H1: the Venus spectrum shows absorption at the PH3 J=1-0 frequency, 266.944513 GHz (the value used in Greaves et al.
2020), in the Venus rest frame, beyond what the same spectrum shows at line-free frequencies.
H0: the absorption statistic at the PH3 position is drawn from the same distribution as at line-free positions.

The PH3 line is blended with SO2 30(9,21)-31(8,24) at 266.943323 GHz (+1.34 km/s from PH3). No test on this line alone
can separate the two. A detection under Section 6 is therefore a detection of absorption at the PH3/SO2 blend;
attribution to PH3 needs the SO2 check in Section 7.

## 2. Data (all public on 2026-12-15, CADC collection JCMT, target Venus)

Five datasets, each analysed separately:

| ID | Project | Dates | Instrument |
|---|---|---|---|
| D1 | S16BP007 | the 11 observations used by Greaves et al. 2020 (June 9, 11, 12, 14, 16, 2017) | RxA3 |
| D2 | M20AD002 | 2020-07-28 and 2020-07-30 | 'U'u |
| D3 | M22AL006 | 2022-01-25 to 2022-02-20 | 'U'u |
| D4 | M22AL006 | 2023-05-16 to 2023-09-24 | 'U'u |
| D5 | R25AP008 | 2025-04-21 to 2025-05-01 | 'U'u |

A secondary analysis D1all uses all June 2017 S16BP007 observations (including the one the paper rejected).

Products: the JCMT pipeline-reduced per-observation spectra (CADC calibration level 2, "reduced...obs" FITS), every
plane whose spectral coverage includes 266.9445 GHz with at least 60 km/s of band on each side. If a dataset has no
readable reduced FITS, raw ACSIS files are used instead, with the same steps below; that deviation will be recorded.

## 3. Processing (fixed)

1. Convert each spectrum to Venus-centred velocity relative to 266.944513 GHz. Use the header's spectral frame. If it
   is not already the Venus rest frame, apply the topocentric Venus range rate for Mauna Kea at the mid-time of the
   observation from JPL Horizons.
2. Average polarisations and subbands of one observation with equal weight if they cover the same frequencies.
3. Resample onto a common 0.5 km/s grid from -140 to +140 km/s (mean of input channels in each bin).
4. Noise per observation: rms after a first-order fit over 15 <= |v| <= 100 km/s, excluding the catalogue-line masks
   (step 6).
5. Quality cut: drop observations with NaN fraction above 10% within |v| <= 100 km/s, or with noise above 2 times the
   dataset median.
6. Catalogue-line masks: channels within 10 km/s of any line in `linelist.json` with log10 intensity at 300 K above
   -4.5 (from SO2, SO2 v2=1, 34SO2, SO, OCS, HDO, H2O, HCl, H2S) are excluded from every baseline fit and from the
   surrogate centres. The PH3 position itself is excluded from the surrogate centres by the rule in step 9.
7. Stack within each dataset with weights 1/noise^2.
8. Statistic (15 recipes): for polynomial order k in {1, 3, 6, 8, 12} and half-width h in {2.5, 5, 8} km/s, fit a
   polynomial over v0 - 40 to v0 + 40 km/s excluding |v - v0| < h and the masks, subtract it, and compute
   SNR = -mean(residual, |v - v0| < h) / (sigma_res / sqrt(N_in)), where sigma_res is the rms of the fitted channels'
   residuals and N_in the number of channels within h. Positive SNR means absorption.
   T(v0) = max over the 15 recipes of SNR (one-sided, absorption).
9. Surrogates: v0 on a 0.5 km/s grid with 10 <= |v0| <= 100 km/s, excluding the masks, and keeping only centres
   whose whole 80 km/s window lies within the band.
10. Global p-value: p = (1 + #{surrogates with T >= T(0)}) / (1 + N_surrogates).

## 4. Secondary statistics (reported, not used for the decision)

- Two-sided version: T2 = max over recipes of |SNR|, same surrogates.
- Per-recipe naive SNR and per-recipe surrogate p.
- Night-by-night (or block-of-nights) SNR at v0 = 0 with recipe (k=3, h=5), to check sign consistency.
- D1all.

## 5. Positive control (injection, run on blinded data before unblinding)

Gaussian absorption lines of FWHM 2, 5 and 8 km/s are added to each observation before stacking, at surrogate
centres (not at v0 = 0), at depths of 0.5, 1, 2, 4 and 8 times the stacked noise per 0.5 km/s channel. For each depth
the global p is computed the same way, using the remaining surrogates. The reported sensitivity is the smallest depth
for which the median p is at most 0.01. Depths are also given in line-to-continuum units if the continuum is
available (Section 8).

## 6. Decision rule

- Detection in a dataset: one-sided global p <= 0.01.
- Replicated detection: detection in at least two of D2 to D5 (independent of the 2017 discovery data), with stacked
  depths that agree within 2 sigma.
- Non-detection: p > 0.01. If the positive control shows the dataset could have detected a line of the depth claimed
  for that epoch, this counts as evidence against that claim; otherwise the dataset is called uninformative.
- Bonferroni-corrected threshold over five datasets (0.002) is reported alongside, as a stricter reading.
- The p floor is 1 / (1 + N_surrogates); if this is above 0.01 for a dataset, that dataset cannot reach detection and is
  reported as such.

## 7. SO2 check (applies only to detections)

If a dataset meets the detection rule and its band includes SO2 lines at 265.482, 267.537 or 267.720 GHz, measure the
stronger of those lines in the same stack. Optically thin LTE ratios of the blended SO2 line (266.943 GHz) to these
lines at 200 to 260 K are 0.129 to 0.134, 0.043 to 0.079 and 0.068 to 0.087. Attribution to PH3 requires the PH3-position
depth to exceed the SO2 prediction from the upper end of the ratio range by more than 3 sigma. If no reference SO2 line
is in the band, attribution is reported as not testable.

## 8. Depth units

Depths are reported in antenna temperature units of the reduced products. Line-to-continuum ratio requires the Venus
continuum; it is taken from the reduced spectrum's median level in line-free channels if the pipeline kept it, else
reported as not available. No published continuum values are substituted.

## 9. Blinding

Until the analysis code is committed, all development is done on spectra with |v| < 15 km/s set to NaN (Venus frame,
after step 1). The injection tests are run on these blinded spectra. Unblinding happens once, after a commit of the
frozen code, and every result from that run is reported, whatever it shows. Any later change to the code is reported
as a deviation with its reason, and results are given both ways.
