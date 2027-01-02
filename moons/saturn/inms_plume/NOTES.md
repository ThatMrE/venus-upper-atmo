# Enceladus plume gas in Cassini INMS: results

Rules: [`PREREGISTRATION.md`](PREREGISTRATION.md), committed 2027-01-02 before any science file was downloaded,
with five dated amendments (each explains what had been seen and why the rule changed). Code: `01_fit.py` (fits),
`02_affinity.py` (S4), `03_figure.py`, `04_model_comparison.py` (S5). Numbers: `results/*.json`. Data: PDS PPI CO-S-INMS-3-L1A-U-V1.0.

![INMS results](inms_plume.png)

## Summary

| Test | Result | Verdict |
|---|---|---|
| S0 Titan T5 control | CH4/N2 2.47% (2.43 to 2.51%), H2/N2 0.18% | Pass (rule: 1 to 4% and 0.1 to 1%) |
| S1 H2/H2O, E21 open source | 1.34% (1.03 to 1.72%) | Overlaps Waite 2017 (0.4 to 1.4%), at its top edge |
| S1 CO2/H2O, E21 open source | 0.26% (0.21 to 0.33%) | Overlaps Waite 2017 (0.3 to 0.8%), at its bottom edge |
| S1 CH4/H2O, E21 closed source | 0.33% (0.23 to 0.50%) | Overlaps Waite 2017 (0.1 to 0.3%) |
| S2 wall-made H2 | closed/open H2 ratio in the same flyby: 6.2 (about 3 to 13) | Confirmed (rule: above 2) |
| S3 extra species | propene (C3H6) passes on E14 only (delta BIC 16, 4.2 sigma); delta BIC above 10 but under 3 sigma on E21 and E18; nothing else passes on any flyby | Tentative propene; no PH3, H2S, DMS, CH3SH, acetic acid, methanol or formaldehyde |
| S4 methanogenesis affinity | 47 to 126 kJ/mol | Same as Waite 2017 (50 to 120) |
| S5a model comparison control (their data, standard scenario) | 165 of 165 matching simulations are "inhabited" | Pass: reproduces Affholder et al. 2021 |
| S5b model comparison, our E21 ratios, standard scenario | 38 of 38 matching simulations are "inhabited"; random forest 1.00 | Favours the methanogen model, as the paper found |
| S5b model comparison, our E21 ratios, higher hydrothermal CH4 | 58 of 94 inhabited (0.62), 30 habitable but empty, 6 uninhabitable; random forest 0.72 | Still favours methanogens, but abiotic models now match a third of the time |

Ranges are 16th to 84th percentiles of 1,000 bootstrap resamples over mass scans.

## What this means

1. The Cassini open-source numbers reproduce. An independent fit from the raw L1A files, with the flight
   calibration table and NIST fragmentation patterns, lands inside the published ranges for all three gases.
2. The instrument makes H2. In the same E21 pass the closed source reads 8.4% H2 against 1.3% in the open source,
   and the E14, E17 and E18 closed-source passes read 2.5 to 4.5%. Any H2 number from the closed source is mostly
   wall chemistry. This is why Waite 2017 used the open source, and it is now a measured nuisance term.
3. The energy is there; the test for life is not. The affinity for methanogenesis stays at about 50 to 120 kJ/mol.
   That says microbes like Earth's methanogens could live on this chemistry. It says nothing about whether they do:
   the model comparison below asks the next question.
5. The model comparison (S5, Amendment 6) reuses the simulation tables of
   [Affholder et al. 2021](https://doi.org/10.1038/s41550-021-01372-6) (code: gitlab.com/antonin.affholder/enceladus_bayesian_methanogenesis,
   MIT licence; only its plain-text tables were read, its code was not run). Our ratios narrow the H2:CH4 range to
   2.1 to 7.5 (theirs 1.3 to 14) and put both escape fluxes higher. Under the authors' standard assumptions every
   simulation that matches comes from the methanogen model, so the reanalysis keeps their conclusion. Under their
   "more hydrothermal methane" assumption, abiotic models match 38% of the time. So the answer rests on how much
   methane rock-water chemistry can make on its own, which nobody has measured for Enceladus. This is a model
   comparison under the authors' assumptions, with P(inhabited | habitable) = 0.5 built in. It is not a detection
   of life.
