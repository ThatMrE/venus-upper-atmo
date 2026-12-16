# Venus near-UV "unknown absorber": non-iron candidates, and ways to measure Fe/S in cloud particles

Compiled 2026-12-16. Legend: **[V]** = verified on a page or PDF I actually read. **[S]** = taken only from a search-engine summary or secondary report, not checked against the primary source. **[NV]** = not verified; background knowledge or inference. Where I did my own arithmetic it is labelled **[calc]**.

---

## 0. Observational target the candidates must match

- MESSENGER/MASCS retrieval (Pérez-Hoyos et al. 2018, JGR Planets 123, doi:10.1002/2017JE005406): absorber assumed to be mixed into mode-1 particles. Imaginary index peaks at **0.34 ± 0.03 µm, FWHM 0.14 ± 0.01 µm** (Gaussian assumed). Cloud top (τ=1) at 75 ± 2 km. Best single-species matches were **S2O (irradiated) and S2O2/OSSO**. [V] https://arxiv.org/abs/1801.03820
- Titov et al. 2018 (Space Sci Rev 214:126, doi:10.1007/s11214-018-0552-z): absorption is particulate, not gaseous, mainly above 57 km. The main difficulty for most candidates is the 0.4 to 0.5 µm slope. Pérez-Hoyos et al. suggested a second absorber (for example S4) to cover it. Molaverdikhani et al. 2012: τ(365 nm) ≈ 0.21 ± 0.04 at the equator and 0.08 ± 0.05 toward the pole. [V] (PDF read)
- Lee et al. 2019 (AJ, doi:10.3847/1538-3881/ab3120; arXiv:1907.09683): the 365 nm albedo varied by a factor of 2 from 2006 to 2017. Absorber band "peaking near 360 nm". They do not identify the absorber. [V abstract only]
- Spacek, Lee, Rimmer & Petkowski (arXiv:2505.00880, v2 Jan 2026; published in *Astrobiology*, online 25 Aug 2026 per Sci.News): required bulk absorbance at 375 nm ≈ **2942 cm⁻¹** (arXiv abstract). Sci.News quotes a **decadic** coefficient of ≈1278 cm⁻¹. These agree, because 2942/ln10 ≈ 1278 [calc]. Inorganic absorbers with ε < 10⁴ M⁻¹cm⁻¹ are judged "unlikely". A strongly absorbing species such as a conjugated organic is implied. A porphyrin-type pigment (ε ≈ 10⁵) would need ~25 g/L (arXiv) or "order of 10 g/L" (Sci.News). The two sources give different DOI strings, so check the journal page. [V] https://arxiv.org/abs/2505.00880v2 ; https://www.sci.news/space/unknown-uv-absorber-venus-clouds-15023.html

---

## Part A. Candidate-by-candidate table

The main compiled list is Petkowski et al. 2024, arXiv:2401.04708, Table 1 (pros and cons with references). [V] https://arxiv.org/abs/2401.04708

Digital cross-section availability comes from the MPI-Mainz UV/VIS Spectral Atlas. I listed the actual files from its directory pages. [V] Base URL: https://www.uv-vis-spectral-atlas-mainz.org/uvvis/cross_sections/Sulfur%20compounds/Inorganic%20S-compounds/ (the atlas notes a mirror at uvvis.mpch-mainz.gwdg.de). Cite the atlas as Keller-Rudek et al. 2013, ESSD 5, 365, doi:10.5194/essd-5-365-2013.

