# Candidate biosignatures for the plumes and thin atmospheres of Jupiter's and Saturn's moons (as of Dec 2026 / Jan 2027)

Source note: items marked [fetched] were confirmed with a search or page fetch in this session. Items marked [KB] are standard citations from the researcher's background knowledge. Their DOIs were not re-fetched in this session, so the report writer should spot-check them before publishing. I found no retractions of any [KB] paper listed.

## Q0. Ranked candidate list for an archival reanalysis (summary table)

### Takeaway
No single molecule is a credible stand-alone biosignature in a plume. The candidates that are strongest and that archival data can test are *patterns*: (1) a redox disequilibrium budget (H2, CO2, CH4) plus the specific co-products that different metabolisms predict, (2) organic abundance distributions in Cassini CDA ice-grain spectra (carbon-number parity of fatty acids, amino acid relative abundances), and (3) consistency checks against abiotic and lifeless control bodies. Isotopes and chirality rank high in principle, but no archival dataset can measure them for these moons.

### Cited Findings
Ranking key: A = testable now with archival public data, B = testable only in part (upper limits or consistency checks), C = needs a future instrument.

| Rank | Candidate | Why life might make it | Abiotic routes | Discriminating measurement | Archival test? | Threshold that matters |
|---|---|---|---|---|---|---|
| 1 | CH4 + H2 + CO2 disequilibrium (Enceladus) | Hydrogenotrophic methanogenesis (CO2 + 4H2 to CH4 + 2H2O) | Serpentinization, Fischer-Tropsch-type synthesis, primordial CH4 from accreted material, clathrate release | Joint fit of CH4 flux against the H2 available; co-products (acetate, NH4+) predicted by the metabolism; later, δ13C-CH4 against δ13C-CO2 | A (Cassini INMS, low-velocity flybys E14, E17, E18, E21) | Model dependent. Affholder 2021: CH4 escape rate too high for known abiotic rates, but an unknown abiotic source remains plausible |
| 2 | Fatty acid / lipid carbon-number pattern | Biology makes even-over-odd chain-length preference (C2 unit addition) and a narrow length distribution | Fischer-Tropsch and meteoritic synthesis give smooth, decaying distributions with no parity preference | Carbon-number distribution and even/odd ratio in sodiated CDA peaks | B (CDA high-mass spectra resolve a few organic families; whether it can resolve parity is doubtful) | Lab detection limits below 10 ppb for some C12 to C15 fatty acids in water (Klenner slides) |
| 3 | Amino acid relative abundance pattern | Biology enriches a few "expensive" amino acids (e.g. Glu, Asp, Leu) and departs from a thermodynamic cost ranking | Abiotic synthesis (Miller-Urey, meteoritic, hydrothermal) gives abundances that fall with molecular complexity (Gly > Ala > ...) | Relative abundances of several amino acids; ratio of Gly to heavier amino acids | B/C (CDA was not calibrated for it; SUDA is) | Lab: micromolar to nanomolar detection under Enceladus salinity |
| 4 | Fermentation co-products (acetate, NH4+) with H2 and CH4 | New 2026 model: fermenter plus acetoclastic methanogen communities reproduce Cassini H2 and CH4 fluxes with little abiotic H2 | Abiotic acetate from hydrothermal CO2 reduction; NH3 primordial | Look for acetate and NH4+ in ice-grain spectra together with the gas fluxes | B (INMS NH3 exists; acetate in CDA not yet reported) | Not yet quantified |
| 5 | Phosphate (and reduced P) | Required for nucleic acids, ATP, membranes | Dissolution of phosphate minerals in a high-carbonate ocean; phosphate is a habitability marker, not a biosignature | None alone. Reduced P (phosphite, phosphine) in an oxidizing setting would be more interesting | A (CDA sodium phosphate already found) | Ocean phosphate of order mM (conference abstract); any reduced P would be new |
| 6 | Complex organics in fresh grains (esters, ethers, aromatics, N- and O-bearing) | Could be biological fragments | Hydrothermal synthesis; Khawaja 2025 calls them intermediates of potentially biologically relevant molecules | Molecular weight distribution; structural specificity; comparison against abiotic lab analogues | A (CDA E5 spectra) | Signal must exceed the abiotic baseline distribution |
| 7 | HCN, C2H2, C2H6, C3H6, CH3OH (Enceladus) | Prebiotic feedstock, not biotic | Well-known abiotic chemistry | Use as a redox and prebiotic context signal | A (INMS; contested fits) | Identification depends on model choice among ~80 billion combinations |
| 8 | CO2 and oxidants on Europa's surface; O2 and H2O2 | Oxidant supply could feed a biosphere (habitability, not biosignature) | Radiolysis of surface ice | Map of CO2 against geologically young terrain; O2 production rate | A (JWST, Juno JADE, HST) | Habitability marker only |
| 9 | Organosulfur (DMS, CH3SH) | Marine biology makes DMS on Earth | DMS found in a comet and the interstellar medium; abiotic formation in H2-rich atmospheres proposed | Must come with a metabolic context and absence of abiotic pathways | B (upper limits at best from INMS/CDA) | K2-18b shows DMS alone is not enough |
| 10 | δ13C, D/H, homochirality | Biology fractionates carbon; biology makes one-handed molecules | Abiotic fractionation overlaps biotic ranges; racemization erases chirality | Isotope ratios with uncertainties of a few per mil; enantiomeric excess | C (no archival instrument can measure these) | Higgins 2026: δ13C cannot discriminate with current abiotic uncertainties |

