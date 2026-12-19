# Can free P atoms from the LNMS filament explain the in-cloud P+? Tests and Earth lab analogues

Background notes for reanalysis of the Pioneer Venus Large Probe Neutral Mass Spectrometer (LNMS).
Compiled 2026-12-16. Builds on research_notes/phosphorus_carrier.md and research_notes/lnms_contamination_sources.md (not repeated here).

Tags: [V] = I read the source text myself (PDF text, data file, or full page). [V*] = read through a fetch tool summary of the full text, not the raw text. [S] = search snippet, abstract, or secondary source only. [C] = my own calculation (scripts listed in section 6). [inference] = my reasoning.

Downloads (never executed): /tmp/claude-0/s/021007630995/scratchpad/dl_filament/
Calculation scripts: /tmp/claude-0/s/021007630995/scratchpad/calc_filament/ (beb_p.py, ratio.py)

## 0. Bottom line

1. Two different "filament" hypotheses need separating:
   (a) a filament or ion-source RESERVOIR: P deposited earlier sits on the hot W filament or source walls and is released as P atoms independent of the incoming gas;
   (b) filament CRACKING of an incoming P-bearing gas: a P-bearing gas that enters with the sample is decomposed on the hot W filament and some of it reaches the electron beam as free P atoms.
2. Hypothesis (a) is ruled out by the LNMS data themselves [C, from PDS4 counts]:
   - Pre-entry frames (15 to 21) and the first two atmospheric frames (64.2 and 61.9 km) read 0 counts at 30.973.
   - During the main clog (49.4 to 28.1 km, 10 frames, including one 30 eV and one 22 eV frame) the 30.973 channel holds 1 count in total, while the in-cloud mean was 6.4 counts per 70 eV frame. A constant (inflow-independent) source at the in-cloud level is excluded at P about 1e-26 (Poisson). The filament stayed hot and H2O and SO2 from the evaporating acid were abundant in the source during the clog, so the P+ source switched off with the gas inflow.
   - After the leak reopened (25.9 km) P+ came back only in step with CO2 and then rose with inlet temperature; no step or decaying tail that would signal a stored reservoir.
   - The 22 eV scan at 8.2 km reads 0 P+ while the 70 eV neighbours read 23 to 25: after the whole below-cloud exposure (from 25.9 km down) to whatever P-bearing gas made the below-cloud P+, the filament was NOT emitting free P atoms (an atom source would have given about 19 to 29 counts in that scan, from 1.18e-3 P+ per 13CO2+ count at 70 eV times R22 = 1.3 to 2.0). So no P memory built up on the filament even under the heaviest P exposure of the descent.
   - Lab support: Umemoto et al. (2014) found by electron probe microanalysis that heated metal wires are "not phosphorized" by PH3 or P4/P2 exposure [S, abstract]. At W filament temperatures (about 2200 to 2500 K) P does not accumulate.
3. Hypothesis (b) cannot be ruled out with the flight data. It is not really an alternative to a gas-phase origin: it still needs a P-bearing gas in the inflow; it only changes which ion you see. The only in-flight handle is the electron energy dependence, and with 7 counts at 22 eV it is weak:
   - Observed in-cloud ratio R22 = [P+/13CO2+](22 eV) / [P+/13CO2+](70 eV) = 1.23 (68% CI 0.74 to 2.00; 95% CI 0.46 to 2.83). R30 = 0.96 (68% CI 0.61 to 1.49). [C]
   - Predicted R22: free P atoms 1.3 to 2.0; P+ from P4 about 1.0 to 1.4; from P2 0.9 to 1.1; from PCl3 0.6 to 0.8; from PH3 0.56 to 0.73. [C, BEB and threshold-shape estimates, section 4]
   - So free atoms are mildly favoured over PH3 (PH3 sits near the lower 68% bound), but not decisively. The earlier project claim "stays parent-like at 22 eV" is right in sign but this test alone is about a 1 to 1.5 sigma effect.
   - Below the clouds the picture is clear: R22 < 0.13 (68%), < 0.26 (95%) and R30 = 0.44 (0.30 to 0.64), i.e. a P+ appearance energy of roughly 19 to 21 eV or higher: a dissociative fragment of a molecule (consistent with P-oxide or acid vapour from the hot inlet), definitely not free atoms. [C]
