# Saturn's moons: plume and exosphere chemical signatures for a public-data reanalysis (status as of Jan 2027)

Scope: Enceladus (plume gas and grains), Titan upper atmosphere (ALMA, JWST/Keck, Cassini), Dione and Rhea exospheres, public datasets, abiotic baselines, mission status. Research budget was limited (about 20 tool calls), so several items are listed as Gaps for follow-up. Labels used: **[MEASURED]** = reported detection from instrument data; **[MODEL]** = model-dependent inference or prediction; **[CLAIM/CONTESTED]** = interpretation that is disputed or depends heavily on fitting choices.

## Q1. Enceladus: what is measured in plume gas and grains, which reanalyses exist, and what would a methanogen signature look like?

### Takeaway
Plume gas is about 96 to 99% H2O with percent-level CO2, CH4, NH3 and H2 (Waite 2017, INMS E21 open-source mode), plus HCN, C2H2, C3H6 and probably C2H6 from the Peter et al. 2024 statistical reanalysis of slow-flyby INMS spectra. Grains carry salts, silica, macromolecular and low-mass N/O-bearing and aromatic organics, and sodium phosphate (CDA). The methanogenesis argument rests on H2 being thermodynamically available (Waite 2017) and on a Bayesian model (Affholder 2021) that is sensitive to priors; no isotope data exist to separate biotic from abiotic CH4.

### Cited Findings

