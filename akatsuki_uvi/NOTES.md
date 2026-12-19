# Akatsuki UVI 283 nm against 365 nm (items 4 and 5)

**Data.** JAXA DARTS, no login:
- Calibrated radiance (L2b) comes from vco-v-uvi-3-cdr-v1.0 (vcouvi_1001 to 1007).
- Geometry comes from vco-v-uvi-3-sedr-v1.0 (vcouvi_2001 to 2007).
- From orbit 126 (September 2019) on, the radiance files are v20 while the geometry files stay v10, and not every image has geometry.

**Sample.** picks.txt lists 32 orbits spread across the volumes. In each, the first 283/365 pair taken 3 to 4 min apart is used. 14 pairs from December 2015 to June 2021 have enough disc overlap; the rest show too small a lit disc.

**Run**
- `01_fetch_pairs.sh picks.txt dir`
- `python3 -I 02_pair_analysis.py dir TSIS_HSRS.csv uvi_pairs.json > uvi_pairs.log`

**Method.**
- I/F/mu0 uses the TSIS-1 HSRS irradiance under 14 nm filters, keeping only incidence and emission < 60 deg and phase < 90 deg.
- Pixels go onto a 2 x 2 deg latitude-longitude grid.
- Contrast is each cell's value relative to the zonal median at its latitude.

**Results.**
- **The two bands darken together.**
  - 12 of 14 pairs have contrast correlation r 0.64 to 0.94, median 0.80.
  - The 283 nm contrast is about 1.2 times the 365 nm contrast (median orthogonal slope 1.17, range 0.5 to 2.0).
  - The two outliers (2015-12-07, 2017-02-09) have large 283 nm scatter, probably calibration or stray light in the early mission.
- **Band ratio by latitude, I/F 283 / I/F 365** (median of the pairs; it is lowest near the equator):

  | Latitude | -55 | -35 | -15 | 5 | 25 | 45 |
  |---|---|---|---|---|---|---|
  | Ratio | 0.66 | 0.64 | 0.57 | 0.56 | 0.59 | 0.63 |

- **Over time**, the equatorial ratio ranges from 0.47 to 0.66 (2015 to 2021) with no monotonic trend. The equatorial 365 nm I/F/mu0 is 0.21 to 0.40, and it rises at low phase angle, so photometry is not fully removed.

**Reading.**
- The 283 nm darkening is spatially tied to the 365 nm absorber.
- The 283/365 ratio falls toward the equator, so either SO2 and the absorber rise together in low-latitude upwelling, or the absorber's 283/365 band shape changes with latitude.
- Two images cannot separate these. Separating them needs a third band, or SO2 measured independently (SPICAV, or the 2026 reanalysis).
- This is the band-shape map that VIRTIS was meant to give, but with two bands only.

**Limits.**
- Lambert normalisation only.
- One pair per orbit.
- No archive pairs after October 2021 fall in the sample (r0199 is the last orbit in vcouvi_1007).
