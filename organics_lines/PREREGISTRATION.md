# Pre-registration: formaldehyde and other small molecules in public millimetre spectra of Venus

Written and committed before running the search. The spectra were already downloaded and used for earlier tests
(phosphine, glycine, OSSO), but I have not looked at the line positions of the species below.

## Question

Do the public millimetre spectra of Venus show absorption lines of formaldehyde (H2CO), or of other small molecules
that acid-driven organic chemistry or the phosphine and life debate could produce?

## Data

| Set | Data | Coverage (Venus frame) | Notes |
|---|---|---|---|
| J22 | JCMT Feb 2022 (D3 of the phosphine test) | about 265.95 to 267.6 GHz | continuum kept |
| J23 | JCMT May to Sep 2023 (D4) | same | cleanest, Venus range rate sweeps about 26 km/s |
| J25 | JCMT Apr 2025 (D5) | same | continuum kept |
| A12 | ALMA 2019 12 m archive cubes (2 windows) | 266.10 to 266.22, 266.89 to 267.00 GHz | archive cube shows only about 15% of a disc-wide line |
| ACA | ALMA 2019 ACA cubes of 2018.1.00879.S (11 windows) | 245.2 to 262.0 GHz, gaps | continuum-weighted template spectrum, response about 0.14 |

JCMT: the same files, quality cut and Doppler correction (VELOSYSA, Venus range rate) as the phosphine test.
Each observation is divided by its own continuum level, resampled to the Venus rest frame, and stacked with
weights 1/rms^2. D1 and D2 (2017, 2020) are not used: they cover 236 MHz and their continuum was removed.

## Species

- Formaldehyde family: H2CO, CH3OH, HCOOH, CH3CHO, CH2CO
- Other organics and nitrogen or sulfur organics: HCN, HNC, CH3CN, NH2CHO, CH2NH, CH3NH2, HNCO, H2CS, CS, C2H5OH, CH3OCH3, CH3COCH3, CH3OCHO, CH3CCH
- Other volatiles of interest: H2S, NH3, NO, N2O, HO2, H2O2, ClO, HNO3, NaCl, KCl
- Positive controls (known Venus absorbers): SO2, HDO, SO, OCS

Line lists: JPL catalogue. A species is tested in a set only if it has at least one line in that set with strength
within 2 dex of its strongest line in the set.

## Statistic

Multi-line matched filter, the same as the OSSO search (alma_glycine/04_osso_stack.py):

1. For each catalogued line i, take a window of +-40 km/s around it. Fit a cubic in velocity to the window with
   +-max(5 km/s, FWHM) masked around every line of the species and around every control line with log I300 > -4.5.
2. Model depth of line i is Neff x sigma_i, with sigma_i the peak cross-section at T = 200 K for a Gaussian of the
   given FWHM. Fit Neff by weighted least squares over all lines, using the box mean of the residual within +-FWHM/2.
3. Two widths: FWHM 2 and 5 km/s.
4. Null: the same statistic with every line shifted by u, for u from -100 to +100 km/s in 1 km/s steps, |u| >= 15,
   skipping shifts that put any box within 10 km/s of a control line. z = estimate / sd(null).
   Empirical one-sided p = (1 + number of null z >= z0) / (1 + number of shifts).
5. Injection: add the model at random shifts (|u| 20 to 90 km/s) at 3 and 5 times the null sd, recover with the same
   fit, report the share recovered at z >= 3.

## Decision rule

- Absorption sign only (one-sided).
- About 30 species x 5 sets x 2 widths is about 300 tests. A detection needs z >= 4 (Gaussian p about 3e-5, about
  0.01 after the 300-test correction), the empirical p at its floor, and the same sign (z >= 2) in any other set
  that covers the species. Without a second set, a z >= 4 result is reported as a candidate, not a detection.
- 3 <= z < 4 is reported as a weak feature, not a detection.
- A set counts as sensitive only if its positive controls (SO2 or HDO where in band) reach z >= 4. Otherwise its
  results are reported but not used for limits.
- Limits: 3 x null sd in Neff, converted to column with the contrast factor (1 - Tex/Tb) for Tex 200 K and
  Tb 250 and 300 K.

Changes after this commit will be listed in NOTES.md with the reason.