| Candidate | Proposed by | Band / shape | Absolute cross-section / digital spectrum? | For | Against | Status |
|---|---|---|---|---|---|---|
| **S3, S4** (gas/aerosol) | Toon et al. 1982 (per Petkowski T1) | S3: atlas data cover 350 to 475 nm. S4: data cover 425 to 575 nm. Both are centred longward of 360 nm (Petkowski T1, citing Pérez-Hoyos 2018). | **Yes, measured at high T only.** Billmers & Smith 1991, 723 to 843 K: `S3_BillmersSmith(1991)_723-843K_350-475nm.txt`, `S4_BillmersSmith(1991)_723-843K_425-575nm.txt`. Also `S3_Frandsen(2020)_0K_244.97-482.22nm(calc).txt`. [V] | S4 could supply the 400 to 500 nm wing as a second absorber (Pérez-Hoyos; Titov 2018). [V] | Titov 2018: elemental S, S3 and S4 "fail to fit". Photochemical models predict negligible aerosol S in the upper cloud. S is insoluble in H2SO4. [V] | Possible minor or second absorber only. |
| **S8 / polysulfur Sx** | Hapke & Nelson 1975 (S8). Carlson 2016 (allotropes). Pinto et al. 2021 Nat Commun 12:175 and Francés-Monerris et al. 2022 Nat Commun 13:4425 proposed new formation routes. | Broad near-UV to blue | **No S8 entry in the MPI atlas** [V, page listing]. Skog, Frandsen & Kurtén (EGU 2024) simulated polysulfur UV-vis spectra (cited by Egan 2026) [V citation only; spectra not checked]. | Pinto 2021: (SO)2 chemistry yields S2O, SnO and polysulfur, all absorbing in the critical range. They recommend in-situ aerosol mass spectrometry [S]. Francés-Monerris 2022: a new two-step S2 route gives polysulfur abundances comparable to earlier estimates [S]. EGU26-1286 (Brown, Mills, Croke): SO + OCS could dominate S2 production in the upper cloud. Preliminary. [V abstract] | **Lefèvre, M. et al. 2026, JGR Planets 131, e2025JE009523** (3D V-PCM model): "Polysulfur can therefore not be the unknown absorber at cloud-top altitudes" (condensed Sx reservoir of a few ppmv; condensed S2 dominant) [V, via astrobiology.com abstract repost and arXiv:2610.36979 listing]. Krasnopolsky 2013/2016: abundance too low at the cloud tops (per Petkowski) [V citation]. | Disfavoured at the cloud top as of 2026. |
| **OSSO (cis/trans S2O2)** | Frandsen et al. 2016 GRL; Frandsen 2020; Wu et al. 2018 (per Petkowski) | Calculated: cis ~334 nm and trans ~379 nm in H2SO4 per a TD-DFT study (Pandey et al. 2026) [V] | **Calculated only:** `cis-OSSO_Frandsen(2020)_0K_249.85-539.67nm(calc).txt`, `trans-OSSO_Frandsen(2020)_0K_249.31-623.63nm(calc).txt`, `S2O2(C1)_Frandsen(2020)_0K_220.04-549.92nm(calc).txt` [V]. I found no measured absolute gas-phase spectrum [NV that none exists; Wu et al. 2018 not checked]. | Pérez-Hoyos 2018 found it among the best spectral fits. Pandey et al. 2026 (Universe 12:151, TD-DFT) still rank trans-OSSO as the "most viable near-UV candidate". [V] | Photochemical lifetime of seconds in sunlight. Krasnopolsky 2018: absorption ~2 orders of magnitude too weak (Titov 2018) [V]. **Egan et al. 2025 GRL 52, e2024GL113090:** modelled OSSO is "~3 orders of magnitude too low" and the cis/trans ratio gives a poor spectral shape. Conclusion: OSSO "does not make a significant contribution" [V PDF]. Egan thesis: OSSO explains under 1% of the absorption [S]. | **Largely ruled out as the main absorber (2025).** |
| **S2O** (incl. irradiated / polymeric) | Hapke & Graham 1989; Lo et al. 2003 (irradiated) | 350 nm core plus some 400 to 500 nm absorption (Petkowski T1) | **Calculated only:** `S2O_Frandsen(2020)_0K_219.67-565.08nm(calc).txt`, `c-S2O_Frandsen(2020)_0K_219.94-699.57nm(calc).txt` [V]. Lab spectra of irradiated S2O exist in Hapke & Graham 1989 and Lo 2003 [NV whether digital]. | Irradiated S2O was a best match in Pérez-Hoyos 2018. [V] | Cyclic S2O does not match. Other S2O isomers are too unstable (Frandsen 2020 per Petkowski) [V citation]. TD-DFT puts S2O at ~277 nm in H2SO4, i.e. a mid-UV absorber, not the target (Pandey 2026) [V]. | Weak; only the irradiated or polymeric form remains of interest. |
| **SO** | Gas precursor of OSSO/Sx | Its own bands are in the far/mid-UV | **Yes, measured, but only 190 to 235 nm:** `SO_Phillips(1981)_293K_191-235nm.txt`, `SO_WhytePhillips(1982)_298K_199.0-230.6nm.txt` and `..._199.4-231.0nm.txt` [V] | Feeds OSSO and Sx chemistry | No near-UV band. Gas phase, while the absorber is particulate. | Not a direct absorber [NV inference from band position]. |
| **Cl2** | Pollack et al. 1980 (per Petkowski T1) | Continuum peaking ~330 nm | **Yes, measured** (MPI atlas, "Halogens+mixed halogens"): Burkholder & Bair 1983 195/301 K 270 to 420 nm; Burkholder 1990 298 K; Aickin & Bayliss 1937 291 to 982 K 402 to 543 nm; Chen 2002 [V file listing] | Right spectral region | Band too narrow. Photochemical abundance too low (Krasnopolsky 1986; Pérez-Hoyos 2018) [V citation]. | Rejected. |
| **NOHSO4 (nitrosylsulfuric acid)** | Watson et al. 1979; Krasnopolsky 1986 (per Petkowski T1) | Not given in sources read | None found [NV] | Soluble in H2SO4 | "Not good fit to the Venus spectra". Predicted abundance insufficient (Krasnopolsky 1986). [V citation] | Rejected. |
| **Croconic acid** (first organic proposal) | Hartley et al. 1989 | Not given in sources read | None found [NV] | Historic organic candidate | Poor fit (Bertaux et al. 1996). No evidence in Venus atmosphere (Mills et al. 2007). [V citation] | Rejected. |
| **Other inorganic** | SCl2 (Krasnopolsky 1986), HBr (Sill 1975), HClO4 (von Zahn 1983), (NH4)2S2O5 (Titov 1983), NOx, CS2, OCS, graphite/C3O2 polymer | Various | Some in the MPI atlas (not checked individually) | none | All rejected in Petkowski Table 1 on fit or abundance grounds [V]. TD-DFT (Pandey 2026) newly favours SSCl2 (~272 nm) and cis-S3O (~436 nm) as minor contributors [V]. | Minor at most. |
| **FeCl3** (for comparison; covered in detail elsewhere) | Kuiper 1969; Zasova et al. 1981; Krasnopolsky 2017 | Measured in ~77 to 78 wt% H2SO4 plus HCl: chloride features ~240 and ~305 nm, with a long tail across 300 to 600 nm. Ferric sulfate absorbs strongly below 320 nm. | **Yes, measured under Venus-like acid:** Egan, James & Plane 2025, ACS Earth Space Chem 9:2127, doi:10.1021/acsearthspacechem.5c00132. Data: **https://doi.org/10.5281/zenodo.15364165** [V, PMC12376184]. The older FeCl3 spectrum used by Pérez-Hoyos came from Aoshima et al. 2013, a non-Venus solvent [V]. | **Egan et al. 2026 JGR Planets 131, e2025JE009634:** 1.0 to 1.2 wt% FeCl3 in mode-1 droplets reproduces 300 to 600 nm. This is less than the iron loading reported from Venera. They call it "the most promising candidate". Data: zenodo 17487186 (main text) / 20088448 (reference list); the paper gives both DOIs. [V PDF; Zenodo blocked from this session, so contents unchecked] | Needs a ~2800 to 3400 yr residence time if the Fe source is purely meteoric. Conversion to ferric sulfate is a sink. Earlier narrow-band FeCl3 spectra gave a poor fit (Titov 2018). | **Leading candidate as of late 2026.** |
| **Iron-sulfur minerals** (rhomboclase, acid ferric sulfate, dissolved Fe³⁺) | Jiang, Rimmer et al. 2024, Sci Adv 10:eadg8826 | Fe³⁺ covers 200 to 300 nm. Rhomboclase plus AFS covers 300 to 500 nm. | Lab data: **https://doi.org/10.7910/DVN/LQX7FT** [V via PMC10776003] | Accounts for both UV features | Needs ~1 to 2 wt% Fe. Experiments run at room T and P. | Viable; same Fe-bearing family as FeCl3. |
| **Red oil / organics** | Spacek & Benner 2021 and Spacek et al. 2023 (formaldehyde in H2SO4 gives yellow, red and brown products); Spacek et al. 2026 (absorbance model) | Broad UV, blue | No public digital spectrum found [NV] | Absorption efficiency high enough (Spacek 2026). Complex organic chemistry in H2SO4 is known industrially. [V] | No direct detection. Needs g/L-level concentrations. | Viable but untested; motivates the Rocket Lab AFN. |
| **Microorganism-like absorbers** | Limaye et al. 2018, Astrobiology 18:1181, doi:10.1089/ast.2017.1783 | Comparison spectra: Fe, S proteins (Iro, HdrC), catalase, E. coli, biopterin, carotenoids and chlorophylls a/b/f. Fe, S and heme proteins overlap roughly 215 to 290 and 300 to 480 nm. | Figures only in the paper (PMC6150942). No data repository found. [V summary of PMC page] | Biomolecule mixtures can reproduce the shape | The authors call it a speculative hypothesis. Petkowski 2024: an arbitrary fit with no evidence the components are present. [V] | Hypothesis only. |

