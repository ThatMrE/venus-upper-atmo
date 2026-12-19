# Aromatic release from heated sulfuric acid cloud material: lab literature and reference spectra

Compiled 2026-12-16. Context: in the Pioneer Venus LNMS, a benzene-like signal (m/z 78 and 77 strong; 50, 51, 52 weak relative to NIST) appeared as material trapped in the inlet heated through about 250 to 350 C. Trapped material: concentrated H2SO4 cloud droplets (about 80 to 98 wt%). Hypotheses tested here: (a) desulfonation of ArSO3H; (b) pyrolysis of side-chain aromatics or sulfonated tars; (c) acetone or formaldehyde chemistry in concentrated H2SO4, then heating.

Tags: [V] = I read the source text (full text or the relevant section). [S] = search snippet, abstract or record page only; numbers not checked against the paper.

---

## 0. Instrument context (needed to judge kinetics)

- Mogul, Zolotov, Way, Limaye (2025), "Re-analysis of Pioneer Venus data: Water, iron sulfate, and sulfuric acid are major components in Venus' aerosols", JGR Planets 130, e2024JE008582, https://doi.org/10.1029/2024JE008582 ; reprint https://ntrs.nasa.gov/api/citations/20250009634/downloads/MWayJGRReanalysesReprint.pdf [V]
  - LNMS inlets heated with at most 0.5 W on a coiled wire; about 25 to 10 C above ambient before parachute jettison, about 5 to 2.5 C above ambient after (45 to 3 km); no heat below 2.5 km (from LNMS project final reports 1977, 1978).
  - After aerosol capture (about 51 km) inlet temperature ran from about 80 to 460 C. Heating rate about 5 C/min for 7.2 min, a jump to about 19 C/min after parachute jettison (45 km), then a slow decline from 19 to 5 C/min over about 40 min. So the 250 to 350 C window lasts of order 5 to 15 min. Any candidate reaction must deliver aromatics on a minutes time scale.
  - SO2 maxima at 215 C (assigned to H2SO4 decomposition) and 397 C (ferric sulfate); H2O maxima at 185 and 414 C; trace H2SO4+, H2SO3+, HSO3+ spikes at about 330 to 360 C. The authors mention pyrolysis of acid-insoluble organic matter (IOM) at about 300 to 450 C (citing Okumura and Mimura 2011, GCA 75, 7063; Mimura et al. 2020, Geochem. J. 54, 255) as one possible contributor to the 414 C water release, and IOM decomposing to C-H-O-N-S gases and PAHs.
  - My note (not from the paper): thermal H2SO4 decomposition gives SO3 + H2O, not SO2. SO2 at about 215 C requires a reductant (organics, metal inlet surfaces, Fe(II)). If organics are the reductant, aromatization with SO2 release (Section 2b below) is expected at the same time.
- Mogul, Limaye, Way, Cordova (2021 GRL; preprint arXiv:2009.12758), "Venus' mass spectra show signs of disequilibria in the middle clouds", https://arxiv.org/abs/2009.12758 [V, preprint version]
  - Hoffman et al. (1980) pre-flight tests saw m/z 77 and 78 "attributed to benzene arising from the vacuum sealants". Possible use of Vacseal (contains TCE, xylene, ethylbenzene); possible pre-launch bakeout at about 750 K.
  - Important for this analysis: the LNMS "did not sample masses for the xylene and tropylium ions" (so m/z 91, 106 are not available to test toluene, xylene, ethylbenzene).
  - m/z 78.053 rose to about 30,000 counts at 14 to 15 km while 78.924 (13C benzene position) did not; NIST-based adjustment gave at most about 870 counts of benzene below the clouds. The authors suggested DMSO ((CH3)2SO+) or P2O+ as isobaric alternatives at 78.
- Mogul, Limaye, Way (2022/2023), "The CO2 profile and analytical model for the Pioneer Venus Large Probe Neutral Mass Spectrometer", Icarus, arXiv:2211.12557, https://arxiv.org/abs/2211.12557 [S, abstract]: partial, rapidly clearing inlet clogs at or below 17 km with spikes at multiple masses, attributed to particle degradation at the inlet.

---

## 1. Desulfonation kinetics (hypothesis a)

