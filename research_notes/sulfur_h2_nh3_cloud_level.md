# Elemental sulfur in the cloud particles, and H2 and NH3 at cloud level (45 to 70 km)

Compiled 2026-12-17 for the SO2 depletion tests. Two questions:
(1) Is there elemental sulfur (S8, polymeric Sx, S3, S4) in the upper cloud and haze particles?
(2) What is known about H2 and NH3 at 45 to 70 km?

Tags: [read] = I read the statement in the full text or in an official abstract record. [snippet only] = I saw it only in a search
snippet, a secondary summary or a citation inside another paper and did not open the primary source. [calc] = my own arithmetic.
[notes] = taken from another file in this folder. Numbers are quoted as the source gives them.

Working copies of downloaded texts and spectra: /tmp/claude-0/s/021007630995/scratchpad/sh3/ (scratchpad, may be cleared).

---

## 0. Bottom line

1. **No observation has detected or excluded elemental sulfur in the upper cloud particles.** All evidence for S in particles is
   from the lower and middle cloud (Vega, Venera), is elemental (XRF counts total S, not S oxidation state) or is tentative
   (Vega reaction gas chromatography). No formal observational upper limit on the S8 mass fraction of mode 1 or mode 2 particles
   was found anywhere.
2. **Refractive index argues against much sulfur in mode 2 at the cloud top, but leaves room for some.** Ground polarimetry gives
   n = 1.44 +/- 0.02 at 550 nm; sulfur has n about 1.99 (solid). VMC glory fits range 1.44 to 1.53, and the high end was explicitly
   attributed to FeCl3 or sulfur. A simple Lorentz-Lorenz mix puts the glory range at about 2% to 21% sulfur by volume [calc].
   About 20% of Vega mode 1 particles had n = 1.7 +/- 0.1, which Mills et al. (2007) say "can be understood if they are sulfur".
3. **Models now disfavour sulfur as the main UV absorber at the cloud top** (Pollack 1980, Mills 2007, Krasnopolsky 2016,
   Lefèvre 2026), but Lefèvre et al. (2026) still find condensed polysulfur is a reservoir of about 0.5 to 4 ppmv S in the upper
   cloud. They say explicitly that this sink is "not large enough to explain the SO2 vertical gradient in the clouds".
4. **H2 at cloud level has never been measured.** The only in situ value is a non-detection (PV LGC, upper limit < 10 ppm,
   52 to 22 km). Model values are about 4.5 ppb (Krasnopolsky 2012). The PV LNMS m/z 2 channel is not usable for H2 because of a
   large background and a possible He2+ contribution.
5. **NH3 at cloud level is only tentatively reported in situ** (Venera 8 indicator 0.01% to 0.1% at about 45 to 32 km; Mogul 2021
   LNMS m/z 17.026, tentative and dominated by 13CH4). Remote upper limits above the clouds are 0.3 ppbv (TEXES, cloud top) and
   < 0.2 ppbv at 65 km (SOIR), which is 5 to 6 orders of magnitude below the Venera 8 numbers.

---

## A. Elemental sulfur in the cloud particles

### A1. Historical proposals (sulfur as the UV absorber)

- **Hapke and Nelson (1975), J. Atmos. Sci.** "Evidence for an elemental sulfur component of the clouds from Venus
  spectrophotometry". Proposed S8 as the second (near UV) absorber. I did not open the paper; an earlier BAAS abstract by Hapke,
  Nelson, Woodman and Barker (1974) has the same title idea. [snippet only]
- **Young (1977), Icarus 32, 1, "An improved Venus cloud model"**, and **Young (1983), Icarus 56**. Mills et al. (2007) say
  "S8 was proposed by Hapke and Nelson [1975] and Young [1977, 1983] as the second absorber since it absorbs strongly in the UV."
  [read, Mills 2007]
- **Young (1983), "Venus cloud microphysics", Icarus 56, doi:10.1016/0019-1035(83)90174-4.** NTRS abstract [read]:
  sulfuric acid does not wet sulfur, so mixed drops have sulfur shells, not sulfur cores; fully coated drops cannot coalesce,
  which may explain mode 3; the sulfur coat may explain the unusually low nephelometer refractive indices. Quote:
  "There appears to be about an order of magnitude less elemental sulfur than sulfuric acid in the clouds."
  https://ntrs.nasa.gov/citations/19840037455
  (A search summary said "an order of magnitude more sulfur"; the NTRS abstract says "less". Use "less".)
- **Pollack et al. (1980), JGR 85, 8141 to 8150, doi:10.1029/JA085iA13p08141.** At least two absorbers: SO2 below 0.32 um and a
  second absorber above 0.32 um, concentrated near the top of the upper cloud and largely absent from the middle and lower
  clouds; Cl2 matched best among candidates tested (about 1 ppm needed). [read, GISS abstract page]
  https://www.giss.nasa.gov/pubs/abs/po02000x.html
  Mills et al. (2007): "Pollack et al. [1980] showed that the spectral characteristics of S8 were inconsistent with those of
  the second absorber." [read]
- **Toon, Turco and Pollack (1982), Icarus 51, 358 to 373, "The ultraviolet absorber on Venus: amorphous sulfur".** NTRS abstract
  [read]: "Independent pieces of evidence, discovered recently, suggest now that amorphous sulfur is the so-called UV
  absorber"; a physical-chemical cloud model "shows that sulfur should form there"; particle characteristics, optical data and
  cloud morphology are cited as evidence. https://ntrs.nasa.gov/citations/19830031348
  Mills et al. (2007) summarise Toon et al. (1982) as proposing metastable S3 and S4 that relax to S8 particulates; S3 and S4
  cross sections "peak around 400 and 520 nm, respectively"; "these sulfur allotropes can account for the high real refractive
  index of the upper cloud material, and the bimodal size distribution"; but "there has been no positive detection of S3 or S4
  to date" and their photolysis lifetimes are "close to 1 second in the upper cloud". [read]
