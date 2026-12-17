# Amendment 15: published in situ numbers (Vega SO2, NH3, cloud Kzz, mode 3 settling)

Purpose: data extraction for a pre-registered test. No interpretation here. Every row gives the number, the
altitude, the method and the exact source.

Tags:
- [V] read in the source text or a table of that source (this session).
- [F] read off a figure (precision stated).
- [S] secondary citation (the cited primary paper was not read; the secondary source is named).
- [S-notes] value carried over from an earlier project note (`so2_depletion.md` or `sulfur_h2_nh3_cloud_level.md`),
  where it was read in a prior session; not re-read today.

Compiled 2026-12-17.

---

## 1. SO2 in situ (Vega ISAV, Pioneer Venus, Venera)

### 1a. Bertaux et al. 1996 (primary abstract)

Bertaux, J.-L., Widemann, T., Hauchecorne, A., Moroz, V. I., Ekonomov, A. P. (1996), VEGA 1 and VEGA 2 entry probes:
An investigation of local UV absorption (220 to 400 nm) in the atmosphere of Venus (SO2, aerosols, cloud structure),
J. Geophys. Res. 101(E5), 12709 to 12745, doi:10.1029/96JE00466.
Abstract read via Crossref: https://api.crossref.org/works/10.1029/96JE00466 [V]. Full text not accessible
(Wiley 403). So no table of the full profile was read from the primary paper.

Verbatim abstract numbers [V]:
- Measurements "from 62 km of altitude down to the ground", vertical resolution "60 to 170 m".
- "Three layers of absorbing material, called b, c, and d, are identified in the data of both ISAV 1 and 2 in the
  altitude range 49 to 43 km. The higher layer b is inside the lower cloud identified by the nephelometer of Pioneer
  Venus, while the two other layers are well below the lower cloud boundary as measured by Pioneer Venus."
- "The SO2 profile (from 60 km down to 10 km) is characterized for ISAV 1 by a double peak of the mixing ratio
  (150 ppmv at 51.5 km, 125 ppmv at 42.5 km) separated by a deep trough at 30 ppmv at 45.6 km. For ISAV 2 there is a
  single peak at 43 km."
- "Both SO2 profiles are quite compatible with recent ground based measurements, showing 130 +/- 40 ppmv in the
  altitude range of 35 to 45 km [Bezard et al., 1993]."
- "Below the clouds the measured SO2 mixing ratio decreases steadily on both probes, down to 25 +/- 2 ppmv at 10 km for
  ISAV 1, which is lower than previously reported values from gas chromatograph measurements."
- "The variation of SO2 mixing ratio with altitude implies a strong vertical transport which is given as a function
  of altitude, showing the source and sink regions of SO2 from 10 to 60 km of altitude." (the flux profile itself was
  not accessible)
- Total SO2 column (0 to 60 km): "4 x 10^22 molecules cm-2 or 4.2 g cm-2, a factor of 5 below previous estimates".
- Calcite reaction rate used: 4.6e10 molecules cm-2 s-1 (Fegley and Prinn 1989), giving 27,000 years.
- Abstract does not give the ISAV 2 peak value; see 1b.

### 1b. Vega SO2 values at specific altitudes (secondary compilations)

| Probe | Alt (km) | SO2 (ppm) | Tag | Source |
|---|---|---|---|---|
| ISAV 1 | 51.5 | 150 (peak) | [V] | Bertaux 1996 abstract |
| ISAV 1 | 45.6 | 30 (trough) | [V] | Bertaux 1996 abstract |
| ISAV 1 | 42.5 | 125 (second peak) | [V] | Bertaux 1996 abstract |
| ISAV 1 | 10 | 25 +/- 2 | [V] | Bertaux 1996 abstract |
| ISAV 2 | 43 | 210 (single peak) | [S] | Vandaele et al. 2017 Icarus 295, 16, text p. 4 (accepted ms) |
| ISAV 1 / ISAV 2 | 52 | 150 / 65 | [S] | Vandaele 2017 Table 1 |
| ISAV 1 / ISAV 2 | 42 | 125 / 140 | [S] | Vandaele 2017 Table 1 |
| ISAV 1 / ISAV 2 | 22 | 38 / 38 | [S] | Vandaele 2017 Table 1 |
| ISAV 1 / ISAV 2 | 12 | 25 / 20 | [S] | Vandaele 2017 Table 1 |
| Vega 1 | 52 | 150 +/- 70 | [S-notes] | Rimmer et al. 2021 PSJ 2, 133, Appendix Table 4 |
| Vega 2 | 52 | 65 +/- 30 | [S-notes] | Rimmer 2021 Table 4 |
| Vega 1 | 42 | 125 +/- 50 | [S-notes] | Rimmer 2021 Table 4 |
| Vega 2 | 42 | 200 +/- 100 | [S-notes] | Rimmer 2021 Table 4 |
| Vega 1+2 avg | 52 | 107.5 +/- 42.5 | [S-notes] | Rimmer 2021 Table 4 |
| Vega 1+2 avg | 42 | 132.5 +/- 14 | [S-notes] | Rimmer 2021 Table 4 |
| Vega 1+2 avg | 22 | 38 +/- 3.8 | [S-notes] | Rimmer 2021 Table 4 |
| Vega 1+2 avg | 12 | 22.5 +/- 2.5 | [S-notes] | Rimmer 2021 Table 4 |
| ISAV 1+2 avg | about 52 | 108 +/- 60 | [S] | Mogul et al. 2025 JGR Planets 130, e2024JE008582, Table 5 |
| ISAV 1+2 avg | about 42 | 133 +/- 11 | [S] | Mogul 2025 Table 5 |
| ISAV 1+2 avg | about 22 | 38 +/- 0 | [S] | Mogul 2025 Table 5 |
| ISAV 1+2 avg | about 12 | 23 +/- 4 | [S] | Mogul 2025 Table 5 |
| ISAV 1 | about 41 to 7 | "about 120 to 24 ppm" | [S] | Mogul 2025 Sect. 4.1.3 text |