**Plume gas composition (INMS)**
- [MEASURED] Waite et al. 2017, Science 356:155-159, DOI 10.1126/science.aai8703. E21 flyby, 28 Oct 2015, 8.5 km/s; INMS used Open Source Neutral Beaming (OSNB) mode specifically to avoid H2 produced inside the instrument by water-titanium reactions in the Closed Source Neutral (CSN) antechamber. Table 1 mixing ratios: H2O 96 to 99%, CO2 0.3 to 0.8%, CH4 0.1 to 0.3%, NH3 0.4 to 1.3%, H2 0.4 to 1.4%. H2 release rate 1 to 5 × 10^9 mol/yr. Observed H2/(CH4+CO2) ≈ 0.4 to 3.5; H2/CH4 ≈ 1 to 14. [Waite et al. 2017 PDF](https://sseh.uchicago.edu/doc/Waite_et_al_2017.pdf)
- [MODEL] Waite 2017 rules out major alternative H2 sources by estimate: surface radiolysis ~10^7 mol/yr and would yield O2/H2 ~0.5 (not observed); ice-silica shearing ≤4 × 10^4 mol/yr; core radiolysis ≤10^8 mol/yr; NH3 cracking would produce N2 (not observed). Concludes hydrothermal rock processing is the most likely H2 source. [Waite 2017](https://sseh.uchicago.edu/doc/Waite_et_al_2017.pdf)
- [MODEL] Waite 2017 chemical affinity for hydrogenotrophic methanogenesis (CO2 + 4H2 → CH4 + 2H2O): ~50 to 120 kJ/(mol CH4) for ocean pH ~9 to 11, nominal CH4/CO2 = 0.4; uncertainty ~10 kJ/mol; affinity positive unless pH > 12. [Waite 2017](https://sseh.uchicago.edu/doc/Waite_et_al_2017.pdf)
- [MEASURED, earlier] Waite et al. 2009, Nature 460:487-490, "Liquid water on Enceladus from observations of ammonia and 40Ar in the plume." [Nature](https://www.nature.com/articles/nature08153). Waite and Magee EPSC 2010 reported E7 (Nov 2009) showed decreased concentrations of most organics and no 40Ar signal, with exceptions for H2S, HCN, NH3, i.e. flyby-to-flyby and velocity-dependent composition. [EPSC2010-305](https://meetingorganizer.copernicus.org/EPSC2010/EPSC2010-305.pdf); velocity dependence noted in [EPSC-DPS2011-61](https://meetingorganizer.copernicus.org/EPSC-DPS2011/EPSC-DPS2011-61-4.pdf)
- [MEASURED, statistical reanalysis] Peter, Nordheim & Hand 2024, Nature Astronomy, "Detection of HCN and diverse redox chemistry in the plume of Enceladus," DOI 10.1038/s41550-023-02160-0 ([Springer](https://link.springer.com/article/10.1038/s41550-023-02160-0); [arXiv 2301.05259](https://arxiv.org/html/2301.05259v2)). Data: averaged CSN spectra (70 eV) from slow flybys E14, E17, E18 (<7.5 km/s), mass 1 to 99 u, masses 1 and 2 excluded (so H2 is NOT re-derived; 0.9% adopted from Waite 2017). Best-fit volume mixing ratios: H2O 95.9 ± 0.3%, NH3 1.8 ± 0.1%, CO 0.72 ± 0.07% (attributed mostly to instrument fragmentation), CO2 0.45 ± 0.04%, CH4 0.11 ± 0.02%, HCN 0.11 ± 0.02%, C2H2 0.023 ± 0.005% (p = 0.92), C3H6 0.004 ± 0.002% (p = 0.87), C2H6 0.013 ± 0.010% (p = 0.70), alcohols < 0.02% (CH3OH < 0.005%), O2 < 0.008% (p = 0.64), 40Ar < 0.004%, tentative H2S < 0.003% and PH3 < 0.002%. [arXiv HTML v2](https://arxiv.org/html/2301.05259v2)
- Method of Peter 2024: 50-compound spectral library; exhaustive model search up to 15 species (~7.7 × 10^10 models) with H2O, CO2, CH4 always included; forward stepwise to 50; scored by small-sample AICc, models within relative likelihood λ > e^-3 combined by Akaike-weight multi-model averaging. Optimal complexity 10 to 15 species; overfitting above 15. [arXiv HTML v2](https://arxiv.org/html/2301.05259v2)
- Version change: arXiv v1 abstract listed CH2O (formaldehyde) where the published version lists C2H6, showing species assignments moved between preprint and publication. [arXiv v1](https://arxiv.org/abs/2301.05259v1)

**Degeneracies in INMS spectra**
- [CLAIM/CONTESTED] Mass 27/28: earlier analyses had an N2 + HCN versus C2H4 ambiguity; Peter 2024 resolves it by making CO the dominant mass-28 contributor with minor C2H6, and find model fit drops sharply without HCN. Earlier HCN upper limits: < 0.5% (Waite 2006, E2), < 0.58% and < 0.74% (Waite 2009, E3, E5). [arXiv HTML v2](https://arxiv.org/html/2301.05259v2). INMS literature has long described the plume as containing "carbon monoxide and/or molecular nitrogen" at mass 28. [PMC6027964 (Postberg 2018)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6027964)
- [CLAIM/CONTESTED] Mass 32: alcohols and CO2 fragmentation overlap O2, so O2 is not precisely quantified. [arXiv HTML v2](https://arxiv.org/html/2301.05259v2)
- Mass 44: CO2 and C3H8 are both in the Peter 2024 library but the paper does not analyse their overlap in detail. [arXiv HTML v2](https://arxiv.org/html/2301.05259v2)
- Mass 2: H2 in CSN mode is contaminated by H2 made from H2O on titanium walls; only OSNB (E21) gives native H2, and OSNB is far less sensitive. [Waite 2017](https://sseh.uchicago.edu/doc/Waite_et_al_2017.pdf)

**Ice grains (CDA)**
- [MEASURED] SiO2 nanoparticles found by CDA, cited by Waite 2017 as evidence for hydrothermal activity (ref. 13 there, Hsu et al. 2015). [Waite 2017](https://sseh.uchicago.edu/doc/Waite_et_al_2017.pdf)
- [MEASURED] Postberg et al. 2018, Nature 558:564-568, "Macromolecular organic compounds from the depths of Enceladus": a small fraction of grains carry complex, high-mass, poorly soluble organics; proposed organic-rich film atop the ocean. [PMC6027964](https://pmc.ncbi.nlm.nih.gov/articles/PMC6027964); [FU Berlin PDF](https://www.geo.fu-berlin.de/en/geol/fachrichtungen/planet/projects/habitat_oasis/_layout/postberg_18a.pdf)
- [MEASURED] Khawaja et al. 2019, MNRAS 489:5231-5243, "Low-mass nitrogen-, oxygen-bearing, and aromatic compounds in Enceladean ice grains" (Type 2 grains, soluble volatile organics). [MNRAS](https://academic.oup.com/mnras/article/489/4/5231/5573821); [PDF](https://www.geo.fu-berlin.de/en/geol/fachrichtungen/planet/projects/habitat_oasis/_layout/khawaja_19.pdf)
- [MEASURED] Postberg et al. 2023, Nature 618:489-493, DOI 10.1038/s41586-023-05987-9: sodium phosphates (Na2HPO4/Na3PO4) in CDA spectra of E-ring grains. Phosphate-rich grains match lab analogues with 0.05 to 0.60 M total phosphate (Na2HPO4:Na3PO4 > 2.5:1); inferred ocean concentration 0.8 to 21 mM after averaging over all Type 3 grains; at least ~100× Earth ocean; phosphite not detected (upper limit ≥10× below phosphate). [Nature PDF](https://www.nature.com/articles/s41586-023-05987-9.pdf); [PMC10266972](https://pmc.ncbi.nlm.nih.gov/articles/PMC10266972); [EGU23-5425](https://meetingorganizer.copernicus.org/EGU23/EGU23-5425.html)
- [MEASURED] Khawaja et al. 2025, Nature Astronomy, DOI 10.1038/s41550-025-02655-y, published 1 Oct 2025: grains freshly ejected (minutes old) hit CDA at ~18 km/s during a 2008 flyby (E5); same organic families as E-ring grains plus new ones incl. aliphatic and cyclic esters and ethers; interpreted as formed in the ocean, hinting at hydrothermal origin, not evidence of life. [NASA/JPL](https://www.jpl.nasa.gov/news/nasa-cassini-study-finds-organics-fresh-from-ocean-of-enceladus/); [ESA](https://www.esa.int/Science_Exploration/Space_Science/Cassini-Huygens/Cassini_proves_complex_chemistry_in_Enceladus_ocean); [EurekAlert](https://www.eurekalert.org/news-releases/1099915)
- [CLAIM] Sept 2026, two Science Advances papers (secondary reporting): plume droplets freeze slowly and fragment, separating salts and organics into different grains; a methanogenic archaeon grew under simulated Enceladus ocean conditions (LMU-led). Neither is a life detection. [phys.org Sept 2026](https://phys.org/news/2026-09-great-news-saturn-moon-enceladus.html). Primary papers not retrieved.
- [CLAIM] 2026 arXiv preprint on visible spectra of plume/E ring reports features possibly from organic materials and/or missing sub-micron particles. [arXiv 2607.15940](https://arxiv.org/pdf/2607.15940)

**JWST plume**
- [MEASURED] Villanueva et al. 2023, Nature Astronomy, DOI 10.1038/s41550-023-02009-6: NIRSpec (GTO program 1250) maps a water plume >20 Enceladus diameters (~9,600 km) feeding a torus; ~30% of water stays in torus, ~70% escapes; release ~300 kg/s (NASA quotes "79 gallons per second"). [Nature](https://www.nature.com/articles/s41550-023-02009-6); [arXiv 2305.18678](https://arxiv.org/abs/2305.18678); [ESA/Webb weic2314](https://esawebb.org/news/weic2314/); [NASA GSFC nugget](https://science.gsfc.NASA.gov/600/public-nuggets/WebbEnceladus-nugget20230717.pdf). (Note: the 300 kg/s figure is from my recollection of the paper; verify in the Nature text. The gallons/s figure is NASA's.)
- [CLAIM, preliminary] Dec 2026 Caltech-led JWST NIRSpec monitoring over a full orbit: vapor output nearly constant with orbital phase while ice jets vary, suggesting vapor may partly come from warm crustal ice rather than directly from the ocean; presented at a conference (AGU), not yet peer reviewed. [Science news](https://www.science.org/content/article/new-telescope-data-complicate-search-life-saturn-s-moon) (paywalled, 403 on fetch); [secondary summary](https://www.martincid.com/science/enceladus-water-vapor-steady-ice-jets-vary-webb-ocean-source-agu/)

**Methanogen vs serpentinization**
- [MODEL] Affholder et al. 2021, Nature Astronomy 5:805-814, DOI 10.1038/s41550-021-01372-6: Bayesian comparison of plume H2 and CH4 escape rates; even the highest abiotic (serpentinization-linked) CH4 production estimate appears insufficient, while adding methanogens can match; authors explicitly do not claim life. [Springer](https://link.springer.com/article/10.1038/s41550-021-01372-6); [HAL open copy](https://hal.sorbonne-universite.fr/hal-03384808/document); [U Arizona](https://experts.arizona.edu/en/publications/bayesian-analysis-of-enceladuss-plume-data-to-assess-methanogenes/)
- [MODEL, prior-sensitive] Posterior for methanogenesis is highest only when the prior probability of methanogens given habitable conditions exceeds ~0.35; isotopes (C, N, D/H) proposed to separate primordial vs modern CH4. [Astrobites](https://astrobites.org/2021/06/15/bayesian-enceladus-plume/). Model code and simulated datasets public on GitLab per the data statement. [Springer](https://link.springer.com/article/10.1038/s41550-021-01372-6)
- [MODEL] Waite 2017 notes that stored core H2 with carbon and metal catalysts could abiotically make CH4 (Fischer-Tropsch-type), and that H2/CH4 ≈ 1 to 14 may be too high for large stored-H2 input. [Waite 2017](https://sseh.uchicago.edu/doc/Waite_et_al_2017.pdf)

### Inferences
- A methanogen signature in the existing data would be a CH4 excess over abiotic production combined with H2 drawdown relative to equilibrium; INMS cannot measure 13C/12C or D/H in CH4 at useful precision, so the current data can only constrain rates, not origin. The decisive test (CH4 isotopes, CH4/C2+ alkane ratio) needs a future mission.
- Ratio of C2H6 + C3H6 to CH4 from Peter 2024 (~0.15) could be compared with serpentinization and FTT product distributions (Bernard ratio style); this would be a cheap reanalysis target, but C2H6 is only "strong" at p = 0.70.
- A reanalysis should treat E14/E17/E18 CSN (chemistry-contaminated, high sensitivity) and E21 OSNB (native H2, low sensitivity) as separate likelihoods, and add instrument-produced CO, CH4 and H2 terms as nuisance parameters.
- The Dec 2026 JWST result, if confirmed, weakens the assumption that plume gas ratios equal ocean ratios, which affects Waite 2017 and Affholder 2021 directly.

### Gaps
- Primary text of Waite 2009 on the mass 28 CO vs N2 question was not retrieved.
- No published CH4 carbon isotope or H2O D/H for the Enceladus plume gas was found in this pass (Waite 2009 reported D/H from INMS per my memory; not verified here).
- Critiques specifically of Peter 2024 (e.g. by INMS team on antechamber chemistry or library completeness) were not found in this search budget.
- Hsu et al. 2015 silica (Nature 519:207) and Glein et al. 2015 pH ~11 papers not fetched directly.
- Whether CO2 or CH4 has been detected by JWST in the Enceladus plume (Villanueva 2023 reported CO2, CH4, NH3 upper limits, per my memory) not verified.

## Q2. Titan upper atmosphere: ALMA, Cassini INMS/CAPS, JWST/Keck detections; azotosome and vinyl cyanide membrane ideas

### Takeaway
ALMA has detected or mapped HCN, HC3N, CH3CN, C2H5CN, C2H3CN (vinyl cyanide), C3H4, CH3C3N and c-C3H2, plus 15N isotopologues, much of it mined from Titan flux-calibrator data in the public ALMA archive. JWST MIRI made the first detection of the CH3 radical (Nixon et al. 2025). The azotosome (acrylonitrile membrane) idea has been undercut by computation (Sandström & Rahm 2020) and lab work.

### Cited Findings
- [MEASURED] C2H5CN (ethyl cyanide): first spectroscopic detection, Cordiner et al. 2015 ApJL, 19 emission features >3σ, 222 to 241 GHz, concentrated in southern (autumn) hemisphere. [arXiv 1410.5325](https://arxiv.org/pdf/1410.5325)
- [MEASURED] C2H3CN (vinyl cyanide): Palmer et al. 2017, Science Advances, using archival ALMA (flux-calibration) data; confirmed and mapped by Lai et al. 2017 (three Band 7 lines) and Cordiner et al. proceedings. [NASA Astrobiology](https://astrobiology.nasa.gov/news/nasa-finds-moon-of-saturn-has-chemical-that-could-form-membranes/); [Lai et al. 2017 arXiv 1710.06411](https://ar5iv.labs.arxiv.org/html/1710.06411); [IAU proceedings](https://www.cambridge.org/core/journals/proceedings-of-the-international-astronomical-union/article/alma-observations-of-titans-atmospheric-chemistry-and-seasonal-variation/9C78516174DCFE625EA8775C184BE260)
- [MEASURED] c-C3H2 (cyclopropenylidene): Nixon et al. 2020, AJ 160:205, DOI 10.3847/1538-3881/abb679; ALMA ~251 GHz (2016, Band 6) and ~352 GHz (2017, Band 7); second cyclic molecule on Titan after benzene, first in any planetary atmosphere. [IOP](https://iopscience.iop.org/article/10.3847/1538-3881/abb679); [arXiv 2010.12743](https://arxiv.org/pdf/2010.12743)
- [MEASURED] CH3C3N (methyl cyanoacetylene): Thelen et al. (Cordiner co-author), first spectroscopic detection, column (3.8 to 5.7) × 10^12 cm^-2, heaviest polar molecule spectroscopically detected on Titan at the time. [NTRS 20210013467](https://ntrs.nasa.gov/citations/20210013467)
- [MEASURED] HCN, HC3N, C3H4, CH3CN vertical profiles 2012 to 2015 from ALMA flux-calibration data, Thelen et al. 2019. [arXiv 1809.10873](https://www.arxiv.org/pdf/1809.10873)
- [MEASURED] 14N/15N in CH3CN from ALMA archive calibrator cubes reduced from raw visibilities (Iino et al. 2020); HC3N 14N/15N = 67 ± 14 (Cordiner et al. 2018). [arXiv 2001.01484](https://arxiv.org/pdf/2001.01484)
- ALMA archive: Titan appears both as a science target and as a flux calibrator; calibrator spectral cubes were not prepared as archive products, so users must re-reduce raw visibilities. [arXiv 2001.01484](https://arxiv.org/pdf/2001.01484)
- [MEASURED] Nixon et al. 2025, Nature Astronomy 9:969-981, DOI 10.1038/s41550-025-02537-3: JWST (Nov 2022, Jul 2023) + Keck; MIRI spectroscopic detection of the methyl radical CH3 (primary methane photolysis product, previously only modelled); NIRSpec CO and CO2 emission bands; cloud imaging constrains seasonal convection. [Oxford ORA](https://ora.ox.ac.uk/objects/uuid:bc7b3ce1-1732-42a6-899d-bfc4318f8e44); [NASA](https://science.nasa.gov/asset/webb/chemistry-in-titans-atmosphere/); [IAA-CSIC](https://archive.iaa.csic.es/en/node/18220)
- [MEASURED, reprocessed] Teanby & Nixon EPSC-DPS 2025 reanalysed MIRI data with improved processing and gave formal limits on CH3 abundance profiles. [EPSC-DPS2025-117](https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-117.html)
- [CLAIM/CONTESTED] Azotosome: Stevenson et al. 2015 proposed acrylonitrile membranes in liquid methane. Sandström & Rahm 2020, Science Advances ("Can polarity-inverted membranes self-assemble on Titan?"): quantum-chemistry shows acrylonitrile would crystallize into molecular ice rather than form azotosomes; structure could survive but would not form. [PMC6981084](https://pmc.ncbi.nlm.nih.gov/articles/PMC6981084); [Chalmers](https://www.chalmers.se/en/current/news/k-life-on-titan-cannot-rely-on-cell-membranes-according-to-computational-simulations/)
- [CLAIM] Lab follow-up: acrylonitrile forms a stable cocrystal with ethane and changes little in liquid methane, so azotosomes unlikely in lake fluids (dating of source page inconsistent; verify primary paper). [astrobiology.com](https://astrobiology.com/2018/08/maps); [Science News](https://sciencenews.org/article/azotosome-alien-life-titan-moon-saturn)

### Inferences
- The highest-value cheap reanalysis for Titan is stacking all ALMA flux-calibrator visibilities across Cycles 0 to 10 per band to push detection limits on heavier nitriles, isotopologues, and predicted species; existing papers used only subsets.
- Titan chemistry is photochemical (N2/CH4 driven), so any "biosignature" framing there is weak; the inventory is mainly prebiotic-chemistry context.

### Gaps
- Cassini INMS/CAPS heavy ion results (e.g. Waite et al. 2007 Science; Coates et al. 2007 negative ions up to ~10,000 u/q) were not retrieved in this pass; numbers not included.
- Palmer 2017 C2H3CN abundance (~2.8 ppb above 200 km, per memory) not verified.
- No specific list of ALMA project codes for Titan was retrieved; archive query needed (https://almascience.org/aq/ target "Titan").
- No 2026 ALMA Titan results found in this search budget.

## Q3. Dione and Rhea exospheres, and other outgassing moons

### Takeaway
Rhea and Dione have tenuous, seasonally variable O2-CO2 exospheres produced by radiolysis of surface ice, measured by Cassini INMS and CAPS; these are abiotic baselines rather than biosignature targets.

### Cited Findings
- [MEASURED] Rhea: INMS detected O2 and CO2 in a 101 km flyby (Teolis et al. 2010, Science); CAPS saw pickup ions earlier. [JPL news](https://www.jpl.nasa.gov/news/thin-air-cassini-finds-ethereal-atmosphere-at-rhea/); [ESA](https://sci.esa.int/web/cassini-huygens/-/48069-cassini-finds-ethereal-atmosphere-at-rhea)
- [MEASURED] Dione: tenuous atmosphere first inferred from magnetometer data 2005 and 2010 (Simon et al. 2011); CAPS 2010 data showed O2+ pickup (Tokar et al. 2012); INMS confirmed an O2-CO2 exosphere similar to Rhea's. [Coates 2020 GRL](https://discovery.ucl.ac.uk/10093500/1/Coates_2020GL087543.pdf); [EPSC2012-824](https://meetingorganizer.copernicus.org/EPSC2012/EPSC2012-824.pdf)
- [MEASURED] Teolis & Waite 2016, Icarus, DOI 10.1016/j.icarus.2016.02.031, "Dione and Rhea seasonal exospheres revealed by Cassini CAPS and INMS": three Dione and two Rhea flybys show spatial/temporal variability explained by winter polar adsorption and equinox desorption; a 2011 Rhea pass saw less O2 and no CO2. [record](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_1808110024); [EPSC-DPS2011-1651](https://meetingorganizer.copernicus.org/EPSC-DPS2011/EPSC-DPS2011-1651.pdf)
- [CLAIM] Possible negative pickup ions (likely O-) at Dione from CAPS, suggested as a significant exosphere loss channel (Coates et al. 2020 GRL). [UCL PDF](https://discovery.ucl.ac.uk/10093500/1/Coates_2020GL087543.pdf)

### Inferences
- Rhea/Dione O2:CO2 ratios give an empirical radiolysis-only baseline; Enceladus plume O2 upper limits (< 0.008%, Peter 2024) contrasted with Waite 2017's expected O2/H2 ~0.5 for radiolysis support a non-radiolytic H2 source.

### Gaps
- Exact Rhea and Dione O2 and CO2 surface densities (order 10^10 to 10^11 m^-3 per my memory) not verified here.
- No peer-reviewed plume or outgassing claims for Mimas, Tethys, Iapetus or Hyperion found in this pass (Mimas has an inferred young ocean from libration, but no outgassing detection known to me; not searched).

## Q4. Public datasets, abiotic baselines and mission status (late 2026)

### Takeaway
Cassini INMS data are in the PDS PPI node (L1A dataset CO-S-INMS-3-L1A-U-V1.0; REU spectra DOI 10.17189/1519605). JWST Enceladus data are public in MAST (program 1250). ALMA Titan calibrator data are public but need re-reduction. Dragonfly is on track for a July 2028 launch; ESA's L4 Enceladus orbiter + lander is in study with launch around 2042.

### Cited Findings
**Datasets**
- Cassini INMS Level 1A, all mission mass samples, dataset CO-S-INMS-3-L1A-U-V1.0 at PDS PPI, with software in EXTRAS/SOFTWARE and SIS IO-AR-016. [PPI data directory](https://pds-ppi.igpp.ucla.edu/data/CO-S-INMS-3-L1A-U-V1.0/EXTRAS/SOFTWARE); [VOLSIS](https://pds-ppi.igpp.ucla.edu/data/CO-S-INMS-3-L1A-U-V1.0/DOCUMENT/VOLSIS/VOLSIS.PDF); [COINMS_3XXX volume](https://pds-ppi.igpp.ucla.edu/volume/COINMS_3XXX/AAREADME.HTM); [data.nasa.gov](https://data.nasa.gov/dataset/cassini-s-inms-level-1a-extracted-data-v1-0-4c88e)
- INMS telemetry packets CO-S-INMS-2-PKT-U-V1.0; SIS at PDS Atmospheres node. [INMS SIS](https://pdsatmospheres.nmsu.edu/data_and_services/atmospheres_data/Cassini/logs/INMS_SIS-a.pdf); [catalog](https://catalog.data.gov/dataset/cassini-s-inms-telemetry-packet-data-v1-0)
- INMS REU (Enceladus plume) spectra used by Peter 2024: DOI 10.17189/1519605. [arXiv HTML](https://arxiv.org/html/2301.05259v2)
- Cassini Enceladus habitability summary at PDS Atmospheres. [PDS Atmos PDF](https://atmos.nmsu.edu/data_and_services/atmospheres_data/Cassini/Cassini/1919-3644/99-20170523_Cassini_Habitability_of_Enceladus.pdf)
- JWST Enceladus NIRSpec GTO program 1250 data public at STScI/MAST. [Villanueva 2023 arXiv](https://arxiv.org/abs/2305.18678)
- Affholder 2021 code and simulated data on GitLab. [Springer](https://link.springer.com/article/10.1038/s41550-021-01372-6)
- ALMA Titan data in the ALMA Science Archive, both science and flux-calibrator. [arXiv 2001.01484](https://arxiv.org/pdf/2001.01484)

**Abiotic baselines**
- Serpentinization/hydrothermal H2 from oxidation of Fe0/Fe(II) minerals and organic pyrolysis, yields up to ~2 × 10^20 mol (minerals) and ~3.5 × 10^19 mol (organics), versus 6 × 10^18 to 2 × 10^19 mol needed to sustain current H2 release over 4.56 Gyr. [Waite 2017](https://sseh.uchicago.edu/doc/Waite_et_al_2017.pdf)
- Fischer-Tropsch-type abiotic CH4 from stored H2 with metal catalysts. [Waite 2017](https://sseh.uchicago.edu/doc/Waite_et_al_2017.pdf)
- Abiotic CH4 production insufficient in Affholder 2021 model, but primordial (accreted/clathrate) CH4 not excluded; isotopes needed. [Astrobites](https://astrobites.org/2021/06/15/bayesian-enceladus-plume/)
- Hydrothermal origin suggested for fresh-grain organics. [EurekAlert (Khawaja 2025)](https://www.eurekalert.org/news-releases/1099915)
- Titan: CH3 detection confirms methane photolysis as the root of hydrocarbon chemistry. [Oxford ORA](https://ora.ox.ac.uk/objects/uuid:bc7b3ce1-1732-42a6-899d-bfc4318f8e44)

**Mission status**
- Dragonfly: confirmed April 2024, life-cycle cost $3.35 B, launch period 5 to 25 July 2028 on Falcon Heavy, arrival 2034; rotorcraft structural testing complete by July 2026; assembly at APL. [APL](https://www.jhuapl.edu/news/news-releases/240417-nasa-confirms-apl-led-dragonfly-mission-to-saturn-moon-titan); [Space.com](https://www.space.com/space-exploration/missions/nasas-dragonfly-nuclear-powered-helicopter-clears-key-hurdle-ahead-of-2028-launch-toward-huge-saturn-moon-titan); [orbital-wire](https://orbital-wire.com/agency-program-news/nasa-dragonfly-rotorcraft-assembly-maryland-titan-mission/). Some aggregator sites wrongly say it has launched; ignore them.
- ESA L4 "Moons of the Giant Planets": Enceladus orbiter + battery-powered lander (≥2 weeks surface ops), orbiter scouts south pole; workshop planned end of 2026, instrument call after, adoption ~2034, launch ~2042, arrival early 2050s. [ESA CM25 page](https://www.science.esa.int/web/cm25/l4-to-enceladus); [Astronomy.com Dec 2025](https://www.astronomy.com/science/target-enceladus/); [EGU26-2724](https://meetingorganizer.copernicus.org/EGU26/EGU26-2724.html); [EPSC2026-264](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-264.html)

### Inferences
- The cleanest Enceladus reanalysis: (1) refit E14/E17/E18 CSN plus E21 OSNB jointly with a larger library including instrument-chemistry nuisance terms, reporting mass 28 and 44 degeneracies explicitly; (2) propagate Peter 2024 posteriors into an Affholder-style Bayesian methanogenesis model; (3) test sensitivity to the JWST vapor-source result.
- The cleanest Titan reanalysis: stack ALMA calibrator visibilities for line stacking of predicted nitriles and cyclic species.

### Gaps
- PDS dataset IDs for CDA, UVIS, VIMS, CIRS, RSS and MIMI were not retrieved in this budget (expected PDS3 IDs of the form CO-E/J/S/SW-CDA-..., CO-S-UVIS-..., on PDS Small Bodies/Atmospheres/Rings nodes); need a follow-up lookup.
- Whether Enceladus Orbilander (NASA Decadal Flagship) has any 2026 funding status was not searched.
- Whether ESA's end-2026 L4 workshop happened was not confirmed.
- No Enceladus ALMA or radio detections were searched.
