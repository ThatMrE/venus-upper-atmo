# Jupiter's moons (Europa, Io, Ganymede, Callisto): plume, exosphere and thin-atmosphere chemical inventory for a public-data reanalysis

Research notes, compiled 2 January 2027 (UTC). Scope: detections, contested claims, public datasets, abiotic baselines. Markings used throughout:
- **[MEASURED]** = reported detection in a peer-reviewed paper.
- **[CLAIM / CONTESTED]** = reported but not repeated, or later weakened.
- **[MODEL]** = prediction, not a measurement.
- **[PK]** = citation/DOI from the researcher's prior knowledge of the literature, NOT re-verified with a live fetch in this session (about 15 tool calls were available). The report writer should treat [PK] DOIs and program IDs as "to verify" before publication.

---

## Europa: plumes, exosphere, surface-derived volatiles; what is still unconfirmed; best public data to re-test plume activity

### Takeaway
Every Europa water-plume detection so far is a single-epoch, low-significance event that was never repeated. The original HST Lyman-alpha claim (Roth et al. 2014) was itself downgraded by the same lead author in May 2026 to below 90% confidence. The strongest upper limit is from JWST on 23 Nov 2022 (<1e28 H2O s^-1, about <300 kg/s). The robust species are O2 (UV airglow), H (Lyman-alpha corona), Na/K (extended clouds), and surface CO2, H2O2, NaCl and SO2. Surface CO2 concentrated in the chaos terrain Tara Regio is the best current evidence for an internal carbon source. Juno (Sept 2022) measured the O2 production rate directly at about 12 kg/s (upper bound about 18 kg/s). That is the radiolytic baseline any "oxidant supply to the ocean" argument must start from.

### Cited Findings