### What the reviews say remains viable

- **Titov et al. 2018:** "far from being solved". FeCl3 is chemically plausible but spectrally poor *with the spectra then available*. S2O2 fits best spectrally but is chemically too scarce. Probably more than one absorber. [V]
- **Pérez-Hoyos et al. 2018:** S2O and OSSO best match. A second absorber for 400 to 500 nm is likely. [V]
- **Petkowski et al. 2024:** none of the proposed molecules fits fully. Organics and biology are not excluded, and in-situ organic detection is a priority. [V]
- **Egan et al. 2025 (GRL):** OSSO ruled out as a significant contributor. [V]
- **Egan et al. 2026 (JGR Planets):** FeCl3 in mode 1 is most promising. Fe recycling from a sulfate reservoir is likely needed. [V]
- **Lefèvre et al. 2026:** polysulfur ruled out at the cloud top. [V via abstract repost]
- **Spacek et al. 2026:** the absorber must be very efficient or very concentrated. Inorganic species with ε < 10⁴ are unlikely unless present at very high mass fraction. This is in tension with the ~1 wt% FeCl3 result and should be reconciled. [V]
- **2026 net picture [my synthesis, NV as consensus]:** the Fe-bearing family (FeCl3, Fe³⁺, ferric sulfate minerals) and organics are the live options. OSSO, Cl2, NOHSO4 and croconic acid are effectively out. Sx is out at the cloud top but could still be a minor or second absorber.