4. Existing Earth lab comparisons:
   - Atomic P: Freund et al. (1990) measured absolute P atom single ionization cross sections from threshold to 200 eV (fast neutral beam) [S]; Santos and Parente (2008) reproduce them with BEB plus excitation-autoionization [S]. This is the reference curve for "free P".
   - PH3: Maerk and Egger (1977) measured partial cross sections of PH3+, PH2+, PH+, P+ from threshold to 180 eV, P+ appearance energies 17.2, 18.8 and 23.5 eV [S]. Reference curve for "PH3 parent".
   - A modern EI test with PH3 and a hot iridium filament exists: Nikolic and Zhang (2025, JPL ion trap, Y2O3-coated Ir filament at about 1300 K) measured P+/PH3+ = 0.320 at 70 eV, identical to NIST 0.318 [V*]. So in that source, filament cracking of PH3 did not add measurable free-P P+. It did not test 22 eV, a W filament, or filament temperatures near 2300 K.
   - Hot-wire P-atom production: Umemoto et al. 2012 (PH3 on W, more than 50% decomposed above 2000 K, P and H atoms the main surface products), 2014 (P atoms from PH3, triethylphosphine and P4/P2 on several metals, wire not phosphorized), 2015 (wire-material dependence for PH3) [S]. These are Cat-CVD reactors (large wire area, mTorr to Pa pressure), not EI sources, so the cracked fraction does not transfer directly.
   - No published RGA/EI study found that reports P+ "filament memory" after phosphine, P4, H3PO4 or P2O5 exposure. Semiconductor fab RGA literature I could find does not address it (section 3.4).
5. Instrument details: LNMS had dual tungsten filaments; the prime filament did not fail (the redundant one would have switched in automatically) [V]. Filament emission current, filament temperature and ion-source temperature are not given in any text I could read. Ion source cavity pressure 1e-8 bar or less [V, Mogul 2025]. Unlike the Galileo probe MS, which isolated and separately pumped its filaments to suppress filament chemistry [V], nothing in the LNMS descriptions mentions filament isolation, so the filament was presumably exposed to the sample gas [inference].
6. An LNMS flight spare existed and was used pre/post-flight with the Venus Atmosphere Simulator (VAS) [V, Mogul 2025 citing Hoffman et al. 1980]. I found no evidence it survives or has been used recently. The Galileo probe MS had a refurbished engineering unit used at Goddard for post-flight calibrations [S].
7. Recommended decisive test: an EI source with W filament (ideally the LNMS-type geometry) scanned at 70, 30 and 22 eV with (i) PH3, (ii) P4 vapour, (iii) a P-free blank after exposure, varying emission current and filament temperature (section 5).

## 1. LNMS ion source: what is documented

Primary sources: Hoffman et al. Final Report (NTRS 19820016408), which reprints Science 203, 800 (1979), J. Vac. Sci. Technol. 16, 692 (1979), IEEE Trans. Geosci. Remote Sens. GE-18, 80 (1980). https://ntrs.nasa.gov/api/citations/19820016408/downloads/19820016408.pdf (local OCR: scratchpad/pdfs/hoffman1982.txt).

| Item | Value | Tag / source |
|---|---|---|
| Ion source type | electron bombardment (impact) | [V] IEEE 1980 |
| Filament | "Dual tungsten filaments were provided as a redundant ionization source" | [V] IEEE 1980 |
| Filament use in flight | "Had the prime filament failed during flight, the redundant filament would have automatically been activated"; the 16 bit command word "selected the prime filament" in checkout/cruise | [V] IEEE 1980 |
| Electron energy | normally 70 eV; reduced to 30 and 22 eV on successive scans three times | [V] Science 1979; IEEE 1980 |
| Low eV purpose | "at 22 eV essentially no Ne is ionized"; doubly charged ions negligible | [V] Science 205 (1979) in Final Report |
| Gas entry | gas through the leaks "enter the ion source in a partially collimated molecular beam" | [V] JVST 1979 |
| Source pressure | VCV and getter keep "<10^-5 Torr" (OCR unclear) in the source cavity; Mogul 2025: ion source cavity 1e-8 bar or less | [V] JVST 1979 (OCR); [V] Mogul 2025 |
| Source pumping | Zr-Al getter behind VCV, 2 L/s ion pump on the source cavity; source and analyzer separated by a narrow aperture (pressure ratio up to 700) | [V] JVST 1979 |
| Bakeout | instrument baked in an oven on UTD manifolds; getters and sieve activated at 250 C | [V] JVST 1979 |
| Filament material beyond "tungsten" (thoriated? rhenium-W?) | not stated | none found |
| Emission current | not stated | none found |
| Filament temperature | not stated | none found |
| Ion source temperature | not stated (the source sat in the probe pressure vessel, internal temperatures normal per Seiff 1995 via Mogul 2023) | [V] for the absence |
| Filament isolation from sample gas | not mentioned | [inference: exposed] |
| Filament deposits or memory | not mentioned | none found |

