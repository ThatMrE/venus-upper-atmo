# Akatsuki radio occultations (item 5)

**Availability.** Public at JAXA DARTS, no login:
- https://data.darts.isas.jaxa.jp/pub/pds3/vco-v-rs-3-occ-v1.0/ holds L2 Doppler and signal level (84 passes).
- https://data.darts.isas.jaxa.jp/pub/pds3/vco-v-rs-5-occ-v1.0/ holds L3 bending and refractivity, and L4 T(p) profiles (137 profiles, 2016-03-03 to 2024-04-24).

X band only (8.4 GHz). There is no S band, so the two-band vapor/SO2 split done for Venus Express is not possible.

**The gap.** The L3 SIGNAL_LEVEL column is invalid (-9.999) in every file, so the archive offers no absorption profile. 01_absorption.py rebuilds it:
- From L2, the signal level and the geometric impact parameter P (the DISTANCE column).
- From L3, the true impact parameter a = n r.
- Defocusing phi = (a/P) da/dP, then A_X = -10 log10(S / S0 / phi).

**Run** (after downloading L2, L3 and L4 into separate directories):
- `python3 -I 01_absorption.py l2dir l3dir l4dir absorption.json > absorption.log`
- `python3 -I 02_summary.py absorption.json summary.json`

**Results**
- 99 profiles were built. 69 pass the above-cloud check: mean |A| < 0.5 dB at 65 to 80 km. Across all 99 the mean is -0.29 dB with sd 3.8 dB, because a few profiles are bad.
- Limb-path X absorption, median of profiles, with the 16 to 84% range:

  | Altitude (km) | \|lat\| < 30 (n 39) | \|lat\| 30 to 60 (n 22) | \|lat\| > 60 (n 8) |
  |---|---|---|---|
  | 51 to 54 | 1.29 [0.69, 2.18] dB | 1.04 dB | 1.28 dB |
  | 48 to 51 | 3.17 [2.49, 4.86] dB | 2.54 dB | 1.33 dB |
  | 45 to 48 | 8.76 [6.20, 12.44] dB | 7.03 dB | 3.29 dB |
  | 42 to 45 | 14.8 dB | 15.1 dB | 13.5 dB |

- Venus Express 0112 ingress (polar, 2007, our pipeline) gave 0.76, 1.41, 2.55 and 7.2 dB in the same bins, close to the Akatsuki polar values. Low latitudes absorb about twice as much at 45 to 51 km, which fits more H2SO4 vapor and a deeper cloud base at low latitude.
- By year (48 to 51 km, all latitudes): 2016 3.0, 2017 2.7, 2018 3.3, 2019 3.2 (n 2), 2020 1.9, 2021 3.6, 2022 3.0, 2023 6.3 (n 5), 2024 4.8 (n 1) dB. With n of 1 to 12 and latitude mixing, there is no clear trend except the 2023 rise, which rests on 5 profiles.

**Limits.**
- Absorption is not converted to vapor. That needs CO2 and SO2 removal on each retrieved T(p), as in Venus Express scripts 18 and 31, plus the Akins et al. H2SO4 law. It is the next step.
- Defocusing uses a local linear derivative. Errors of about 0.3 to 1 dB at the cloud base are likely.

**Vapor (03_vapor.py).** The Venus Express absorption model (CO2 collision-induced, SO2 150 ppm below the clouds, and the H2SO4 vapor shape of 18_expected.py, Akins et al. laws) runs on each profile's own L4 T(p). The vapor peak q is fitted to the 48 to 51 and 45 to 48 km bins of the 69 profiles that pass the check.
- Results:
  - |lat| < 30: median 23 ppm (16 to 84%: 13 to 40), n 34.
  - 30 to 60: 16 ppm (2 to 28), n 17.
  - Polar: about 0 ppm (n 4).
- CO2 plus SO2 explains only 2.0 dB of the 3 to 4 dB measured at 48 to 51 km, and 2.9 dB of the 8 to 12 dB at 45 to 48 km.
- Caveats:
  - Both bins lie above the model's vapor peak (40 to 44 km), so q is an extrapolation along an assumed shape.
  - Any cloud-base absorption by droplets, which is small at X band, is folded in.
  - The low-latitude values are about 4 times the 2008 to 2012 Venus Express polar median (5.3 ppm). Polar Akatsuki is lower than Venus Express, but n is 4.
- Read this as "low latitudes carry several times more sub-cloud acid vapor than the poles" rather than as precise ppm.