## Amendment 1 (committed before extracting the new spectra)

Reason: the first run showed that the sets above contain no useful formaldehyde line. JCMT and the ALMA 12 m windows
hold no H2CO line at all, and the ACA windows hold only one weak line (258.296 GHz, log I300 -5.43, 3.4 dex below
the strongest H2CO line near 281.5 GHz). So formaldehyde was not tested. The ALMA archive has public Venus data that
cover stronger H2CO lines:

| Set | Data | H2CO line | Control in the same window |
|---|---|---|---|
| TP21 | 2021.2.00096.S, total power, member uid://A001/X15a9/X68b | 225.698 GHz (log I300 -2.33), 0.65 km/s channels | HDO 225.897 GHz |
| ACA21 | 2021.2.00096.S, 7 m, member uid://A001/X15a9/X689 | same | same |
| TP16 | 2016.1.01489.T, total power, member uid://A001/X898/Xda | 218.476 and 218.760 GHz (log I300 -3.09), 1.55 km/s | C18O 219.560 GHz if present, SO2 |

The same statistic, species list, widths and decision rule apply. The total-power sets see the whole disc, so no
interferometer filtering applies. For the 7 m set the continuum-weighted template spectrum is used, as for ACA.
Positive control rule: HDO (TP21, ACA21) or SO2 (TP16) must reach z >= 4, otherwise the set is reported but not used
for limits. If an archive product cube is missing or unusable, the set is dropped and the reason recorded in NOTES.md.

## Amendment 2: gas-phase infrared search in SOIR (committed before the line lists were downloaded or fitted)

Reason: the millimetre data cannot test formaldehyde (see NOTES.md). Venus Express SOIR solar occultations resolve
single rotational lines near 3.5 um, where H2CO (nu1 2782 and nu5 2843 cm-1) and CH4 (nu3 3019 cm-1) have strong
bands. HCl lines (2800 to 2990 cm-1) are a known SOIR detection and serve as the positive control.

Data: the SOIR level 3 order files already on disk from the aerosol C-H test (orders 107 to 194), transmittance
spectra at tangent altitudes 70 to 100 km, mean transmittance 0.05 to 0.97, bin 1 unless absent.

Species (HITRAN, those with lines in 2600 to 3200 cm-1): H2CO, CH4, C2H6, C2H4, CH3Cl, C2H2, HCN, H2S, OCS, NH3, PH3.
Controls: HCl (positive control), CO2 and H2O/HDO (masked and used for the wavenumber shift only).
HITRAN has no CH3OH or HCOOH lines in this range, so they are not tested here.

Statistic, per order file:
1. y = -ln T per spectrum. Continuum: quadratic in pixel (pixels 30 to 289), iterative 2.5 sigma clipping of
   points above the fit (absorption lines). Residual r and its sd s.
2. Model: tau(p) = x * N_air(z) * sum over orders m = n-4..n+4 of W_m(p) * sum_i S_i(200 K) * G(m g(p) - nu_i - d),
   with W the AOTF weights of the aerosol test, G a Gaussian of FWHM 0.18 cm-1 (area 1), N_air(z) the slant air column
   (1.8e17 cm^-3 at 80 km, scale height 4.2 km, path sqrt(2 pi R H)), and x the volume mixing ratio. The model gets
   the same quadratic continuum removal as the data.
3. Shift d per file: the value in [-0.4, 0.4] cm-1 (step 0.01) that maximises the fit of the CO2 + H2O + HCl template
   to the mean residual over the file's spectra. If that fit has z < 5, d = 0.
4. x by weighted least squares over all pixels of all spectra of all files (weights 1/s^2), pixels within 0.2 cm-1 of a
   control line deeper than 1% excluded.
5. Null: the same fit with the species template shifted by D in [-6, 6] cm-1, |D| >= 0.8, step 0.1. z = x / sd(null),
   empirical one-sided p as before. Injection at 3 and 5 null sd at random D, recovered at z >= 3.

Decision rule: as for the millimetre search. HCl must reach z >= 4 for the test to count as sensitive.
Limits: 3 x sd(null) in x, as a mixing ratio near 70 to 100 km (order of magnitude, because N_air is a simple model).