4. Propene is the one tentative extra. It is needed on one of four flybys at the pre-registered bar and close on
   two more. Peter et al. 2024 also reported C3H6. Nine species were tried, so one pass is what chance gives about
   once in several tries; treat it as a lead, not a detection.

## Limits

- Sensitivities for species without NIST cross sections (HCN, CH3OH, H2CO, PH3, CH3SH, DMS, CH3COOH) carry a
  factor-2 systematic (Amendment 1).
- CO and N2 share mass 28. The fit puts all of it in CO (N2 = 0), and closed-source CO is also partly wall-made.
- No ram-pressure or velocity correction is applied. Ratios within one mode and pass are unaffected; absolute
  densities are not reported.
- The fit residuals at masses 4, 6, 7, 23, 48 and 53 are negative: the background there exceeds the plume window.
  These masses carry no species in the fit sets.

## S6: per-flyby posteriors for propene (Amendments 7 to 10)

Script: `05_posterior.py`. Results: `results/S6_posterior.json`, `results/S6b_titan.json`, `results/k_test.json`.
The model adds a pattern-error term (f) and uses nested sampling for the evidence. 40 null and 20 injection
simulations ran per flyby: first with pattern error 0.2, then rescaled to the real f, as registered.

| Flyby | Propene ln BF | BF | False-alarm p | Injections found (sd 0.2 / rescaled) | Rule says |
|---|---|---|---|---|---|
| E14 | 3.53 | 34 | 0.024 (no null above -3.4) | 11 / 10 of 20 | supported |
| E17 | 1.40 | 4 | 0.024 | 2 / 2 of 20 (blind) | not supported |
| E18 | 4.08 | 59 | 0.024 | 3 / 9 of 20 (blind) | supported |
| E21 | 2.96 | 19 | 0.024 | 0 / 0 of 20 (blind) | not supported |

Joint: the sum of ln BF is 12.0. The highest of 40 null sums is -17.4 (-18.4 rescaled).
With R = 0.001 the propene ln BF values are 4.8, 3.8, 6.0 and 4.0.

**Controls: two of three failed, so under Amendment 7 the verdict is not read.**
- C1 Titan failed in S6 (CH4/N2 0.99%, H2/N2 1.45%) and again in S6b with isotopologues added (4.0%, 3.8%).
  The K-test (Amendment 10) was inconclusive. The counter scale at Titan's brightest masses cannot be fixed from
  these data. The fragment ratio says mass 28 is low by about 1.6 times.
- C2 coverage failed: 57.5% (59.4% rescaled), against the 60% needed. The posteriors are slightly overconfident.
- C3: only E14 can see propene at the E14 level. E17, E21 and (at sd 0.2) E18 are blind.

If the controls had passed, the registered wording would be "propene is supported in the INMS plume spectra", and
unit mass resolution could not tell propene from other C3 species with the same main fragments (masses 39 to 42).

**Why the null test is weak (written after the results).** Every null ln BF is negative: the median is about -6,
and no null in 480 simulations reached 0. But the real data give positive ln BF for many added species, not only
propene. CH3SH gives ln BF 111 to 311 and DMS 37 to 308 on every flyby, and O2 gives 10 on E17. These large values
mean the real spectra have structure that the base model does not have (most likely at masses 45 to 62), and any
species with peaks there takes up some of it. The nulls are drawn from the base model, so they have no such
structure. So p = 0.024, the smallest value 40 nulls allow, tests "propene against a perfect base model". It does
not test "propene against the other things that could fill the same misfit". The propene signal is real in the sense
that something near masses 39 to 42 is better fit with propene than without. What that something is stays open.