Notes:
- Mogul 2021, 2023, 2025 and 2027 texts (local copies in scratchpad/pdfs) contain no mention of the filament, emission current or filament chemistry (text search for filament, tungsten, emission, W+). [V]
- Mogul et al. 2023 say most engineering, pre-flight testing and in-flight diagnostic information "remain in restricted documents in the PV mission archive at the NASA Ames Research Center" [S, via search summary of the Icarus 2023 text]. Mogul 2027 says the PVLP Final Report (1978) "can be reviewed upon request at the NASA Ames Research Center Archives" [V]. These, not the journals, are where emission current and filament temperature would be.
- Tungsten typical numbers (generic, not LNMS): W cathodes run at 1900 to 2200 C (about 2170 to 2470 K); ThO2/Ir at about 1400 C. "At this high operating temperatures, contaminating electronegative gases ... are rapidly evaporated from the filament surface"; W shows "increased reactivity with chemically active gases that react at the filament to produce other gases"; "emission of positive ions and neutrals from heated surfaces" gives a pressure-independent background in gauges. [V] SRS application note "Bayard-Alpert Gauge Filaments: Tungsten or Thoria?" https://xdevs.com/doc/Stanford_Research_Systems/www.thinksrs.com-IG1filamentsapp.pdf
- Tungsten as a P sink/source [inference]: at 2200 to 2500 K, P adatoms should desorb promptly (Umemoto: wires not phosphorized), so the filament acts as a fast cracker, not a reservoir. Tungsten phosphides decompose well below these temperatures [S, general].
- Quick check of the LNMS channels nearest W+ (181.931, 182.903, 183.884) and 182WO+ (197.941): 0 to 2 counts in every frame, no trend [V counts; C]. No evidence of filament material evaporation or oxidation products reaching the detector. Weak test only.

### 1.1 Hoffman PI notebooks (Zenodo 10.5281/zenodo.15160195)
- Record "Laboratory Notebooks for the Pioneer Venus Large Probe Neutral Mass Spectrometer": J. H. Hoffman notebooks 1976 to 1979 from the W. B. Hanson Center for Space Sciences archive (UT Dallas), CC BY 4.0, supplement to dataset 10.5281/zenodo.15159583. 48 PDF parts (3.4 GB): Book2 (labelled "CML", 3 parts), Book3, Book4 (4 parts), Book5 (4), Book6 (3), Book7 (3), Book8 (2), Book9 (5), Book10 (5), Book11 (4), Book12 (5), Book13, Book14 (5), Book14a (3). Sizes from 0.4 MB to 170 MB per part. [V*, Zenodo record page via fetch] https://zenodo.org/records/15160195
- The record has no description of contents. Direct downloads (even the 3 MB parts) and the Zenodo API returned HTTP 403 "unusual traffic" from this environment, so I could not inspect any page. Contents NOT checked. They are scanned notebooks (presumably handwritten), so text search will need OCR or manual reading. Mogul 2025 cites Book 2 part 2 p. 45 for inlet passivation [V].
- What to look for: "filament", "emission" (current settings, e.g. tens of uA to mA), "W" or "thoriated", "ion source temperature", filament burn-out or replacement logs, VAS runs with H2SO4, any PH3 or phosphate test, and the flight spare serial / disposition.

## 2. Flight spare and analogous probe mass spectrometers

