# Acid-stable chromophores and carbocations as Venus UV-absorber candidates

Compiled 2026-12-16. Companion to `organic_uv_absorber.md` (broad organics, carbon budget, Spacek target) and `uv_absorber_alternatives_and_probes.md` (inorganic and sulfur candidates, FeCl3, missions). Material already covered there is only referenced here, not repeated.

Tags: **[V]** = I read it in the source (PDF text or data file). **[S]** = search snippet, abstract, or secondary citation only. **[C]** = my own calculation, inputs stated. **[NV]** = background knowledge or inference, not checked against a source in this session; treat as a hypothesis until verified.

Downloads (curl, nothing executed) are in `/tmp/claude-0/s/021007630995/scratchpad/dl_dyes/`. That scratchpad can be cleared, so copy anything you need into the project. Helper scripts (written by me, not downloaded) are in `/tmp/claude-0/s/021007630995/scratchpad/scripts/` (`bandmetrics.py`, `gauss.py`).

---

## 0. Target used for scoring

- Spacek et al. 2026 (arXiv:2505.00880; Astrobiology 26(9):727, doi:10.1177/15311074261477502): decadic a(375) = 1278 cm^-1, a(455) < 54 cm^-1, so A455/A375 < 0.042 and AAE(375 to 455) > 16.4 [V via `organic_uv_absorber.md`; journal citation V via ScienceDaily page].
- Our own fits: a sharp-edged band with a red-side e-folding of about 20 nm fits about as well as FeCl3 (from the task brief).
- I scored every candidate with three numbers [C, script `gauss.py`]: A455/A375 (must be < 0.042), AAE(375 to 455) (must be > 16.4), and the e-folding length of the red wing between 400 and 420 nm (target about 20 nm).
- Side note [C]: the Perez-Hoyos 2018 Gaussian (centre 340 nm, FWHM 140 nm) itself gives A455/A375 = 0.18 and AAE = 8.8. So the Perez-Hoyos and Spacek targets are mutually inconsistent at 455 nm; any candidate that satisfies Spacek will look "too narrow" against the MESSENGER Gaussian.

Required concentration for a candidate with peak molar absorptivity eps (decadic, M^-1 cm^-1) at about 375 nm: c = 1278 / eps [C]. eps = 3e4 gives 0.043 M; eps = 8e3 gives 0.16 M.

Acidity reference [NV, standard tables of Hammett H0 vs wt% H2SO4, e.g. Jorgenson and Hartter 1963]: H0 about -6.6 at 75 wt%, about -7.3 at 80 wt%, about -8.9 at 90 wt%, about -10 at 96 to 98 wt%. Lower temperature makes the acid slightly more acidic on the H0 scale [NV]. This matters because several candidates exist only above about 90 wt%.

---

## 1. Summary table

Score columns from `gauss.py` [C] using the Gaussian approximation in the last column. "Fit" = passes A455/A375 < 0.042 and AAE > 16.4.