### Supporting Fe-in-cloud measurements

- Iron in cloud particles by X-ray radiometry with aerosol filters: Petryanov et al. 1981. Egan 2026 attributes 0.21 ± 0.06 mg m⁻³ Fe to **Venera 12**. Titov 2018 cites **Venera 13/14** (and once "Venera-14"). The attribution differs between sources, so check the original. Vega 1/2: "little iron", but S, Cl and P (Andreichikov 1987). [V both]
- Vega aerosol mass spectrometry: 0.3 mg m⁻³ Cl and 2 mg m⁻³ S in particulates (Surkov et al. 1986, per Titov 2018). [V]
- Mogul et al. 2025, JGR Planets 130, e2024JE008582: PV Large Probe re-analysis gives 1.1 ± 0.2 mg m⁻³ Fe2(SO4)3 (≈0.31 mg m⁻³ Fe) in the lower cloud, and 16 ± 3 wt% Fe2(SO4)3 in lower-cloud aerosols (figures as quoted by Egan 2026) [V]. The abstract says roughly 20 wt% each of ferric sulfate and H2SO4 [S].

---

## Part B. Measuring Fe/S in cloud particles at 57 to 70 km (target Fe/S ~1e-4)

**Scale [calc, my arithmetic]:** take 1 wt% FeCl3 (0.34 wt% Fe) in a droplet of ~80 wt% H2SO4 (~26 wt% S). That gives molar Fe/S ≈ 7×10⁻³ in mode 1. So the FeCl3 hypothesis predicts mode-1 Fe/S around 10⁻², well above a 10⁻⁴ target. A bulk (all-mode) average would be lower. Separately, Venera Fe of 0.21 mg m⁻³ against Vega S of 2 mg m⁻³ gives an Fe/S mass ratio of ~0.1 (different probes and altitudes, so order of magnitude only).

