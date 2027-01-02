# Hyperspectral and imaging-spectroscopy datasets of the Jupiter and Saturn moons (status as of Jan 2027)

Note on style: no em dashes used; citations are inline links in brackets. Items I could not source in this pass are in the Gaps sections, not in Cited Findings.

## 1. Spacecraft imaging spectrometers (Galileo NIMS, Cassini VIMS, Cassini UVIS, Juno JIRAM, others)

### Takeaway
Cassini VIMS (352 channels, 0.35 to 5.1 µm, 2004 to 2017) is the largest and least-mined moon hyperspectral archive, and it includes hundreds of Enceladus plume cubes at high phase; Galileo NIMS is smaller, coarser (about 25 nm sampling) and has detector-wavelength calibration problems that make it a good target for careful reprocessing. Juno JIRAM has close-flyby Ganymede and Io data (2021 to 2024) with only a few papers each, and its Europa data are mostly from distant serendipitous looks.

### Cited Findings

**Cassini VIMS**
- 352 spectral channels over 0.35 to 5.1 µm, visible and IR channels co-aligned with shared electronics ([arXiv 0902.3591](https://arxiv.org/pdf/0902.3591); [PDS Atmospheres node VIMS page](https://pds-atmospheres.nmsu.edu/data_and_services/atmospheres_data/Cassini/inst-vims.html)).
- Visible channel 96 bands, IR channel 256 bands, small overlap near 1 µm ([arXiv 1907.06980](https://arxiv.org/pdf/1907.06980)). Band-edge values differ between sources (visible top 1.0 to 1.07 µm; IR bottom 0.85 to 0.9 µm; one NASA report gives 5.2 µm top) ([NTRS 20050167034](https://ntrs.nasa.gov/citations/20050167034)).
- Nominal pixel 0.5 mrad in up to 64 x 64 spatial arrays ([arXiv 2606.10690, VIMS Jupiter processing workflow](https://arxiv.org/pdf/2606.10690)); PDS Atmospheres lists a 0.17 mrad IFOV in high-resolution mode, summed 3 x 3 for the effective 0.5 mrad ([PDS Atmospheres](https://pds-atmospheres.nmsu.edu/data_and_services/atmospheres_data/Cassini/inst-vims.html)).
- Archive: raw cubes held at PDS Imaging node as PDS3 "QUBE" volumes; one raw volume set spans spacecraft times 2004-183 to 2013-243 ([PDS Imaging VIMS volumes](https://pds-imaging.jpl.nasa.gov/volumes/vims.html); [VIMS SIS](https://pds-imaging.jpl.nasa.gov/documentation/Cassini_VIMS_SIS.pdf); [data.gov catalogue entry](https://catalog-beta.data.gov/dataset/cassini-orbiter-earth-venus-jupiter-saturn-vims-2-qube-v1-0-d964b)).
- Enceladus plume: Denny et al. 2024 used 249 VIMS cubes across orbital phases to constrain time variation of the water-vapour plume from near-IR spectra ([arXiv 2405.07428](https://arxiv.org/pdf/2405.07428)). Earlier plume studies (Hedman et al.) used subsets of high-phase sequences, discarding cubes that did not frame the plume ([arXiv 2405.07428](https://arxiv.org/pdf/2405.07428)).
- A 2026 preprint finds features in the visible spectra of the Enceladus particle plume and E ring that may be evidence of organic material or missing sub-micron particles ([arXiv 2607.15940](https://arxiv.org/pdf/2607.15940)). A 2025 paper reports "peculiar rainbows" (luminous bands) in the E ring near Enceladus in VIMS data ([arXiv 2502.18028](https://arxiv.org/pdf/2502.18028)). Both indicate the plume/E-ring VIMS set is still yielding new results.
- VIMS Jupiter cubes (2000 to 2001 flyby) only got a published processing workflow in 2026 ([arXiv 2606.10690](https://arxiv.org/pdf/2606.10690)), a sign of how under-used parts of the archive remain.

**Cassini UVIS (plume stellar and solar occultations)**
- Hansen et al. 2020, "The composition and structure of Enceladus' plume from the complete set of Cassini UVIS occultation observations" (Icarus, published 1 Jul 2020) ([CU Boulder listing](https://experts.colorado.edu/display/pubid_279096)).
- Line-of-sight H2O column about 1.0 +/- 0.1 x 10^16 cm^-2 in a 2010 solar occultation ([EPSC 2010 abstract](https://meetingorganizer.copernicus.org/EPSC2010/EPSC2010-801.pdf)); 0.90 +/- 0.23 x 10^16 cm^-2 in another analysis ([ANU](https://researchportalplus.anu.edu.au/en/publications/the-composition-and-structure-of-the-enceladus-plume/)).
- Collimated jets with Mach 5 to 8, vertical gas speeds above 1000 m/s; H2O flux standard deviation 30 kg/s (15%) across three occultations ([Hansen 2011 via CORE](https://core.ac.uk/download/236309078.pdf)); jet density about twice the surrounding broad plume ([JPL PIA10354](https://www.jpl.nasa.gov/images/pia10354-stellar-data-on-plume/)).
- Portyankina et al. 2020 DSMC modelling of all UVIS occultations found 37 jets repeatedly present in best fits and vapour speeds of 800 m/s to 1.8 km/s ([astrobiology.com summary](https://astrobiology.com/2020/04/06/modeling-the-complete-set-of-cassinis-uvis-occultation-observations-of-enceladus-plume/)).

**Galileo NIMS**
- Nominal mode: 0.025 µm sampling above 1 µm and 0.0125 µm below, 204 spectral elements, 0.5 mrad pixels ([PDS NIMS mosaic volinfo](https://pds.nasa.gov/data/go-j-nims-4-mosaic-v1.0/go_1116/document/volinfo.txt)).
- Archive: PDS volume GO-J-NIMS-4-MOSAIC-V1.0, calibrated to radiance or I/F "using the best calibration available at processing time" ([PDS volinfo](https://pds.nasa.gov/data/go-j-nims-4-mosaic-v1.0/go_1116/document/volinfo.txt)); USGS Astrogeology also hosts a registered, reprojected Europa NIMS hyperspectral map archive with original radiance in ISIS CUB files ([USGS](https://astrogeology.usgs.gov/search/map/europa-galileo-nims-hyperspectral-map-products-registered-archive)).
- Calibration problem: some published NIMS spectra with strong ice lacked the expected 1.04 µm ice band, traced to unexpected shifts in each detector's wavelength coverage, requiring extra calibration ([arXiv 1303.0894, Brown and Hand 2013](https://arxiv.org/pdf/1303.0894)). Hansen and McCord were reprocessing the 0.7 to 5.3 µm dataset as of 2011 ([EPSC-DPS 2011](https://meetingorganizer.copernicus.org/EPSC-DPS2011/EPSC-DPS2011-589.pdf)).
- Science: McCord et al. 1999 argued for hydrated Mg/Na sulfates and Na carbonate on Europa ([USGS pubs](https://pubs.usgs.gov/publication/70021603)); higher-resolution ground spectra later argued the sulfate identification was wrong in places ([Keck Observatory](https://keckobservatory.org/?p=3780)). NIMS made the first detection of H2O2 on Europa ([arXiv 2408.14639](https://arxiv.org/html/2408.14639v1)).

**Juno JIRAM (2 to 5 µm imaging spectrometer plus L/M imager)**
- Ganymede, June 2021 flyby: hydrated NaCl, ammonium chloride, sodium bicarbonate and possibly aliphatic aldehydes, at pixel scales under 1 km; interpreted as extruded subsurface brine (Tosi, Mura et al. 2024, Nature Astronomy) ([ULiège PDF](https://orbi.uliege.be/bitstream/2268/338794/1/s41550-023-02107-5.pdf); [NASA](https://www.nasa.gov/missions/juno/salts-and-organics-observed-on-ganymedes-surface-by-nasas-juno/)). Earlier JIRAM work found hydrated salts, trapped H2, CO2 and acids on Ganymede (Mura et al. 2020) ([PSJ](https://doi.org/10.3847/psj/ac596d)).
- Europa: the main JIRAM Europa paper is Filacchione et al. 2019 (Icarus 328), four serendipitous observations during orbits 2, 8, 9 and 11 (2016 to 2018); peak thermal emission at 3.64 µm implying 132 K max diurnal temperature ([Caltech record](https://authors.library.caltech.edu/records/7dadv-sgj21)); Mishra et al. 2021 applied Bayesian spectral selection to amorphous vs crystalline ice ([IPAC](https://www.ipac.caltech.edu/publication/2021Icar..35714215M)). Juno viewed Europa closely in Sept 2022 ([NASA](https://www.nasa.gov/missions/juno/salts-and-organics-observed-on-ganymedes-surface-by-nasas-juno/)), but I found no published JIRAM analysis of that pass.
- Io: JIRAM imaged Chors Patera lava lake on 15 Oct 2023; close flybys Dec 2023 and Feb 2024; south-polar hot spots on 27 Dec 2024 with one site saturating the sensor ([NASA](https://www.nasa.gov/missions/juno/nasas-juno-gets-a-close-up-look-at-lava-lakes-on-jupiters-moon-io/); [JPL PIA26594](https://www.jpl.nasa.gov/images/pia26594-junos-jiram-captures-hots-spots-on-io)); a JIRAM catalogue lists 242 hot spots, 23 new ([NASA](https://www.nasa.gov/?p=427736)).

### Inferences
- Best "under-mined, plume-geometry" target: VIMS high-phase Enceladus cubes (at least 249 usable) plus the Saturn-system E-ring cubes; visible-range organic hints (2026 preprint) have not been tested across the full set.
- NIMS Europa cubes are a good target for a detector-by-detector wavelength recalibration followed by machine-learning unmixing, because published interpretations (sulfate vs chloride) have shifted as calibration improved.
- JIRAM's Sept 2022 Europa and 2023 to 2024 Io close-flyby spectra appear to have few or no full spectral papers yet; a check of PDS Atmospheres node JNO-J-JIRAM volumes is needed.

### Gaps
- Total number of VIMS cubes (all targets), and counts for Titan and Enceladus specifically: not found in this pass.
- Hansen 2020 UVIS numerical results (column densities, species limits such as CH4, CO2, NH3, organics): paper not retrieved.
- JIRAM spectral sampling (about 9 nm per band is my recollection, unverified), spatial scale at Europa 2022 flyby, and PDS release status for 2023 to 2024 Io data: not confirmed.
- Not researched in this pass (no sources gathered): Juno UVS Europa/Ganymede/Io data, New Horizons Ralph/LEISA 2007 Jupiter flyby (1.25 to 2.5 µm), Voyager IRIS, Cassini CIRS for Enceladus south-polar heat. Report writer should treat these as uncatalogued.

## 2. Space telescopes (JWST, Hubble, others)

### Takeaway
JWST NIRSpec IFU has, since late 2022, produced the strongest remote-sensing plume and surface-chemistry results (Enceladus plume and torus, Europa CO2 in Tara Regio, Ganymede and Callisto CO2 atmospheres and salts, Io volcanic SO, Titan CH3); these data are public in MAST after the proprietary period. Hubble STIS provides the longest Europa plume/exosphere baseline (1999 to 2020), where a 2026 reanalysis finds a persistent hydrogen exosphere but no localised water vapour.

### Cited Findings

**JWST**
- Enceladus (GTO 1250, NIRSpec IFU, 9 Nov 2022, trailing hemisphere): water plume extending to about 10,000 km (about 40 Enceladus radii), rotational temperature 25 +/- 3 K, embedded in torus emission; torus column 4.5 x 10^17 m^-2; searches for CO2, CO, CH4, C2H6, CH3OH found none (Villanueva et al. 2023, Nature Astronomy, doi 10.1038/s41550-023-02009-6) ([arXiv 2305.18678](https://arxiv.org/abs/2305.18678); [Nature](https://www.nature.com/articles/s41550-023-02009-6); [NASA](https://www.nasa.gov/solar-system/webb-maps-surprisingly-large-plume-jetting-from-saturns-moon-enceladus)).
- Europa (NIRSpec IFU): CO2 concentrated in Tara Regio, a roughly 1,800 km disrupted chaos region; interpreted as likely ocean-derived and recently deposited (Trumbo and Brown 2023 and Villanueva et al. 2023, both Science, 21 Sep 2023) ([arXiv 2309.11684](https://arxiv.org/abs/2309.11684v1); [NASA](https://science.nasa.gov/missions/webb/nasas-webb-finds-carbon-source-on-surface-of-jupiters-moon-europa)). No plume detected in the same observations ([NASA](https://www.nasa.gov/solar-system/nasas-webb-finds-carbon-source-on-surface-of-jupiters-moon-europa/)). A 2025 JWST paper reports spectral tracers of recent surface modification on Europa ([arXiv 2504.05283](https://arxiv.org/pdf/2504.05283)); Europa's H2O2 correlates with CO2 and is insensitive to temperature ([arXiv 2408.14639](https://arxiv.org/html/2408.14639v1)).
- Ganymede (NIRSpec + MIRI, Aug 2022, both hemispheres): sulfate salts and sulfuric acid hydrates in dark terrain, CO2 mapped mainly at the polar caps, weaker 3.4 to 4.57 µm features attributed to SO2, CO2 and organics (Bockelée-Morvan et al. 2024, A&A) ([A&A](https://www.aanda.org/articles/aa/full_html/2024/01/aa47326-23/aa47326-23.html)). First CO2 detection in Ganymede's exosphere, strongest over the north polar leading hemisphere at about 1 pbar surface-equivalent pressure ([A&A 2024 letter](https://www.aanda.org/articles/aa/full_html/2024/10/aa51599-24/aa51599-24.html)).
- Callisto (NIRSpec G395H): solid and gaseous CO2, possible CO and OCS absorptions; CO2 gas maxima do not coincide with subsolar point, suggesting some crustal outgassing ([arXiv 2401.17236](https://arxiv.org/pdf/2401.17236)).
- Io (ERS 1373, NIRSpec/NIRCam, Nov 2022, in eclipse): energetic eruption at Kanehekili Fluctus, SO emission at 1.707 µm above the volcano (first time over an active volcano), Loki Patera brightening; by Aug 2023 Kanehekili flows covered over 4x the 2022 area (de Pater et al. 2023, JGR Planets) ([TU Delft PDF](https://research.tudelft.nl/files/157356316/JGR_Planets_2023_Pater.pdf); [Eos](https://eos.org/research-spotlights/webb-telescope-spies-ios-volcanic-activity-and-sulfurous-atmosphere)).
- Titan (NIRCam, NIRSpec, MIRI, 2022 to 2023 with Keck II): mid-northern tropospheric clouds rising over a Titan day; first detection of CH3 radical; CO profiled to about 800 km (Nixon et al. 2025, Nature Astronomy) ([arXiv 2505.10655](https://arxiv.org/html/2505.10655v1); [ESA](https://esa.int/Science_Exploration/Space_Science/Webb/Titan_forecast_partly_cloudy_with_a_chance_of_methane_showers); [IAA](https://archive.iaa.csic.es/en/node/18220)). A follow-up reports an unidentified 5.11 µm surface absorption in NIRSpec and MIRI ([arXiv 2606.13350](https://arxiv.org/html/2606.13350)).
- PSG (NASA Planetary Spectrum Generator) hosts Europa modelling apps used by the Villanueva team ([PSG Europa](https://psg.gsfc.nasa.gov/apps/Europa.pdf)).

**Hubble**
- Roth et al. 2014 (STIS): FUV H Lyman-alpha and O emission above Europa's south-polar limb in Dec 2012 (400 to 600 R residual Lyman-alpha region), none in 1999 or Nov 2012 ([Sparks 2016 ApJ summary via NTRS](https://ntrs.nasa.gov/api/citations/20230001216/downloads/Sparks_2016_ApJ_829_121.pdf); [ESA Hubble paper](https://esahubble.Org/static/archives/releases/science_papers/heic1322a.pdf)).
- Sparks et al. 2016 (STIS time-tag FUV imaging, 10 transits of Europa across Jupiter over about 1 year): 3 of 10 showed possible plume absorption, 2 statistically significant at latitudes similar to Roth ([arXiv 1609.08215](https://arxiv.org/pdf/1609.08215)).
- 2026 reanalysis of STIS Lyman-alpha 1999 and 2012 to 2020: persistent H exosphere, no evidence of localised water vapour (Roth et al., EPSC 2026 abstract, not yet peer reviewed) ([EPSC2026-780](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-780.html); [A&A forthcoming aa59406-26](https://www.aanda.org/articles/aa/pdf/forth/aa59406-26.pdf)).
- Trumbo, Brown and Hand 2019 (STIS, MAST programme 14650): 450 nm absorption from irradiated NaCl tracking chaos terrain on Europa (Science Advances) ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6561749); [Caltech](https://resolver.caltech.edu/CaltechAUTHORS:20190614-125339605)).

### Inferences
- The JWST Enceladus and Europa cubes contain off-disk spaxels, so they are natural inputs for plume and exosphere searches with matched filtering or learned detectors; published upper limits on CH4, CO2, CH3OH in the Enceladus plume are set by a single 2022 epoch.
- HST STIS Europa FUV is now a 20-year time series (1999 to 2020) and is the main dataset for testing plume intermittency statistically.

### Gaps
- Full list of JWST GO programmes 2023 to 2026 on these moons (IDs, exposure times, proprietary periods): not compiled in this pass; use MAST JWST programme search.
- Villanueva 2023 Enceladus upper limits per species (numerical), and NIRSpec spatial resolution on each moon (NIRSpec IFU spaxel is 0.1 arcsec; at Enceladus about 1.4 AU... not verified here).
- Spitzer, SOFIA, WISE moon data: not researched.

## 3. Ground-based adaptive-optics and high-resolution spectroscopy

### Takeaway
Keck NIRSPEC made the single best-documented ground detection of Europa water vapour (one event in 17 dates), and Keck plus HST reshaped the Europa salt story from sulfates to chlorides; these Keck data sit in the Keck Observatory Archive (KOA) and are reusable.

### Cited Findings
- Paganini et al. 2019 (Nature Astronomy), Keck NIRSPEC, Feb 2016 to May 2017: 2,095 +/- 658 t of water vapour over the leading hemisphere on 26 Apr 2016; 16 other dates gave non-detections; NASA quoted about 2,360 kg/s ([Nature Astronomy PDF](https://www.nature.com/articles/s41550-019-0933-6.pdf); [Keck](https://keckobservatory.org/europa-vapor/); [NASA](https://nasa.gov/feature/goddard/2019/nasa-scientists-confirm-water-vapor-on-europa)).
- Keck NIRSPEC higher-resolution Europa spectra indicated that earlier sulfate identifications were wrong, supporting chloride salts ([Keck](https://keckobservatory.org/?p=3780)).

### Inferences
- KOA NIRSPEC Europa data from 2016 to 2017 (17 nights) is a compact, well-labelled set for testing whether modern denoising or telluric-modelling recovers additional weak water lines on non-detection nights.

### Gaps
- Keck OSIRIS Europa maps (Brown and Hand 2013 K-band maps exist per my background knowledge; not re-verified here), VLT SINFONI/ERIS/CRIRES+, Gemini, IRTF iSHELL, Subaru datasets on these moons: not sourced in this pass.

## 4. Which datasets are largest, least mined, and plume-relevant

### Takeaway
By volume, Cassini VIMS dominates; by plume geometry, VIMS high-phase Enceladus sequences, UVIS occultations, JWST IFU off-disk spaxels and HST STIS transit imaging are the key sets; by under-analysis, JIRAM Europa/Io close-flyby spectra and VIMS visible-channel plume data stand out.

### Cited Findings
- VIMS plume: 249 cubes met the criteria for the plume time-variability study ([arXiv 2405.07428](https://arxiv.org/pdf/2405.07428)); visible-channel organic/particle features only analysed in 2026 ([arXiv 2607.15940](https://arxiv.org/pdf/2607.15940)).
- UVIS: all occultations modelled (Hansen 2020; Portyankina 2020, 37 recurring jets) ([CU listing](https://experts.colorado.edu/display/pubid_279096); [astrobiology.com](https://astrobiology.com/2020/04/06/modeling-the-complete-set-of-cassinis-uvis-occultation-observations-of-enceladus-plume/)), so UVIS is well mined for H2O but less so for minor species.
- NIMS: known detector-wavelength drift ([arXiv 1303.0894](https://arxiv.org/pdf/1303.0894)).
- JWST Enceladus off-disk plume and torus in a single 2022 epoch ([arXiv 2305.18678](https://arxiv.org/abs/2305.18678)).

### Inferences
- Priority order for AI reanalysis aimed at habitability: (1) VIMS Enceladus high-phase cubes plus E ring, (2) JWST Enceladus and Europa IFU cubes (off-disk and Tara Regio), (3) NIMS Europa after recalibration, (4) HST STIS Europa FUV time series, (5) JIRAM Ganymede/Europa.

### Gaps
- No single published census of plume-geometry observations across missions was found.

## 5. Upcoming: JUICE MAJIS and Europa Clipper MISE

### Takeaway
MAJIS (about 0.5 to 5.55 µm) has flown-calibration data from the Aug 2024 Moon-Earth flyby (published 2026); MISE (0.8 to 5 µm, 10 nm) has no known science data yet. Jupiter-system data from both will not arrive until 2030 to 2031, with Europa Clipper the first to arrive.

### Cited Findings
- MAJIS (Poulet et al. 2024, Space Sci Rev 220:27): two channels split near 2.3 µm, range about 0.50 to 5.55 µm, sampling under 4 nm per band (VIS-NIR) and about 7 nm per band (IR) ([ULiège](https://orbi.uliege.be/handle/2268/314483); [Springer](https://link.springer.com/article/10.1007/s11214-024-01057-2)); DLR lists VIS-NIR 0.5 to 2.35 µm and IR 2.28 to 5.56 µm ([DLR](https://www.dlr.de/en/research-and-transfer/projects-and-missions/juice/the-majis-imaging-spectrometer)).
- MAJIS Lunar-Earth Gravity Assist (Aug 2024; Moon minimum altitude 750 km, Earth 6,100 km): spectral calibration validated on Earth atmospheric features; lunar radiances consistent with lunar orbiters; SNR up to 450; co-alignment with JANUS 2.2 +/- 0.9 IFOV (1.1 +/- 0.6 after bundle adjustment) ([Annales Geophysicae 2026 special issue](https://angeo.copernicus.org/articles/44/825/2026/); [CNES Sept 2024](https://cnes.fr/en/news/juice-earth-moon-majis-eyes)).
- JUICE Venus flyby 31 Aug 2025 succeeded, but no imaging or science observations were planned because of thermal constraints ([ESA](https://www.esa.int/Enabling_Support/Operations/Juice_team_resolves_anomaly_on_approach_to_Venus)). A Sept 2026 Earth flyby is reported as successful ([ESA Juice archive](https://www.esa.int/Science_Exploration/Space_Science/Juice/(archive)/0)).
- MISE: push-broom imaging spectrometer, 0.8 to 5 µm at 10 nm, IFOV about 250 µrad (251 µrad), 25 m/pixel at 100 km altitude with 7.5 km swath (300 cross-track pixels), about 10 km/pixel global images from 40,000 km; can detect plume particles at phase angles above 160 degrees and map fresh plume deposits ([Blaney et al. 2024, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11464581/); [Springer](https://link.springer.com/article/10.1007/s11214-024-01097-8)).
- Europa Clipper launched 14 Oct 2024, Mars gravity assist 1 Mar 2025 (884 km altitude), Earth flyby 3 Dec 2026, Jupiter system science from 2030 ([EPSC 2026 abstract](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-72.html); [NASA](https://www.nasa.gov/missions/europa-clipper/nasas-europa-clipper-captures-mars-in-infrared)). Mars flyby data reported were E-THEMIS (over 1,000 images) and REASON radar; I found no MISE Mars data ([ASU](https://news.asu.edu/20250512-science-and-technology-nasas-europa-clipper-snaps-infrared-image-mars-asu-instrument-e-themis); [JPL PIA26568](https://www.jpl.nasa.gov/images/pia26568-europa-clipper-team-produces-radargram-from-mars-flyby-data/)).

### Inferences
- Until 2030, the only public MAJIS data are calibration/flyby products (Moon, Earth); these are useful for building and testing AI pipelines (e.g. training denoisers or unmixing models) before Jovian data arrive.
- MISE at 10 nm is coarser than MAJIS (4 to 7 nm) but has far higher Europa spatial resolution from about 49 planned flybys (number not confirmed in this pass).

### Gaps
- MAJIS IFOV and expected resolution at Ganymede/Europa/Callisto, JUICE Jupiter orbit insertion date (commonly cited July 2031, not re-verified here), PSA release schedule.
- Whether Clipper's Dec 2026 Earth flyby included MISE observations, and the exact Clipper arrival month (April 2030 often cited; not confirmed here).
- MISE PDS archive plan: the relevant section of the paper was not read (page truncated).
