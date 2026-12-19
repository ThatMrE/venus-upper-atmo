# Lab test: are protonated enal oligomers the Venus UV absorber?

Status: proposed, not run. Written 2026-12-17 after Amendment 12A.

## What the computer work says, and what it cannot say
- TD-DFT puts the acid-protonated enals at 247 (n=1), 317 (n=2), 382 (n=3) and 445 nm (n=4), each to about +/-15 nm
  (Amendment 11B). n is the number of C=C bonds.
- Locked at exactly those positions, the three-band ladder does NOT fit MESSENGER well: rms 0.0519, against 0.0353
  needed (Amendment 12A, not confirmed).
- Moved 15 nm to the blue (302, 367, 430 nm), which is still inside the TD-DFT error, it fits better than any absorber
  tried so far: rms 0.0273, against 0.0305 for FeCl3 + SO2. This shift was chosen after looking, so it is a lead and
  not a result.
- A search summary says that Noziere and Esteve (2007, Atmos. Environ. 41, 1150) saw bands near 363 and 440 nm from aldol
  products in concentrated H2SO4. That would sit right on the shifted rungs. This was not checked against the paper.
- So the open question is narrow: where do these cations really absorb in Venus-like acid, and how strongly?
  Only a measurement can answer it.

## Predictions to register before measuring
| # | Prediction | Fails if |
|---|---|---|
| P1 | Protonated sorbaldehyde (n=2) lambda_max between 295 and 335 nm in 85 wt% H2SO4 | outside that range |
| P2 | Protonated octatrienal (n=3) lambda_max between 355 and 400 nm | outside that range |
| P3 | Protonated decatetraenal (n=4), or the next aldol product, lambda_max between 420 and 470 nm | outside that range |
| P4 | n=3 eps at 375 nm is at least 3e4 M-1 cm-1 | below 3e4 |
| P5 | Band positions move less than 15 nm between 75 and 96 wt% acid and between 250 and 300 K | larger shifts (then only one acid strength can match) |
| P6 | The measured spectra, put into the same layered model (scripts 09 and 16), fit MESSENGER with rms of 0.0353 or less, and no worse than FeCl3 + SO2 + 0.005 | either test fails |
| P7 | The concentration needed for the droplet absorption target (decadic 1278 cm-1 at 375 nm, Spacek et al. 2025, arXiv 2505.00880) is 0.1 M or less | above 0.1 M |

With the TD-DFT eps at 375 nm (6.3e4 M-1 cm-1), P7 needs about 0.02 M of the n=3 cation (about 2.5 g/L). The same paper
gives about 12 g/L for a porphyrin.

## Materials
- trans-crotonaldehyde (n=1) and trans,trans-2,4-hexadienal (sorbaldehyde, n=2): commercial.
- 2,4,6-octatrienal (n=3) and 2,4,6,8-decatetraenal (n=4): rarely sold. Make them by aldol condensation (crotonaldehyde
  with acetaldehyde, then again) or by Wittig chain extension, and purify by chromatography. Check purity by NMR.
- Sulfuric acid 96 wt% (reagent grade). Dilute by mass to 75 and 85 wt%. Check by density or titration.
- Acetaldehyde and paraformaldehyde for the mixed aldol run (step 5).
- SO2 in CO2 (about 100 ppm) for step 6.

## Equipment
- UV-vis spectrophotometer covering 200 to 800 nm. Quartz cuvettes with 1 mm and 10 mm paths.
- Temperature-controlled cuvette holder (cryostat) for 250 to 300 K, with a dry-N2 purge so water does not condense.
- NMR (D2SO4 solutions) and GC-MS for identity checks. Solar simulator for the light test.

## Procedure
1. **Calibration check (neutrals).** Measure lambda_max and eps of n=1 to 3 in ethanol. This replaces the two textbook
   values (220 and 270 nm) that the TD-DFT calibration used without a checked source. Recompute the 11B shift with them.
2. **Protonated spectra.** Inject a few uL of a stock solution into acid at the set temperature to give 1e-5 to 1e-4 M.
   Scan 200 to 700 nm every 30 s for 30 min, then every hour to 24 h, then daily to 30 days. Do all three acid strengths
   (75, 85, 96 wt%) at 250, 270 and 300 K.
   Note: 85 wt% is close to the monohydrate H2SO4.H2O, which melts near 282 K. At 250 to 270 K it must be run
   supercooled; watch for crystals and record any.
3. **Linearity.** Use three concentrations per condition. Check Beer-Lambert behaviour, so that a monomer band is not
   confused with aggregates or new products.
4. **Identity.** Take 1H/13C NMR in D2SO4 to confirm O-protonation. Quench an aliquot into cold bicarbonate, extract,
   and run GC-MS to see which oligomers formed over time.
5. **Venus-like mix.** Let 1 to 10 mM acetaldehyde (and, separately, formaldehyde) react in 85 wt% acid for up to
   30 days. Check whether the 300 / 370 / 450 nm ladder grows, and in what order.
6. **SO2 exposure.** Bubble 100 ppm SO2 in CO2 through a coloured solution. Bisulfite can add across C=C and C=O and
   would bleach the bands. This decides whether the dye can survive where SO2 is high (it links to the SO2 question).
7. **Light.** Irradiate with UV-blue light at about the Venus cloud-top flux. Measure the bleaching rate.
8. **Score.** Turn each spectrum into a cross section, run it through scripts 09 and 16 instead of the Gaussians, and
   apply P1 to P7.

## Decision
- **Pass:** P1 to P3 and P6 hold, and P7 holds. Then the protonated enal ladder becomes the leading UV-absorber candidate.
  The next tests are a 283/365 nm check and the column needed against the organic carbon supply.