- LNMS flight spare: Mogul et al. 2025 (JGR Planets 130, e2024JE008582, sec. 4.3.1): "the release of SO2 from H2SO4 was partly replicated using a Venus atmospheric simulator and an LNMS flight spare" (H2SO4 on a Ta inlet, up to 325 C, CO2 present; SO2 and H2O released at about 250 C; also SO2 release after SO3 flow). Source: Hoffman, Hodges, Donahue and McElroy 1980, JGR 85, 7882. [V for Mogul's statement; the JGR paper itself returned 403 at Wiley]
- I found no record of where the spare is now, or any recent use (Mogul et al. work is data reanalysis plus thermodynamic modelling; their 2022 LPSC/abstract and 2023 to 2027 papers use archived control data only). [V for the papers I read; S for absence]
- Galileo Probe Mass Spectrometer (GPMS, Goddard / Univ. Michigan): "miniature, dual filament ion source"; electron energies 75, 25, 15 eV; "Chemical reactions of gases on the surfaces of the hot filament are minimized by isolation through narrow slits and by separate pumping of the filament region"; gas leaves the capillary leak directly through the electron beam (direct beam to randomized component about 5:1). [V] Niemann et al. 1992 Space Sci. Rev., PDS copy https://pds.nasa.gov/data/gp-j-asi-3-entry-v1.0/gp_0001/DOCUMENT/SSRNMS.ASC
  - Post-encounter calibrations used "a refurbished engineering unit mass spectrometer nearly identical to the flight instrument" (Mahaffy et al. 2000) and a "duplicate GPMS experimental unit at NASA's Goddard" (Wong and Mahaffy, DPS 2001). [S] https://public.websites.umich.edu/~atreya/Articles/2000_Noble_Gas.pdf ; https://aasarchives.blob.core.windows.net/archives/BAAS/v33n3/dps2001/205.htm
  - Relevance [inference]: the GPMS design explicitly treated filament chemistry as a known problem in probe MS. A GPMS-type unit (if still operable) is the closest surviving heritage hardware to run a filament P test, though it is a quadrupole, not a magnetic sector.
- Venera 11/12 MS (Istomin et al., NASA TM-75477): RF analyzer, emission current listed as "0.4 amp" (probably 0.4 mA), ionizing potential 40 V; identical "instruments which remained in the laboratory" were used for checks. [V] https://ntrs.nasa.gov/api/citations/19790017794/downloads/19790017794.pdf . Not relevant to P, noted as another case where ground twins existed.

## 3. Earth lab analogues

### 3.1 Hot-wire (Cat-CVD) decomposition of P compounds
- Umemoto, Nishihara, Ishikawa, Yamamoto 2012, JJAP 51, 086501 (DOI 10.1143/JJAP.51.086501): PH3 decomposed by more than 50% on W wires above 2000 K (mass spectrometric measurement); H, P, PH, PH2 detected by laser spectroscopy; P and H atoms are the major surface products; with excess H2 the apparent decomposition is small because of cyclic decomposition/deposition/etching that regenerates PH3. [S, abstract fragments via search] https://hero.epa.gov/hero/index.cfm/reference/details/reference_id/1754949
- Umemoto, Kanemitsu, Kuroda 2014, JJAP 53, 05FM02: "Vacuum-ultraviolet laser-induced fluorescence identified atomic phosphorus in the gas phase when phosphine, triethylphosphine, or molecular phosphorus sublimated from solid red phosphorus was decomposed on heated metal wire surfaces. Atomic phosphorus was found to be one of the major products in all systems, and its density increased monotonically with wire temperature but showed saturation at high temperatures. A wire material dependence ... was observed for molecular phosphorus ... EPMA measurement showed that the wires are not phosphorized when heated in the presence of phosphine or molecular phosphorus." [S, Crossref abstract] https://doi.org/10.7567/JJAP.53.05FM02
- Umemoto 2015, Thin Solid Films 575, 9 to 11, "Dependence of the catalytic decomposition of PH3 on wire material" (DOI 10.1016/j.tsf.2014.10.015). Abstract not obtained. [S, title only]
- Larsen, Buchan, Stringfellow 1987, J. Cryst. Growth 85, 111: PH3 pyrolysis (with D2 carrier, MS detection) below 600 C gives only H2 as gas product; reaction entirely on surfaces (InP, silica). [S, NTRS abstract] https://ntrs.nasa.gov/citations/19880031503 . Relevance: on cooler surfaces PH3 leaves P behind (deposit), unlike the hot filament.
- Implication [inference]: on a hot W filament, P-bearing molecules that strike the wire leave as P atoms (and P2/P4 at lower T); P does not stay. The fraction of the incoming beam that strikes the filament in an EI source is small (geometry dependent, probably well under a few percent), but P atoms are ionized with roughly 10 times the 22 eV cross section of PH3 to P+ (section 4; rough, since the PH3 partial P+ cross section was not obtained: P atom BEB 1.6e-16 cm2 vs an assumed PH3 P+ partial of a few tenths of 1e-16 at 70 eV times a 22/70 shape factor of about 0.2) [C, rough], so a few percent cracking could noticeably raise low-eV P+. A molecular P carrier with weak P+ in its own EI spectrum (phosphate ester, P4O6, H3PO4 vapour) could thus show a filament-made P+ with atomic energy dependence.

### 3.2 EI measurements with phosphine and a hot filament
- Nikolic and Zhang 2025, "Calibration and Detection of Phosphine Using a Corrosion-Resistant Ion Trap Mass Spectrometer", Biophysica 5, 28 (DOI 10.3390/biophysica5030028), JPL. [V* via fetch of full HTML] https://www.mdpi.com/2673-4125/5/3/28/html
  - Filament: yttrium oxide coated iridium disk, about 1300 K at 1.55 A (emission about 4 uA at 7.1e-7 Torr); up to about 1900 K and more than 10 mA.
  - 70 eV PH3 ratios: P+/PH3+ = 0.320(9) (NIST 0.318), PH+/PH3+ = 0.124(7), PH2+/PH3+ = 0.327(13).
  - Reports stable EI "even in the presence of reactive gas species such as PH3 and H2S"; no discussion of memory, P+ background after exposure, filament reactions, or energy dependence.
  - Use [inference]: shows that with a cool oxide-coated Ir filament the PH3 pattern is the textbook one, i.e. no excess free-P P+. A W filament at 2300 K was not tested.
- Maerk and Egger 1977, J. Chem. Phys. 67, 2629 (DOI 10.1063/1.435174): partial ionization cross sections of PH3 and PD3 from threshold to 180 eV, double focusing MS, normalized to Ar. P+ appearance energies 17.2 +/- 0.3, 18.8 +/- 0.3 and 23.5 +/- 0.3 eV; P++ at 45.6 eV. [S, OSTI abstract and search summary] https://www.osti.gov/biblio/7097786 . Numerical P+ cross sections at 22, 30, 70 eV not obtained (paywalled); this is the paper to get for the PH3 comparison curve.
  - Thermochemical check [C]: PH3 to P+ + H2 + H threshold about 16.0 eV; to P+ + 3H about 20.5 eV (using dHf P 316.5, H 218.0, PH3 5.4 kJ/mol, IE(P) 10.487 eV). The measured 17.2 and 18.8 eV onsets sit between these.

### 3.3 Atomic P ionization measurements
- Freund, Wetzel, Shul, Hayes 1990, Phys. Rev. A 41, 3575: absolute single-ionization cross sections from threshold to 200 eV for 16 elements including P (fast neutral beam, about +/-10%). [S] https://scilit.com/publications/dbdf69ad68882fcf46c4ebfca5ee2330
- Santos and Parente 2008, Eur. Phys. J. D 47, 339: BEB direct ionization plus scaled-Born excitation-autoionization (3s3p4 states) for P, As, Sb, Bi; agrees with Freund et al. [S, abstract] https://docentes.fct.unl.pt/jps/publications/ionisation-phosphorus-arsenic-antimony-and-bismuth-electron-impact-0
- Numbers in this note come from my own BEB calculation (section 4), not from these papers.

### 3.4 RGA / fab phosphine monitoring literature
- I found no published report of P+ filament memory, P+ background after phosphine, P4, H3PO4 or P2O5 exposure, or P poisoning of RGA filaments. Searches of vendor notes (SRS, MKS, Pfeiffer) and MOCVD/MOVPE in situ MS papers returned only general statements: filament reactions with active gases [V, SRS note], detector fouling by MO compounds in MOVPE QMS (reason to prefer ion traps) [S]. [S for absence]
- SRS RGA100 manual: standard filament thoria-coated iridium; W filament is an optional replacement; "degas" uses 400 eV and 20 mA emission to clean the ionizer by "electron stimulated desorption". [V] https://www.npl.washington.edu/TRIMS/sites/sand.npl.washington.edu.TRIMS/files/manuals-documentation/SRS%20-%20RGA100%20manual.pdf

### 3.5 Source-surface ions (ESD), a third route
- Electron stimulated desorption (ESD/EID) ions from grid and wall surfaces (H+, O+, F+, Cl+, H3O+) are well-known spurious RGA peaks. Neave and Joyce 1976, J. Phys. D 9, 2195 (DOI 10.1088/0022-3727/9/15/010) identified m/e 1, 16 and 19 at 1e-9 to 1e-10 Torr as ESD ions, using the dependence of ion yield on extraction voltage, electron energy and partial pressures. [S, abstract via search] Pfeiffer notes ESD ions are discriminated by their different energy (field axis voltage) relative to gas-phase ions. [S] https://know-how-book.pfeiffer-vacuum.com/en/mass-spectrometers-and-residual-gas-analysis/quadrupole-mass-spectrometers-qms/ion-sources/index.html
- Relevance [inference]: P adsorbed on the grids as phosphate could in principle give P+ or PO+ by ESD, and ESD thresholds are low, so it would survive at 22 eV. The clog test (section 0, item 2) argues against any inflow-independent surface source, ESD included.

## 4. Ionization cross sections and the predicted 22/70 and 30/70 ratios

### 4.1 CO2+ from CO2 (normalizer)
Song, Cho, Karwasz, Kokoouline, Tennyson 2024, J. Phys. Chem. Ref. Data 53, 033102, Table 8 (recommended, updating Itikawa 2002): sigma(CO2+) = 0.676 at 22 eV, 1.34 at 30 eV, 2.13 at 70 eV (units 1e-16 cm2). [V] https://par.nsf.gov/servlets/purl/10536086
- Ratios: 22/70 = 0.317, 30/70 = 0.629. [C]
- The LNMS 12CO2+ channel (43.991) is near 1e6 counts in cloud; I normalized to 13CO2+ at 44.991 (same energy dependence, no dead-time issue). [inference]

### 4.2 Atomic P (BEB) [C]
- Orbital constants from a ROHF/aug-cc-pVTZ calculation for P(4S) with PySCF: 3p N = 3, U = 37.1 eV (B set to the experimental IE 10.487 eV); 3s N = 2, B(Koopmans) = 18.96 eV, U = 51.5 eV. Inner shells (2p B = 147 eV) contribute nothing below 70 eV.
- BEB total (3p + 3s), 1e-16 cm2: 15 eV 0.73; 20 eV 1.37; 22 eV 1.59; 25 eV 1.88; 30 eV 2.24; 40 eV 2.66; 50 eV 2.86; 70 eV 2.94; 100 eV 2.81.
- Ratios: 22/70 = 0.54 (0.63 for 3p alone), 30/70 = 0.76 (0.83 for 3p alone). Varying the 3s binding energy to 16.5 eV changes these by under 0.01.
- Caveats: BEB for neutral atoms often overestimates near the peak; excitation-autoionization (3s3p4) adds cross section between about 15 and 30 eV (Santos and Parente 2008), which would raise the 22/70 ratio further. Not compared against Freund et al. numbers (not obtained).

### 4.3 Dissociative P+ from molecular parents [C, approximate]
Shape-only estimate: BEB functional form with B set to the P+ appearance energy and U = B or 2B. Checked on CO2+ (B = 13.78 eV): this form gives 22/70 = 0.41 vs recommended 0.317 and 30/70 = 0.67 vs 0.629, so it overestimates the low-energy fraction by factors 1.30 (22 eV) and 1.07 (30 eV); "corrected" values below divide by these.

| Parent (P+ appearance energy, eV) | sigma(22)/sigma(70) | sigma(30)/sigma(70) | Predicted R22 = ratio / 0.317 (raw, corrected) | Predicted R30 (raw, corrected) |
|---|---|---|---|---|
| free P atom (10.49) | 0.54 to 0.63 | 0.76 to 0.83 | 1.70 to 1.99 (no correction applied; 1.31 to 1.53 if the CO2 bias also applied) | 1.21 to 1.32 |
| P4 (14.0, EI) | 0.43 to 0.48 | 0.70 to 0.76 | 1.36, 1.04 | 1.11, 1.04 |
| P2 (15.1 to 15.9) | 0.36 to 0.40 | 0.64 to 0.70 | 1.14, 0.87 | 1.02, 0.95 |
| PCl3 (16.8) | 0.25 to 0.28 | 0.56 to 0.61 | 0.79, 0.61 | 0.89, 0.83 |
| PH3 (17.2, Maerk and Egger) | 0.23 to 0.26 | 0.54 to 0.59 | 0.73, 0.56 | 0.86, 0.80 |
| (18.8) | 0.14 to 0.16 | 0.46 to 0.50 | 0.44, 0.34 | 0.73, 0.68 |
| (20.5, e.g. PH3 to P+ + 3H) | 0.06 to 0.07 | 0.38 to 0.42 | 0.19, 0.15 | 0.60, 0.56 |

Appearance energies from NIST WebBook as listed in phosphorus_carrier.md [V there]; PH3 from Maerk and Egger [S]. PH3 has three P+ onsets (17.2, 18.8, 23.5 eV), so its true R22 is likely at or below the 17.2 eV row. [inference]

### 4.4 Observed LNMS ratios [C; counts V from PDS4 gas_samples.csv]
P+ at 30.973 vs 13CO2+ at 44.991. In-cloud 70 eV pool: 59.9, 58.3, 55.4, 51.3, 50.3 km (32 P+ counts, 47,424 13CO2+ counts). Below-cloud 70 eV pool: 11.1, 10.2, 7.0, 6.2 km (97, 82,432). Intervals from the conditional binomial (Clopper-Pearson).

| Scan | P+ counts | 13CO2+ counts | R | 68% CI | 95% CI |
|---|---|---|---|---|---|
| 54.0 km, 30 eV | 9 | 13,824 | 0.96 | 0.61 to 1.49 | 0.41 to 2.07 |
| 52.7 km, 22 eV | 7 | 8,448 | 1.23 | 0.74 to 2.00 | 0.46 to 2.83 |
| 9.1 km, 30 eV | 10 | 19,456 | 0.44 | 0.30 to 0.64 | 0.20 to 0.84 |
| 8.2 km, 22 eV | 0 | 12,288 | 0 | 0 to 0.13 | 0 to 0.26 |

Reading [inference]:
- In cloud: compatible with free P atoms (1.3 to 2.0) and with P4/P2-like low thresholds; PH3 (0.56 to 0.73) is at or just below the lower 68% bound, i.e. disfavoured at roughly 1 to 1.5 sigma by this test alone. Not decisive.
- Below cloud: P+ threshold is high (R22 < 0.26 at 95% excludes atoms, P4, P2, PCl3, and PH3's 17.2 eV channel as the sole source); R30 = 0.44 points to an onset near or above 20 eV. Consistent with P+ as a minor fragment of P oxides or P(V) acid vapour from the hot clogged inlet (phosphorus_carrier.md section 3).
- Caveats: (1) no subtraction of the 31.006 neighbour (HNO+, CF+ etc.; 8 to 26 counts in cloud, 90 to 180 below) was applied here; the project's peak deconvolution should be used for a final number. (2) The 22 eV frames are single scans at different altitudes from the 70 eV pool; abundance changes with altitude add scatter. (3) Electron energy changes can alter source focusing and emission; normalizing to CO2+ removes the common part only.

## 5. Diagnostics that separate source-surface origin from gas-phase origin

| Diagnostic | Gas-phase (or prompt filament cracking of incoming gas) | Filament / wall reservoir or ESD | Available in LNMS flight data? | Result |
|---|---|---|---|---|
| Inlet closed (pre-entry, clog) | signal drops with inflow | signal persists | yes: frames 15 to 21, clog 49.4 to 28.1 km | P+ 0 to 1: no reservoir [C] |
| Lag / memory after exposure | follows inflow promptly | decaying tail after exposure, step on reopening | partly: post-clog recovery 25.9 to 19 km | follows CO2, then inlet T; no tail [C] |
| Electron energy dependence | parent atom: low threshold; fragment: high threshold | thermal P atoms: atomic (low threshold); ESD: low threshold, often weakly energy dependent | yes: 70/30/22 eV x3 | in cloud ambiguous (atom-like or PH3 at 1 to 1.5 sigma); below cloud molecular fragment [C] |
| Emission current | ion signal proportional to emission | thermal desorption grows faster than emission (filament hotter); ESD scales with emission and coverage | no (emission not varied in descent, as far as documented) | not testable |
| Filament temperature / switch to second filament | unchanged per unit emission | changes | no (prime filament never failed) [V] | not testable |
| Ion energy / peak position | gas-phase ions born in the ionization volume | ESD and surface ions born at electrode potentials, shifted energy; in a magnetic sector stepped to gas-phase peak tops they appear displaced in mass or weakened | possibly: compare 30.973 vs a fit of the full P+ peak shape if adjacent channels exist | not done; only two channels (30.973, 31.006) |
| Fragment pattern | parent-specific ratios (PH+/P+, PO+/P+, P2+/P+) | bare P+ (or PO+ for oxide surfaces) without parent ions | yes | in cloud bare P+, no P2+, P4+, PCl2+, weak PO+ (phosphorus_carrier.md) |
| Isotopes | n/a: P is monoisotopic (31P only) | n/a | no | isotope test unavailable for P |
| Correlation with other surface signals (W+, WOx+, H3O+, O+) | none | correlated | partially (W+ channels near 182 to 184, 197.941) | W-related channels 0 to 2 counts [C] |

## 6. Suggested lab test (Earth)

Goal: measure R22 and R30 (P+/CO2+ at 22 and 30 eV relative to 70 eV) and P+ memory in an EI source with a tungsten filament, with the gas beam geometry of a probe MS.

1. Hardware: ideally the LNMS flight spare (if it survives; check UT Dallas Hanson Center and NASA Ames Pioneer archive) or a GPMS engineering unit at Goddard; otherwise any EI source where W filament, emission current and electron energy can be set independently (many RGAs allow 22 to 100 eV and swap to W).
2. Gases, each mixed into CO2 at ppm levels: PH3 (known parent, compare with Maerk and Egger), P4 vapour from red P (Umemoto 2014 route; tests P4 to P+ and filament cracking), trimethyl phosphate or triethyl phosphate (weak-P+ carrier that could crack to P atoms), P4O6 or P4O10/H3PO4 vapour from a heated cell (the below-cloud candidate).
3. Measurements: (a) 70/30/22 eV scans normalized to CO2+; (b) repeat at two or three emission currents and with the filament isolated by a slit vs open, to quantify the filament-cracking share; (c) after each exposure, pump out and scan the blank at 70 and 22 eV for 1 to 2 hours to measure any P+ memory; (d) note the time constant.
4. Pass/fail for the Venus interpretation [inference]: if PH3 or phosphate esters in a W-filament source give R22 near 1.2 or higher, the in-cloud LNMS P+ can be explained as filament cracking of a molecular carrier and the "parent-like at 22 eV" argument no longer points to free gas-phase P. If R22 stays near 0.6 for PH3 and esters regardless of emission current, filament cracking is negligible and the in-cloud P+ needs a low-threshold gas-phase carrier (P4/P2-like) or is simply noise-level PH3.

## 7. Scripts and checks
- /tmp/claude-0/s/021007630995/scratchpad/calc_filament/beb_p.py: PySCF ROHF orbitals for P, BEB cross sections, threshold shape ratios, CO2 shape check.
- /tmp/claude-0/s/021007630995/scratchpad/calc_filament/ratio.py: observed R22, R30 with Clopper-Pearson intervals, predicted R values, clog Poisson test.
- Counts from /tmp/claude-0/s/021007630995/scratchpad/dl_pds4_lnms/gas_samples.csv (PDS4 bundle, OCR-derived; spot checks against scans not repeated here).

## 8. Open items
- Get Hoffman, Hodges, Donahue, McElroy 1980 JGR 85, 7882 (Wiley 403 here) for filament, emission and VAS/flight spare details.
- Get Maerk and Egger 1977 P+ cross section values at 22, 30, 70 eV, and Freund et al. 1990 P atom values, to replace the BEB and shape estimates.
- Read the Zenodo notebooks (blocked here) for filament settings and spare disposition.
- Apply the project's 31.006 deconvolution before quoting R22 in a paper.
- Ask NASA Ames (Pioneer Project Collection) about the 1978 PVLP Final Report and LNMS engineering documents.
