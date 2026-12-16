# Candidate carriers of the LNMS P+ ion (30.974 amu) in and below the Venus clouds

Background notes for reanalysis of the Pioneer Venus Large Probe Neutral Mass Spectrometer (LNMS).
Compiled 2026-12-16.

Tags: [V] = I read the source page, PDF text, or downloaded data file myself. [S] = from a search snippet, abstract summary, or secondary source only, not checked against the primary text. [calc] = my own arithmetic. [inference] = my reasoning, not a claim from a source.

Context from this project (lnms_deconvolution/NOTES.md, not re-derived here): in-cloud P+ is about 8 to 14 ppm of CO2 counts, too strong for a PH3 fragment (needed P+/PH3+ about 0.6 to 0.74 vs about 0.33 for PH3), stays parent-like at 22 eV, is absent during the clog, and the same-scan PO+ test limits in-cloud PO+/P+ to about 1 or less (POCl3-like 4.0 rejected). Below the clouds PO+/P+ is only bounded at about 6 to 9.5.

## 0. Bottom line (short)

1. No common molecular phosphorus carrier gives a 70 eV spectrum dominated by bare P+. In every spectrum I could obtain, P+ is a minor fragment (3 to 6% of base for PCl3, POCl3, PF3, trimethyl phosphate; under 1% for aryl and butyl phosphate esters). PH3 is the most P+-rich at 32% of base. [V, NIST JCAMP files]
2. P4 and P2 vapour: P4+ (or P2+) is the dominant ion; per-fragment dissociative cross sections (P+, P2+, P3+) are 1.4 to 3.8 pi a0^2 vs 17 (P4) and 7.8 (P2) pi a0^2 for the parent ion. So P+/P4+ is roughly 0.08 to 0.22 and P+/P2+ roughly 0.18 to 0.49 near the cross-section maximum. [S, abstract of J. Phys. 1984; calc]
3. In the LNMS in-cloud 70/30/22 eV scans (59.9 to 50.3 km) the channels at 123.920 (P4+ 123.895) and 61.977 (P2+ 61.948) hold 2 and 1 counts in total, against 48 counts at 30.973. Elemental P4 or P2 vapour as the in-cloud carrier would need about 200 to 600 counts at the P4+ channel or 100 to 270 at the P2+ channel. Excluded unless those channels sit far off the peak centres. [V for counts from PDS4 gas_samples.csv; calc]
4. PCl3: PCl2+ is the base peak and P+ only 3%; 100.990 (nearest channel to PCl2+ 100.912) reads 0 in every in-cloud scan. PCl3 cannot be the in-cloud carrier. [V NIST; V counts; calc]
5. P-O carriers: POCl3 gives PO+/P+ = 4.0, trimethyl phosphate 1.9, trimethyl phosphite 6.0, DMMP 4.4, triethyl phosphate 0.8 but with P+ under 5% of base and many large organic peaks. Phosphoric acid and P4O10 vapour mass spectra are not in NIST; the literature I found suggests PO+ and PO2+ are major ions of P4O10 vapour. None of these meets "PO+ no stronger than P+" while also giving dominant P+. [V for NIST ratios; S for P4O10]
6. Thermochemistry: anything reduced (PH3, P4, PCl3, P4S3) is oxidised by hot concentrated H2SO4. H3PO4 itself releases almost pure water up to about 300 C and only puts significant P2O5 into the vapour at higher temperature; pure P4O10 sublimes at about 360 C (vapour pressure from the DIPPR fit: about 9 kPa at 250 C, 1.6 bar at 360 C) but in acid its activity is tiny. [V for handbook statement and fit; calc; inference]
7. The single property of the in-cloud P+ that discriminates best is its parent-like behaviour at 22 eV. Molecular carriers have P+ appearance energies of 14 to 21 eV (P4 14 EI; P2 15.1 to 15.9; PCl3 16.8 to 21; PH3 about 16 to 17). Free P atoms (IE 10.49 eV) would behave as observed. Hot tungsten filaments are a documented source of P atoms from PH3, P4 and organophosphorus compounds (Umemoto et al. 2012, 2014). So "a P-bearing gas or deposit cracked to P atoms on the hot filament" is the most economical instrumental route. [V for NIST AEs; S for Umemoto; inference]
8. Phosphate-ester lubricants (tricresyl phosphate, TCP) make very little P+ (P+ about 0 to 0.3% of base) and many aromatic ions; Fomblin/Krytox PFPE fluids contain no P (they matter as CF+ neighbours at 30.998, not as P sources). I found no document naming any P-containing material in the LNMS. [V for spectra; S/inference for the rest]