- **Fail:** the bands land outside the ranges, or the measured shapes fit worse than FeCl3 + SO2. Then the ladder is
  dropped.
- **Partial:** the bands match only at one acid strength or temperature. Then predict where on Venus the absorber
  should be strongest, and test that against Akatsuki maps.

## Safety
Crotonaldehyde is acutely toxic and a strong lachrymator. Concentrated H2SO4 is corrosive and dehydrating. Work in a fume
hood with acid gloves, face shield and secondary containment. Add aldehyde to acid in small amounts, because the
condensation is exothermic.

## Before doing any of this
Read Noziere and Esteve 2007 in full (doi 10.1016/j.atmosenv.2006.10.001). If it already reports band positions and
cross sections for these products in 75 to 96 wt% acid, steps 2, 3 and 5 may already be partly done.

## Update (2026-12-17): published lab bands
Aldol products in 75 to 76 wt% H2SO4 already show bands at about 270, 365 and 458 nm (Casale et al. 2007; Van Wyngarden
et al. 2015). With those positions the MESSENGER fit gives rms 0.0337, comparable to FeCl3 + SO2 (Amendment 14), with
the 458 nm band at 2 to 3% of the 365 nm band. Revised priorities: (1) measure molar absorptivities of the 365 and
458 nm products (no source gives them); (2) identify which chain length makes the 365 nm band (Woodward assignment vs
protonated trienal); (3) measure how the 458/365 ratio grows with time, acid strength and temperature, since Venus
needs it under about 0.04; (4) steps 6 and 7 (SO2 and light) unchanged.

## Update (2026-12-19): two experiments to run first, with registered predictions

Estimates behind these predictions: formaldehyde/glycolic_cold.py, formaldehyde/out/dye_eps_glycolic_cold.json
(post hoc estimates, not results).

### Experiment 1: how strongly the dye absorbs
Before measuring: the only measured anchor is protonated crotonaldehyde in H2SO4, 20,400 per M per cm at 256 nm.
Scaled by the computed oscillator strengths (n=1 0.64, n=2 1.08, n=3 1.52), the protonated dienal (n=2) should give
about 35,000 and the trienal (n=3) about 49,000; band-width conversion of the computed strengths gives 39,000 to
74,000. At these values the droplets need 0.017 to 0.037 M of dye, or 0.14 to 0.22 M of carbon: 1,000 to 1,600
times the 0.14 mM modelled inventory. So the measurement can move the inventory gap by a factor of about 2 at most.
It matters more for the spectral fit (P1 to P7) and for the flux budget (Amendment 21).
Procedure: steps 1 to 3 above, with trans,trans-2,4-hexadienal and 2,4,6-octatrienal in 75, 85 and 96 wt% H2SO4 at
250, 270 and 300 K, 1e-5 to 1e-4 M, 10 mm path, three concentrations, spectra within 60 s of mixing (before aldol
growth). Report peak position, peak strength and band width (cm-1).
Registered predictions:
- E1a: peak strength of the n=2 cation between 20,000 and 70,000 per M per cm.
- E1b: peak strength of the n=3 cation between 30,000 and 100,000.
- E1c: the ratio n=3 / n=2 between 1.1 and 1.8 (computed 1.41).
Fails if outside. A value under 20,000 for the band at 365 nm raises the carbon need above 0.3 M and makes the dye
reading harder; a value over 100,000 would need a structure other than these cations.

### Experiment 2: glycolic acid in cold acid (route A)
Question: does formaldehyde plus CO, through glycolic acid, ever give a sharp band near 365 nm, or only tar?
Timing estimate: Spacek et al. report colour after weeks at room temperature and hours at 100 C (10 to 100 mM,
85 wt%). An Arrhenius line through those points (activation energy 24 to 72 kJ/mol) gives 45 days to 20 years at
250 K, 26 days to 3.7 years at 263 K, and 13 days to 6 months at 280 K. Upper-cloud droplets last about 30 days to
1 year. So at cloud-top temperatures colour may form too slowly, and at the sub-millimolar levels expected on Venus a
second-order step would be 10 to 1,000 times slower still.
Procedure:
1. 0.1, 1 and 10 mM glycolic acid (13C-2 labelled for one set) in 75, 85 and 96 wt% H2SO4, sealed under 100 ppm CO
   in CO2, at 250, 270 and 300 K, dark and under a Venus-like UV-blue lamp. 120 days.
2. Parallel run: 1 mM paraformaldehyde under 1 bar CO (the full route A).
3. Spectra 200 to 800 nm, 10 mm and 50 mm paths, at 1, 3, 7, 14, 30, 60 and 120 days. Fluorescence with 365 and
   440 nm excitation. 13C NMR at 30 and 120 days to see which carbon becomes the chromophore.
4. Score each spectrum: (a) a resolved band peaking at 340 to 390 nm with half width under 80 nm; (b) the absorbance
   ratio at 455 nm to 375 nm (Venus needs under 0.042); (c) the share of carbon converted (from NMR), and from it the
   strength per carbon atom.
Registered predictions:
- E2a: at 300 K and 10 mM, colour appears within 60 days (from the timing estimate). Fails if no absorbance above
  0.01 per cm at 375 nm by day 60.
- E2b: at 250 K, colour formation is at least 10 times slower than at 300 K.
- E2c (the main question): the products show a resolved 340 to 390 nm band with 455/375 under 0.042 at some time
  point. My expectation is that this fails (the hot runs gave broad tar), but low conversion at low temperature has not
  been looked at.
- E2d: light speeds colour formation at 250 K by at least 3 times. If it does, the timing estimate above is not the
  limit on Venus.
Decision: route A stays a candidate only if E2c passes. If E2c fails and E2a passes, route A makes a tar that does
not match Venus. If E2a fails too, route A is too slow at cloud temperatures, unless E2d passes.
