# Amendment 16: candidate water-free SO2 storage solids in Venus's clouds

Compiled 2026-12-19. Purpose: collect published chemistry numbers to score solids that could remove SO2 inside the clouds without consuming water. No verdict is given here.

Tags: [V] read in the source (full text, abstract or Crossref-deposited abstract); [S] secondary (search-engine summary, review, or a source quoting another); [C] my calculation, shown. Calculation script: /tmp/claude-0/s/021007630995/scratchpad/calc/c16.py (scratch, not durable).

Setting assumed (from the task): droplets 75 to 98 wt% H2SO4; cloud base about 48 km, 350 to 370 K, about 1 bar; SO2 about 130 ppm (pSO2 about 1.3e-4 bar); H2O about 30 ppm; falling particles reach 400 to 700 K below 40 km; required sink 8e11 to 8e12 SO2 cm-2 s-1.

Access limits this session: RSC (Trans. Faraday Soc.), Wiley (J. Polym. Sci.), Royal Society full texts, J-STAGE (HTTP 503) and NASA ADS (redirects to a JS app) were not readable. Crossref-deposited abstracts were used where available.

## 0. Common numbers

- [C] Sink in moles: 8e11 to 8e12 cm-2 s-1 x 3.156e7 s/yr / 6.022e23 x 1e4 cm2/m2 = 0.42 to 4.2 mol SO2 m-2 yr-1 (1.3e-12 to 1.3e-11 mol cm-2 s-1).
- [C] Rain-out mass if every SO2 ends in one formula unit of product (kg m-2 yr-1, low to high flux): CaSO3 0.050 to 0.50; MgSO3 0.044 to 0.44; NH4HSO3 0.042 to 0.42; (NH4)2S2O5 (per 2 SO2) 0.038 to 0.38; poly(propene sulfone) unit C3H6SO2 0.045 to 0.45; poly(1-butene sulfone) unit 0.050 to 0.50; poly(ethylene sulfone) unit 0.039 to 0.39; elemental S 0.013 to 0.13; NOHSO4 0.053 to 0.53; SO2 itself 0.027 to 0.27.
- NOTE [C]: these are 2 to 50 times lower than the task's stated 0.7 to 2 kg m-2 yr-1. The task figure should be rechecked (it may include co-falling acid, or a different flux basis).
- Required flux context: Bains et al. 2021 give an SO2 supply of 2.7e13 cm-2 s-1 for Kzz = 1e4 cm2 s-1; Rimmer et al. 2021 Eq. 37 gives about 1e-13 mol cm-2 s-1 for Kzz about 100 cm2 s-1. [V] Bains: https://pmc.ncbi.nlm.nih.gov/articles/PMC8719887 ; Rimmer: https://arxiv.org/pdf/2101.08582
- Thermochemical data used [V, NIST WebBook, Chase 1998 / Cox, Wagman et al. 1984]: dHf (kJ/mol) SO2 -296.81, CO -110.53, CO2 -393.51, COS -138.41; S° (J/mol K) SO2 248.21, CO 197.66, CO2 213.79, COS 231.57, S(rhombic) 32.054. https://webbook.nist.gov/cgi/cbook.cgi?ID=C7446095 (SO2), ID=C463581 (COS), ID=C630080 (CO), ID=C124389 (CO2), ID=C7704349&Mask=2 (S).

## 1. Calcium sulfite CaSO3 and magnesium sulfite MgSO3

(a) Formation and water balance
- [C] CaO + SO2 -> CaSO3: 0 H2O. CaCO3 + SO2 -> CaSO3 + CO2: 0 H2O. Ca(OH)2 + SO2 -> CaSO3 + H2O: releases 1 H2O per SO2. MgO + SO2 -> MgSO3: 0 H2O.
- [V] Rimmer et al. 2021 (PSJ 2, 133; arXiv 2101.08582): NaOH "is known to react rapidly with SO2 to form sodium sulfite and water vapor"; Ca(OH)2 "will also react rapidly with SO2, but only in the presence of water vapor at concentrations of > 3000 ppm (Liu et al. 2010)"; Ca(OH)2 kinetically stable against carbonation above 723 K; Mg(OH)2 and Fe hydroxides not stable at Venus surface conditions. Model profiles with Ca(OH)2 "similar" to NaOH; "The mass of the lower cloud is largely in the form of sulfite, and this region overlaps with the larger mode 3 aerosols". https://arxiv.org/pdf/2101.08582
- [V] Rimmer: "The prediction that the bulk of the clouds is HSO3- only holds if there is no mechanism for oxidizing the sulfur in the clouds. Sulfite aerosols are rapidly oxidized in Earth's atmosphere (Townsend et al. 2012)".

(b) Stability in concentrated H2SO4
- [S] Sulfite is released as SO2 on acidification; this is the basis of the official Monier-Williams sulfite assay (AOAC 990.28: acid is added, SO2 is swept out by inert gas into H2O2 and titrated). https://pmc.ncbi.nlm.nih.gov/articles/PMC3349111/ ; https://www.fsis.usda.gov/sites/default/files/media_file/2020-11/CLG_SFT_1_00_0.pdf
- [C] Implied reaction in cloud acid: CaSO3 + H2SO4 -> CaSO4 + SO2 + H2O (releases SO2 and 1 H2O). In 75 to 98 wt% acid (H0 about -7 to -11) S(IV) speciates as molecular SO2 (prior note so2_depletion.md). So a sulfite can only persist in a droplet that has been neutralised (Rimmer requires pH buffered to about 1 or higher by excess base). No rate data for solid CaSO3 in 75 to 98 wt% acid were found (gap); the acid-release is expected to be fast (assay practice) but this is [S].
- [V] Rimmer: the mechanism needs a base supply of about 1e-13 mol cm-2 s-1 at Kzz about 100 (scales with Kzz).