### B1. Remote sensing

I found **no published method or proposal to remotely measure elemental Fe (or Fe/S) in Venus cloud particles** (radio, mm/submm, X-ray or polarimetric). This is an absence-of-evidence statement from about 6 targeted searches, not proof that none exists. Indirect handles that are published:

- **UV, vis spectral shape.** Ferric sulfate absorbs strongly below 320 nm and could be mistaken for SO2 (Egan, James & Plane 2025) [V]. The Fe³⁺ 200 to 300 nm feature is used by Jiang 2024 [V]. High-resolution UV spectra such as DAVINCI CUVIS (0.20 nm resolution) and EnVision VenSpec-U could test the FeCl3/ferric-sulfate shape. That only constrains the absorber species, not an elemental Fe/S ratio [NV inference].
- **Polarimetry / glory.** VMC glory analysis (Markiewicz et al. 2014, Icarus 234:200, doi:10.1016/j.icarus.2014.01.030) found a cloud-top refractive index above that of pure H2SO4 and proposed FeCl3 or S as the cause. Krasnopolsky 2017 argued that FeCl3 solution raises the index (per Titov 2018) [V Titov; Markiewicz S]. This is a non-unique bulk constraint.
- **X-ray fluorescence from orbit.** Chandra detected solar-induced O and C Kα fluorescence from Venus (Dennerl et al. 2002, A&A 386:319) [V abstract]. That emission comes from the upper atmosphere, which is optically thick to soft X-rays [NV; the abstract gives no altitude]. Fe Kα from cloud particles at 57 to 70 km would not escape [NV inference]. No proposal found.
- **Meteoric metal layers.** Egan 2026 suggests observing a Venus mesospheric **Na** layer (589 nm resonance fluorescence or stellar occultation) to constrain the meteoric Fe input (Fe:Na injection ratio 4.5). This constrains the source flux, not Fe in the cloud. [V]
- **Gas-phase Fe chlorides below the clouds** could be sought by the DAVINCI VMS mass spectrometer (Jiang 2024) [V via PMC]. This is in situ, not remote.

### B2. In-situ missions (status as published; dates are the sources' own)

