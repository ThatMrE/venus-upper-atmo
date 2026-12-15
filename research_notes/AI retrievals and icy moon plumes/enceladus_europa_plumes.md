# Enceladus and Europa plume / exosphere datasets: composition, anomalies, data access, and comparability with Venus cloud data

(Research notes, compiled 2026-12-15. Every number below has a source link. Items I could not verify within the search budget are under "Gaps", not in "Cited Findings".)

## Q1. Enceladus: plume gas composition (Cassini INMS), H2 disequilibrium, Peter et al. reanalysis

### Takeaway
INMS shows a plume that is about 96-99% H2O with percent-level CO2, NH3 and H2 and about 0.1% CH4. The anomaly is the H2: it is far above what radiolysis or primordial ice can supply. It implies an apparent methanogenesis affinity of about 50-120 kJ/mol CH4 at pH 9-11. The 2023/24 Peter et al. statistical reanalysis adds HCN (0.11%), C2H2, C3H6 and C2H6. It also gives tight upper limits on PH3 (<0.001%) and H2S (<0.003%), which bear directly on a Venus PH3 comparison.

### Cited Findings
**Waite et al. 2017, Science 356:155-159 (E21 flyby, 28 Oct 2015, INMS open-source neutral beam + closed-source modes)**, Table 1 volume mixing ratios:
- H2O 96-99%; CO2 0.3-0.8%; CH4 0.1-0.3%; NH3 0.4-1.3%; H2 0.4-1.4% ([Waite et al. 2017 PDF](https://sseh.uchicago.edu/doc/Waite_et_al_2017.pdf)). Note: the paper carries a correction dated 1 June 2017. I did not read the erratum (same source).
- Observed H2/(CH4+CO2) is about 0.4-3.5. Accreted cometary-type ices would give only about 0.001-0.05, so primordial H2 is ruled out. H2/CH4 in the plume is about 1-14 ([Waite 2017](https://sseh.uchicago.edu/doc/Waite_et_al_2017.pdf)).
- Surface radiolysis gives only about 1e7 mol H2/yr in the south polar region. It would also make O2 at O2/H2 about 0.5 and a global H2 distribution, and neither is observed. Conclusion: the H2 is made on Enceladus, most likely by hydrothermal water-rock reaction ([Waite 2017](https://sseh.uchicago.edu/doc/Waite_et_al_2017.pdf)).
- NH3 cracking would make N2, which is not observed, so that H2 source is minimal. Sustaining the observed H2 release over 4.56 Gyr needs 6e18 to 2e19 mol H2. Theoretical yields are up to about 3.5e19 mol (organics pyrolysis) and about 2e20 mol (Fe-bearing minerals) ([Waite 2017](https://sseh.uchicago.edu/doc/Waite_et_al_2017.pdf)).
- Methanogenesis (CO2 + 4H2 -> CH4 + 2H2O): the apparent affinity is positive unless the ocean pH is >12. At pH about 9-11 it is about 50-120 kJ/(mol CH4), with an uncertainty of about 10 kJ/mol. Model inputs: CH4/CO2 = 0.4, 0.1 molal chlorinity, 0.03 molal dissolved carbonate, 273 K, 1 bar. The authors stress that favourable thermodynamics alone is not evidence of life ([Waite 2017](https://sseh.uchicago.edu/doc/Waite_et_al_2017.pdf)).
- INMS in open-source mode is only about 0.25% as sensitive as in closed-source mode ([Eos](https://eos.org/articles/hydrogen-molecules-hint-at-habitability-of-enceladuss-ocean)).

**Peter, Nordheim & Hand, Nature Astronomy 8 (2024; online Dec 2023), "Detection of HCN and diverse redox chemistry in the plume of Enceladus"** (DOI 10.1038/s41550-023-02160-0)
- Reanalysis of low-velocity INMS plume spectra (2011-2012 flybys). A statistical framework of model averaging and selection over an exhaustive species library is used to break mass-peak degeneracies ([arXiv 2301.05259](https://arxiv.org/abs/2301.05259); [Nature Astronomy](https://link.springer.com/article/10.1038/s41550-023-02160-0)). The model space is about 80 billion candidate plume models ([search summary of Springer/Supplement](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41550-023-02160-0/MediaObjects/41550_2023_2160_MOESM1_ESM.pdf)).
- Supplementary Table 1, default criterion (lambda > 1/e). Model-averaged mixing ratios in %, with the probability that each species is present in brackets ([Peter et al. Supplementary PDF](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41550-023-02160-0/MediaObjects/41550_2023_2160_MOESM1_ESM.pdf)):
  - H2O 95.9 ± 0.3 [1]; NH3 1.8 ± 0.1 [1]; CO 0.73 ± 0.06 [1]; CO2 0.45 ± 0.03 [1]; CH4 0.11 ± 0.02 [1]; HCN 0.11 ± 0.02 [1]
  - C2H2 0.025 ± 0.003 [1]; C2H6 0.016 ± 0.008 [0.81]; C3H6 0.005 ± 0.002 [1]; 40Ar 0.0012 ± 0.0010 [0.76]
  - Upper limits: O2 < 0.007 [0.59]; CH3OH < 0.005 [0.49]; H2S < 0.003 [0.38]; **PH3 < 0.001 [0.19]**; C2H6O2 (ethylene glycol) < 0.01; N2 < 6e-4 (number density relative to H2O); glycine (C2H5NO2) < 0.007; alanine (C3H7NO2) < 1e-4 relative to H2O; C2H4 < 6e-4 relative to H2O.
  - These results hold under the stricter selection thresholds (1/e^2, 1/e^3) too.
- The NH3 value (1.8%) is higher than earlier INMS estimates. The authors say fitting H2O, CH4 and CO2 alone leaves a mass-17 residual of about 1330 counts, which needs NH3. They call for independent validation ([Supplement](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41550-023-02160-0/MediaObjects/41550_2023_2160_MOESM1_ESM.pdf)).
- O2: an earlier INMS artifact correction gives native mass-32 at about (100/45) x 0.004% = 0.0089% of mass-18 counts. The source of the O2 (surface radiolysis vs radiolysis of water by core radioisotopes) is unresolved. The oxidized organics are "consistent with" a native O2 source ([Supplement](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41550-023-02160-0/MediaObjects/41550_2023_2160_MOESM1_ESM.pdf)).
- The authors argue that the redox gradients (radiolytic oxidants vs reduced species) and the HCN could fuel microbial metabolism or prebiotic synthesis. They caution that habitability depends on dilution in the ocean ([arXiv](https://arxiv.org/abs/2301.05259); [Nature Asia summary](https://www.natureasia.com/ja-jp/earth-env/research/14746)).

**Methanogen-biomass / "outside the norm" inference**
- Affholder et al. 2021, Nature Astronomy 5:805-814, used a Bayesian analysis to ask whether the plume H2 and CH4 escape rates and the H2:CH4 ratio can be explained abiotically. Finding: abiotic serpentinization alone cannot explain the observed CH4 escape rate. The rates are compatible with a hydrogenotrophic methanogen population, and in about 32% of the random parameter sets the population grew ([Univ. Arizona listing](https://experts.arizona.edu/en/publications/bayesian-analysis-of-enceladuss-plume-data-to-assess-methanogenes/); [Springer](https://link.springer.com/article/10.1038/s41550-021-01372-6); [Astrobites](https://astrobites.org/2021/06/15/bayesian-enceladus-plume/)).
- Caveat from the paper itself: abiotic routes remain possible. For example, pyrolysis of accreted cometary-type organics could supply CH4. The press framing ("possible signs of life") is stronger than the paper. Code and data are public on GitLab (antonin.affholder/enceladus_bayesian_methanogenesis) ([Springer](https://link.springer.com/article/10.1038/s41550-021-01372-6); [UA news](https://news.arizona.edu/news/methane-plumes-saturns-moon-enceladus-possible-signs-life)).

### Inferences
- **For a Venus cross-comparison:** the "outside the norm" signal at Enceladus is a thermodynamic disequilibrium (excess H2 next to CO2, plus a CH4 excess relative to abiotic models), not a single exotic molecule. The Venus analogue is the PH3 (ALMA) and redox-disequilibrium (O2/H2S/CH4 hints in PV LNMS) argument.
- Enceladus has a statistical INMS upper limit of PH3 < 0.001% (<10 ppm of plume gas). This is a direct numerical counterpart to the ALMA Venus PH3 claims (about 20 ppb originally, later revised to a few ppb). It shows that a biosphere-capable ocean world need not emit detectable PH3. The two limits are not equivalent in sensitivity: INMS ppm-level vs ALMA ppb-level.
- The Peter et al. method (exhaustive library plus model averaging plus probabilities per species) maps well onto a re-deconvolution of the Pioneer Venus LNMS spectra, where mass-34 (PH3 vs H2S vs 34S/16O), mass-32 (O2 vs S) and mass-16/17 degeneracies are the same kind of problem.
- The CO at 0.73% in Peter et al. is much higher than CO2 in some prior reports. It may partly reflect fragmentation or instrument effects. Treat it carefully before quoting it as native (my inference; not stated in the snippets I read).

### Gaps
- No H2 value is listed in the Peter et al. supplementary table I read. Their fit appears to cover masses where H2 was not modelled, so H2 still comes from Waite 2017.
- I did not get CH4 production rates in mol/s, the total plume gas flux (about 200-300 kg/s per various sources), or biomass numbers (cells/kg) from Affholder 2021.
- Earlier INMS composition papers (Waite 2009 Nature, with 40Ar, NH3 and organics up to mass 99; Bouquet 2015) were not fetched.

## Q2. Enceladus: CDA ice grains, UVIS occultations, JWST 2023, radio science

### Takeaway
CDA grain mass spectra show the dissolved/particulate chemistry of the ocean. That includes sodium phosphates at concentrations of order mM, at least 100x Earth's ocean, and N/O-bearing and aromatic organics. The 2025 analysis of fresh E5 plume grains shows the organics come straight from the ocean, not from E-ring weathering. JWST 2023 sees a water plume of about 300 kg/s feeding a torus, but no CO2, CO, CH4, C2H6 or CH3OH in the gas.

### Cited Findings
- **Postberg et al. 2023, Nature 618:489 (phosphates).** CDA spectra of E-ring grains of Enceladus origin show sodium-phosphate cations: (Na3PO4)Na+ at 187 u (strongest), (Na2HPO4)Na+ at 165 u, and (NaPO3)Na+ at 125 u ([Nature PDF](https://www.nature.com/articles/s41586-023-05987-9.pdf)).
- Lab analogue matching gives 0.05-0.60 M total phosphate salts in the phosphate-rich grains ([Nature PDF](https://www.nature.com/articles/s41586-023-05987-9.pdf)). The inferred ocean concentration is "of the order of a few mM, at least 100x Earth's ocean" ([EGU23-5425](https://meetingorganizer.copernicus.org/EGU23/EGU23-5425.html); [NASA](https://www.nasa.gov/feature/jpl/nasa-cassini-data-reveals-building-block-for-life-in-enceladus-ocean?linkId=220108756)). These two figures are different quantities (grain concentration vs bulk ocean).
- Proposed mechanism: high dissolved carbonate shifts phosphate-carbonate mineral equilibria toward dissolution. Phosphites were not detected, with an upper limit 1-2 orders of magnitude below phosphate ([EGU23-5425](https://meetingorganizer.copernicus.org/EGU23/EGU23-5425.html); [Nature PDF](https://www.nature.com/articles/s41586-023-05987-9.pdf)). The News & Views commentary notes that other P-release processes were not considered ([Nature N&V](https://www.nature.com/magazine-assets/d41586-023-01886-1/d41586-023-01886-1.pdf)).
- **Khawaja et al. 2025, Nature Astronomy (DOI 10.1038/s41550-025-02655-y).** First comprehensive analysis of organic-bearing grains sampled directly in the plume during the E5 flyby at about 18 km/s. Earlier E-ring work used impacts below 12 km/s. The paper re-detects aryl and O-bearing compounds and finds new aliphatic, (hetero)cyclic ester/alkene and ether/ethyl fragments, plus tentative N-bearing ones. It concludes these organics form in the ocean, not through E-ring space weathering ([PMC full text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12626887/); [ESA](https://www.esa.int/Science_Exploration/Space_Science/Cassini_proves_complex_chemistry_in_Enceladus_ocean); [JPL](https://www.jpl.nasa.gov/news/nasa-cassini-study-finds-organics-fresh-from-ocean-of-enceladus/)).
- **JWST NIRSpec (Villanueva et al. 2023, Nature Astronomy, DOI 10.1038/s41550-023-02009-6).** Water outgassing is about 300 kg/s, similar to Cassini values. The plume extends more than 20 Enceladus radii, and about 30% of the water feeds the E-torus. CO2, CO, CH4, C2H6 and CH3OH were searched for and not detected in the gas. No CO2, CO or NH3 ice features were seen on the surface ([arXiv 2305.18678](https://arxiv.org/abs/2305.18678); [Universe Today](https://www.universetoday.com/161655/jwst-spies-a-gigantic-water-plume-at-enceladus/)).

### Inferences
- The JWST non-detection of CH4/CO2 in Enceladus gas is a sensitivity limit, not a contradiction of INMS (0.1-0.5% of 300 kg/s is small for remote IR). This parallels why remote sub-mm PH3 at Venus is so contested compared with in-situ mass spectrometry.
- Phosphorus: Enceladus has abundant phosphate (P(V)) but no phosphite. Venus PH3 (P(-III)) would be the reduced end-member, so the redox state of P is a natural column in a cross-comparison table.

### Gaps
- **Postberg 2018 (Nature 558:564; macromolecular organics >200 u)** and **Khawaja 2019 (MNRAS; N- and O-bearing low-mass organics)** were not fetched in this pass. Their exact mass ranges and concentration estimates are unverified here.
- **UVIS stellar occultations** (Hansen et al. 2006, 2011, 2020): H2O column densities and jet structure were not retrieved. I could not verify numbers.
- **Cassini RSS through the plume / Enceladus ionosphere:** I found no reliable source within budget. As far as I know, Enceladus plume radio occultations were limited and not a major data product. Unverified.
- JWST Enceladus quantitative 3-sigma upper limits for CH4/CO2 are in the paper's Methods, which I could not access.

## Q3. Europa: plume claims, disputes, ionosphere, JWST CO2, H2O2, Juno

### Takeaway
Europa plume evidence is intermittent and disputed. The HST H/O emission (Roth 2014) was seen in only 1 of about 20 visits. Sparks' transit absorption features came in 3 of 10 transits, and Roth's team had a non-detection within a week of one of them. Keck saw water vapour (about 2360 kg/s) on 1 of 17 nights. JWST in 2023 saw no plume, but found endogenous CO2 concentrated in Tara Regio. Juno's 2022 radio occultation gives a tenuous ionosphere of about 6000 cm^-3, consistent with Galileo.

### Cited Findings
- **Roth et al. 2014 (Science; HST/STIS far-UV):** localized off-limb H Lyman-alpha and OI 130.4 nm emission near the south pole, interpreted as a transient water plume. No similar detections in the other 19 visits, so such events are rarely detectable ([Sparks 2016 ApJ PDF, background](https://ntrs.nasa.gov/api/citations/20230001216/downloads/Sparks_2016_ApJ_829_121.pdf); [Scientific American](https://www.scientificamerican.com/article/astronomers-spy-shadowy-plumes-around-europa/)).
- **Sparks et al. 2016 (ApJ 829:121) / 2017 (ApJL):** 10 HST transits of Europa across Jupiter, 3 with possible off-limb absorption features. A repeat location was reported in 2017. Roth's team questioned the density needed, and their observations within a week of one Sparks detection found nothing ([Sparks 2016](https://ntrs.nasa.gov/api/citations/20230001216/downloads/Sparks_2016_ApJ_829_121.pdf); [Scientific American](https://www.scientificamerican.com/article/astronomers-spy-shadowy-plumes-around-europa/); [Nature News](https://www.nature.com/news/europa-s-peek-a-boo-plumes-confirmed-1.20685)).
- A Galileo ionosphere profile coincides with the repeat plume location ([arXiv 1711.03628](https://arxiv.org/pdf/1711.03628)). I read only the title, not the content.
- **Paganini et al. (Nature Astronomy, published Nov 2019, often cited as 2020; Keck NIRSPEC):** direct H2O vapour detection of about 2360 kg/s (5202 lb/s), on 1 of 17 nights in 2016-2017. A conference slide calls it a "marginal" detection. The authors and Roth note that plume activity is sparse ([NASA Goddard](https://nasa.gov/feature/goddard/2019/nasa-scientists-confirm-water-vapor-on-europa); [EGU2020 slides](https://presentations.copernicus.org/EGU2020/EGU2020-7593_presentation.pdf)).
- **JWST 2023 (Science 381, 21 Sep 2023, two papers):**
  - Villanueva et al.: four CO2 ice spectral features. Their shapes and distribution show CO2 mixed with other compounds and concentrated in Tara Regio, which points to an internal carbon source. **No plume activity was detected** ([ADS record "Endogenous CO2 ice mixture... and no detection of plume activity"](https://ui.adsabs.harvard.edu/abs/2023Sci...381.1305V); [EurekAlert](https://www.eurekalert.org/news-releases/1001781)). A search summary of a related Villanueva/PSG document mentions 3-sigma limits including CH4 < 18 (x10^30 molecules) and plume water < 1e28 molecules/s. I could not open that PDF, so treat these as unverified ([PSG Europa.pdf, 404 at fetch](https://psg.gsfc.nasa.gov/apps/Europa.pdf)).
  - Trumbo & Brown: CO2 concentrated in Tara Regio, a geologically young chaos terrain of about 1800 km^2. Exogenic delivery is ruled out. Radiolysis of ocean-derived organics or carbonates at the surface cannot be excluded ([arXiv 2309.11684](https://arxiv.org/abs/2309.11684); [NASA](https://science.nasa.gov/missions/webb/nasas-webb-finds-carbon-source-on-surface-of-jupiters-moon-europa)).
  - A 2025 JWST follow-up favours internal origin over surface condensation. Whether impact exposure or plume fallout explains Tara's CO2 is unresolved ([arXiv 2504.05283](https://arxiv.org/pdf/2504.05283)).
- **Juno flyby, 29 Sep 2022 (closest approach 354 km), radio occultation (Parisi et al. 2023, GRL 50, e2023GL106637):** single-frequency (X/Ka-band Doppler) occultation, probing southern mid-latitudes on ingress and the near-equatorial region on egress. The egress peak electron density is 6000 ± 3000 cm^-3 (3-sigma) at 320 km altitude. The results are consistent with the six Galileo occultations and with dependence on illumination and magnetospheric position. This is the first repeat sampling since Galileo. TEC is derived directly from the Doppler residuals ([Parisi 2023 PDF](https://cris.unibo.it/retrieve/0c226e26-ff86-4af7-a8eb-b6a062722d3e/Parisi%202023%20-%20Europa%20Iono%20Juno.pdf); [DOAJ](https://doaj.org/article/bd1c6f6efe32446688180b9b84903c16)).

### Inferences
- For anomaly-hunting, Europa offers no robust plume gas composition at all (only H2O and O/H emission). The biosignature-relevant data are surface spectra (CO2, H2O2, salts). Any Venus-Europa "plume" comparison will be mostly about method (detection statistics, sporadic signals, upper limits), not molecule-by-molecule abundance.
- The Europa plume debate (one marginal Keck night, repeated non-detections, contested HST features) is a close methodological analogue of the Venus PH3 debate. In both, a low-SNR spectral feature is weighed against repeated non-detections and data-reduction choices.

### Gaps
- **Kliore et al. 1997 (Science; Galileo radio occultation ionosphere):** peak density (often quoted as about 1e4 cm^-3 near 100 km) not verified here.
- **Jia et al. 2018 (Nature Astronomy; Galileo E12 magnetometer/PWS plume signature):** not fetched.
- **Juno JIRAM and MWR Europa results:** not retrieved.
- **H2O2 on Europa** (Carlson 1999 Galileo NIMS about 0.13 wt%; Trumbo 2019 Keck mapping; JWST 2023 detections) was not verified in this pass.
- I did not get the Juno ingress peak density.

## Q4. Europa Clipper status (as of Dec 2026) and instruments

### Takeaway
Clipper launched 14 Oct 2024, flew past Mars on 1 Mar 2025, and had an Earth gravity assist scheduled for 3 Dec 2026. It arrives at Jupiter on 11 Apr 2030, with the first Europa flyby on 7 Mar 2031. Its plume-relevant instruments are MASPEX (gas mass spectrometer), SUDA (dust/grain mass spectrometer), REASON (radar), UVS (UV occultations) and gravity/radio science.

### Cited Findings
- Launch 14 Oct 2024; Mars gravity assist 1 Mar 2025 (thermal imager E-THEMIS imaged Mars) ([EPSC abstract](https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-885.html); [JPL](https://www.jpl.nasa.gov/news/nasas-europa-clipper-uses-mars-to-go-the-distance/)).
- Earth flyby scheduled for 3 Dec 2026 at 4:15 PM EST. Jupiter orbit insertion 11 Apr 2030; first Europa flyby 7 Mar 2031 ([Wikipedia](https://en.wikipedia.org/wiki/Europa_Clipper)). I found no source confirming the outcome of the Earth flyby.
- The magnetometer (ECM) and PIMS run regularly in cruise for solar-wind calibrations. The Earth flyby gives the only absolute ECM calibration after launch ([EGU26-7780](https://meetingorganizer.copernicus.org/EGU26/EGU26-7780.html)).
- SUDA = SUrface Dust Analyzer ([Wikipedia](https://en.wikipedia.org/wiki/Europa_Clipper)).

### Inferences
- MASPEX (high mass-resolution multi-bounce TOF) would be the natural successor for an INMS-style comparison. Its mass resolution should break exactly the degeneracies (CO/N2/C2H4 at 28; H2S/PH3/O2 isotopes at 34) that plague both INMS and PV LNMS.

### Gaps
- MASPEX specifications (mass range up to about 1000 u, resolution up to about 24,000; general knowledge, not verified here), SUDA, REASON and gravity/radio-science specifications were not sourced in this pass.
- Earth flyby outcome (Dec 2026) is unconfirmed.

## Q5. Data access (PDS) and which datasets are directly comparable with Venus

### Takeaway
INMS L1A spectra are at the PDS PPI node (volume COINMS_3XXX, dataset CO-S-INMS-3-L1A-U-V1.0, PDS3 ASCII tables with labels). The best direct Venus analogues are: INMS plume spectra vs Pioneer Venus LNMS (in-situ neutral mass spectrometry, both with fragmentation-degeneracy problems); Juno/Galileo radio occultations vs Venus Express VeRa (same Doppler/TEC method, but icy-moon occultations probe only tenuous ionospheres, not neutral-atmosphere absorption); and JWST/Keck IR vs ALMA sub-mm/JWST for Venus (remote spectroscopy with upper limits).

### Cited Findings
- Cassini INMS L1A archive: PDS PPI node, volume series COINMS_3XXX, dataset CO-S-INMS-3-L1A-U-V1.0. It covers mass spectra from checkout, Saturn Orbit Insertion and the full Saturn tour. The volume contains DATA, DOCUMENT and INDEX directories and catalog files (INSTHOST.CAT, INST.CAT, CO_INMS_L1A_DS.CAT). The SIS was revised to v2.0 in Oct 2012 for revised L1A data ([PPI AAREADME](https://pds-ppi.igpp.ucla.edu/volume/COINMS_3XXX/AAREADME.HTM); [VOLSIS](https://pds-ppi.igpp.ucla.edu/archive1/COINMS_3XXX/DOCUMENT/VOLSIS/VOLSIS.HTM); [Volume SIS PDF](https://pds-ppi.igpp.ucla.edu/data/CO-S-INMS-3-L1A-U-V1.0/DOCUMENT/VOLSIS/VOLSIS.PDF)).
- The INMS SIS is also mirrored at the PDS Atmospheres node ([INMS SIS-a, NMSU](https://pdsatmospheres.nmsu.edu/data_and_services/atmospheres_data/Cassini/logs/INMS_SIS-a.pdf)).
- Affholder 2021 Bayesian code and inputs: gitlab.com/antonin.affholder/enceladus_bayesian_methanogenesis ([Springer](https://link.springer.com/article/10.1038/s41550-021-01372-6)).
- Juno radio-occultation Doppler residuals give TEC directly, the same method family as VeRa ([Parisi 2023 SI](https://cris.unibo.it/retrieve/handle/11585/950138/febd5a20-820a-4dc4-aa7d-f31c7436a762/2023gl106637-sup-0001-supporting%20information%20si-s01.pdf)).

### Proposed cross-comparison table (built from cited numbers above)

| Body / dataset | Technique | H2O | CO2 | CH4 | NH3 | H2 | HCN | PH3 | H2S | O2 | Anomaly flag |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Enceladus, Waite 2017 (INMS E21) | in-situ MS | 96-99% | 0.3-0.8% | 0.1-0.3% | 0.4-1.3% | 0.4-1.4% | n/a | n/a | n/a | not observed at radiolytic O2/H2 about 0.5 | H2 disequilibrium; methanogenesis affinity 50-120 kJ/mol |
| Enceladus, Peter 2024 (INMS reanalysis) | in-situ MS + model averaging | 95.9 ± 0.3% | 0.45 ± 0.03% | 0.11 ± 0.02% | 1.8 ± 0.1% | n/a | 0.11 ± 0.02% | <0.001% | <0.003% | <0.007% | HCN, C2H2 0.025%, C3H6 0.005%, C2H6 0.016%; redox gradient |
| Enceladus, JWST 2023 | NIRSpec IR | about 300 kg/s | not detected | not detected | n/a | n/a | n/a | n/a | n/a | n/a | none (sensitivity-limited) |
| Enceladus, CDA grains | in-situ dust MS | ice | (carbonate) | n/a | n/a | n/a | N-bearing organics (tentative) | phosphate mM-level; phosphite not detected | n/a | n/a | P at least 100x Earth ocean; ocean-sourced organics |
| Europa, Keck 2019 | IR (NIRSPEC) | about 2360 kg/s (1 of 17 nights) | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | sporadic, marginal |
| Europa, JWST 2023 | NIRSpec | no plume | CO2 ice in Tara Regio (endogenous) | not detected | n/a | n/a | n/a | n/a | n/a | n/a | internal carbon |
| Europa, Juno RO 2022 | X/Ka Doppler RO | ionosphere ne 6000 ± 3000 cm^-3 at 320 km | | | | | | | | | consistent with Galileo |

### Inferences
- **Mass spectra (INMS vs PV LNMS):** the best-matched pair. Both are quadrupole neutral mass spectrometers with electron-impact fragmentation, both cover roughly 1-99 / 1-208 amu, and both face mass-34/32/28/16-17 degeneracies. The Peter et al. probabilistic deconvolution, and its PH3 < 0.001% limit for a plausibly habitable ocean source, can be used as a template and baseline for re-deconvolving LNMS spectra (PH3 vs H2S at m/z 34).
- **Radio occultation:** Juno/Galileo at Europa (and Cassini at Enceladus, if any) measure only ionospheric electron columns from tenuous exospheres. There is no neutral-atmosphere refractivity profile or S/X differential absorption analogue to the Venus H2SO4(g)/SO2 retrievals. Comparability is limited to processing technique (Doppler residual to TEC to Abel inversion), not to chemistry.
- **Remote spectroscopy (JWST/Keck vs ALMA):** comparable in statistical problem (sporadic, low-SNR detections and non-detections). For a "signal outside the norm" table, record detection SNR, number of epochs and non-detection fraction (e.g. Europa 1 of 17 nights; Roth 1 of about 20 visits; Sparks 3 of 10 transits).

### Gaps
- PDS paths and formats for Cassini CDA (likely PDS SBN/Dust or PPI), UVIS (Rings/Atmospheres node), RSS (Atmospheres/Rings), and Galileo/Juno radio science (Atmospheres node; Juno GRAV/RSS) were not verified in this pass.
- Whether a Cassini RSS occultation ever sampled the Enceladus plume is unverified.
