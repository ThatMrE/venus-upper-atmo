# SOIR 3.4 µm C-H residual test

The question: is there organic C-H absorption (2850 to 2960 cm-1) in the upper-haze aerosol extinction measured by Venus Express SOIR, beyond what sulfuric acid droplets produce?

## Data

- PSA archive: https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/SPICAV-SOIR/
  - Level 3 volumes used: V5.0, EXT1 to EXT3 V5.0, EXT4 V2.0.
  - CALIB files: AOTF_TF_BINNING16, AOTF_F_WN.
- The order inventory comes from the INDEX.TAB files. 762 occultations exist, and 255 of them include an order from 127 to 136 with at least 2 orders recorded.
  - That gives 1,019 order files, compressed to npz in the scratchpad (soir_npz).
- File format: 679 fields per row.
  - The pixel to wavenumber relation is nu = order × polyval(PIXWN, pixel).
  - Rows whose transmittance is NULL are skipped. In the binning 12 files, a NULL in ERROR_ALT is allowed.

## Scripts

| File | Purpose |
|---|---|
| soir_fetch.sh | Downloads each occultation's order files, extracts them, deletes the raw TAB files. Usage: `soir_fetch.sh list rawdir npzdir` |
| soir_extract.py | Turns TAB files into compact npz arrays (alt, bin, lat, lon, lst, aotf, pixwn, T, DT) |
| soir_mie.py | Own BHMIE Mie code (scalar and vectorized), a lognormal extinction table, and a reader for the Palmer and Williams n and k tables |
| soir_model.py | Acid index plus organic C-H Lorentz bands (2924, 2853, 2958, 2872 cm-1; peak k 0.26, 0.17, 0.10, 0.06 for pure alkane; estimates) |
| soir_ch_test.py | Continuum extraction, leave-one-out acid-only residuals, the f fit, and injection and recovery. Settings: env SOIR_WIN (order window), SOIR_FIXR (fixed rg in µm), SOIR_DZ (altitude step); arguments wt and sg |
| soir_ch_band_excess.py | Smooth baseline through the off-band held-out residuals; on-band excess converted to f, with a bootstrap over occultations |
| soir_ch_figure.py | Four-panel figure (soir_ch_test.png) |
| results/ | Summary JSON files and the run logs |

Run Python with `-I`, from a directory outside the data, with the data paths passed as arguments.

## Method

1. Continuum per spectrum: a quadratic in pixel over pixels 30 to 289, with points more than 2.5 sigma above the fit clipped as gas lines. The order-mean continuum tau is the aerosol extinction.
   - Rows are kept when 0.05 < mean T < 0.97.
   - Altitudes run from 60 to 115 km in 1 km steps.
2. Model: Mie extinction of lognormal acid droplets (sigma_g 1.3).
   - Every order is mixed with orders n-4 to n+4 through the AOTF transfer function. The AOTF FWHM is about 24 cm-1, close to the order spacing of 22.4 cm-1.
3. Leave one order out:
   - Fit acid only to the other orders at the same altitude and occultation.
   - Predict the held-out order.
   - Residual = ln(observed / predicted).
4. Band excess:
   - Take the median residual per occultation and order (65 to 110 km), then the median per order across occultations.
   - Fit a quadratic baseline in wavenumber through the off-band orders (124 to 127 and 133 to 137).
   - Compare orders 128 to 132 with it. The expected organic pattern goes through the same baseline step.

## Results

| Variant | Occultations | On-band excess | f (95% bootstrap range) | f upper 95% |
|---|---|---|---|---|
| 75%, rg 0.3 µm fixed (main) | 72 | -0.032 ± 0.019 | -0.089 (-0.205 to -0.004) | -0.026 |
| 75%, rg 0.15 µm | 72 | -0.034 ± 0.021 | -0.094 (-0.213 to 0.004) | -0.009 |
| 75%, rg 1.0 µm | 72 | -0.020 ± 0.013 | -0.048 (-0.121 to 0.026) | 0.015 |
| 84.5%, rg 0.3 µm | 72 | -0.045 ± 0.015 | -0.110 (-0.207 to -0.034) | -0.047 |
| 75%, rg free (needs 3 orders) | 14 | -0.021 ± 0.041 | -0.046 (-0.209 to 0.117) | 0.093 |
| All orders, rg free | 255 | not usable | not usable | not usable |