| # | Candidate (class) | lambda_max in H2SO4 (wt%) | FWHM | eps (M^-1 cm^-1) | Acid range where it exists | Route from simple precursors | A455/A375, AAE, e-fold | Fit? | Gaussian (centre, FWHM nm) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Protonated conjugated dienals or dienones (1-hydroxypentadienyl cations), aldol trimers of C2 to C3 carbonyls | Band 365 nm with shoulder 388 nm in 76 wt% (Van Wyngarden 2015) [V]; 370 nm in 10 M (about 64 wt%) H2SO4 from cis-pinonaldehyde (Wong 2024) [V] | 50 to 65 nm [C, estimated from typical cation band widths, NV] | about 2e4 to 4e4 [NV] | Enone and enal oxygen bases are protonated at H0 below about -4 [NV], so all of 75 to 98 wt% | Acid aldol condensation of acetaldehyde, propanal, acetone (Nozière and Esteve 2005/2007; Van Wyngarden 2015) [V/S] | 0.007, 25.5, 18.5 (c375, F60) | Yes | 372 +/- 10, 60 |
| 2 | Polymethylbenzenium and alkylnaphthalenium ions (arenium) | Hexamethylbenzenium 280 and 393 nm in 95 to 98 wt% [V]; heptamethylbenzenium 287, 397 nm [V, secondary]; protonated 1,4- and 2,3-dimethylnaphthalene 381 nm [V, secondary]; shift of 11.5 nm per methyl, 4 methyls about 360 nm [V] | 60 to 70 nm [C/NV]; Gaussian is an imperfect fit (asymmetric band) [V] | 8000 at 393 nm, 5000 at 280 nm (hexamethylbenzenium) [V] | Measured in 95 to 98 wt%; radicals form with time (334 nm) [V]; protonation at 75 to 85 wt% doubtful [NV] | Acetone in H2SO4 gives mesitylene (Org. Synth.) [V, see `aromatic_sulfonic_lab_tests.md`]; further methylation not shown | 0.025, 19.0, 25.4 (c380, F65); hexamethyl c393: 0.137, 10.3 | Only the 4 to 5 methyl or naphthalenium versions | 380, 65 |
| 3 | Acyclic alkadienyl (pentadienyl) hydrocarbon cations | 396 nm (2,6-dimethylheptadienyl), 400 nm (dimethyloctadienyl) in H2SO4 (Sorensen 1965; Deno) [V, secondary]; 350 to 384 nm on zeolites [V] | 55 to 65 nm [C/NV] | about 2e4 to 4e4 [NV] | Prepared in 96 wt% H2SO4 [V, secondary]; cyclise to cyclopentenyl cations (about 300 nm) [V]; deprotonate in weaker acid [NV] | Protonation of trienes, or dehydration of dienols from aldol products [NV] | 0.136, 10.3, 54 (c396, F65) | No at 396 nm; yes only if centre below about 382 nm [C] | 390, 60 (as fitted alternative: 380, 55) |
| 4 | Aryl-substituted pyrylium (2,4,6-triphenylpyrylium as reference) | 356 and 404 nm in acetonitrile [V]; in H2SO4 not measured here | about 50 nm each [C/NV] | about 3e4 [NV] | Pyrylium cations are stable in strong acid (they hydrolyse only in neutral or basic water) [S] | Needs aryl ketones plus aldehyde plus acid; Balaban route uses acylium [S]; not plausible on Venus | 0.071, 13.7, 60 | No (too much 404 nm band) | 356, 50 plus 404, 55 (0.8) |
| 5 | Quinoline or acridine-type protonated N-heteroaromatics (quinine dication as shape reference) | 347.5 nm in 0.5 M H2SO4 [V, data file] | Red half width 22 nm, so Gaussian FWHM about 44 nm [C] | 5700 at 347.5 nm [V] | Stable in acid [V] | No abiotic route at Venus N levels [NV] | 0.0015, 33.5, red e-fold 10 nm [C, data] | Slope yes, centre too blue | 348, 45 |
| (6) | Alkylcyclopentenyl and simple allyl cations; protonated enones (n = 1) | 275 to 301 nm (cyclopentenyl), 305 to 307 nm (acyclic allyl) in H2SO4 [V, secondary]; 270 nm aldol band in 76 wt% [V] | 40 to 50 nm [NV] | about 1e4 [NV] | 96 wt% [V, secondary]; enones protonated at lower acidity [NV] | Acetone, propanal aldol; cyclisation of dienyl ions [V] | Negligible at 375 nm | Only as a 300 to 330 nm wing component | 300, 45 |
| (7) | Trienyl cations, protonated trienals (n = 3) | 458 nm aldol band in 76 wt% [V]; 500 nm, 415 nm in 10 M H2SO4 (pinonaldehyde) [V] | 60 to 70 nm [NV] | larger than dienyl [NV] | as #1 | Further aldol step | Fatal if more than about 3.5% of the n = 2 band [C] | No | 455, 70 |
| (8) | Trityl, benzhydryl, xanthylium-type diaryl and triaryl cations | Trityl about 410 and 432 nm [NV]; benzhydryl about 440 nm [NV] | | about 4e4 [NV] | Stable in 78 to 99 wt% (trityl photolysis studied there) [S] | Needs aromatics plus carbonyl; low | Trityl 3.5, negative AAE | No | not useful |
| (9) | Flavin cations (lumiflavin, riboflavin) | 394 nm (protonated lumiflavin, pH 1.1, water) [S]; neutral riboflavin 445 nm [V, data] | about 80 nm [NV] | about 1e4 [NV] | Ribityl side chain dehydrates in concentrated acid [NV] | None abiotic | 0.23, 7.5 | No | 394, 80 |
| (10) | Polysulfur cations S4 2+, S8 2+, S16 2+ (S19 2+) | 330 nm (S4 2+), 590 nm (S8 2+), 235/350/430/720 nm (S16 2+), in oleum or HSO3F [V] | | S8 2+: 2.3e3 to 2.5e3 per mol S at 590 nm [V] | Only in 5% oleum or stronger; S8 stays as neutral S8 in 95 to 100% H2SO4 [V] | Not formed at Venus acid strength | n/a | Ruled out | none |