### Stoichiometry
- Acid-catalysed hydrolytic desulfonation: ArSO3H + H2O -> ArH + H2SO4 (Wikipedia "Desulfonation reaction", citing Smith and March, Advanced Organic Chemistry 6th ed. p. 749, and Lindner and Rodefeld, Ullmann's "Benzenesulfonic acids and their derivatives") https://en.wikipedia.org/wiki/Desulfonation_reaction [V]. The electrophile in the reverse reaction is SO3 or protonated SO3 (H3SO4+, H2S2O7 in concentrated acid) (Wikipedia "Aromatic sulfonation", https://en.wikipedia.org/wiki/Aromatic_sulfonation [V]).
- Formally, dry ArSO3H -> ArH + SO3 is the same equilibrium with SO3 in place of H2SO4 - H2O. Hydrolysis releases no SO2. SO2 appears only if something is oxidised (Section 2b) or if SO3 is reduced on hot metal.
- Sulfonation is favoured in concentrated acid, desulfonation in "dilute hot aqueous acid" [V, Wikipedia]. Industry drives sulfonation by removing water (Tyrer process: 90% acid, 100 to 180 C, continuous removal of water and benzene, 80% yield) [V, Wikipedia]. Conversely desulfonation is driven by steam distillation that removes ArH.

### Kinetics, temperature and acid strength
- Wanders and Cerfontain (1967), "Kinetics of the desulfonation of benzenesulfonic acid and the toluenesulfonic acids in aqueous sulfuric acid", Recl. Trav. Chim. Pays-Bas 86, 1199 to 1216, https://doi.org/10.1002/recl.19670861106 ; record https://www.scilit.net/publications/76474e79ed9d70677c117ff286298948 [S]. Snippet (via ResearchGate listing): measured at 120 to 155 C in 65 to 85 wt% H2SO4; rate constants corrected for resulfonation increase with increasing acid concentration and with temperature. So the desulfonation rate itself goes UP with acid strength (protonation of the ring at C-1 is rate limiting); the equilibrium, not the rate, is what disfavours ArH in strong acid.
- Cerfontain, H. (1968), Mechanistic Aspects in Aromatic Sulfonation and Desulfonation, Interscience, New York [S]. Primary compilation; not accessed.
- Activation energy: desulfonation Ea "of the order of 27 to 30 kcal/mol" for p- and m-t-butylbenzenesulfonic acids (Arends and Cerfontain group, Recueil, 1960s) [S, snippet only].
- Krylov and Kol'tsova (1987), J. Org. Chem. USSR 23(7): desulfonation of mesitylene- and p-toluenesulfonic acids in H2SO4, D2SO4, H3PO4; kH/kD = 2.8 +/- 0.3, Bronsted alpha = 0.88 +/- 0.04, https://www.osti.gov/biblio/6364408 [V, abstract record]
- Xylenesulfonic acids: log k linear in H0 with slopes about 0.6 to 1.7 (Japanese study, J. Synth. Org. Chem. Jpn 18(6) 388, 1960) https://www.jstage.jst.go.jp/article/yukigoseikyokaishi1943/18/6/18_6_388/_article/-char/en [S]
- Hydrothermal: unsubstituted benzenesulfonic acid degraded after 24 h at 160 C in water; substituted aromatic sulfonic acids at 130 C; stable at 100 C; alkyl sulfonic acids negligible hydrolysis. "Hydrothermal degradation of model sulfonic acid compounds: Probing the relative sulfur-carbon bond strength in water", Catalysis Communications (2014), https://www.sciencedirect.com/science/article/pii/S1566736714001150 ; https://scholarworks.brandeis.edu/esploro/outputs/journalArticle/Hydrothermal-degradation-of-model-sulfonic-acid/9924131325701921 [S]
- Practical numbers quoted in reference works: benzenesulfonic acid desulfonates when heated in water near 200 C; acid hydrolysis at 175 C gives benzene + H2SO4 (Wikipedia "Benzenesulfonic acid" https://en.wikipedia.org/wiki/Benzenesulfonic_acid and chemical profiles) [S]. Industrial selective desulfonation with steam at 197 to 160 C over about 18 h, final H2SO4 below 40% (EP0694516B1, https://patents.google.com/patent/EP0694516B1/en) [S].
- Mesitylenesulfonic acid desulfonates very easily: Organic Syntheses purifies mesitylene by sulfonating it with an equal volume of concentrated H2SO4 (1 h, water bath) and then refluxing the crystals with 15% HCl for 2 to 3 h, then steam distilling the regenerated mesitylene (Adams and Hufferd, Org. Synth. Coll. Vol. 1, procedure XI) [V, Gutenberg text below].

### My extrapolation (estimate, not from a source)
Taking Ea = 28 kcal/mol and a half-life of order 10 h at 160 C (consistent with "degraded after 24 h" for BSA in water), the rate rises by about 270x at 250 C and about 2800x at 300 C, i.e. half-lives of roughly 2 min at 250 C and 10 to 15 s at 300 C. That is fast enough for the LNMS heating window (Section 0). Two cautions: (1) as droplets dry in the inlet, water activity falls and the equilibrium shifts back toward ArSO3H; release of ArH then relies on continuous removal of benzene into the vacuum system (a gas-flow analogue of steam distillation) and on high temperature (the ArH + SO3 side gains entropy); (2) any benzene that stays in hot concentrated acid is re-sulfonated or oxidised.

### Gap
No paper found that heats ArSO3H dissolved in 80 to 98% H2SO4 through 250 to 350 C and measures benzene, SO2 and SO3 in the gas phase. This is the most direct lab test to run (TGA-MS or a heated capillary feeding an EI-MS, 5 to 20 C/min).

---

## 2. Pyrolysis of sulfonic acids, sulfonated polymers and acid tars (hypothesis b)

### 2a. Sulfonic acids and sulfonated polystyrene
- Jiang, Yao, McKinney, Wilkie (1999), "TGA/FTIR studies on the thermal degradation of some polymeric sulfonic and phosphonic acids and their sodium salts", Polym. Degrad. Stab. 63(3), 423 to 434, https://doi.org/10.1016/S0141-3910(98)00123-2 ; accepted version https://epublications.marquette.edu/chem_fac/758 [S]. Includes poly(4-styrenesulfonic acid) and its Na salt. Snippets: for poly(vinylsulfonate) Na below 300 C only water evolves. The PDF download was refused (HTTP 403) so the SO2 and aromatic assignments for PSSA were not checked.
- Spent cation-exchange resin (sulfonated PS-DVB): sulfonic groups break down at about 200 to 300 C before the backbone, giving SOx; elimination is thermal and needs no O2 (US4628837, https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4628837) [S].
- Sulfonated styrenic block copolymer: small mass loss near 290 C absent in unsulfonated polymer, assigned to desulfonation or aryl C-S cleavage (Army report ADA478384, https://apps.dtic.mil/sti/pdfs/ADA478384.pdf) [S]. Another patent reports onset near 150 C for sulfonated polymer (US10640587) [S].
- Cation-exchange resin kinetics with FTIR evolved gas: three steps (J. Therm. Anal. Calorim. 2014, https://link.springer.com/content/pdf/10.1007/s10973-014-3853-9.pdf) [S].
- Perfluorosulfonic acid TG-MS: SO2 (m/z 64) mainly 300 to 350 C (Rigaku application note) [S]; Aquivion stable to 300 C then desulfonates (Univ. Bologna manuscript) [S].
- Poly(styrene sulfone) pyrolysis gives styrene + SO2 + styrene dimers (IBM study, https://researchweb.draco.res.ibm.com/publications/pyrolysis-molecular-weight-chromatography-vaporphase-infrared-spectrophotometry-an-online-system-for-analysis-of-polymers-iii-thermal-decomposition-of-polysulfones-and-polystyrene) [S]. Poly(ether sulfone) stepwise Py-GC/MS at 400 to 600 C gives SO2, phenol, toluene (Polymers 12, 1810, 2020, https://pmc.ncbi.nlm.nih.gov/articles/PMC7464578/) [S].
- Sewage sludge: sulfonate S preferentially degraded below 350 C; sulfate reduced above 450 C (https://par.nsf.gov/servlets/purl/10293348) [S].
- Anhydrous aromatic sulfonic acids contain the diaryl sulfone as main impurity; sulfone forms via sulfonic anhydrides (US3946037 and related; Swansea thesis https://cronfa.swan.ac.uk/Record/cronfa43090) [S]. Diphenyl sulfone (m/z 218) or dibenzothiophene (m/z 184) would be possible higher-temperature by-products; no study found reporting dibenzothiophene from benzenesulfonic acid pyrolysis.
- p-TsOH monohydrate: loses water of crystallisation at about 56 C; SDS list decomposition products CO, CO2, SOx; no TGA-MS onset found [S].
- Not found: any TGA-MS or Py-GC-MS of neat benzenesulfonic or toluenesulfonic acid reporting a benzene or toluene onset temperature. Expected chemistry from the hydrolysis literature: ArH + SO3 (+ H2O), plus sulfone and char.

### 2b. Hot concentrated H2SO4 + reduced organics -> aromatics + SO2 (strong candidate)
- Karsay, B., Allied Chemical, US3048472A (filed 1959, granted 1962), "Process for the conversion of acid sludge into sulfur dioxide and hydrocarbons", https://patents.google.com/patent/US3048472A/en [V, Google Patents text]
  - Spent alkylation acid (88 to 90% H2SO4) or sludge with at least 70% H2SO4 is heated with naphthenic hydrocarbons; general range 180 to 600 C, claimed 300 to 450 C, example 420 to 440 C.
  - Products: concentrated SO2 (about 94% recovery), water, and aromatics: "the naphthenic hydrocarbons are inclined to lose hydrogen atoms"; gasoline fractions give benzene and its homologues; the ring "will not be destroyed".
  - Balanced example (balanced by me from the named reactions): C6H12 + 3 H2SO4 -> C6H6 + 3 SO2 + 6 H2O.
- Relevance: acid-soluble oils ("red oil", conjunct polymers, cyclopentenyl cations) formed in alkylation acid are exactly the class Spacek invokes for Venus (Section 3). Heating such material in 80 to 98% H2SO4 through 250 to 450 C should give SO2 + H2O + aromatics, with benzene among the light products, without needing pre-formed sulfonic acids. This also matches an SO2 pulse at relatively low temperature.

---

## 3. Acetone and formaldehyde in concentrated H2SO4 (hypothesis c)

### Acetone -> mesitylene
- Adams and Hufferd (checked by Clarke and Hartman), "Mesitylene", Organic Syntheses 2, 41 (1922); Coll. Vol. 1. Text: Project Gutenberg eBook #1234, https://www.gutenberg.org/cache/epub/1234/pg1234.txt (procedure XI) [V]
  - 4600 g technical acetone + 4160 mL commercial concentrated H2SO4 (roughly 1:1 molar), added at 0 to 10 C over 5 to 10 h, stirred 3 to 4 h, stood 18 to 24 h (self-warms to 40 to 50 C).
  - Mesitylene is NOT present at that stage: "aldol condensation products ... do not break down into mesitylene until the temperature is raised". On flame heating, "evolution of gas (chiefly sulfur dioxide)" starts after 15 to 20 min, then steam distillation releases mesitylene; tar remains.
  - Yield 430 to 470 g (13 to 15% of theory), sometimes 500 to 600 g. bp 163 to 167 C.
  - So heating acetone condensates in concentrated H2SO4 gives an aromatic plus SO2 plus tar: a direct lab analogue of hypothesis (c), but the product is mesitylene, not benzene.
- Kane (1837 to 1839) first preparation, heating acetone with concentrated H2SO4 (Wikipedia "Mesitylene", https://en.wikipedia.org/wiki/Mesitylene) [S]. Patent note: lower acid strength generally gives higher mesitylene yield (US3189659A, https://patents.google.com/patent/US3189659A/en) [S].
- Mass spectral consequence: mesitylene EI has base 105, M+ 120 (70%), m/z 77 10%, m/z 78 only 3.6% (NIST, downloaded below). Mesitylene alone cannot give a dominant 78. Making benzene from it requires full dealkylation (acid-catalysed transalkylation or oxidation of methyls to COOH followed by decarboxylation), not demonstrated at these temperatures in the literature found.

### Formaldehyde and related C1 to C2 chemistry
- Spacek, Rimmer, Owens, Cady, Sharma, Benner (2024), "Production and reactions of organic molecules in clouds of Venus", ACS Earth Space Chem. 8(1), 89 to 98, https://doi.org/10.1021/acsearthspacechem.3c00261 ; full text https://par.nsf.gov/servlets/purl/10556862 [V]
  - 13C-HCHO in 85% D2SO4 at 60 C, then 120 C; HCHO disproportionates (formic acid, methanol derivatives); with CO gives glycolic acid; glycolic acid survives 3 weeks at 120 C in 85% H2SO4.
  - 100 mM glycolic acid in 85% H2SO4 heated 7 days at 100 C turns dark brown to black and strongly fluorescent; broad UV-vis absorption; assigned to conjugated species and "red oils".
  - Analysis was NMR and UV-vis only: no MS, no pyrolysis, no aromatic identification.
  - Ties "red oil" to petrochemical acid-soluble oils (Albright et al. 1972, Ind. Eng. Chem. Process Des. Dev. 11, 446; Xin et al. 2022, Fuel 326, 125034) and to microporous humins from sugars and HMF in concentrated H2SO4 (Bjornerback et al., ACS Omega 2018, 3, 8537; ACS Sustain. Chem. Eng. 2019, 7, 1018).
- Spacek (2021), "Organic carbon cycle in the atmosphere of Venus", arXiv:2108.02286, https://arxiv.org/abs/2108.02286 [S]
- Spacek, Lee, Rimmer, Petkowski (2025, rev. 2026), "A model of UV-blue absorbance in bulk liquid of Venusian cloud aerosols is consistent with efficient organic absorbers at high concentrations", arXiv:2505.00880, https://arxiv.org/abs/2505.00880 (related DOI 10.1177/15311074261477502) [V, abstract]: decadic absorption coefficient peak 1278 /cm at 375 nm in bulk aerosol liquid.
- Bains, Petkowski, Zhan, Seager (2021), "Evaluating alternatives to water as solvents for life: the example of sulfuric acid", Life 11, 400, https://www.mdpi.com/2075-1729/11/5/400/htm [V, first half]: chemistry of concentrated H2SO4 is protonation, dehydration and SO3 attack; "almost all aldehyde and ketone compounds are unstable"; polystyrene fully sulfonated in minutes at 90 C, 50% after 10 h at 70 C. No desulfonation, acetone or mesitylene discussion.
- Seager M.D., Seager S., Bains, Petkowski (2024), "Stability of 20 biogenic amino acids in concentrated sulfuric acid", Astrobiology 24(4), 386 to 396, https://journals.sagepub.com/doi/full/10.1089/ast.2023.0082 [S]; year-long nucleic acid base stability (Life 2024, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11121801/) [S]; dipeptide instability (https://pmc.ncbi.nlm.nih.gov/articles/PMC11269616/) [S].

### Has anyone heated these products and seen m/z 78?
Not found. No paper located that pyrolyses formaldehyde- or acetone-derived H2SO4 products (or "red oil") by Py-GC-MS, TGA-MS or EI-MS, and no lab simulation of LNMS inlet heating of organic-bearing H2SO4. Closest analogues: (i) Org. Synth. mesitylene distillation (aromatic + SO2 on heating); (ii) Karsay acid-sludge patent (benzene homologues + SO2 at 300 to 450 C); (iii) IOM stepwise pyrolysis (Okumura and Mimura 2011) giving aromatics at 300 to 450 C. Bjornerback humins are another candidate substrate whose Py-GC-MS (not checked here) would show what furanic/aromatic char yields.

---

## 4. Reference spectra downloaded

Nothing downloaded was executed. All files are data only.

### 4a. NIST EI mass spectra (all 7 exist, HTTP 200, JCAMP-DX 4.24 peak tables, x = m/z, y = relative intensity scaled to 9999)
Directory: /tmp/claude-0/s/021007630995/scratchpad/dl_aromatics_ms/
URL pattern that works: https://webbook.nist.gov/cgi/cbook.cgi?JCAMP=C98113&Index=0&Type=Mass (the forms JCAMP=98-11-3 and JCAMP=98113 also returned the same file).

| File | Compound | Base | Key ions (% of base) |
| --- | --- | --- | --- |
| nist_71-43-2.jdx | benzene | 78 | 77: 28.4, 52: 18.8, 51: 22.1, 50: 20.8, 79: 6.5 |
| nist_98-11-3.jdx | benzenesulfonic acid (AIST MS-NW-1888) | 77 | 94: 93.7, 158 (M+): 70.4, 51: 56.9, 50: 23.5, 78: 8.0, 141: 7.3, 64: 1.0 |
| nist_104-15-4.jdx | p-toluenesulfonic acid | 91 | 172 (M+): 74.4, 107: 40.6, 79: 15.6, 77: 14.8, 78: 2.1 |
| nist_108-67-8.jdx | mesitylene | 105 | 120 (M+): 70.1, 77: 10.0, 78: 3.6 |
| nist_108-88-3.jdx | toluene | 91 | 92: 77.7, 65: 12.2, 77: 1.0, 78: not listed |
| nist_108-95-2.jdx | phenol | 94 | 66: 38.7, 65: 26.6, 77: 0.8, 78: not listed |
| nist_132-65-0.jdx | dibenzothiophene | 184 | 139: 19.7, 152: 11.6, 92: 9.3, 78: 0.4 |

Diagnostic points:
- Only benzene itself gives 78 as base peak. Benzene NIST ratios to 78: 77 at 0.28, 52 at 0.19, 51 at 0.22, 50 at 0.21. An observed pattern with 77 comparable to 78 and weak 50 to 52 is not pure NIST benzene; options are a different source/fragmentation response in the LNMS sector instrument, or benzene plus a C6H5-X species that adds 77 (benzenesulfonic acid gives 77 base, but then 94, 158 and 51 should also be strong).
- Intact benzenesulfonic acid would show m/z 94 (C6H5OH+ type rearrangement) and 158; check whether LNMS sampled those positions.
- Toluene and xylenes would be invisible if 91, 92, 106 were not sampled (Mogul et al. 2021 say xylene and tropylium masses were not sampled).
- SO2 (64) and SO3 (80) are the co-products to look for with desulfonation (SO3) or oxidative aromatization (SO2).

### 4b. UV absorption
Directory: /tmp/claude-0/s/021007630995/scratchpad/dl_aromatics_uvir/
- mainz_1,3,5-(CH3)3C6H3_Bolovinos(1982)_298K_137.9-282.8nm.txt : mesitylene gas, 298 K, 137.9 to 282.8 nm, 326 rows, columns wavelength (nm) and cross section (cm2/molecule). Source https://uv-vis-spectral-atlas-mainz.org/uvvis_data/cross_sections/Aromatic%20compounds/Alkyl-,vinylbenzenes/1,3,5-(CH3)3C6H3_Bolovinos(1982)_298K_137.9-282.8nm.txt
- mainz_1,3,5-(CH3)3C6H3_Etzkorn(1999)_298K_245-286nm.txt : mesitylene gas, 298 K, 245 to 286 nm, 1024 rows, nm and cm2/molecule (first values about 3E-19). Same folder.
- Note: the old path in the request (https://www.uv-vis-spectral-atlas-mainz.org/uvvis_data/cross_sections/Aromatic%20compounds/...) returned HTTP 403 for directory listing; the species page https://uv-vis-spectral-atlas-mainz.org/uvvis/cross_sections/Aromatic%20compounds/Alkyl-,vinylbenzenes/1,3,5-(CH3)3C6H3.spc lists the files, and the data files download from the uvvis_data path without www. Cite Keller-Rudek et al. (2013), ESSD 5, 365, https://doi.org/10.5194/essd-5-365-2013 .
- The Mainz atlas aromatic categories (Aldehydes; Alkyl-,vinylbenzenes; Anilines; Aromatic ethers; Aromatic radicals; Benzene oxide-oxepin; Benzene, biphenyl; Halogenated benzenes; Heterocyclic; Ketones; Nitro compounds; Phenols; Polycyclic; Quinones) contain NO sulfonic acids. Index saved as mainz_arom_index.html.
- nist_108-67-8_UVVis_0.jdx : mesitylene UV, 210 to 269 nm, log10(epsilon), RAS UV No. 286 (1973), SF-16 spectrophotometer; solvent not stated in header.
- nist_71-43-2_UVVis_0.jdx : benzene, 162.4 to 207.0 nm, log10(epsilon) (does not cover the 254 nm band).
- Benzenesulfonic acid UV: no downloadable spectrum found (NIST has none: Type=UVVis and Type=IR returned "Spectrum not found"). Single value: molar absorptivity 288 L/mol/cm at 263 nm, solvent not stated (https://chemthes.com/entity_datapage.php?id=540) [S]. SIELC shows a spectrum in acidic mobile phase (https://sielc.com/compound-benzenesulfonic-acid) [S, no numbers].

### 4c. IR
- HITRAN2012 IR-XSect mirror https://lweb.cfa.harvard.edu/HITRAN/HITRAN2012/IR-XSect/Uncompressed-files/ : the only aromatic file is C6H6_IR08.xsc (benzene). Also present but not aromatic: CH3COCH3_IR11.xsc (acetone), CH3CHO, CH3OH, CH3CN, C2H6, C3H8, PAN, halocarbons. The Supplemental/ folder has no aromatics either. No mesitylene in HITRAN2012.
  - Downloaded: /tmp/claude-0/s/021007630995/scratchpad/dl_hitran_aromatic_xsc/C6H6_IR08.xsc (2.996 MB). Three blocks, each 599.9953 to 6499.9687 cm-1, 97902 points, 760 Torr N2-broadened, at 278, 298, 323 K; units cm2/molecule; HITRAN source ref 33 (PNNL-type data).
- Mesitylene gas IR from NIST (saved in dl_aromatics_uvir/):
  - nist_108-67-8_IR_0.jdx : gas, 450 to 3966 cm-1, absorbance (Sadtler, US EPA vapor-phase library; not absolute cross sections).
  - nist_108-67-8_IR_1.jdx : vapor (25 microlitre at 150 C), 400 to 4003 cm-1, transmittance (Coblentz, Perkin-Elmer).
  - Also benzene: nist_71-43-2_IR_0.jdx (gas, 450 to 3966 cm-1, absorbance) and nist_71-43-2_IR_1.jdx (gas, 70 mmHg in N2 to 600 mmHg, 452 to 3794 cm-1, transmittance).
  - For absolute mesitylene cross sections, the PNNL gas-phase IR library (1,3,5-trimethylbenzene) is the usual source; not downloaded here.

### Literature files saved (data only)
/tmp/claude-0/s/021007630995/scratchpad/dl_lit_pdfs_arom/
- mogul2025_jgr.pdf (Mogul et al. 2025 JGR reprint)
- spacek2024.pdf (Spacek et al. 2024 ACS ESC, NSF PAR copy)
- gutenberg_orgsyn.txt (Organic Syntheses vol. 1 text, mesitylene at "XI. MESITYLENE")

---

## 5. Assessment for the reanalysis (my synthesis)

1. Desulfonation (a) is kinetically plausible on the LNMS time scale at 250 to 350 C if Ea is about 28 kcal/mol, but no measurement exists in 80 to 98% acid at those temperatures. Its gas signature would be benzene + SO3 (m/z 80) + H2O, with no SO2 required. Intact BSA would add m/z 94 and 158.
2. Oxidative aromatization of reduced organics by hot H2SO4 (2b) is industrially documented (300 to 450 C, benzene homologues + SO2). It fits a source that is not pre-sulfonated ("red oil", acid-soluble oils, humins, IOM) and predicts SO2 with the aromatics.
3. Acetone chemistry (c) gives mesitylene + SO2 + tar on heating (13 to 15% yield). Mesitylene's own EI spectrum (78 at 3.6%) cannot make a benzene-like 78/77 signal; benzene would need dealkylation.
4. Formaldehyde chemistry (c) gives dark, fluorescent conjugated material after days at 100 C; nobody has pyrolysed it with MS. That is the main experimental gap.
5. Contamination path stays open: pre-flight 77/78 from sealants (Hoffman et al. 1980 via Mogul et al. 2021), and xylene/ethylbenzene would be masked because 91 and 106 were not sampled.

Suggested lab test: dissolve benzenesulfonic acid, acetone condensate, HCHO/glycolic-acid "red oil", and a naphthene (cyclohexane or decalin) separately in 85 and 96 wt% H2SO4; load into a stainless or tantalum capillary; ramp 5 to 20 C/min to 450 C into a 70 eV EI-MS; monitor m/z 18, 44, 48, 50, 51, 52, 64, 77, 78, 80, 91, 94, 105, 120, 158.