- **Expected signal.** For f = 0.10, after the baseline step, the on-band mean excess is +0.026 and order 130 is +0.046.
- **Injection and recovery.** Injecting f into the real data and refitting gives a recovery slope of 0.93 to 0.98 across variants.
- **Wide range.** Across 2,400 to 4,400 cm-1, the one-mode acid model misses held-out orders by 20% to more than a factor of 2. This matches the bimodal haze reported by Wilquet et al. 2009 and 2012.
- **Conclusion.**
  - No C-H excess; the on-band orders sit about 3% below the baseline in every variant.
  - The formal limit is f < 0.015 at 95% (most permissive size).
  - If the on-band deficit is acid-model error that cancels a real band, f could reach about 0.1 to 0.2.
  - The 2900 cm-1 acid band uses room-temperature constants, so cold-acid constants and a two-size haze are the next step.

## Caveats

- Only the upper haze (65 to 110 km) is tested, never the cloud deck.
- Only hydrocarbon-like C-H is tested; polar or sulfonated organics have weaker bands.
- The C-H band strengths are estimates.
- The AOTF centre comes from the mean binning-4 frequency to wavenumber relation; no binning-16 coefficients are given.
- Per-pixel blaze is ignored, on the assumption that it cancels across adjacent orders.
- Order files with an A or B suffix (for example 130A) keep only the first file.

## Refit: cold acid and two-size haze

- **Optical constants.** HITRAN aerosol archive, https://lweb.cfa.harvard.edu/hitran/HITRAN2012/Aerosols/ascii/:
  - Myhre et al. 2003: 76% at 203, 213 and 233 K.
  - Tisdale et al. 1998: 80% at 215 K.
  - Niedziela et al. 1999: 72% at 220 K.
  - Biermann et al. 2000 goes only to 64% at cold temperatures, so it was not used.
  - soir_acid_nk.py reads all of these formats. soir_model.index accepts 'file::column', for example 'myhreh2so4set2.dat::rnw76t213'.
- **Cold versus warm acid.**
  - Cold acid has k about 0.21 near 2900 cm-1, against 0.16 for Palmer and Williams 75% at room temperature.
  - The cold band falls off faster above 2900 cm-1.
- **Two-size haze.** Set by SOIR_MODES=r1,r2 (lognormal, sigma 1.3). Each mode is normalised to unit extinction at 3000 cm-1.
  - The second fit parameter becomes the logit of the large-mode extinction share.
  - SOIR_FIXR then fixes that share (0.3, 0.6 or 0.9).
- **Runs.** run_cold.sh (set SCRATCH first). Results are in results_cold/ and the figure is soir_ch_test_cold.png.

| Variant (window 124 to 137, 72 occultations) | On-band excess | f | f upper 95% |
|---|---|---|---|
| Myhre 76% 213 K, modes 0.2/0.8, share 0.6 (main) | -0.029 ± 0.014 | -0.093 | -0.013 |
| same, share 0.3 | -0.032 ± 0.014 | -0.101 | -0.037 |
| same, share 0.9 | -0.030 ± 0.016 | -0.111 | -0.002 |
| Myhre 76% 203 K | -0.032 ± 0.015 | -0.105 | -0.008 |
| Myhre 76% 233 K | -0.028 ± 0.014 | -0.087 | -0.021 |
| Tisdale 80% 215 K | -0.036 ± 0.016 | -0.127 | -0.008 |
| Niedziela 72% 220 K | -0.017 ± 0.014 | -0.054 | 0.011 |
| Palmer and Williams 75% warm, two sizes | -0.029 ± 0.013 | -0.098 | -0.025 |
| Myhre 213 K, modes 0.15/0.6 | -0.030 ± 0.014 | -0.093 | -0.016 |
| Myhre 213 K, modes 0.25/1.0 | -0.028 ± 0.014 | -0.090 | -0.009 |
| Myhre 213 K, free share (14 occultations, 3 or more orders) | -0.018 ± 0.069 | -0.051 | 0.143 |