Vandaele 2017 text [V of the secondary]: "ISAV1 showed a double peak structure at 51.5 and 42.5 km (150 and 125 ppm SO2
respectively), while ISAV2 had a one peak profile (210 ppm at 43 km). Below 40 km both profiles exhibited the same
decrease of SO2 with decreasing altitude." Table 1 locates ISAV1 at 7.5 N and ISAV2 at 8.5 S, profiles "on 10 to 60 km",
1985. Note: ISAV 2 at 42 km is 140 ppm in Vandaele's table but 200 +/- 100 in Rimmer's table; the peak is 210 at 43 km.

Marcq et al. 2018 (Space Sci Rev 214:10, HAL insu-01656562) [V]: gives no Vega numbers at specific altitudes; it says
Bertaux 1996 "in situ SO2 retrievals from VEGA-1 and 2 entry probes have yielded significantly lower values than the
150 ppmv assumed from remote sensing below the clouds near 2.3 um ... and these lower values would not be compatible
with the pyrite buffer hypothesis." Marcq 2018 also quotes a model reference set "SO2 mixing ratio of 25 ppm" and a
constraint "5 ppmv <= q(SO2) <= 75 ppmv at 58 km" (line about Parkinson et al. model sensitivity) [V].

### 1c. ISAV 1 profile read off a figure (Mogul et al. 2025, Figure 3)

Mogul 2025 Figure 3 replots the ISAV 1 SO2 profile from Bertaux 1996 as "a percent of ... maximum reported mixing
ratios" (green dashed line). Conversion below assumes 100% = 150 ppm (the ISAV 1 maximum in the abstract); this
assumption is mine. Read precision: about +/- 5 percentage points (+/- 8 ppm) and +/- 0.5 km. Altitudes are as plotted;
the plotted trough (about 44.3 km) and second peak (about 41 km) sit about 1 to 1.5 km below the abstract altitudes
(45.6 and 42.5 km), so the plotted altitude scale may differ from Bertaux's.

| Alt (km, as plotted) | % of max | ppm (100% = 150) | Tag |
|---|---|---|---|
| 60.8 (top of curve) | 8 | about 12 | [F] |
| 56.5 | 44 | about 66 | [F] |
| 55.0 | 62 | about 93 | [F] |
| 53.1 | 93 | about 140 | [F] |
| 51.9 | 100 | 150 (peak) | [F] |
| 49.5 | 74 | about 110 | [F] |
| 47.1 | 44 | about 66 | [F] |
| 44.3 | 27 | about 40 (trough) | [F] |
| 42.2 | 81 | about 121 | [F] |
| 41.0 | 85 | about 128 (second peak) | [F] |
| 39.8 | 79 | about 118 | [F] |
| 32.5 | 44 | about 66 | [F] |
| 27.6 | 34 | about 51 | [F] |
| 21.6 | 26 | about 39 | [F] |
| 10.0 | 18 | about 27 | [F] |
| 7.3 (bottom of curve) | 17 | about 25 | [F] |

Where the decrease above the cloud base begins (ISAV 1): the plotted curve peaks at about 52 km and falls monotonically
upward to about 12 ppm at about 61 km [F]; i.e. the upward decrease starts at the 51.5 km peak [V for peak altitude].
ISAV 2 above 43 km: only "65 ppm at 52 km" [S, Vandaele table] is available; no ISAV 2 profile above 52 km was found.

Caveat recorded in the literature [V, Mogul 2025 Sect. 4.1.3, text]: "We also propose that the UV spectrometers
(ISAV 1 and 2) on Vega 1 and 2 (Bertaux et al., 1996) experienced a partial clog of the intake inlet beginning at about
52 km in the clouds." "These clogs caused about 4 and 6,000 fold decreases in SO2 (ISAV 1) and CO2 (LNMS),
respectively." "Nominal intake for ISAV 1 and 2 resumed by about 40 km." They also propose that the decrease toward the
surface (about 120 to 24 ppm from about 41 to 7 km) does "not represent a gradient in atmospheric SO2 gas" but
"over correction using too high of a reference light intensity". Mogul 2025 states the Vega altitude scales (Linkin et
al. 1986) differ from Seiff et al. by "<= 0.3 km and <= 0.9 km between about 35 and 60 km".

Lefevre, Marcq, Lefevre 2022 (Icarus 386, 115148; arXiv 2210.09240) [V]: "VeGa 1 and VeGa 2 entry probes measured SO2
between 60 km and the ground (Bertaux et al., 1996). Inside the convective layer, a strong non monotonic vertical
gradient was measured".

### 1d. Pioneer Venus and Venera SO2 (in situ)