## 1. 70 eV electron ionization spectra

### 1.1 NIST WebBook JCAMP downloads (curl test)

URL pattern tested: https://webbook.nist.gov/cgi/cbook.cgi?JCAMP=C<CAS without dashes>&Index=0&Type=Mass
Saved (nothing executed) in /tmp/claude-0/s/021007630995/scratchpad/dl_p_ms/ :

| Species | CAS | File | Exists |
|---|---|---|---|
| PCl3 | 7719-12-2 | PCl3_7719-12-2.jdx | yes |
| POCl3 | 10025-87-3 | POCl3_10025-87-3.jdx | yes |
| PH3 | 7803-51-2 | PH3_7803-51-2.jdx | yes |
| PF3 | 7783-55-3 | PF3_7783-55-3.jdx | yes |
| POF3 | 13478-20-1 | POF3_13478-20-1.jdx | yes |
| PBr3 | 7789-60-8 | PBr3_7789-60-8.jdx | yes |
| trimethyl phosphate | 512-56-1 | TMP_512-56-1.jdx | yes |
| triethyl phosphate | 78-40-0 | TEP_78-40-0.jdx | yes |
| tributyl phosphate | 126-73-8 | TBP_126-73-8.jdx | yes |
| triphenyl phosphate | 115-86-6 | TPP_115-86-6.jdx | yes |
| tri-o-cresyl phosphate | 78-30-8 | TOCP_78-30-8.jdx | yes |
| tri-m-cresyl phosphate | 563-04-2 | TCP_meta_563-04-2.jdx | yes |
| tri-p-cresyl phosphate | 78-32-0 | TCP_para_78-32-0.jdx | yes |
| trimethyl phosphite | 121-45-9 | TMPite_121-45-9.jdx | yes |
| triphenyl phosphite | 101-02-0 | TPPite_101-02-0.jdx | yes |
| DMMP | 756-79-6 | DMMP_756-79-6.jdx | yes |

Not found ("Spectrum not found"): P4 (12185-10-3), elemental P (7723-14-0), P2 (12185-09-0), P4O6 (10248-58-5 and 12440-00-5), P2O3 (1314-24-5), P4O10 (16752-60-6 and 12136-45-7), P2O5 (1314-56-3), H3PO4 (7664-38-2), PSCl3 (3982-91-0), P4S3 (1314-85-8), P4S5 (12137-70-1), P4S7 (12037-82-0), P4S10 (15857-57-5), P2S5 (1314-80-3), PCl5 (10026-13-8), PSF3, PN, PO, POBr3, P2H4, PH2D, tricresyl phosphate mixture (1330-78-5). [V]

### 1.2 Relative intensities (percent of base peak) from those files [V]

