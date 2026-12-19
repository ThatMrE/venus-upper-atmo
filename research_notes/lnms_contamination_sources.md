# LNMS m/z 78.053 signal: could it be contamination from probe materials or instrument chemistry?

Background notes for reanalysis of the Pioneer Venus Large Probe Neutral Mass Spectrometer (LNMS).
Compiled 2026-12-16.

Tags: [V] = I read the source page or PDF text myself. [S] = from a search snippet or secondary summary only, not checked against the primary text. [calc] = my own arithmetic. [inference] = my reasoning, not a claim from a source.

## 0. Bottom line (short)

1. The original PI team already flagged this exact peak. Donahue, Hoffman and Hodges (1981, GRL 8, 513) state that during and after the leak blockage "various substances were produced within the mass spectrometer, probably by interactions of CO2, H2SO4 products and a vacuum sealant substance. Most prominent among these was a hydrogenic compound (perhaps a form of C6H6) at 78.052 amu." Counts rose between 30 km and 13 km (31,000 cts) and fell toward the surface (10,000 cts). They call it "the archetypical artifact at 78 amu" and used its altitude shape as a template to subtract an "internal contaminant" from the Kr and Xe channels. [V]
2. Their stated criterion: an atmospheric species should rise with decreasing altitude like CO2 or Ar; a contaminant "passes through a maximum like the substance at 78 amu." [V] Your observed profile (onset after clog clearing, peak near 13 to 15 km, decay toward the surface) is exactly the shape they used to define "artifact."
3. Hoffman et al. (1979, Science 205, 49) already subtracted "1 percent of the 78 mass peak (an artifact)" from the m/z 60 (COS) residual, and also flagged "mass 75 (an artifact peak)" and methane "higher than the calibration gas amount." [V]
4. Mogul et al. (2021) cite Hoffman et al. (1980a) for pre-flight lab spectra showing 77 and 78 amu attributed to benzene from vacuum sealants. [V for Mogul's statement; S for the underlying 1980 text, which I could not open]
5. Mogul, Limaye and Way (2023, Icarus) argue benzene was NOT the major carrier at m/z 78 because counts at 78.924 (assigned to the 13C isotopologue shoulder) imply 13C/12C of only 1.3e-4 to 3.0e-4, about 30 to 80 times below terrestrial; they suggest isobars (DMSO, P2O+, AsH3+) instead, but still subtracted a "maximum potential" benzene pattern. [V]
6. A strong, physically specific contamination candidate is a phenyl-bearing silicone leak sealant (Vacseal type). The current Vacseal SDS says "Traces of benzene (carcinogen) may form if heated in air above 149 C," and phenylmethylsiloxanes are documented to release benzene on thermal degradation (benzene measurable already at 300 C), plus aryl to Si bonds are cleaved by strong acid (protodesilylation) to give benzene. Hot H2SO4 ingested during the clog meeting a phenylsilicone would be a natural benzene source. [V for SDS; S for siloxane chemistry; inference for the mechanism] The exact sealant used on the flight LNMS is NOT documented in anything I read; the Hoffman lab notebooks (Zenodo) are the place to check.
7. Common spacecraft polymers other than phenyl silicones (Kapton, PTFE, Viton, epoxies, phenolics) are not expected to give benzene as a major product at 250 to 350 C; their onset or their aromatic products sit at higher temperatures or are phenols rather than benzene. [S, see section 3]

## 1. LNMS hardware, materials, temperatures

Primary source used: Hoffman, J. H. et al., "Final Report: Pioneer Venus Large Probe Neutral Mass Spectrometer," University of Texas at Dallas, NASA CR, 1982 (NTRS 19820016408). It reprints Hoffman et al. 1979 (Science 203, 800), Hoffman et al. 1979 (Science 205, 49), Hoffman, Hodges and Duerksen 1979 (J. Vac. Sci. Technol. 16(2), 692), Hoffman et al. 1980 (IEEE Trans. Geosci. Remote Sens. GE-18(1), 80), Donahue, Hoffman and Hodges 1981 (GRL 8, 513), and the D/H Science paper.
URL: https://ntrs.nasa.gov/citations/19820016408 (PDF: https://ntrs.nasa.gov/api/citations/19820016408/downloads/19820016408.pdf)

### 1.1 Inlet leaks
- Two microleaks, each a 3.2 mm (1/8 in) diameter passivated tantalum tube whose outer end was forged to a flat plate; conductance about 1e-7 cm3/s (primary) and 1e-6 cm3/s (secondary). [V, Final Report summary and IEEE 1980]
- The leaks were "thin metal tubes, 6 cm long," protruding from the flange past the aeroshell "beyond the probe's boundary layer into the free-streaming atmospheric gases. In this way sampling of the atmosphere should be free from contamination by vapors emitted from the probe's surface." [V, IEEE 1980] So external probe outgassing was explicitly designed out; internal sources are the concern.
- Mogul et al. (2023) describe them as "ceramic coated tantalum inlet tubes (3.2 mm diameter), which were crimped." [V] Mogul et al. (2025) say they were passivated with sulfuric acid to give an inner oxide layer (citing Hoffman notebook Book 2, part 2, p. 45) and crimped to an inner gap of about 100 nm or less. [V] Note: "ceramic" in the 1979 Science paper refers to the hermetic breakseal cap, not the tubes. [V]
- Secondary leak valved off at about 47 km (an electrically operated valve, closed shortly before parachute jettison). [V]
- Hermetic breakseal: "a ceramic cap attached to a flange in the shell of the probe behind the heat shield," broken pyrotechnically a few seconds after parachute deploy and heat shield jettison. [V, Science 203, 800]
- Glass electrical feedthrough insulators existed in the vacuum envelope; He from the probe backfill (1% He in N2) leaked in through them during the 5 month cruise, giving about 20,000 counts residual He. [V, Science 205, 49]

### 1.2 Inlet heater and temperatures
- "The primary inlet leak had an external heater attached to its inlet tube to ensure that the temperature of the leak would always remain above that of the ambient atmosphere." Preflight tests: leak temperature from about 2? C above ambient at high altitude (OCR unclear, probably 20 C) to about 5 C above ambient at low altitude. "The heater was designed to vaporize any droplets that might lodge on the inlet leak and to preclude condensation." The overcoat evaporated "about 10 minutes after the probe passed out of the cloud layer ... aided no doubt by the heater." [V, Science 203, 800]
- Mogul et al. (2025), from project reports: heater was a variable pitch wire coiled around the inlets at 0.5 W or less; about 25 to 10 C above ambient before parachute jettison, about 5 to 2.5 C above after (about 45 to 3 km), and no power below 2.5 km. Net inlet temperature range about -1 to 460 C over 64.2 to 0.2 km. [V]
- Mogul et al. (2027): inlets "heated at <=30 K above the atmospheric temperatures," about 272 to 735 K; heating rates about 20 to 10 K/min at 47 to 20 km and 10 to 5 K/min below 23 km. [V]
- Hoffman et al. (1979, Science 205): "the inlet system, which is at atmospheric temperature" and chemical reactions in it are an open question. [V] Donahue's D/H paper refers to "the heated inlet tube walls" as the source of outgassed terrestrial water. [V]
- Implication [inference]: the tantalum inlet tubes and anything bonded to the inlet flange see near-ambient Venus temperatures (to about 460 C), while the ion source, getters, and analyzer are inside the titanium pressure vessel at much lower temperature. A material whose decomposition tracks ambient temperature is therefore most likely in or at the inlet path, not deep in the analyzer.

### 1.3 Pumping, getters, enrichment cell, valves
- Three chemical getters plus two ion pumps. One getter plus ion pump on the ion source region, one pair on the analyzer, third getter in the Isotope Ratio Measurement Cell (IRMC). [V, JVST 1979]
- Getter 1 (ion source) sits behind the variable conductance valve (VCV), in line with the inlet tube; VCV opened pneumatically by rising ambient pressure (initial conductance about 1 cm3/s, getter speed near 2 L/s fully open). [V] IEEE 1980: the ion source getter was "a zirconium-aluminum alloy." [V] JVST figure caption (OCR): one getter zirconium-aluminum, others "zirconium-graphite getters." [V, partly garbled OCR]
- Ion pumps were custom UTD units (2 L/s each); the analyzer ion pump was the only sink for noble gases. [V]
- IRMC: 30 cm3 volume holding 20 g Linde 5A molecular sieve plus a getter; used to enrich rare gases from a high altitude sample. [V]
- Chemical getters and molecular sieve were activated by heating to 250 C for several hours during bakeout; instrument baked in a temperature controlled oven on UTD pumping manifolds. [V, JVST 1979] Mogul et al. (2021) suggest a pre-launch bake possibly to about 750 K "for an unknown amount of time" (speculative). [V for the statement]
- Calibration/marker gases: CH4 and 136Xe (with about 5% 134Xe and traces of other isotopes) admitted into the analyzer before the measurement sequence; used as mass scale references. [V, Science 203; GRL 1981]
- Ion source: electron impact, normally 70 eV; three times dropped to 30 and 22 eV. "Dual tungsten filaments were provided as a redundant ionization source." [V, IEEE 1980]
- Resolution: about 1 part in 440 near 40 amu to 1 part in 200 near 136 amu. [V, GRL 1981] Pre-selected mass table includes 77.040 and 78.053. [V, IEEE 1980 table, OCR]

### 1.4 Probe structure, heat shield, internal environment
- Heat shield (aeroshell) was jettisoned when the parachute deployed (about 65 to 66 km), before the inlets were opened; parachute jettison about 45 to 47 km. [V, Science 203; IEEE 1980; Mogul 2025 citing the Large and Small Probe Data Book] So ablator (heat shield) outgassing is not a plausible source below the clouds.
- Pressure vessel: titanium sphere (Mogul 2023 [V]); about 73 cm diameter, 8 sapphire and 1 diamond windows [S]. Internally insulated spherical pressure vessels (Nolte, NTRS 19750060195) [S]. I found no primary source naming the internal insulation material (Kapton MLI or otherwise); treat any Kapton claim as unverified. Hughes system design study volumes on NTRS (e.g. 19740019268) likely have it [S].
- Probe internal atmosphere: backfilled with N2 + 1% He before launch. [V] Seiff et al. (1995) reported no anomalous internal temperatures or pressures during descent (per Mogul 2023). [V for Mogul's statement]
- Heat shield material: not verified here (PV probes are usually described as carbon phenolic) [S/unverified]. Irrelevant after jettison.
- Lubricants, epoxies, sealants inside the vacuum envelope: no primary document I read lists them. Mogul et al. (2021): "we are aware of no technical reports that describe contamination control for the LNMS," and suggest parts may have been cleaned with trichloroethylene and/or treated with Vacseal (which contains TCE, xylene, ethylbenzene). [V] This is speculation by Mogul, not a documented fact.
- Lab notebooks of J. H. Hoffman (1976 to 1979): Zenodo collection, 53 scanned PDFs, about 3.4 GB. https://doi.org/10.5281/zenodo.15160195 [V for record metadata; contents not searched]. Best place to find the actual sealant, cleaning, bake and VAS test notes.

### 1.5 Data archive
- PDS4 bundle: "Pioneer Venus Large Probe Neutral Mass Spectrometer Gas Sampling Data (1-15amu and 15-208amu) Bundle," Belkhodja, Williams, Hoffman, Hodges, Seiff (2025), DOI 10.17189/n23p-9r21; derived from OCR of 29 pages of NSSDCA hard copy, so values should be spot-checked against scans. [S] https://atmos.nmsu.edu/data_and_services/atmospheres_data/PIONEER_Venus/lnms.html

## 2. Known LNMS anomalies and contaminants in the literature

### 2.1 The main clog (about 50 to 28 km)
- Leaks blocked from about 50 (51) km to about 28 to 30 km "by droplets of sulfuric acid"; during the block mainly background/residual gases plus SO2 and H2O from the blocking material; primary leak reopened below about 30 km. [V, Final Report; IEEE 1980; Science 203] CO2+ (44) dropped about 4 orders of magnitude. [V]
- Preflight/postflight: control runs in the Venus Atmosphere Simulator with H2SO4 coated on a tantalum inlet heated to about 325 C or less in CO2 released SO2 and H2O at about 250 C and restored flow. [V, as summarized by Mogul 2025 from Hoffman et al. 1980]
- Mogul et al. (2023): additional partial, rapidly clearing clogs at about 15 +/- 2, 10 +/- 3 and 3 +/- 1 km, with ">37 differing mass positions between m/z 10-208" spiking up to about 500 fold. [V] Note the 15 km partial clog coincides with your m/z 78 peak near 14.5 km.
- Clog related artifacts in original work: COS at m/z 60 below 22 km "may be the result of the leak blockage"; HDO/H2O and water profile; Kr/Xe residuals. [V]

### 2.2 The m/z 78 artifact (original team)
- Donahue, Hoffman and Hodges (1981), GRL 8(5), 513 to 516, "Krypton and xenon in the atmosphere of Venus." Text quoted in section 0. Additional points [V]:
  - Kr and Xe residuals were fitted as linear combinations of "36Ar-like" and "78 amu-like" components; Xe best fit had zero atmospheric Xe, i.e. all residual counts explained by the 78-like internal contaminant.
  - They considered Xe "liberated from the pumps by some of the exotic compounds formed after leak blockage."
  - In the Kr channels, "8.5 cts from an internal contaminant" assigned to the 78-like component.
- Hoffman et al. (1979), Science 205, 49 to 52: "The 60/44 residual (plotted) ... has had 1 percent of the 78 mass peak (an artifact) subtracted from it"; "mass 75 (an artifact peak)"; methane "higher than the calibration gas amount"; "it is not clear that all of the chemical reactions (for example, COS production) are occurring in the atmosphere." [V]

### 2.3 Methane anomaly
- Donahue and Hodges (1992 LPI abstract, LPI Contribution 789, p. 28 to 29, NTRS 19930005124): the LNMS "detected a large quantity of methane as it descended below 20 km"; terrestrial CH4 and 136Xe from the same container were released inside the MS; 136Xe did not behave like CH4 during entry, nor did CH4 in lab simulations; CH4 was deuterium poor; "significant deuteration of CH4 ... was observed" while the inlet was clogged with H2SO4. [V] https://ntrs.nasa.gov/citations/19930005124
- Donahue and Hodges (1993), GRL 20(7), 591 to 594, "Venus methane and water": abstract says methane apparently 1000 to 6000 ppm from 60 km down; "Arguments against the methane detected being purely atmospheric are overwhelming. The methane may have been generated by a reaction between a highly deuterated atmospheric constituent and a poorly deuterated instrumental contaminant." [V for NTRS abstract] https://ntrs.nasa.gov/citations/19930051833
- Relevance [inference]: the methane excess and the m/z 78 artifact both grow below about 20 to 30 km after H2SO4 ingestion. A common driver (hot acid and its products reacting with internal hydrocarbon/silicone reservoirs or the CH4 calibrant) is plausible and worth testing by correlating m/z 15/16 excess with m/z 77/78 frame by frame.

### 2.4 Mogul et al. 2021 (GRL 48, e2020GL091327)
- "Venus' Mass Spectra Show Signs of Disequilibria in the Middle Clouds," Mogul, Limaye, Way, Cordova. arXiv: https://arxiv.org/abs/2009.12758 [V, preprint text]
- Used only the 51.3 km spectrum (pre-clog) for trace species. At 51.3 km: raw 78.053 = 16 counts, 77.040 = 1, 78.924 = 2; after reference pattern adjustment, max about 7 counts C6H6+. [V]
- Supplement "Organic Contamination": cites Hoffman et al. (1980a) for preflight 77/78 benzene from vacuum sealants; suggests possible TCE cleaning and Vacseal (TCE, xylene, ethylbenzene); notes xylenes/ethylbenzene give benzene and benzyl ions at about 10 and 15% of the tropylium base peak, but m/z 91 was not sampled. Posits most residual sealant was removed pre-launch, so "the massive increase at 78.053 amu to ~30,000 counts at 14-15 km" may be other species (DMSO, P2O+). [V]

### 2.5 Mogul, Limaye and Way 2023 (Icarus), "The CO2 profile and analytical model for the PV LNMS"
- arXiv: https://arxiv.org/abs/2211.12557 [V]
- Pre-sampling background inventory (inlets closed): calibrants (CH4, Xe isotopes), terrestrial contaminants (He, Ne, N2, Ar, H2O, CO2, 86Kr), and in situ products (HCN+, CN+, C2Hx+, NO+, SO2+) at about 0.03 to 0.3% yields. No benzene listed in the pre-sampling background. [V] (Contrast: the IEEE 1980 table frame shows 78.053 = 16 counts at an early frame. [V, OCR])
- Section 3.7 "Organics Contamination": spike 16.7 to 10.2 km, 30,208 counts at 13.3 km; apparent 13C/12C from 78.924/78.053 of 1.3e-4 to 3.0e-4 at <=24.4 km, "Benzene, therefore, was not a major species in the LNMS." Alternatives: DMSO from CH3+ (calibrant) plus SO; P2O+; AsH3+. Still subtracted a maximum benzene pattern (C6H6+, 13C isotopologue, and fragments down to CH3+) using MassBank EU ratios. [V]
- Proposed Ta4+ (181Ta4+ at m/z 45.25) as an isobar of 136Xe3+, released from inlet tube surfaces; Ta surfaces can dissociate CO2. [V]

### 2.6 Mogul et al. 2025 (JGR Planets 130, e2024JE008582)
- "Re-analysis of Pioneer Venus data: water, iron sulfate, and sulfuric acid are major components in Venus' aerosols." NTRS reprint: https://ntrs.nasa.gov/citations/20250009634 [V]
- Treats post-capture LNMS signals as evolved gas analysis of aerosol trapped in the heated Ta inlets; argues the water excess near 10 km is NOT a terrestrial contaminant (contra Donahue and Hodges 1992 and Hoffman 1980). States the LNMS and LGC inlets "did not sample spacecraft outgassing" by design. [V]
- Mentions O2 losses "presumably due to reactions with the aerosol components (e.g., organic matter), methane (an in-flight LNMS calibrant), and/or the inner surfaces of the tantalum inlet." [V] Suggests insoluble organic matter (IOM, aromatized organics of cosmic origin) as a possible aerosol component; cites IOM pyrolysis at about 300 to 450 C. [V] This is the competing "atmospheric aromatic source" hypothesis to weigh against contamination.

### 2.7 Mogul et al. 2027 (EPSL 699, 120500)
- "Mass Spectral Evidence for Iron Sulfate in Venus' Cloud Aerosol," Mogul, Zolotov, Way, Limaye. arXiv: https://arxiv.org/abs/2611.33945 ; DOI 10.1016/j.epsl.2026.120500 [V]
- Iron species (54Fe+, 54FeO+, 56FeO+, Fe2O+, Fe2O2+) only at <=23 km (inlet >560 K), interpreted as hydronium jarosite decomposition in the inlets. Iron species assigned at LNMS positions on peak slopes (e.g. 56FeO+ at 71.973 vs exact 71.930). [V]
- I found no discussion of m/z 78, benzene, or of instrument materials (stainless steel, Ta) as an Fe source in the text I searched. [V, keyword search of full text] Contamination handling there is via isobar deconvolution (Cl2+, Xe) and spike criteria (>=1 count at >=3 consecutive altitudes). [V]

### 2.8 Mass-defect check on candidate carriers of 78.053 [calc]
- C6H6+ 78.0470; DMSO+ 78.0139; P2O+ 77.9424; AsH3+ 77.9451; 13C C5H6+ 79.0503; C6H5+ 77.0391.
- The LNMS position 78.053 is 0.006 u from benzene (within the 0.001 to 0.007 u position shifts Mogul 2021 report), 0.039 u from DMSO, and about 0.11 u from P2O+ and AsH3+. Resolution near m/z 78 is roughly 1/300 to 1/350 (FWHM order 0.2 to 0.25 u, interpolated from 1/440 at 40 and 1/200 at 136). So the position alone favors a positive mass defect (H-rich) species, consistent with the 1981 description "hydrogenic compound," but cannot exclude DMSO.
- The 78.924 position is 0.126 u below the 13C benzene center, i.e. on the low-mass flank. The Mogul 2023 13C argument therefore depends strongly on the true peak shape at that flank; it deserves an independent check using the in-flight peak shapes of nearby calibrants, and the 77.040/78.053 ratio (benzene C6H5+/C6H6+ at 70 eV is roughly 0.2 in NIST) plus the 30 and 22 eV frames. [inference]

## 3. Pyrolysis of spacecraft polymers at 250 to 350 C: is benzene a major product?

| Material | Behavior near 250 to 350 C | Benzene? | Tag |
|---|---|---|---|
| Phenyl or methylphenyl silicone (resins, Vacseal-type sealant, phenyl RTV, DC-704/705 type fluids) | Poly(methylphenylsiloxane) and poly(dimethyl/methylphenylsiloxane) degrade to cyclic siloxanes plus benzene; benzene yields measured on heating to 300 C, tied to hydroxy end group mechanism; higher yields at 500 C | YES, benzene is a principal organic product, already at 300 C | [S] Grassie and coworkers, Eur. Polym. J. 15(5), 415 (1979), doi 10.1016/0014-3057(79)90053-3; MacFarlane PhD thesis (Glasgow, 1976) https://theses.gla.ac.uk/78739/ |
| Same, with strong acid (H2SO4) | Aryl to Si bonds are cleaved by strong acids (protodesilylation; Eaborn kinetic studies with H2SO4); sulfonating agents strip phenyl from silicon as benzene or benzenesulfonic acid | YES, low temperature route | [S] Deans and Eaborn, J. Chem. Soc. 1959, 2299; older sulfonation literature |
| Vacseal (SPI) silicone resin leak sealant | SDS (rev. 2017): solution of silicone resin in TCE, xylene (about 5%), ethylbenzene (about 1%); "Traces of benzene (carcinogen) may form if heated in air above 149 C." Datasheet: cure 30 min at 200 C or 15 min at 250 C; "Residual gas analysis indicates no evidence of hydrocarbons" after cure; UHV users report hydrocarbon RGA peaks during application that attenuate on cure, with a slow component reduced by heating. Invented at Ball Aerospace, Boulder; in use about 50+ years (so 1970s availability is plausible) | YES above about 150 C (in air), per SDS; consistent with phenyl content | [V] https://www.2spi.com/catalog/documents/Final_Vacseal.pdf ; https://lesker.com/newweb/fluids/pdf/Vacseal-Data-Sheet.pdf ; https://dcc-llo.ligo.org/public/0100/T1300087/001/Vacseal_notes.pdf |
| Dimethyl silicone (PDMS, RTV) | Cyclic siloxanes (D3, D4, D5); onset of significant depolymerization about 350 to 400 C | No (no phenyl groups) | [S, general literature] |
| Kapton (PMDA-ODA polyimide) | Stable to about 500 C in inert gas; main pyrolysis gases CO, CO2, H2O; one older polyimide report gives 480 C pyrolysis temperature, products essentially CO/CO2 | Minor aromatics only at high temperature; not at 250 to 350 C | [S] RSC Sustainability 2024, doi 10.1039/D4SU00489B; DTIC AD0711400 |
| PTFE (Teflon) | Slow onset about 260 C, rapid above 400 C; in vacuum about 95% monomer C2F4 at 500 C | No (no H) | [S] arXiv 1803.07229; NIST J. Res. 56(1), 27 |
| Viton (FKM) | HF and fluorocarbons, mainly above about 400 C | No | [S, general] |
| Epoxy (DGEBA/amine, e.g. Torr Seal type) | Degradation mainly above about 300 to 350 C; products phenol, isopropylphenol, isopropenylphenol, bisphenol A, acetone | Benzene minor; phenols dominate | [S] ORNL BPA epoxy Py-GC-MS studies |
| Phenolic resin (incl. carbon phenolic ablator) | 180 to 300 C post-cure/condensation, water; degradation beyond about 300 C; phenol and substituted phenols peak about 500 to 850 K; benzene/toluene from phenol cracking at higher temperature | Not major at 250 to 350 C | [S] Polym. Degrad. Stab. studies; Belgian 1965 m-cresol cracking study |
| Tenax TA (poly 2,6-diphenylphenylene oxide), as an analogue | Degrades near 300 C, releasing benzene, toluene, phenol, biphenyl | YES near 300 C | [V*] Freissinet et al. 2015 (read via fetch summary) |

Conclusion for section 3 [inference]: among materials plausibly inside or near an LNMS vacuum path, phenyl-bearing silicones (sealants, resins, phenylsiloxane fluids) and polyphenyl-ether or diphenyl-type polymers are the classes that yield benzene as a dominant organic product in the 250 to 350 C window, and acid strongly promotes Si-phenyl cleavage. Kapton, PTFE, Viton, epoxies and phenolics do not fit well.

## 4. Analogues in other planetary mass spectrometers

- Curiosity SAM: Tenax TA hydrocarbon trap (heated to about 310 C) is a known internal source of benzene, toluene, phenol and biphenyl; blank-level benzene in Cumberland runs was 19.2 +/- 4.8 nmol. Chlorobenzene at Rocknest and in blanks was attributed to Cl (from perchlorate decomposition: HCl, Cl2) reacting with Tenax; at Cumberland, chlorobenzene in EGA (bypassing the trap) and its absence in blanks and reheated residue argued for an indigenous precursor. MTBSTFA derivatization reagent is the other major internal organic source (chloromethanes, but cannot make chlorobenzene). [V*] Freissinet et al. 2015, JGR Planets 120, 495, https://pmc.ncbi.nlm.nih.gov/articles/PMC4672966 ; Glavin et al. 2013, JGR Planets (perchlorates at Rocknest) [S] https://public.websites.umich.edu/~atreya/Articles/2013_PerchloratesSAM.pdf
  - Lesson [inference]: a reactive acid/oxidant influx (there HCl/O2 from perchlorate, here H2SO4/SO3 from cloud droplets) reacting with an internal aromatic polymer produces aromatic artifacts that rise and fall with the oxidant release, not with ambient abundance. The diagnostic SAM used (blank runs, a path that bypasses the suspect material, reheat of residue) has partial LNMS equivalents: pre-sampling frames, the clog period when the inlet was closed, and the 30/22 eV frames.
- Viking GCMS: chloromethane (15 ppb, VL1) and dichloromethane (0.04 to 40 ppb, VL2) seen only on 500 C heating; attributed by Biemann et al. (1977) to terrestrial cleaning solvents; reinterpreted by Navarro-Gonzalez et al. (2010) as perchlorate oxidation of indigenous organics. Still unsettled. [S]
- Huygens GCMS (Titan): Niemann et al. (2010, JGR) superseded earlier results; possible contamination from reaction of H2 carrier gas with microvalve materials was discussed. Benzene on the surface was tentative. [S] https://ntrs.nasa.gov/citations/20110008599
- Cassini INMS: a 2008 study proposed part of the benzene signal could be C6H6 formed within the instrument (wall chemistry). [S] (Vuitton et al. 2008; source link returned 404.)
- Phoenix TEGA and Venera 11 to 14 MS/GC: no documented aromatic contamination found in my searches. Donahue et al. (1981) suggested Venera MS krypton could be terrestrial contamination because the Venera instrument had been exposed to Kr and used ion sputter pumps. [V for the Donahue statement; S for Venera details]

## 5. Synthesis: arguments for and against contamination of m/z 78.053

For contamination (internal source):
- Original PI team explicitly classified it as an artifact made inside the instrument from CO2, H2SO4 products and a vacuum sealant. [V]
- Preflight benzene at 77/78 from vacuum sealants (per Mogul 2021 citing Hoffman 1980a). [V/S]
- Timing: large growth only after the H2SO4 clog; profile peaks then decays (reservoir depletion), the opposite of a well-mixed gas. [V for profile in 1981 paper]
- Mechanism exists: phenylsilicone sealant plus heat (benzene from about 150 to 300 C) plus hot H2SO4 (acid cleavage of Si-phenyl). [S/inference]
- Your ratio to CO2 already about 1300x above-cloud during the clog (when atmospheric inflow was essentially stopped) is hard to reconcile with an ambient gas and easy to reconcile with an internal or inlet-trapped source. [inference]
- Peak coincides with a Mogul 2023 partial clog at about 15 km, where >37 masses spiked. [V]

Against simple benzene contamination (or for alternatives):
- Apparent 13C/12C at 78.924 is 30 to 80x too low for benzene (Mogul 2023), though this depends on flank peak shape. [V; caveat inference]
- 77/78/79 relative pattern inconsistent with NIST benzene (Mogul 2021). [V]
- Pre-sampling (inlets closed) background inventory in Mogul 2023 lists no benzene. [V]
- Alternative atmospheric/aerosol origin: aromatized IOM in aerosols decomposing in the heated inlets (Mogul 2025 discussion). [V]
- Isobars DMSO (formed in the source from CH3+ calibrant plus SO) are also "instrument chemistry," so even the alternative is not atmospheric benzene. [V for proposal]

## 6. Suggested follow-ups

1. Search the Hoffman notebooks (Zenodo 10.5281/zenodo.15160195) for "Vacseal," "Torr Seal," "Glyptal," "epoxy," "sealant," "bake," "78," "benzene," "VAS" runs with H2SO4. Book 2 part 2 p. 45 is cited for inlet passivation.
2. Get Hoffman, Hodges, Donahue and McElroy (1980), JGR 85(A13), 7882, doi 10.1029/JA085iA13p07882, and read the preflight 77/78 sealant statement directly.
3. Frame-by-frame correlations: m/z 78 vs 77, 78.924, m/z 15/16 excess (CH4), 64 (SO2), 18 (H2O), 60 (COS), 94 (phenol, if sampled), 91 (not sampled), and Si-bearing ions (Si+ 28 overlap, SiO+ 44 overlap, Si(CH3)3+ 73 if sampled) as a silicone tracer.
4. Use 30 and 22 eV frames: benzene keeps a strong M+ at low eV; fragment pattern changes help separate benzene from DMSO.
5. Plot m/z 78 counts vs inlet temperature (ambient plus heater offset from Mogul 2025) to see if the onset near 526 K and peak near 617 K behave like an Arrhenius-limited release from a finite reservoir.