---

## 2. Candidate details

### 2.1 Alkenyl, polyenyl and cyclopentenyl carbocations (Deno, Sorensen, Olah)

Data I could read:
- Wulfers and Jentoft, "Identification of carbonaceous deposits formed on H-mordenite during alkane isomerization" (J. Catal. author manuscript; https://par.nsf.gov/servlets/purl/10302132; saved as `wulfers_jentoft_hmordenite_alkenyl_cations.pdf`) [V]:
  - Monoenylic: the cation from 2,4-dimethyl-1,3-pentadiene in H2SO4 absorbs at **305 nm** (Sorensen 1965, JACS 87, 5075); 2,4-dimethylpentenyl and 2,3,4-trimethylpentenyl cations at **305 and 307 nm** (Deno, Bollinger, Friedman, Hafer, Hodge, Houser, JACS 1963, 85, 2998).
  - Cyclopentenyl: 1,3-dimethylcyclopentenyl **275 nm**, 1-ethyl-3-methylcyclopentenyl **278 nm**, 1,2,3,4,4,5-hexamethylcyclopentenyl **301 nm**; "the longest reported wavelength for a methyl-substituted cyclopentenyl species is 301 nm".
  - Dienylic: the cation from protonation of 2,6-dimethyl-1,3,5-heptatriene absorbs at **396 nm** (Sorensen 1965). On zeolites, dienylic species absorb at 350 to 380 nm, and a band at 384 nm is assigned to an acyclic dienylic cation.
- Hernandez, Manookian, Auerbach and Jentoft, "Shape-Selective Synthesis of Alkylcyclopentenyl Cations in Zeolites and Spectroscopic Distinction of Constitutional Isomers" (OSTI 1830765, https://www.osti.gov/servlets/purl/1830765; saved as `osti1830765_alkylcyclopentenyl_zeolite.pdf`) [V]:
  - Dimethylheptadienyl and dimethyloctadienyl cations absorb at **396 and 400 nm** in sulfuric acid.
  - Alkylcyclopentenyl cations in 96 wt% H2SO4: lambda_max rises about **2 to 3 nm per added carbon**; a methyl on C-2 adds about **11 nm**. Cations in 96% H2SO4 and on zeolites agree within 1 to 2 nm.
  - Lower solvent polarity (heptafluorobutyric acid vs H2SO4) gives a blue shift.
  - On heating, the 400 nm dienyl band converts to a 287 to 298 nm cyclopentenyl band (isosbestic point at about 335 nm). Bands at 370 to 376 nm also appear at high temperature.
- Olah's Nobel lecture (https://www.nobelprize.org/uploads/2018/06/olah-lecture.pdf) says Deno's cyclopentenyl cations absorb strongly around 300 nm [S].

Not verified (no open full text found; JACS and Can. J. Chem. pages returned 403):
- Molar absorptivities. Allylic cations are usually quoted with log eps about 4 (eps about 1e4) and dienyl cations at about 2e4 to 4e4 [NV]. Check Deno 1963 (JACS 85, 2998), Sorensen 1965 (JACS 87, 5075), and Deno's chapter in Olah and Schleyer, "Carbonium Ions" vol. 2 (1970).
- Trienyl cations near 450 to 480 nm [NV]; consistent with the 458 nm aldol band (section 2.2).

Assessment:
- The n = 1, 2, 3 ladder (about 300, about 396, about 460 nm) brackets the Venus band. Only the n = 2 member sits in the right place, and at 396 nm it is about 20 nm too red for the Spacek edge: A455/A375 = 0.136 [C].
- Hydrocarbon dienyl cations need about 96 wt% acid and cyclise (hours at room temperature in acid, faster when warm [NV for time scale]) to about 300 nm cyclopentenyl ions, which are colourless in the visible. So they are not long-lived at the 400 nm position. In 75 to 85 wt% acid they would mostly deprotonate and polymerise [NV].

### 2.2 Protonated aldol products: hydroxy-polyenyl cations (top candidate)

- Van Wyngarden et al. 2015, ACP 15, 4225 [V, already in `organic_uv_absorber.md`]: propanal (0.030 M) aged 274 days. In 48 wt% only 200 and 245 nm peaks plus a tail. In **76 wt%** H2SO4 the 2-methyl-2-pentenal peak shrinks and new bands appear at **270, 365, 388 (shoulder) and 458 nm**. The authors attribute these to longer aldol oligomers; Nozière and Esteve (2007) saw a similar spectrum in 96 wt%.
- Wong, Pazienza, Rychnovsky and Nizkorodov 2024, JACS 146, 11702, doi:10.1021/jacs.3c14177 (https://pmc.ncbi.nlm.nih.gov/articles/PMC11066867/) [V]: cis-pinonaldehyde in H2SO4. At 5.6 M (pH -0.86) bands grow at 246 and **355 nm**. At **10 M (about 64 wt% [C, density about 1.54 g/mL, NV])** bands at 215, 251, **370, 415 and 500 nm**. Effective browning lifetimes at 10 M: 0.31 h (370 nm), 0.69 h (415 nm), 2.4 h (500 nm). Chromophores identified as cyclopentenyl enones formed by intramolecular aldol condensation (C10H14O). No eps given.
- Chuev, Nikitchenko and Lavrushin 1985, Theor. Exp. Chem. 21(3) (OSTI 6190784) [S, abstract]: 34 aromatic alpha,beta-unsaturated ketones in **93 wt%** H2SO4 form hydroxycarbonium ions with two intense pi-pi* bands in **330 to 630 nm**.
- Zalewski and Dunn 1969, Can. J. Chem. 47 (doi:10.1139/v69-366) [S]: alpha,beta-unsaturated alicyclic ketones protonate on oxygen in aqueous H2SO4 following the amide acidity function with unit slope. pKBH+ values not read (403).

My interpretation [NV, but testable]:
- The 76 wt% sequence 270 / 365 (388 sh) / 458 nm is what a homologous series of O-protonated conjugated enals and enones would give: protonated enal (hydroxyallyl, n = 1) about 270 to 300 nm, protonated dienal (hydroxypentadienyl, n = 2) about 365 to 390 nm, protonated trienal (n = 3) about 455 to 460 nm. The step of about 90 nm per added C=C matches the hydrocarbon ladder in 2.1.
- Unlike hydrocarbon dienyl ions, these are oxygen bases, much more basic than polyenes, so they stay protonated across the whole Venus range (75 to 98 wt%) [NV].
- The 388 nm shoulder is a typical vibronic shoulder (about 1600 cm^-1 above the 365 nm band is about 345 nm, below it about 388 nm) [C], so the n = 2 band may be a single 365 nm band with a red vibronic shoulder. That gives a steep red edge.
- Formation: acetaldehyde (aldol to crotonaldehyde, then sorbaldehyde), propanal, acetone (mesityl oxide, phorone), and plausibly glycolaldehyde (which dehydrates in acid) [NV for glycolaldehyde]. Acetone gives mostly cross-conjugated or branched products and mesitylene, which are bluer than the linear enal series [NV].
- Weak point: the series does not stop at n = 2. The n = 3 band (458 nm) and the 500 nm band of pinonaldehyde grow later and give the tar ramp that Spacek rejects. **A pure n = 2 population fits; the n = 3 band must stay below about 3.5% of the n = 2 band peak** to keep A455/A375 < 0.042 [C: c375/F60 plus c455/F70 scaled]. A steady state in which photolysis or oxidation removes the longer oligomers faster than they form would be needed; not shown anywhere.
- Yield: Van Wyngarden's effective eps (per mol propanal) reached about 1e3 M^-1 cm^-1 order in the visible after 274 days [V axis range from earlier note; value NV]. If the n = 2 cation has eps about 3e4 [NV], that implies a few % of the carbon is in the chromophore [C, rough].
- Concentration needed [C]: 1278 / 3e4 = 0.043 M, about 5 g/L for a C8 to C9 cation (MW about 125 to 140). This hits the same carbon shortfall as Spacek's analysis (0.14 mM steady-state organic carbon, about 1e3 times too low).

### 2.3 Pyrylium salts

- 2,4,6-trimethylpyrylium: the main band is near 285 nm with eps about 1e4 [NV]; the parent pyrylium cation absorbs at about 270 nm with eps about 9000 [S, Wikipedia/pyrylium review snippet]. Essentially no absorption at 375 nm, so **it cannot be the absorber**, though it would add to the 270 to 300 nm region.
- Formation: the standard alkylpyrylium route (Balaban, Nenitzescu, Praill) diacylates an alkene or tert-butanol with acetic anhydride and a strong acid [S]. From acetone alone in H2SO4 the dominant products are mesityl oxide, phorone, isophorone and mesitylene [V for mesitylene]. An acylium source is needed; at Venus, Koch-type carbonylation with CO in strong acid could supply acyl groups in principle [NV, speculative].
- Red-shifted pyryliums need aryl or alkenyl substituents. 2,4,6-triphenylpyrylium: 239, 277, **356, 404 nm** in acetonitrile; 357, 406 nm in acetone (Bhowmik et al. 2024, J. Phys. Chem. B 128, 9815; author manuscript https://par.nsf.gov/servlets/purl/10592300, saved as `bhowmik2024_triphenylpyrylium_jpcb.pdf`) [V]. eps not given there; supplier lists lambda_max 405 nm in CH3CN [S]. The 404 nm band leaves A455/A375 = 0.07 [C], so it fails, and its precursors (acetophenone, benzaldehyde) are implausible.
- 4-alkenyl-2,6-dimethylpyrylium dyes (the 4-methyl group of 2,4,6-trimethylpyrylium condenses with aldehydes) could in principle put a band at 330 to 380 nm [NV, speculative, no data found]. A lab test target only.

### 2.4 Arenium ions and protonated aromatic ketones

- Wulfers and Jentoft, "The Role of Cyclopentadienium Ions in Methanol-to-Hydrocarbons Chemistry" (author manuscript https://par.nsf.gov/servlets/purl/10302133; saved as `wulfers_jentoft_cyclopentadienium_hexamethylbenzenium.pdf`) [V]:
  - Hexamethylbenzene in 95.0 to 98.0 wt% H2SO4 (spectra taken immediately): bands at 221, **280 and 393 nm**; **eps 5000 (280 nm) and 8000 (393 nm)**. Neutral hexamethylbenzene in cyclohexane: 271 nm, eps < 300.
  - With time, radical cations form in H2SO4 (hexamethylbenzene radical cation at 334 nm; Singer et al.); Bjorgen et al. saw 266 and 384 nm with a 323 nm shoulder.
  - Methylbenzenium long-wavelength band shifts **11.5 nm per methyl group**; about four methyls give 360 nm. Heptamethylbenzenium 287 and 397 nm in H2SO4. Protonated 1,4- and 2,3-dimethylnaphthalene absorb at **381 nm**.
  - Pentamethylcyclopentadienium in H2SO4: 297 nm; other methylcyclopentadienium ions 275 to 301 nm.
  - A single Gaussian does not fit the hexamethylbenzenium band well (asymmetric on the high-energy side), in wavelength or in wavenumber.
- Assessment [C/NV]: hexamethylbenzenium (393 nm) fails the edge (A455/A375 = 0.137). A 4 to 5 methyl benzenium or a dimethylnaphthalenium near 380 nm passes (0.015 to 0.025). But eps is only about 8e3, so about 0.16 M is needed (about 26 g/L as C12H19+) [C]. Less-methylated benzenes need much stronger acid than 75 to 98 wt% H2SO4 to protonate, and they sulfonate instead [NV]. Mesitylene from acetone is real [V, Org. Synth.], but mesitylenium is a superacid species [NV]. **Chemically weak at Venus acid strength except near 98 wt%.**
- Protonated benzophenones and acetophenones: Bonner and Phillips 1966, J. Chem. Soc. B 650 (doi:10.1039/J29660000650) measured conjugate-acid spectra of 13 benzophenones in 40 to 90 wt% H2SO4 [S]; RSC returned 403, so band positions are not read. Protonated benzophenone is usually quoted near 340 to 345 nm [NV]. Implausible precursors in any case.
- Protonated anthracene and other PAH arenium ions: only gas-phase and Ne-matrix spectra found (Garkusha et al. 2011 ApJ; Laws et al. 2023 PCCP) [S]. PAHs in concentrated H2SO4 also oxidise to radical cations (perylene, anthracene) with bands further to the red [NV]. Not pursued.

### 2.5 Triarylmethyl, diarylmethyl and xanthylium cations

- Triphenylmethyl cation forms intensely coloured solutions in concentrated H2SO4 [S, Wikipedia]. Photolysis studied in 78 and 99 wt% H2SO4 (Allen and Owen 1971; Owen and Allen 1973, RSC) [S], so it persists in the Venus acid range.
- Band positions: trityl about 410 and 432 nm (double peak), eps about 4e4 each; benzhydryl about 440 nm [NV, textbook values; not read]. Both put the maximum near or beyond 430 nm: A455/A375 about 3.5 for trityl [C]. **Fail.**
- Xanthylium: no data for the parent or 9-phenyl ion in H2SO4 found [S, two searches]. Benzannulated xanthyliums absorb at 500 to 590 nm with eps > 3e4 in organic solvents [S]. Not a fit and no plausible route.

### 2.6 Flavins and pterins in strong acid

- Protonated lumiflavin: first band moves from 441 nm (neutral) to **394 nm (pH about 1.1)** in water [S, review snippet]. Neutral riboflavin spectrum downloaded (PhotochemCAD, ethanol): peaks 346 and about 445 nm, eps 13751 at 346 nm [V, data file]. No spectrum in 75 to 98 wt% H2SO4 found; the ribityl chain would dehydrate and sulfate [NV].
- Gaussian test (394 nm, FWHM 80): A455/A375 = 0.23 [C]. **Fails**, and there is no abiotic route.
- Pterins and nucleobases: Seager, Petkowski et al. 2023 (PNAS 120, e2220007120, https://pmc.ncbi.nlm.nih.gov/articles/PMC10288544/) found no absorption features beyond 300 nm for 8 nucleobases and purines in 98 wt% H2SO4 [V]. Pterin cations sit near 320 nm [NV]. Not candidates.

### 2.7 Sulfur chromophores in H2SO4 and oleum

Main source: Ummat, P.K., PhD thesis, McMaster University, 1970 (supervisor R.J. Gillespie), https://macsphere.mcmaster.ca/bitstream/11375/20381/1/Ummat_Parshotam_K._1970Sept_Ph.D..pdf (saved as `ummat1970_thesis.pdf`) [V]:
- **Sulfur in 95 to 100 wt% H2SO4**: saturated solution at room temperature is colloidal (Tyndall effect) with bands at 225, 260 and 320 nm. After 12 h at 75 C the clear solution has the same spectrum as S8 in hexane, so "sulphur is present as S8 molecules in 95 to 100% H2SO4". No cations.
- 1 to 2% oleum: still colloidal; new 235 nm band.
- **5% oleum**: pale yellow S16 2+ (later reformulated as S19 2+ per secondary sources [S]) with bands at 235 (strong), 350 (weak), 430 (weak), 720 nm (medium); SO2 (280 nm) grows as S is oxidised; S8 2+ (590 nm) appears after 6 h.
- 10 to 65% oleum: S8 2+ (590 nm, blue) and S4 2+ (330 nm, colourless) with SO2; solutions go colourless over days to weeks.
- S4 2+ in HSO3F/SbF5: strong 330 nm, weak about 280 nm. S8 2+ eps at 590 nm: 2.32e3 (S4(Sb2F11)2 product) and 2.5e3 (S8(AsF6)2) per mole S [V].
- Lux and Bohm (cited there): species absorbing at 590, 330, 400 and 233 nm in oleum [V citation].
- Giggenbach 1970 assigned the blue colour to S4+ (bands at 10,600 and 13,900 cm^-1) [S].

Assessment: polysulfur cations need SO3 in excess (oleum). Venus droplets at 75 to 98 wt% H2SO4 hold no free SO3, so **S4 2+, S8 2+ and S19 2+ are ruled out** [V for the acid-strength threshold; NV for applying it to Venus droplets]. Dissolved S8 gives only UV bands below about 300 nm plus colloid scattering.
- Thiosulfate in acid decomposes to colloidal sulfur, SO2 and polythionates, whose bands lie below about 300 nm [NV]. No 340 to 400 nm chromophore results.

### 2.8 Nitrosyl species (brief; see the other note)

- NOHSO4 (NO+ in H2SO4) itself is a poor spectral fit (Petkowski 2024 Table 1, already in `uv_absorber_alternatives_and_probes.md`).
- NO+ forms coloured charge-transfer complexes with alkylbenzenes in acid [NV]. That would only matter if arenes were abundant; not pursued.

### 2.9 Quinine dication as a shape benchmark

- PhotochemCAD (via OMLC), quinine sulfate in 0.5 M H2SO4: eps **5700 at 347.5 nm** (Irvin and Irvin 1948 scaling), 1 nm grid [V, data file `photochemcad_081-abs.txt`]. Quinine sulfate in 0.05 M H2SO4 also saved (`photochemcad_080-abs.txt`).
- From the file [C, `bandmetrics.py`]: eps375 = 1958, eps400 = 114, eps455 = 3; A455/A375 = 0.0015; AAE(375 to 455) = 33.5; red-side e-folding 10 nm; red half width 22 nm.
- Use: a real acid-medium band whose red edge is twice as steep as the target. Our "20 nm e-folding" target is between quinine (10 nm) and a 60 nm FWHM Gaussian at 375 nm (18.5 nm at 400 to 420 nm). Not a plausible Venus molecule (no abiotic route).

---

## 3. Top 5 ranking (spectral fit plus chemical plausibility)

Ranking is my judgement [NV], using the [C] scores in section 1.

1. **Protonated conjugated dienals and dienones (1-hydroxypentadienyl cations) from acid aldol condensation.** Gaussian **centre 372 nm (range 362 to 388), FWHM 60 nm (range 50 to 70)**. Best combined case: bands observed at 365/388 nm in 76 wt% and 370 nm in about 64 wt% H2SO4 from small carbonyls; protonated across the whole Venus acid range; precursors are the C1 to C3 carbonyls already invoked for Venus. Fails only if the n = 3 band (455 to 460 nm) exceeds about 3.5% of the main band, and on carbon supply (about 0.04 M needed).
2. **Polymethylbenzenium or alkylnaphthalenium ions.** Gaussian **centre 380 nm, FWHM 65 nm** (asymmetric; add a 280 nm band at 0.6 relative height for the hexamethyl form). Measured eps 8000 [V]. Fits the edge for 4 to 5 methyls or naphthalenium; hexamethylbenzenium itself (393 nm) is too red. Needs at least about 95 wt% acid; low eps means about 26 g/L.
3. **Acyclic alkadienyl (pentadienyl) hydrocarbon cations.** Gaussian **centre 390 nm, FWHM 60 nm** (fit range 380 to 400). Band positions verified (396 to 400 nm in H2SO4, 350 to 384 nm on zeolites). At 396 nm it fails the 455 nm limit; only bluer, more substituted or cyclic-constrained members would pass. Short-lived (cyclise to 300 nm ions) and need 96 wt%.
4. **Alkenyl- or aryl-substituted pyrylium cations.** Gaussians **356 nm FWHM 50 plus 404 nm FWHM 55 (0.8 relative)** for the triphenyl reference; an alkenyl analogue would sit bluer (around 340 to 370 nm, NV). Acid-stable class, but the reference fails the 455 nm limit and the route needs an acyl source.
5. **Protonated N-heteroaromatic (quinine-type) band.** Gaussian **centre 348 nm, FWHM 45 nm**. Best edge steepness of all real spectra checked, but peaks 25 nm too blue for a375 to be the maximum, and no abiotic route. Use as a shape control, or as the blue member of a two-band fit.

Recommended fit set: (a) single Gaussian 372/60; (b) 372/60 plus a 300/45 component (n = 1 enone or cyclopentenyl ions) for the 320 to 350 nm wing; (c) (b) plus a free 455/70 component to find the largest n = 3 contribution the data allow. Compare with FeCl3.

Rejected on spectrum: trityl, benzhydryl, flavin cation, hexamethylbenzenium alone, Perez-Hoyos-width Gaussians. Rejected on chemistry: polysulfur cations (need oleum), trimethylpyrylium (no 375 nm absorption), nucleobases and pterins (nothing above 300 nm).

---

## 4. Gaps and next checks

- eps values for allyl, dienyl and hydroxy-polyenyl cations are all [NV]. Primary sources to get: Deno et al. 1963 JACS 85, 2998; Sorensen 1965 JACS 87, 5075; Deno in Olah and Schleyer, "Carbonium Ions" vol. 2; Nozière and Esteve 2007 Atmos. Environ. 41, 1150 (absolute cross sections for acetaldehyde, acetone, propanal products in 96, 50 and 25 wt%). JACS, RSC, Wiley and cdnsciencepub all returned 403 here.
- Direct lab test suggested: crotonaldehyde, sorbaldehyde (2,4-hexadienal) and 2,4,6-octatrienal in 75, 85 and 96 wt% H2SO4 at 250 to 300 K, measured within minutes and over days, would show whether the n = 2 cation band is narrow enough and how fast n = 3 and tar form. I found no published spectrum of protonated sorbaldehyde.
- Hexamethylbenzenium FWHM: the Gaussian fits are in the Supporting Information (Figs. S10, S11) of the Wulfers and Jentoft cyclopentadienium paper, which is not in the NSF PAR copy.
- Digitisable figures: Van Wyngarden 2015 Fig. 7b (76 wt%); Wong 2024 spectra (PMC); Hernandez et al. Fig. 3 (dienyl to cyclopentenyl conversion); Wulfers and Jentoft Fig. 1 (hexamethylbenzenium in H2SO4).

---

## 5. Files saved in `/tmp/claude-0/s/021007630995/scratchpad/dl_dyes/`

| File | Content | Tag |
|---|---|---|
| `photochemcad_081-abs.txt` | Quinine sulfate in 0.5 M H2SO4, molar extinction (M^-1 cm^-1) vs nm, 1 nm grid, 255.5 nm upward (PhotochemCAD 2.1a via OMLC, https://omlc.org/spectra/PhotochemCAD/data/081-abs.txt) | [V] |
| `photochemcad_080-abs.txt` | Quinine sulfate in 0.05 M H2SO4, same format (https://omlc.org/spectra/PhotochemCAD/data/080-abs.txt) | [V] |
| `photochemcad_004-abs.txt` | Riboflavin in ethanol (neutral form), same format (https://omlc.org/spectra/PhotochemCAD/data/004-abs.txt) | [V] |
| `ummat1970_thesis.pdf` | Ummat 1970 thesis, S, Se, Te cations in HSO3F and oleum, spectra as figures | [V] |
| `wulfers_jentoft_cyclopentadienium_hexamethylbenzenium.pdf` | Arenium and cyclopentadienium bands in H2SO4, eps for hexamethylbenzenium | [V] |
| `wulfers_jentoft_hmordenite_alkenyl_cations.pdf` | Solution literature values for allyl, cyclopentenyl, dienyl cations | [V] |
| `osti1830765_alkylcyclopentenyl_zeolite.pdf` | Dienyl (400 nm) to cyclopentenyl (about 298 nm) conversion, H2SO4 reference values | [V] |
| `bhowmik2024_triphenylpyrylium_jpcb.pdf` | Triphenylpyrylium absorption maxima in several solvents (Table 1) | [V] |

No digital spectrum of any carbocation in H2SO4 was found in an open repository.

---

## Sources

- Spacek et al. 2026, Astrobiology 26(9):727, doi:10.1177/15311074261477502; https://arxiv.org/abs/2505.00880 ; press summary https://www.sciencedaily.com/releases/2026/09/260912220022.htm
- Van Wyngarden et al. 2015, ACP 15, 4225: https://acp.copernicus.org/articles/15/4225/2015/
- Wong et al. 2024, JACS 146, 11702: https://pmc.ncbi.nlm.nih.gov/articles/PMC11066867/
- Nozière and Esteve 2005, GRL 32, L03812: https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2004GL021942 (403; abstract [S])
- Nozière and Esteve 2007, Atmos. Environ. 41, 1150: https://www.researchgate.net/publication/223601814 ([S])
- Wulfers and Jentoft, H-mordenite deposits: https://par.nsf.gov/servlets/purl/10302132
- Wulfers and Jentoft, cyclopentadienium ions: https://par.nsf.gov/servlets/purl/10302133
- Hernandez, Manookian, Auerbach, Jentoft, alkylcyclopentenyl cations: https://www.osti.gov/servlets/purl/1830765
- Deno et al. 1963 JACS 85, 2998: https://pubs.acs.org/jacsat/article-abstract/85/19/2998/520959/Carbonium-Ions-XIII-Ultraviolet-Spectra-and ([S], 403, not read)
- Deno, Richey, Hodge, Wisotsky 1962 JACS 84, 1498 ([S], via https://pubs.acs.org/jacsat/issue/84/8)
- Olah Nobel lecture: https://www.nobelprize.org/uploads/2018/06/olah-lecture.pdf ([S])
- Chuev, Nikitchenko, Lavrushin 1985: https://www.osti.gov/biblio/6190784 ([S])
- Zalewski and Dunn 1969: https://cdnsciencepub.com/doi/10.1139/v69-366 ([S])
- Bonner and Phillips 1966: https://pubs.rsc.org/en/content/articlelanding/1966/j2/j29660000650 ([S])
- Bhowmik et al. 2024, J. Phys. Chem. B 128, 9815: https://par.nsf.gov/servlets/purl/10592300
- Pyrylium overview: https://en.wikipedia.org/wiki/Pyrylium ([S])
- Triphenylcarbenium: https://en.wikipedia.org/wiki/Triphenylcarbenium ([S]); Allen and Owen 1971: https://pubs.rsc.org/en/content/articlelanding/1971/c2/c29710000848 ([S]); Owen and Allen 1973: https://pubs.rsc.org/en/content/articlelanding/1973/p2/p29730000095 ([S])
- Seager et al. 2023 PNAS nucleobases: https://pmc.ncbi.nlm.nih.gov/articles/PMC10288544/
- Ummat 1970 thesis: https://macsphere.mcmaster.ca/bitstream/11375/20381/1/Ummat_Parshotam_K._1970Sept_Ph.D..pdf
- Giggenbach / S4+ discussion: https://www.nature.com/articles/physci236126a0 ([S])
- PhotochemCAD (OMLC mirror): https://omlc.org/spectra/PhotochemCAD/index.html