| Species (NIST source) | Base | P+ 31 | PH+ 32 | PO+ 47 | P2+ 62 | PO2+ 63 | PCl+ 66 | PCl2+ 101 | PO+/P+ |
|---|---|---|---|---|---|---|---|---|---|
| PH3 (MSDC no. 42) | 34 (PH3+) 100 | 32.1 | 12.7 | n/a | n/a | n/a | n/a | n/a | n/a |
| PCl3 (TNO Prins Maurits) | 101 (PCl2+) 100 | 3.1 | | | | | 6.4 | 100 | n/a |
| POCl3 (MSDC no. 4953) | 117 (POCl2+) 100 | 6.3 | | 25.3 | | | 6.7 | 2.5 | 4.0 |
| PF3 | 69 (PF2+) 100 | 4.9 | | | | | | | n/a |
| POF3 | 104 100 | 2.6 | 0.4 | 2.2 | | | | | 0.85 |
| PBr3 | 191 100 | 14.0 | | | | | | | n/a |
| trimethyl phosphate | 110 100 | 5.8 | 0.9 | 11.0 | 0.3 | 1.0 | | | 1.9 |
| triethyl phosphate | 99 100 | 4.9 | | 3.9 | | 1.3 | | | 0.8 |
| tributyl phosphate | 99 100 | 0.4 | | 0.1 | | | | | 0.25 |
| triphenyl phosphate | 326 100 | 0.27 | | 8.4* | 3.0* | 10.8* | 7.4* | | * |
| tri-p-cresyl phosphate | 368 100 | under 0.1 (not listed) | | 3.5* | 1.3* | 5.6* | 1.8* | | * |
| trimethyl phosphite | 93 100 | 3.9 | 0.2 | 23.4 | 6.2 | 46.6 | | | 6.0 |
| DMMP | 94 100 | 2.6 | | 11.3 | 2.4 | 14.4 | | | 4.4 |

\* For aryl esters, nominal 47, 62, 63, 66 are mostly hydrocarbon ions (C5H3+, C5H6+ etc.), not P-bearing. [inference]

Notes:
- PH3: P+/PH3+ = 0.32 at 70 eV. [V]
- The largest P+ share among non-hydride carriers is PBr3 (14%), irrelevant on Venus. [V]
- PCl3 makes PCl+ about twice P+, and PCl2+ about 30 times P+. [V; calc]

### 1.3 Species not in NIST: literature

- P4 and P2 vapour: Journal de Physique 45 (1984) 77 to 84, "Electron impact ionization cross sections of phosphorus and arsenic molecules", DOI 10.1051/jphys:0198400450107700. Molecules from thermal effusion, 0 to 200 eV. Direct ionization maxima: P4 17, P2 7.8 pi a0^2; dissociative ionization to X_n+ (n = 1, 2, 3) 1.4 to 3.8 pi a0^2; accuracy about 16%. Per-fragment values not seen. [S, abstract via search; PDF blocked by captcha] https://jphys.journaldephysique.org/articles/jphys/abs/1984/01/jphys_1984__45_1_77_0/jphys_1984__45_1_77_0.html
  - Implied at the cross-section maximum (about 70 to 100 eV): P+/P4+ about 0.08 to 0.22; P+/P2+ about 0.18 to 0.49. [calc, depends on which fragment gets which value]