| Mission | Status / dates | Instruments relevant to particle elements | Can it give Fe/S of cloud particles? |
|---|---|---|---|
| **DAVINCI** (NASA) | Garvin et al. 2022 PSJ (arXiv:2206.07211) [V]. Planetary Society page: launch "no earlier than 2031" [V]. Reports say December 2030 with probe descent on 3 Oct 2032, citing Ars Technica (Oct 2026) [S]. FY2026 funding ≥ $99M per Space.com [S]. | Probe: VMS (QMS, 2 to 550 Da), VTLS (2.64/4.8/7.4 µm lasers; at least one sample in the upper cloud), VASI, VenDI, VfOx. Flyby: VISOR (355 to 375 nm UV camera) and CUVIS (UV hyperspectral). [V] | **No.** VMS has *heated inlets to vaporize trapped droplets and sintered-metal filters to capture particles*. It is a gas instrument with no aerosol elemental analysis [V]. Volatile Fe chlorides might be seen as gases [S, Jiang 2024]. No aerosol Fe detection limit is published. |
| **Rocket Lab / Venus Life Finder "Morning Star" probe** | Launch "TBC", "awaiting Neutron readiness" (Space.com, 3 Sep 2026) [V]. Rocket Lab 8-K (14 Oct 2026): Neutron inaugural launch "now expected to occur in 2027" [V]. Wikipedia: probe 17 kg, ~5 min in the clouds (65 to 45 km), 125 B/s [V]. | AFN only: 440 nm laser, measures backscatter, polarization and fluorescence (size, shape, refractive index, organics) [V Wikipedia and VLF paper]. | **No elemental data.** |
| **VLF follow-up** | Seager's team plans a later payload for complex organics. ORIGIN, a laser-desorption MS from Bern (a version is going to the Moon on CLPS), is one candidate. No Venus date given. [V Space.com 2026] | LDMS | Possibly, for metals; no specs found. |
| **VLF Habitability Mission** (concept; Seager et al. 2022, Aerospace 9:733, arXiv:2211.11443) | Concept only. 4 m fixed-altitude balloon at ~52 km (48 to 52 km range) for 1 to 2 weeks, plus 4 mini-probes, ~45 kg [V arXiv:2208.05570]. | **MEMS-A aerosol elemental analyzer** (ion-gas micro-spectrometer with optical emission; targets Fe, Mg, Ca, Mn, Cu, Na, K, P): "ppm to ppb" of specific dissolved metals, depending on the ion; needs ≥34 droplets of 1 µm; does not work below ~0.1 bar; ~340 g, 4 W [V]. A miniaturized XRF is named as an alternative [V]. | **Yes in principle, but at ~52 km, below the 57 to 70 km absorber region.** The paper says explicitly that the balloon would not sample ~60 km [V]. A ppm, ppb limit relative to droplet mass would reach Fe/S ~1e-4 [calc], but the base for "ppm" is not defined in the paper. |
| **VLF VAIHL** (concept) | Concept | AFN, MEMS-A, LDMS, FSC + microscope [V Table 1] | Same as above. |
| **Venus Flagship Mission study** (2020 Decadal PMCS) | Study only; baseline launch June 2031, backup June 2032 [V PDF] | Aerobot at **52 to 62 km**, variable altitude, with an **Aerosol Mass Spectrometer + Nephelometer (AMS-N)**. Requirement: "measure H2SO4, H2O, FeCl3, and sulphur (S3, S4, Sx) to a sensitivity of better than 1%", sampling at 1 km intervals over 52 to 62 km [V]. The lander also carries XRF and XRD for surface samples [V]. | Partly. 1% sensitivity is far coarser than Fe/S 1e-4, and 62 km is the top of its range. |
| **Aerosol QITMS package** (Baines, Nikolić, Cutts, Delitsky; Astrobiology 21, 2021) | Instrument concept | Quadrupole ion-trap MS fed by an aerosol separator and vaporizer [S] | Detection limits not checked. |
| **Venera-D** (Russia) | Preliminary design 2026 to 2028; launch tentatively 2036 (Hi-Tech Mail, 15 Sep 2026) [V]. Moscow Times reports of further slips [S, page 404]. | Instruments not selected yet [V]. Planned lander, balloon and orbiter elements [S]. | Unknown. |
| **EnVision** (ESA orbiter) | ESA timeline page: **baseline launch December 2032**, cruise Q1, Q3 2033, aerobraking Q3 2033 to Q2 2034, 4-yr science phase [V]. Other pages and search results give Nov/Dec 2031 [S], so the current ESA page is to be preferred. NASA VenSAR participation reportedly ended in Sept/Oct 2026 [S]. | VenSAR/VeraSAR, VenSpec-H/M/U, VESPER, VeRSE [V] | No. Remote spectra only (VenSpec-U: UV absorber and SO2). |
| **VERITAS** (NASA orbiter) | "No earlier than 2031" (NASA/Planetary Society); Nov 2032 per Wikipedia [S] | Radar and NIR surface emissivity [NV] | No. |
| **Shukrayaan / Venus Orbiter Mission** (ISRO) | Approved 2024. Launch 29 Mar 2028 on LVM3, arrival 19 Jul 2028 (Outlook India, 1 Oct 2024) [V]. No 2026 update found. | 19 payloads, including SPAV (aerosol occultation), VASP (spectropolarimeter), VSEAM and VIRAL (Russian) [V]. Earlier reports mentioned an aerobot or balloon [NV]. | No elemental analysis; remote only. |
| **"Bridges" balloon concept** | Not found in searches. | n/a | Unverified; ask for a reference. |

### Bottom line for Fe/S ~1e-4 at 57 to 70 km