**Plume detections and claims (chronological)**
- [CLAIM / CONTESTED] Roth et al. 2014 (HST/STIS far-UV imaging, H I 121.6 nm and O I 130.4 nm aurora, December 2012): a possible water plume near the south pole at apojove. Total content 2e31 molecules, column 1.5e20 m^-2 (1.5e16 cm^-2), production rate 6.6e28 H2O/s assuming about 1e3 s residence. Summary of the numbers from the Kimura et al. 2024 literature review, [arXiv 2409.19053](https://arxiv.org/html/2409.19053v1). Original paper: Roth et al. 2014, Science 343, 171 [PK: doi:10.1126/science.1247051](https://doi.org/10.1126/science.1247051).
- [CLAIM / CONTESTED] Roth et al. 2014b: plume activity "not confirmed by subsequent observations despite several attempts", [arXiv 2409.19053](https://arxiv.org/html/2409.19053v1).
- **[REVISION, May 2026]** Roth & Retherford reanalyzed 14 years of HST/STIS Lyman-alpha observations ("Europa's Lyman-alpha emissions from HST/STIS observations", A&A, doi:10.1051/0004-6361/202659406). The original 99.9% confidence in the 2014 plume fell to **below 90%**. The main issue is uncertainty in placing Europa's disk centre: a one- or two-pixel offset can create or remove the signal. Roth: "That's simply not enough evidence to support the certainty of claims we made at the time." Retherford: the dataset "does not rule out" the plumes but "no longer provides concrete evidence of them." The paper also improves constraints on the H exosphere from surface water ice, [SwRI press release, 18 May 2026](https://www.swri.org/newsroom/press-releases/swri-findings-reconsider-the-existence-of-europa-s-vapor-plumes); [A&A PDF](https://www.aanda.org/articles/aa/pdf/forth/aa59406-26.pdf); EPSC 2026 abstract titled "Europa's Lyman-α emissions: Insights into the Hydrogen Exosphere but No Sign of a Plume", [EPSC2026-780](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-780.html); [Space.com coverage](https://www.space.com/astronomy/solar-system/hubble-telescope-watched-jupiters-moon-europa-for-14-years-and-now-scientists-arent-sure-if-its-ejecting-water-after-all).
- [CLAIM / CONTESTED] Sparks et al. 2016 (HST/STIS far-UV imaging of Europa in transit against Jupiter, absorption; ApJ 829, 121): 3 of 10 transits showed possible off-limb absorption. Inferred 1.3e32 molecules, column about 1.5e20 m^-2, [Sparks 2016 ApJ 829:121 (NTRS PDF)](https://ntrs.nasa.gov/api/citations/20230001216/downloads/Sparks_2016_ApJ_829_121.pdf); numbers summarized in [arXiv 2409.19053](https://arxiv.org/html/2409.19053v1). Giono et al. (2020) questioned these results on statistical grounds, [arXiv 2409.19053](https://arxiv.org/html/2409.19053v1). Sparks et al. 2016 noted the 2014 claim rested on a single 4σ event, via [EurekAlert / SwRI coverage](https://www.eurekalert.org/news-releases/1128508).
- [CLAIM / CONTESTED] Sparks et al. 2017 (ApJL 839, L18) [PK]: a second transit feature at the same location as 2014 (near Pwyll, a thermal anomaly in Galileo PPR). Per the Kimura et al. review, a 2019 Sparks et al. ApJL with a different approach "failed to confirm" the 2016 findings, [arXiv 2409.19053](https://arxiv.org/html/2409.19053v1).
- [CLAIM / CONTESTED] Paganini et al. 2020 (Keck II/NIRSPEC, 2.9 µm H2O non-resonant fluorescence; Nature Astronomy 4, 266; often cited as "2019" because it was published online in Nov 2019): 17 dates in 2016 and 2017. Non-detection on 16 dates. One tentative detection on **26 April 2016**: 2095 ± 658 t H2O (7.0 ± 2.2e31 molecules, column 1.4 ± 0.4e19 m^-2) over the leading hemisphere, [arXiv 2409.19053](https://arxiv.org/html/2409.19053v1); [Science News](https://www.sciencenews.org/article/europa-moon-no-water-plumes-space). DOI [PK: 10.1038/s41550-019-0933-6](https://doi.org/10.1038/s41550-019-0933-6).
- [CLAIM / model-based inference] Jia et al. 2018 (Nature Astronomy 2, 459): reanalysis of Galileo E12 flyby (16 Dec 1997, about 200 km altitude) magnetometer and plasma-wave data. It interprets a brief, localized field rotation and density spike as a plume crossing, with MHD modelling. No direct composition measurement, [arXiv 2409.19053](https://arxiv.org/html/2409.19053v1); DOI [PK: 10.1038/s41550-018-0450-z](https://doi.org/10.1038/s41550-018-0450-z). Arnold et al. 2019 (GRL) [PK] made a similar claim for E26 (Galileo energetic-particle depletion). Both rest on one pass each and use model-dependent inference.
- [UPPER LIMIT] JWST/NIRSpec IFU, 23 Nov 2022, leading hemisphere (Villanueva et al. 2023, Science): no H2O; <3.5e31 molecules → activity **<1e28 molecules/s (<300 kg/s)**; 3σ column <2.71e18 m^-2. The authors stress that this does not rule out an intermittent plume, [Universe Today summary](https://www.universetoday.com/articles/if-europa-has-geysers-theyre-very-faint); [arXiv 2409.19053](https://arxiv.org/html/2409.19053v1); [NASA Webb release](https://science.nasa.gov/missions/webb/nasas-webb-finds-carbon-source-on-surface-of-jupiters-moon-europa). Note: Kimura et al. cite this as a Nature Astronomy paper. The main CO2 paper is Villanueva et al. 2023 Science 381, 1305 [PK: doi:10.1126/science.adg4270](https://doi.org/10.1126/science.adg4270). Check which publication carries the plume limit.
- [UPPER LIMIT] Subaru/IRCS + AO188 L-band (R≈20,000), 17 Jul 2021, 92 min on source: no H2O. Whole-slit 3σ <4.61e19 m^-2 (T_rot=50 K) or <6.90e19 m^-2 (150 K). The authors say this is about 3× less sensitive than Keck and ≥10× less sensitive than JWST, [Kimura et al., arXiv 2409.19053](https://arxiv.org/html/2409.19053v1).
- [UPPER LIMIT] ALMA survey: no plumes; H2CO abundance upper limit <0.016% relative to water, which is "more than an order of magnitude less than measured in the Enceladus plume", reported in [arXiv 2404.05525](https://arxiv.org/pdf/2404.05525.pdf) search-snippet context (author list and program ID not captured; see Gaps).

**Tenuous atmosphere / exosphere species (non-plume)**
- [MEASURED] O2: first detection via HST/GHRS O I 130.4/135.6 nm airglow ratio, column about 1.5e14 to 1.5e15 cm^-2. Hall et al. 1995, Nature 373, 677 [PK: doi:10.1038/373677a0](https://doi.org/10.1038/373677a0). Radiolytic origin; the surface-bound O2 ice band at 577 nm is also seen (Spencer & Calvin 2002) [PK].
- [MEASURED] O2 production rate **about 12 kg/s** (upper bound about 18 kg/s), inferred from Juno/JADE measurements of pickup H2+ during the **29 Sep 2022** Europa flyby (closest approach about 353 km, 09:36:29 UTC). Prior estimates ranged from a few to >1000 kg/s, Szalay et al. 2024, Nature Astronomy, [doi:10.1038/s41550-024-02206-x](https://boris.unibe.ch/197146/1/s41550-024-02206-x.pdf); [NASA/JPL release](https://www.jpl.nasa.gov/news/nasas-juno-mission-measures-oxygen-production-at-europa/); [Scientific American](https://www.scientificamerican.com/article/europa-jupiters-ocean-moon-may-lack-oxygen-for-life/) (18 kg/s ceiling).
- [MEASURED] H corona (Lyman-alpha) and H2O-derived H, refined in the Roth 2026 reanalysis, [SwRI](https://www.swri.org/newsroom/press-releases/swri-findings-reconsider-the-existence-of-europa-s-vapor-plumes). Earlier, Roth et al. 2017 reported a Lyman-alpha disk-absorption signature of a H2O-containing atmosphere (Roth 2021 GRL on the trailing/leading asymmetry) [PK].
- [MEASURED] Na and K extended clouds (ground-based, Brown & Hill 1996 Nature; Brown 2001 Icarus), Na/K ratio about 25, different from Io's, which suggests an endogenic/salty surface source [PK].

**Surface species relevant to exchange with the ocean (sputtered into the exosphere)**
- [MEASURED] CO2 ice, JWST/NIRSpec IFU (Nov 2022): concentrated in **Tara Regio** (chaos terrain, about 1800 km), with some enhancement in Powys Regio. Trumbo & Brown argue the carbon was delivered from the interior ocean. 13CO2 measured: **12C/13C = 83 ± 19** (Villanueva et al.). Two Science papers, 21 Sep 2023, [NASA release](https://science.nasa.gov/missions/webb/nasas-webb-finds-carbon-source-on-surface-of-jupiters-moon-europa); [Trumbo & Brown arXiv 2309.11684](https://arxiv.org/pdf/2309.11684.pdf); [Cornell release](https://news.cornell.edu/index%2Ephp/node/327154); Trumbo & Brown 2023 Science 381, 1308 [PK: doi:10.1126/science.adg4155](https://doi.org/10.1126/science.adg4155).
- [CONTESTED interpretation] Some researchers argue the CO2 could form by irradiation of delivered or endogenic organics rather than arriving as ocean CO2; the Trumbo paper discusses this, [Scientific American](https://www.scientificamerican.com/article/jupiters-moon-europa-may-hide-tantalizing-carbon-in-mysterious-ocean/).
- [MEASURED] NaCl on the surface (HST/STIS visible, 450 nm irradiated-salt "colour-centre" band) in Tara Regio. Trumbo, Brown & Hand 2019, Science Advances 5, eaaw7123 [PK: doi:10.1126/sciadv.aaw7123](https://doi.org/10.1126/sciadv.aaw7123). The HST salt detection in the same region supports the internal-origin reading, [NASA release](https://science.nasa.gov/missions/webb/nasas-webb-finds-carbon-source-on-surface-of-jupiters-moon-europa).
- [MEASURED] H2O2 (3.5 µm band), Galileo NIMS (Carlson et al. 1999 Science 283, 2062) [PK]; mapped with Keck/OSIRIS, concentrated in Tara/Powys chaos regions (Trumbo, Brown & Hand 2019 AJ 158, 127) [PK: doi:10.3847/1538-3881/ab380c](https://doi.org/10.3847/1538-3881/ab380c). JWST/NIRSpec also detects H2O2 [PK; check Villanueva 2023 supplementary].
- [MEASURED] SO2 on the trailing hemisphere (UV 280 nm, Lane et al. 1981 IUE; Noll et al. HST) [PK]. This is exogenic (Iogenic S+ implantation), not ocean-derived. It is a false-positive trap for any "endogenic sulfur" argument.
- [MEASURED] Hydrated sulfuric acid (H2SO4·nH2O) on the trailing hemisphere, a radiolytic sulfur cycle product (Carlson et al. 1999/2002, NIMS) [PK].
- [MODEL] Enceladus-style "organics in the plume" for Europa remain hypothetical. The best formaldehyde constraint is the ALMA H2CO limit above.

### Inferences
- The Europa plume evidence base is now weaker than in 2019. All three positive methods (HST UV emission, HST transit absorption, Keck IR) have been challenged or downgraded. One of them (Roth 2014) was downgraded by its own authors in 2026. A reanalysis should treat "plume" as a null hypothesis to be re-tested, not a baseline.
- The Juno O2 rate (about 12 kg/s) is at the low end of past estimates. That tightens the oxidant budget for ocean habitability and is the quantitative radiolysis baseline.
- The most "life-adjacent" robust signal is the Tara Regio carbon (CO2) + salt (NaCl) + H2O2 co-location. It points to interior exchange, not biology. A biosignature claim would need something radiolysis of CO2 + H2O + S cannot produce (for example reduced organics out of equilibrium with the measured O2/H2O2 oxidant flux).
- The best public data to re-test plumes: (1) the full HST/STIS Europa archive (now fully reanalyzed by Roth 2026, so new value would come from independent pipelines on disk-centring); (2) Keck/NIRSPEC 2016-2017 Paganini nights via KOA; (3) the JWST Nov 2022 NIRSpec cube (MAST, public); (4) Galileo E12/E26 MAG/PWS/EPD in PDS PPI; (5) Juno JADE/UVS/MAG for the Sep 2022 flyby (PDS PPI and Atmospheres).

### Gaps
- Exact HST program IDs for Roth 2014 (I believe GO 13040 [PK]) and Sparks 2016/2017 (GO 13620/13829 [PK]) were not verified in MAST this session.
- JWST program ID for the Europa Nov 2022 NIRSpec observation: I believe GTO 1250 (PI Villanueva) [PK], not verified.
- The ALMA Europa plume/H2CO survey: author list, project codes and frequencies not captured.
- Whether Juno UVS saw any plume or exosphere signature during the Sep 2022 Europa flyby was not checked.
- No Europa-specific JWST Cycle 2-4 result after 2024 was found in this session; there may be follow-ups (for example a second epoch in Tara Regio).

---

## Io: SO2, SO, NaCl, KCl, S, S2, eclipse collapse; JWST; Io as the abiotic sulfur baseline

### Takeaway
Io's atmosphere is a volcanically and sublimation-supported SO2 atmosphere with SO, S, S2, O, NaCl and KCl (localized over volcanic vents), plus a torus-fed S/O/Na/K/Cl plasma and neutral cloud system. ALMA gives spatially resolved SO2/SO/NaCl/KCl maps and strongly fractionated sulfur isotopes (34S/32S = 0.0595 ± 0.0038, δ34S ≈ +347 ± 86‰), which show sulfur loss of 94-99% over Io's history. JWST/NIRSpec found forbidden SO 1.707 µm emission peaking above Kanehekili Fluctus (vent-excited SO at about 1500 K) and the first [S I] 1.082/1.131 µm emission. Any biosignature search elsewhere must not mistake these Io-derived or Io-like abiotic sulfur signals (SO2, SO, H2S-free S chemistry, S2, isotope fractionation, NaCl/KCl) for anything biological.

### Cited Findings
- [MEASURED] ALMA submillimetre observations of SO2 and SO sulfur isotopes and NaCl/KCl chlorine isotopes: **34S/32S = 0.0595 ± 0.0038**, highly enriched versus Solar System values (δ34S = +347 ± 86‰). This implies Io has lost 94-99% of its available sulfur over its history. SO shares the SO2 ratio within errors (expected photochemical fractionation factor 1.009). NaCl and KCl are confined to a few localized points interpreted as volcanic plumes, unlike the broad SO2, de Kleer et al. 2024, Science, "Isotopic evidence of long-lived volcanism on Io", [arXiv 2405.18595](https://arxiv.org/pdf/2405.18595); supplementary materials [Science adj0625 SM](https://authors.library.caltech.edu/records/1r9ne-53v15/preview/science.adj0625_sm.pdf) (DOI 10.1126/science.adj0625, from file name).
- [MEASURED] NaCl and KCl (ALMA, **eight dates 2012-2018**). Gas temperatures about 500-1000 K imply a volcanic origin. NaCl:KCl was about 5-6 (June 2015) and about 3.5-10 (June 2016), which implies about 1300 K magma that preferentially outgasses KCl. Photochemistry predicts a lifetime of about 3 h (Moses et al. 2002), yet NaCl appeared stable over four months in 2016-2017, Redwing, de Pater et al. 2022, "NaCl & KCl in Io's Atmosphere", [arXiv 2209.12974](https://arxiv.org/abs/2209.12974) (journal placement not confirmed in search results; likely PSJ 2022 [PK]).
- [MEASURED] ALMA maps of SO2, SO and KCl in and out of eclipse, showing that volcanic plumes sustain part of the atmosphere, de Pater et al. 2020, PSJ 1, 60, [TU Delft PDF](https://pure.tudelft.nl/ws/portalfiles/portal/111181583/Pater_2020_Planet._Sci._J._1_60.pdf); [Berkeley news, Oct 2020](https://news.berkeley.edu/2020/10/21/active-volcanoes-feed-ios-sulfurous-atmosphere/); eclipse study [arXiv 2009.07729](https://arxiv.org/pdf/2009.07729.pdf).
- [MEASURED, older] Atmospheric collapse in eclipse: SO2 column drops by a factor of about 5 within about 10 min of ingress (Tsang et al. 2016, JGR, Gemini/TEXES 19 µm) [PK: doi:10.1002/2016JE005025](https://doi.org/10.1002/2016JE005025). The residual volcanic component persists (de Pater 2020 above).
- [MEASURED, older] SMA/IRAM disk-resolved SO2, SO (Moullet et al. 2008 A&A; 2010 Icarus; 2013 ApJ). Moullet's submillimetre spectroscopy first measured Io's atmospheric winds, [Moullet KISS presentation](https://www.kiss.caltech.edu/workshops/tidal_heating/presentations/Moullet_2.pdf) [specific papers PK].
- [MEASURED, older] NaCl first detected at IRAM 30 m (Lellouch et al. 2003, Icarus 162, 125) [PK]; KCl first detected with ALMA (Moullet et al. 2015, DPS abstract) [PK].
- [MEASURED, older] S2 in the Pele plume (HST/FOS UV, Spencer et al. 2000 Science 288, 1208) [PK: doi:10.1126/science.288.5469.1208](https://doi.org/10.1126/science.288.5469.1208). S2/SO2 about 0.08-0.3 in Pele.
- [MEASURED] JWST/NIRSpec IFU (R≈2700, 1.65-5.3 µm), **Nov 2022**, Io in eclipse: forbidden SO a1Δ→X3Σ− 1.707 µm emission over the southern hemisphere, peaking at **Kanehekili Fluctus**. This was the first time it was seen above an active volcano. It implies SO ejected from the vent in an excited state (about 1500 K). Thermal emission from several volcanoes also detected, de Pater et al. 2023, JGR Planets, [TU Delft PDF](https://research.tudelft.nl/files/157356316/JGR_Planets_2023_Pater.pdf); [Berkeley news](https://news.berkeley.edu/?p=114859); [Eos spotlight](https://eos.org/research-spotlights/webb-telescope-spies-ios-volcanic-activity-and-sulfurous-atmosphere). Program: JWST ERS 1373 (de Pater & Fouchet) [PK].
- [MEASURED] JWST/NIRSpec, Aug 2023, Io in eclipse: first **[S I] 1.082 and 1.131 µm** emission. SO concentrated above Kanehekili and two northern regions; [S I] spread in a northern band. [S I] is mainly produced by torus electrons impacting the SO2 atmosphere, not by volcanic S atoms, Jordan et al. (Leicester), [figshare record](https://figshare.le.ac.uk/articles/journal_contribution/First_Detection_of_SI_in_Near-IR_JWST_Observations_of_Io_in_Eclipse_and_Comparison_With_SO_Emissions_Evolving_Volcanic_Eruptions_and_Prior_UV_HST-STIS_SI_Emissions/30598271); [Eos spotlight](https://eos.org/research-spotlights/webb-telescope-spies-ios-volcanic-activity-and-sulfurous-atmosphere).
- [MEASURED] Juno close flybys **30 Dec 2023 and 3 Feb 2024** (about 1500 km). JIRAM imaged the about 200 km Loki Patera lava lake and "hot rings" around lava lakes (crust overturn versus central upwelling models), [NASA/JPL](https://www.jpl.nasa.gov/news/nasas-juno-gets-a-close-up-look-at-lava-lakes-on-jupiters-moon-io/); Mura et al. 2024, Comms Earth & Environment, doi:10.1038/s43247-024-01486-5 (via search result); Loki analysis using the PDS JIRAM bundle, [arXiv 2410.10686](https://arxiv.org/pdf/2410.10686). JIRAM Io observations over the first 62 orbits, [EGU25-7099](https://meetingorganizer.copernicus.org/EGU25/EGU25-7099.html?pdf).
- [MEASURED] Juno gravity science on the same flybys found no global shallow magma ocean (Park et al. 2025, Nature) [PK].

### Inferences
- **Io false-positive checklist** for biosignature searches in the Jovian system and beyond:
  - SO2 + SO + S + S2 + O + NaCl + KCl are all abiotic volcanic/photochemical.
  - Large δ34S fractionation (+347‰) comes from atmospheric escape, not biology. Sulfur isotope anomalies elsewhere (for example on Europa's trailing hemisphere, fed by Iogenic S+) cannot be read as microbial sulfate reduction without excluding this.
  - Warm (500-1500 K) NaCl/KCl/SO trace volcanic vents.
  - Forbidden SO 1.707 µm and [S I] near-IR emission need no chemistry beyond electron impact and vent excitation.
  - H2S is at most a minor species on Io (no robust atmospheric detection; a surface H2S ice claim exists [PK]). H2S or reduced sulfur elsewhere would therefore be more diagnostic, but it is also volcanic on Earth.
- Iogenic sulfur is implanted on Europa's trailing hemisphere (SO2, sulfuric acid hydrate), so Io is literally the source of part of Europa's surface chemistry.

### Gaps
- ALMA project codes for the de Kleer 2024 and Redwing 2022 datasets were not captured (the ALMA archive search by target "Io" will list them; many 2012-2018 datasets are well past the 12-month proprietary period).
- No JWST Cycle 2-4 Io results beyond the 2023 papers were checked.
- Juno JIRAM/UVS PDS volume IDs for PJ57/PJ58 were not confirmed; the Loki paper states it used the PDS JIRAM calibrated bundle.
- Juno UVS/JADE atmospheric or torus results from the Io flybys were not covered.

---

## Ganymede and Callisto: O2, H2O, CO2 atmospheres, organics

### Takeaway
Ganymede has a radiolytic O2 atmosphere (HST UV aurora, since 1998) and a sublimated H2O component near the subsolar point (HST, Roth et al. 2021). JWST added a patchy CO2 exosphere concentrated at high latitudes/polar caps (Bockelée-Morvan et al. 2024), while MIRI did not detect H2O. Callisto has a CO2 atmosphere (Galileo NIMS, Carlson 1999; JWST, Cartwright et al. 2024) and an O2 atmosphere (column about 4e15 cm^-2) far denser than surface radiolysis models predict by 2-3 orders of magnitude. No organics have been detected in any Ganymede or Callisto atmosphere. Surface "tholin-like" and C-H/CN-bearing absorptions on Callisto are suggested, but they are surface features.

### Cited Findings
**Ganymede**
- [MEASURED] O2 via HST/GHRS O I 130.4/135.6 nm aurora, Hall et al. 1998 ApJ 499, 475 [PK]; auroral ovals (Feldman et al. 2000) [PK].
- [MEASURED] H2O near the subsolar region from HST/STIS O I 130.4/135.6 ratio, Roth et al. 2021 Nature Astronomy 5, 1043 [PK: doi:10.1038/s41550-021-01426-9](https://doi.org/10.1038/s41550-021-01426-9). The search tools did not surface a page to confirm this; see Gaps.
- [MEASURED] CO2 gas exosphere, JWST (NIRSpec, first detection): patchy, with column maxima not at the subsolar point. MIRI searched for exospheric H2O and did not detect it, in tension with plasma-based estimates of a denser atmosphere (a warmer atmosphere could reconcile them), Bockelée-Morvan et al. 2024, A&A 690, L11, [A&A](https://www.aanda.org/10.1051/0004-6361/202451599); [arXiv 2409.13364](https://arxiv.org/html/2409.13364v1); [TU Delft record](https://repository.tudelft.nl/record/uuid:c435da89-4604-4562-a6d0-10f8a5d431c1).
- [MEASURED, surface] JWST also maps surface CO2 ice and possible organics/hydrated salts on Ganymede (same programme) [PK].
- [MEASURED] Juno Ganymede flyby 7 Jun 2021 (1046 km): Juno UVS, JIRAM salts and possible organics (aliphatic aldehydes) and ammonium chloride in surface spectra (Tosi et al. 2024, Nature Astronomy) [PK]. Surface, not atmosphere.

**Callisto**
- [MEASURED, older] CO2 atmosphere, Galileo NIMS limb 4.26 µm, column about 0.8e15 cm^-2 (Carlson 1999, Science 283, 820) [PK: doi:10.1126/science.283.5403.820](https://doi.org/10.1126/science.283.5403.820).
- [MEASURED] JWST/NIRSpec CO2 gas: "first detection of CO2 gas on Callisto since the Galileo mission"; carbon-rich surface with CO2 ice concentrated on the leading hemisphere. Column maxima do not match the subsolar point or the surface CO2 ice maxima, which suggests some crustal outgassing, Cartwright et al. 2024, "Revealing Callisto's carbon-rich surface and CO2 atmosphere with JWST", [arXiv 2401.17236](https://arxiv.org/pdf/2401.17236); follow-up "Callisto from JWST: CO2-rich terrain on the leading hemisphere and global patterns of H2O ice", [arXiv 2608.04272](https://arxiv.org/pdf/2608.04272); patchy/outgassing interpretation summarized in [Bockelée-Morvan et al. 2024](https://www.aanda.org/articles/aa/full_html/2024/10/aa51599-24/aa51599-24.html).
- [MEASURED] O2 on Callisto: column **(4.0 ± 0.9) × 10^15 cm^-2** (search snippet from Princeton-affiliated work; the instrument was not captured), [Princeton "Callisto's atmosphere: the oxygen enigma"](https://collaborate.princeton.edu/en/publications/callistos-atmosphere-the-oxygen-enigma/). Modelling shows radiolysis of exposed surface ice underproduces this by about 2-3 orders of magnitude, same source. Earlier, O2 was inferred from Galileo ionosphere radio occultation (Kliore et al. 2002) and from HST far-UV O I emission (Cunningham et al. 2015, Icarus 254, 178) [PK].
- [MEASURED] ALMA thermal maps of Callisto at 0.87, 1.3 and 3 mm: emissivities 0.85-0.97 (versus 0.75-0.85 for Europa and Ganymede), Camarca et al. 2025, [arXiv 2507.12671](https://arxiv.org/abs/2507.12671); 600-700 GHz ALMA calibration data, [PSJ doi:10.3847/PSJ/ae2eb0](https://iopscience.iop.org/article/10.3847/PSJ/ae2eb0). Thermal only, but these datasets also contain continuum spectral windows where line searches could be done.

### Inferences
- The "O2 enigma" on Callisto and the patchy CO2 on both moons show that thin-atmosphere abundances are not yet predictable from surface radiolysis alone. An unexplained excess species on these moons is not evidence of biology by default.
- Ganymede and Callisto are good controls for Europa: similar ice and radiolysis chemistry, probably no (or deeper, less accessible) ocean exchange. A species seen on Europa but not on Ganymede/Callisto at similar irradiation would be more interesting.

### Gaps
- The Roth et al. 2021 Ganymede H2O paper and the Callisto O2 measurement's instrument/date could not be confirmed with live sources in the tool budget.
- The JWST programme IDs for Ganymede (likely ERS 1373) and Callisto (Cartwright, likely GO 2060 [PK]) were not verified.
- No atmospheric organic detections on Ganymede or Callisto were found. The null result is not itself documented with published upper limits in sources checked.

---

## Facility and programme inventory; Galileo and Juno PDS data; Juno flyby results

### Takeaway
Public data exist for every moon across UV (HST/STIS), near-IR (Keck, Subaru, JWST NIRSpec), mid-IR (JWST MIRI, Gemini TEXES/IRTF), submillimetre (ALMA, SMA, IRAM) and in situ (Galileo, Juno). Most pre-2025 observations have passed their proprietary periods (HST/JWST: 12 months default; ALMA: 12 months; Keck: 18 months [PK]). I verified the key papers and their data descriptions but could not check individual programme IDs in archives within the tool budget.

### Cited Findings
- HST/STIS Europa far-UV: 14 years of data used in the 2026 reanalysis, [SwRI](https://www.swri.org/newsroom/press-releases/swri-findings-reconsider-the-existence-of-europa-s-vapor-plumes). Archive: MAST, https://mast.stsci.edu.
- JWST/NIRSpec IFU Europa, 23 Nov 2022, [Universe Today](https://www.universetoday.com/articles/if-europa-has-geysers-theyre-very-faint); JWST Io NIRSpec Nov 2022 and Aug 2023, [de Pater 2023](https://research.tudelft.nl/files/157356316/JGR_Planets_2023_Pater.pdf), [Jordan et al.](https://figshare.le.ac.uk/articles/journal_contribution/First_Detection_of_SI_in_Near-IR_JWST_Observations_of_Io_in_Eclipse_and_Comparison_With_SO_Emissions_Evolving_Volcanic_Eruptions_and_Prior_UV_HST-STIS_SI_Emissions/30598271); JWST Ganymede NIRSpec+MIRI, [A&A](https://www.aanda.org/10.1051/0004-6361/202451599); JWST Callisto, [arXiv 2401.17236](https://arxiv.org/pdf/2401.17236). Archive: MAST.
- Keck/NIRSPEC Europa, 17 dates 2016-2017, [arXiv 2409.19053](https://arxiv.org/html/2409.19053v1). Archive: KOA, https://koa.ipac.caltech.edu.
- Subaru/IRCS Europa, 17 Jul 2021, [arXiv 2409.19053](https://arxiv.org/html/2409.19053v1). Archive: SMOKA, https://smoka.nao.ac.jp [PK].
- ALMA Io, eight dates 2012-2018 (NaCl/KCl), [arXiv 2209.12974](https://arxiv.org/abs/2209.12974); ALMA Io isotopes, [arXiv 2405.18595](https://arxiv.org/pdf/2405.18595); ALMA Callisto thermal, [arXiv 2507.12671](https://arxiv.org/abs/2507.12671); ALMA calibration data of Callisto (it is used as a flux calibrator, so much archival ALMA data on Callisto, Ganymede and Io exists as calibrator scans), [PSJ](https://iopscience.iop.org/article/10.3847/PSJ/ae2eb0). Archive: https://almascience.org/aq.
- Juno: Europa flyby 29 Sep 2022 (JADE O2/H2+), [Szalay 2024](https://boris.unibe.ch/197146/1/s41550-024-02206-x.pdf); Io flybys Dec 2023 / Feb 2024 (JIRAM), [NASA/JPL](https://www.jpl.nasa.gov/news/nasas-juno-gets-a-close-up-look-at-lava-lakes-on-jupiters-moon-io/); JIRAM calibrated bundle in PDS, [arXiv 2410.10686](https://arxiv.org/pdf/2410.10686); JunoCam images archived in PDS, [EPSC2024-731](https://meetingorganizer.copernicus.org/EPSC2024/EPSC2024-731.html).
- Galileo E12 MAG/PWS used for the Jia 2018 plume inference, [arXiv 2409.19053](https://arxiv.org/html/2409.19053v1). Archive: PDS PPI, https://pds-ppi.igpp.ucla.edu; NIMS/UVS in PDS Imaging/Atmospheres [PK].

### Inferences
- The highest-value, under-exploited public assets for a chemical reanalysis are probably (a) ALMA calibrator scans of Callisto/Ganymede/Io/Europa, with many spectral windows, for blind line searches, and (b) the JWST NIRSpec IFU cubes, which are public and have high S/N, to re-fit for minor species (H2O2, CO, OCS, CH-stretch organics, 13CO2).
- Juno's extended mission ended its satellite flyby phase in 2024; any new in-situ moon data before 2030 will come from Clipper/JUICE cruise only (no moons).

### Gaps
- No programme or project IDs were verified directly in MAST, KOA or the ALMA archive during this session. The report writer should run archive target searches (Europa, Io, Ganymede, Callisto) to populate IDs. IDs marked [PK] above are plausible but unverified.
- IRTF/TEXES, VLA, GBT, JCMT, NOEMA and SMA programme lists for the Galilean moons were not researched (VLA/GBT detect thermal continuum, not atmospheric lines, for these moons [PK]).
- Whether the Juno PJ45 (Europa), PJ57/58 (Io) and PJ34 (Ganymede) data are fully in PDS was not verified by volume ID.

---

## Europa Clipper and JUICE status (as of December 2026); any public data

### Takeaway
Europa Clipper (launched 14 Oct 2024) completed its Mars gravity assist on 1 Mar 2025 and its Earth flyby on 3 Dec 2026 (3228 km). Arrival is in 2030. JUICE flew by Venus on 31 Aug 2025 (remote sensing off for thermal reasons). It had an Earth flyby reported for 28 Sep 2026 (single source) and will have another in Jan 2029, with Jupiter arrival in July 2031. Neither has returned Jovian moon data. Cruise data (Europa-UVS observations of interstellar comet C/2025 N1 ATLAS; joint Earth hydrogen corona observations) are reported in abstracts and press coverage only. I found no formal PDS or PSA release.

### Cited Findings
- Europa Clipper launch 14 Oct 2024; Mars gravity assist 1 Mar 2025; Earth flyby 3 Dec 2026 at 3228 km, [Wikipedia](https://en.wikipedia.org/wiki/Europa_Clipper); [NASA launch release](https://www.nasa.gov/news-release/liftoff-nasas-europa-clipper-sails-toward-ocean-moon-of-jupiter/); [TechTimes, 1 Dec 2026](https://www.techtimes.com/articles/331939/20261201/nasa-europa-clipper-earth-flyby-thursday-radar-never-had-full-ground-test-so-mars-gave-40-minutes.htm); [Archyde](https://www.archyde.com/nasas-europa-clipper-buzzes-earth-in-final-gravity-assist-before-2030-jupiter-arrival/) (secondary).
- Europa-UVS observed interstellar comet C/2025 N1 (ATLAS) during cruise, [EGU26-7780](https://meetingorganizer.copernicus.org/EGU26/EGU26-7780.html?pdf=); Europa-UVS joint Earth H-corona observations with LRO during the Earth flyby (secondary), [Archyde](https://www.archyde.com/nasas-europa-clipper-buzzes-earth-in-final-gravity-assist-before-2030-jupiter-arrival/); instrument deployments, [JPL](https://www.jpl.nasa.gov/news/nasas-europa-clipper-millions-of-miles-down-instruments-deploying/).
- JUICE Venus flyby 31 Aug 2025, successful, remote sensing off, [ESA](https://www.esa.int/Enabling_Support/Operations/Juice_team_resolves_anomaly_on_approach_to_Venus); [CNES](https://cnes.fr/en/node/2382). Earth flyby reported 28 Sep 2026 at 8640 km (one secondary source; an ESA status abstract lists it as upcoming), see [EPSC2026-72](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-72.html); final Earth flyby Jan 2029; Jupiter arrival July 2031, same search results. Lunar-Earth flyby Aug 2024 produced images but no formal PSA science release was found.

### Inferences
- For the 2027 reanalysis window, no spacecraft data on the moons from Clipper or JUICE will exist. Reanalysis has to rely on HST, JWST, ALMA, Keck, Galileo and Juno.
- Clipper's MASPEX (mass spectrometer), SUDA (dust analyzer), Europa-UVS and E-THEMIS are the instruments that will directly test plumes and organics from 2030-2031. Predictions registered now against archival data would be testable then.

### Gaps
- No official NASA/ESA page confirming the JUICE Sep 2026 Earth flyby outcome was fetched.
- Whether any Clipper cruise data (Mars flyby: E-THEMIS, REASON radar test) have been released to PDS by Dec 2026 was not determined.

---

## Abiotic chemistry baseline that a life-related signal must beat

### Takeaway
On the icy moons, magnetospheric radiolysis and sputtering of H2O + CO2 + S-bearing + salt surfaces produce O2, H2O2, O3, H2, CO2, CO, SO2, H2SO4 hydrates and Na/K/Cl atoms. Io's volcanism adds SO2, SO, S, S2, NaCl, KCl and strongly fractionated sulfur. A credible biosignature would need a species or isotope pattern that these processes cannot produce at the measured rates: for example reduced organics or CH4 in chemical disequilibrium with the roughly 12 kg/s Europa O2 source, or carbon-isotope fractionation inconsistent with the measured 12C/13C = 83 ± 19.

### Cited Findings
- Radiolytic O2 production at Europa about 12 kg/s (≤18 kg/s), [Szalay et al. 2024](https://boris.unibe.ch/197146/1/s41550-024-02206-x.pdf).
- CO2 could arise from irradiation of organics rather than direct ocean delivery, [Scientific American](https://www.scientificamerican.com/article/jupiters-moon-europa-may-hide-tantalizing-carbon-in-mysterious-ocean/).
- 12C/13C = 83 ± 19 in Europa CO2 (consistent with Solar System values within errors, so no biological fractionation is evident), [NASA/Villanueva summary](https://science.nasa.gov/missions/webb/nasas-webb-finds-carbon-source-on-surface-of-jupiters-moon-europa).
- Io sulfur isotope fractionation δ34S ≈ +347‰ from escape, [de Kleer et al. 2024](https://arxiv.org/pdf/2405.18595).
- Io NaCl/KCl volcanic at 500-1000 K, [Redwing et al. 2022](https://arxiv.org/abs/2209.12974).
- Callisto O2 excess of 2-3 orders of magnitude over surface radiolysis models, [Princeton](https://collaborate.princeton.edu/en/publications/callistos-atmosphere-the-oxygen-enigma/).
- Formaldehyde upper limit at Europa <0.016% relative to water (ALMA), more than 10× below the Enceladus plume, [arXiv 2404.05525](https://arxiv.org/pdf/2404.05525.pdf) context.

### Inferences
- The 13C value has large errors (±19, about 23%), so it cannot distinguish biotic from abiotic carbon. A reanalysis of the JWST cube would need a several-fold S/N gain to matter.
- Sulfur chemistry on Europa's trailing hemisphere is contaminated by Iogenic sulfur. Leading-hemisphere chaos regions (Tara, Powys) are the cleanest places to look for endogenic chemistry.

### Gaps
- No quantitative radiolytic yield tables (G-values for H2O2, CO, HCOOH, H2CO from CO2+H2O ice) were collected. The report writer would need lab sources (for example Hudson & Moore, Loeffler & Baragiola) [PK].
- No published upper limits on CH4, CH3OH or HCN in Europa's exosphere were found in this session.