- Methane escape rate at Enceladus is higher than expected from known abiotic hydrothermal production, and compatible with methanogens, but the abiotic hypothesis cannot be rejected if unknown abiotic CH4 sources exist (Affholder et al. 2021, Nature Astronomy 5, 805, doi:10.1038/s41550-021-01372-6) [KB]; a secondary summary puts the Cassini false-positive probability from that modelling at 0.76 and false negative at 0.24 ([Information gain paper, arXiv 2307.06509](https://arxiv.org/pdf/2307.06509)) [fetched via search snippet; verify in text].
- H2 in the Enceladus plume at about 0.4 to 1.4 % by volume with CO2 0.3 to 0.8 %, interpreted as hydrothermal and giving a thermodynamic disequilibrium that could support methanogenesis (Waite et al. 2017, Science 356, 155, doi:10.1126/science.aai8703) [KB].
- 2026 preprint: fermentation heterotrophy plus acetoclastic methanogens can reproduce Cassini H2 and CH4 flux intervals with effectively no abiotic H2 or CH4 input, if enough hydrothermal glycine-like organics are supplied; Bayesian model comparison favors these communities; authors recommend plume searches for acetate and ammonium and CH4 δ13C ([Nasreldine, Affholder et al., arXiv:2610.13434, Oct 2026](https://arxiv.org/abs/2610.13434)) [fetched]. Preprint, not peer reviewed.
- Klenner et al. 2020 (Astrobiology): amino acid and fatty acid detection limits in SUDA/CDA-type spectra at micromolar or nanomolar level; sensitivity falls with salinity; both form sodiated peaks; soft ionization keeps relative abundances of parent molecules ([Astrobiology doi:10.1089/ast.2019.2188](https://journals.sagepub.com/doi/10.1089/ast.2019.2188)) [fetched via search]; 2018 abstract says biotic and abiotic fatty-acid and amino-acid signatures can be told apart in analogue spectra ([EPSC2018-1262](https://meetingorganizer.copernicus.org/EPSC2018/EPSC2018-1262.pdf)); 2017 slides give fatty acid limits below 10 ppb in water ([Klenner 2017 slides](https://www.cosmos.esa.int/documents/1566003/1580285/06dec1440_ExtremeHabitableWorlds_2017_Klenner.pdf/0d8923f4-ae66-583b-1d5c-8e8b5c173b30)).
- Irradiated-ice analogues (10 MeV electrons) for Europa Clipper: characteristic signals survive the highest dose, but high-mass amino acid peaks weaken with dose ([Napoleoni et al. 2023](https://www.geo.fu-berlin.de/en/geol/fachrichtungen/planet/projects/habitat_oasis/_layout/Napoleoni_et-al-2023a.pdf); [EPSC2026-805](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-805.html)).
- Monomer abundance distribution patterns as a universal biosignature (Dorn, Nealson & Adami 2011, Astrobiology 11, 555, doi:10.1089/ast.2010.0528) [KB]; Davila & McKay 2014 on amino acid distributions and "chance and necessity" (Astrobiology 14, 534, doi:10.1089/ast.2014.1153) [KB].

### Inferences
- The highest-value archival reanalysis is a joint Bayesian model of INMS gas fluxes plus CDA ice-grain organics, comparing (a) abiotic serpentinization only, (b) hydrogenotrophic methanogens, (c) fermenter plus methanogen communities. Model (c) makes a new, falsifiable prediction (acetate, NH4+) that the public CDA spectra may already constrain.
- Pattern tests (fatty acid parity, amino acid ranking) are worth doing as upper-limit or feasibility studies on CDA data, but the expected result is a non-detection, because CDA mass resolution and calibration were not designed for this.

### Gaps
- I did not verify whether public CDA spectra have enough mass resolution to separate odd and even fatty acid chains; this needs the PDS CDA documentation.
- No published upper limit on acetate in Enceladus grains was found.

## Q1. Frameworks for ocean-world life detection

### Takeaway
Use the Ladder of Life Detection and the CoLD scale to set how strong a claim can be, the Europa Lander and Orbilander reports for concrete measurement targets, and the 2026 Higgins framework for the abiotic baseline. Treat assembly theory as contested.

### Cited Findings
- Ladder of Life Detection: tiers of features (from habitability context up to Darwinian evolution), plus criteria for each measurement: detectability, freedom from contamination, reliability, survivability, and absence of false positives (Neveu et al. 2018, Astrobiology 18, 1375, doi:10.1089/ast.2017.1773) [KB].
- CoLD scale: seven confidence levels from "signal detected" (level 1) up to independent follow-up detection (level 7), with contamination ruled out, abiotic sources ruled out, and independent confirmation as steps (Green et al. 2021, Nature 598, 575, doi:10.1038/s41586-021-03804-9) [KB].
- Europa Lander Science Definition Team report: a multi-line approach with organic indicators (amino acid distributions and chirality, lipid patterns, molecular weight distributions), microscopy, and geochemical context (Hand et al. 2017, NASA JPL report, https://europa.nasa.gov/resources/58/europa-lander-study-2016-report/) [KB].
- Enceladus Orbilander concept: orbit and then land, sample plume material, measure with multiple independent life-detection methods (MacKenzie et al. 2021, Planetary Science Journal 2, 77, doi:10.3847/PSJ/abe4da) [KB]; Orbilander was the recommended flagship (after Uranus) in the 2022 decadal survey, Origins, Worlds, and Life (doi:10.17226/26522) [KB].
- 2026 Nature Astronomy framework: builds an abiotic baseline model for icy ocean worlds, applies it to Enceladus for CH4 isotopes (with CO2) and amino acid chirality; abiotic uncertainties currently stop future δ13C measurements from definitively inferring a biosphere; neglecting the baseline "risks false negative life detection claims"; needs geophysical constraints on internal temperature (to within about 10 to 100 °C), rheology, lithology, initial organic inventory and ocean transport timescales ([Higgins et al., arXiv:2605.15337](https://arxiv.org/abs/2605.15337); [Nature Astronomy 10, 1309, doi:10.1038/s41550-026-02893-8](https://www.nature.com/articles/s41550-026-02893-8)) [fetched]. Secondary coverage says simulated abiotic methane δ13C overlaps biotic expectations, and that amino acid homochirality degrades to racemic on 10^2 to 10^4 year timescales ([phys.org summary](https://phys.org/news/2026-07-baseline-tool-alien-life-geology.html); [astrobiology.com](https://astrobiology.com/2026/05/18/a-framework-for-evaluating-biosignature-potential-against-the-abiotic-baseline-on-ocean-worlds/)) [fetched via search; racemization number not seen in the abstract].
- Assembly theory: molecules with molecular assembly index above about 15 claimed to be found only from living systems, using mass spectrometry fragmentation (Marshall et al. 2021, Nature Communications 12, 3033, doi:10.1038/s41467-021-23258-x) [KB]. Critiques: the assembly index behaves like a restricted Huffman/LZ compression measure and gives no substantial improvement on existing complexity measures ([Uthamacumaran, Zenil et al., arXiv:2210.00901](https://arxiv.org/pdf/2210.00901)); "Assembly theory reduced to Shannon entropy," naive statistical methods reproduce the organic/inorganic separation ([arXiv:2408.15108](https://arxiv.org/pdf/2408.15108)); Jaeger 2024 finds merit but less novelty than claimed ([J Mol Evol, doi:10.1007/s00239-024-10163-2](https://link.springer.com/article/10.1007/s00239-024-10163-2)). Assembly theory authors reply that the index is a physical observable and in a different complexity class ([PMC10978598](https://pmc.ncbi.nlm.nih.gov/articles/PMC10978598)) [fetched via search].

### Inferences
- For an archival study, the honest maximum is CoLD level 1 to 2 (signal; contamination considered). The framework section of a report should say this up front.
- Assembly index requires tandem MS fragmentation; Cassini INMS and CDA data are not suitable for it, so it is not a candidate for archival reanalysis.

### Gaps
- I did not find the Hazen et al. critique of assembly theory using mineral heteropolymers in this session; cite only if verified.
- Lazcano/Cleaves specific papers on lipid distributions were not re-fetched.

## Q2. Specific candidates: evidence, claims and disputes by body

### Takeaway
Enceladus is the only body with sampled plume material and a measured redox budget. Europa has strong habitability evidence (surface CO2 from the interior, oxidant production) but no confirmed plume. Ganymede's ocean is deep and locked under high-pressure ice; surface salts and organics are only context. Titan is an organic, prebiotic lab.

### Cited Findings
Enceladus
- Fresh plume grains (Cassini flyby E5, about 18 km/s, 21 km altitude) contain the same organic types as E-ring grains, which confirms they form in the ocean, plus new ring and open-chain esters and ethers (some with double bonds); aromatic and N- and O-bearing organics confirmed; authors call them intermediates of potentially biologically relevant molecules (Khawaja et al. 2025, Nature Astronomy, doi:10.1038/s41550-025-02655-y; [NASA release 19 Nov 2025](https://nasa.gov/missions/cassini/nasa-cassini-study-finds-organics-fresh-from-ocean-of-enceladus)) [fetched].
- Macromolecular organics (above 200 u) in a subset of ice grains (Postberg et al. 2018, Nature 558, 564, doi:10.1038/s41586-018-0246-4) [KB].
- Sodium phosphates in CDA spectra; lab analogues show the ocean is phosphate-rich (Postberg et al. 2023, Nature 618, 489, [doi:10.1038/s41586-023-05987-9](https://www.nature.com/articles/s41586-023-05987-9)); conference version estimates a few mM, at least 100 times Earth's ocean, because high carbonate pushes phosphate minerals to dissolve ([EGU23-5425](https://meetingorganizer.copernicus.org/EGU23/EGU23-5425.html)) [fetched].
- INMS reanalysis reports HCN, C2H2, C3H6, C2H6 and partially oxidized species, with a statistical framework over nearly 80 billion candidate plume models (Peter, Nordheim & Hand 2024, Nature Astronomy, [doi:10.1038/s41550-023-02160-0](https://link.springer.com/article/10.1038/s41550-023-02160-0); [arXiv:2301.05259](https://arxiv.org/abs/2301.05259)) [fetched]. The preprint and published species lists differ (preprint lists CH2O), which shows the degeneracy.

Europa
- JWST finds CO2 concentrated in Tara Regio (young chaos terrain), interpreted as from an internal carbon source (Trumbo & Brown 2023, Science, doi:10.1126/science.adg4155; Villanueva et al. 2023, Science, doi:10.1126/science.adg4270 [DOIs KB]); surface formation from ocean-derived organics or carbonates cannot be excluded ([NASA summary](https://science.nasa.gov/missions/webb/nasas-webb-finds-carbon-source-on-surface-of-jupiters-moon-europa)) [fetched].
- JWST plume search: no water, CO, CH3OH, C2H6 or CH4 fluorescence detected; strict upper limit on ejection rate but does not rule out plumes ([NASA](https://science.nasa.gov/missions/webb/nasas-webb-finds-carbon-source-on-surface-of-jupiters-moon-europa)); Hubble plume reports (2013, 2016, 2017) remain unconfirmed; Cassini data search found no plume signs ([JPL](https://www.jpl.nasa.gov/news/signs-of-europa-plumes-remain-elusive-in-search-of-cassini-data)) [fetched].
- Juno JADE measured O2 production from surface radiolysis of about 12 kg/s, at the low end of prior estimates (Szalay et al. 2024, Nature Astronomy, doi:10.1038/s41550-024-02206-x) [KB]. Oxidants (O2, H2O2) are an energy supply question, not a biosignature.

Ganymede and Titan
- Ganymede: Juno JIRAM reported hydrated salts, ammonium-bearing compounds and possible organics on the surface (Tosi et al. 2024, Nature Astronomy, doi:10.1038/s41550-023-02184-6) [KB]. No plume.
- Titan: rich abiotic organic chemistry; HCN, C2H2, and complex nitriles; Dragonfly will study prebiotic chemistry, with launch kept for July 2028 on Falcon Heavy and arrival about 2034 ([space.com](https://www.space.com/nasa-dragonfly-mission-launch-2028-saturn-moon-titan); [APL, integration began 2026](https://www.jhuapl.edu/news/news-releases/260312-dragonfly-integration-begins)) [fetched].

Organosulfur lesson
- K2-18b DMS: 2025 mid-IR claim at 3σ; independent reanalyses find most retrievals do not support DMS/DMDS and attribute features to red noise; abiotic DMS routes proposed; DMS found in comets (Hänni et al. 2024) and the ISM ([arXiv:2505.10539](https://arxiv.org/html/2505.10539v1); [arXiv:2504.12267](https://www.arxiv.org/pdf/2504.12267); [A&A](https://www.aanda.org/10.1051/0004-6361/202555580)) [fetched via search].

### Inferences
- For Europa, the only archival "plume" test is an upper-limit study (HST, JWST, Galileo, Juno). Any reanalysis claiming plume organics should be treated as high risk.
- HCN and simple hydrocarbons belong in the "prebiotic context" column of the study, never in the biosignature column.

### Gaps
- I did not verify a Juno Europa flyby (Sept 2022) result on plume gas or organics.
- Reduced phosphorus (phosphite) has not been reported at any of these moons in any source I found.

## Q3. Io and Titan as controls for false-positive rates

### Takeaway
Io is a control for the instruments and the statistics: a body with no liquid water ocean and no plausible biology, whose volcanic plumes and atmosphere are rich in S, SO2, NaCl, KCl. Titan is a control for complex abiotic organic chemistry. A study should run every biosignature pipeline on both and report how often it "detects" life there.

### Cited Findings
- Higgins et al. 2026 frame life detection as a signal above an abiotic baseline that must be modelled per body ([arXiv:2605.15337](https://arxiv.org/abs/2605.15337)) [fetched].
- CoLD level 3 requires showing that known non-biological processes cannot explain the signal (Green et al. 2021, doi:10.1038/s41586-021-03804-9) [KB].
- Titan's abiotic organic inventory and Dragonfly's prebiotic goal: [space.com](https://www.space.com/nasa-dragonfly-mission-launch-2028-saturn-moon-titan) [fetched].

### Inferences
- Procedure recommended: (1) apply the same spectral-fitting and model-selection code to Io data (Galileo, Juno, JWST, ALMA SO2/NaCl spectra) and to Titan data (Cassini INMS upper atmosphere, CIRS, ALMA); (2) count how often the pipeline favours a "biotic" model or finds a candidate molecule above threshold; (3) use that rate as the empirical false-positive rate for Enceladus and Europa results. Io tests spectral degeneracy (sulfur species mimic organics at low mass resolution); Titan tests whether organic complexity alone triggers a false alarm.
- Io has no plume-sampling mass spectrometer data comparable to INMS at Enceladus, so the Io control is strongest for remote spectroscopy; Titan INMS (upper atmosphere) is the best like-for-like control for INMS fitting degeneracy.

### Gaps
- I found no published study that uses Io or Titan explicitly as a false-positive calibration for ocean-world biosignatures. This is an open niche.

## Q4. What earlier claims and reanalyses got wrong; cautionary papers

### Takeaway
The recurring failures are mass-spectral degeneracy, underestimated abiotic sources, data-processing artifacts (polynomial fits, red noise), and single-molecule claims without metabolic context.

### Cited Findings
- Enceladus INMS: large number of species combinations can fit the data; identification of minor species "remains an ongoing challenge" ([Peter et al. 2024](https://arxiv.org/abs/2301.05259)) [fetched].
- Venus phosphine: claim of about 20 ppb PH3 from JCMT and ALMA (Greaves et al. 2021, Nature Astronomy 5, 655, doi:10.1038/s41550-020-1174-4) [KB]; reanalysis found ALMA processing (high-order polynomial baseline fitting) created spurious features, and SO2 at the same frequency offered an alternative (Villanueva et al. 2021, Nature Astronomy 5, 631, doi:10.1038/s41550-021-01422-z; Snellen et al. 2020, A&A 644, L2, doi:10.1051/0004-6361/202039717) [KB].
- K2-18b DMS: red noise and binning choices decide the result; 87.5 % of favoured retrievals do not support detection ([arXiv:2505.10539 and related](https://arxiv.org/html/2505.10539v1)) [fetched via search].
- "False positives and the challenge of testing the alien hypothesis": many leading biosignatures are not definitive of life; urges a move to definitive signatures ([Foote et al., arXiv:2207.00634](https://arxiv.org/pdf/2207.00634)) [fetched via search].
- Abiotic baseline neglect can cause false negatives as well as false positives ([Higgins et al. 2026](https://www.nature.com/articles/s41550-026-02893-8)) [fetched].

### Inferences
- Pre-register every test (hypotheses, data, fitting choices, thresholds) before looking at the data, run injection-recovery tests, and report results over many processing choices. This is the lesson shared by the Venus and K2-18b cases.

### Gaps
- I did not find a formal community "rules of the road" document specific to ocean-world plume claims beyond CoLD and the Ladder.

## Q5. What archival data can do now vs future missions; mission status Dec 2026

### Takeaway
Archival Cassini INMS and CDA data support redox-budget modelling, organic-family inventories and upper limits. Isotopes, chirality, and high-resolution organic distributions need Europa Clipper (Europa flybys from 2031), JUICE (Jupiter 2031), or an ESA L4 Enceladus orbiter/lander (launch about 2042 if funded).

### Cited Findings
- Europa Clipper: Mars gravity assist March 2025; Earth gravity assist completed 3 Dec 2026 at about 3,228 km altitude with all nine instruments on; Jupiter arrival April 2030; nearly 50 Europa flybys from 2031 ([NASA blog, 3 Dec 2026](https://science.nasa.gov/blogs/europa-clipper/2026/12/03/nasas-europa-clipper-successfully-completes-earth-gravity-assist/); [JPL Mars flyby](https://www.jpl.nasa.gov/news/nasas-europa-clipper-uses-mars-to-go-the-distance/)) [fetched]. SUDA (dust mass spectrometer, successor to CDA design) and MASPEX (high-resolution gas mass spectrometer) are the life-relevant instruments [KB]; Clipper is a habitability mission, not a life-detection mission [KB].
- JUICE: launched 14 April 2023; Venus flyby Aug 2025; second Earth flyby Sept 2026; final Earth flyby Jan 2029; Jupiter arrival 2031 ([EPSC2026-72](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-72.html); [Caltech record](https://authors.library.caltech.edu/records/8grnc-5t930)) [fetched via search; Sept 2026 details not independently verified].
- ESA L4: Enceladus chosen as target in 2024 by the L4 Expert Committee; orbiter plus lander; page lists 2042 launch, status "future"; strawman payload defined in 2026; payload workshop planned Dec 2026 at ESTEC; funding decision outcome not found ([ESA](https://www.esa.int/Science_Exploration/Space_Science/Saturn_s_moon_Enceladus_top_target_for_ESA); [ESA CM25 page](https://www.science.esa.int/web/cm25/l4-to-enceladus); [EPSC2026-499](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-499.html)) [fetched via search].
- Dragonfly: launch NET July 2028, arrival about 2034 ([space.com](https://www.space.com/nasa-dragonfly-mission-launch-2028-saturn-moon-titan)) [fetched].

### Inferences
- Highest-value tests doable now (in order): (1) joint INMS+CDA Bayesian model comparison of abiotic vs hydrogenotrophic vs fermentation communities, with the Nasreldine 2026 acetate/NH4+ prediction as a discriminator; (2) CDA organic-family inventory from E5 fresh grains against abiotic lab analogues; (3) upper limits on DMS, CH3SH, reduced P species from INMS and CDA; (4) Io and Titan pipeline controls to set false-positive rates; (5) Europa plume upper limits from HST/JWST/Juno archives.
- Leave for future missions: δ13C-CH4 vs CO2 (MASPEX-class resolution), amino acid and fatty acid distributions at low ppb (SUDA), enantiomeric excess (requires a lander with chiral separation), microscopy.

### Gaps
- Radio telescope relevance: for these moons radio/mm data (ALMA, JCMT) mostly give atmospheric gases (Io SO2, NaCl; Titan nitriles). I found no radio-detectable biosignature for Europa or Enceladus; ALMA/JWST can only set upper limits on plume gases. Worth confirming with a dedicated search.
- Europa Clipper instrument detection limits in flight configuration were not verified in this session.
