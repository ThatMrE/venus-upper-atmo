# Venus SO2 depletion through the clouds: data and budget inputs

Compiled 2026-12-16. Goal: numbers for a quantitative budget test of the SO2 drop from about 130 to 180 ppm below about 48 km to sub-ppm above about 65 to 70 km.

Tags:
- [V] = I read the source text (full paper PDF or the publisher/Crossref abstract, as stated).
- [S] = search snippet or secondary citation only; not checked against the original.
- [V-notes] = taken from an earlier note in this folder whose author marked it as read; I did not re-read the source.
- OWN = my own calculation or inference, not from a paper.

Access problems: aanda.org, Wiley (AGU), RSC, CORE and OUCI returned HTTP 403, so the Dai et al. 2023/2024 A&A full texts, Alexander et al. 2009, Warneck 2018 and Zhang et al. 1998 were not read. A curl download of the A&A PDF was blocked by the session's permission system.

---

## 0. Headline numbers for the budget test

| Quantity | Value | Source |
|---|---|---|
| SO2 below clouds (30 to 45 km) | 130 +/- 40 to 50 ppm (ground IR and VIRTIS); 180 +/- 70 ppm at 42 km | Bezard & de Bergh 2007; Marcq 2008; Pollack 1993 [V via Vandaele 2017, Rimmer 2021 Table 4] |
| SO2 at 50 to 57 km | 50 ppm at 50 km to 10 ppm at 57 km (Venera 14 UV photometer) | Ekonomov 1983 as used in Krasnopolsky 2012 [V] |
| SO2 at 60 to 62 km | 0.3 to 0.5 ppm low latitudes, 1 to 2 ppm poles (Venera 15 FTS, 150 mbar) | Vandaele 2017 [V] |
| SO2 at about 69 to 70 km (cloud top) | 10 to 500 ppb, typical 20 to 400 ppb; SOIR 0.1 to 2 ppm at 70 km | Vandaele 2017 [V]; Krasnopolsky 2012 [V] |
| Altitude where most depletion happens | starts at about 50 to 52 km, about two orders of magnitude gone by about 60 to 62 km, minimum near 70 to 75 km | synthesis of the rows above, OWN |
| Kzz in cloud models | 1e3 (B&Z "cloud kzz") to 1e4 (Krasnopolsky 2012 below 60 km) to 3e4 (66 km); observational 2e3 (45 km) and 4e4 (60 km) | [V] |
| Kzz, recent turbulence-based | 1e6 to 1e8 (Lefevre); 5e8 global mean in lower clouds (Dai 2023) | [V-notes]; [V, abstract] |
| Required SO2 sink (diffusive supply through the cloud) | 2.7e13 molecules cm-2 s-1 for Kzz = 1e4 | Bains et al. 2021 [V] |
| Scaling (OWN) | flux about 2e9 x Kzz (cm-2 s-1, Kzz in cm2 s-1) | OWN, Section 3 |
| Photochemical H2SO4 production (column) | 5.6e11 to 9e11 cm-2 s-1 | Zhang 2012, Krasnopolsky 2012, Bierson & Zhang 2020 [V] |
| Hydroxide salt flux needed | about 1e-13 mol cm-2 s-1 (6e10 cm-2 s-1) at Kzz = 100; scales with Kzz | Rimmer 2021 [V] |
| NH3 flux needed | 1.1e11 t/yr (about 2.7e13 molecules cm-2 s-1, OWN conversion) | Bains 2021 [V] |
| Total photochemical O2 production above 47 km | 5.8e12 cm-2 s-1 | Krasnopolsky 2012 [V] |

Key point (OWN): the required in-cloud sink at Kzz = 1e4 (about 2.7e13 cm-2 s-1) is about 50 times the cloud-top H2SO4 production and about 5 times the total photochemical O2 production. Any mechanism that oxidizes S(IV) to S(VI) in the cloud with O2 must therefore find about 1.35e13 O2 cm-2 s-1, more than twice the photochemical O2 source. Storage mechanisms (salt, NH3, dissolution-release) need no oxidant but need a base or a solubility that is about 4 to 5 orders of magnitude above the physical solubility of SO2 in the cloud acid.

---

## 1. Measured SO2 profiles through and just above the clouds

### 1a. Compilations read

- **Vandaele et al. 2017**, "Sulfur dioxide in the Venus atmosphere: I. Vertical distribution and variability", Icarus 295, 16 to 33, doi:10.1016/j.icarus.2017.05.003. Accepted manuscript at https://ora.ox.ac.uk/objects/uuid:b7da1ad4-a463-4539-8ca5-0cb955385bb1 [V, full text]. Values:
  - PV/UVS cloud top (about 40 mbar, 68 km): steady decline from 100 ppb to 10 ppb over about 10 years after 1978.
  - IUE: 380 +/- 70 ppb (1979) to 50 +/- 20 ppb (1988). Rockets: 80 +/- 40 ppb (1988) and 120 +/- 60 ppb (1991). HST: 20 +/- 10 ppb (1995).
  - Venera 15 FTS (1983): at 40 mbar (69 km) a few tens of ppb at low latitudes, 1 to 10 ppb in the cold collar, 100 to 200 ppb near the poles, locally up to 1000 ppb; at 150 mbar (62 km) 0.3 to 0.5 ppm at low latitudes and 1 to 2 ppm in polar regions.
  - PV Large Probe GC (LGC): 185 +/- 43 ppm at 22 km; "lower limit of 176 ppm at 42 km"; "higher limit of 600 ppm at 52 km". Note: Rimmer 2021 Table 4 lists the 42 km value as "< 176" (an upper limit). The two compilations disagree on the sign of this limit.
  - Venera 11 and 12 GC: 130 +/- 60 ppm. PV mass spectrometer (LNMS): < 500 ppm.
  - Vega ISAV UV spectrometers (Bertaux et al. 1996): ISAV1 double peak, 150 ppm at 51.5 km and 125 ppm at 42.5 km; ISAV2 single peak, 210 ppm at 43 km. Table: ISAV1/ISAV2 = 150/65 ppm (52 km), 125/140 ppm (42 km), 38/38 ppm (22 km), 25/20 ppm (12 km). Below 40 km both decrease toward the surface.
  - Ground IR: Bezard et al. 130 +/- 40 ppm at 35 to 45 km; Pollack et al. 1993 180 +/- 70 ppm at 42 km. Ground microwave: < 100 ppm low latitude, < 50 ppm polar (temperature dependent).
  - Arney et al. 2014 (2.3 um): possible hemispheric dichotomy within error.
  - Above clouds summary: "20-400 ppbv at the cloud top, 10-200 ppbv above 85 km".
  - TEXES plus VIRTIS composite: "strong decrease within the cloud layer, from ~105 ppb at 40 km to ~100 ppb near 60 km" (the "105" is almost certainly 10^5 ppb = 100 ppm, superscript lost in the text extraction; OWN reading).
  - Occultation profiles: minimum around 70 to 75 km, < 10 to 500 ppb, rising to 600 to 4000 ppb at 105 km (inversion layer).
  - Model boundary choices: models set SO2 so that the cloud top (about 70 to 75 km) has 10 to 100 ppb.