- P4 appearance energies (NIST ion energetics, https://webbook.nist.gov/cgi/cbook.cgi?ID=C12185103&Mask=20): IE 9.08 to 9.34 eV (PI/PE); AE P+ 14 eV (EI, Carette and Kerwin 1961); P2+ 12.85 eV (PI); P3+ 12.54 eV (PI). [V]
- P2 (https://webbook.nist.gov/cgi/cbook.cgi?ID=C12185090&Mask=20): IE 10.53 eV (evaluated); AE P+ 15.1 +/- 0.3 and 15.9 eV (EI). [V]
- PCl3 (https://webbook.nist.gov/cgi/cbook.cgi?ID=C7719122&Mask=20): AE P+ 16.8 +/- 0.1 (Ozgen 1983), 18.5, 21.0, 21.2 eV; PCl+ 14.5 to 16.8; PCl2+ 11.1 to 12.3 eV. [V]
- PH3: P+ appearance about 16 to 17 eV (project notes cite the Innsbruck PH3/PD3 study). [S here]
- P atom IE 10.49 eV (standard value). [S]
- Phosphorus sulfides: "Mass spectrometric studies of the phosphorus sulphides", J. Chem. Soc. A 1971, 243 (https://pubs.rsc.org/en/content/articlelanding/1971/j1/j19710000243). Page returned 403; intensities not obtained. [S, existence only]
- P4O10 / P4O6 vapour: Muenow, Uy and Margrave, J. Inorg. Nucl. Chem. 32 (1970) 3459 (cited secondarily for laser vaporisation of P4O10 giving mostly PO, PO2, P2O, P2O4, P2O5 fragments, little P4O10). Knudsen-cell work on hexagonal P4O10 reports vapour mainly P4O10 with P4O9 and P4O8 (about 10:3:1). EI fragment tables not obtained. [S] A AgPO3 Knudsen EI study reports PO+ as the most intense P-oxide ion above about 600 C. [S]
- H3PO4 vapour EI spectrum: none found. Mogul et al. 2021 argue by analogy with H2SO4 (S+ at 1% or less of parent) that H3PO4 gives very little P+. [V for their statement]
- PSCl3, P4S3: no EI table found. By analogy with POCl3 and PCl3, PSCl3 should give PSCl2+ base and small P+, PS+ (62.946) and PCl+. [inference]

### 1.4 Quick check of the LNMS channels for elemental and chloride carriers [V counts; calc]

Source: PDS4 pv_lnms_gas_samples, local copy /tmp/claude-0/s/021007630995/scratchpad/dl_pds4_lnms/gas_samples.csv.
In-cloud scans 59.9, 58.3, 55.4, 54.0 (30 eV), 52.7 (22 eV), 51.3, 50.3 km:

| Channel (amu) | Candidate ion (exact) | Counts per scan | Sum |
|---|---|---|---|
| 30.973 | P+ 30.974 | 3, 6, 7, 9, 7, 11, 5 | 48 |
| 61.977 | P2+ 61.948 | 0, 0, 1, 0, 0, 0, 0 | 1 |
| 123.920 | P4+ 123.895 | 0, 0, 0, 1, 0, 1, 0 | 2 |
| 93.920 | (P3+ is 92.921, not sampled) | 0 | 0 |
| 100.990 | PCl2+ 100.912 (offset 0.08) | 0 | 0 |
| 62.994 | PO2+ 62.964 (offset 0.03) | 0, 0, 0, 0, 0, 1, 1 | 2 |
| 47.000 | PO+ 46.969 (shared with 13C16O18O+) | 14 to 94 | |

- With P+/P4+ at most about 0.22, 48 P+ counts imply at least about 200 P4+ counts (more if part of P+ is from other sources). Observed 2. P2 vapour (P+/P2+ at most about 0.5) needs at least about 100 at 61.977; observed 1. Caveat: 61.977 and 123.920 are offset by 0.025 to 0.03 amu from the ion centres; with resolution about 1/300 to 1/440 the peaks are 0.15 to 0.4 amu wide, so the offsets cost little sensitivity, but this should be checked with the calibration peak shapes (01_calibrate_peak_shape.py). [calc; inference]
- PCl3 would put about 30 times P+ at PCl2+; the 100.990 channel is 0.08 amu high, which may be on the wing, but zero counts in every scan leaves no room. [calc]
- Below the clouds (25.9 to 0.2 km) 61.977 rises to 50 to 190 counts and 62.994 to 200 to 720, while 30.973 is 20 to 48. Isobars at 61.977 include Na2O+ (61.974) as well as P2+; at 62.994 include PO2+ (62.964) and 63Cu+ (62.930, further off). Not assessed here; flagged as a lead only. [V counts; inference]

## 2. Venus phosphorus literature

### 2.1 VeGa 1 and 2 aerosol XRF (Andreichikov 1987)
- Primary: Andreichikov B. M., Kosm. Issled. 25 (1987a) 721 to 736 and 25 (1987b) 737 to 743 (citations as listed by Petkowski et al. 2024). Not read (Russian, no online copy found). [S]
- Petkowski et al. 2024 (arXiv:2401.04708, https://arxiv.org/abs/2401.04708), Sec. 3.3: "In the altitude range of 52 to 47 km, the abundance of phosphorus appears to be on the same order as the abundance of sulfur (Andreichikov, 1987a, 1987b). Phosphorus is most plausibly in the form of P(V) acids or oxides, such as H3PO4, H4P2O7, etc." and "Above 52 km, no phosphorus was detected." Footnote: VeGa XRF "could not measure elements lighter than phosphorus, Z <15". [V]
- Bains et al. 2021 supplement (arXiv:2009.06499v2): VeGa "found fluctuating level of phosphorus ... In the altitude range of 52 and 47 km the abundance of phosphorus appears to be in the same order as the abundance of sulfur ... Above 52 km no phosphorus was detected, and at 47 km the probe appeared to fail." [V]
- Krasnopolsky 1989 (Icarus 80, 202) model composition at the Vega 2 site: P2O5 + H2O, 25 to 52 km, 5 mg m-3; Krasnopolsky also said no reliable abundances of P can be derived from the VeGa data. [V via this project's iron notes, research_notes/venus_cloud_iron_insitu.md]
- Krasnopolsky AGU 2020 abstract (2020AGUFMP091.0001K): "Phosphorus dominates below 51.5 km with traces of sulfur and no chlorine". [S, earlier ADS snippet; SciX blocked]
- Note: the XRF instrument was switched off below 47 km, so there is no VeGa P measurement in the lower haze. [V via iron notes]

### 2.2 Milojevic, Treiman and Limaye 2021
"Phosphorus in the Clouds of Venus: Potential for Bioavailability", Astrobiology 21, 1250 to 1263, DOI 10.1089/ast.2020.2267 (https://doi.org/10.1089/ast.2020.2267). Abstract (PubMed 34342520): "The VeGa data indicate that a plentiful phosphorus layer exists within a layer that reaches into the lower venusian clouds and exceeds minimum P abundances for terrestrial microbial life. Extreme acidification of airborne phases ... may facilitate P solubilization". [V abstract only] Discussion of P4O6 and H3PO4 speciation inside the paper not read. A related AGU 2020 abstract (2020AGUFMP091.0003B, "Possible Forms of Phosphorus in the Venus Cloud Deck") states that if P exists, thermochemistry predicts P4O6 as its major gas, and P4O6 can react with H2SO4 to form H3PO4 that precipitates. [S]

### 2.3 Bains et al. 2021, phosphine production
"Phosphine on Venus Cannot Be Explained by Conventional Processes", Astrobiology 21, 1277 to 1304, DOI 10.1089/ast.2020.2352 (arXiv:2009.06499).
- Thermodynamic speciation: "P4O6 is thermodynamically preferred over P4O10 in Venus' lower atmosphere (<35 km)"; "P4O6 and H3PO4 are the thermodynamically dominant phosphorus species in the lower (<35 km) and the upper (>35 km) atmosphere"; "by far the dominant species in the cloud layer is phosphoric acid (H3PO4)"; "phosphorous acid (H3PO3) cannot exist in gas phase". [V]
- Reactions of P4O6 with HCl model PCl3 as a co-product (e.g. P4O6 + 6HCl gives H3PO4 + PH3 + 2PCl3 notionally), and P4O6 + 3H2S gives P4S3; they note P4O6 "is oxidized in sulfuric acid to H3PO4 (Krasnopolsky 1989)". [V]
- They use the P4O10 vapour pressure over solid P4O10 (DIPPR fit) as an upper estimate of gas-phase P above the cloud base. [V]
- Later: Bains et al. 2023a showed PH3 formation from P4O6 is unfavourable whatever the P4O6 free energy, and "the existence of P4O6 itself in the atmosphere of Venus ... is uncertain"; Wunderlich et al. 2023 PH3 upper limit 2 ppb (50 to 60 km) from P4O6 photochemistry. [V via Petkowski 2024]

### 2.4 Mogul et al. on P+ and carriers
- Mogul et al. 2021, GRL 48, e2020GL091327, DOI 10.1029/2020GL091327, https://pmc.ncbi.nlm.nih.gov/articles/PMC8244101 :
  - P+ fitted at the 30.973/31.006 pair together with HNO+; "Calculated counts for P+ were the highest at 51.3 km, and below the detection limit at >=61.9 km". [V]
  - "no other parent neutral gases, other than PH3, could fully account for the presence of +P". Rejected alternatives: PCl3 (PCl3+ hidden by 136Xe; PCl2+ 100.912 essentially 0 counts at 100.990; PCl+ 65.943 not sampled); H3PO4 (fragments isobaric with SOx+, 0 counts at H3PO3+ and H2PO4+ positions; by analogy with H2SO4 "yields for fragmentation of H3PO4 to P+ may also be very low"); P2O5 (parent survival through the pinched inlets unlikely); elemental P, PO, PO2 not gases at cloud conditions. [V]
  - 51.3 km mass-34 composite: 18% H2S (4 counts), 82% PH3 (19 counts); PO+ and PO2+ listed as potentially co-present isobars of HNO2/HNO3-related ions; "several tentative PxOy species". [V]
- Mogul, Limaye and Way 2023, Icarus 392 (CO2 profile and analytical model): suggests 78.053 amu could include P2O+ "from the dissociation of phosphorus anhydrides (PxOy) at the LNMS inlet" (alongside DMSO and AsH3+). [V, accepted manuscript text]
- Mogul, Zolotov, Way and Limaye 2025, JGR Planets 130, DOI 10.1029/2024JE008582 (aerosol thermal / evolved gas interpretation, inlet temperature up to about 460 C):
  - Treats the LNMS as an evolved gas analyser of aerosols trapped in the crimped inlet. [V]
  - "The release of phosphorous acid (H2PO3) from the aerosols (and/or lower atmospheric gases) is supported by the respective spikes at >=420 C at the mass position assigned to H2PO3+ and HSO3+ (isobaric species)". [V]
  - "preliminary peak fits ... (at 31 u) show trace counts for P+ at < 25 km (<=30 counts), yet no counts during the clog. However ... trace counts of P+ (<=8 counts) were measured in the clouds before the clog at ~60 to 50 km ... potentially consistent with the tentative detection of phosphorus at ~52 to 47 km by X-ray radiometry on Vega 1 and 2". [V]
  - Hx+1POy+ ions listed as isobars of the HxSOy+ family in their Fig. 10. [V]
- Mogul et al. 2027 (EPSL 699, 120500, iron sulfate in aerosols): no phosphorus statements found by text search. [V]
- Interpretive note: the 2025 pyrolysis picture puts P release at the hottest inlet temperatures (420 C and up, i.e. near the surface), which matches a P(V) acid / P4O10 source below the clouds but not the in-cloud P+ (cold inlet, about 30 to 75 C, and the outside-gas model wins over the released-gas model by 68 log units in this project's fits). [inference]

### 2.5 Abiotic PH3 sources
- Truong and Lunine 2021, PNAS 118, e2021689118 (https://doi.org/10.1073/pnas.2021689118): deep-mantle phosphides extruded by explosive volcanism and injected into the clouds, reacting with H2SO4 to make PH3; sufficient if Venus has episodes of active plume volcanism. [S abstract] Rebutted by Bains et al. 2022 PNAS letter (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8851506/): explosive volcanism rare and required magma flux far higher. [S]
- Omran et al. 2021, Astrobiology 21, 1264 to 1276, DOI 10.1089/ast.2021.0034: two abiotic routes, corrosion of large impactors ablating near the cloud layer, and reduced P compounds in the subcloud layer; "the detection of a simple, single gas, phosphine, is likely not a decisive indicator". [V abstract, PubMed 34551269]
- Relevance to P+ carrier [inference]: these routes predict PH3 (or phosphides that hydrolyse to PH3 in acid), which the LNMS fragment ratios disfavour as the sole in-cloud carrier.

### 2.6 Greaves et al., later work (see also research_notes/Open items December 2026/jcmt_phosphine_data.md)
- Greaves et al. 2021 Nat. Astron. 5, 655 (discovery); 2021 "Re-analysis of Phosphine in Venus' Clouds" (arXiv:2011.08176, ALMA 1 to 4 ppb); 2021 Nat. Astron. 5, 726 (robustness reply); "Recovery of Spectra of Phosphine" (arXiv:2104.09285); Greaves et al. 2022 MNRAS 514, 2994 (SO2 contamination about 2%). [V via project note]
- JCMT-Venus (Clements 2024, arXiv:2409.13438): preliminary PH3 about 0.3 ppm near 55 km, "broadly consistent" with Pioneer Venus mass spectrometer levels. Note that this comparison relies on Mogul 2021's PH3 assignment, which is the thing being questioned here. [V via project note; inference]

## 3. Thermochemistry: what can enter a 250 to 460 C inlet as gas

| Species | Volatility | Fate in hot concentrated H2SO4 |
|---|---|---|
| PH3 | bp -88 C [S] | oxidised to H3PO4 by sulfuric acid; clouds are a sink (Bains 2021) [V] |
| P4 (white) | mp 44 C, bp 280 C [S]; vapour pressure substantial at 250 C | oxidised by hot conc. H2SO4 to H3PO4 + SO2 [S, textbook] |
| P2 | only significant above about 800 C in P4 vapour [S] | n/a |
| PCl3 | bp 76 C [S] | reacts with H2SO4 and water; HCl + P(V) acid does not make PCl3 under these conditions (thermodynamically uphill without a reductant) [inference] |
| POCl3 | bp 106 C [S] | hydrolyses to H3PO4 + HCl [S] |
| PSCl3 | bp 125 C [S] | hydrolyses [S] |
| P4O6 | mp 24 C, bp 173 C [S] | oxidised to H3PO4 in H2SO4 (Krasnopolsky 1989 via Bains 2021) [V] |
| P4O10 | sublimes about 360 C (hexagonal) [S]; DIPPR fit: 0.08 Pa at 50 C, 126 Pa at 150 C, 8.7 kPa at 250 C, 38 kPa at 300 C, 1.6 bar at 360 C, 9 bar at 460 C [calc from the equation quoted in Bains 2021 supp.] | hydrates to H3PO4 / polyphosphoric acids; activity very low in aqueous acid |
| H3PO4 | decomposes rather than boils (Bains 2021) [V]; boiling solutions "give off very nearly pure water" over 0 to 100% H3PO4 and almost pure water up to about 300 C, then increasing P2O5 in the vapour (PCS Purified Phosphoric Acid technical bulletin, https://isolab.ess.washington.edu/resources/H3PO4.pdf) [V; numeric values in the PDF are font-garbled] | dehydrates to H4P2O7 and polyphosphoric acids above about 200 C [S] |
| P4S3 | mp 173 C, bp 408 C [S] | oxidised [inference] |

Implications [inference]:
- In the cloud (inlet roughly 30 to 75 C), no P(V) species has meaningful vapour pressure; only PH3, P4O6, PCl3/POCl3 or P4 could be gas-phase, and all but PH3 are fragment-pattern-excluded above. PH3 is excluded as sole carrier by P+ strength and 22 eV behaviour.
- Below about 25 km (inlet 270 to 460 C), P4O10 or HPO3/P4O10-rich vapour from dehydrating phosphoric acid in the clogged inlet is plausible. That source predicts strong PO+ and PO2+ (consistent with the weak below-cloud PO+/P+ bound of 6 to 9.5) and onset at the hottest temperatures, as Mogul 2025 see for H2PO3+/HSO3+.
- A reduced carrier reaching the hot inlet would be oxidised by trapped H2SO4; a reduced P source therefore has to be downstream of the acid (inside the vacuum system) or the P must arrive in a form that survives.

## 4. Possible instrumental phosphorus sources

- LNMS documentation: the Hoffman et al. final report (NTRS 19820016408) and the 1979 to 1981 papers name a "vacuum sealant substance", Zr-Al and Zr-graphite getters, ion pumps, tungsten filaments, tantalum leaks, glass feedthroughs, a ceramic breakseal cap and molecular sieve 5A. Text search of my OCR copy found no lubricant, phosphate, phosphor-bronze or elastomer statement for the LNMS (the elastomer seal limit of 180 C quoted there is for the gas chromatograph valves). [V] Mogul et al. 2021 say they are aware of no LNMS contamination-control reports. [V via lnms_contamination_sources.md]
- Tricresyl phosphate and other phosphate esters: TCP is a common antiwear additive; an Aerospace Corp. report on phosphate ester additives in synthetic hydrocarbon space lubricants found TCP is lost by evaporation in vacuum and can self-contaminate spacecraft (DTIC ADA305554 or ADA357652, from search) [S]. EI spectra show TCP gives essentially no P+ (cresyl isomers: 31 not in the peak list; TPP 0.27%) and strong 91, 165, 77, 65, 368 ions [V]. Disfavoured as a P+ source unless cracked to P atoms on the filament [inference].
- Fomblin / Krytox PFPE: no phosphorus. Relevant only as a CF+ (30.998) neighbour of P+, already handled in 15_pplus_overlap.py. [inference]
- Phosphor bronze (Cu-Sn with roughly 0.01 to 0.35% P) in springs, contacts and connectors; electroless nickel (Ni-P, several to about 13 wt% P) on aluminium or steel parts; phosphate conversion coatings and phosphoric-acid anodising on aluminium for bonding; P2O5-bearing sealing glasses. All are common in 1970s flight hardware, none is documented for the LNMS. Volatile P from them would need acid attack (hot H2SO4 is oxidising, so mostly H3PO4, not PH3) or very high temperature. [S general; inference]
- Hot-filament chemistry: Umemoto et al. 2012, JJAP 51, 086501 (DOI 10.7567/JJAP.51.086501): PH3 decomposes by more than 50% on tungsten wires above 2000 K, with P and H atoms the main surface products; Umemoto et al. 2014 JJAP: atomic P detected in the gas phase from PH3, triethylphosphine or P2/P4 on heated metal wires, with wire-material dependence. [S abstracts via search] This is the mechanism by which a P-bearing gas (even an ester or P4O6/P4) could appear as parent-like P+ at 22 eV in an EI source with W filaments. [inference] A lab test with a hot-W EI source at 70/30/22 eV is the way to check it.

## 5. Ranking for the in-cloud P+ [inference]

1. Free P atoms produced at the hot filament from a P-bearing gas or a P deposit (fits parent-like 22 eV behaviour, weak PO+, absent P2+/P4+); the underlying gas remains unknown (PH3 itself would partly work this way and would also suppress PH3+ relative to P+).
2. PH3 with a non-standard fragment ratio (disfavoured at p about 0.02 to 0.09 in this project).
3. P4/P2 vapour, PCl3, POCl3, PSCl3, phosphate esters, H3PO4/P4O10: excluded or strongly disfavoured by missing P4+/P2+/PCl2+ counts, PO+/P+ ratios, or volatility.

Below the clouds, a P(V) acid / P4O10 vapour from the hot clogged inlet remains viable, consistent with Mogul 2025.

## 6. Open items
- Read the J. Phys. 1984 full text for per-fragment P4/P2 cross sections and thresholds (captcha-blocked here).
- Obtain an EI spectrum of P4O10 / P4O6 vapour (Muenow et al. 1970; Knudsen-cell studies) and the 1971 RSC phosphorus sulfide paper.
- Check 61.977 and 123.920 sensitivities to P2+ and P4+ with the calibrated peak shapes.
- Search the Hoffman notebooks (Zenodo 10.5281/zenodo.15160195) for lubricants, plating (electroless Ni), phosphor-bronze parts and filament material.
