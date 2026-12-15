# AI/ML packages for exoplanet atmosphere retrieval and biosignature detection (2023-2026), judged for Solar System (Venus) datasets

Research date: 2026-12-15. Method note: GitHub (web and API) was blocked from this research environment (HTTP 403), so repository existence was verified through PyPI package metadata (queried live via the PyPI JSON API on 2026-12-15) or through the paper/abstract that states the URL. Repos not confirmed either way are flagged.

## Q1. Which ML retrieval frameworks exist, and which are actively maintained in 2025-2026?

### Takeaway
The field has converged on simulation-based inference (SBI): neural posterior estimation (NPE) with normalizing flows, and since 2024 flow matching (FMPE) and transformer-conditioned flows. Only a few are installable, maintained packages (FlopPITy; plus classical retrieval codes TauREx 3, petitRADTRANS, pyratbay, PICASO, PLATON that act as forward models). Most "ML retrievals" are paper code tied to one forward model and to exoplanet transmission/emission spectra. None is designed to ingest radio-occultation attenuation, mass spectra or interferometric visibilities.

### Cited Findings

**Inventory table (verified facts only; blanks = not found)**

| Tool | Year / status | Authors / institution | Repo / install | License | Method | Input expected | Validation |
|---|---|---|---|---|---|---|---|
| FlopPITy ("normalising Flow exoPlanet Parameter Inference Toolkyt") | Paper A&A 2024 (peer-reviewed); PyPI v0.6.2 released 2026-12-01, so actively maintained | Francisco Ardévol Martínez (PyPI author email at amnh.org, American Museum of Natural History) | `pip install floppity` ([PyPI](https://pypi.org/project/floppity/)); GitHub URL not confirmable (GitHub blocked) | BSD-3-Clause ([PyPI](https://pypi.org/project/floppity/)) | NPE (normalizing flows), sequential, aimed at making self-consistent (expensive) forward models feasible ([A&A 2024](https://www.aanda.org/articles/aa/full_html/2024/01/aa48367-23/aa48367-23.html)) | Exoplanet spectra | Coverage plots close to diagonal, possible slight overconfidence in the tails at high credibility ([arXiv 2401.04168](https://arxiv.org/pdf/2401.04168)) |
| Vasist et al. NPE retrieval | A&A 2023 (peer-reviewed) | Univ. of Liège group | not verified | not verified | Amortized NPE (conditional normalizing flow), trained once then "quasi-instantaneous" retrievals over several observations; benchmarked against MultiNest ([A&A 2023](https://www.aanda.org/articles/aa/full_html/2023/04/aa45263-22/aa45263-22.html)) | Exoplanet emission spectra | Peer reviewed; follow-on 2025 Liège PhD thesis argues nested sampling may give overconfident posteriors while NPE posteriors were valid and somewhat broader ([ULiège thesis](https://orbi.uliege.be/handle/2268/331545)) |
| Ariel Data Challenge 2023 winner (AstroAI) | Preprint 2023 (arXiv 2309.09337), later Springer book chapter | Aubin, Cuesta-Lazaro, Tregidga, Garraffo, Gordon, López-Morales, Hargreaves et al., Center for Astrophysics, Harvard & Smithsonian; Viaña (MIT) | No repo linked on arXiv page | n/a | Normalizing-flow SBI; won among 293 competitors; authors say the challenge metric should be reconsidered and propose an alternative model with higher potential ([arXiv 2309.09337](https://arxiv.org/abs/2309.09337); [Springer chapter](https://link.springer.com/chapter/10.1007/978-3-031-74643-7_10)) | Ariel-simulated transmission spectra | Simulated data only |
| FMPE + importance sampling (Gebhard et al.) | A&A 693, A42 (2025), peer-reviewed; preprint arXiv 2410.21477; precursor AAAI workshop arXiv 2312.08295 | Gebhard et al. (MPI Intelligent Systems / ETH group, affiliation not re-verified here) | not verified | n/a | Flow matching posterior estimation, noise-level conditioned, importance sampling to correct ML posteriors and compute Bayesian evidence; FMPE trains ~3x faster than NPE; with IS both beat nested sampling in accuracy and simulation efficiency ([arXiv 2410.21477](https://arxiv.org/html/2410.21477v1); [arXiv 2312.08295](https://arxiv.org/pdf/2312.08295)) | Exoplanet emission spectra | Performs on par with nested sampling across noise levels on simulated data ([arXiv 2410.21477](https://arxiv.org/html/2410.21477v1)) |
| NEXONN (in NEXOTRANS) | Preprint arXiv 2611.23818, Nov 2026 (not peer reviewed) | Khan, Majumdar, Patra, Deka, Dewan, Ghosh, Meena | No repo listed | n/a | Transformer-conditioned normalizing flow NPE, trained with PandExo JWST noise ([arXiv 2611.23818](https://arxiv.org/abs/2611.23818)) | JWST transmission spectra, 0.6-12 µm | WASP-39b: C/O 0.82 vs 0.80 (PyMultiNest), [M/H] 1.13 vs 1.19; mean posterior overlap 80.32% on simulated MIRI/LRS; "parameter-dependent differences" ([arXiv 2611.23818](https://arxiv.org/abs/2611.23818)); good aggregate coverage does not establish calibration per parameter or on real JWST data ([search summary of arXiv 2611.23818](https://arxiv.org/pdf/2611.23818)) |
| Exoformer | A&A 2026 (peer-reviewed) | not captured | not verified | n/a | Transformer that produces informative priors for a subsequent Bayesian retrieval (accelerator, not replacement) ([A&A 2026](https://www.aanda.org/articles/aa/full_html/2026/05/aa58264-25/aa58264-25.html)) | Hot-Jupiter transmission spectra | Comparable to TauREx with slightly lower accuracy; fails to fit all features of WASP-39b and WASP-17b JWST spectra because molecules/processes are absent from its training ([A&A 2026](https://www.aanda.org/articles/aa/pdf/2026/05/aa58264-25.pdf)) |
| ExoMDN (interiors, not atmospheres) | A&A 676, A106 (2023), peer-reviewed | Baumeister & Tosi (DLR / TU Berlin) | https://github.com/philippbaumeister/ExoMDN (URL stated in paper; not on PyPI) ([ar5iv 2306.09002](https://ar5iv.labs.arxiv.org/html/2306.09002)) | not verified | Mixture density network; trained on ~5.6 million synthetic planets; full joint posterior in <1 s on CPU ([ADS](https://ui.adsabs.harvard.edu/abs/2023A%26A...676A.106B)) | Mass, radius, Teq (optionally Love number k2) | Applied to 22 exoplanets ([ar5iv](https://ar5iv.labs.arxiv.org/html/2306.09002)) |
| INARA (rocky-planet BNN) | Dataset of ~3.1 million synthetic systems from NASA PSG, Venus-like to Mars-like rocky planets ([Bayesian DL report](https://static1.squarespace.com/static/5b3ca159710699a5690b4022/t/67e4039ca942f55458b9a63f/1742996383599/Bayesian+Deep+Learning+for+Exoplanet+Atmospheric+Retrieval.pdf)) | NASA FDL-related | not verified | n/a | Bayesian deep learning | PSG spectra | Synthetic only |
| ML-ready retrieval dataset | ApJS 2025 (peer-reviewed) ([IOPscience](https://iopscience.iop.org/article/10.3847/1538-4365/adb03a)) | not captured | n/a | n/a | Training dataset, not a tool | Exoplanet spectra | n/a |
| Quantum extreme learning machine retrieval | Preprint arXiv 2509.03617 (2025) ([arXiv](https://arxiv.org/pdf/2509.03617)) | not captured | n/a | n/a | Quantum ELM | Exoplanet spectra | Exploratory |

**Forward-model / classical retrieval codes that ML retrievals wrap (maintenance verified via PyPI, 2026-12-15)**
- TauREx 3: PyPI `taurex` v3.4.0 released 2026-11-05, BSD-3 license, repo github.com/ucl-exoplanets/taurex3, docs taurex3.readthedocs.io ([PyPI](https://pypi.org/project/taurex/)). Actively maintained.
- petitRADTRANS: PyPI v3.4.0 released 2026-08-07, repo on GitLab (gitlab.com/mauricemolli/petitRADTRANS), docs petitradtrans.readthedocs.io ([PyPI](https://pypi.org/project/petitRADTRANS/)). Actively maintained.
- pyratbay: PyPI v2.1.3 released 2026-11-18, GPL-2.0, repo github.com/pcubillos/pyratbay ([PyPI](https://pypi.org/project/pyratbay/)). Actively maintained.
- PICASO: PyPI v4.1 released 2026-09-22, GPL-3.0 ([PyPI](https://pypi.org/project/picaso/)). PLATON: PyPI v7.0 released 2026-11-23, GPL-3.0 ([PyPI](https://pypi.org/project/platon/)). Exo_k (opacity handling): PyPI v1.3.2, 2026-09-04, GPL-3.0, GitLab in2p3 ([PyPI](https://pypi.org/project/exo-k/)).
- POSEIDON: the PyPI name `poseidon` belongs to an unrelated 2014 package (changhiskhan) ([PyPI](https://pypi.org/project/poseidon/)); POSEIDON the retrieval code must be installed from its own repository (URL not verifiable here, GitHub blocked).

**Ariel Data Challenges (NeurIPS)**
- 2023: won by the CfA AstroAI normalizing-flow SBI team (293 competitors) ([arXiv 2309.09337](https://arxiv.org/abs/2309.09337)).
- 2024: shifted to a data-centric task (extracting planetary signal from simulated instrument data) ([arXiv 2505.08940](https://arxiv.org/pdf/2505.08940)); a 4th-place solution used 1D and 2D polynomial fitting ([NeurIPS 2024](https://nips.cc/virtual/2024/108312)); per the 2025 competition description, the 2024 edition drew thousands of competitors yet no solution met the mission's performance thresholds ([NeurIPS 2025 competition page](https://neurips.cc/virtual/2025/competition/127727)).
- 2025 ("Methods to Extract Planetary Signals"): 1st place Jeroen Cottaar, writeup titled "Bayesian Inference, of course" ([Kaggle writeup](https://www.kaggle.com/competitions/ariel-data-challenge-2025/writeups/1st-place-solution-bayesian-inference-of-course); [NeurIPS 2025](https://neurips.cc/virtual/2025/competition/127727)). An unofficial standings snapshot (24 Sep 2025) gives scores 0.65 (1st), 0.61, 0.60 ([CLIST](https://clist.by/standings/neurips-ariel-data-challenge-2025-astronomy-intermediate-regression-multimodal-custom-metric-60473880/)); 2nd/3rd place not confirmed from official Kaggle page.
- Earlier: 1st Ariel ML challenge (2019) top-5 solutions peer-reviewed in RASTI 2023; 123 teams ([UCL Discovery](https://discovery.ucl.ac.uk/10181373/1/rzad050.pdf)). 2022 NeurIPS challenge won (regular track) by Univ. of Florida "Gators" with physically motivated feature engineering ([UF Physics](https://phys.ufl.edu/?p=26474)).

**Speed gains vs nested sampling**
- Review (Yakubu & Jude, arXiv 2606.23766, June 2026, preprint): ML retrievals cut inference from CPU-hours to seconds; ML can accelerate nested-sampling retrievals 3-8x while keeping Bayesian evidence ([arXiv 2606.23766](https://arxiv.org/abs/2606.23766)).
- Reality check: JWST/MIRI NPE retrieval of Y0 brown dwarf WISE 1738: sampling 20,469 draws took ~1 minute, but total effort including simulation generation and tuning was ~30 hours ([arXiv 2507.12264](https://arxiv.org/pdf/2507.12264)).
- FMPE trains ~3x faster than NPE ([arXiv 2410.21477](https://arxiv.org/html/2410.21477v1)).

**Applicability verdicts (exoplanet-specific ML retrieval tools: FlopPITy, Vasist NPE, ADC 2023 model, FMPE, NEXONN, Exoformer, INARA)**
- (a) VeRa two-band S/X radio occultation opacity: NO as shipped. All are trained on wavelength-binned transmission/emission spectra from specific forward models (e.g., NEXONN 0.6-12 µm JWST; Exoformer hot-Jupiter transmission) ([arXiv 2611.23818](https://arxiv.org/abs/2611.23818); [A&A 2026](https://www.aanda.org/articles/aa/full_html/2026/05/aa58264-25/aa58264-25.html)).
- (b) LNMS mass spectra: NO.
- (c) ALMA visibilities near 266.9 GHz: NO.
- Adaptation needed: only FlopPITy (SBI wrapper around a user forward model) is plausibly re-targetable, by replacing the forward model and retraining; see Q3 inferences.

### Inferences
- The reusable asset in these tools is the SBI training loop (simulate, train flow, coverage test), not the trained networks. Any trained network embeds exoplanet priors (H2/He hot atmospheres, wavelength grids) and is out-of-distribution for Venus by construction.
- The Ariel 2025 winner being an explicit Bayesian model, and the 2024 4th place using polynomial fitting, suggests that for instrument-systematics problems (analogous to ALMA bandpass ripples in the PH3 dispute), careful physical/statistical modelling still matched or beat black-box deep learning.
- POSEIDON (Univ. of Michigan / MacDonald group) is a classical nested-sampling retrieval code, not ML, per my background knowledge; unverified here.

### Gaps
- Could not verify GitHub URLs, licenses or last-commit dates for POSEIDON, ExoGAN (Zingales & Waldmann 2018), plan-net (Cobb et al. 2019), HELA (Márquez-Neila et al. 2018), Vasist et al. code, Gebhard FMPE code, Exoformer, or the ADC 2023 code, because GitHub was blocked (HTTP 403) and searches did not return repo pages. ExoGAN, plan-net and HELA are pre-2023 and I found no evidence of 2023-2026 maintenance.
- No evidence found of ML plugins built into TauREx 3 or petitRADTRANS core (they serve as simulators for external SBI). FlopPITy paper page (A&A) returned 403, so its quantitative speed-up (number of forward-model calls) was not captured.
- No general-purpose exoplanet "foundation model" for retrieval was found; the closest transformer works are NEXONN (preprint) and Exoformer (peer-reviewed).

## Q2. Which ML approaches target biosignatures or agnostic life detection?

### Takeaway
Three strands exist: (1) unsupervised anomaly detection on synthetic exoplanet spectra; (2) supervised biosignature classifiers trained on synthetic spectra of specific planets; (3) laboratory mass-spectrometry ML for agnostic molecular biosignatures (Hazen/Cleaves random forests on py-GC-MS; molecular assembly from MS). Strand 3 is the only one whose data type resembles a Venus dataset (LNMS), but it was trained on terrestrial lab samples with far richer data than LNMS.

### Cited Findings
- Forestano, Matchev, Matcheva & Unlu (arXiv 2308.07604, 2023): unsupervised anomaly detection (Local Outlier Factor, One-Class SVM) on transit spectra to flag unusual chemistry and possibly unknown biosignatures, tested on the public ABC synthetic-spectra database used in data challenges ([arXiv 2308.07604](https://arxiv.org/pdf/2308.07604)).
- arXiv 2407.19167 (2024): ML classification of low-SNR transmission spectra for biosignature potential, trained on ~10^6 synthetic TRAPPIST-1e-like spectra; uses unsupervised clustering and anomaly detection; targets CH4 or O3, treats H2O as interference ([arXiv 2407.19167](https://arxiv.org/html/2407.19167)).
- Cleaves, Hystad, Prabhu, Wong, Cody, Economon & Hazen, PNAS 2023: random forests on 3D py-GC-MS data (retention time, m/z, intensity) distinguish biotic from abiotic samples with ~90% accuracy without compound identification; discovered three populations (abiotic, living biotic, fossil biotic) ([PMC10576141](https://pmc.ncbi.nlm.nih.gov/articles/PMC10576141); [NASA Astrobiology](https://astrobiology.nasa.gov/news/machine-learning-in-the-search-for-agnostic-biosignatures/)).
- Wong, Prabhu, Cleaves, Hazen et al., PNAS 2025: extended to 141 organic-rich sedimentary rocks and Archean samples ([ORBi PDF](https://orbi.uliege.be/bitstream/2268/337660/1/2025-WongPrabhu-PNAS-Biosigs.pdf)).
- arXiv 2507.19057 (2025, preprint): ML predicts molecular assembly index from single-stage mass spectra as a tool for agnostic life detection ([arXiv 2507.19057](https://arxiv.org/pdf/2507.19057)).
- arXiv 2403.14195 (2024): population-level agnostic biosignature from spatial correlations among planets (not ML retrieval) ([arXiv 2403.14195](https://arxiv.org/html/2403.14195v1)).
- Bioverse: PyPI v1.2.0, released 2026-02-05, repo github.com/danielapai/bioverse (Apai group, Univ. of Arizona) ([PyPI](https://pypi.org/project/bioverse/)); it is a survey-simulation/hypothesis-testing framework for exoplanet populations (characterization from background knowledge, not re-verified here).

**Applicability verdicts**
- Anomaly detection (Forestano et al.): (a) possible in principle, (b) possible in principle, (c) possible in principle, because LOF/OCSVM accept any feature vector; but the "normal" training set must be rebuilt from Venus abiotic models (photochemistry + cloud microphysics forward runs). The trained exoplanet models are useless for Venus.
- TRAPPIST-1e classifier: NO for (a), (b), (c); tied to CH4/O3 transmission features.
- Cleaves/Hazen random forest: (b) only conceptually. LNMS gives single-stage unit-resolution spectra with no chromatographic dimension; the model needs retention time and was trained on terrestrial py-GC-MS. Retraining would require a lab library of Venus-relevant abiotic vs biotic samples run through an LNMS-like instrument response.
- Molecular assembly from MS (2507.19057): (b) closest conceptual match, but trained on organic molecules; LNMS spectra at 1-200 amu are dominated by CO2, N2, SO2, H2O and fragments, and the molecular-assembly concept targets complex organics; strong OOD risk.
- Bioverse: not applicable to single-planet data.

### Inferences
- For Venus, a defensible "agnostic" approach is disequilibrium/anomaly scoring against an ensemble of abiotic forward models, implemented with generic SBI (Q3) plus model-comparison (Bayes factors via importance sampling as in Gebhard et al.), rather than any pre-trained biosignature classifier.

### Gaps
- Did not find a peer-reviewed status for Forestano et al. 2308.07604 or 2407.19167 (journal versions may exist).
- Found no ML method specifically for chemical-disequilibrium biosignature detection with released code in 2023-2026.
- Found no ML work applied to Pioneer Venus LNMS data, Venus radio occultations, or the ALMA PH3 data.

## Q3. Which general SBI libraries are used for planetary/atmospheric problems and could wrap a custom forward model?

### Takeaway
sbi, LAMPE (with zuko flows), BayesFlow and swyft are all forward-model-agnostic: you supply a Python simulator and a prior, they learn a posterior. These are the realistic route to all three Venus datasets. sbi and BayesFlow are the most actively maintained in late 2026.

### Cited Findings
- sbi: PyPI v0.28.0 released 2026-12-05; source github.com/sbi-dev/sbi; docs sbi.readthedocs.io ([PyPI](https://pypi.org/project/sbi/)). `pip install sbi`. Actively maintained.
- LAMPE: PyPI v0.9.0, last release 2024-07-20; source github.com/probabilists/lampe ([PyPI](https://pypi.org/project/lampe/)). Companion flow library zuko: v1.6.0, 2026-03-10, MIT, github.com/probabilists/zuko ([PyPI](https://pypi.org/project/zuko/)). LAMPE releases have slowed since 2024.
- BayesFlow: PyPI v2.1.1 released 2026-11-24, MIT license, "Amortizing Bayesian Inference With Neural Networks" ([PyPI](https://pypi.org/project/bayesflow/)). Actively maintained.
- swyft (truncated marginal neural ratio estimation): PyPI v0.4.5, last release 2023-09-15, MIT, github.com/undark-lab/swyft ([PyPI](https://pypi.org/project/swyft/)). PyPI release stale since 2023.
- Generic flow libraries: normflows v1.7.3 (2023, MIT, JOSS) ([PyPI](https://pypi.org/project/normflows/)); nflows v0.14 (2020, MIT, stale) ([PyPI](https://pypi.org/project/nflows/)).
- Planetary/atmospheric uses: Vasist et al. NPE for exoplanet atmospheres ([A&A 2023](https://www.aanda.org/articles/aa/full_html/2023/04/aa45263-22/aa45263-22.html)); FlopPITy wrapping exoplanet forward models ([arXiv 2401.04168](https://arxiv.org/pdf/2401.04168)); NPE on exoplanet population synthesis with coverage testing ([Frontiers 2026](https://www.frontiersin.org/journals/astronomy-and-space-sciences/articles/10.3389/fspas.2026.1736938/full)).
- Forward-model surrogates are a parallel route: a neural surrogate predicting spectra from parameters can sit inside a conventional Bayesian retrieval without significant accuracy loss ([Oxford ORA](https://ora.ox.ac.uk/objects/uuid:da69233b-350a-430f-a35a-84f084bf9e12/files/srf55z913c)).

**Applicability verdicts (sbi / LAMPE+zuko / BayesFlow / swyft)**
- (a) VeRa S/X: YES with a custom simulator. Simulator = limb-path ray tracing through a parameterized Venus atmosphere (T(z), H2SO4(g)(z), SO2(z), CO2) using laboratory microwave absorptivity formalisms, plus defocusing loss and noise model, outputting S and X attenuation vs ray periapsis altitude. Parameter count is small and the forward model is cheap, so nested sampling is already feasible; SBI's gain is amortization across many occultations and built-in coverage diagnostics, not raw speed.
- (b) LNMS: YES with a custom simulator, i.e., species mixing ratios -> electron-impact fragmentation patterns (NIST-type cracking patterns) -> instrument transmission/mass-dependent sensitivity -> counts with Poisson noise, including known LNMS artifacts (e.g., inlet clogging by H2SO4 droplets is documented in the Venus literature; not re-sourced here). Mixed discrete/continuous parameters (which species are present) can be handled with mixed NPE ([arXiv 2605.13551](https://arxiv.org/pdf/2605.13551)).
- (c) ALMA: YES with a custom simulator generating spectra or visibilities: line radiative transfer for PH3 1-0 plus SO2 contamination, interferometer uv sampling, and a stochastic bandpass/baseline-ripple model. SBI could explicitly marginalize the baseline model that the polynomial-fitting debate hinged on. Visibility-level simulation is costly; working on the extracted spectrum with an explicit systematics model is the cheaper adaptation.

### Inferences
- Of the libraries, sbi (broadest algorithms: NPE, NLE, NRE, sequential variants, diagnostics) and BayesFlow (amortized, multi-dataset) best fit a many-occultation VeRa campaign. swyft's marginal ratio estimation suits low-dimensional "is PH3 abundance > 0?" questions but its PyPI release is stale.
- Because the Venus forward models are cheap and low-dimensional, the main justification for SBI is calibrated posteriors and joint marginalization of nuisance systematics, which should be stated honestly in any write-up.

### Gaps
- Licenses for sbi and LAMPE were not populated in PyPI metadata (blank field); background knowledge says sbi is Apache-2.0 and LAMPE MIT, unverified here.
- No published use of these libraries on Venus, radio occultation, or spacecraft mass spectrometry was found.

## Q4. Applications to Solar System bodies ("Solar System as exoplanet" validation)

### Takeaway
Real Solar System applications of ML retrieval are scarce and mostly outside atmospheric retrieval: Jupiter interior from Juno gravity (NeuralCMS), a Venus radiative-transfer surrogate inside a GCM, a Mars atmosphere foundation model, and synthetic Venus-like spectra in training sets. I found no ML or SBI retrieval applied to Venus, Titan, Europa or Enceladus observational data.

### Cited Findings
- NeuralCMS (A&A 2024): deep network emulating Jupiter interior models, ~1 ms per model ([A&A 2024 June](https://www.aanda.org/articles/aa/full_html/2024/06/aa50223-24/aa50223-24.html)); applied to Juno gravity data in A&A Dec 2024 ("four key structures") ([A&A 2024 Dec](https://www.aanda.org/articles/aa/full_html/2024/12/aa52383-24/aa52383-24.html)).
- Venus: an EPSC 2024 abstract replaced radiative transfer in a 3D Venus model with a recurrent neural network, >99.0% accuracy and ~10x CPU speed-up (forward modelling, not retrieval) ([EPSC2024-356](https://meetingorganizer.copernicus.org/EPSC2024/EPSC2024-356.html)).
- INARA synthetic set spans Venus-like to Mars-like rocky planets ([report PDF](https://static1.squarespace.com/static/5b3ca159710699a5690b4022/t/67e4039ca942f55458b9a63f/1742996383599/Bayesian+Deep+Learning+for+Exoplanet+Atmospheric+Retrieval.pdf)).
- Mars atmosphere foundation model (NASA, 2026): transformer "Spectral-LS" beats persistence for 24 h wind and surface-pressure forecasts (weather, not retrieval) ([NASA Science Data blog](https://science.data.nasa.gov/blog/first-steps-mars-ai-foundation-model)).

### Inferences
- A Venus SBI analysis would be among the first ML retrievals on real Venus atmospheric data; a validation step on a well-understood case (e.g., recovering the known H2SO4(g) profile from published VeRa inversions) would be needed to be credible.

### Gaps
- No ML retrieval on Titan (Cassini) or icy-moon plume (Cassini INMS) data found in 2 searches; a dedicated search on Enceladus INMS + ML is recommended.
- A search snippet mentioned a LIFE-mission study showing a simulated Venus twin can be characterized above the cloud deck at modest resolution/SNR, but the source URL could not be pinned down; unverified.
- "Solar System as exoplanet" ML validation papers (e.g., Earth/Jupiter disk-integrated spectra through NPE) were not found in this pass.

## Q5. Known limitations and expert warnings

### Takeaway
Experts consistently warn that ML posteriors are only as good as the training simulator and prior volume: they can be overconfident, coverage tests on simulations do not guarantee calibration on real data, and models fail when real spectra contain physics absent from training. Importance-sampling correction (Gebhard et al.) is the strongest available safeguard.

### Cited Findings
- Training-set dependence and OOD failure: Exoformer fails to fit all WASP-39b and WASP-17b JWST features because the molecules/processes were absent from training ([A&A 2026](https://www.aanda.org/articles/aa/pdf/2026/05/aa58264-25.pdf)).
- Overconfidence: Ariel challenge surrogate work found true values outside ML posteriors, tied to how training parameter ranges were sampled ([arXiv 2310.10521](https://arxiv.org/pdf/2310.10521)); likelihood-free CNNs with good R² still gave overly narrow posteriors ([arXiv 2203.01236](https://arxiv.org/pdf/2203.01236)); FlopPITy shows possible slight tail overconfidence ([arXiv 2401.04168](https://arxiv.org/pdf/2401.04168)).
- Calibration vs real data: NEXONN good aggregate coverage under simulation assumptions does not establish per-parameter calibration on real JWST data ([arXiv 2611.23818](https://arxiv.org/pdf/2611.23818)).
- Instrument transfer: models trained on one noise distribution need recalibration for another instrument; open challenges include interpretability, uncertainty calibration under noise, and generalization across instruments and populations ([arXiv 2606.23766](https://arxiv.org/abs/2606.23766)).
- Hidden cost: "seconds" inference excludes ~30 h of simulation and tuning in a real JWST case ([arXiv 2507.12264](https://arxiv.org/pdf/2507.12264)).
- Mitigation: importance sampling verifies/corrects ML posteriors and yields Bayesian evidence ([arXiv 2410.21477](https://arxiv.org/html/2410.21477v1)).
- Counterpoint: nested sampling itself may be overconfident, and NPE posteriors were found valid and somewhat broader ([ULiège thesis 2025](https://orbi.uliege.be/handle/2268/331545)).
- Agnostic MS biosignature accuracy (~90%) is on terrestrial test data and not validated on extraterrestrial samples ([PMC10576141](https://pmc.ncbi.nlm.nih.gov/articles/PMC10576141)).

### Inferences
- For a life-detection claim on Venus, OOD risk is acute: any "anomaly" flagged by an ML model is equally explained by a gap in the abiotic simulator (unknown chemistry, instrument artifact). Results should be reported as model-comparison evidence with explicit simulator-misspecification checks (posterior predictive checks on real data, simulation-based calibration, and importance-sampling efficiency as a misfit diagnostic).

### Gaps
- No paper directly measuring out-of-distribution coverage failure for exoplanet ML retrievals was found.