- **No funded mission as of Dec 2026 will measure elemental Fe in cloud particles** [V for DAVINCI, EnVision, Rocket Lab and Shukrayaan from the instrument lists I read].
- The only concepts with an aerosol elemental capability are the VLF Habitability/VAIHL MEMS-A (ppm, ppb, at ~48 to 52 km), an XRF option (no specs), and the Venus Flagship AMS-N (1% sensitivity, 52 to 62 km).
- None targets 57 to 70 km with a 1e-4 Fe/S sensitivity. A high-altitude balloon or descent probe with aerosol XRF, LIBS or laser-desorption MS would be needed. I found no published LIBS detection limits for Venus cloud aerosols [NV].
- Historical XRF on Venera/Vega aerosol filters is the only direct Fe-in-cloud data. Its altitude coverage was mainly the lower and middle cloud [NV detail].

---

## Key URLs

- Egan et al. 2026, FeCl3 (JGR Planets): https://doi.org/10.1029/2025JE009634 ; open PDF: https://eprints.whiterose.ac.uk/id/eprint/244057
- Egan et al. 2025, OSSO (GRL): https://doi.org/10.1029/2024GL113090 ; https://eprints.whiterose.ac.uk/id/eprint/222858 ; data https://doi.org/10.5281/zenodo.13929706
- Egan, James & Plane 2025, FeCl3 lab: https://pmc.ncbi.nlm.nih.gov/articles/PMC12376184/ ; data https://doi.org/10.5281/zenodo.15364165
- Jiang et al. 2024: https://pmc.ncbi.nlm.nih.gov/articles/PMC10776003 ; data https://doi.org/10.7910/DVN/LQX7FT
- Titov et al. 2018: https://doi.org/10.1007/s11214-018-0552-z
- Pérez-Hoyos et al. 2018: https://arxiv.org/abs/1801.03820
- Lee et al. 2019: https://arxiv.org/abs/1907.09683
- Petkowski et al. 2024 (candidate table): https://arxiv.org/abs/2401.04708
- Spacek et al. 2026: https://arxiv.org/abs/2505.00880v2
- Lefèvre et al. 2026 (polysulfur): https://astrobiology.com/2026/10/29/the-impact-of-the-sulfur-allotropes-and-sulfur-hydrides-on-the-venus-cloud-chemistry/ (arXiv:2610.36979)
- Pandey et al. 2026 TD-DFT: https://www.mdpi.com/2218-1997/12/5/151
- EGU26-1286 polysulfur: https://meetingorganizer.copernicus.org/EGU26/EGU26-1286.html
- EPSC2024-971 (Egan, FeCl3 vs OSSO): https://meetingorganizer.copernicus.org/EPSC2024/EPSC2024-971.html
- Limaye et al. 2018: https://pmc.ncbi.nlm.nih.gov/articles/PMC6150942
- Pinto et al. 2021: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7794339/ ; Francés-Monerris et al. 2022: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9338966/
- MPI-Mainz atlas (S species): https://www.uv-vis-spectral-atlas-mainz.org/uvvis/cross_sections/Sulfur%20compounds/Inorganic%20S-compounds/
- DAVINCI paper: https://arxiv.org/abs/2206.07211
- VLF summary: https://arxiv.org/abs/2208.05570 ; VLF Habitability: https://arxiv.org/abs/2211.11443
- Rocket Lab VLF delay (Space.com, 3 Sep 2026): https://space.com/astronomy/venus/rocket-issues-delay-1st-ever-private-mission-to-venus-we-are-awaiting-neutron-readiness
- Rocket Lab 8-K (Neutron 2027): https://www.sec.gov/Archives/edgar/data/0001819994/000181999426000067/rklb-10142026ex991.htm
- Venus Flagship study: https://science.nasa.gov/wp-content/uploads/2023/11/venus-flagship-mission.pdf
- EnVision timeline: https://www.cosmos.esa.int/web/envision/timeline
- Venera-D (Hi-Tech Mail, 15 Sep 2026): https://hi-tech.mail.ru/news/155504-venera-d-eskiznoe-proektirovanie-2026-2028-zapusk-2036/
- Shukrayaan (Outlook India, 1 Oct 2024): https://www.outlookindia.com/national/isro-announces-launch-date-for-venus-orbiter-mission-all-about-shukrayaan-1

## Access problems
- Zenodo API returned 403 from this session, so the contents of the FeCl3 datasets were not checked.
- Space.com pages on DAVINCI and Venera-D returned 403, and the Moscow Times 2026 page returned 404.
- Science.org (Jiang 2024) returned 403, so I used the PMC copy.
