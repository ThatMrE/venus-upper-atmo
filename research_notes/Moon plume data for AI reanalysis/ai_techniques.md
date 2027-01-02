# AI and machine-learning techniques for icy-moon and plume data: what works, where it fails

Scope note: about 25 searches and fetches, January 2027. Most claims below were checked against an abstract, a journal page or a dataset page. Where I only saw a search snippet or press coverage, the bullet says so. "Demonstrated" means a published result on real or lab data. "Proposed" means a plan, a simulation-only test, or my inference.

## (a) Hyperspectral cubes: VIMS, NIMS, JIRAM, JWST IFU

### Takeaway
On icy moons, published ML is mostly simple and unsupervised: k-means feeding a Spectral Angle Mapper, SVD or factorization of JWST cubes, and one Mie-trained ML inversion of VIMS plume spectra. The stronger deep-learning toolkits (autoencoders, rare-phase classifiers, UNet preprocessing) come from Mars CRISM. They have code, but nobody has ported them to VIMS, NIMS or JWST icy-moon cubes. I found no published ML on Galileo NIMS or Juno JIRAM icy-moon data.

### Cited Findings
**Demonstrated on icy moons**
- Cassini VIMS, Dione and Rhea: k-means picks endmembers from the highest-resolution cubes, then SAM classifies the surface. The study used 133 VIMS cubes of Dione and 68 of Rhea and found 9 endmembers for Dione and 12 for Rhea. — [EPSC2012-640](https://meetingorganizer.copernicus.org/EPSC2012/EPSC2012-640.pdf)
- The same k-means-then-SAM method compared Dione and Enceladus terrain units. The spectra are dominated by H2O ice and OH bands at 1.5, 2.0 and 3.0 µm, which limits how much the clusters can separate. — [EPSC2013-498](https://meetingorganizer.copernicus.org/EPSC2013/EPSC2013-498.pdf); [AGU 2013 abstract](https://ui.adsabs.harvard.edu/abs/2013AGUFMEP53A0785S)
- G-mode multivariate classification of VIMS IR spectra: automatic classification works for fair-resolution VIMS spectra (2005, not a neural network). — [Earth Moon Planets 2005](https://link.springer.com/article/10.1007/s11038-005-9061-7)
- Enceladus plume, VIMS: Sharma and Hedman trained an ML model on Mie-theory predictions of tenuous particle populations. They then applied it to near-infrared plume spectra from three Enceladus orbits in 2017, adding many random-noise realizations to stabilize the size-distribution estimates. Result: typical particle size may fall with altitude, but the trend is detectable only when Enceladus is far from apocentre. One date shows a larger maximum size, possibly from a collimated jet. Dataset DOI 10.7923/8phz-dr49. — [U. Idaho dataset record](https://verso.uidaho.edu/esploro/outputs/dataset/Data-from-Noisy-spectra-to-Particle/996765630301851) (dataset abstract only; I did not read the paper)
- Companion non-ML VIMS result (PSJ 2023): typical particle launch velocity stays at 140 to 148 m s⁻¹ across 1.2 to 3.7 µm. — [arXiv 2305.13489](https://arxiv.org/pdf/2305.13489)
- JWST NIRSpec-IFU Europa (Yoffe and Shahaf, arXiv March 2026, accepted to ApJ): data-driven "spectral factorization" over 9 bands in three viewing geometries. CO2 enrichment reaches beyond Tara Regio across several chaos units in a "lens-like pattern" and co-occurs with anomalous ice-texture signatures. The abstract gives no numbers, no validation and no code link. — [arXiv 2603.10520](https://arxiv.org/abs/2603.10520). A 2025 conference abstract describes the method as SVD applied band by band (for example 1.65 µm crystalline ice, the 3.1 µm Fresnel peak). — [EPSC-DPS2025-1254](https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-1254.html) (snippet only)
- Saturn atmosphere, VIMS (the nearest deep-learning VIMS case): spectral clustering gives initial labels, then a double-stream CNN reaches about 90% test accuracy. The labels come from the clustering, so this accuracy measures self-consistency, not ground truth. — [Waldmann and Griffith 2019, arXiv 1904.12925](https://arxiv.org/pdf/1904.12925)
- Titan: a 2023 review of ML for planetary datasets includes a "Mapping Titan clouds" problem. I could not see its method. I found no 2024 to 2026 neural-network or random-forest classification of Titan VIMS surface spectra; Titan surface work still relies on radiative transfer. — [arXiv 2310.17681](https://pdf.arxiv.org/pdf/2310.17681)

**Demonstrated on Mars CRISM (transferable toolkits)**
- CRISM ML toolkit (Caltech/IUPUI, `crism_ml` on GitHub): nonlinear denoising plus supervised mineral classification. It finds tiny outcrops of specific phases that standard spectral analysis misses. — [CaltechAUTHORS](https://resolver.caltech.edu/CaltechAUTHORS:20220112-214290393)
- GyPSUM: a lightweight autoencoder followed by a Gaussian mixture model maps spectral diversity in any NIR hyperspectral image. It was tested on CRISM (Jezero) against PCA + k-means. — [arXiv 2106.13315](https://arxiv.org/pdf/2106.13315); [CVPRW 2021](https://openaccess.thecvf.com/content/CVPR2021W/PBVS/papers/Gao_Generalized_Unsupervised_Clustering_of_Hyperspectral_Images_of_Geological_Targets_in_CVPRW_2021_paper.pdf)
- Undercomplete autoencoders for automatic CRISM mapping and spectral-parameter generation. — [EPSC2024-1133](https://meetingorganizer.copernicus.org/EPSC2024/EPSC2024-1133.html)
- UNet preprocessing of CRISM MTRDR cuts preprocessing of an 800×800 scene from 1.5 h to 5 min on one GPU. A MICAnet classifier is trained on spectra synthesized from the MICA library, because there is no ground truth on Mars. — [arXiv 2505.02046](https://arxiv.org/html/2505.02046v1); [ISPRS Annals 2025](https://isprs-annals.copernicus.org/articles/X-G-2025/503/2025/)

**JWST IFU ML (not icy-moon specific)**
- ML reconstruction of robust background IFU spectra. — [arXiv 2404.01175](https://arxiv.org/pdf/2404.01175) (title only; not read)

### Inferences
- Best fit for VIMS, NIMS and JWST IFU cubes: an unsupervised autoencoder + GMM (GyPSUM-style) or NMF with non-negativity constraints, run on cubes already divided by a solar or ice-model reference. Score the output with injection-recovery of synthetic bands (CO2 at 4.27 µm, H2O2 at 3.5 µm, organics at 3.4 µm) at known depths, the same tactic this project used for ALMA.
- Sharma and Hedman's train-on-physics-simulations and add-noise recipe is the template to follow for plume spectra. It is a form of simulation-based inference, and it sidesteps the lack of labels.
- Deep supervised classifiers are a poor fit for icy moons right now. There are no labelled icy-surface maps, and the ice bands dominate, so a CNN will learn ice grain size and viewing geometry before it learns composition.
- Physics-informed networks: I found no icy-moon application (gap below). A radiative-transfer emulator inside an NPE loop (see section 3) is the more practical version.

### Gaps
- No ML papers found on Galileo NIMS or Juno JIRAM icy-moon cubes. This does not prove none exist; ADS full-text search would settle it.
- No published self-supervised "foundation model" for planetary spectra was found in this pass.
- No published super-resolution or denoising of JWST NIRSpec icy-moon cubes was found.
- I did not confirm whether Yoffe and Shahaf released code or what factorization they used in the final version.

## (b) Mass spectra: INMS, CDA, MASPEX, SUDA

### Takeaway
The strongest ML biosignature result is a random forest on pyrolysis GC-MS: 134 samples, about 90% accuracy. It depends on the instrument setup and does not transfer to impact-ionization spectra such as CDA or SUDA without new training data. CDA work is still done by expert-defined grain types (961 Type 3 spectra in a 2026 paper). I found no published ML classifier trained on CDA flight spectra. The SUDA laboratory analogue libraries are the right training sets, but a trained SUDA classifier has only been planned so far.

### Cited Findings
**Demonstrated**
- Cleaves et al. 2023 (PNAS 120(41) e2307149120): 134 samples (59 biotic, 75 abiotic). Features come from the Pyr-GC-EI-MS retention-time × m/z matrix (2 to 35 min, m/z 50 to 200), reduced to 8,149 features after filtering. A random forest (mlr3) gives about 90% accuracy, 10.4% generalization error and AUC 91.2% under nested cross-validation (10-fold inner, 5-fold outer). Stated limits: small sample set; results tied to specific pyrolysis (610 °C), column and oven conditions, so Viking or Curiosity data would need recalibration; perchlorate and radiation effects not examined. Data on OSF (doi 10.17605/OSF.IO/EMBH8); code on GitHub (ghystad). — [PMC10576141](https://pmc.ncbi.nlm.nih.gov/articles/PMC10576141)
- Wong, Prabhu et al. 2025 (PNAS) extend the approach to 141 organic-rich sedimentary rocks, including Archean samples. — [2025 PNAS PDF](https://orbi.uliege.be/bitstream/2268/337660/1/2025-WongPrabhu-PNAS-Biosigs.pdf)
- Postberg et al. 2026 (Science Advances 12(39), doi 10.1126/sciadv.aee7256): 961 CDA spectra of salt-rich Type 3 grains recorded 2004 to 2017 fall into at least five chemical subtypes (NaCl-, carbonate-, phosphate-, hydroxide- or K-dominated). The authors explain this by slow freezing of ocean spray before fragmentation. Implication: biosignatures may sit in only a few grains, so missions need many single-grain analyses. — [ScienceDaily](https://sciencedaily.com/releases/2026/09/260929053528.htm); [Sci.News](https://sci.news/space/cassini-diversity-salt-grains-enceladus-ocean-15092.html) (press coverage; I did not read the paper, so I could not check whether the subtyping used ML)
- CDA Type 2 spectra were subdivided into a "Type 2 HMOC" class (high-mass organic cations above 200 u) by expert analysis. — [EPSC2022-909](https://meetingorganizer.copernicus.org/EPSC2022/EPSC2022-909.html)
- Klenner et al. 2024 (Science Advances, doi 10.1126/sciadv.adl0849): laser-dispersion analogues show that Sphingopyxis alaskensis cell material stays identifiable in a single grain holding much less than one cell. Best flyby speed for detection is 4 to 6 km/s (15 µm grain). — [PubMed 38517965](https://pubmed.ncbi.nlm.nih.gov/38517965/); [PMC10959401](https://pmc.ncbi.nlm.nih.gov/articles/PMC10959401)
- SUDA analogue spectra for organics mixed with sulfates (cations and anions) add to a reference database for Europa Clipper. — [Napoleoni et al. 2023](https://www.geo.fu-berlin.de/en/geol/fachrichtungen/planet/projects/habitat_oasis/_layout/Napoleoni_et-al-2023b.pdf); [FU Berlin SUDA page](https://www.geo.fu-berlin.de/en/geol/fachrichtungen/planet/projects/SUDA/index.html)
- 2026: TOF spectra from hypervelocity dust impacts into cryogenic ice targets, produced as reference analogue datasets. — [EGU26-16053](https://meetingorganizer.copernicus.org/EGU26/EGU26-16053.html)
- Da Poian et al. 2023: unsupervised and exploratory ML on isotope-ratio mass spectra of volatile Europa and Enceladus seawater analogues, aimed at prioritizing downlink. — [Frontiers 2023](https://frontiersin.org/articles/10.3389/fspas.2023.1134141/pdf)
- Peter et al. (INMS): statistical model selection over minor plume species, reporting HCN and diverse redox chemistry. This is a statistical-inference reference, not ML. — [arXiv 2301.05259](https://arxiv.org/pdf/2301.05259)
- Assembly theory: Marshall et al. 2021 (Nature Communications) propose molecular assembly number from tandem MS as a biosignature, with an abiotic/biotic threshold near MA about 15. — [Nat Commun 2021](https://www.nature.com/articles/s41467-021-23258-x)
  - Critique: the assembly index is an LZ-type compression encoding and offers no real improvement over existing statistical measures. — [Kiani, Zenil et al., arXiv 2210.00901](https://arxiv.org/pdf/2210.00901)
  - Critique: polyoxometalates can in theory have MA above 15, against "only life makes MA ≥15". — [Wikipedia: Assembly theory](https://en.wikipedia.org/wiki/Assembly_theory) (secondary source)

**Proposed or planned only**
- JPL project: Gaussian mixture models, a CNN and a neural network to identify materials and mixtures in SUDA lab and precursor spectra, trained on calibration and synthetic spectra. This was year-2 work on a 2021 poster; I found no publication of the result. — [JPL poster R21108](https://www.jpl.nasa.gov/site/research/media/posters/2021/R21108p.pdf)
- Automated functional-group analysis of mass spectra by ML, tested on lab data. It still needs validation before use on hypervelocity impact spectra. — [AGU 2022 P32A-03](https://ui.adsabs.harvard.edu/abs/2022AGUFM.P32A..03N)

### Inferences
- Cleaves-style random forests fit MASPEX (a high-resolution multi-bounce TOF gas instrument) in principle. They do not fit CDA or SUDA directly: impact ionization fragments molecules by grain speed and produces water-cluster series, which is a different feature space from pyrolysis GC-MS. A transfer needs a speed-resolved lab analogue library (Klenner, Napoleoni, EGU26 cryo-ice work), with speed treated as a nuisance variable.
- For CDA, a realistic first step is unsupervised clustering or anomaly detection (for example an isolation forest or autoencoder reconstruction error) on all Type 1, 2 and 3 spectra. The test is whether it recovers the expert types and the 5 Type 3 subtypes, and which grains fall outside all clusters. Outliers are candidates for rare organic-rich grains, which Postberg 2026 implies should exist.
- INMS is a low-resolution (unit-mass) quadrupole-type spectrum. Its deconvolution problem is a small linear mixing problem with fragmentation patterns, and Bayesian model selection is already the right tool there. ML adds little, except as an emulator for fast evidence calculation.
- Assembly-index claims should not be used as stand-alone biosignatures given the compression critique and the abiotic counterexamples.

### Gaps
- No peer-reviewed ML classifier trained on CDA flight spectra was found.
- No published result from the JPL SUDA ML project was found.
- MASPEX-specific ML: nothing found.
- Whether Postberg 2026 used any clustering algorithm: not confirmed.

## Simulation-based inference and emulators for atmospheres and plumes

### Takeaway
Neural posterior estimation is mature for exoplanet retrieval: posteriors in seconds that match nested sampling. Known failure: overconfident posteriors. Enceladus DSMC plume work still uses tabulated sweeps with MCMC or least-squares fits. I found no neural emulator of a DSMC plume model, which is a clear opening. A 2026 transformer surrogate of Europa MHD now exists.

### Cited Findings
- Vasist et al. 2023 (A&A): NPE with a neural autoregressive flow plus petitRADTRANS gives posteriors in a few seconds that match MultiNest. Once trained, it is amortized over many spectra. — [arXiv 2301.06575](https://arxiv.org/pdf/2301.06575); [A&A](https://www.aanda.org/articles/aa/full_html/2023/04/aa45263-22/aa45263-22.html)
- Sampling retrievals can take hours to days per spectrum. — [arXiv 2301.06575](https://ar5iv.labs.arxiv.org/html/2301.06575)
- JWST/MIRI Y0 brown dwarf retrieval using NPE; training took about 5.8 h. — [arXiv 2507.12264](https://arxiv.org/pdf/2507.12264)
- NEXONN (2026 preprint): transformer-based NPE for WASP-39b JWST transmission spectra. — [arXiv 2611.23818](https://arxiv.org/pdf/2611.23818) (abstract only)
- Flow-matching posterior estimation with importance-sampling checks, as a more scalable alternative. — [arXiv 2410.21477](https://arxiv.org/html/2410.21477v1)
- Yip et al. 2022: variational inference with normalizing flows for retrievals. — [arXiv 2205.07037](https://arxiv.org/pdf/2205.07037)
- Pitfall: all benchmarked SBI methods (NPE, NRE, SNL, ABC) can give overconfident posteriors. Ensembles help, and classifier-based metrics can score an overconfident and a conservative posterior the same (AUROC 0.7 for both). — [Hermans et al., arXiv 2110.06581](https://arxiv.org/abs/2110.06581)
- Enceladus DSMC: Mahieux et al. 2025 (JGR Planets), a parametrized DSMC of vapour and ice fitted to INMS and UVIS beyond 10 km. It reduces the dimensionality of the fit. — [DLR eLib PDF](https://elib.dlr.de/226173/1/JGR%20Planets%20-%202025%20-%20Mahieux%20-%20Enceladus%20Water%20Plume%20Modeling%20Using%20DSMC.pdf)
- Goldstein et al. (EGU 2020): DSMC sweep over 8 vent and flow parameters, with a split-domain tabulation at about 10 min per run, then MCMC against a few INMS passes. — [EGU2020-11502](https://meetingorganizer.copernicus.org/EGU2020/EGU2020-11502.html)
- Follow-up (JGR 2025, doi 10.1029/2025JE009008): a Levenberg-Marquardt fit of a synthetic model. Exit temperature and ice-particle size can be partly constrained from INMS and UVIS. — [aggregator link](https://scour.ing/p/https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2025JE009008) (snippet only)
- LEAP (arXiv June 2026, Reddy, Azari, Cochrane, Jia et al.): a transformer surrogate of multi-fluid MHD at Europa. Test error ±2.6 nT; matches the MHD model on Galileo E4 and E14; about 40,000× faster (milliseconds on a laptop versus about 12 h on HPC). The abstract does not mention plumes. — [arXiv 2606.10215](https://arxiv.org/abs/2606.10215)

### Inferences
- High-value build: train a neural emulator on DSMC (Mahieux or Goldstein grids), then run NPE (`sbi` package) for vent parameters on all INMS and UVIS passes at once. Calibrate with simulation-based calibration (SBC) coverage tests and ensembles, following Hermans.
- LEAP plus a plume source term in the MHD training set would turn it into a plume-likelihood engine for Galileo magnetometer passes (E12, E26, E19). That would be a principled version of Jia et al. 2018. This is a proposal, not published.

### Gaps
- No DSMC-plume neural emulator was found.
- No LEAP code release was confirmed.

## (c) Time series and fields: magnetometer, plasma, dust impacts

### Takeaway
Dust-impact detection is the one field-data ML task that is demonstrated and transfers across missions. A Solar Orbiter 1D CNN (96% accuracy) has been reused on Juno Waves (over 150,000 impacts, 2026). Plume detection in magnetometer data is still physics-model-led (Jia et al. 2018). I found no ML plume detector published.

### Cited Findings
- Kvammen et al. 2023 (Annales Geophysicae 41, 69): on Solar Orbiter RPW, a CNN reaches 96% ± 1% overall accuracy and 94% ± 2% dust precision, versus 85% for the onboard classifier. It detects 16% to 18% more dust than the onboard algorithm over 2 years of data. — [Angeo 2023](https://angeo.copernicus.org/articles/41/69/2023/)
- Zhang et al. (arXiv July 2026, rev. August 2026): the Kvammen CNN combined with rule-based differential peak analysis on Juno Waves gives over 150,000 dust impacts and a 3D Jovian dust map, including a density enhancement near the centre of the halo ring. The abstract gives no training or validation details. — [arXiv 2607.19304](https://arxiv.org/abs/2607.19304)
- No published ML on Cassini RPWS dust was found in this search.
- Europa plume from Galileo E12 (Jia et al. 2018, Nature Astronomy): about 1,000 km-scale field rotation and a drop of over 200 nT in field magnitude, plus localized plasma-wave emission. This is consistent with a plume when modelled with MHD. No ML was used. — [Nature Astronomy](https://www.nature.com/articles/s41550-018-0450-z); [ADS](https://ui.adsabs.harvard.edu/abs/2018NatAs...2..459J)
- JPL ACME: onboard summarization and prioritization of capillary-electrophoresis mass spectra for OWLS. It extracts peak properties to cut downlink. Published in Earth and Space Science 2022. — [PMC9787773](https://pmc.ncbi.nlm.nih.gov/articles/PMC9787773/); [JPL OWLS autonomy](https://ml.jpl.nasa.gov/autonomies/owls.html)

### Inferences
- Cassini RPWS dust impacts across the roughly 20 Enceladus plume crossings (E-ring and plume) are an obvious transfer target for the Kvammen CNN. The labelled Solar Orbiter set and the Juno reuse make this low-risk. Validate against the published hand-counted RPWS dust densities for the same flybys.
- For magnetometer plume hunting, use physics-model residuals (LEAP-type emulator) plus anomaly scoring, not a black-box detector. There are only a few confirmed plume crossings, so a supervised detector would overfit.

### Gaps
- No ML flux-rope or ion-cyclotron-wave detector applied to Enceladus or Europa data was found in this pass, though such detectors exist for terrestrial and other planetary magnetospheres (not verified here).
- Onboard ML plans for Europa Clipper or JUICE instruments: not found beyond OWLS/ACME.

## (d) Radio and submillimetre interferometry

### Takeaway
ML line detection and denoising for ALMA cubes works on simulated and extragalactic data (92% source completeness with no false positives on simulations; U-Net conserves over 91% of flux). It has not been applied to planetary or moon spectral-line cubes. Flux bias and training-set mismatch are the main risks.

### Cited Findings
- Delli Veneri et al. (arXiv 2211.11462): a convolutional autoencoder on spatial slices, a recurrent network for frequency denoising and peaks, and ResNets for characterization, applied to dirty ALMA cubes. It beats PyBDSF on all metrics. A conference version reports 92% detection with no false positives, on simulated cubes. — [arXiv 2211.11462](https://arxiv.org/pdf/2211.11462); [NFMCP 2022](https://paolomignone.di.uniba.it/NFMCP/papers/NFMCP2022_paper_7115.pdf)
- Einig et al. 2023 (A&A): an autoencoder denoiser on ORION-B line cubes raises weak-voxel SNR while preserving line shape, benchmarked against ROHSA. — [arXiv 2307.13009](https://arxiv.org/abs/2307.13009)
- Lahiry et al. 2026: classical, wavelet and deep denoisers compared on ALMA-CRISTAL cubes. IST and U-Net conserve over 91% of flux and raise SNR by more than 6×. Training on synthetic data generalizes, but flux bias and interpretability problems remain. — [arXiv 2602.10893](https://arxiv.org/abs/2602.10893)

### Inferences
- For moon work (for example ALMA or SMA of Enceladus or Europa atmospheres, or Io SO2/NaCl), deep denoisers are dangerous. They can manufacture or suppress weak lines, which is exactly the look-elsewhere trap. Use them only for candidate ranking, then re-test each candidate with a classical matched filter on undenoised visibilities. Visibility-plane injection-recovery (as this project did for Venus ALMA) sets the real false-positive rate.

### Gaps
- No ML application to planetary-moon interferometric spectral cubes was found.

## Pitfalls and validation

### Takeaway
Common failure modes: too few labels (134 samples in the best biosignature study), labels from the same clustering that is then "validated", instrument-specific features, overconfident amortized posteriors, and deep denoisers with flux bias. Fixes: injection-recovery, nested cross-validation, coverage tests, ensembles, and control bodies.

### Cited Findings
- Small labelled sets and instrument-specific preprocessing (Cleaves 2023: n = 134; tied to 610 °C pyrolysis and column conditions). — [PMC10576141](https://pmc.ncbi.nlm.nih.gov/articles/PMC10576141)
- No ground truth on Mars: CRISM classifiers are trained on synthetic library spectra. — [arXiv 2505.02046](https://arxiv.org/html/2505.02046v1)
- Circular validation: the VIMS Saturn CNN's roughly 90% accuracy is measured against labels from its own spectral clustering. — [arXiv 1904.12925](https://arxiv.org/pdf/1904.12925)
- SBI posteriors can be unfaithful (overconfident) across all major algorithms; ensembles mitigate this. — [arXiv 2110.06581](https://arxiv.org/abs/2110.06581)
- Deep denoisers show flux bias. — [arXiv 2602.10893](https://arxiv.org/abs/2602.10893)
- Biosignatures may sit in a small fraction of grains (Postberg 2026), so averaging or majority-class ML will wash them out. — [ScienceDaily](https://sciencedaily.com/releases/2026/09/260929053528.htm)

### Inferences
- Validation protocol suited to this project: (1) pre-register the feature, threshold and trials factor; (2) inject synthetic signals into real noise from the same instrument and geometry, then measure recovery versus depth; (3) run the same pipeline on control bodies (Rhea, Dione or Tethys for Enceladus; Callisto or Ganymede for Europa; E-ring-only passes for plume passes) and require the signal to be absent there; (4) calibrate posteriors with SBC coverage; (5) count every cluster and anomaly tested when computing significance.

### Gaps
- No published icy-moon ML study was found that reports injection-recovery or control-body tests.

## Most promising under-explored dataset and technique pairings

### Takeaway
Top pairings ranked by readiness × payoff: (1) unsupervised anomaly detection on all CDA spectra, anchored to lab analogues; (2) Kvammen-CNN dust counts on Cassini RPWS plume flybys; (3) DSMC emulator + NPE on INMS and UVIS; (4) autoencoder + GMM unmixing of JWST NIRSpec Europa and Enceladus cubes, with control-moon tests; (5) LEAP-style emulator + plume source term on Galileo magnetometer data.

### Cited Findings
- CDA has thousands of single-grain spectra, and expert typing shows rare subclasses (HMOC; 5 Type 3 subtypes). — [EPSC2022-909](https://meetingorganizer.copernicus.org/EPSC2022/EPSC2022-909.html); [ScienceDaily 2026](https://sciencedaily.com/releases/2026/09/260929053528.htm)
- Transferable dust CNN, already reused once (Juno). — [Angeo 2023](https://angeo.copernicus.org/articles/41/69/2023/); [arXiv 2607.19304](https://arxiv.org/abs/2607.19304)
- DSMC grids and MCMC already exist for INMS. — [EGU2020-11502](https://meetingorganizer.copernicus.org/EGU2020/EGU2020-11502.html)
- JWST Europa factorization found spatial CO2 structure. — [arXiv 2603.10520](https://arxiv.org/abs/2603.10520)
- A Europa MHD surrogate exists. — [arXiv 2606.10215](https://arxiv.org/abs/2606.10215)

### Inferences (proposals, not demonstrated)
1. **CDA + unsupervised anomaly detection.** Reasons: the largest single-particle ocean-sample set in existence; the labels (expert types) give a built-in sanity check; Postberg 2026 predicts rare, enriched grains. Risks: impact-speed dependence and detector artefacts (target contamination, saturation) can become "anomalies"; condition on speed and flag known artefacts.
2. **Cassini RPWS + Kvammen CNN.** Reasons: a proven, transferable model; improves plume dust-density profiles used in mass-flux estimates. Risk: different antenna and instrument response, so a small retraining set is needed.
3. **INMS/UVIS + DSMC emulator + NPE.** Reasons: amortized joint inference of vent parameters across all passes; uncertainty-calibrated. Risk: overconfident posteriors, so use ensembles and SBC.
4. **JWST NIRSpec IFU (Europa, Enceladus, Ganymede, Callisto) + autoencoder/NMF + injection-recovery.** Reasons: public cubes and an existing factorization baseline to compare against. Risk: photometric-geometry and instrument artefacts (for example NIRSpec IFU "wiggles") get learned as components; control moons expose that.
5. **Galileo MAG + surrogate-based plume likelihood.** Reasons: few passes, but a physics-based emulator makes systematic Bayesian model comparison (plume versus no plume) cheap. Risk: MHD model error dominates.
- Cleaves-style random forest on mass spectra is best reserved for MASPEX-like instruments with a matching lab library. It is not recommended for CDA until a speed-matched analogue library exists.

### Gaps
- Dataset sizes (CDA total spectra count, RPWS plume-pass count) were not verified in this pass.
- NASA FDL reports on icy moons: none were found in this pass.
