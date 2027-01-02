# Archived probe data on Jupiter and Saturn moons: plumes, thin atmospheres, oceans, possible life (catalogue for reanalysis targets)

Scope note: 14 web search/fetch calls. Every claim below has an inline source. Many well-known facts I could not re-verify in this pass are listed under Gaps, so the report writer does not state them as sourced. Date of research: 2 January 2027.

## Cassini (2004-2017): what exists, where, and what is still open

### Takeaway
Cassini returned 635 GB of science data, and its Enceladus plume results come mostly from two in-situ instruments: INMS (gas) and CDA (ice grains). Both have had major discoveries from reanalysis years after the mission ended (HCN in INMS data in 2023, phosphate in CDA in 2023, fresh-grain organics from the 2008 E5 flyby in 2025). CDA is the strongest reanalysis target: its per-impact mass spectra are in the PDS (Small Bodies Node dust subnode), but the "higher-order" spectra products are still listed as under development, and the key published analyses use only hundreds of hand-selected spectra.

### Cited Findings
**Mission-level numbers**
- Cassini collected 635 GB of science data and took 453,048 images — [NASA Cassini quick facts](https://science.nasa.gov/mission/cassini/quick-facts); a 2016 NASA tally gave 599 GB, so 635 GB is the end-of-mission figure — [NASA Cassini by the Numbers 2016](https://science.nasa.gov/resource/cassini-by-the-numbers-2016).
- 3,948 science papers had been published by the time of the NASA "By the Numbers" infographic — [NASA Cassini-Huygens by the numbers](https://science.nasa.gov/resource/cassini-huygens-by-the-numbers/).

**CDA (Cosmic Dust Analyzer): archive**
- CDA data sets are archived by the PDS Small Bodies Node (SBN) Dust Subnode at the Planetary Science Institute, Tucson; PDS Atmospheres only links to them — [PDS Atmospheres CDA page](https://pds-atmospheres.nmsu.edu/data_and_services/atmospheres_data/Cassini_PDS3/cda.html).
- Format is PDS3. The CDA software interface spec describes a CDASPECTRA table of time-of-flight (TOF) mass spectrum peaks for individual impact events, and per-impact spectrum files named MS_XXXXXXXX; all CDA products in PDS are space-delimited ASCII tables — [CDA SIS 1.0, COCDA_0051 volume](https://sbnarchive.psi.edu/pds3/cassini/cda/COCDA_0051/DOCUMENT/CDA_SIS_1_0.DOC); [CDA SIS PDF, COCDA_0002](https://sbnarchive.psi.edu/pds3/cassini/cda/COCDA_0002/DOCUMENT/cda_sis_1_0.pdf). (The volume naming implies at least 51 CDA volumes, COCDA_0001 to COCDA_0051 or more; my inference from the paths, not a stated count.)
- The calibrated/resampled CDA data set covers all CDA data except the High Rate Detector (HRD) — [data.gov catalog entry](https://catalog.data.gov/dataset/cassini-cosmic-dust-analyzer-calibrated-resampled-data).
- PDS Atmospheres lists CDA "higher-order products", described as an extensive set of mass spectra, as "under development" — [PDS Atmospheres CDA page](https://pds-atmospheres.nmsu.edu/data_and_services/atmospheres_data/Cassini_PDS3/cda.html).
- The Cassini Final Mission Report (2019) Volume 1 has a CDA section with plume composition and size profiles and example mass spectra (figures, not data) — [Cassini Final Report Vol 1, CDA](https://atmos.nmsu.edu/data_and_services/atmospheres_data/Cassini/Cassini/Cassini_Final_RPT/Cassini%20Final%20Rpt%202019_Vol%201%20-%20CDA.pdf).

**CDA: key findings**
- Postberg et al. 2023 (Nature 618): phosphate-rich subtype = 9 spectra, 2.6 ± 0.9% by number of the Type 3 (salt-rich) population; compared against 336 other Type 3 spectra (mostly NaCl or Na2CO3) with no detectable phosphate ([ΣPO4³⁻] < 5 µM); an earlier salt estimate used co-added spectra from 107 E-ring detections — [Postberg et al. 2023, Nature](https://www.nature.com/articles/s41586-023-05987-9.pdf); [PMC copy](https://pmc.ncbi.nlm.nih.gov/articles/PMC10266972).
- Khawaja et al. 2025 (Nature Astronomy, DOI 10.1038/s41550-025-02655-y) reanalysed CDA data from the 2008 E5 flyby, where grains hit at about 17.7 km/s. At this speed water molecules do not cluster, so organic signals are not hidden. Organics seen in old E-ring grains also appear in fresh grains, which confirms they form in the ocean. New features: esters/alkenes, ethers/ethyl and N- and O-bearing compounds, not seen in lower-speed spectra — [NASA/JPL](https://www.jpl.nasa.gov/news/nasa-cassini-study-finds-organics-fresh-from-ocean-of-enceladus/); [ESA](https://www.esa.int/Science_Exploration/Space_Science/Cassini_proves_complex_chemistry_in_Enceladus_ocean). Lead author: "we don't have a clue about any actual biological relevance yet" — [NASA/JPL](https://www.jpl.nasa.gov/news/nasa-cassini-study-finds-organics-fresh-from-ocean-of-enceladus/). Publication date is inconsistent between ESA (1 Oct 2025) and JPL (18 Nov 2025) listings.
- Khawaja et al. 2019 (N- and O-bearing organics in E-ring grains) PDF is hosted by FU Berlin — [Khawaja 2019 PDF](https://www.geo.fu-berlin.de/en/geol/fachrichtungen/planet/projects/habitat_oasis/_layout/khawaja_19.pdf) (contents not re-read in this pass).
- Postberg 2018 (complex macromolecular organics) PDF hosted by FU Berlin — [postberg_18b.pdf](https://www.geo.fu-berlin.de/en/geol/fachrichtungen/planet/projects/habitat_oasis/_layout/postberg_18b.pdf) (contents not re-read).

**INMS (Ion and Neutral Mass Spectrometer)**
- Peter, Nordheim & Hand (Nature Astronomy, 14 Dec 2023, DOI 10.1038/s41550-023-02160-0) reanalysed low-velocity INMS spectra (average of E14, E17, E18 flybys) with a statistical model-selection framework. Once the CO signal at mass 28 is properly accounted for, HCN is required at mass 27. Also reported C2H2, C3H6, C2H6, and suggested H2 and O2 as strong reductant and oxidant (redox energy source) — [arXiv 2301.05259](https://arxiv.org/abs/2301.05259); [Nature Astronomy](https://link.springer.com/article/10.1038/s41550-023-02160-0); [NASA](https://www.nasa.gov/solar-system/nasa-study-finds-life-sparking-energy-source-and-molecule-at-enceladus/).
- This is a worked example of a non-instrument-team reanalysis (Harvard/JPL authors) producing a new detection from public INMS data — [arXiv 2301.05259](https://arxiv.org/abs/2301.05259).

**CAPS (plasma spectrometer)**
- Jones et al. 2009 (GRL): CAPS found that a major plume component is previously undetected charged nanometre-scale grains, with fine jet structure — [Jones et al. 2009 PDF (UCL)](https://discovery.ucl.ac.uk/id/eprint/168704/1/2009GL038284.pdf).
- Tokar et al. 2009: cold water-group ionosphere in the plume; also negative ions and heavy positive water-cluster ions — [Tokar et al. 2009 PDF (UCL)](https://discovery.ucl.ac.uk/id/eprint/87434/1/2009GL038923.pdf).
- Coates et al. 2010 (Icarus): negative ions seen as peaks at multiples of OH⁻, up to ~500 eV/q — [EPSC 2013 abstract summarising](https://meetingorganizer.copernicus.org/EPSC2013/EPSC2013-163.pdf).
- I found no published full reanalysis of the CAPS nanograin or negative-ion data with modern methods (search found only 2012-2013 conference abstracts) — [EPSC2013-928](https://meetingorganizer.copernicus.org/EPSC2013/EPSC2013-928.pdf); [EGU2012](https://meetingorganizer.copernicus.org/EGU2012/EGU2012-12897.pdf).

### Inferences
- CDA is the best single target: published phosphate work used about 345 Type 3 spectra, and the 2025 organics work used a subset from one flyby (E5). A machine-learning clustering of every archived MS_ spectrum by impact speed, flyby, and grain type could find rare subtypes the same way the 9 phosphate spectra were found by hand. This is my inference from the small sample sizes above.
- INMS: the 2023 HCN result came from model selection on averaged spectra; Bayesian or ML spectral unmixing on individual-flyby spectra (not averages) is an obvious next step. Inference.
- CAPS negative ions and nanograins appear under-analysed since about 2013. Inference from the search results, not a confirmed literature gap.

### Gaps
- Exact total number of CDA mass spectra in PDS and total CDA archive volume (GB): not found. Check the SBN dust subnode index.
- Whether CDA Chemical Analyzer raw waveforms (vs. peak tables) are public: the PDS page says higher-order spectra are "under development". Not confirmed whether the Heidelberg/Stuttgart team holds unreleased spectra.
- Not re-verified in this pass (well-known, but no source fetched): Dougherty et al. 2006 MAG discovery of Enceladus atmosphere; Waite et al. 2017 INMS H2 detection (Science); Postberg et al. 2009/2011 salty grains (Nature); Postberg et al. 2018 organics details; UVIS stellar occultations (Hansen 2006, 2020); CIRS south polar heat flow (Howett 2011); RSS gravity (Iess 2014); ISS plume variability with orbital phase (Hedman 2013); RPWS dust impacts. The report writer should source these before stating numbers.
- INMS, UVIS, VIMS, CIRS, RSS, RPWS, MAG archive volumes and node assignments not fetched (INMS and CAPS, MAG, RPWS are at PDS PPI; UVIS, CIRS at Atmospheres; ISS, VIMS at Imaging/Rings per general PDS practice; unverified here).
- Known calibration problems (for example, INMS ram-pressure and wall effects at high flyby speed): not researched.

## Galileo (1995-2003): Europa plume signatures found in old data

### Takeaway
Two independent magnetometer reanalyses, two decades after the flybys, found plume signatures on Europa: E12 (Jia et al. 2018) and E26 (Arnold et al. 2019), and Galileo Energetic Particle Detector (EPD) proton depletions support both. These were done by outside teams or by the original PI long after the fact, which shows Galileo fields-and-particles data still hold findings.

### Cited Findings
- Jia, Kivelson, Khurana & Kurth 2018, Nature Astronomy 2, 459-464 (DOI 10.1038/s41550-018-0450-z): on E12 (Galileo's closest Europa pass) the magnetometer saw a ~1,000 km-scale field rotation and a drop of more than 200 nT in field magnitude; plasma wave (PWS) data also fit. 3D multi-fluid MHD simulations with a Hubble-sized plume reproduce the signatures. Plume near Europa's thermal anomaly region — [Nature Astronomy](https://www.nature.com/articles/s41550-018-0450-z); [ADS](https://ui.adsabs.harvard.edu/abs/2018NatAs...2..459J); [JPL news](https://www.jpl.nasa.gov/news/old-data-reveal-new-evidence-of-europa-plumes).
- Sources disagree on E12 altitude: ~400 km in the abstract vs ~200 km in supplementary material and JPL release — [Nature Astronomy](https://www.nature.com/articles/s41550-018-0450-z); [Supplementary PDF](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41550-018-0450-z/MediaObjects/41550_2018_450_MOESM1_ESM.pdf).
- Arnold, Liuzzo & Simon 2019, GRL: E26 flyby (3 January 2000) magnetometer data are consistent with a water vapour plume on the trailing hemisphere near Butterdon Linea; exosphere interaction alone cannot explain the field; authors suggest plume activity was persistent in the Galileo era — [Arnold et al. 2019 PDF](https://lukeliuzzo.github.io/files/Arnold_etal_2019.pdf); [Georgia Tech news](https://cos.gatech.edu/news/evidence-contact-europa-plume-uncovered-old-spacecraft-data).
- Huybrighs et al. (EPSC 2020): Galileo EPD 80-220 keV proton depletions on E12 and E26 are consistent with plumes at the Jia 2018 and Arnold 2019 locations, but part of the E26 signal is attributed to atmospheric charge exchange — [EPSC 2020 abstract](https://ui.adsabs.harvard.edu/abs/2020EPSC...14..266H); [Leiden thesis item](https://scholarlypublications.universiteitleiden.nl/access/item%3A3141961/view).

### Inferences
- The method that worked (simulation-based forward modelling of MAG + PWS + EPD on single flybys) has been applied to E12 and E26. Other close Europa flybys and the Ganymede and Callisto flybys are candidates for the same systematic, or ML anomaly-detection, treatment. Inference.

### Gaps
- Galileo data volumes, node locations (PPI for MAG/PLS/EPD/PWS/DDS; Imaging for SSI/NIMS; Atmospheres for UVS/PPR) and PDS3 vs PDS4 status: not fetched in this pass.
- Galileo's high-gain antenna failure limited total data return (well known; not sourced here).
- Galileo Dust Detector (DDS), NIMS, UVS Europa results: not researched.
- Whether Huybrighs E26 work is published in a peer-reviewed journal: not checked.

## Juno (2016 onward): moon flybys and 2026 status

### Takeaway
Juno's 2021-2024 moon flybys produced the first microwave measurement of Europa's ice shell (29 ± 10 km conductive layer) and an in-situ measurement of Europa's O2 production (~12 kg/s). Status in 2026 is uncertain in the sources: the extended mission formally ended 30 September 2025, the FY2026 budget request zeroed it, CNES lists the mission as completed and the probe destroyed, while an SwRI release for an October 2026 event speaks of Juno in the present tense. No official NASA end-of-mission statement was found.

### Cited Findings
- Europa flyby 29 September 2022, closest approach 352 km. Szalay et al. 2024 (Nature Astronomy) used JADE ion measurements of picked-up H and O ions to estimate O2 production of about 12 kg/s (earlier estimates ranged from a few kg/s to more than 1,000 kg/s) — [NASA/JPL](https://www.jpl.nasa.gov/news/nasas-juno-mission-measures-oxygen-production-at-europa/); [paper PDF (Bern)](https://boris.unibe.ch/197146/1/s41550-024-02206-x.pdf); [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11111413/). Scientific American reports an upper bound of 18 kg/s — [Scientific American](https://www.scientificamerican.com/article/europa-jupiters-ocean-moon-may-lack-oxygen-for-life/).
- MWR (Microwave Radiometer) Europa result, Nature Astronomy, 17 December 2025 (DOI 10.1038/s41550-025-02718-0): conductive ice shell 29 ± 10 km thick in the observed region for pure water ice; a salinity of 15 mg/kg would reduce this by ~5 km; a convective layer would add total thickness. Near-surface cracks, pores and voids a few inches across extend to hundreds of feet depth and are unlikely to be a major oxidant pathway to the ocean. Prior estimates ranged ~3 to ~45 km — [PMC copy of paper](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12827049/); [JPL news](https://www.jpl.nasa.gov/news/nasas-juno-measures-thickness-of-europas-ice-shell); [SwRI](https://www.swri.org/newsroom/press-releases/nasa-s-juno-spacecraft-measures-thickness-of-europa-s-ice-shell).
- Ganymede ice shell averages about 100 km per an SwRI release; Io close flybys show eruptions fed by local magma seas, not a global magma ocean — [EurekAlert/SwRI 2026](https://www.eurekalert.org/news-releases/1149431); Juno flew within about 900 miles of Io twice — [Scientific American, Aug 2025](https://www.scientificamerican.com/article/how-nasas-juno-probe-changed-everything-we-know-about-jupiter/).
- Juno expected 76 orbits by 15 September 2025; extended mission to end September 2025, with a possible extension to 2028 not confirmed at that time — [Scientific American, Aug 2025](https://www.scientificamerican.com/article/how-nasas-juno-probe-changed-everything-we-know-about-jupiter/).
- Extended mission expired 30 September 2025 during a government shutdown; NASA could not confirm whether Juno was operating — [Space.com](https://www.space.com/space-exploration/missions/nasas-juno-probe-orbiting-jupiter-may-have-come-to-an-end-but-no-one-can-confirm). FY2026 request zeroed funding — [Planetary Society spending tracker](https://www.planetary.org/mission-spending/juno-spending).
- CNES project page (updated 10 April 2026) lists the mission as completed and says it ended with the probe's destruction in Jupiter's atmosphere — [CNES Juno](https://cnes.fr/index%2ephp/en/projects/juno). Contradicted in tone by an SwRI release for an October 2026 news conference that says "Juno is now passing through the region very close to Jupiter" — [EurekAlert](https://www.eurekalert.org/news-releases/1149431). A June 2026 commentary piece says NASA cancelled the deliberate plunge — [19FortyFive](https://www.19fortyfive.com/2026/06/nasa-built-the-juno-spacecraft-to-die-the-same-way-as-galileo-and-cassini-deliberately-flown-into-jupiter-to-protect-a-possible-ocean-on-the-moon-europa-but-over-years-in-orbit-the-gravity/) (unverified).

### Inferences
- Juno's Europa, Ganymede and Io flyby data sets are small (single passes) and recent, so most published analysis is by instrument teams. JADE, Waves, MAG and UVS data from the Europa pass are natural targets for a plume-search reanalysis like the Galileo E12/E26 work. Inference; no source found saying a plume search on Juno's Europa pass was done or not done.

### Gaps
- Juno PDS archive locations and volumes (JADE, MAG, Waves at PPI; JIRAM, JunoCam at Imaging/Atmospheres; MWR at Atmospheres): not fetched.
- Whether the September 2022 Europa flyby showed any plume signature: not found.
- Definitive Juno end date: not found in any official NASA source.

## Voyager, Pioneer, New Horizons, Ulysses

### Takeaway
No sources were fetched for these missions in this pass. See Gaps.

### Cited Findings
- None collected in this pass.

### Inferences
- These are low priority for plume/ocean reanalysis compared with Cassini CDA/INMS and Galileo/Juno fields-and-particles data, because their moon encounters were distant or brief. Inference from general mission knowledge, not sourced.

### Gaps
- Voyager 1/2 (1979, 1980-81) and Pioneer 10/11 archive content for moons, New Horizons 2007 Jupiter flyby data (Io plumes imaged), Ulysses Jupiter dust stream data (DUST instrument): not researched; need sources.

## Early JUICE and Europa Clipper data

### Takeaway
Very little flight science data from either mission is public yet. Clipper SUDA ground-calibration data were released to PDS (SBN) in February 2026 in PDS4; no SUDA or MASPEX cruise flight data release was found. JUICE science-instrument cruise data are planned for public PSA release in mid-2029; only monitoring-camera images and spacecraft housekeeping from the August 2024 lunar-Earth flyby are public now.

### Cited Findings
- Europa Clipper gravity assists: Mars 1 March 2025, Earth 1 December 2026 — [EGU25-7629](https://meetingorganizer.copernicus.org/EGU25/EGU25-7629.html).
- SUDA ground calibration bundle (PDS4) released at PDS SBN, dated 5 February 2026, with calibrated, partially processed, and raw housekeeping collections plus documents; SIP manifest dated 24 February 2026 — [PDS release clipper.sud_ground_cal-20260205](https://pds.nasa.gov/data/pds4/releases/sbn/clipper.sud_ground_cal-20260205/); [SIP manifest](https://pds.nasa.gov/data/pds4/documents/manifests/2026/clipper.sud_ground_cal_v1.0_20260224_sip_v1.0.xml).
- SBN peer-reviewed SUDA pre-launch sample data (L0 raw, L1a/L1b partially processed) — [SBN SUDA pre-launch review](https://sbnreviews.psi.edu/reviews/active-reviews/europa-clipper-suda-pre-launch-review).
- No MASPEX cruise data release found; only instrument papers — [Space Science Reviews, MASPEX/SUDA papers](https://link.springer.com/article/10.1007/s11214-025-01134-0).
- JUICE: all data from launch (14 April 2023) to end of operations will go to ESA PSA in PDS4, one bundle per instrument; public release of cruise-phase science instrument data (raw and calibrated) planned for mid-2029 — [EPSC-DPS 2025 abstract](https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-1822.html).
- JUICE monitoring camera images public in PSA since the August 2024 lunar-Earth flyby; spacecraft housekeeping from that flyby is in the PSA FTP — [PSA lunar-Earth flyby directory](https://archives.esac.esa.int/psa/ftp/Juice/juice/miscellaneous/spacecraft_housekeeping/planetary_flybys/lunar_earth_flyby); flyby passed ~750 km from the Moon and ~6,840 km from Earth — [ESA JUICE](https://www.cosmos.esa.int/web/juice/juice-spacecraft-makes-world-first-double-moon-earth-flyby).

### Inferences
- SUDA ground-calibration spectra (PDS4) are directly useful now: they are the lab training set that links grain composition to impact mass spectra, and could be used to train a classifier then applied to the archived Cassini CDA spectra (both are impact-ionisation TOF instruments from the same heritage). This is my inference; cross-instrument transfer would need careful handling of resolution and impact-speed differences.

### Gaps
- Clipper Mars flyby (March 2025) science data releases: none found.
- JUICE Venus flyby (2025) data status: not researched.

## Which data contain unexplained signals or candidate plume crossings, and which were analysed only by the instrument team

### Takeaway
Confirmed candidate plume crossings in archived data: Galileo E12 and E26 at Europa (MAG, PWS, EPD). The strongest recent examples of outside-team reanalysis yielding new results are INMS HCN (Peter et al. 2023) and Galileo E12/E26 (Jia 2018 with original PI; Arnold 2019 outside team). CDA results remain dominated by the Postberg/Khawaja group (Heidelberg/FU Berlin), so CDA spectra are the clearest example of data analysed mainly by one team.

### Cited Findings
- E12 and E26 plume candidates — [Jia et al. 2018](https://www.nature.com/articles/s41550-018-0450-z); [Arnold et al. 2019](https://lukeliuzzo.github.io/files/Arnold_etal_2019.pdf); [Huybrighs EPSC 2020](https://ui.adsabs.harvard.edu/abs/2020EPSC...14..266H).
- Outside-team INMS reanalysis (HCN, redox species) — [Peter et al. 2023](https://arxiv.org/abs/2301.05259).
- CDA organics and phosphate papers all led by the FU Berlin/Heidelberg group — [Postberg 2023](https://www.nature.com/articles/s41586-023-05987-9.pdf); [Khawaja 2025 via JPL](https://www.jpl.nasa.gov/news/nasa-cassini-study-finds-organics-fresh-from-ocean-of-enceladus/); [FU Berlin habitat_oasis project files](https://www.geo.fu-berlin.de/en/geol/fachrichtungen/planet/projects/habitat_oasis/_layout/khawaja_19.pdf).
- CDA higher-order mass-spectra products still "under development" in PDS listing — [PDS Atmospheres CDA](https://pds-atmospheres.nmsu.edu/data_and_services/atmospheres_data/Cassini_PDS3/cda.html).

### Inferences
- Ranked reanalysis targets (my judgement):
  1. Cassini CDA per-impact spectra: unsupervised clustering across all flybys and E-ring passes; search for rare subtypes (like the 9 phosphate spectra); use high-speed (~17.7 km/s) E5-type spectra where organics are not masked by water clusters.
  2. Cassini INMS low-velocity flyby spectra (E14, E17, E18 and others): per-flyby Bayesian unmixing, building on Peter 2023.
  3. Galileo MAG/PWS/EPD on all close Europa flybys, not just E12 and E26: systematic plume search with MHD forward models or ML anomaly detection.
  4. Juno 2022 Europa pass (JADE, MAG, Waves, UVS): plume search, not found published.
  5. Cassini CAPS negative ions and nanograins: little work since ~2013.
- Cross-training with Clipper SUDA ground-calibration data (PDS4, Feb 2026) may give a lab-anchored classifier for CDA. Inference.

### Gaps
- No systematic list found of "unexplained" Cassini E-flyby ion or dust anomalies; would need INMS/CAPS/RPWS team papers.
- No source found for which data sets have never been analysed outside instrument teams (only inferred from author lists).

## Data formats and access (PDS3 vs PDS4, nodes, PSA, calibration issues)

### Takeaway
Cassini CDA is PDS3 ASCII tables at SBN (PSI dust subnode). New missions (Clipper, JUICE) use PDS4 (Clipper at PDS SBN for SUDA; JUICE at ESA PSA following PDS4 cross-mission rules). Juno and Galileo node details were not verified in this pass.

### Cited Findings
- CDA: PDS3, space-delimited ASCII tables, SBN Dust Subnode at PSI — [CDA SIS](https://sbnarchive.psi.edu/pds3/cassini/cda/COCDA_0051/DOCUMENT/CDA_SIS_1_0.DOC); [PDS Atmospheres CDA](https://pds-atmospheres.nmsu.edu/data_and_services/atmospheres_data/Cassini_PDS3/cda.html).
- Clipper SUDA: PDS4 bundle at PDS SBN — [PDS release](https://pds.nasa.gov/data/pds4/releases/sbn/clipper.sud_ground_cal-20260205/).
- JUICE: ESA PSA, PDS4, one bundle per instrument — [EPSC-DPS 2025](https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-1822.html).
- Cassini geometry via SPICE at PDS NAIF node; Master Schedule lists all instruments' observations in time order — [PDS Atmospheres CDA page](https://pds-atmospheres.nmsu.edu/data_and_services/atmospheres_data/Cassini_PDS3/cda.html).
- IPDA shares dust and plasma data resources across agencies — [PDS Atmospheres IPDA dust and plasma](https://atmos.nmsu.edu/data_and_services/atmospheres_data/IPDA/dust_and_plasma.html).

### Inferences
- PDS3 ASCII tables for CDA are easy to parse at scale (no binary decoding), which lowers the barrier for an ML pipeline. Inference.

### Gaps
- PDS4 migration status of Cassini and Galileo holdings: not checked.
- Known calibration problems for each instrument: not researched.