| Instrument | Alt (km) | SO2 (ppm) | Tag | Source |
|---|---|---|---|---|
| PV LGC (Oyama 1980) | 22 (21.6) | 185 +/- 43 (1 sigma); +350/-155 (3 sigma) | [S] | Mogul 2025 Table 5; Vandaele 2017 Table 1 gives 185 +/- 43 at 22 km |
| PV LGC | 42 (41.7) | 176, errors +296/-0 (1 sigma), +2000/-0 (3 sigma) | [S] | Mogul 2025 Table 5 |
| PV LGC | 42 | "lower limit of 176 ppm" (Vandaele) vs "< 176" (Rimmer); also 324 +/- 148 listed by Rimmer | [S] / [S-notes] | Vandaele 2017; Rimmer 2021 Table 4 |
| PV LGC | 52 (51.6) | < 600 | [S] | Mogul 2025 Table 5; Vandaele 2017 |
| PV LNMS (Hoffman 1980) | 52 | < 10 | [S-notes] | Rimmer 2021 Table 4 |
| PV LNMS (Hoffman 1980) | 22 | < 300 | [S-notes] | Rimmer 2021 Table 4 |
| PV LNMS (original) | < 50 | < 500 | [S] | Vandaele 2017 Table 1 |
| PV LNMS reanalysis | 51.3 | 3 +/- 1 | [V] | Mogul 2025 Table 5 and text ("before aerosol capture") |
| PV LNMS reanalysis | 55.4 | 4 +/- 1 | [V] | Mogul 2025 text |
| PV LNMS reanalysis | 42.2 | 700 +/- 150 (after aerosol capture; authors say not atmospheric gas) | [V] | Mogul 2025 Table 5 |
| PV LNMS reanalysis | 36.8 | 2,500 +/- 500 (Table) / +/- 700 (text) | [V] | Mogul 2025 |
| PV LNMS reanalysis | 21.6 | 390 +/- 80 | [V] | Mogul 2025 Table 5 |
| PV LNMS reanalysis | 12.2 | 640 +/- 130 | [V] | Mogul 2025 Table 5 |
| Venera 12 GC (Gel'man 1980) | <= 42 | 130 +/- 35 | [S] | Mogul 2025 Table 5 (Rimmer lists 0 to 22 km, 130 +/- 35) |
| Venera 11 and 12 GC | < 42 | 130 +/- 60 | [S] | Vandaele 2017 Table 1 |
| Venera 14 UV photometer (Ekonomov 1983) | 57 to 50 | "increasing from 10 ppm at 57 km to 50 ppm at 50 km" | [S] | Krasnopolsky 2012 Icarus 218, 230, citing Krasnopolsky 1986 p. 152 (read in K12 text) |

Remote values quoted next to the in situ data in Mogul 2025 Table 5 [V]: VeRa 90 +/- 60 at 52 +/- 2 km (Oschlisniok
2021); PV orbiter based chemical model about 4 at 58 km (Winick and Stewart 1980); CFHT NIR 130 +/- 40 at 40 +/- 5 km
(Bezard 1993) and 180 +/- 70 at 45 +/- 7 km (Pollack 1993); VIRTIS-H 130 +/- 50 at 35 km and 190 +/- 34 at 35 +/- 5 km.

---

## 2. NH3 at 30 to 50 km (and limits above)

| Source | Alt (km) | Value | Kind | Method | Literature reliability note | Tag |
|---|---|---|---|---|---|---|
| Venera 8, Surkov, Andrejchikov, Kalinkina 1973 (Dokl. Akad. Nauk SSSR 213) | about 45 (about 2 bar) | 0.01% (100 ppm) | detection (tentative) | bromophenol blue indicator, colour change read by photoresistor | Petkowski 2024: "challenged as erroneous, due to the indicator's potential reactivity with sulfuric acid (Young, 1977)"; discarded by Goettel and Lewis 1974 on equilibrium grounds; Table: "Tentative detection" | [S] Petkowski et al. 2024 arXiv 2401.04708, Table 3 and text |
| Venera 8, same | about 32 (about 8 bar) | 0.1% (1000 ppm) | detection (tentative) | same | same | [S] Petkowski 2024 Table 3 |
| Venera 8, same | 44 to 32 | "between 0.01% and 0.1%" | detection (tentative) | same | Bains SI: indicator breakdown vs pH change cannot be separated | [S-notes] Bains et al. 2021 PNAS SI 6 |
| Venera 8, same | 30 to 45 | 100 to 1000 ppm | detection (tentative) | "color change of bromophenol blue in calcined silica gel" | Cleland and Rimmer: dismissed mainly for inconsistency with equilibrium; noted false positive concern from hot concentrated H2SO4 | [S] Cleland and Rimmer 2022, arXiv 2211.07786 |
| Venera 9 and 10 mass spectrometers (Surkov 1977) | 37 to 45 | < 0.05% (< 500 ppm) | upper limit | mass spectrometry | Petkowski: "consistent with tentative Venera 8 detection" | [S] Petkowski 2024 footnote 3 |
| PV LNMS reanalysis, Mogul et al. 2021 GRL 48, e2020GL091327 | 51.3 | no abundance given ("N/A" in Petkowski Table 3); m/z 17.026, 244 counts, assigned NH3 in italics (tentative) | detection (tentative, no value) | mass spectrometry, peak fitting | abstract: "potentially ammonia"; Petkowski: "tentative due to possible isobaric species" (13CH4+ dominant at that position because CH4 was a calibrant) | [V] abstract via Crossref; [S] Petkowski; [S-notes] counts |
| PV LGC (Oyama 1980) | 21.6 to 51.6 | no NH3 value or limit found | gap | gas chromatography | not found in any source read | n/a |
| Mogul et al. 2025 JGR Planets (LNMS/LGC aerosol reanalysis) | 51 to 48 capture zone | no NH3 discussion found (full text grep for NH3/ammonia: none) | none | evolved gas analysis reinterpretation | n/a | [V, absence] NTRS full text https://ntrs.nasa.gov/citations/20250009634 |
| Krasnopolsky 2012b, Icarus 219, 244 (DCl and NH3) | cloud top | < 6 ppbv | upper limit | ground-based IR spectroscopy | accepted limit; listed in Marcq 2018 Table 5 | [V] Marcq et al. 2018 Table 5 |
| Encrenaz et al. 2024, A&A 690, A304 | cloud top (paper places cloud top at 62 km) | < 0.3 ppbv (3 sigma, constant mixing ratio, disk integrated) | upper limit | IRTF/TEXES archival spectra near 951 cm-1 | | [S] abstract text via search snippet; A&A page 403 |
| Mahieux et al. 2024, Icarus 409, 115862 (SOIR) | about 65 (lower mesosphere) | < 0.2 ppbv (as cited by Encrenaz 2024) | upper limit | solar occultation IR | Petkowski cites "28.4 ppt" from "Mahieux et al. 2023" for the same instrument; not reconciled | [S-notes] and [S] Petkowski 2024 |

Model expectation, not a measurement: Bains, Petkowski, Rimmer, Seager 2021 (PNAS 118, e2110889118): required NH3 flux
"2.7 x 10^13 cm-2 sec-1" (1.1e11 t/yr); free NH3 vapour > 1 ppm expected over neutralised droplets [S-notes]. Petkowski
2024 text [V]: the above-cloud limits "are difficult to reconcile with the tentative in situ observations, unless the NH3
loss in the upper atmosphere is balanced by a constant production that is localized to the clouds and the stagnant haze
layer below (Bains et al., 2021a)."

---

## 3. Eddy diffusion Kzz at 45 to 60 km

Unit note: 1 m2 s-1 = 1e4 cm2 s-1. Values given in m2 s-1 in the source are converted.

| Source | Alt (km) | Kzz (cm2 s-1) | Method | Tag |
|---|---|---|---|---|
| Woo and Ishimaru 1981, Nature 289, 383 | about 60 | 4e4 ("40,000 sq cm/sec"); energy dissipation 20 cm2 s-3 (as printed "sq cm/sec"), temperature fluctuation dissipation 0.001 K2 s-1 | PV orbiter orbit 18 entry radio occultation scintillation, wind-shear turbulence assumed | [V] NTRS abstract https://ntrs.nasa.gov/citations/19810037941 |
| Woo, Armstrong, Kliore 1982, Icarus 52, 335 | 45 | 2e3 (0.2 m2 s-1) | PV radio scintillation | [S] Lefevre 2022 Table 1 |
| Blamont et al. 1986 (Vega balloons) | 54 | 1e7 (1e3 m2 s-1) | from balloon vertical winds of order 1 m s-1 | [S] Lefevre 2022 Table 1 |
| Vega balloons, Linkin et al. 1986 Science 231, 1420 | about 54 | vertical winds intermittent, peak 3 m s-1 (no Kzz given) | balloon displacement from float altitude | [V] NTRS abstract https://ntrs.nasa.gov/citations/19860046082 |
| Imamura and Hashimoto 2001, JAS 58, 3597 | 50 to 56 | 1e4 to 1e6 (1 to 1e2 m2 s-1) | microphysical cloud model | [S] Lefevre 2022 Table 1 (also Gao 2014) |
| McGouldrick and Toon 2007 | 50 to 57 | 1e4 to 1e7 (1 to 1e3 m2 s-1) | model, from evolving static stability | [S] Lefevre 2022 Table 1 |
| Krasnopolsky 2012, Icarus 218, 230 | below breakpoint he = 60 km (55 and 65 km in tests), down to 47 km | 1e4, constant | 1D photochemical model; constrained by haze profiles, Lane and Opstbaum 1983, Woo and Ishimaru 1981 | [V] |
| Krasnopolsky 2012 | 66 | 3e4 | same | [V] |
| Krasnopolsky 2015 as used by Dai et al. 2022 (arXiv 2207.10238) | 54 to 40 | "drops exponentially below 54 km to 2800 cm2 s-1 at 40 km" | 1D model choice | [V] Dai 2022 text |
| Bierson and Zhang 2020, JGR Planets 125, e2019JE006159 | convective layer, surface to 60 km (nominal) | 1e3 to 2e4 (0.1 to 2 m2 s-1 across scenarios) | 1D photochemical model fit to SO2 | [S] Lefevre 2022 Sect. 5 |
| Bierson and Zhang 2020 "Cloudkzz" | 45 to 65 | 1e3 | same | [S-notes] |
| Rimmer et al. 2021 | cloud layer | 1e2 to 1e4 tested (0.01 to 1 m2 s-1); trap values 5000, 1000, 500, 100 | 1D model | [S] Lefevre 2022; [S-notes] |
| Constantinou et al. 2025 (arXiv 2510.00973) | 45 to 65 | < 700 needed to match NO limits; nominal Rimmer profile average 1.5e4 in the relevant height range | 1D photochemistry vs NO constraints | [V] |
| Lefevre, Marcq, Lefevre 2022 (LES, arXiv 2210.09240), Table 1 | 45 | 1e3 to 1e4 (0.1 to 1 m2 s-1) | convection-resolving LES with relaxed SO2 tracer, Kzz = -<q'w'>/(d<q>/dz) | [V] |
| same | 54 | 5e5 to 4e7 (50 to 4000 m2 s-1) | same | [V] |
| same | 50 to 56 | 2e5 to 1e8 (20 to 10,000 m2 s-1) | same | [V] |
| same | 50 to 57 | 1e3 to 1e8 (0.1 to 10,000 m2 s-1) | same | [V] |
| same | 60 | 1e3 to 2e5 (0.1 to 20 m2 s-1) | same | [V] |
| same, text | deep convective layer | up to 1e7 (Equator) and 1e8 (high latitudes); heat-based estimate 1e7 to 1e8 Equator, 1e8 to 1e9 high latitudes | same | [V] |
| Lefevre et al. 2024, GRL, doi:10.1029/2024GL108771 | 48 to 55 | 1e6 to 1e8 (1e2 to 1e4 m2 s-1) | LES coupled to chemical network | [V] abstract via Crossref |
| IPSL Venus GCM (Lebonnois and Schubert 2017) | 48 to 57 | > 1e5 (> 10 m2 s-1) | GCM | [S] Lefevre 2022 |
| Dai, Shao, Gu, Sheng 2023, A&A 679, A155 | lower clouds | global mean 5e8; "rapidly decreases as the altitude increases above 54 km"; equatorial 3 x polar at 48 km; polar peaks below 46.5 km | VeRa H2SO4 vapour profiles, condensation plus diffusion balance | [V] abstract via Crossref |
| Dai 2023 as cited by Constantinou 2025 | in cloud | "up to 10^8" | same | [S] (differs from the 5e8 in the abstract) |
| Karyu et al. 2026 (arXiv 2612.16500, preprint) | < 45 / 45 to 55 / > 55 | Lefevre 2022, 2024 LES "centered around" 1e4 / 1e6 / 1e4 (1, 100, 1 m2 s-1) | summary of LES | [V] |
| Karyu 2026 own model profile | below cloud base; 57 to 75 | 1e4 (1 m2 s-1); 2e4 (2 m2 s-1) | microphysics model input | [V] |

Also [V] Dai 2022 text: Krasnopolsky and Pollack 1994 inferred smaller sub-cloud eddy diffusivity because of "the
large wind shear at the cloud bottom (Kerzhanovich and Marov, 1983)". No numeric Kerzhanovich Kzz was found.

---

## 4. Particle settling and mass flux (mode 3 and context)

| Quantity | Value | Alt | Source | Tag |
|---|---|---|---|---|
| Mode 3 column mass | 1.6e-2 g cm-2 (modes 1, 2: 1.5e-4 and 18.7e-4 g cm-2) | whole cloud | Knollenberg and Hunten 1980 JGR 85, 8039 | [V] |
| Mode 3 total mass vs modes 1+2 | "5 times that in modes 1 and 2 combined" (Table 5 there); elsewhere "more than 1 order of magnitude greater" in middle and lower cloud | middle and lower cloud | Knollenberg and Hunten 1980 | [V] |
| Mode 3 mass flux | qualitative only: "mode 3 particles could potentially provide a considerable mass flux from which latent heats amounting to one half those of the solar net radiation could be computed" (citing Knollenberg and Hunten 1976b) | | Knollenberg and Hunten 1980 | [V] |
| Mode 3 fall speed | qualitative only: "comparatively low terminal velocities"; "sedimenting to lower levels" | | Knollenberg and Hunten 1980 | [V] |
| Venus cloud average / max mass loading (all modes, their comparison table) | 0.01 to 0.02 g m-3 / 0.1 to 0.2 g m-3 | cloud | Knollenberg and Hunten 1980 table | [V] |
| Assumed mode 1 residence times | 4, 2, 0.5 months (upper, middle, lower cloud haze) | | Knollenberg and Hunten 1980 | [V] |
| Mode 3 lower cloud average mass | about 20 mg m-3 claimed by LCPS | lower cloud | via Mogul 2025 summary, in `mode3_particles.md` | [S-notes] |
| Droplet sedimentation velocity (model, mean droplet) | "on the order of 10^-2 cm s-1 at the cloud base", agreeing with mode 2 estimate of McGouldrick and Tsang 2017; 0.6 cm s-1 at 80 km | cloud base; 80 km | Dai et al. 2022 (arXiv 2207.10238) | [V] |
| H2SO4 downward flux by particles at cloud base | 4.5e12 cm-2 s-1 (particle diffusion plus sedimentation); max upward gas flux 4e12; net 5.7e11 cm-2 s-1 | cloud base | Dai 2022 | [V] |
| 4 um (mode 3) sedimentation timescale | about 1e6 to 2e6 s (just under the 1 month reference line) | 45 to 57 | Karyu 2026 Fig. 8d | [F], +/- factor 2 |
| Mode 3 occurrence in model | "present only between 48 and 57 km, where eddy diffusion, sedimentation, and H2SO4 condensation compete on comparable timescales" | 48 to 57 | Karyu 2026 | [V] |
| Sedimentation formula used | Stokes with Cunningham slip; Karyu: g = 8.7 m s-2, eta = 1.5e-5 kg m-1 s-1, A = 1.249, B = 0.42 | | Karyu 2026; Dai 2022 | [V] |

Not found / not accessible: any numeric mode 3 sedimentation velocity or mass flux in James et al. 1997, Imamura and
Hashimoto 2001, McGouldrick and Toon 2007 or McGouldrick 2017 (full texts not reached).

---

## 5. Gaps

1. Bertaux 1996 full text (tables, ISAV 2 profile, the vertical flux profile) not accessible (Wiley 403); ISAV 2 above
   43 km is only known at 52 km (65 ppm, secondary). ISAV 1 50 to 60 km values are figure reads of a replot.
2. No PV LGC NH3 value or limit found. No NH3 in Mogul 2025.
3. Woo et al. 1982 (45 km), Blamont 1986, Imamura and Hashimoto 2001, McGouldrick and Toon 2007, Bierson and Zhang
   2020 Kzz values are secondary (mostly Lefevre 2022 Table 1).
4. No published numeric mode 3 fall speed or mass flux found.
5. Encrenaz 2024 and Mahieux 2024 NH3 limits are from abstract snippets; Mahieux 0.2 ppbv vs 28.4 ppt unreconciled.

## 6. URLs

- Bertaux 1996 abstract: https://api.crossref.org/works/10.1029/96JE00466 (doi:10.1029/96JE00466)
- Vandaele 2017 accepted ms: https://ora.ox.ac.uk/objects/uuid:b7da1ad4-a463-4539-8ca5-0cb955385bb1
- Marcq 2018: https://hal-insu.archives-ouvertes.fr/insu-01656562
- Mogul 2025 (JGR Planets, doi:10.1029/2024JE008582): https://ntrs.nasa.gov/citations/20250009634
- Rimmer 2021: https://arxiv.org/pdf/2101.08582
- Krasnopolsky 2012: https://www.issibern.ch/teams/venusso2/multimedia/pdf/Krasnopolsky_12.pdf
- Petkowski 2024: https://arxiv.org/pdf/2401.04708
- Cleland and Rimmer 2022: https://arxiv.org/pdf/2211.07786
- Mogul 2021 GRL: https://arxiv.org/pdf/2009.12758
- Bains 2021 PNAS: https://pmc.ncbi.nlm.nih.gov/articles/PMC8719887
- Encrenaz 2024: https://www.aanda.org/10.1051/0004-6361/202451495
- Woo and Ishimaru 1981: https://ntrs.nasa.gov/citations/19810037941
- Linkin et al. 1986: https://ntrs.nasa.gov/citations/19860046082
- Lefevre 2022: https://arxiv.org/pdf/2210.09240
- Lefevre 2024: https://doi.org/10.1029/2024GL108771
- Dai 2023: https://www.aanda.org/10.1051/0004-6361/202347714
- Dai 2022: https://arxiv.org/pdf/2207.10238
- Constantinou 2025: https://arxiv.org/pdf/2510.00973
- Karyu 2026: https://arxiv.org/pdf/2612.16500
- Knollenberg and Hunten 1980: https://www.astrobio.k.u-tokyo.ac.jp/imamura/wp/wp-content/uploads/2020/08/Knollenberg_Hunten_1980.pdf

## 7. Machine-readable

```json
{
  "vega_so2": [
    {"probe": "ISAV1", "alt_km": 51.5, "ppm": 150, "tag": "V", "src": "Bertaux 1996 abstract, doi:10.1029/96JE00466"},
    {"probe": "ISAV1", "alt_km": 45.6, "ppm": 30, "tag": "V", "src": "Bertaux 1996 abstract"},
    {"probe": "ISAV1", "alt_km": 42.5, "ppm": 125, "tag": "V", "src": "Bertaux 1996 abstract"},
    {"probe": "ISAV1", "alt_km": 10, "ppm": 25, "err_ppm": 2, "tag": "V", "src": "Bertaux 1996 abstract"},
    {"probe": "ISAV2", "alt_km": 43, "ppm": 210, "tag": "S", "src": "Vandaele 2017 Icarus 295 text"},
    {"probe": "ISAV1", "alt_km": 52, "ppm": 150, "err_ppm": 70, "tag": "S", "src": "Vandaele 2017 Table 1; Rimmer 2021 Table 4"},
    {"probe": "ISAV2", "alt_km": 52, "ppm": 65, "err_ppm": 30, "tag": "S", "src": "Vandaele 2017 Table 1; Rimmer 2021 Table 4"},
    {"probe": "ISAV1", "alt_km": 42, "ppm": 125, "err_ppm": 50, "tag": "S", "src": "Vandaele 2017 Table 1; Rimmer 2021 Table 4"},
    {"probe": "ISAV2", "alt_km": 42, "ppm": 140, "tag": "S", "src": "Vandaele 2017 Table 1 (Rimmer 2021 Table 4 lists 200 +/- 100)"},
    {"probe": "ISAV1", "alt_km": 22, "ppm": 38, "tag": "S", "src": "Vandaele 2017 Table 1"},
    {"probe": "ISAV2", "alt_km": 22, "ppm": 38, "tag": "S", "src": "Vandaele 2017 Table 1"},
    {"probe": "ISAV1", "alt_km": 12, "ppm": 25, "tag": "S", "src": "Vandaele 2017 Table 1"},
    {"probe": "ISAV2", "alt_km": 12, "ppm": 20, "tag": "S", "src": "Vandaele 2017 Table 1"},
    {"probe": "ISAV1+2 avg", "alt_km": 52, "ppm": 108, "err_ppm": 60, "tag": "S", "src": "Mogul 2025 JGR Planets Table 5"},
    {"probe": "ISAV1+2 avg", "alt_km": 42, "ppm": 133, "err_ppm": 11, "tag": "S", "src": "Mogul 2025 Table 5"},
    {"probe": "ISAV1+2 avg", "alt_km": 22, "ppm": 38, "err_ppm": 0, "tag": "S", "src": "Mogul 2025 Table 5"},
    {"probe": "ISAV1+2 avg", "alt_km": 12, "ppm": 23, "err_ppm": 4, "tag": "S", "src": "Mogul 2025 Table 5"},
    {"probe": "ISAV1", "alt_km": 60.8, "ppm": 12, "tag": "F", "src": "Mogul 2025 Fig 3 replot of Bertaux 1996, 100% = 150 ppm assumed"},
    {"probe": "ISAV1", "alt_km": 56.5, "ppm": 66, "tag": "F", "src": "Mogul 2025 Fig 3"},
    {"probe": "ISAV1", "alt_km": 55.0, "ppm": 93, "tag": "F", "src": "Mogul 2025 Fig 3"},
    {"probe": "ISAV1", "alt_km": 53.1, "ppm": 140, "tag": "F", "src": "Mogul 2025 Fig 3"},
    {"probe": "ISAV1", "alt_km": 51.9, "ppm": 150, "tag": "F", "src": "Mogul 2025 Fig 3"},
    {"probe": "ISAV1", "alt_km": 49.5, "ppm": 110, "tag": "F", "src": "Mogul 2025 Fig 3"},
    {"probe": "ISAV1", "alt_km": 47.1, "ppm": 66, "tag": "F", "src": "Mogul 2025 Fig 3"},
    {"probe": "ISAV1", "alt_km": 44.3, "ppm": 40, "tag": "F", "src": "Mogul 2025 Fig 3 (trough; abstract gives 30 ppm at 45.6 km)"},
    {"probe": "ISAV1", "alt_km": 42.2, "ppm": 121, "tag": "F", "src": "Mogul 2025 Fig 3"},
    {"probe": "ISAV1", "alt_km": 41.0, "ppm": 128, "tag": "F", "src": "Mogul 2025 Fig 3"},
    {"probe": "ISAV1", "alt_km": 39.8, "ppm": 118, "tag": "F", "src": "Mogul 2025 Fig 3"},
    {"probe": "ISAV1", "alt_km": 32.5, "ppm": 66, "tag": "F", "src": "Mogul 2025 Fig 3"},
    {"probe": "ISAV1", "alt_km": 27.6, "ppm": 51, "tag": "F", "src": "Mogul 2025 Fig 3"},
    {"probe": "ISAV1", "alt_km": 21.6, "ppm": 39, "tag": "F", "src": "Mogul 2025 Fig 3"},
    {"probe": "ISAV1", "alt_km": 10.0, "ppm": 27, "tag": "F", "src": "Mogul 2025 Fig 3"},
    {"probe": "ISAV1", "alt_km": 7.3, "ppm": 25, "tag": "F", "src": "Mogul 2025 Fig 3"},
    {"probe": "PV_LGC", "alt_km": 21.6, "ppm": 185, "err_ppm": 43, "tag": "S", "src": "Oyama 1980 via Mogul 2025 Table 5 and Vandaele 2017"},
    {"probe": "PV_LGC", "alt_km": 41.7, "ppm": 176, "note": "+296/-0 (1 sigma); Vandaele calls it a lower limit, Rimmer an upper limit", "tag": "S", "src": "Mogul 2025 Table 5"},
    {"probe": "PV_LGC", "alt_km": 51.6, "ppm_upper_limit": 600, "tag": "S", "src": "Mogul 2025 Table 5"},
    {"probe": "PV_LNMS_reanalysis", "alt_km": 51.3, "ppm": 3, "err_ppm": 1, "tag": "V", "src": "Mogul 2025 Table 5"},
    {"probe": "PV_LNMS_reanalysis", "alt_km": 55.4, "ppm": 4, "err_ppm": 1, "tag": "V", "src": "Mogul 2025 text"},
    {"probe": "PV_LNMS_original", "alt_km": 52, "ppm_upper_limit": 10, "tag": "S", "src": "Hoffman 1980 via Rimmer 2021 Table 4 (project notes)"},
    {"probe": "Venera12_GC", "alt_km_range": [0, 42], "ppm": 130, "err_ppm": 35, "tag": "S", "src": "Gel'man 1980 via Mogul 2025 Table 5"},
    {"probe": "Venera11_12_GC", "alt_km_range": [0, 42], "ppm": 130, "err_ppm": 60, "tag": "S", "src": "Vandaele 2017 Table 1"},
    {"probe": "Venera14_photometer", "alt_km": 57, "ppm": 10, "tag": "S", "src": "Krasnopolsky 2012 citing Krasnopolsky 1986"},
    {"probe": "Venera14_photometer", "alt_km": 50, "ppm": 50, "tag": "S", "src": "Krasnopolsky 2012 citing Krasnopolsky 1986"}
  ],
  "nh3": [
    {"alt_km_lo": 45, "alt_km_hi": 45, "value_ppm": 100, "kind": "detection", "reliability_note": "Venera 8 bromophenol blue indicator; tentative; possible false positive from H2SO4 (Young 1977); dismissed by Goettel and Lewis 1974", "src": "Surkov et al. 1973 via Petkowski 2024 Table 3 [S]"},
    {"alt_km_lo": 32, "alt_km_hi": 32, "value_ppm": 1000, "kind": "detection", "reliability_note": "same Venera 8 measurement, tentative", "src": "Surkov et al. 1973 via Petkowski 2024 Table 3 [S]"},
    {"alt_km_lo": 32, "alt_km_hi": 44, "value_ppm": [100, 1000], "kind": "detection", "reliability_note": "Bains 2021 SI: cannot separate pH colour change from indicator breakdown", "src": "Bains et al. 2021 PNAS SI 6 [S-notes]"},
    {"alt_km_lo": 37, "alt_km_hi": 45, "limit_ppm": 500, "kind": "upper_limit", "reliability_note": "Venera 9/10 mass spectrometers; described as consistent with Venera 8", "src": "Surkov 1977 via Petkowski 2024 footnote 3 [S]"},
    {"alt_km_lo": 51.3, "alt_km_hi": 51.3, "value_ppm": null, "kind": "detection", "reliability_note": "PV LNMS reanalysis, m/z 17.026, 244 counts; tentative, isobaric 13CH4+ dominant; no abundance given", "src": "Mogul et al. 2021 GRL 48 e2020GL091327 [V abstract; S Petkowski]"},
    {"alt_km_lo": 62, "alt_km_hi": 70, "limit_ppm": 0.006, "kind": "upper_limit", "reliability_note": "ground-based IR, cloud top", "src": "Krasnopolsky 2012b Icarus 219 244 via Marcq 2018 Table 5 [V]"},
    {"alt_km_lo": 62, "alt_km_hi": 62, "limit_ppm": 0.0003, "kind": "upper_limit", "reliability_note": "TEXES archival, 3 sigma, constant mixing ratio, disk integrated", "src": "Encrenaz et al. 2024 A&A 690 A304 [S abstract snippet]"},
    {"alt_km_lo": 65, "alt_km_hi": 65, "limit_ppm": 0.0002, "kind": "upper_limit", "reliability_note": "SOIR; Petkowski quotes 28.4 ppt for the lower mesosphere from the same team, unreconciled", "src": "Mahieux et al. 2024 Icarus 409 115862 via Encrenaz 2024 [S]"}
  ],
  "kzz": [
    {"alt_km": 60, "kzz_cm2s": 4e4, "method": "PV radio occultation scintillation (orbit 18), wind-shear turbulence", "src": "Woo and Ishimaru 1981 Nature 289 383 [V NTRS abstract]"},
    {"alt_km": 45, "kzz_cm2s": 2e3, "method": "PV radio scintillation", "src": "Woo et al. 1982 Icarus 52 335 via Lefevre 2022 Table 1 [S]"},
    {"alt_km": 54, "kzz_cm2s": 1e7, "method": "Vega balloon vertical winds about 1 m/s", "src": "Blamont et al. 1986 via Lefevre 2022 Table 1 [S]"},
    {"alt_km": [50, 56], "kzz_cm2s": [1e4, 1e6], "method": "microphysical model", "src": "Imamura and Hashimoto 2001 via Lefevre 2022 Table 1 [S]"},
    {"alt_km": [50, 57], "kzz_cm2s": [1e4, 1e7], "method": "model from static stability", "src": "McGouldrick and Toon 2007 via Lefevre 2022 Table 1 [S]"},
    {"alt_km": [47, 60], "kzz_cm2s": 1e4, "method": "1D photochemical model, constant below breakpoint 60 km (55, 65 tested)", "src": "Krasnopolsky 2012 Icarus 218 230 [V]"},
    {"alt_km": 66, "kzz_cm2s": 3e4, "method": "1D photochemical model", "src": "Krasnopolsky 2012 [V]"},
    {"alt_km": 40, "kzz_cm2s": 2800, "method": "1D model, exponential drop below 54 km", "src": "Krasnopolsky 2015 via Dai et al. 2022 arXiv 2207.10238 [V]"},
    {"alt_km": [0, 60], "kzz_cm2s": [1e3, 2e4], "method": "1D model scenarios fit to SO2", "src": "Bierson and Zhang 2020 via Lefevre 2022 [S]"},
    {"alt_km": [45, 65], "kzz_cm2s": 1e3, "method": "1D model Cloudkzz case", "src": "Bierson and Zhang 2020 [S-notes]"},
    {"alt_km": [45, 65], "kzz_cm2s": [1e2, 1e4], "method": "1D model tests", "src": "Rimmer et al. 2021 via Lefevre 2022 [S]"},
    {"alt_km": [45, 65], "kzz_cm2s": 700, "method": "1D model, maximum in-cloud Kzz matching NO limits", "src": "Constantinou et al. 2025 arXiv 2510.00973 [V]"},
    {"alt_km": 45, "kzz_cm2s": [1e3, 1e4], "method": "LES, SO2 tracer", "src": "Lefevre et al. 2022 Icarus 386 115148 Table 1 [V]"},
    {"alt_km": 54, "kzz_cm2s": [5e5, 4e7], "method": "LES, SO2 tracer", "src": "Lefevre 2022 Table 1 [V]"},
    {"alt_km": [50, 56], "kzz_cm2s": [2e5, 1e8], "method": "LES, SO2 tracer", "src": "Lefevre 2022 Table 1 [V]"},
    {"alt_km": 60, "kzz_cm2s": [1e3, 2e5], "method": "LES, SO2 tracer", "src": "Lefevre 2022 Table 1 [V]"},
    {"alt_km": [48, 55], "kzz_cm2s": [1e6, 1e8], "method": "LES coupled to chemistry", "src": "Lefevre et al. 2024 GRL doi:10.1029/2024GL108771 [V abstract]"},
    {"alt_km": [48, 57], "kzz_cm2s": 1e5, "method": "IPSL Venus GCM, lower bound (> 10 m2/s)", "src": "Lebonnois and Schubert 2017 via Lefevre 2022 [S]"},
    {"alt_km": "lower clouds (below 54)", "kzz_cm2s": 5e8, "method": "VeRa H2SO4 vapour, condensation plus diffusion, global mean", "src": "Dai et al. 2023 A&A 679 A155 [V abstract]"},
    {"alt_km": [45, 55], "kzz_cm2s": 1e6, "method": "LES summary (centre of range); 1e4 below 45 and above 55", "src": "Karyu et al. 2026 arXiv 2612.16500 summarizing Lefevre 2022, 2024 [V]"}
  ],
  "settling": [
    {"quantity": "mode 3 column mass", "value": 1.6e-2, "unit": "g cm-2", "alt_km": "cloud", "tag": "V", "src": "Knollenberg and Hunten 1980 JGR 85 8039"},
    {"quantity": "mode 1 and mode 2 column mass", "value": [1.5e-4, 1.87e-3], "unit": "g cm-2", "alt_km": "cloud", "tag": "V", "src": "Knollenberg and Hunten 1980"},
    {"quantity": "mode 3 mass flux", "value": null, "note": "qualitative only (latent heat about half of solar net radiation, citing KH 1976b)", "tag": "V", "src": "Knollenberg and Hunten 1980"},
    {"quantity": "droplet sedimentation velocity, model", "value": 1e-2, "unit": "cm s-1", "alt_km": "cloud base (about 48)", "tag": "V", "src": "Dai et al. 2022 arXiv 2207.10238 (agrees with mode 2 estimate of McGouldrick and Tsang 2017)"},
    {"quantity": "droplet sedimentation velocity, model", "value": 0.6, "unit": "cm s-1", "alt_km": 80, "tag": "V", "src": "Dai et al. 2022"},
    {"quantity": "H2SO4 downward particle flux (diffusion plus sedimentation)", "value": 4.5e12, "unit": "molecules cm-2 s-1", "alt_km": "cloud base", "tag": "V", "src": "Dai et al. 2022"},
    {"quantity": "net H2SO4 flux", "value": 5.7e11, "unit": "molecules cm-2 s-1", "alt_km": "column", "tag": "V", "src": "Dai et al. 2022"},
    {"quantity": "4 um particle sedimentation timescale (scale height / w)", "value": [1e6, 2e6], "unit": "s", "alt_km": [45, 57], "tag": "F", "src": "Karyu et al. 2026 arXiv 2612.16500 Fig 8d"},
    {"quantity": "mode 3 lower cloud mass loading (LCPS claim)", "value": 20, "unit": "mg m-3", "alt_km": "lower cloud", "tag": "S", "src": "via Mogul 2025 summary, project note mode3_particles.md"}
  ]
}
```
