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
