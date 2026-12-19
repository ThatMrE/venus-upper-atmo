# ML for radio occultation / microwave absorption and agnostic MS-based life detection, as applied to Venus

Scope note: 19 tool calls used. Peer-reviewed (PR) vs preprint/abstract (PP) is marked. Where a number came from a search-result snippet rather than a full-text read, that is noted.

## Q1. ML / deep learning for radio occultation retrieval (Earth GNSS-RO and planetary)

### Takeaway
ML in radio occultation is almost entirely Earth GNSS-RO work (MLP/Transformer/1D-CNN retrievals of T, p, q from bending angle; bending-angle bias correction; learned forward operators; SNR-based boundary-layer water vapor). I found no published ML retrieval for Venus, Mars, Titan or Juno occultations, no ML weak-carrier detector for planetary open-loop data, and no ML work that separates absorption from defocusing or scintillation. The closest planetary analog to the user's work (Akatsuki H2SO4 vapor below the clouds, 2026) is a classical, non-ML retrieval.

### Cited Findings
- AROMA (Aichinger-Rosenberger and Sjoberg, EGUsphere 2025, PP): a multilayer perceptron takes bending angle plus other RO parameters and retrieves pressure, temperature and specific humidity profiles in the lower troposphere. It was trained on almost one year of COSMIC-2 and Spire data, with a standard retrieval algorithm's output as target. [EGUsphere 2025-2767](https://egusphere.copernicus.org/preprints/2025/egusphere-2025-2767/)
- An EGU 2026 follow-up compares that MLP with Transformers and 1D-CNNs, trained on multiple years and multiple RO missions (PP, abstract). [EGU26-21633](https://meetingorganizer.copernicus.org/EGU26/EGU26-21633.html)
- An EGU 2026 abstract uses an MLP to predict the deep-troposphere bending-angle bias for FORMOSAT-7/COSMIC-2 (the regime where superrefraction/ducting causes negative refractivity bias) (PP). [EGU26-19192](https://meetingorganizer.copernicus.org/EGU26/EGU26-19192.html)
- EGUsphere 2026 preprint: a Transformer encoder learns the nonlocal mapping from atmospheric state along ray paths to bending angle (a learned forward operator trained on ray tracing, not a retrieval); metrics not posted at time of search (PP). [EGUsphere 2026-6771](https://egusphere.copernicus.org/preprints/2026/egusphere-2026-6771/)
- Earlier baseline: Shyam et al. (2013) neural network on COSMIC data; refractivity vs bending-angle inputs gave RMSE differences below 1.5 and 5 hPa respectively (cited inside the AROMA preprint). [EGUsphere 2025-2767 PDF](https://egusphere.copernicus.org/preprints/2025/egusphere-2025-2767/egusphere-2025-2767.pdf)
- NASA technical report (Gong et al., 2025): neural networks trained on weak GNSS-RO signals (SNR) to retrieve marine boundary-layer water vapor, where conventional 1D-Var retrievals often fail because signals are weak. This is the only work found that uses the signal amplitude/SNR channel as an ML input. I could not open the full PDF (file too large), so input/output details and accuracies are unverified. [NTRS 20250008752](https://ntrs.nasa.gov/api/citations/20250008752/downloads/SNR_PBLWV_retrieval_v3_clean_final.pdf)
- Juno Jupiter radio occultations (Caruso et al. 2025, PR): first Juno RO processing (two-way link, ray tracing), from Perijove 53 (July 2023). Conventional analysis, no ML; notes closed-loop tracking is unsuitable for occultations so open-loop is required. [Caruso et al. 2025](https://www.weizmann.ac.il/EPS/kaspi/sites/EPS.kaspi/files/publications/Caruso-etal-2025.pdf)
- Open-loop receivers plus post-processing can yield usable Doppler down to about 4 dB-Hz carrier-to-noise (NASA report, conventional, no ML). [Mazarico NTRS](https://ntrs.nasa.gov/api/citations/20230010185/downloads/Mazarico.precision.STI.pdf)
- Banerjee, Choudhary, Tripathi, Imamura, Ando, "On the estimation of sulfuric acid vapor concentrations below the Venus cloud deck using the Akatsuki Radio Science Experiment," arXiv:2601.08507, accepted in ApJ (DOI 10.3847/1538-4357/ae3728). Method: PSD-based received power at 1 s cadence (improves low-altitude detection in opaque regions), total attenuation corrected for refractive loss, known absorbers removed, residual assigned to H2SO4 vapor; two SO2-absorption treatments, one using in-situ data. Result: profiles at 40-50 km, H2SO4 vapor rising to more than 10 ppm below the clouds and dropping sharply above 50 km, consistent with saturation. No ML. (Abstract-level read; band details not in abstract; Akatsuki RS is single X-band.) [arXiv 2601.08507](https://arxiv.org/abs/2601.08507)
- JPL poster: an S/X/Ka absorptivity inversion fits H2SO4 vapor and SO2 mixing ratios by iterative least squares against simulated absorptivity profiles (not ML). [JPL poster R22112](https://www.jpl.nasa.gov/site/research/media/posters/2022/R22112p.pdf)
- EnVision/VERITAS RS study (arXiv 2304.02006): adding a Ka-band channel increases sensitivity to sulfur species abundances. [arXiv 2304.02006](https://arxiv.org/abs/2304.02006)

### Inferences
- The user's S-minus-X differential method is a physics-based way to cancel defocusing that no ML paper replicates; ML has not been used for this separation. An ML approach would most plausibly be a surrogate (emulator) of the forward model (ray tracing plus absorptivity, akin to the Transformer forward-operator preprint) used inside a Bayesian/MCMC inversion of the two-band loss profiles, rather than a direct end-to-end retrieval, because the Venus labeled-data volume (tens to hundreds of VeRa profiles) is far too small for AROMA-style training on real data.
- A simulation-based-inference (SBI) setup could fit the user's data: simulate S and X loss vs ray altitude for a grid of T(z), H2SO4(z), SO2(z), turbulence/scintillation parameters, then train a neural posterior estimator. Inputs needed: VeRa amplitude time series at both bands, geometry/ephemeris, a refractivity profile (from VeRa Doppler), and lab absorptivity coefficients (H2SO4 vapor, SO2, CO2 collision-induced). This is an inference by me, not found in literature.
- The user's +3 dB (48-51 km) and +7 to +23 dB (<48 km) differential consistent with 10-20 ppm sub-cloud H2SO4 is in line with Akatsuki's "more than 10 ppm below the clouds" (independent spacecraft, different method), which is a useful cross-check.
- MLP bending-angle bias correction (EGU26-19192) is conceptually transferable to Venus critical-refraction / superrefraction regions near ~35 km, but there is no Venus training set.

### Gaps
- No ML papers found for Venus/Mars/Titan RO retrievals, ML carrier detection in planetary open-loop data, or ML denoising of occultation amplitude/scintillation. A deeper search (ADS full text) might surface conference abstracts.
- Did not verify quantitative accuracies of AROMA or the Transformer operator (abstract-level only).
- Akatsuki band/frequency details and exact SO2 assumptions not read from full text.

## Q2. ML on microwave opacity and sulfur chemistry (Juno MWR, Magellan/VeRa/Akatsuki absorptivity)

### Takeaway
Microwave opacity retrievals for Venus H2SO4/SO2 and Jupiter NH3 remain forward-model plus least-squares or MCMC. The only ML instance found is a 2017 SVM trained on simulated Juno MWR emissions. No neural-network retrieval of H2SO4 vapor or SO2 from radio data was found.

### Cited Findings
- 2017 EGU abstract: a Support Vector Machine trained on simulated microwave emissions to rapidly invert deep NH3 and H2O profiles for Juno MWR (results not detailed in abstract; PP). [EGU2017-5531](https://meetingorganizer.copernicus.org/EGU2017/EGU2017-5531-1.pdf?pdf)
- Juno MWR + VLA NH3 retrieval used MCMC; NH3 = 340.5 (+34.8/-21.2) ppm down to 100 bar (PR, arXiv 2209.03513). [arXiv 2209.03513](https://arxiv.org/abs/2209.03513)
- Deep NH3 microwave opacity is poorly constrained because lab data extend only to about 500 K and 100 bar; relevant caveat for any network trained on simulated spectra (2026 arXiv). [arXiv 2608.06586](https://arxiv.org/pdf/2608.06586)
- Venus: H2SO4 vapor below the main cloud deck (35-50 km) dominates microwave opacity; JPL inversions are least-squares. [JPL poster R22112](https://www.jpl.nasa.gov/site/research/media/posters/2022/R22112p.pdf); Akatsuki retrieval (non-ML) above. [arXiv 2601.08507](https://arxiv.org/abs/2601.08507)

### Inferences
- The bottleneck for Venus is lab opacity coefficients (H2SO4 vapor, SO2 in CO2 at Venus T/p) rather than inversion method; an ML surrogate would inherit those uncertainties. The user's S-minus-X approach directly constrains the ratio of absorptivity at 2.3 vs 8.4 GHz, which is the frequency-scaling that discriminates H2SO4 vapor from SO2 in lab-based opacity models.
- A null differential (near 0 dB) at 51-64 km constraining in-cloud SO2 below ~100 ppm is consistent in direction with the documented in-cloud SO2 depletion (see Q5) but is a weak upper limit compared with the ppb-level values above the clouds.

### Gaps
- No neural-network Magellan/VeRa/Akatsuki absorptivity retrievals found. Did not search Akatsuki RS ML specifically beyond Venus/H2SO4 queries.

## Q3. Agnostic biosignature ML on mass spectra and applicability to a 1-200 amu low-resolution spectrum (PV LNMS)

### Takeaway
The strongest agnostic method (Cleaves et al. 2023 PNAS, random forest on pyrolysis-GC-MS, about 90% accuracy) and assembly-theory approaches both depend on information the PV LNMS lacks: a chromatographic dimension (Cleaves) or fragmentation of isolated parent ions / high-res MS (assembly index), and organic-rich solid samples. NASA Goddard's ML work (MOMA, SAM, Dragonfly) is aimed at triage and compound-class labeling of lab and engineering-unit data. None is directly applicable to LNMS gas-phase descent spectra without new training data built from Venus-like gas mixtures; the most transferable pieces are the preprocessing and the augmentation ideas.

### Cited Findings
- Cleaves et al. 2023, PNAS 120(41): e2307149120 (PR). 134 samples (59 biotic, 75 abiotic: meteorites, lab syntheses, pure chemicals vs living organisms, fossils, coal, petroleum, sediments). Pyr-GC-EI-MS (flash pyrolysis 610 C for 10 s; 70 eV EI; quadrupole). Features: 2-35 min retention, m/z 50-200 (little signal above 200); each sample a scan x m/z matrix (3,240 x 151 = 489,240 elements) reduced after baseline subtraction, normalization, peak picking (4x S/N), and correlation filtering to 8,149 features. Random forest (R, mlr3); about 90% accuracy, nested-CV generalized test error 10.4%, AUC 91.2%; split 95 train / 39 test. Unsupervised structure revealed three groups: abiotic, living biotic, fossil biotic. Authors propose reevaluating Viking and SAM pyrolysis data after calibrating to their thermal ramps; perchlorate and radiation alteration flagged. The method relies on relational patterns among chromatographic and mass peaks; no MS-only ablation was tested. (Note: an internal inconsistency in the paper between 3,240 scans at 3 s and the 2-35 min window.) [PMC10576141](https://pmc.ncbi.nlm.nih.gov/articles/PMC10576141)
- Follow-up: Wong, Prabhu, Cleaves et al. 2025 PNAS, same pyr-GC-MS + supervised ML approach on 141 organic-rich sedimentary rocks including Archean samples (PR). [Wong-Prabhu 2025 PNAS PDF](https://orbi.uliege.be/bitstream/2268/337660/1/2025-WongPrabhu-PNAS-Biosigs.pdf); [MTU record](https://digitalcommons.mtu.edu/michigantech-p2/2150)
- Assembly theory: Marshall et al. 2021 Nature Communications (PR) introduced molecular assembly index (MA) measurable via MS/MS fragmentation, NMR and IR; high-MA molecules unlikely abiotically; susceptible to false negatives for low-MA biomolecules. [Nat Commun 2021](https://www.nature.com/articles/s41467-021-23258-x)
- Jirasek et al. multimodal follow-up: MA estimable consistently from NMR, MS/MS and IR together (year not confirmed in my search; the user cited 2024). [Glasgow PDF](https://www.chem.gla.ac.uk/cronin/images/pubs/multimodal.pdf)
- A threshold of MA about 15 is cited as the abiotic/biotic boundary; its robustness is debated. [Glasgow eprint](https://eprints.gla.ac.uk/392577/1/392577.pdf)
- Rutter, Sharma, Seet, Alobo, Goto, Cronin, "Exploring molecular assembly as a biosignature using mass spectrometry and machine learning," arXiv:2507.19057 (PP, July 2025): ML predicts MA from MS data without structure elucidation; error reduced three-fold vs baselines; simulated small instrumental inconsistencies can double the error; calls for standardized MS databases. Model type, mass range, resolution not given in abstract. [arXiv 2507.19057](https://arxiv.org/abs/2507.19057)
- Da Poian et al. 2025, Frontiers in Astronomy and Space Sciences (PR): about 30,000 MOMA engineering-test-unit laser-desorption spectra, integerized to unit mass 1-2,000; augmentation by uniform m/z shift (e.g. +/-1.5), stretch, intensity change (about 30% of peaks scaled 0.7-1.3x), noise; feed-forward NN (Keras) predicting 10 chemical-category labels; macro recall above 0.95 with high augmentation and more than 50 epochs. Data proprietary; no code release. Pioneer Venus is listed among heritage missions. [Frontiers 2025](https://www.frontiersin.org/journals/astronomy-and-space-sciences/articles/10.3389/fspas.2025.1706125/full)
- NASA Goddard technology showcase (2023): ML on lab-analog MS data to pre-process and flag high-interest signals for Dragonfly (DraMS), MOMA, SAM, including transfer learning from commercial to flight-like instruments. No DraMS flight data exist yet (Dragonfly not launched). [NASA showcase abstract](https://smd-cms.nasa.gov/wp-content/uploads/2023/11/abstract-for-nasa-technology-showcase.pdf); [slides](https://smd-cms.nasa.gov/wp-content/uploads/2023/11/dapoian-lyness-tech-showcase-.pdf)
- DrivenData Mars Spectrometry challenges with NASA (SAM-like lab data): Mars-1 (evolved gas analysis, EGA) top log loss 0.092 / 0.116 / 0.119; Mars-2 (GC-MS, 2022-23) winner log loss 0.1443, average precision 0.81, second 0.1485, third 0.1497 (about 56% worse than Mars-1). Winning solutions turned temperature (or time) vs m/z into 2D images; code is public. [DrivenData Mars-2 winners](https://blog.drivendata.org/blog/mars-2-gcms-challenge-winners); [Mars-1 winners](https://blog.drivendata.org/blog/mars-challenge-winners); [2nd place arXiv 2403.15990](https://arxiv.org/abs/2403.15990)
- PV LNMS reanalysis (Mogul et al. 2021, GRL, PR): at 51.3 km, assignments include PH3, H2S, HNO2, HNO3, CO, HCl, HCN, C2H6, and potentially NH3, HClO2 and tentative PxOy; interpreted as redox disequilibrium (reducing power) in the middle clouds. Count-rate scaling suggests about 100 ppb at the PH3 mass, possibly including H2S. [ADS 2021GeoRL..4891327M](https://ui.adsabs.harvard.edu/abs/2021GeoRL..4891327M); [arXiv 2009.12758](https://arxiv.org/pdf/2009.12758)
- No ML on Cassini INMS spectra was found in this search (searched only indirectly).

### Inferences
- Applicability to PV LNMS (unit-mass, roughly 1-208 amu, gas phase, no GC, descent-altitude series): Cleaves-style random forest cannot be applied as published (needs GC dimension, pyrolysis of solids, m/z 50-200 features of organic fragments). Assembly-index methods need high MA organics and MS/MS; LNMS cannot isolate and fragment parent ions. The usable transfer is methodological: (a) the MOMA augmentation recipe (m/z shift/stretch, intensity jitter) to simulate LNMS instrument response; (b) a supervised "mixture deconvolution" model trained on synthetic LNMS spectra built from NIST EI fragmentation patterns of candidate gases (CO2, N2, SO2, H2O, COS, H2S, PH3, NH3, HCl, etc.) to give probabilistic assignments with uncertainty, which is effectively an ML upgrade of the Mogul et al. manual assignments; (c) an anomaly score defined as residual unexplained by an equilibrium-chemistry gas mixture (links to Q4).
- An "agnostic" score on LNMS data would therefore be about redox/thermodynamic disequilibrium of the gas mixture, not molecular complexity.

### Gaps
- Did not confirm Jirasek publication year, venue, or numbers; did not read full Rutter et al. 2025.
- No ML work on Cassini INMS or on PV LNMS found; may exist in conference abstracts.
- Exact LNMS mass range and resolution not verified in this search (commonly cited as 1-208 amu; treat as unverified here).

## Q4. Disequilibrium calculators, Venus cloud chemistry models, and ML surrogates

### Takeaway
Open thermodynamic disequilibrium code exists (Krissansen-Totton MATLAB; gas-phase Python port), and gives Venus well below 1 J/mol available Gibbs free energy (near-equilibrium bulk atmosphere). Venus cloud-chemistry kinetics models (Rimmer et al. 2021; Bains et al. 2021; Jordan et al. 2022) quantify what is needed to explain SO2 depletion. I found no ML surrogate of any of these for Venus.

### Cited Findings
- Krissansen-Totton, Bergsman, Catling 2016 Astrobiology: Gibbs-free-energy atmospheric disequilibrium metric; MATLAB code and databases open source (krisstott.com/code.html); 2018 Science Advances extends to multiphase. [arXiv 1503.08249](https://arxiv.org/pdf/1503.08249); [UW PDF](https://faculty.washington.edu/dcatling/Krissansen-Totton2016_Atmospheric_Disequilibrium_Life.pdf); [arXiv 1801.08211](https://arxiv.org/pdf/1801.08211)
- Python port (gas phase only), examples Mars and modern Earth. [GitHub Python_Equilibrium_Code](https://github.com/Bellatrix12/Python_Equilibrium_Code)
- Venus (and Uranus) have well below 1 J/mol available free energy in this framework (2023 paper). [arXiv 2311.06083](https://arxiv.org/pdf/2311.06083)
- Information-theoretic disequilibrium inference in reaction networks (2021). [arXiv 2104.09776](https://arxiv.org/pdf/2104.09776)
- Rimmer, Jordan et al. 2021 PSJ (PR): known gas-phase chemistry cannot explain SO2 and H2O depletion at 45-65 km. Options: lower below-cloud SO2 to 20 ppm; or hydroxide salts in droplets dissolving SO2 (droplet pH about 1 at 50 km). Raising below-cloud H2O instead gives cloud tops 20 km too high, above-cloud O2 three orders of magnitude above limits, and no SO above 80 km. Proposes probe tests: droplet pH and sub-cloud gas SO2. [arXiv 2101.08582](https://arxiv.org/pdf/2101.08582)
- Bains, Petkowski, Rimmer, Seager 2021 PNAS 118(52) (PR): biologically produced NH3 neutralizes droplets and traps SO2 as ammonium sulfite; required NH3 production about 1.1e11 t/yr (about 3e9 g/s); supporting biomass about 8e15 g wet (about 0.05% of Earth's); predicts about 1 ppm O2 at 50-60 km (about 20x below measured); predicts free NH3 above 1 ppm in lower clouds if pH above 0 with ammonium salts; testable via NH3, O2, NOx, H2O/SO2/H2S profiles, particle pH, Mode 3 particle composition. [PMC8719887](https://pmc.ncbi.nlm.nih.gov/articles/PMC8719887); [arXiv 2112.10850](https://arxiv.org/abs/2112.10850)
- Jordan, Shorttle, Rimmer 2022 Nature Communications (PR, DOI 10.1038/s41467-022-30804-8): three proposed sulfur energy metabolisms coupled to photochemical kinetics can produce SO2 depletion but only by violating other observational constraints; maximum biomass density of sulfur-metabolizing life about 1e-5 to 1e-3 mg/m3. [PMC9198073](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9198073/); [arXiv 2206.06414](https://arxiv.org/pdf/2206.06414)
- Open-source Photochem code (general chemical/climate model, 2025 arXiv) as a possible forward engine. [arXiv 2509.25578](https://arxiv.org/pdf/2509.25578)

### Inferences
- The user's in-cloud SO2 upper limit (below ~100 ppm at 51-64 km) and sub-cloud H2SO4 vapor (10-20 ppm) can serve as constraints in these kinetics models; the discriminating measurement in all three frameworks is sub-cloud SO2 (Rimmer's 20 ppm option vs ~150 ppm VIRTIS). The S-band/X-band differential at 40-48 km includes both H2SO4 and SO2 opacity, so a sub-cloud SO2 constraint may be extractable if H2SO4 vapor is pinned by saturation.
- An ML surrogate (emulator) of Photochem or the Rimmer/Jordan network trained over parameter grids (below-cloud SO2, H2O, NH3 flux, droplet pH) would make joint inference with RO data feasible; none exists in literature found.

### Gaps
- No ML surrogates of Venus photochemistry found. Did not obtain Krissansen-Totton Venus-specific input files (none appear published).

## Q5. What counts as "outside the norm": published Venus chemical anomalies

### Takeaway
The anomaly list (Petkowski et al. 2024 Astrobiology review) is: in-cloud SO2 depletion (ppm below, ppb above, about 99.9% removal vs about 20% predicted), O2 at tens of ppm in clouds out of equilibrium, tentative NH3 (Venera 8, PV LNMS), contested PH3 (ppb level, highly processing-dependent), unexplained H2O profile, unknown UV absorber, and large lower-cloud (Mode 3) particles of unknown composition.

### Cited Findings
- Review: Petkowski, Seager, Grinspoon, Bains, Ranjan, Rimmer, Buchanan, Agrawal, Mogul, Carr, "Astrobiological potential of Venus atmosphere chemical anomalies and other unexplained cloud properties," Astrobiology 2024 (arXiv 2401.04708): O2 at tens of ppm out of equilibrium; possible PH3 and NH3; unexplained SO2 and H2O profiles; unknown absorber(s); Mode 3 particles of unknown composition. [arXiv 2401.04708](https://arxiv.org/abs/2401.04708)
- SO2: VEx VIRTIS-H about 150 ppm SO2 and about 30 ppm H2O at 30-40 km; ppm below vs ppb above clouds; observed 99.9% depletion vs about 20% in prior models. [PMC8719887](https://pmc.ncbi.nlm.nih.gov/articles/PMC8719887)
- O2: PV Large Probe gas chromatograph about 43.6 ppm at 51.6 km, about 16 ppm at 41.7 km, none at 21.6 km; Venera 14 GC about 18 ppm (35-58 km); PV mass spectrometer 32 amu considered CO2 artifact; above clouds (about 62 km) O2 below 1e-7; lightning produces 4-5 orders of magnitude too little. [PMC8719887](https://pmc.ncbi.nlm.nih.gov/articles/PMC8719887)
- NH3: Venera 8 about 0.01-0.1% (tentative); PV LNMS reanalysis suggestive. [PMC8719887](https://pmc.ncbi.nlm.nih.gov/articles/PMC8719887); [Mogul et al. 2021](https://ui.adsabs.harvard.edu/abs/2021GeoRL..4891327M)
- H2O in clouds: literature range about 5 ppm to 0.2%; a few ppm above clouds. [PMC8719887](https://pmc.ncbi.nlm.nih.gov/articles/PMC8719887)
- PH3: JCMT original about 20 ppb; reprocessed ALMA planet-average about 1-4 ppb (earlier processing 7+ ppb); "Recovery of Spectra" gives up to about 20 ppb (JCMT) and about 7 ppb (ALMA) above about 55 km; independent constraints suggest below about 5 ppb at 60+ km, up to about 100 ppb at 50+ km (LNMS-based); SOFIA reanalysis about 3 ppb (by Greaves group; others report non-detection). Contested (Villanueva et al. SO2 attribution). [arXiv 2011.08176](https://arxiv.org/abs/2011.08176v2); [arXiv 2104.09285](https://arxiv.org/pdf/2104.09285); [Nature Astronomy 2021](https://www.nature.com/articles/s41550-021-01422-z); [arXiv 2211.09852](https://web3.arxiv.org/pdf/2211.09852)
- LNMS: about 100 ppb at the PH3 mass (possibly H2S contribution) at 51.3 km. [arXiv 2009.12758](https://arxiv.org/pdf/2009.12758)

### Inferences
- For the user's datasets: VeRa S/X differential speaks to SO2 depletion and sub-cloud H2SO4 (anomaly 1); LNMS speaks to PH3/NH3/H2S redox anomalies; ALMA PH3 to the PH3 anomaly. A joint "outside the norm" metric would compare each to the equilibrium/photochemical baseline from Q4 models.

### Gaps
- Unknown UV absorber numbers (e.g., absorption band 0.32-0.5 microns, cloud-top altitude) were not retrieved in this session.
- I did not find SOFIA non-detection numbers from the Cordiner et al. team, or JCMT-Venus 2023+ results; PH3 remains disputed.
