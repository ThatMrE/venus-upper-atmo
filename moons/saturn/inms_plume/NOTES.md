# Enceladus plume gas in Cassini INMS: results

Rules: [`PREREGISTRATION.md`](PREREGISTRATION.md), committed 2027-01-02 before any science file was downloaded,
with five dated amendments (each explains what had been seen and why the rule changed). Code: `01_fit.py` (fits),
`02_affinity.py` (S4), `03_figure.py`. Numbers: `results/*.json`. Data: PDS PPI CO-S-INMS-3-L1A-U-V1.0.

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

Ranges are 16th to 84th percentiles of 1,000 bootstrap resamples over mass scans.

## What this means

1. The Cassini open-source numbers reproduce. An independent fit from the raw L1A files, with the flight
   calibration table and NIST fragmentation patterns, lands inside the published ranges for all three gases.
2. The instrument makes H2. In the same E21 pass the closed source reads 8.4% H2 against 1.3% in the open source,
   and the E14, E17 and E18 closed-source passes read 2.5 to 4.5%. Any H2 number from the closed source is mostly
   wall chemistry. This is why Waite 2017 used the open source, and it is now a measured nuisance term.
3. The energy is there; the test for life is not. The affinity for methanogenesis stays at about 50 to 120 kJ/mol.
   That says microbes like Earth's methanogens could live on this chemistry. It says nothing about whether they do:
   the abiotic-versus-biotic model comparison (Affholder et al. 2021) was not run in this session, as Section 5 of
   the pre-registration allows.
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