- **The deficit does not depend on where or how it is measured.** Main variant, on-band excess:
  - By altitude: -0.032 at 65 to 80 km, -0.023 at 80 to 95 km, -0.024 at 95 to 110 km.
  - By latitude: -0.027 above 60°, -0.019 below 60°.
  - By detector bin: -0.027 for bin 1, -0.035 for bin 2.
  - This points to an order-dependent instrument effect. The leakage test below rules out the AOTF side-order weights.
- **Wide range (all orders, two sizes, cold acid).**
  - Most held-out orders fall within about 40% (ln 0.4).
  - Orders 121 to 133 run low and 145 to 156 run high; orders 148, 153, 165 and 166 are off by a factor of 1.6 to 9.
  - The f fit runs to its bounds there, and the recovery slope is 0, so the wide sets are still not usable for f.
- **Injection and recovery.** Recovery slope 0.91 to 0.99 in the windowed variants.
- **Conclusion.**
  - The formal limit is f < 0.011 (95%, most permissive variant).
  - The roughly 3% on-band deficit survives every acid and size model.
  - If an unidentified depression were cancelling a real band, f could still reach about 0.1 to 0.2.

## Leakage tests (item 1)
- **Ghost-line regression (soir_leakage.py).** Regress each pixel's gas-line residual on the same-pixel residual shifted to the neighbouring orders. On the four-occultation subset the fitted scales were 0.19 to 2.7 between occultations and bins, with small formal errors. Not usable: HCl R-branch spacing (about 20 cm-1) is close to the free spectral range (22.4 cm-1), so a pixel's own lines and its ghosts coincide.
- **Leakage scaling (run_leak.sh, SOIR_LEAK).** Main variant (Myhre 76% 213 K, modes 0.2/0.8, share 0.6), side-order AOTF weights multiplied by L and renormalised. Results in results_leak/.

| L | On-band excess | f | f upper 95% |
|---|---|---|---|
| 0.25 | -0.0290 ± 0.0132 | -0.094 | -0.020 |
| 0.5 | -0.0290 ± 0.0141 | -0.094 | -0.017 |
| 1 (main) | -0.029 ± 0.014 | -0.093 | -0.013 |
| 2 | -0.0287 ± 0.0142 | -0.091 | -0.011 |
| 4 | -0.0288 ± 0.0143 | -0.091 | -0.006 |

- **Conclusion.** The band excess is insensitive to the leakage weights over a factor of 16: the neighbouring orders carry nearly the same acid continuum. Leakage as modelled does not explain the deficit. Remaining candidates: order-dependent transmittance calibration or wavenumber scale at orders 128 to 132.

## Extinction near 3.0 um against Wilquet et al. 2012 (item 1)
- soir_ext30.py: orders 148 to 150, slant opacity from the median transmittance (pixels 100 to 220), exponential fit over 74 to 90 km. Output results_ext30/soir_ext30.json.
- |lat| < 30: beta(80 km) 4.2e-3 km-1 (10 to 90%: 2.5e-3 to 8.7e-3), slant opacity 1 at 82.9 km, n 43.
- 30 to 60: 4.8e-3 km-1, opacity 1 at 83.0 km, n 22.
- |lat| > 60: 4.2e-4 km-1 (2.5e-4 to 6.8e-4), opacity 1 at 71.3 km, n 109.
- Wilquet et al. 2012: 1.3e-3 to 5.5e-3 km-1 at 80 km near the equator, at least 10 times lower at the poles; opacity 1 at 82 km (equator) and 73 km (pole). Agreement within the spread. The absolute calibration at 3.0 um is consistent with the team's, so the C-H deficit is not a gross transmittance error at these orders. The team published nothing at 3.4 um.