(c) Thermal decomposition
- [S] CaSO3.1/2H2O pyrolysis (SDT-TGA, FTIR, in situ DRIFTS; journal not confirmed, library record https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_journals_2721667431): disproportionation 4CaSO3 -> CaS + 3CaSO4 starts at 853 K; CaSO3 -> CaO + SO2 starts at 963 K; reverse disproportionation CaS + 3CaSO4 -> 4CaO + 4SO2 about 1053 K; CaSO4 decomposition 1393 K.
- [S] Older work: a 1970 Canadian Mines Branch report states CaSO3 "cannot be decomposed by heat to produce CaO and discernible pressures of SO2", giving CaS + CaSO4 instead (https://publications.gc.ca/collections/collection_2019/rncan-nrcan/m38-1/M38-1-222-1970-eng.pdf); a TG-DTA study to 1400 C (https://link.springer.com/article/10.1007/BF01915517) says CaO + SO2 form only after disproportionation, via 3CaSO4 + CaS -> 4CaO + 4SO2.
- [C] Consequence: over 400 to 700 K, dry CaSO3 does not release SO2 thermally; it may disproportionate near the surface (735 K) only slowly. Oxidation by O2 (tens of ppm in clouds) would convert it to CaSO4 (no SO2 return). Rate at Venus conditions: gap.
- [S] MgSO3 (Saeki et al. 1979, Gypsum and Lime no. 159, p. 59, TG/DTA in Ar; https://www.jstage.jst.go.jp/article/mukimate1953/1979/159/1979_159_59/_article ; page returned HTTP 503, content from search summary only): decomposition with SO2 release begins near 80 C (353 K), MgO forming at 80 to 250 C; above about 300 C disproportionation to MgSO4, MgS2O3 and MgO; S above 400 C. If confirmed, MgSO3 would start releasing SO2 at cloud-base temperature (350 to 370 K).
- [S] MgSO3.6H2O loses water to the trihydrate above about 40 C (Wikipedia, Magnesium sulfite).

(d) Supply of Ca, Mg oxides
- [V] Rimmer: exogenous delivery 20 to 70 kt/yr (Earth-like) is "about 1e-17 mol cm-2 s-1, or four orders of magnitude too little" for 1e-13. Dust containing 5 wt% salt would need "about 16 Gt/year" to the clouds. Volcanic upper bound about 4e-15 mol cm-2 s-1 of hydrated phases.
- [C] Against the task's 1.3e-12 to 1.3e-11 mol cm-2 s-1: exogenous oxide supply is 5 to 6 orders of magnitude short; scaling Rimmer's dust estimate gives about 210 to 2100 Gt/yr of 5 wt% salt dust (16 Gt/yr x 13 to 130).
- [V] Vega XRF found Cl, S, P in the lower cloud but "little iron"; Venera 13/14 XRF found S, Cl and Fe (Petkowski et al. 2024, arXiv 2401.04708). No Ca or Mg reported in the sources read. Vega XRF could not measure elements lighter than P (Z < 15), per Petkowski footnote, so Mg (Z = 12) was not measurable; Ca (Z = 20) was in range of the method but not reported in the summaries read [V for the footnote; gap for Ca limits].

(e) Signatures
- [V] Hannebachite CaSO3.1/2H2O refractive indices alpha 1.596, beta 1.600, gamma 1.634 (Handbook of Mineralogy, https://www.handbookofmineralogy.org/pdfs/hannebachite.pdf).
- [V] Rimmer: sulfite refractive index "not as well known"; cyclic sulfites about 1.5 (Pritchard and Lauterbur 1961).
- [C] Pyrolysis MS / GC: sulfite gives SO2 (m/z 64, 48) on heating to about 850 to 960 K or on acid contact; Ca would be an XRF element. Sulfite S-O stretch band position: not verified in a source this session (gap).

## 2. Ammonium salts: pyrosulfite (NH4)2S2O5, bisulfite NH4HSO3, hydrogen sulfate NH4HSO4

(a) Formation and water balance
- [C] NH3 + SO2 + H2O -> NH4HSO3: consumes 1 H2O per SO2. 2NH3 + 2SO2 + H2O -> (NH4)2S2O5: 0.5 H2O per SO2. 2NH3 + SO2 + H2O -> (NH4)2SO3: 1 H2O per SO2.
- [V] Bains et al. 2021 (PNAS 118, e2110889118): trapping reaction "SO2+H2O+B -> ... -> BH+ + HSO3-"; "Water is consumed in the sulfite-forming reaction, but is recycled" below the clouds. Their preferred NH3 source, 2N2 + 10H2O -> 4NH4+OH- + 3O2, consumes 2.5 H2O per surplus NH3 (Table 1). Required NH3 flux "1.1 x 10^11 tonnes per year". https://pmc.ncbi.nlm.nih.gov/articles/PMC8719887
- [S] Anhydrous adducts: in low-temperature matrices (NH3)2.SO2 forms at -90 C and decomposes near -50 C to yellow NH3.SO2; with H2O present it converts at -80 C to ammonium sulfite, stable to room temperature (Can. J. Chem. 1975, doi 10.1139/v75-375, via library record https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_crossref_primary_10_1139_v75_375). So the water-free NH3-SO2 adducts are not stable at 350 K [C from those temperatures].

(b) Stability in concentrated acid
- [V] Bains: mode 3 particles "must be 9.3 molar to 18.1 molar in ammonium salts", pH "between -1 and 1", "semisolid ammonium sulfites and sulfates".
- [S] Bisulfite releases SO2 on acidification (H+ + HSO3- -> SO2 + H2O; Wikipedia Sulfur dioxide, tagged citation needed there; same chemistry as section 1b). In unneutralised 75 to 98 wt% acid, ammonium is present as NH4HSO4 and S(IV) as dissolved SO2 [C].
- NH4HSO4 itself stores no S(IV): it is the neutralised acid [C].

(c) Thermal
- [V] Bains: sulfites break down as droplets settle to warmer layers; cloud base "about 100 C at about 47 km"; the haze decomposes "near 200 C at about 30 km", releasing SO2 and NH3.
- [S] Ammonium sulfite from decomposing (NH4)2[Fe(OH)(SO3)2].H2O: NH3, SO2, H2O evolve; ammonium sulfide intermediate unstable at about 150 C (https://core.ac.uk/download/187767774.pdf, search summary). Patent: ammonium sulfite about 90% gone on reaching 340 F (444 K) in 1.5 h (US 4990319, search summary). No TG onset for (NH4)2S2O5 found (gap).
- [S] NH4HSO4: melting point 147 C (420 K) (Wikipedia; 145 C in CAMEO); decomposes via ammonium pyrosulfate with water loss; "boiling point" about 350 C (https://reference-global.com/download/article/10.2478/pjct-2022-0026.pdf, search summary).

(d) Supply
- [V] Bains: NH3 source unknown, "could involve biological production"; tentative NH3: Venera 8 (0.01 to 0.1 percent at 32 to 45 km), PV LNMS reanalysis about 2 ppm at 51 km (Petkowski 2024 Table 3).

(e) Signatures
- [V] Mogul et al. 2021a (Astrobiology 21(10), 1237) reanalysis of PV refractive index suggests NH4HSO4 in mode 3 (as stated by Petkowski 2024 and Bains 2021; the Mogul PDF fetched was not text-readable here).
- [V] Refractive indices of related ammonium sulfates: mascagnite (NH4)2SO4 alpha 1.521, beta 1.523, gamma 1.539; letovicite (NH4)3H(SO4)2 1.501, 1.516, 1.525 (Handbook of Mineralogy, https://www.handbookofmineralogy.org/pdfs/mascagnite.pdf , https://www.handbookofmineralogy.org/pdfs/letovicite.pdf). NH4HSO4 solid index: not verified (gap).
- [S] Titov (1983) proposed (NH4)2S2O5 aerosols in the cold upper cloud as a near-UV absorber contributor (Petkowski 2024 Table 1).
- [C] MS: NH3 (m/z 17, 16) plus SO2 (64, 48) on heating.

## 3. Polysulfones (alkene + SO2 1:1 copolymers)

(a) Formation and water balance
- [C] n CnH2n + n SO2 -> (CnH2nSO2)n: 0 H2O.

Thermodynamics
- [V] Dainton and Ivin 1952, Proc. R. Soc. A 212, 207 to 220, doi:10.1098/rspa.1952.0076 (Crossref abstract): for (1-C4H8 + SO2) liquid mixture -> 1/n (C4H8SO2)n (solution in monomer mixture): -dH = 20.7 +/- 1.4 kcal/mol, -dS° = 68.2 cal/mol K, "standard state 1 mole l-1 each reactant"; adiabatic calorimetry -dH = 22.0 +/- 0.7 kcal/mol. "Depolymerization experiments on 1-butene polysulphone indicate that below 130 C the degradation is random in character, whether effected by light or by heat." https://royalsocietypublishing.org/doi/10.1098/rspa.1952.0076
- [V] Cook, Dainton and Ivin 1957, J. Polym. Sci. 26, 351 to 364, doi:10.1002/pol.1957.1202611410, and 1958, J. Polym. Sci. 29, 549 to 556, doi:10.1002/pol.1958.1202912019 (Crossref abstracts): Tc at standard [M][S] = 27 mol2 L-2 (binary mixture, mole fraction of M about 0.09): ethylene > 135 C, propylene 90 C, 1-butene 64 C, then about constant; 2-butene 34 C, 2-pentene 8 C, 2-heptene -38 C; isobutene 4 C; 3-methyl-1-butene 36 C; 4,4-dimethyl-1-pentene 14 C; cyclopentene 102 C; cyclohexene 24 C; 2-ethyl-substituted 1-olefins do not react down to -80 C. "in eight cases values of dH and dS have been obtained. A change of structure mainly affects dH." (individual values not in abstract; gap).
- Other primary sources not read (403): Dainton, Diaper, Ivin, Sheard 1957, Trans. Faraday Soc. 53, 1269 (isothermal calorimeter, heats of copolymerization of SO2 with olefines); Hazell and Ivin 1962, Trans. Faraday Soc. 58, 342; Brady and O'Donnell 1968, Trans. Faraday Soc. 64, 29 (3-methyl-1-butene sulfone thermodynamics); Ivin 2000, J. Polym. Sci. A 38, 2137 (review).
- [C] Check of the relation Tc = dH / (dS° + R ln([M][S])): 1-butene with dH = -86.6 kJ, dS° = -285.3 J/K, [M][S] = 27 gives Tc = 335.8 K (62.6 C), consistent with the reported 64 C.
- [C] Inferred (assumes dS° equal to the 1-butene value, which Cook et al. support by "A change of structure mainly affects dH"): propene dH about -93.7 kJ/mol (-22.4 kcal/mol); ethylene dH more negative than about -105 kJ/mol (from Tc > 408 K).
- [C] Tc at Venus cloud-base conditions. Dissolved SO2 [S] = H x pSO2 with H = 0.1 to 1 mol L-1 bar-1 (Zhang et al. 1998, as summarised by Rimmer 2021) and pSO2 = 1.3e-4 bar, so [S] = 1.3e-5 to 1.3e-4 M. Results (K):
  - 1-butene: [M] = 1 M: 229 to 241; [M] = 1e-3 M: 198 to 208; [M] = 1e-6 M: 175 to 182.
  - propene: [M] = 1 M: 247 to 260; 1e-3 M: 215 to 225; 1e-6 M: 190 to 197.
  - ethylene (lower-bound dH): [M] = 1 M: 278 to 293; 1e-3 M: 241 to 252; 1e-6 M: 213 to 222.
  - All are below 350 K, even with a molar olefin concentration in the droplet. Caveat: standard state is "solution in monomer mixture"; activity coefficients in 75 to 98 wt% H2SO4 are unknown, and a solid polymer phase could shift the result. An order-of-magnitude error in activity changes Tc by only about 5 to 10 K here [C: d(Tc) from R ln 10 = 19 J/K on a denominator of about 360 to 380 J/K].

(b) Stability in strong acid
- No data found on poly(olefin sulfone) behaviour in 75 to 98 wt% H2SO4 (gap). Base-triggered degradation is reported for vinyl ester sulfone copolymers (Addo, Steele, Matson 2026, Polym. Chem., doi 10.1039/d5py00859j, search summary) [S].
- [S] Competing reaction: olefins are absorbed by concentrated H2SO4 to alkyl hydrogen sulfates; propylene "reacts rapidly and ethylene slowly" with concentrated acid (US 2210316; US 1598560), so dissolved olefin is consumed by the acid. https://patents.google.com/patent/US2210316 , https://patents.google.com/patent/US1598560

(c) Thermal
- [S] Olefin-SO2 copolymer degradation onset "in the 175 C range", pyrolysis complete at 225 C at 20 C/min; vacuum pyrolysis products are only the comonomers (olefin + SO2), chain unzipping (US patent 4179757, search summary). 
- [S] Td,50% for poly(1-hexene sulfone) / poly(1-decene sulfone) family copolymers 292 to 317 C (Addo et al. 2026, Polym. Chem.).
- [V] Random degradation of poly(1-butene sulfone) below 130 C (Dainton and Ivin 1952).
- [C] So any polysulfone falling to 400 to 700 K would release SO2 and olefin (448 to 590 K onset to completion).

(d) Supply of alkenes
- [V] Petkowski 2024: PV GC gave "strong upper limits to CH4, C2H4, C2H6 and C3H8" (Oyama et al. 1980b Table 3; numbers not extracted here, gap); C2H4, C2H6, C6H6 "identified" in reanalysed LNMS data at 51 km, flagged "possible contaminant", abundance N/A. No complex organics detected.
- [C] Required alkene supply equals the SO2 sink: 8e11 to 8e12 cm-2 s-1.

(e) Signatures
- [V] Cook et al. 1957: IR spectra of 20 polysulfones and 3 aliphatic sulfones recorded in the sulfone stretching region 7.5 to 9.5 um.
- [C] Pyrolysis MS: SO2 (64, 48) plus parent olefin (ethylene 28, 27; propene 42, 41; 1-butene 56, 41).
- Refractive index of aliphatic polysulfones: no value found (gap).

## 4. Elemental sulfur from SO2 + 2CO, and SO2 + 3CO -> COS + 2CO2

(a) Reactions and water balance
- [C] SO2 + 2CO -> S + 2CO2: 0 H2O; dH = -269.1 kJ, dS = -183.9 J/K (S rhombic); dG = -204.8 kJ at 350 K (log10 K = 30.6), -177.2 kJ at 500 K, -140.4 kJ at 700 K.
- [C] SO2 + 3CO -> COS + 2CO2: 0 H2O; dH = -297.0 kJ, dS = -182.0 J/K; dG = -233.3 kJ at 350 K (log10 K = 34.8), -169.6 kJ at 700 K. Product is a gas, not a solid.
- [C] Equilibrium pCO over S(s) at 350 K with pSO2 = 1.3e-4, pCO2 = 0.965 bar: 4e-14 bar, so thermodynamics does not limit; kinetics do.
- [C] Re-oxidation at depth (reaction quotient vs K, solid-S standard state, approximate VIRA T,p and CO 17 to 30 ppm [S]): 40 km (417 K, 3.5 bar) log K 24.1 vs log Q 12.4, forward favoured; 30 km (496 K, 9.8 bar) 18.7 vs 12.1, forward; 10 km (682 K, 47 bar) 11.0 vs 11.7, reverse (S + 2CO2 -> SO2 + 2CO) favoured. So sulfur reaching the hot lowest scale heights is thermodynamically returned to SO2 (rate unknown).

(b) Rates
- [S] Catalysed only: Fe-alumina catalyst (US Bureau of Mines), apparent Ea 18.3 kcal/mol over 350 to 600 C; metal oxide catalysts give > 95% S yield at about 450 C or above with stoichiometric feed (MIT report); COS by-product, ratio COS/SO2 removed maximum near 400 C; Fe2O3/gamma-Al2O3: COS and H2S intermediates below 400 C. https://www.osti.gov/biblio/7216240 ; https://digital.library.unt.edu/ark:/67531/metadc624197/m2/1/high_res_d/155283.pdf (search summaries). No rate at 350 K, uncatalysed or in acid, was found (gap). [C] Extrapolating Ea = 76.6 kJ/mol from 623 K to 350 K lowers the rate by exp(-76600/8.314 x (1/350 - 1/623)) = about 1e-5 relative to 623 K, on the same catalyst.
- [V] Jordan, Shorttle, Rimmer 2022 (Nat. Commun. 13, 3274): biological sulfur metabolisms in 47 to 57 km reproduce depletion only with 300 to 400 ppm CO (observed 17 to 45 ppm) or 300 ppm H2S (prior note so2_depletion.md).

(c) Thermal fate of S
- [V] Handbook of Mineralogy, sulphur: alpha 1.9579, beta 2.0377, gamma 2.2452 (Na), D 2.07 g cm-3. https://www.handbookofmineralogy.org/pdfs/sulphur.pdf
- Melting and boiling points (388 K, 718 K): standard values, not re-verified this session [S].

(d) Supply
- [C] CO needed: 2 per SO2, 1.6e12 to 1.6e13 cm-2 s-1 (3 per SO2 for COS). Cloud CO 17 to 45 ppm (as cited by Jordan 2022) [V via prior note].

(e) Venus models
- [V] Lefèvre M., Lefèvre F., Määttänen, Skog, Frandsen, Stolzenbach, Braude 2026, "The impact of the sulfur allotropes and sulfur hydrides on the Venus cloud chemistry", JGR Planets 131, e2025JE009523; arXiv 2610.36979 (abstract): polysulfur is a substantial upper-cloud reservoir "equivalent to a few ppmv", condensed S from about 30 to above 100 km, S2 condensed most abundant; not the cloud-top UV absorber. https://arxiv.org/abs/2610.36979
- [V] EPSC-DPS2025-306 (same group): storage up to about 0.5 ppm S with low SO2 below clouds, about 4 ppm with realistic SO2; condensed S2 about 0.25 ppm at cloud top; polysulfur "not large enough to explain" the SO2 gradient; H2S a few tenths ppm in lower clouds. https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-306.html
- No Venus model including SO2 + 2CO -> S + 2CO2 or SO2 + 3CO -> COS as a cloud-level heterogeneous sink was found (gap).

## 5. Claus products, polythionic acids and Wackenroder liquid

- [C] Claus: 2H2S + SO2 -> 3S + 2H2O: produces 2 H2O per SO2 removed (water-positive). H2S needed 1.6e12 to 1.6e13 cm-2 s-1.
- [V] H2S "a few tenths of ppm in the lower clouds" (EPSC-DPS2025-306); PV measured ppm-level H2S below clouds (same abstract, background). Jordan 2022 needs 300 ppm H2S for a biological route [V via prior note].
- [S] Concentrated H2SO4 oxidises H2S to S with SO2 release (textbook chemistry, not verified in a source this session); this would partly undo a Claus sink inside droplets.
- [S] Polythionic acids H2SnO6 are stable only in dilute aqueous solution and "rapidly destroyed at higher concentrations, releasing sulfur, sulfur dioxide and sometimes sulfuric acid"; slower decomposition below 20 C; faster at higher T and pH (Wikipedia, Polythionic acid; Spatolisano et al. 2021, https://re.public.polimi.it/bitstream/11311/1187287/1/2021_Spatolisano%20et%20al.pdf). Wackenroder liquid (H2S + SO2 in water) contains colloidal S and several polythionic acids (https://sulphur.atomistry.com/wackenroders_solution.html). [S]
- [C] Formation of Wackenroder products requires liquid water; in 75 to 98 wt% acid at 350 K they are expected to decompose to S + SO2 (no rate found, gap). Net storage then reduces to elemental S (section 4).

## 6. Metal-SO2 adducts, adsorbed SO2, SO2 hydrates

- [S] SO2 binds metals as a ligand mainly in low oxidation states (0 or +1), usually through S (Wikipedia, Sulfur dioxide; Metal sulfur dioxide complex). Fe(III) and Al(III) in acid are not of that type [C].
- [V] Ubukata et al., EPSC2026-375: in sulfuric acid droplets Fe is "mainly dissolved rather than present as hydroxo or sulfito complexes"; Fe-mediated SO2 oxidation by O2 "inefficient under low-O2, highly acidic conditions". https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-375.html
- [V] Jiang et al. 2024 (Sci. Adv. 10, eadg8826): Fe sequestering SO2 into iron minerals is "a tiny fraction of the total SO2 depletion" (prior note so2_depletion.md). https://pmc.ncbi.nlm.nih.gov/articles/PMC10776003
- [V] Lewis-base adducts: DABCO.2SO2 used as a solid SO2 source; 1:1 adducts with trimethylamine, dimethylacetamide (Wikipedia, Sulfur dioxide). Not acid-stable (amines are protonated) [C].
- [S] SO2 clathrate hydrate dissociation pressures measured over 279.9 to 285.2 K (Equilibrium Data of SO2 and Methyl Mercaptan Clathrate Hydrates, https://hal-mines-paristech.archives-ouvertes.fr/hal-00595536). [C] Not stable at 350 K; also needs water.
- SO2 physisorption capacity on mineral or sulfate surfaces at 350 K, 1e-4 bar: no data found (gap).

## 7. Nitrosylsulfuric acid NOHSO4

(a) Reactions and water balance
- [V] Lead chamber reactions as printed (Wikipedia, Lead chamber process): 2NOHSO4 + SO2 + H2O -> 3H2SO4 + 2NO (as printed, unbalanced; balanced form needs 2 H2O); 2NO + O2 -> 2NO2; NO + NO2 <-> N2O3; N2O3 + 2H2SO4 -> 2NOHSO4 + H2O. At high acid strength NOHSO4 precipitates as "chamber crystals". https://en.wikipedia.org/wiki/Lead_chamber_process
- [C] Balanced: 2NOHSO4 + SO2 + 2H2O -> 3H2SO4 + 2NO (2 H2O per SO2 in that step; net cycle SO2 + 1/2 O2 + H2O -> H2SO4, 1 H2O per SO2). Direct storage: 2SO2 + 3NO2 + H2O -> 2NOHSO4 + NO (0.5 H2O per SO2, needs 1.5 NO2 per SO2 = 1.2e12 to 1.2e13 NO2 cm-2 s-1).
- [S] NOx absorbed in highly concentrated H2SO4 gives crystalline NOHSO4 (NASA technical report, search summary, https://ntrs.nasa.gov/api/citations/19780005213/downloads/19780005213.pdf).

(b) Stability in acid / (c) thermal
- [V] Wikipedia, Nitrosylsulfuric acid: melting point 70 C (343 K); boiling point "decomposes"; soluble in H2SO4; decomposes in water. https://en.wikipedia.org/wiki/Nitrosylsulfuric_acid
- [C] Melts below cloud-base temperature (350 to 370 K), so it would not stay solid there.

(d) Supply and Venus proposals
- [V] Watson, Donahue, Stedman, Knollenberg, Ragent, Blamont 1979, GRL 6: lightning NO; NO2 "may catalyse the production of sulfuric acid aerosol"; may form NOHSO4; "The large partricles seen by the Pioneer Venus sounder probe may contain considerable quantities of NOHSO4"; requires odd nitrogen of "at least a parts-per-million mixing ratio". https://ntrs.nasa.gov/citations/19790067486
- [V] Ubukata et al. 2025 lab (EPSC-DPS2025-453; ACS Earth Space Chem. 9(6), 1525 [S for journal details]): 10 um H2SO4 droplet, 298 K, 1 atm; growth only with SO2 + NO2; log10 gamma(SO2) = 0.572 log10 n(NO2) - 15.03; gamma about 1e-7 needed to reproduce cloud-top SO2. https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-453.html
- [C] gamma = 1e-7 requires n(NO2) = 10^((-7 + 15.03)/0.572) = 1.1e14 cm-3, about 5 ppm at n_tot 2.2e19 cm-3.
- [V] Egan et al. EPSC2026-491: Venus PCM droplet module tests reactive uptake and the lead chamber route (Sill 1983, Icarus); required rate or NOx increases not given in the abstract. https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-491.html
- [V] Petkowski 2024: LNMS is the only in situ instrument that detected NOx.

(e) Signatures
- NO+ Raman/IR band: not verified this session (gap). [C] MS: NO (m/z 30) plus SO2/SO3 on heating.

## 8. Other published in-cloud SO2 sink proposals

- [V] Rimmer et al. 2021: hydroxide/mineral salts buffer droplets, trap SO2 as HSO3-/SO3^2-; NaOH, Ca(OH)2 candidates; hydroxide route releases water (water-positive). Section 1.
- [V] Bains et al. 2021: NH3 neutralisation, (bi)sulfite trapping, consumes water in trapping and NH3 production. Section 2.
- [V] Lefèvre et al. 2026: polysulfur reservoir, insufficient. Section 4.
- [V] Ubukata 2025, Egan EPSC2026-491: NO2 reactive uptake; net product H2SO4 consumes water. Section 7.
- [V] Ubukata EPSC2026-375: Fe(III)/O2 oxidation inefficient. Section 6.
- [V] Díaz Segado et al. EPSC2026-597 (with M. and F. Lefèvre): pathway analysis in Venus PCM; nightside NOx, ClOx, Sx contributions; depletion "still unexplained"; 130 ppmv below clouds to a few hundred ppbv near cloud top. https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-597.html
- [V] Mendi-Martos et al. EPSC2026-821: Rimmer in-droplet chemistry in 3D, no numbers (prior note).
- [V via prior note] Dai, Shao, Sheng 2024 (A&A 689, A55): dissolution at 50 to 90 km, release below clouds; full text 403.
- [V] Jiang et al. 2024: Fe minerals a tiny fraction.
- [V] Encrenaz et al. EPSC-DPS2025-366 (TEXES since 2012): SO2 at 67 km about 10 times lower than at cloud top; 57 to 62 km gradient usually near zero. https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-366.html
- Search did not find a published in-cloud SO2 storage proposal that is both water-free and acid-stable.

## 9. Mode 3 composition constraints

- [V] Nephelometer refractive index 1.32 +/- 0.03 at 49 km assuming spheres (Knollenberg et al. 1980; Ragent and Blamont 1979), as stated by Petkowski 2024 and by Baumgardner et al. 2022 (arXiv 2209.02054): estimates range "from as small as 1.32 in the lower cloud regions to as large as 1.50 in the haze"; polarimetry gives 1.46 +/- 0.015 at 365 nm, consistent with H2SO4. 70 wt% H2SO4 is closer to water (1.33), 95 wt% closer to pure H2SO4 (1.46) at 440 nm (Baumgardner 2022 citing Beyer et al.).
- [V] Explanations offered for low n: UV-absorbing particles or non-spherical crystals (Baumgardner 2022); sulfur-coated drops (Young 1983, prior note).
- [V] KH1980 (prior note mode3_particles.md): mode 3 index "difficult to estimate", m = 1.3 to 2.0 acceptable for some crystalline forms; Pollack 1980 reduced mode 3 N by a factor of 3 to match nephelometer backscatter.
- [V] Vega reaction GC (Gelman 1986; Porshnev 1987, 1988): aerosols collected on carbon fibres 63 to 48 km; SO2, H2O, CO2 evolved on heating consistent with H2SO4; calibration produced H2S, hinting at other constituents (Mukhin 1987) (Petkowski 2024). Mass: H2SO4 0.4 to 1 mg m-3 by GC; sulfate >= 2 mg m-3 by Vega 1 pyrolysis MS (Mogul 2025 summary, prior note).
- [V] XRF: Venera 13/14 S about 85%, Cl about 15% of detected elements (search summary of Surkov/Andreichikov, [S]); Fe 0.2 +/- 0.1 mg m-3 (Mogul 2025 summary); Vega: Cl, S and P in lower cloud, little Fe; P comparable to S at 52 to 47 km, none above 52 km (Andreichikov 1987a,b); Krasnopolsky 1989 says no reliable abundances of non-volatiles (P) can be derived from Vega XRF; Vega XRF could not measure Z < 15 (Petkowski 2024).
- [V] Mode 3 existence disputed (Toon et al. 1984); not confirmed by Vega spectrometers (Titov 2018) (prior note).
- [C] Match of candidates to n = 1.32: all candidate solids have higher indices (CaSO3 1.60 to 1.63; (NH4)2SO4 1.52; letovicite 1.50 to 1.53; sulfites about 1.5; S 1.96 to 2.25). None explains n = 1.32 as spheres; a low apparent index would need non-sphericity, as for any crystal.
- [C] Match to pyrolysis data: sulfite and polysulfone pyrolysis both give SO2, so Vega GC SO2 cannot discriminate them from H2SO4 on carbon; polysulfone would add olefin (not reported, but the GC was not set to detect it, gap); Ca, NH3 or NO would be the discriminating species.
- [C] Match to XRF: Ca not reported; Mg not measurable by Vega XRF; N not measurable by XRF.

```json
{
  "candidates": [
    {"name": "Calcium sulfite CaSO3", "reaction": "CaO + SO2 -> CaSO3 (or CaCO3 + SO2 -> CaSO3 + CO2; Ca(OH)2 + SO2 -> CaSO3 + H2O)", "water_per_SO2": 0.0, "acid_stable": "no", "acid_note": "Acidification releases SO2 (Monier-Williams/AOAC 990.28 principle); CaSO3 + H2SO4 -> CaSO4 + SO2 + H2O; needs droplets buffered to pH >= about 1 (Rimmer 2021). No rate in 75 to 98 wt% acid found.", "thermal_release_T_K": 963, "thermal_products": "853 K: 4CaSO3 -> CaS + 3CaSO4 (no SO2); 963 K: CaO + SO2; about 1053 K: CaS + 3CaSO4 -> 4CaO + 4SO2. Stable 400 to 700 K; may oxidise to CaSO4.", "supply_note": "Exogenous 1e-17 mol cm-2 s-1 vs needed 1.3e-12 to 1.3e-11 (5 to 6 orders short); dust at 5 wt% salt would need about 210 to 2100 Gt/yr (scaled from Rimmer 16 Gt/yr for 1e-13). Ca not reported by Venera/Vega XRF.", "signatures": "n 1.596 to 1.634 (hannebachite); Ca by XRF; SO2 on acid contact or above 850 to 960 K.", "srcs": ["https://arxiv.org/pdf/2101.08582", "https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_journals_2721667431", "https://link.springer.com/article/10.1007/BF01915517", "https://publications.gc.ca/collections/collection_2019/rncan-nrcan/m38-1/M38-1-222-1970-eng.pdf", "https://www.handbookofmineralogy.org/pdfs/hannebachite.pdf", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3349111/"]},
    {"name": "Magnesium sulfite MgSO3", "reaction": "MgO + SO2 -> MgSO3", "water_per_SO2": 0.0, "acid_stable": "no", "acid_note": "Same sulfite acid release as CaSO3.", "thermal_release_T_K": 353, "thermal_products": "SO2 release begins about 80 C, MgO at 80 to 250 C; disproportionation to MgSO4, MgS2O3, MgO above about 300 C; S above 400 C (Saeki 1979, search summary only).", "supply_note": "Same delivery problem as Ca; Mg(OH)2 unstable at Venus surface (Rimmer 2021); Mg not measurable by Vega XRF (Z < 15).", "signatures": "Hydrate index not found; SO2 release starting near cloud-base temperature.", "srcs": ["https://www.jstage.jst.go.jp/article/mukimate1953/1979/159/1979_159_59/_article", "https://arxiv.org/pdf/2101.08582"]},
    {"name": "Ammonium bisulfite NH4HSO3 / ammonium sulfite", "reaction": "NH3 + SO2 + H2O -> NH4HSO3", "water_per_SO2": 1.0, "acid_stable": "no", "acid_note": "Needs droplets neutralised to pH -1 to 1 with 9.3 to 18.1 M ammonium salts (Bains 2021); in unneutralised acid S(IV) is dissolved SO2.", "thermal_release_T_K": 373, "thermal_products": "NH3 + SO2 (+H2O); Bains: release as droplets settle, cloud base about 100 C, haze decomposes near 200 C (about 30 km).", "supply_note": "NH3 flux 1.1e11 t/yr, source unknown (Bains 2021); tentative NH3 Venera 8 and PV LNMS about 2 ppm at 51 km. NH3 production reaction consumes 2.5 H2O per surplus NH3.", "signatures": "NH3 (m/z 17) + SO2 on heating; ammonium sulfate n about 1.50 to 1.54; Mogul 2021a index reanalysis suggests NH4HSO4 in mode 3.", "srcs": ["https://pmc.ncbi.nlm.nih.gov/articles/PMC8719887", "https://arxiv.org/pdf/2401.04708", "https://www.handbookofmineralogy.org/pdfs/mascagnite.pdf"]},
    {"name": "Ammonium pyrosulfite (NH4)2S2O5", "reaction": "2NH3 + 2SO2 + H2O -> (NH4)2S2O5", "water_per_SO2": 0.5, "acid_stable": "no", "acid_note": "S(IV) salt; acid releases SO2 (same as bisulfite).", "thermal_release_T_K": null, "thermal_products": "NH3 + SO2 (+H2O); no TG onset found.", "supply_note": "As for bisulfite. Proposed by Titov 1983 as a near-UV absorber in the cold upper cloud.", "signatures": "As for bisulfite.", "srcs": ["https://arxiv.org/pdf/2401.04708", "https://core.ac.uk/download/187767774.pdf"]},
    {"name": "Anhydrous NH3-SO2 adducts (NH3.SO2, (NH3)2.SO2)", "reaction": "NH3 + SO2 -> NH3.SO2", "water_per_SO2": 0.0, "acid_stable": "no", "acid_note": "NH3 protonated in acid.", "thermal_release_T_K": 223, "thermal_products": "(NH3)2.SO2 decomposes near -50 C to NH3.SO2 (matrix IR study).", "supply_note": "As for NH3.", "signatures": "Yellow solid.", "srcs": ["https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_crossref_primary_10_1139_v75_375"]},
    {"name": "Ammonium hydrogen sulfate NH4HSO4 (reference, stores no S(IV))", "reaction": "NH3 + H2SO4 -> NH4HSO4", "water_per_SO2": null, "acid_stable": "yes", "acid_note": "Stable as the neutralised acid; does not hold SO2.", "thermal_release_T_K": 420, "thermal_products": "Melts 147 C; loses water to ammonium pyrosulfate; 'boiling point' about 350 C; sulfur oxides on strong heating.", "supply_note": "NH3 as above.", "signatures": "Index reanalysis (Mogul 2021a) compatible with NH4HSO4 in mode 3.", "srcs": ["https://en.wikipedia.org/wiki/Ammonium_bisulfate", "https://reference-global.com/download/article/10.2478/pjct-2022-0026.pdf", "https://arxiv.org/pdf/2401.04708"]},
    {"name": "Poly(olefin sulfone)s", "reaction": "n CnH2n + n SO2 -> (CnH2nSO2)n", "water_per_SO2": 0.0, "acid_stable": "unknown", "acid_note": "No data in strong acid; olefins themselves are absorbed by conc. H2SO4 as alkyl hydrogen sulfates (propylene fast, ethylene slow).", "thermal_release_T_K": 448, "thermal_products": "Olefin + SO2 only (unzipping); onset about 175 C, complete 225 C at 20 C/min; Td50 292 to 317 C for C6/C10 analogues.", "supply_note": "Needs 8e11 to 8e12 olefin cm-2 s-1; PV GC strong upper limits on C2H4, C3H8; LNMS C2H4 identification possible contaminant. Thermodynamics: Tc at Venus [S] 1.3e-5 to 1.3e-4 M is 175 to 293 K even at [M] = 1 M, below 350 K.", "signatures": "Sulfone IR 7.5 to 9.5 um; pyrolysis SO2 + olefin (m/z 28, 42 or 56).", "srcs": ["https://royalsocietypublishing.org/doi/10.1098/rspa.1952.0076", "https://onlinelibrary.wiley.com/doi/abs/10.1002/pol.1957.1202611410", "https://onlinelibrary.wiley.com/doi/abs/10.1002/pol.1958.1202912019", "https://pubs.rsc.org/en/content/articlehtml/2026/py/d5py00859j", "https://patents.google.com/patent/US2210316"]},
    {"name": "Elemental sulfur via SO2 + 2CO", "reaction": "SO2 + 2CO -> S + 2CO2", "water_per_SO2": 0.0, "acid_stable": "yes", "acid_note": "S is not attacked by H2SO4 at cloud temperatures in the sources read (not tested here); stored S does not release SO2 in acid.", "thermal_release_T_K": 680, "thermal_products": "Melts and evaporates (S2, S8); thermodynamics favour S + 2CO2 -> SO2 + 2CO near 10 km (682 K) [C].", "supply_note": "dG = -205 kJ at 350 K; only catalysed rates known (Ea 18.3 kcal/mol, 623 to 873 K); needs 1.6e12 to 1.6e13 CO cm-2 s-1; polysulfur models store only about 0.5 to 4 ppm S (Lefevre).", "signatures": "n 1.96 to 2.25, yellow, S8 vapour on heating.", "srcs": ["https://arxiv.org/abs/2610.36979", "https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-306.html", "https://www.osti.gov/biblio/7216240", "https://webbook.nist.gov/cgi/cbook.cgi?ID=C7446095", "https://www.handbookofmineralogy.org/pdfs/sulphur.pdf"]},
    {"name": "COS via SO2 + 3CO (gas, not a solid)", "reaction": "SO2 + 3CO -> COS + 2CO2", "water_per_SO2": 0.0, "acid_stable": "unknown", "acid_note": "Product is a gas; not a falling solid.", "thermal_release_T_K": null, "thermal_products": "n/a", "supply_note": "dG = -233 kJ at 350 K; needs 3 CO per SO2; COS by-product near 400 C in catalysis.", "signatures": "Gas-phase COS (IR 4.9 um band, not verified).", "srcs": ["https://webbook.nist.gov/cgi/cbook.cgi?ID=C463581", "https://www.osti.gov/biblio/7216240"]},
    {"name": "Claus sulfur (H2S + SO2)", "reaction": "2H2S + SO2 -> 3S + 2H2O", "water_per_SO2": -2.0, "acid_stable": "unknown", "acid_note": "Conc. H2SO4 oxidises H2S to S + SO2 (textbook, not verified).", "thermal_release_T_K": 680, "thermal_products": "As elemental S.", "supply_note": "Needs 1.6e12 to 1.6e13 H2S cm-2 s-1; H2S a few tenths ppm in lower clouds (Lefevre).", "signatures": "As sulfur; produces water.", "srcs": ["https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-306.html"]},
    {"name": "Polythionic acids / Wackenroder liquid", "reaction": "H2S + SO2 in water -> S + H2SnO6", "water_per_SO2": null, "acid_stable": "no", "acid_note": "Stable only in dilute aqueous solution; destroyed at higher concentration releasing S and SO2.", "thermal_release_T_K": null, "thermal_products": "S + SO2 (+H2SO4).", "supply_note": "Requires liquid water and H2S.", "signatures": "n/a", "srcs": ["https://en.wikipedia.org/wiki/Polythionic_acid", "https://re.public.polimi.it/bitstream/11311/1187287/1/2021_Spatolisano%20et%20al.pdf"]},
    {"name": "Metal-SO2 complexes / Fe sulfito / adsorbed SO2", "reaction": "M + SO2 -> M(SO2) (low-valent M)", "water_per_SO2": 0.0, "acid_stable": "no", "acid_note": "Fe in H2SO4 droplets mainly dissolved, not sulfito-complexed (Ubukata EPSC2026-375); Fe minerals a tiny fraction (Jiang 2024).", "thermal_release_T_K": null, "thermal_products": "n/a", "supply_note": "Fe 0.2 +/- 0.1 mg m-3 (Venera XRF via Mogul 2025).", "signatures": "n/a", "srcs": ["https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-375.html", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10776003"]},
    {"name": "SO2 clathrate hydrate", "reaction": "SO2 + about 6H2O -> SO2.6H2O", "water_per_SO2": 6.0, "acid_stable": "no", "acid_note": "Needs liquid water/ice.", "thermal_release_T_K": 285, "thermal_products": "SO2 + H2O; dissociation data 279.9 to 285.2 K.", "supply_note": "Not stable at 350 K.", "signatures": "n/a", "srcs": ["https://hal-mines-paristech.archives-ouvertes.fr/hal-00595536"]},
    {"name": "Nitrosylsulfuric acid NOHSO4", "reaction": "2SO2 + 3NO2 + H2O -> 2NOHSO4 + NO", "water_per_SO2": 0.5, "acid_stable": "yes", "acid_note": "Soluble in H2SO4, crystallises from strong acid; but reacts with SO2 + 2H2O -> H2SO4 + NO (lead chamber), net 1 H2O per SO2.", "thermal_release_T_K": 343, "thermal_products": "Melts 70 C; decomposes on boiling; decomposes in water.", "supply_note": "Needs >= ppm odd N (Watson 1979); gamma 1e-7 needs about 5 ppm NO2 (from Ubukata parameterisation); LNMS only in situ NOx detection.", "signatures": "NO (m/z 30) on heating; NO+ band not verified.", "srcs": ["https://ntrs.nasa.gov/citations/19790067486", "https://en.wikipedia.org/wiki/Nitrosylsulfuric_acid", "https://en.wikipedia.org/wiki/Lead_chamber_process", "https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-453.html", "https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-491.html"]}
  ],
  "polysulfone_thermo": [
    {"monomer": "1-butene", "dH_kJ_mol": -86.6, "dS_J_mol_K": -285.3, "standard_state": "1 mol/L each reactant, polymer in solution in monomer mixture; kinetic (calorimetric dH -92.0)", "src": "Dainton and Ivin 1952, Proc R Soc A 212, 207, doi:10.1098/rspa.1952.0076 [V abstract]"},
    {"monomer": "propene", "dH_kJ_mol": -93.7, "dS_J_mol_K": -285.3, "standard_state": "[C] inferred from Tc = 363 K at [M][S] = 27 mol2 L-2, assuming 1-butene dS", "src": "Cook, Dainton, Ivin 1957/1958 Tc [V abstract]; inference [C]"},
    {"monomer": "ethylene", "dH_kJ_mol": -105.3, "dS_J_mol_K": -285.3, "standard_state": "[C] bound (dH at most this value) from Tc > 408 K at [M][S] = 27, assuming 1-butene dS", "src": "Cook, Dainton, Ivin 1958 [V abstract]; inference [C]"},
    {"monomer": "Tc table at [M][S] = 27 mol2 L-2 (C)", "dH_kJ_mol": null, "dS_J_mol_K": null, "standard_state": "ethylene >135; propylene 90; 1-butene 64; 2-butene 34; 2-pentene 8; 2-heptene -38; isobutene 4; 3-methyl-1-butene 36; 4,4-dimethyl-1-pentene 14; cyclopentene 102; cyclohexene 24", "src": "doi:10.1002/pol.1957.1202611410; doi:10.1002/pol.1958.1202912019 [V abstracts]"}
  ],
  "mode3_constraints": [
    "Nephelometer n = 1.32 +/- 0.03 at 49 km assuming spheres (Knollenberg 1980; Ragent and Blamont 1979) [V via Petkowski 2024, Baumgardner 2022]; range 1.32 (lower cloud) to 1.50 (sub-cloud haze).",
    "Polarimetry n = 1.46 +/- 0.015 at 365 nm, consistent with H2SO4 [V Baumgardner 2022].",
    "KH1980: mode 3 index hard to estimate, 1.3 to 2.0 acceptable for crystals; mode 3 N reduced 3x by Pollack 1980 to match nephelometer [V prior note].",
    "Mode 3 existence disputed (Toon 1984), not confirmed by Vega spectrometers [V prior note].",
    "Vega reaction GC: SO2, H2O, CO2 evolved from carbon-fibre samples 63 to 48 km, consistent with H2SO4; calibration H2S suggests other constituents [V Petkowski 2024]; H2SO4 0.4 to 1 mg m-3 [V Mogul 2025 summary].",
    "Venera 13/14 XRF: S, Cl, Fe; Fe 0.2 +/- 0.1 mg m-3 [V Mogul 2025 summary]; S about 85%, Cl about 15% [S].",
    "Vega XRF: Cl, S, P in lower cloud, little Fe; P about equal to S at 52 to 47 km; no reliable non-volatile abundances (Krasnopolsky 1989); Z < 15 not measurable [V Petkowski 2024].",
    "Mogul 2021a reanalysis: NH4HSO4 compatible with mode 3 index [V via Petkowski 2024, Bains 2021].",
    "All candidate solids have n > 1.45 (CaSO3 1.60 to 1.63, ammonium sulfates 1.50 to 1.54, S 1.96 to 2.25) [V HoM]; none gives 1.32 as spheres [C]."
  ]
}
```