- **Rimmer et al. 2021, PSJ 2, 133**, doi:10.3847/PSJ/ac0156; arXiv 2101.08582 (https://arxiv.org/pdf/2101.08582) [V, full text], Appendix Table 4 (SO2, ppm):
  - 30 to 40 km: 130 +/- 50 (Marcq 2008, VEx/VIRTIS).
  - 0 to 22 km: 130 +/- 35 (Gelman 1979, Venera 12).
  - 22 km: 185 +/- 43 (Oyama 1979/1980, PV LGC).
  - 35 to 45 km: 130 +/- 40 (Bezard & de Bergh 2007). 42 km: 180 +/- 70 (Pollack 1993).
  - Vega 1 and 2 (Bertaux 1996): 12 km 22.5 +/- 2.5; 22 km 38 +/- 3.8; 42 km 132.5 +/- 14; 52 km 107.5 +/- 42.5. Separate entries: Vega 1 52 km 150 +/- 70, Vega 2 52 km 65 +/- 30, Vega 1 42 km 125 +/- 50, Vega 2 42 km 200 +/- 100.
  - PV LGC (Oyama 1980): 42 km < 176; 22 km 185 +/- 43.1; 42 km 324 +/- 148; 52 km < 600.
  - PV LNMS (Hoffman 1980): 22 km < 300; 52 km < 10.
  - 62 km: 0.5 +/- 0.1 and 1.5 +/- 0.5 (Zasova 1993).
  - 70 km: 0.075 +/- 0.025 (Encrenaz 2012, ground); 0.125 +/- 0.050 (Na 1990, ground).
  - 88 km: 0.012 +/- 0.003 (Encrenaz 2012).
  - 45 to 55 km: 140 +/- 37 and 126 +/- 32 (Arney 2014, ground). Note: Arney 2014 is a 2.3 um nightside retrieval; its sensitivity peaks near 35 to 45 km, so the 45 to 55 km label in Rimmer's table should be checked (OWN caution).
  - 65 to 75 km: 0.38 +/- 0.07 and 0.05 +/- 0.02 (Na 1990, IUE).
  - Rimmer's text: "The concentration of SO2 is above 100 ppm at 40 km and between 1 and 100 ppb at 80 km."

- **Krasnopolsky 2012, Icarus 218, 230 to 246**, doi:10.1016/j.icarus.2011.11.012, PDF https://www.issibern.ch/teams/venusso2/multimedia/pdf/Krasnopolsky_12.pdf [V, full text]:
  - Venera 14 photometer (Ekonomov et al. 1983): absorption growth from 57 km to 48 km "is caused by SO2 ... with a mixing ratio increasing from 10 ppm at 57 km to 50 ppm at 50 km (Krasnopolsky, 1986, p. 152)". This is one of the few direct in-cloud gradient measurements.
  - SOIR (Belyaev 2008, 2012) at 70 to 80 km: "variations of 0.1 to 2 ppm at 70 km".
  - Sandor et al. 2010 submm: 23 ppb (SO2) and 7.5 ppb (SO) mean at 84 to 100 km.

### 1b. Individual instruments (other sources)

- **Belyaev et al. 2012, Icarus 217, 740 to 751** (SPICAV/SOIR solar occultations, 39 sessions): SOIR detected SO2 at 65 to 80 km and SPICAV at 85 to 105 km; "in the lower layer SO2 mixing ratio is within 0.02-0.5 ppmv". https://authors.library.caltech.edu/29514 [S]. Belyaev 2008: SO2 increasing with altitude from 0.05 to 2 ppmv [S].
- **Marcq et al. 2008** (VEx VIRTIS-H, 2.3 um nightside): 130 +/- 50 ppm at 30 to 40 km [V via Rimmer Table 4]. Marcq et al. 2021 (A&A, iSHELL): SO2 below the clouds increases with latitude by about 30%; commonly accepted 130 +/- 50 ppmv citing Marcq 2008, Arney 2014, Vandaele 2017 (https://www.aanda.org/10.1051/0004-6361/202140837) [S].
- **SPICAV-UV nadir cloud top (Marcq 2013, 2020)**: equatorial 5 to 100 ppbv at 70 km, 2 to 20 ppbv poleward of 60 deg; equatorial median 80 ppbv (2007) to about 10 ppbv (2014) [S].
- **TEXES (Encrenaz et al. 2025, A&A 703, A219, "HDO and SO2 thermal mapping on Venus VII")**: probes about 62 km (7.4 um), also 57 and 67 km; 2012 to 2023 SO2 anticorrelated with solar activity; after 2023 variations on 2 month timescales. https://www.aanda.org/articles/aa/abs/2025/11/aa56250-25/aa56250-25.html [S].
- **VeRa radio occultation (Oschlisniok et al. 2021, Icarus 362, 114405)**: SO2 estimates near the cloud base. Dissertation values: about 90 ppm equator, 150 to 160 ppm poles, about 50 ppm mid-latitudes near cloud base [V-notes, io_sulfur_baseline.md; Oschlisniok dissertation https://kups.ub.uni-koeln.de/20750/1/Dissertation_Oschlisniok.pdf].
- **PV LNMS reanalysis (Mogul, Zenodo product)**: "apparent mixing ratio" 2.7 +/- 0.56 ppm at 51.3 km, 12.2 +/- 2.5 ppm at 48.4 km, 177 +/- 37 ppm at 45.2 km, 697 +/- 144 ppm at 42.2 km, about 2800 ppm peak at 32.3 km [V-notes, open_datasets_and_access.md]. Caveat: Mogul, Zolotov, Way, Limaye (EPSC-DPS2025-1089, https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-1089.html) [V, abstract] say aerosols were captured at about 51.0 to 48.4 km and that the LNMS xSO2 and xH2O "do not represent atmospheric gases" but thermal decomposition products of captured aerosol (22 +/- 4 wt% H2SO4, 16 +/- 3 wt% Fe2(SO4)3, 62 +/- 8 wt% H2O). So the LNMS (and possibly LGC) SO2 values below about 51 km should not be used as gas abundances. The LNMS 51.3 km value is above the capture zone but still uncertain.

### 1c. Where the depletion happens (OWN synthesis)

- 42 to 52 km: 100 to 200 ppm (Vega ISAV1 150 ppm at 51.5 km; ISAV2 65 ppm at 52 km).
- 50 km: 50 ppm; 57 km: 10 ppm (Venera 14).
- 62 km: 0.3 to 2 ppm (Venera 15).
- 64 km: about 0.1 ppm (TEXES composite).
- 69 to 75 km: 0.01 to 0.5 ppm.
- So the e-folding scale is short (about 2 to 3 km) between about 50 and 62 km, and the drop is roughly a factor of 10 in the lower and middle cloud (50 to 57 km), then another factor of 10 to 100 by 62 to 64 km. The depletion is mainly inside the cloud (50 to 62 km), not only at the cloud-top photochemical layer (66 km). This matters for the sink: it lies below most of the UV photolysis.
- Mendi-Martos et al. (EPSC2026-821) use "130 ppmv below the clouds to 0.1 ppmv above them" [V, abstract]. Egan et al. (EPSC2026-491) use "about 100 ppm below ... 0.1 to 1 ppb at cloud top" [V, abstract].

---

## 2. Kzz profiles used in Venus cloud models (45 to 70 km)

- **Krasnopolsky 2012** [V]: K = 1e4 cm2 s-1 below a breakpoint he (60 km nominal; 55 and 65 km tested), exponential increase above to 1e7 cm2 s-1 above 100 km. K = 3e4 cm2 s-1 at 66 km (where H2SO4 forms, SO2 scale height about 1 km, timescale about 4 days). Near 50 km H^2/K is about 1 year. Moving he by 5 km changes SO2 above 70 km "within a factor of 30".
- **Krasnopolsky 2007** (Icarus 191, 25, lower atmosphere 0 to 47 km): profile reportedly from Krasnopolsky & Pollack 1994 [S]. As used by Dai et al. 2022: Kzz above 45 km from Krasnopolsky 2012/2015, "drops exponentially below 54 km to 2800 cm2 s-1 at 40 km"; sensitivity case 1e4 below 54 km [V-notes].
- **Zhang et al. 2012** (Icarus 217, 714, 58 to 112 km) and **Bierson & Zhang 2020** (JGR Planets 125, e2019JE006159, https://par.nsf.gov/servlets/purl/10183098) [V, full text]:
  - Nominal: Zhang 2012 profile extrapolated in log space; reported elsewhere as 1.7e4 at the surface to 5.3e4 at 80 km [S, via Dai 2024 snippet].
  - "Cloudkzz": 1e3 cm2 s-1 between 45 and 65 km. "Lowkzz": nominal / 10. "K kzz": Krasnopolsky 2012 plus 2013.
  - Both Cloudkzz and Lowkzz "come close to matching the observed SO2", but they conflict with radio scintillation estimates of 4e4 cm2 s-1 at 60 km (Woo & Ishimaru 1981) and 2e3 cm2 s-1 at 45 km (Woo et al. 1982), and with 1e4 to 1e6 (Imamura & Hashimoto 2001), about 1e7 (Vega balloon, 1 m/s times 1 km at 54 km) and 1e4 to 1e7 (McGouldrick & Toon 2007).
  - "Even using the low end of these plausible values of kzz (i.e., 1e4 cm2 s-1) cannot reproduce the observed SO2 data ... This implies that the low SO2 mixing ratio above the clouds is due to some as of yet unknown chemical sink in the cloud region or interactions with the cloud droplets."
- **Rimmer et al. 2021** [V]: Krasnopolsky 2007/2012 profiles; tested a cloud "trap" of constant low Kzz of 5000, 1000, 500 and 100 cm2 s-1 across the cloud layer. For the salt-flux estimate they used Kzz about 100 cm2 s-1 ("a low estimate more favorable for exogenous delivery"). Nominal profile averages about 1.5e4 cm2 s-1 at 60 to 64 km [V-notes, via Constantinou et al. 2025].
- **Bains et al. 2021 PNAS** [V]: Kzz = 1e4 cm2 s-1 for the SO2 supply estimate.
- **Dai, Shao, Gu, Sheng 2023**, A&A 679, A155, doi:10.1051/0004-6361/202347714 [V, abstract via Crossref API https://api.crossref.org/works/10.1051/0004-6361/202347714]: Kzz from VeRa H2SO4 vapor profiles; global mean "reaches 5 x 10^8 cm2 s-1 in the lower clouds", about an order of magnitude above several earlier estimates, and decreases sharply above 54 km. Equatorial Kzz is about 3 times polar Kzz at 48 km; polar Kzz peaks below 46.5 km.
- **Dai, Shao, Sheng 2024**, "An investigation into Venusian atmospheric chemistry based on an open-access photochemistry-transport model at 0-112 km", A&A 689, A55, doi:10.1051/0004-6361/202450552 [V, abstract via Crossref; full text 403]: VULCAN-based, 2 km resolution, Kzz retrieved from Venus Express observations (Dai 2023 global-mean profile in "Model A" [S]); "changing cloud diffusivity has only slight effects"; SO2 dissolves mainly at 50 to 90 km and evaporates below the clouds; this dissolution-release cycle drives a large upward SO2 flux at 58 km; SO peaks near 70 km about 10 times above earlier models and depletes O2. Code: github.com/dai-lk/VULCAN-Venus (not accessed). The paper notes that B&Z's cloud Kzz "seems to contradict the observed low static stability in the clouds" [S].
- **Lefevre et al. 2022/2024** (turbulence-resolving): 1e6 to 1e8 cm2 s-1 [V-notes].
- **Constantinou et al. 2025** (arXiv 2510.00973): in-cloud Kzz < 700 cm2 s-1 needed to match NO limits [V-notes].

OWN comment: the plausible in-cloud Kzz spans 1e3 to 5e8 cm2 s-1, five and a half orders of magnitude. Because the required sink scales linearly with Kzz (Section 3), the budget test is dominated by the Kzz choice. Turbulence-based values (1e6 to 1e8) would make the required in-cloud sink 1e15 to 1e17 cm-2 s-1, which is hard to reconcile with any chemical sink; this is the main argument for a stable layer, or for a sink co-located with the steep gradient.

---

## 3. Required SO2 sink flux and H2SO4 production

### 3a. Published values

- **Bains et al. 2021 PNAS 118, e2110889118** (https://pmc.ncbi.nlm.nih.gov/articles/PMC8719887) [V]: SO2 in the cloud layer "3.5e15 cm-3 (1.5e-4 bar at 300 K level)"; flux into the clouds "2.7 x 10^13 cm-2 s-1"; Kzz 1e4; H0 about 6.5e5 cm; delta h = 2e6 cm; replenishment time 2.6e8 s (about 8.25 Earth years). Photochemistry alone reduces SO2 "by 20%, not the 99.9% observed".
- **Rimmer et al. 2021** [V]: Eq. 36, Phi_s = fSO2 n k T Kzz / (mu m_p N_A g dh^2), with fSO2 = 150 ppm, n = 2.189e19 cm-3 at 50 km, T = 349.7 K, Kzz = 100, mu = 44, g = 8.87 m s-2, dh = 20 km, gives Phi_s about 1e-13 mol cm-2 s-1 (about 6e10 molecules cm-2 s-1, OWN conversion). I reproduced 1.01e-13 (OWN). It scales linearly with Kzz: 1e-12 at Kzz = 1e3, 1e-11 (6e12 cm-2 s-1) at Kzz = 1e4 (OWN).
- Rimmer stoichiometric argument [V]: each H2SO4 made consumes one H2O and one to two SO2; with SO2 about 150 ppm and H2O about 30 ppm, "Even if chi = 1, and all water was converted to H2SO4, the SO2 would only be depleted by about 20%."
- **Bierson & Zhang 2020** [V]: nominal upward SO2 flux through the clouds (59 km) 5e11 cm-2 s-1, range 5e11 to 10e11 across cases. In Cloudkzz and Lowkzz the 59 km flux is about twice nominal. "It is the mixing ratio of SO2 at the cloud top that is important, not the flux." Column H2SO4 formation and destruction rates in the cloud-base evaporation/recondensation cycle are both about 4.4e16 cm-2 s-1 (differ by about 0.2%). Downward SO2 flux to the surface in their non-conserving setup: 6e12 to 1e14 cm-2 s-1, versus 1e9 to 1e11 plausible for surface reactions (Fegley 1997).
- **Krasnopolsky 2012** [V]: lower boundary at 47 km SO2 = 9.7 ppm (a fitting parameter; 6 ppm at 58 km), versus 130 ppm in his lower-atmosphere model. "Evidently our understanding of the sulfur chemistry near the lower cloud boundary on Venus is incomplete." Upward fluxes from the lower atmosphere: CO2 6.2e11, SO2 5.5e11, H2O 1.2e12, OCS 2e10, HCl 3.9e9 cm-2 s-1. Downward: CO 6.4e11, H2SO4 5.7e11, SO2Cl2 1.9e9. Aerosol sulfur flux 5.5e8 cm-2 s-1. Losses of SO2 and H2O balanced 1:2 at the 66 km bottleneck.
- Models that reproduce the cloud-top SO2 minimum (Krasnopolsky 2012, Zhang 2012) need a lower boundary SO2 below 10 ppm (Mills 1998: 1 ppm, Mills & Allen 2007: 1 ppm, Zhang 2012: 3.5 ppm at 58 km) [V, B&Z Table 1 and K12 text].

### 3b. H2SO4 production rate (cloud top)

- Krasnopolsky 2012: 5.7e11 cm-2 s-1 via SO2 + O + M then SO3 + 2H2O; peak at 66 km, 3 km FWHM; H2SO4 yield relative to SO2 photolysis 0.056 [V].
- Mills 1998: 6e11; Mills & Allen 2007: 4.8e11; Zhang 2012: 5.6e11 [V, via K12].
- Bierson & Zhang 2020: 5e11 to 9e11 above 59 km [V].
- Global (OWN): 5.7e11 cm-2 s-1 x 4.60e18 cm2 = 4.4e6 mol s-1 = about 430 t H2SO4 per second (about 1.3e13 kg/yr); 9e11 gives about 670 t/s.

### 3c. OWN diffusive scaling

Phi = Kzz n dfSO2/dz with n = 2.19e19 cm-3 (50 km) and a 150 ppm drop over 16 km (48 to 64 km) gives Phi about 2.0e9 x Kzz cm-2 s-1:

| Kzz (cm2 s-1) | Required sink (cm-2 s-1) | ratio to H2SO4 production 5.7e11 |
|---|---|---|
| 1e2 | 2e11 | 0.4 |
| 1e3 | 2e12 | 4 |
| 1e4 | 2e13 | 36 (Bains: 2.7e13) |
| 1e5 | 2e14 | 360 |
| 1e6 | 2e15 | 3600 |
| 1e7 | 2e16 | 36000 |
| 5e8 | 1e18 | about 2e6 |

This is an upper-end estimate because n decreases with height across the layer (factor about 3 from 48 to 64 km) and the true gradient is concentrated at 50 to 62 km (Section 1c), so local fluxes could differ by a factor of a few in either direction.

---

## 4. Proposed sink mechanisms and their requirements

Two classes (OWN framing): (i) storage or "dissolution-release" sinks that hold S(IV) in droplets and release it below the cloud (no net redox; need base or high solubility), and (ii) redox sinks that oxidize S(IV) to S(VI) in the cloud (need an oxidant at about half the SO2 flux as O2, or equal as O atoms).

### 4a. Hydroxide or mineral salts (Rimmer et al. 2021) [V]

- Mechanism: SO2 dissolves (Henry's law) and dissociates; added hydrogen (NaOH used as proxy) buffers pH so more S(IV) stays dissolved. Matching the depletion needs droplet pH about 1 at 50 km.
- Required flux: about 1e-13 mol cm-2 s-1 (at Kzz = 100). Global NaOH-equivalent (OWN): 1e-13 x 4.6e18 cm2 x 40 g/mol = 1.8e7 g s-1 (about 18 t/s, 5.8e11 kg/yr).
- Exogenous delivery 20 to 70 kt/yr gives about 1e-17 mol cm-2 s-1, "four orders of magnitude too little".
- Surface dust with 5 wt% salt: about 16 Gt/yr of dust needed; "well within the estimates of surface dust fluxes estimated from analogue experiments (Greeley et al. 1984)", but Venera data suggest a clear lower atmosphere.
- Candidates: NaOH (reacts rapidly with SO2; would need rapid volcanic injection); Ca(OH)2 (cannot be ruled out; reacts with SO2 only with H2O > 3000 ppm); Mg(OH)2 and Fe(OH)2/Fe(OH)3 unstable at surface conditions; Al(OH)3 possible; oxides ({Mg,Fe}O + SO3 to sulfates); H-free sulfates cannot deplete SO2.
- A recent airburst could give a transient source lasting about 1000 years.
- Henry's constants used: SO2 in water "about 1e-2 mol/(L bar) (Burkholder et al. 2020)"; in sulfuric acid "between 0.1 and 1 mol/(L bar) (Zhang et al. 1998)". OWN caution: the standard SO2 Henry's constant in water at 298 K is about 1.2 to 1.4 M/atm (about 1.2e-2 mol m-3 Pa-1). Rimmer's "1e-2 mol/(L bar)" looks like a unit slip; this does not affect their acid value.
- Follow-up: Mendi-Martos, Stolzenbach, Gilli, Martinez, F. Lefevre, Rimmer, Lebonnois, Lara, "In-droplet sulphur chemistry in the Venus clouds with the Venus Planetary Climate Model", EPSC2026-821, doi:10.5194/epsc2026-821 (https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-821.html) [V, abstract]: implements Rimmer 2021 in-droplet chemistry in 3D; no numbers yet.

### 4b. Ammonia (Bains, Petkowski, Rimmer, Seager 2021, PNAS 118(52) e2110889118) [V]

- NH3 neutralizes droplets and traps SO2 as (bi)sulfite; released lower down as droplets settle and evaporate.
- Required NH3 production: 1.1e11 t/yr (about 3e9 g s-1). OWN conversion: 2.05e8 mol s-1, or 2.7e13 molecules cm-2 s-1, i.e. 1:1 with the SO2 flux.
- Biomass: about 8e15 g wet weight at about 4e-7 g per g per s nitrogen fixation; about 1/2000 of Earth's biomass; about 1.5% of cloud particle mass in the lower 5 km.
- Mode 3 particles: 9.3 to 18.1 M ammonium salts; pH between -1 and 1 (versus about -11 Hammett acidity of the acid).
- O2 by-product: model gives about 1 ppm O2 at 50 to 60 km (20 times below PV/Venera values); O2 above clouds < 1e-7; reaction 3 needs about 262 to 343 kJ per surplus NH3 and consumes about 2.5 H2O per surplus NH3. OWN: 3 O2 per 4 NH3 implies about 2e13 O2 cm-2 s-1 [V-notes, candidate_metabolisms_and_energetics.md].
- Venera 8 NH3 0.01 to 0.1% (cited); > 1 ppm free NH3 expected over droplets.

### 4c. Photochemistry, OH and O2 oxidation

- Cloud-top photochemistry (SO2 + hv, SO2 + O + M, SO3 + 2H2O) makes 5 to 9e11 cm-2 s-1 of H2SO4 at 62 to 70 km [V]. It can only deplete about 20% of below-cloud SO2 on H2O stoichiometry (Rimmer 2021, Bains 2021) [V], and it acts above most of the observed gradient (50 to 62 km).
- SO2 + OH + M to HSO3 and HSO3 + O2 to SO3 + HO2 are in the K12 reaction list [V]. Odd hydrogen is small; the O2 + S and ClCO cycles dominate O2 loss in K12 [V].
- O2 oxidation in gas phase (SO2 + O2) is negligible without catalysis (OWN, standard).
- Jordan, Shorttle, Rimmer 2022, Nat. Commun. 13, 3274, doi:10.1038/s41467-022-30804-8 (https://pmc.ncbi.nlm.nih.gov/articles/PMC9198073/) [V]: biological sulfur metabolisms confined to 47 to 57 km can produce the depletion but need 300 ppm H2S (metabolism A; observed up to about 3 to 5 ppm, expected 10 to 100 ppb) or 300 to 400 ppm CO (B, C; observed 17 to 45 ppm). Rate constant left free; no flux in cm-2 s-1 given. Uses about 150 ppm below and about 10 ppb above.
- NOx in droplets: Ubukata, Karyu, Nakagawa, Koyama, Minamikawa, Kuroda, Terada, Gen 2025, "Uptake of SO2 into Sulfuric Acid Droplets through the Oxidation by NO2 under Venus-Analogous Conditions", ACS Earth Space Chem. 9(6), 1525 to 1533, doi:10.1021/acsearthspacechem.5c00016 [V, Crossref metadata]; conference version EPSC-DPS2025-453 (https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-453.html) [V, abstract]: about 10 um levitated H2SO4 droplet, about 298 K, 1 atm; uptake only with both SO2 and NO2; log10 gamma = 0.572 log10 nNO2 - 15.03 (nNO2 in cm-3); gamma about 1e-7 reproduces the cloud-top SO2. They note the solubility of SO2 in H2SO4 is "extremely low". OWN: gamma = 1e-7 needs nNO2 about 1.1e14 cm-3 (about 5 ppm at 50 km), versus NO about 5.5 ppb (about 1e11 cm-3) at 47 km in K12, i.e. about 1000 times short unless NOx is much higher in the clouds.
- Lead chamber process: Sill 1983, Icarus 53, 10 to 17 [S]; Egan, Ceragioli, Cohen, Holmes, Plane, Patel, "Depletion of Venusian SO2 by liquid phase NOx chemistry", EPSC2026-491, doi:10.5194/epsc2026-491 (https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-491.html) [V, abstract]: droplet chemistry module for the Venus PCM; computes the rate or NOx increases needed; numbers not in the abstract.

### 4d. In-droplet dissolution and S(IV) solubility in 75 to 98 wt% H2SO4

- Zhang, Wang, Dalla Lana, Chuang 1998, "Solubility of Sulfur Dioxide in Sulfuric Acid of High Concentration", Ind. Eng. Chem. Res. 37(3), 1167 to 1172, doi:10.1021/ie9706119 [V, Crossref metadata only; abstract from snippet S]: 60 to 96 wt% acid at 298, 383 and 393 K; heats of solution for 79.01 and 95.91 wt%. Rimmer 2021 summarizes as H = 0.1 to 1 mol/(L bar), increasing with acid strength [V, Rimmer].
- Trend: SO2 solubility falls with acid strength to about 85 wt% and then rises in stronger acid; Henry's law holds up to 1 atm (Russian Chem. Rev. review, https://www.russchemrev.org/RCR3409pdf) [S]. Other data: Hayduk et al. 1988; Markham & Kobe 1941 [S].
- Speciation (OWN, standard chemistry): in 75 to 98 wt% acid (Hammett H0 about -7 to -11) S(IV) is molecular SO2 (physically dissolved, possibly protonated or as SO2.H2SO4 complexes); bisulfite and sulfite are negligible. So acid-base trapping is absent unless a base raises pH (Rimmer, Bains).
- OWN storage-capacity check: dissolved S(IV) at equilibrium = H x pSO2 = (0.1 to 1 M/bar) x (1.5e-4 bar) = 1.5e-5 to 1.5e-4 M. A dissolution-release cycle that carries the 2.7e13 cm-2 s-1 flux down in sedimenting droplets needs C = Phi x tau_sed / V_liq. With column liquid 0.02 to 0.1 g cm-2 (assumption; 0.1 g cm-2 follows from Bains' "1.5% of cloud particle mass in the lower 5 km" with 8e15 g, OWN) and tau_sed 1e6 to 1e7 s, C = 0.8 to 40 M. This is 4 to 6 orders of magnitude above physical solubility, which is why pure dissolution in the acid fails and a base (salt or NH3 at molar levels) is needed. Bains' 9 to 18 M ammonium salts fall in this range. Dai et al. 2024 nevertheless report a dissolution-release cycle driving a "large upward flux of SO2 at 58 km" and buffering by "liquid SO2"; their solubility treatment could not be checked (403).

### 4e. Metal-catalysed S(IV) autoxidation (Fe(III), Mn(II))

- Reviews: Brandt & van Eldik 1995, "Transition Metal-Catalyzed Oxidation of Sulfur(IV) Oxides. Atmospheric-Relevant Processes and Mechanisms", Chem. Rev. 95(1), 119 to 190, doi:10.1021/cr00033a006 (https://www.osti.gov/biblio/31853) [S]; Brandt, Fabian, van Eldik 1994, Inorg. Chem. (Fe(III) mechanism) [S]; Berglund, Fronaeus, Elding 1993, Inorg. Chem. (Mn) [S]; Warneck 2018, PCCP, doi:10.1039/C7CP07584G (pH, S(IV)/Fe(III) ratio and ionic strength control rate and yields) [S]; Martin & Hill 1987, "The iron catalyzed oxidation of sulfur: Reconciliation of the literature rates", Atmos. Environ. 21(6), 1487 to 1490 [S, bibliographic only]; Ibusuki & Takeuchi 1987, Atmos. Environ. 21(7), 1555 to 1560 (Mn(II)/Fe(III) synergism) [S].
- Rate laws: NOT VERIFIED here (publisher pages 403). Textbook forms (Seinfeld & Pandis, citing Martin and co-workers) that I recall: Fe(III), pH 0 to 3.6: R = 6 [Fe(III)][S(IV)]/[H+] M s-1; Mn(II): R about 1000 [Mn(II)][S(IV)] M s-1; synergistic Fe-Mn terms; strong inhibition by ionic strength and sulfate. Treat as [UNVERIFIED] until checked against Martin & Hill 1987 or Seinfeld & Pandis.
- Known features [S]: rate depends on pH via FeOH2+ and HSO3- speciation; Fe(III) reduction by sulfite rate constants increase from pH 2 to 4 (Millero et al. 1995); intramolecular electron transfer in Fe(III)-sulfito complex 0.19 s-1 at 25 C (Lente & Fabian 2002); radical chain via SO3-, SO5-, SO4-.
- Does it work in concentrated acid? No published Venus-relevant kinetics found. OWN reasoning: the catalytic cycle needs HSO3- or SO3^2- to bind Fe(III) and the inverse [H+] dependence implies near-zero rates at H0 of -7 to -11; sulfate complexing and very high ionic strength further inhibit; and Fe(III) in 70 to 98 wt% acid is largely bound as rhomboclase and acid ferric sulfate (Jiang et al. 2024). If droplets were buffered to pH about 1 (Rimmer), the textbook Fe law would give k_eff = 60 [Fe(III)] s-1; the OWN required first-order loss of dissolved S(IV) is 0.005 to 0.25 s-1 (from 2.7e13 cm-2 s-1, liquid 0.02 to 0.1 g cm-2, S(IV) 1.5e-5 to 1.5e-4 M), so [Fe(III)] of about 1e-4 to 4e-3 M would suffice, well below the about 0.3 M implied by 1 wt% Fe (Jiang 2024). Iron supply is not limiting in that case; acidity and oxidant supply are.
- Oxidant requirement (OWN): 1 O2 per 2 S(IV); for 2.7e13 cm-2 s-1 this is 1.35e13 O2 cm-2 s-1, about 2.3 times the total photochemical O2 production above 47 km (5.8e12 cm-2 s-1, K12). With 10 ppm O2 in a 48 to 60 km layer (column about 1e20 cm-2) the O2 turnover time would be about 3 months. The product H2SO4 rains out and must be reduced again below the clouds (SO3 + CO to SO2 + CO2), so the lower atmosphere CO supply must match too (B&Z give lower-atmosphere CO-CO2 cycling 5e12 to 5e13 cm-2 s-1, Kzz dependent) [V].
- Jiang et al. 2024, Sci. Adv. 10, eadg8826, doi:10.1126/sciadv.adg8826 (https://pmc.ncbi.nlm.nih.gov/articles/PMC10776003) [V]: Fe2+ and Fe3+ in droplets "will sequester some SO2 into iron minerals", but this "is a tiny fraction of the total SO2 depletion"; sulfate decomposes below the clouds to restore SO2; Fe needed for the UV absorber 1 to 2 wt%; exogenous delivery gives at most 1e-3 wt%.

### 4f. Polysulfur and S allotropes

- Rimmer 2021 [V]: to explain the depletion this way, 80% of the SO2 would have to go to S allotropes; 20% to H2SO4, 20% to balance the reducing power, and 60% via 2SO2 to S2 + 2O2, which would predict about 150 ppm extra O2 above the clouds (or depleted CO, opposite to what is seen). Not considered further.
- Krasnopolsky 2012 [V]: aerosol sulfur production and flux into the lower atmosphere only 5.5e8 cm-2 s-1 (5e11 adopted in the 2007 lower-atmosphere model), i.e. 4 to 5 orders of magnitude below the required sink.
- Bierson & Zhang 2020 [V]: S8 flux of -1e7 cm-2 s-1 from the upper boundary as a parameterized source; a few ppm Sx below 35 km possible but unobserved.
- M. Lefevre, F. Lefevre, Maattanen, Skog, Frandsen, Stolzenbach, Braude 2026, "The impact of the sulfur allotropes and sulfur hydrides on the Venus cloud chemistry", JGR Planets 131, e2025JE009523; arXiv 2610.36979 (https://arxiv.org/abs/2610.36979) [V, abstract]: first 3D (Venus PCM) study; gas S8 dominates below clouds; condensed polysulfur from about 30 km to above 100 km, condensed S2 most abundant; in the upper cloud polysulfur is a reservoir "equivalent to a few ppmv"; H2S near ppmv below the cloud base. OWN: a few ppmv is about 2% of the 130 ppm to be removed.
- Ghosh, Rani, Yang, Willacy, Rimmer, Majumdar, arXiv 2512.12270 (ApJ accepted) [V, abstract]: S(1D) and SO(1Delta) network in XODIAC; little effect above 60 km; S3 and S4 still under-predicted; a 1 ppm near-surface S source raises them by 1 to 2 orders.

### 4g. 2023 to 2026 papers and abstracts (new or updated explanations)

- Dai, Shao, Gu, Sheng 2023 A&A 679 A155 (high cloud Kzz, Section 2) [V abstract].
- Dai, Shao, Sheng 2024 A&A 689 A55 (dissolution-release cycle; SO depletes O2 near 70 km) [V abstract].
- Dai, Shao, Zhang, Cui, Fan, EGU25-2524 (https://meetingorganizer.copernicus.org/EGU25/EGU25-2524.html) [V abstract]: binary H2SO4-H2O condensation model; upper cloud H2SO4 supersaturation set by chemical production; semi-analytical cloud model (about 15 s per run); "rapid dissolution and release of SO2" makes a strong gradient in the clouds; liquid SO2 may buffer sulfur species; the sulfur cycle could affect O2.
- Ubukata et al. 2025 ACS ESC (NO2-driven reactive uptake, gamma about 1e-7 needed) [V metadata, abstract].
- Egan et al. EPSC2026-491 (NOx liquid-phase chemistry in Venus PCM) [V abstract].
- Mendi-Martos et al. EPSC2026-821 (Rimmer salts in Venus PCM) [V abstract].
- M. Lefevre et al. 2026 JGR Planets (polysulfur reservoir of a few ppmv) [V abstract].
- Mogul, Zolotov, Way, Limaye EPSC-DPS2025-1089 and Mogul & Limaye 2025 JGR Planets (PV aerosol = H2SO4 + Fe2(SO4)3 + H2O; LNMS/LGC SO2 is pyrolysis product) [V abstract; S for JGR paper]. Implication: iron sulfate at about 16 wt% of aerosol would be a large S(VI) reservoir; Fe2(SO4)3 decomposition releases SO2 and O2 below the clouds.
- Woitke, Scherf, Helling, Rimmer et al. 2025, "Prediction of sulphate hazes in the lower Venus atmosphere", arXiv 2508.20790 (PSJ accepted) [V abstract]: K2SO4 above about 15.5 km, Na2SO4 above about 9.5 km, FeS2 above about 2.4 km; sub-0.3 um particles reach the cloud base; about 100 particles cm-3 at 45 km. No SO2 uptake numbers in the abstract. OWN: this is a possible route for Na and K to the cloud base, relevant to Rimmer's salt flux, but as sulfates (H-free), which Rimmer says cannot deplete SO2.
- Jordan et al. 2022 Nat. Commun. (metabolisms fail on reductant limits) [V].
- Petkowski, Seager, Grinspoon, Bains et al. 2024 Astrobiology, arXiv 2401.04708: lists SO2 depletion as unexplained (99.9% removal vs about 20% predicted) [V-notes].
- No 2025 to 2026 Seager or Bains paper with a new SO2 sink mechanism was found in searches.

---

## 5. O2 in the clouds and its supply

- PV LGC: 43.6 ppm at 51.6 km (tabulated 44 +/- 25), 16 +/- 7 ppm at 41.7 km, none at 21.6 km; Venera 14 GC: 18 +/- 4 ppm averaged over 35 to 58 km; other Venera limits < 20 ppm below 42 km, < 50 ppm below 60 km [V via Bains 2021; V-notes via Petkowski 2024].
- Above clouds: < 3 ppm (1974 and 1995) and < 0.3 ppm (1982) at the cloud top, cited by Aoki et al. EPSC2026-294 (https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-294.html) [V abstract]; Subaru/HDS search on 17 June 2025, R about 160,000, result not in the abstract. Jordan 2022 quotes an "upper limit on its abundance of < 2.8 ppm" and a controversial about 70 ppm cloud detection [V]. Column limit 8e17 cm-2 above 65 km (Trauger & Lunine 1983; Krasnopolsky 2006) [V, via K12].
- Models: K12 O2 column 7.6e18 cm-2, 10 times the limit; total O2 production 5.8e12 cm-2 s-1 (60% O + ClO, 23% O + NO2, 12% O + O + M, 5% O + OH); 80% of O atoms from CO2 and SO2 photolysis end as O2; losses 57% ClCO cycle, 43% S + O2 [V]. CO2 photolysis column rate 4.7e12 cm-2 s-1 [V]. B&Z O2 column 5e18 to 2e20 cm-2 versus observed (Marcq 2017) 0.8e18 to 10e18 [V]. Bains 2021 model about 1 ppm at 50 to 60 km [V]. Dai 2024: SO near 70 km "significantly depletes O2" [V abstract].
- Possible artefact: Mogul et al. 2025 attribute PV mass-spectrometer gas signals below about 51 km to aerosol pyrolysis, with O2 in the decomposition stoichiometry; ferric sulfate decomposition yields SO2 and O2. Whether this explains the LGC O2 is not shown in what I read [V abstract for the EPSC version; S for the JGR paper].
- Lightning O2 production is 4 to 5 orders of magnitude too low (Bains 2021) [V].
- OWN implication for catalytic sinks: an O2-driven in-cloud autoxidation sink at Kzz = 1e4 needs about 1.35e13 O2 cm-2 s-1. The only known O2 source (CO2/SO2 photolysis above about 60 km) supplies about 5.8e12, most of it at 70 to 100 km, and O2 must then be mixed down to 50 to 60 km against the same Kzz. So an O2-based redox sink fails by at least a factor of 2 even if every photochemical O2 molecule reached the lower cloud, unless Kzz in the gradient region is below about 4e3 cm2 s-1 (OWN, from the 2e9 x Kzz scaling) or O2 has an unknown in-cloud source (Bains' NH3 reaction 3 is one such proposal).

---

## 6. Open items for the budget test

1. Pick Kzz in the 50 to 62 km gradient region; everything scales with it.
2. Decide whether to use LNMS/LGC SO2 below 51 km at all (Mogul 2025 says no).
3. Get Zhang et al. 1998 Henry's constants (60 to 96 wt%, 298 to 393 K) and extrapolate to Venus cloud T (about 300 to 370 K) and 75 to 98 wt%.
4. Verify the Fe(III) and Mn(II) rate laws (Martin & Hill 1987; Seinfeld & Pandis Table 7) and their pH and ionic strength limits.
5. Read Dai et al. 2024 full text (403 here) for their SO2 solubility, cloud liquid content and 58 km flux numbers.
6. Cloud liquid column (0.02 to 0.1 g cm-2 assumed) should be replaced with a measured value (Knollenberg & Hunten 1980 LCPS mass loadings).