- **Mills, Esposito and Yung (2007), "Atmospheric composition, chemistry, and clouds", AGU Geophys. Monogr. 176, 73 to 100.**
  Full text [read]: https://authors.library.caltech.edu/records/4gr9c-e3y25/files/Yung_2007p73.pdf
  Key statements:
  - Against S8 as the second absorber: its vertical profile does not match (S8 "precipitates as a solid", and "the idea of
    these particles hiding inside sulfuric acid aerosols has been discounted by Young [1983]"); its lifetime above the clouds is
    much longer than the < 3 hour lifetime of small dark markings.
  - "The presence of thiozone (S3) and polysulfur (Sx) in the clouds has been inferred [Porshnev et al., 1987], but there has
    not been a definitive detection of Sx in the middle atmosphere."
  - Vega IPF XRF (Andreichikov 1987) found S, Cl and P. "The refractive index 1.7 estimated for some of the particles
    registered in ISAV-A experiment can be understood if they are sulfur. Some evidence for the presence of sulfur aerosols in
    clouds is also found in the analysis of the SIGMA-3 and IPF results."
  - Mode 3: XRF (Surkov 1979) showed "about ten times as much chlorine as sulfur", while Venera 13 and 14 showed "a large
    sulfur to chlorine ratio, the opposite".
- **Knollenberg and Hunten (1980), JGR 85, 8039 to 8058** (LCPS). Conclusion 1 [read]: "Mode 1 in all cloud regions is a
  background aerosol population with high number density but little optical depth except in the UV. Free sulfur,
  extra-Venusian materials, and pure H2SO4 are candidates. The mode 1 aerosols seem to be rich in sulfur compounds, but are
  likely polyparticle collections of various chemistry." In the text they also say "the bulk of the mass in mode 1 is sulfuric
  acid or sulfates. In the upper cloud region it is probably mostly sulfuric acid." Mode 2 = sulfuric acid; mode 3 = crystalline,
  high aspect ratio. https://www.astrobio.k.u-tokyo.ac.jp/imamura/wp/wp-content/uploads/2020/08/Knollenberg_Hunten_1980.pdf
- **Carlson et al. (2016), abstract, International Venus Conference, Oxford.** Per Titov et al. (2018): "some of sulphur
  allotropes could form aerosols at cloud level on Venus producing a good spectral match to the Venus albedo. However, concerns
  have been raised over whether the vertical distribution of polyatomic sulphur would match that of the unknown UV absorber."
  Pérez-Hoyos et al. (2018) "did not include sulphur allotropes recently suggested by Carlson et al. (2016)". [read, Titov 2018;
  the Carlson abstract itself not found]

### A2. Refractive index constraints

| Constraint | Value | Source | Tag |
|---|---|---|---|
| Ground polarimetry, mode 2 at cloud top | n = 1.44 +/- 0.02 at 550 nm, r about 1 um, attributed to about 75 wt% H2SO4 | Hansen and Hovenier (1974), via Titov 2018 | [read, Titov] |
| Upper haze (submicron, r_eff 0.25 to 0.29 um) | n = 1.435 to 1.45 at 0.55 um, "in agreement with sulphuric acid" | Kawabata 1980, Sato 1996, Braak 2002 etc., via Titov 2018 | [read, Titov] |
| PV/Venera nephelometers and LCPS, modes 2 and 2' | n = 1.35 to 1.50; nephelometry "does not provide a strong constraint" on mode 0/1 (near Rayleigh) | Knollenberg and Hunten 1980; Ragent et al. 1985, via Titov 2018 | [read, Titov] |
| PV nephelometer, lower cloud 49 km | 1.32 +/- 0.03 assuming spheres (too low for H2SO4) | Petkowski et al. 2024 citing Knollenberg 1980, Ragent and Blamont 1979 | [read, Petkowski] |
| Vega ISAV-A, mode 1 | about 80% with m = 1.4 +/- 0.1; about 20% with m = 1.7 +/- 0.1; mode 2 m = 1.4 +/- 0.05 | Titov 2018 | [read] |
| Vega, sub-cloud haze (Gnedykh et al. 1987) | m = 2, 5e4 to 5e5 cm-3, 0.1 to 2 mg m-3, down to about 35 km (night side) | Titov 2018 | [read] |
| VMC glory (Venus Express) | n = 1.44 to 1.53 at the cloud top; the high end "too high to be explained by sulphuric acid/water mixtures"; authors "suggested this material to be ferric chloride or sulphur" | Petrova et al. 2015; Markiewicz et al. 2018, via Titov 2018 | [read, Titov] |
| VMC 965 nm (Shalygina 2015) | 1.44 to 1.45 at 40 to 60 S vs 1.45 to 1.47 elsewhere | Titov 2018 | [read] |
| SPICAV-IR polarimetry | n = 1.42 +/- 0.02 at 1.1 um (preliminary) | Rossi et al. 2015, via Titov 2018 | [read] |
| Sulfur coating and glory | Covering droplets with native sulfur "should reduce the observed optical phenomenon of glory in upper clouds, as shown by Petrova et al. (2018)" | Zolotov 2026 (arXiv 2409.13256) | [read, Zolotov] |
| Solid orthorhombic sulfur | n measured 0.4 to 2.0 um; about 1.99 | Sasson et al. 1985, Icarus 64, 368 | [read NTRS abstract for scope; "about 1.99" is snippet only] |

Mixing estimate [calc, own]: Lorentz-Lorenz volume mixing of an n = 1.43 acid with n = 1.99 sulfur gives sulfur volume
fractions of about 2% (n = 1.44), 7% (1.46), 9% (1.47), 15% (1.50) and 21% (1.53). Using densities 2.07 (S) and 1.83 (acid)
g cm-3 (assumed), the 1.53 case is about 23 wt% S. Caveat: sulfur is insoluble in the acid, so it would be a coating or a separate
particle, not a homogeneous mix; a coated sphere scatters differently from an effective-medium sphere, and Petrova (2018)
argues a coat would suppress the glory. Treat these numbers as an order-of-magnitude ceiling, not a retrieval.

Inference [calc]: n = 1.44 +/- 0.02 from ground polarimetry allows at most a few percent S by volume in mode 2 at the cloud top
if n_acid is 1.43. The 1.7 population of Vega mode 1 would need roughly half its volume as S under the same rule, or pure S
if mixed with something else.

### A3. In situ elemental and chemical evidence (lower and middle cloud only)

All of these sample the 47 to 63 km column. None isolates the upper cloud (above about 57 km) or distinguishes S(0) from sulfate.
Details on iron and chlorine are in `venus_cloud_iron_insitu.md` [notes].

- **Vega 1 and 2 IPF XRF (Andreichikov 1987).** Found S, Cl and P; "little iron but strong signatures of sulphur, chlorine and
  phosphorus in the lower cloud" (Titov 2018, Fig. 26) [read]. "In the altitude range of 52 to 47 km, the abundance of
  phosphorus appears to be on the same order as the abundance of sulfur ... Above 52 km, no phosphorus was detected"
  (Petkowski 2024) [read]. Vega XRF "could not measure elements lighter than phosphorus" (Petkowski 2024 footnote) [read].
  Zolotov: Andreichikov "suggested that abundant sulfur exists in the primary cloud aerosol at altitudes of 47 to 61 km", but
  Krasnopolsky (1989) "questioned the validity of such a model-based interpretation" [read, via notes].
- **Vega 1 aerosol collector and pyrolyser with mass spectrometer (Surkov et al. 1986).** 0.3 mg m-3 Cl and 2 mg m-3 S (Titov
  2018 [read]); the NASA TM gives lower limit H2SO4 2.0 mg m-3 at 62 to 54 km [read, notes].
- **Vega reaction gas chromatography (Porshnev et al. 1987; Gel'man et al. 1986).** Zolotov: "tentatively indicated a
  H2SO4/Sn mass ratio of about 7 to 10 in the aerosol" [read]. Titov: Vega GC sulfur to sulfuric acid 1:7 and Vega
  nephelometer plus spectrometer 1:10 (Gnedykh 1987) [read]. This is the only number resembling an S(0) mass fraction, and it
  is for the middle and lower cloud.
- **Venera 12 and 14 XRF.** Venera 12 (Surkov 1982a): S mass load 0.1 mg m-3 and Cl/S about 21 at 47 to 54 km. Venera 14
  (Surkov 1982b): S 1.1 +/- 0.13 mg m-3, Cl/S about 0.09, 47 to 63 km. [read, Zolotov via notes]
- **Pioneer Venus LNMS.** At 51.3 km, m/z 31.972 (32S+) had at most 8 calculated counts beside 327 for O2+ at 31.990
  (Mogul et al. 2021, Table 1) [read]. Mogul et al. (2021) note the LNMS inlets "were designed to restrict entry" of
  particulate species such as P2O5 [read], so absence of S+ says little about S8 in particles. Toward the surface S+ rises to
  "<= 700 counts" with H2S and COS+ spikes (Mogul 2025) [read]. Zolotov notes H2S and OCS release from captured aerosols
  "indirectly suggests the presence of inorganic and/or organic compounds that contain reduced sulfur" [read].

### A4. Modelling of condensed sulfur in the clouds

- **Krasnopolsky (2016), "Sulfur aerosol in the clouds of Venus", Icarus 274, 33 to 36, doi:10.1016/j.icarus.2016.03.010.**
  Per Titov 2018 [read]: sulfur produced below the clouds "should condense near 48 km and form an aerosol layer ... with mass
  loading of about 10% of that in the lower cloud layer", similar to the Vega 1:10 and 1:7 ratios. Per Zolotov [read]: based on
  xS8 = 2.5 ppm at 47 km from his 2013 model; "the lower cloud layer could contain 10 wt% sulfur" and "the mass loading of Sx
  sharply decreases toward the cloud top". Press coverage: sulfur aerosol cannot be the near-UV absorber; FeCl3 plus H2SO4
  favoured [snippet only] https://phys.org/news/2016-04-dark-stripes-uv-images-venus.html
- **Titov (2018) review** [read]: "All photochemical models since Yung and DeMore (1982) predicted negligible abundances of
  aerosol sulphur in the upper cloud layer"; "polyatomic sulphur is not soluble in sulphuric acid". Also "elemental sulphur
  and its S3 and S4 allotropes fail to fit the observed near-UV absorption."
  https://doi.org/10.1007/s11214-018-0552-z
- **Zhang et al. (2012)**: S8 solid the most abundant condensed allotrope in the clouds at a mixing ratio of 1e-12 (as cited in
  Lefèvre 2026) [read, Lefèvre]. Krasnopolsky (2012) and Zhang (2012) nominal Sn (mainly S8) 1e-12 to 1e-9 at 47 to 60 km
  (Zolotov) [read].
- **Lefèvre, Lefèvre, Määttänen, Skog, Frandsen, Stolzenbach and Braude (2026), JGR Planets 131, e2025JE009523,
  arXiv:2610.36979** (3D Venus PCM with condensing allotropes and updated cross sections) [read, full text]:
  - "Polysulfur can therefore not be the unknown absorber at cloud-top altitudes." Gas phase allotropes above 55 km "typically
    below 1e-16".
  - Condensed allotropes present from 30 to above 100 km; peak around 70 km for S2 and S3, 50 km for S4, 55 km for S8. Condensed
    S2 dominates; S8 condensed only above 70 deg latitude. They "could serve as precursors of aerosols" and as CCN.
  - Reservoir: "about 0.5 ppmv of sulfur at cloud-top altitudes with a tropospheric SO2 at 10 ppmv, and about 4 ppmv with a
    tropospheric SO2 at 150 ppmv"; about 1 ppmv at the cloud bottom.
  - "Sulfur allotropes are therefore a substantial sulfur sink but not large enough to explain the SO2 vertical gradient in the
    clouds."
  - Conversion [calc]: 1 ppmv of S atoms is about 0.35 mg m-3 at 60 km (0.236 bar, 263 K) and 0.16 mg m-3 at 65 km. So 0.5 to
    4 ppmv is roughly 0.1 to 1.4 mg m-3 of S, comparable to the upper cloud mass loading. (Check whether "ppmv of sulfur" means
    S atoms; the paper writes "ppmv of equivalent sulfur (Sigma_x [Sx])", which may count molecules, not atoms.)
- **Karyu et al. (2026), arXiv:2612.16500** (preprint): S8 vapour as a nucleus source; "without the sulfur allotrope, the total
  cloud opacity decreases by about 40%"; sulfur allotrope particles "can form in the cloud layer". S8 production set to 1/16
  of the H2SO4 production rate; S8 density 2000 kg m-3 [read]. See `mode3_particles.md` [notes].
- **Pinto et al. (2021) Nat Commun 12:175** and **Francés-Monerris et al. (2022) Nat Commun 13:4425**: (SO)2 routes to S2O and
  polysulfur in the upper atmosphere; Lefèvre (2026) says their gas phase allotropes (1e-10 to 1e-15) are higher because they
  omit photolysis of x > 2 and condensation [read, Lefèvre].

### A5. What upper limits exist on S8 mass fraction in particles?

None found as a measured upper limit. The closest numbers:
- Young (1983) estimate: about 10 times less elemental S than H2SO4 in the clouds [read].
- Vega GC: H2SO4/Sn mass about 7 to 10 (middle and lower cloud, tentative) [read, Zolotov and Titov].
- Krasnopolsky (2016) model: about 10 wt% S in the lower cloud, falling sharply toward the cloud top [read, Zolotov].
- Refractive index ceilings [calc]: a few vol% in mode 2 at the cloud top from n = 1.44 +/- 0.02; up to about 20 vol% if the
  glory high end (1.53) is sulfur.
- Mills (2007): S8 particles would "still absorb UV photons below the upper clouds", conflicting with Venera 14 and Tomasko
  1980 absorption confined to about 58 to 62 km [read]. This is the strongest optical argument against much S8 in the middle
  and lower cloud, and it is a profile argument, not a mass limit.

### A6. Related: OSSO, S2O and polysulfur spectra (see `uv_absorber_alternatives_and_probes.md`)

- Frandsen et al. 2016 GRL (OSSO) and Frandsen et al. 2020 (calculated S2O, OSSO, S3 cross sections in the MPI atlas); Egan
  et al. 2025 GRL finds OSSO about 3 orders of magnitude too low [notes].
- Pérez-Hoyos et al. 2018 (MESSENGER MASCS): absorber k peaks at 0.34 +/- 0.03 um, FWHM 0.14 +/- 0.01 um; best single species
  S2O (irradiated) and S2O2; argue for a second absorber at 0.4 to 0.5 um "such as S4". https://arxiv.org/abs/1801.03820
  [notes, and Titov 2018 read]

---

## B. Sulfur optical data usable in a 280 to 700 nm radiative fit

### B1. Downloadable gas-phase tables (MPI-Mainz UV/VIS Spectral Atlas) [read, files downloaded]

Atlas citation: Keller-Rudek et al. (2013), ESSD 5, 365, doi:10.5194/essd-5-365-2013. **There is no S8 entry** in the atlas
"Inorganic S-compounds" directory (checked the listing, 2026-12-17). Raw data files (two columns, nm and cm2 per molecule):

- S3, Billmers and Smith (1991), 723 to 843 K, 350 to 475 nm (25 nm steps):
  https://www.uv-vis-spectral-atlas-mainz.org/uvvis_data/cross_sections/Sulfur%20compounds/Inorganic%20S-compounds/S3_BillmersSmith%281991%29_723-843K_350-475nm.txt
  Values: 350 nm 2.676e-17; 375 nm 5.074e-17; 400 nm 5.869e-17 (max); 425 nm 3.401e-17; 450 nm 8.221e-18; 475 nm 1.950e-18.
- S4, Billmers and Smith (1991), 723 to 843 K, 425 to 575 nm:
  https://www.uv-vis-spectral-atlas-mainz.org/uvvis_data/cross_sections/Sulfur%20compounds/Inorganic%20S-compounds/S4_BillmersSmith%281991%29_723-843K_425-575nm.txt
  Values: 425 nm 1.34e-19; 450 nm 2.54e-18; 475 nm 3.40e-18; 500 nm 5.20e-18 (max); 525 nm 3.52e-18; 550 nm 2.27e-18;
  575 nm 1.82e-18.
  Atlas comment: molar absorptivities from Billmers and Smith Table II converted with factor 3.8235e-21. Primary: R. I. Billmers
  and A. L. Smith, J. Phys. Chem. 95, 4242 to 4245 (1991), doi:10.1021/j100164a015.
  Note: the 25 nm grid puts the S4 maximum at 500 nm; Mills (2007) quotes "around 520 nm" [read].
- S3, Frandsen (2020), calculated, 0 K, 244.97 to 482.22 nm (497 points; max 3.76e-17 at 372.2 nm):
  https://www.uv-vis-spectral-atlas-mainz.org/uvvis_data/cross_sections/Sulfur%20compounds/Inorganic%20S-compounds/S3_Frandsen%282020%29_0K_244.97-482.22nm%28calc%29.txt
- S2, Stark et al. (2018), 370 K and 823 K, 240.96 to 282.49 nm (high resolution, about 290,000 lines; header gives units of
  1e-16 cm2 and wavenumber):
  https://www.uv-vis-spectral-atlas-mainz.org/uvvis_data/cross_sections/Sulfur%20compounds/Inorganic%20S-compounds/S2_Stark%282018%29_823K_240.96-282.49nm.txt
  (370 K file: same path with 370K.)
- Also in the atlas (calculated, Frandsen 2020): cis-OSSO, trans-OSSO, S2O2(C1), S2O, c-S2O; and S3O isomers [read listing].

Local copies: /tmp/claude-0/s/021007630995/scratchpad/sh3/spec/

### B2. Calculated S2 to S8 cross sections (gas)

- **Skog and Frandsen (2025), "UV-Vis spectral simulation of polysulfur species using the nuclear ensemble approximation",
  PCCP 27, 22679 to 22697, doi:10.1039/D5CP02991K, open access (CC BY 3.0).** Linear-S3 and trigonal-S4 "absorb in the 320 to
  400 nm window, while S8 shows negligible absorption in the 320 to 400 nm range"; absolute cross sections for photochemical
  models are provided [snippet only; RSC pages returned 403]. ESI PDF: https://www.rsc.org/suppdata/d5/cp/d5cp02991k/d5cp02991k2.pdf
  [snippet only]. No Zenodo deposit found. Lefèvre et al. (2026) Fig. 1 compares these with Billmers and Smith, Mills (1998) and
  Stark (2018) for S2, S3, S4 and S8 gas [read].
- Gas S8 photolysis in exoplanet models used Meyer (1976) cross sections (Zahnle et al. 2016, via Lefèvre 2026) [read].

### B3. S8 in solution (molar absorptivity)

- **S8 in methanol: epsilon = 6730 M-1 cm-1 at 263 nm** "which has been reported previously" (Bolton and Pluth 2020, Chem. Sci.
  11, 11777, doi:10.1039/d0sc04137h, citing their ref. 34) [read]. https://pmc.ncbi.nlm.nih.gov/articles/PMC8162768/
  Ref. 34 appears to be Steudel, Jensen, Göbel and Hugo (1988), Ber. Bunsenges. Phys. Chem. 92, 118, doi:10.1002/bbpc.198800031
  [inferred from reference order, not checked].
  As a cross section [calc]: 6730 x 3.8235e-21 = 2.57e-17 cm2 per S8 at 263 nm.
- S8 in ethanol: about 10^3.6 at 262.5 nm (Bass 1953, J. Chem. Phys. 21, 80) [snippet only, garbled in the snippet].
- **S8 in 95 to 100% H2SO4**: after 12 h at 75 C the clear solution has the same spectrum as S8 in hexane; bands at 225, 260 and
  320 nm (colloidal when freshly saturated); "sulphur is present as S8 molecules in 95 to 100% H2SO4"; polysulfur cations need
  oleum [notes, `acid_stable_dyes.md`].
- No digital table of S8 molar absorptivity in cyclohexane or CS2 from 280 to 450 nm was found. The solution band is below
  300 nm with a weak tail toward 400 nm; a secondary database gives an onset "around 400 nm" [snippet only].

### B4. Solid and liquid sulfur optical constants

- **Fuller, Downing and Querry (1998), "Orthorhombic sulfur (alpha-S)", in Palik (ed.), Handbook of Optical Constants of Solids
  III, Academic Press.** Tabulated n and k. Gao et al. (2017) plot n (about 1.9 to 2.5) and k (about 1 down to 1e-7) from 0.3 to
  1.0 um using this source; k rises steeply at short wavelength [read, Gao 2017 Fig. 3 and text].
  Gao et al. 2017, AJ 153, 139, arXiv:1701.00318: https://arxiv.org/abs/1701.00318
  This is the best available n, k table for solid S8 at 300 to 700 nm. Not freely downloadable (book); digitize from Gao Fig. 3
  or obtain the handbook.
- Absorption edge temperature shift about 0.23 nm per K (Meyer et al. 1972, via Gao 2017) [read]. Higher T shifts the edge red.
- **Sasson, Wright, Arakawa, Khare and Sagan (1985), Icarus 64, 368 to 374**: real index of liquid and solid orthorhombic sulfur
  0.4 to 2.0 um; imaginary index measured only for liquid sulfur [read, NTRS abstract]. https://ntrs.nasa.gov/citations/19860044989
- Fuller et al. (1991) Appl. Opt. 30, 4081: IR (2 to 56 um) n about 1.92 to 2.09 by polarisation [snippet only].
- refractiveindex.info and the Oxford ARIA archive have no elemental sulfur entry (checked catalogue and listing) [read].
- Polymeric or hot sulfur: Meyer (1976) Chem. Rev. 76, 367 is the standard review of allotrope spectra (cited by Gao and
  Lefèvre) [snippet only for content]. Gao (2017): S3 and S4 contamination of S8 haze "would push the UV absorption edge to longer
  wavelengths" [read].

---

## C. H2 at cloud level and above

| Source | Altitude | Result | Tag |
|---|---|---|---|
| Pioneer Venus LGC (Oyama et al. 1980, p. 7898, Table 3) | 52 to 22 km | H2 "Not detected"; "If present, upper limit < 10 ppm" | [read, Johnson and de Oliveira 2019 compilation, PMC6839549] |
| PV Orbiter ion mass spectrometer plus photochemical model (Kumar, Hunten and Taylor 1981, GRL 8, 237, doi:10.1029/GL008i003p00237) | below 140 km | about 10 ppm, derived from H2+ ions | [read, compilation; abstract wording snippet only] |
| Venera 13 and 14 GC (Mukhin et al. 1982) | 29 to 37 km | "abundant O2 and H2" with 80 +/- 40 ppmv H2S; "commonly considered incorrect (Krasnopolsky 1986)" | [read, Zolotov 2026]; actual H2 number not found |
| Pioneer Venus LNMS at 51.3 km (Mogul et al. 2021, Table 1) | 51.3 km | 22,016 counts at m/z 2.016 assigned H2; no mixing ratio given | [read] |
| PV LNMS background (Mogul, Limaye and Way 2023, Icarus 392, 115374) | before inlet opening | m/z 2 = 3810 +/- 161 counts (corrected; n = 4) with 4He+ 19,115 +/- 1646; they "present the assignment of 4He2+ at m/z 2, rather than solely H2+"; He leaked in through "nanoscale leaks and/or the glass electrical feedthrough"; CH4 fragmentation "does not significantly contribute to m/z 2" | [read] |
| Krasnopolsky (2012), Icarus 218, 230 | 47 km lower boundary and below 65 km | 4.5 ppb, set by equilibria HCl + H = H2 + Cl and H2S + H = H2 + SH (Krasnopolsky 2007); 23 ppb above 95 km; deep minimum at 72 km | [read] |
| Yung and DeMore (1982) model | 58 km boundary | 500 ppb H2 | [read, via Krasnopolsky 2012] |
| Bains et al. (2021, Astrobiology, PH3 paper) | "on Venus it is much lower at about 4 ppb (Gruchola et al. 2019; Krasnopolsky 2010)" | general | [read] |
| Rimmer et al. (2021, PSJ, arXiv:2101.08582) | above 70 km | cloud chemistry model about 0.1 ppm; sulfur-poor and water-rich models > 10 ppm; "Better observational constraints of H2 may be useful for distinguishing these models" | [read] |
| Equilibrium near-surface models (Zolotov 2026 Table 16.2) | surface | 1.5 to 20 ppbv across 10 published models | [read] |
| von Zahn and Moroz (1985) VIRA | general | H2 listed among disequilibrium gases | [read, Petkowski 2024] |

Assessment: H2 at 45 to 70 km is unmeasured. The only in situ limit (< 10 ppm, PV LGC) is 3 orders of magnitude above model
values. The LNMS m/z 2 channel has a large closed-inlet background (3810 counts, possibly He2+), so the 22,016 counts at
51.3 km cannot be converted to H2 without a background model. An H2 measurement at the 10 to 100 ppb level would discriminate
Rimmer-type cloud chemistry (about 0.1 ppm above 70 km) from Krasnopolsky-type models (4.5 ppb).

---

## D. NH3

### D1. In situ

- **Venera 8 (1972), bromophenol blue indicator** (Surkov, Andrejchikov and Kalinkina 1973, Dokl. Akad. Nauk SSSR 213):
  "the NH3 mixing ratio in the 44 to 32 km altitude region estimated ... between 0.01% and 0.1%" (Bains et al. 2021 SI 6)
  [read]. Petkowski (2024) Table 3: 0.01% at about 45 km (about 2 bar) and 0.1% at about 32 km (about 8 bar) [read].
  Weaknesses (Bains SI [read]): absorbance read by photoresistor to an "(undescribed) light source", so cannot separate pH
  colour change from indicator breakdown; Young (1977) argued it could have responded to sulfuric acid vapour, since
  "bromophenol blue turns violet-red in concentrated sulfuric acid". Goettel and Lewis (1974) discarded it on equilibrium
  grounds (Petkowski) [read].
- **Venera 9 and 10 mass spectrometers**: NH3 < 0.05% at 37 to 45 km (Surkov 1977), "consistent with tentative Venera 8
  detection" (Petkowski footnote 3) [read].
- **Pioneer Venus LNMS, Mogul et al. (2021) GRL 48, e2020GL091327, arXiv:2009.12758** [read, preprint text]:
  - Table 1, 51.3 km: m/z 17.026, 244 counts, identity NH3 (17.026549, in italics = tentative) and 13CH4 (17.034655).
  - "the mass at 17.026 amu was consistent with +NH3 (17.026549 amu); however, 13CH4+ (17.034655 amu) was the dominant species at
    this position (due to use of CH4 as a calibrant)". NH2+ (16.019) and NH+ (15.013) positions dominated by CH4+ and CH3+.
  - Supporting evidence: fits to the m/z 18 triplet (17.985, 18.010, 18.034) were best with about 20 counts of NH2D+
    (18.0328); "while tentative, was supportive of NH3+ being the parent species".
  - Petkowski (2024): "The detection of NH3 is tentative due to possible isobaric species" [read].
  - Check [calc]: CH4+ at 16.031 has 39,936 counts; with the reported 13C/12C of 1.33e-2 the 13CH4+ peak would hold about 530
    counts at its centroid. With FWHM about 0.039 u at m/z 17 (resolving power about 440) and a 0.008 u offset, about 470 counts
    are expected at 17.026 from 13CH4 alone, more than the 244 observed. So 244 counts can be fully explained by the 13CH4 flank
    within the 0.001 to 0.007 u mass-scale shifts the authors report; no NH3 signal can be extracted without a full joint fit.
- **Bains, Petkowski, Rimmer and Seager (2021), PNAS 118(52), e2110889118, arXiv:2112.10850** [read]:
  - NH3 neutralises some droplets, trapping SO2 as ammonium sulfite; pH about -1 to 1; mode 3 as ammonium salt slurries.
  - Required NH3 flux "2.7 x 10^13 cm-2 sec-1", equal to "1.1 x 10^11 tonnes per year" (1:1 NH3 to SO2).
  - Byproduct O2: "on order 1 ppm O2 in the cloud level between about 50 to 60 km", 20 times below PV/Venera values.
  - Lightning yields about 16.7 mol per year NH3, about 1e9 times too low (SI 7.1).
  - Free NH3 vapour over droplets as a function of pH computed in SI 5 (Fig. S3). `so2_depletion.md` notes > 1 ppm free NH3 is
    expected over droplets [notes; not re-checked here].
- **Mogul et al. (2021a), Astrobiology 21(10), 1237**: refractive index reanalysis suggests NH4HSO4 (via Bains and Petkowski)
  [read, citation only].

### D2. Remote sensing upper limits above the clouds

| Source | Altitude | Limit | Tag |
|---|---|---|---|
| Krasnopolsky (2012a), ground-based | above the clouds | 6 ppb | [read, Petkowski 2024 and Bains SI] |
| Encrenaz et al. (2024), A&A, doi:10.1051/0004-6361/202451495, IRTF/TEXES archival spectra near 951 cm-1 | cloud top | 0.3 ppbv (3 sigma, constant mixing ratio) | [snippet only; A&A page 403] |
| Mahieux et al. (2024), Icarus 409, 115862, doi:10.1016/j.icarus.2023.115862, SOIR | 65 km | < 0.2 ppbv (as cited by Encrenaz 2024) | [snippet only] |
| Same paper, mean near 80 km | about 80 km | 0.69 +/- 0.28 ppm | [snippet only] |
| Petkowski (2024) citing "Mahieux et al. 2023" | lower mesosphere | 28.4 ppt | [read, Petkowski]; not reconciled with the 0.2 ppbv above |

Bains SI [read]: the Venera 8 values "are difficult to reconcile with the proposed 6 ppb upper limits ... unless the NH3 loss in
the upper atmosphere is balanced by a constant production that is localized to the lower atmospheric regions".
Implication [calc]: 0.01% = 100 ppm, which is about 3e5 times the 0.3 ppbv cloud-top limit; any in-cloud NH3 must be destroyed or
sequestered between about 55 and 70 km.

---

## E. LNMS mass channels and instrument backgrounds

- **Mass scale and resolution** (Mogul 2021) [read]: 232 pre-selected mass positions from 1 to 208 u, integrated 235 ms each;
  in-flight calibrants CH3+ (m/z 15), 136Xe2+ (68), 136Xe+ (136); shifts 0.001 to 0.007 u at 51.3 km, up to 0.030 u at 58 to
  60 km; resolving power 471 from the O+/CH4+ pair at 16 (reported LNMS value >= 440).
- **m/z 17 region**: LNMS positions include 17.002 (OH+, 17.0027) and 17.026 (NH3+ 17.0265; 13CH4+ 17.0347). Mogul 2023 lists
  "three mass points (LNMS mass scale: 15.995, 16.031, and 17.002 amu)" for the O+/CH4+ fit at m/z 16 [read, as printed]. In the
  closed-inlet data, OH+ relative to H2O+ was 22.6 +/- 5.3%, matching NIST 21% [read, Mogul 2023]. The 17.026 position is
  dominated by 13CH4+ from the CH4 calibrant (Mogul 2021) [read].
- **m/z 2.016**: H2+ (2.0157), possibly 4He2+ (2.0013), D+ (2.014). Closed-inlet background 3810 +/- 161 counts; Mogul 2023
  favours He2+ given 4He+ background of 19,115 counts and 4He2+/4He+ of 18 +/- 2%; m/z 2 doubled between 48.5 and 45.2 km
  during the IRMC enrichment, tracking noble gases [read].
- **m/z 32: 31.972 (32S+) vs 31.990 (O2+)**: at 51.3 km S+ <= 8 counts vs O2+ 327 (Mogul 2021); "Assignment of <= 10 counts for
  S+ at 51.3 km was predicated upon devolving isobaric O2+" [read]. Mogul 2023 regressions for 32S+ and O2+ "across the descent
  profile (38 spectra) accounted for 99.7% of the included counts" [read]. Mogul 2025 corrected O2+ for CO2 ionisation
  (O2+/CO2+ about 2e-4 at 100 eV, about 1e-4 at 70 eV); LNMS O2 49 +/- 6 ppm at 51.3 km and 19 +/- 2 ppm at 42.2 km, within error
  of PV LGC 43.6 +/- 2.9 ppm at 51.6 km; disambiguation "likely incomplete given the limited data coverage (only 2 mass points)"
  [read]. LNMS SO2 at 51.3 km 3 +/- 1 ppm and 55.4 km 4 +/- 1 ppm [read, Mogul 2025].
- **Inlets, heating, clogging** [read; details in `lnms_contamination_sources.md`]: two pinched (crimped) metal inlet tubes,
  3.2 mm diameter; ceramic-coated tantalum per Mogul 2023. Clog from about 50 to 25 km "due to aerosol solutes, indicated as
  sulfuric acid by Hoffman et al. (1980a), which ultimately cleared at the higher temperatures" (Mogul 2021). Partial clogs at
  about 15, 10 and 3 km with > 37 mass positions spiking (Mogul 2023) [notes]. Inlet heater kept inlets about 25 to 10 C above
  ambient before parachute jettison, 5 to 2.5 C after (Mogul 2025) [notes].
- **Pre-flight contaminants**: benzene from vacuum sealants at 77 and 78 (Hoffman 1980a via Mogul 2021); possible TCE parent and
  fragments in the cloud spectra [read, Mogul 2021].

---

## F. Implications for the two tests

1. **Elemental sulfur test.** Existing data cannot answer it for the upper cloud. A positive test needs S oxidation state in
   particles (e.g. aerosol mass spectrometry with S8+ at m/z 256, S2+ at 64 resolved from SO2+ at 63.962 vs S2 63.944, or
   XANES/Raman), plus n and k of mode 1 at 300 to 500 nm. Refractive index alone limits mode 2 to a few vol% S at the cloud top.
   Gas tables for S3 and S4 (B1) and solid S8 n, k (Fuller 1998 via Gao 2017) are what a radiative fit can use now.
2. **H2 / NH3 test.** Any in-cloud NH3 > ppb or H2 > 10 ppb at 50 to 60 km would be new. The cleanest discriminator from
   existing models: H2 about 4.5 ppb (Krasnopolsky 2012) versus about 0.1 ppm above 70 km (Rimmer 2021 cloud chemistry case);
   NH3 > 1 ppm over neutralised droplets (Bains 2021) versus < 0.3 ppbv at the cloud top (Encrenaz 2024).

---

## Sources (URLs)

- Mogul et al. 2021 GRL: https://arxiv.org/abs/2009.12758 (doi:10.1029/2020GL091327)
- Mogul, Limaye and Way 2023 Icarus 392, 115374: https://arxiv.org/abs/2211.12557
- Mogul et al. 2025 JGR Planets 130, e2024JE008582: https://ntrs.nasa.gov/citations/20250009634
- Petkowski et al. 2024: https://arxiv.org/abs/2401.04708
- Bains et al. 2021 PNAS (ammonia): https://arxiv.org/abs/2112.10850
- Bains et al. 2021 (phosphine, H2 about 4 ppb statement): https://arxiv.org/abs/2009.06499 [read, arXiv id verified]
- Krasnopolsky 2012 Icarus 218: https://www.issibern.ch/teams/venusso2/multimedia/pdf/Krasnopolsky_12.pdf
- Rimmer et al. 2021: https://arxiv.org/abs/2101.08582
- Johnson and de Oliveira 2019 compilation: https://pmc.ncbi.nlm.nih.gov/articles/PMC6839549/
- Kumar, Hunten and Taylor 1981: https://doi.org/10.1029/GL008i003p00237
- Lefèvre et al. 2026: https://arxiv.org/abs/2610.36979 (doi:10.1029/2025JE009523)
- Karyu et al. 2026: https://arxiv.org/abs/2612.16500
- Zolotov 2026, "Sulfur on Venus": https://arxiv.org/abs/2409.13256 (doi:10.1007/978-3-032-07705-9_16)
- Titov et al. 2018: https://doi.org/10.1007/s11214-018-0552-z
- Mills, Esposito and Yung 2007: https://authors.library.caltech.edu/records/4gr9c-e3y25/files/Yung_2007p73.pdf
- Knollenberg and Hunten 1980: https://www.astrobio.k.u-tokyo.ac.jp/imamura/wp/wp-content/uploads/2020/08/Knollenberg_Hunten_1980.pdf
- Toon, Turco and Pollack 1982 (NTRS): https://ntrs.nasa.gov/citations/19830031348
- Young 1983 (NTRS): https://ntrs.nasa.gov/citations/19840037455
- Pollack et al. 1980 (GISS): https://www.giss.nasa.gov/pubs/abs/po02000x.html
- Sasson et al. 1985 (NTRS): https://ntrs.nasa.gov/citations/19860044989
- Gao et al. 2017 (S8 n, k plot from Fuller 1998): https://arxiv.org/abs/1701.00318
- Skog and Frandsen 2025 PCCP: https://doi.org/10.1039/D5CP02991K
- Bolton and Pluth 2020 (S8 epsilon 263 nm): https://pmc.ncbi.nlm.nih.gov/articles/PMC8162768/
- MPI-Mainz atlas, inorganic S: https://www.uv-vis-spectral-atlas-mainz.org/uvvis/cross_sections/Sulfur%20compounds/Inorganic%20S-compounds/
- Encrenaz et al. 2024: https://www.aanda.org/10.1051/0004-6361/202451495
- Mahieux et al. 2024 Icarus 409: https://doi.org/10.1016/j.icarus.2023.115862
