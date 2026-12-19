# Organic candidates for the Venus unknown UV absorber: spectra, MAC, fits, carbon budget

Compiled 2026-12-16 for a spectral fitting test (target: absorption 320 to 500 nm, peak near 340 to 380 nm, cloud tops about 60 to 70 km).

Tags: **[V]** = I read the source text (PDF or page). **[S]** = search-engine summary or secondary citation only. **[NV]** = not verified; background knowledge or inference. **[calc]** = my own arithmetic, with the inputs stated.

Downloads were made with curl into `/tmp/claude-0/s/021007630995/scratchpad/dl_organic_uv/` (nothing downloaded was executed). Parsed or converted copies are in its `derived/` subfolder. The scratchpad can be cleared, so copy anything needed into the project.

Related notes: `uv_absorber_alternatives_and_probes.md` (inorganic candidates, FeCl3, missions), `aromatic_sulfonic_lab_tests.md`, `lnms_contamination_sources.md`.

---

## 0. The target: what the absorber must look like

- **Spacek, Lee, Rimmer & Petkowski 2026** ("A Model of UV-Blue Absorbance in Bulk Liquid of Venusian Cloud Aerosols Is Consistent with Efficient Organic Absorbers at High Concentrations", arXiv:2505.00880; published in *Astrobiology* 2026 per news reports [S]). From the current arXiv PDF [V]:
  - Radiative transfer back-calculation from the 2020 dayside reflectance campaign (Lee et al. 2022), 365 to 455 nm only.
  - Absorber assumed uniform in mode 1 and mode 2 over a **6 km layer below a 65 km cloud top**. Mode-1 and mode-2 sizes from Table 1 of the paper; 75% H2SO4 refractive index (Hummel et al. 1988).
  - Required bulk **decadic** absorption coefficient of the droplet liquid: **a375 = 1278 cm^-1**, falling to **< 54 cm^-1 at 455 nm** (Fig. 2). Napierian equivalent 1278 x ln10 = **2942 cm^-1** [calc]; this matches the 2942 cm^-1 in the v2 abstract.
  - Above about 450 nm, non-zero absorption is not statistically significant in their model.
  - Needed concentrations at 1278 cm^-1 (Table 2): quinine 73 g/L, vitamin A 7.2 g/L, chlorophyll a 9.7 g/L, beta-carotene 4.9 g/L, oxyhemoglobin 158 g/L; porphyrin-type (eps about 1e5, MW about 900) about 13 mM, about 12 g/L.
  - eps375 = 1e4 M^-1 cm^-1 needs 0.128 M; eps375 = 1e3 needs 1.28 M.
  - Their FeCl3 comparison: 1 g/L aqueous FeCl3 has a375 about 1 cm^-1, so linear scaling needs about 1.3 kg/L (in tension with Egan et al. 2026, see the other note).
  - Fig. 2 is the target curve; **no data file is given** (no data availability statement in the arXiv text) [V]. **Digitise Fig. 2** for a quantitative fit.
- **Equivalent imaginary index of the droplet liquid** at 375 nm: k = alpha * lambda / (4 pi) = 2.94e5 m^-1 x 375e-9 m / 12.57 = **0.0088** [calc].
- **Implied steepness:** a375/a455 > 23.7, so the absorption Angstrom exponent over 375 to 455 nm is **AAE > 16.4** [calc from Spacek's numbers]. This is the single most discriminating number for organic mixtures (see section 2.4).
- **Perez-Hoyos et al. 2018** (JGR Planets 123, doi:10.1002/2017JE005406; arXiv:1801.03820) [V]: MESSENGER/MASCS, NEMESIS; absorber mixed into mode 1; imaginary index peaks at **0.34 +/- 0.03 um, FWHM 0.14 +/- 0.01 um** (Gaussian assumed); cloud top (tau = 1) 75 +/- 2 km; sensitivity mainly at and above 60 km. The retrieved imaginary index spectrum (log scale, 1e-3 to 1e-1, 0.3 to 0.6 um) is **Fig. 14; digitisable**. Candidate comparison in Fig. 15 (relative absorption).
- Absorber optical depth at 365 nm: about 0.21 +/- 0.04 at the equator, 0.08 +/- 0.05 toward the pole (Molaverdikhani et al. 2012, as quoted by Titov et al. 2018) [V via the existing note `uv_absorber_alternatives_and_probes.md`].
- Lee et al. 2022 (2020 Venus campaign reflectivity, the dataset Spacek used): I did not check whether its 365 to 455 nm reflectance is published as a table [NV].

---

## 1. Digital UV-visible spectra: what exists and what I downloaded

### 1.1 Downloaded and tested (curl, HTTP 200, contents checked)

| Material | Saved path | Content, units | Wavelength range | Source / citation | Tag |
|---|---|---|---|---|---|
| **Suwannee River fulvic acid I (IHSS SRFA-I), 0.25 mg/L** | `dl_organic_uv/derived/srfa_I_0.25mgL_ioccg_tableB1.csv` (parsed from `dl_organic_uv/ioccg_cdom_protocol_draft2019.pdf`, Appendix B, Table B1) | **Napierian** absorption coefficient a_CDOM in **m^-1** (a = 2.303 A / l), mean, median, 2.5% and 97.5% quantiles of a Feb 2015 inter-lab round robin (12 instruments). 451 rows, 1 nm step | **250 to 700 nm** | IOCCG CDOM absorption protocol, public draft 19 Oct 2019 (Mannino et al.), https://ioccg.org/wp-content/uploads/2019/10/cdom_abs_protocol_public_draft-19oct-2019-sm.pdf | [V] |
| **SRFA-I, 0.50 mg/L** | `dl_organic_uv/derived/srfa_I_0.50mgL_ioccg_tableB2.csv` (Table B2, same PDF) | same, m^-1 | **250 to 700 nm** | same | [V] |
| **Titan tholin, N2:CH4 90:10, 300 K (Khare et al. 1984)** | `dl_organic_uv/tholin_khare1984_nk_all.csv` (original, UTF-16LE, tab separated); UTF-8 copy `dl_organic_uv/derived/tholin_khare1984_nk_utf8.tsv` | Optical constants n and k (dimensionless) vs wavelength in **um**; 90 points; stated accuracy n +/- 3%, k +/- 30% | 0.0207 to 920 um (sparse in our band: 263.8, 295.2, 326.3, 354.2, 387.4, 413.3, 442.8, 563.5, 688.8 nm) | NASA Optical Constants Database (OCdb): https://ocdb.smce.nasa.gov/dataset/Khare_1984_Icarus_dataset-1_gastholin_N2-CH4_90-10_300K/download-data/all ; Khare et al. 1984, Icarus 60, 127, doi:10.1016/0019-1035(84)90142-8 | [V] |

Key values from these files [V, read from the files]:
- SRFA-I 0.50 mg/L: a(365) = 0.4676 m^-1, a(375) = 0.3841 m^-1, a(400) = 0.2309, a(500) = 0.0412, a(600) = 0.0078 m^-1.
- Tholin: k(354 nm) = 0.11, k(387 nm) = 0.091, k(443 nm) = 0.060, k(564 nm) = 0.023, k(689 nm) = 0.0088; n about 1.63 to 1.72.

Notes:
- The IOCCG file is a **public draft**; a final version exists (IOCCG 2019/2020 protocol series, e.g. https://ioccg.org/wp-content/uploads/2020/09/absorption_protocol_final-incl-cover_rev.pdf is the separate absorption volume) [S]. I did not check that the final tables are identical [NV].
- SRFA spectra are measured in **pure water** (near neutral pH as dissolved), not in acid [V: "dissolved in ultrapure water"].
- A second OCdb tholin file (Imanaka et al. 2012) turned out to be **mid-IR only (2.5 to 25 um)**, so I deleted it [V].

### 1.2 Downloaded papers whose spectra are figures only (digitisable)

| Material | File saved | Figure to digitise | What it shows | Tag |
|---|---|---|---|---|
| **Formaldehyde in 85 wt% H2SO4, 60 min at 120 C ("tar-like" red-oil mixture)**, vs Venus model and graphene oxide | `dl_organic_uv/spacek2026_arxiv2505.00880.pdf` | **Fig. 4** | Relative spectra A/A375. Broad ramp from UV into the visible with no maximum; "does not resemble the spectrum of the unknown absorber" | [V] |
| **Glucose 0.1 mM in 85 wt% H2SO4, 60 C**, initial, 1 h, 5 h | same PDF | **Fig. 5** | Initial "rose-pink" product with a distinct peak at **320 nm**; evolves to a featureless ramp (tar) within hours | [V] |
| Venus required bulk absorption a(lambda), 365 to 455 nm | same PDF | **Fig. 2** | Target curve (decadic, cm^-1) | [V] |
| Bacteriochlorophyll (Blastochloris viridis) vs model | same PDF | Fig. 3 | Example porphyrin Soret band overlap | [V] |
| **Glycolic acid 10 mM in 85 wt% H2SO4, 7 days at 100 C** (product of HCHO + CO) | `dl_organic_uv/spacek2024_par.pdf` (accepted manuscript; Spacek et al. 2024, ACS Earth Space Chem 8, 89 to 98, doi:10.1021/acsearthspacechem.3c00261) | **Fig. 6B** (absorption spectrum); more spectra in SI **Fig. S14A to F** | 1 cm quartz cuvette, Cary 3500. Low T and dilute: negligible visible absorption; long heating of concentrated mixtures: absorption over most of the visible. 100 mM samples turn dark brown to black | [V] |
| **Propanal (0.030 M) and propanal + glyoxal / methylglyoxal in 48 and 76 wt% H2SO4, aged 274 days** | `dl_organic_uv/vanwyngarden2015_acp.pdf`; supplement `dl_organic_uv/vanwyngarden2015_acp_supplement.pdf` (no UV-vis data in the supplement) | **Fig. 7a (48 wt%), 7b (76 wt%)** | "Effective" molar absorptivity (M^-1 cm^-1, per mole of propanal), 200 to 800 nm, y axis up to about 3000. At 76 wt%: peaks at **270, 365, 388 (shoulder) and 458 nm**; methylglyoxal raises absorption more than glyoxal | [V] Van Wyngarden et al. 2015, ACP 15, 4225, doi:10.5194/acp-15-4225-2015 |
| Retrieved Venus imaginary index (MESSENGER) and candidate comparison | `dl_organic_uv/perezhoyos2018_arxiv1801.03820.pdf` | Fig. 14, Fig. 15 | See section 0 | [V] |

The Spacek 2024 Supporting Information (Fig. S14) is on pubs.acs.org; curl returned a Cloudflare 403 page, so it is **not downloaded** [V for the block].

### 1.3 Spectra that exist only as figures in papers I could not open

- **Nozière & Esteve 2005**, GRL 32, L03812, doi:10.1029/2004GL021942, "Organic reactions increasing the absorption index of atmospheric sulfuric acid aerosols": absorption index increase of **50 to 96 wt%** H2SO4 after uptake of acetaldehyde, acetone, 2-butanone, measured in the near UV and visible. Estimate: 100 pptv acetaldehyde over a 2 yr stratospheric lifetime raises the absorption index at 200 to 500 nm by about **4 orders of magnitude** [S, abstract via search; Wiley page returned 403].
- **Nozière & Esteve 2007**, Atmos. Environ. 41, 1150 to 1163, "Light-absorbing aldol condensation products in acidic aerosols: spectra, kinetics, and contribution to the absorption index": oligomers absorbing at **300 to 500 nm**; spectra of products of 6 carbonyls (acetaldehyde, acetone, propanal, butanal, 2-butanone, trifluoroacetone) in 96, 50 and 25 wt% H2SO4 [S]. Their 96 wt% propanal spectrum resembles Van Wyngarden Fig. 7b [V, as stated by Van Wyngarden 2015]. Most likely the best digitisable acid-aerosol chromophore spectra with absolute cross sections [NV].
  - Conference abstracts saved: `dl_organic_uv/noziere_esteve_EGU06-J-01619.pdf` (products absorb at 200 to 1100 nm; formed in 96, 50 and 25 wt% H2SO4; UV-vis light enhances formation; temperature effect small, about 30 kJ/mol over 273 to 314 K) [V]; `dl_organic_uv/esteve_noziere_EGU05-J-08768.pdf` (wetted-wall uptake, 0 to 96 wt%) [V].
- **Casale et al. 2007**, Atmos. Environ. 41, 6212 to 6224, doi:10.1016/j.atmosenv.2007.04.002: UV-vis kinetics of aldol products of C2 to C8 aliphatic aldehydes in sulfuric acid at several wt% and temperatures. Products from 2-methyl-2-pentenal absorb at about 266 and 233 nm in 75 wt% (cited by Van Wyngarden) [S/V-secondary]. Conclusion: too slow to move much organic mass into tropospheric aerosol [S].
- **Limbeck, Kulmala & Puxbaum 2003** (GRL; isoprene on acidic particles forming HULIS): cited by Spacek 2021 for "absorbance spectrum profile of humic acid-like substances in CSA" similar to the Venus absorber [V for the citation in `dl_organic_uv/spacek2021_arxiv2108.02286.pdf`; S for the paper itself].
- **Estes et al. 2019 / Björnerbäck et al. 2018**: carbon particles from glycerol or 5-HMF in hot concentrated sulfuric acid (approx. formula C470H213O109S, sulfonated "humic particles"); optics "similar to soot, graphene oxide, or humic acids" with absorbance from 220 to 250 nm extending into the visible [V via Spacek 2021, S for originals].
- **Limaye et al. 2018** (Astrobiology 18, 1181, doi:10.1089/ast.2017.1783): biomolecule and microbe spectra (Fig. 6) compiled from other publications; no data files [V, PMC page].

### 1.4 Not found

- **IHSS** does not appear to publish digital UV-vis spectra for SRFA/SRHA; the IOCCG round-robin tables above are the best digital SRFA spectrum I found. No SRHA digital spectrum found [S].
- **Sulfonated humic substances**: no UV-vis spectra found in any repository or paper surfaced by search [S]. Sulfonated humic-like carbon from sugars or glycerol in H2SO4 is described only qualitatively (above).
- **Brown carbon digital spectra**: Zenodo records exist (e.g. zenodo.org/record/6673039, UC Riverside secondary BrC from 1-methylnaphthalene and longifolene, MAC at 375 nm) [S], but **Zenodo returned HTTP 403 ("unusual traffic") from this session**, so nothing was downloaded. PANGAEA doi:10.1594/PANGAEA.896731 (Wong et al. 2019, ACP 19, 7319) was reachable but holds only MAC365/MAC400 time series, not spectra; I deleted it [V].
- Glycolaldehyde- or acetone-in-H2SO4 spectra: none found beyond Nozière & Esteve (acetone) and Moncada, Spacek & Benner 2024 (AAS 243 abstract 261.22, fluorescence of single-carbon organics in sulfuric acid; abstract only) [V for the citation].

---

## 2. Typical MAC at 365 to 375 nm and the effect of strong acid

Convention: MAC here is **Napierian**, m^2 per g of organic material (as in most BrC work and in the IOCCG a_CDOM). Decadic values are smaller by ln10 = 2.303.

### 2.1 Values

| Material | MAC near 365 to 375 nm (m^2/g) | AAE | Source | Tag |
|---|---|---|---|---|
| SRFA-I (IHSS), in water | **0.94 at 365; 0.77 at 375** (per g of fulvic acid; about 1.8 per g C if C is about 52%) | **6.8 (300 to 500 nm); 7.9 (375 to 455 nm)** | IOCCG Table B2 | [calc from V data]; C fraction [NV] |
| Ambient water-soluble BrC, SE USA | Abs365/WSOC about 3x higher in biomass-burning samples | **7 +/- 1** | Hecobian et al. 2010, ACP 10, 5965 | [V abstract] |
| HULIS, Lulin background station, biomass burning days | **1.16 +/- 0.75 at 370 nm** | n.a. | search result citing a Lulin HULIS study | [S] |
| Fresh biomass-burning BrC (aerosol optical, 370 nm) | **2.1 to 5.7**, falling after about 2 days of ageing | n.a. | ACP 2025 (vol. 25) studies surfaced by search | [S] |
| Secondary BrC (ozone episodes, 370 nm) | 1.25 +/- 0.56; biomass combustion 3.42 +/- 0.41 | n.a. | ACP 2025 | [S] |
| BrC classes (Saleh 2020): very weakly to strongly absorbing | k550 from 1e-4 to above 1e-1; w (spectral exponent of k) 6 to 9 down to below 1.5 | AAE about w + 1 | Saleh 2020 (via par.nsf.gov summaries) | [S] |
| Titan tholin (Khare 1984), bulk solid | **2.8 at 354 nm** (4 pi k / (lambda rho), k = 0.11, rho assumed 1.4 g/cm^3) | **3.7 (354 to 443 nm)** | OCdb file | [calc from V data]; density [NV] |
| Aldol products in 48 to 76 wt% H2SO4 | per-reactant effective eps up to about 1e3 M^-1 cm^-1 (y axis to 3000), value at 365 nm to be digitised | n.a. | Van Wyngarden 2015 Fig. 7 | [V axis; NV value] |
| Porphyrin-type (eps 1e5 at Soret, MW 900) for comparison | **25.6** | narrow band | [calc] | [calc] |

Rule of thumb: humic and BrC material is about **0.5 to 3 m^2/g at 365 nm**, with AAE about 4 to 8. Strongly absorbing, soot-like BrC and tars have lower AAE (flatter), not higher.

### 2.2 How absorption changes with acidity

- **Mild acidification lowers absorption.** Phillips, Bellcross & Smith 2017 ("Light absorption by brown carbon in the Southeastern United States is pH dependent", ES&T 2017 [S for journal]): absorption rises **about 10% per pH unit from pH 2 to 12**; AAE decreases by **0.18 per pH unit**; SRFA behaves the same way (AAE slope -0.16 per pH unit, AAE about 8% lower than ambient BrC). Mechanism: deprotonation of carboxylic acids (pKa 2.0 to 3.8) and phenols (pKa 7.2 to 10.9), charge-transfer in supramolecular assemblies [V, preprint via par.nsf.gov/servlets/purl/10026262]. Extrapolating, going from pH 7 to pH 2 lowers absorption by about 40% and raises AAE by about 1 [calc, linear extrapolation, NV beyond pH 2].
- Hennigan et al. 2023 (ACP 23, 14437): Abs365 sensitivity 5.1 to 17.2% per pH unit in cloud water [S]. Teich et al. 2017 (ACP 17, 1653): 370 nm absorption higher at alkaline than acidic pH [S].
- **Concentrated H2SO4 (H0 about -6 to -9) is a different regime** [NV synthesis of V items]:
  - Carbonyl and aromatic protonation (halochromism) can red-shift bands; I found no measurement of SRFA or humic acid dissolved in 75 to 96 wt% H2SO4.
  - Ongoing acid chemistry dominates: aldol condensation, dehydration, sulfonation, charring. Spectra darken with time and temperature, gaining visible absorption (Spacek 2024 Fig. 6, Spacek 2026 Figs. 4 and 5, Van Wyngarden 2015 Fig. 7) [V]. Higher acidity (76 vs 48 wt%) shifts aldol products to longer wavelengths with new bands at 365 and 458 nm [V].
  - Net effect: in strong acid, MAC at 365 nm rises over days to months while AAE falls toward a featureless tar ramp. That is the opposite direction to what Venus needs (section 2.4).

### 2.3 Required concentration in Venus droplets for each class [calc]

Using alpha_e(375) = 2.94e5 m^-1 (Spacek 2026):

| Absorber class | MAC375 (m^2/g) | Needed in droplet liquid | Approx. volume fraction |
|---|---|---|---|
| SRFA-like fulvic material | 0.77 | **about 380 g/L** | about 25% (rho 1.5) |
| Typical BrC | 1 | about 290 g/L | about 20% |
| Tholin-like solid | 2.8 | about 105 g/L | about 7.5% (rho 1.4) |
| Porphyrin-like dye | 25.6 | about 11.5 g/L | about 1% |

Consistency check: pure tholin has k(354 to 387 nm) = 0.09 to 0.11, about 10x the required k = 0.0088, so a roughly 10% tholin-like inclusion gives the right absorption at 375 nm [calc].

### 2.4 Spectral shape test

- Venus (Spacek model): AAE(375 to 455) > **16** [calc].
- SRFA: AAE(375 to 455) = 7.9; tholin: 3.7 (354 to 443); BrC: about 7; aged red oil, tars, graphene oxide: still flatter [calc, V].
- Conclusion [calc + V]: broad humic, BrC, tholin and red-oil mixtures **cannot reproduce the 365 to 455 nm drop on their own**. At the concentration needed at 375 nm, they would put about 5 to 10 times too much absorption at 455 nm. A Gaussian band (Perez-Hoyos: centre 340 nm, FWHM 140 nm) or a defined chromophore (Soret-like, quinine-like, early-stage aldol or dehydration products with defined bands, like the 320 nm glucose product or the 365 and 388 nm aldol bands) is needed. This agrees with Spacek 2026's own verdict [V].
- Caveat: Perez-Hoyos and Lee et al. suggest absorption from about 283 nm to past 500 nm, possibly from two absorbers [V]. A broad organic could serve as a weak second component for the 400 to 500 nm wing, not as the main absorber [NV].

---

## 3. Published fits of organic spectra to Venus data, and verdicts

| Study | What was compared | Method | Verdict | Tag |
|---|---|---|---|---|
| **Spacek et al. 2026** (arXiv:2505.00880; Astrobiology) | Required bulk a(lambda) vs HCHO-in-H2SO4 tar, graphene oxide (Fig. 4), glucose-in-H2SO4 (Fig. 5), bacteriochlorophyll (Fig. 3), Table 2 molecules | Normalised spectral overlay plus Beer-Lambert concentration estimate | Tar-like red-oil mixtures **do not** match (absorb too much in the red). A defined, acid-stable, efficient chromophore at **about 0.3 to 7% w/V** could. Porphyrins are illustrative only. Croconic acid and cyclic oxocarbon acids "merit further investigation" | [V] |
| **Perez-Hoyos et al. 2018** | Retrieved imaginary index vs 12 candidates; only organic: **croconic acid C5O5H2** (Hartley et al. 1989; spectral data Bertaux et al. 1996) | Chi-square below 0.6 um | Croconic acid **chi2 = 1.5e4, "a very bad spectral fit"** (S2O 14, OSSO 22, FeCl3 86) | [V] |
| **Limaye et al. 2018** | Fe-S proteins (Iro, HdrC), catalase, E. coli, biopterin, carotenoids, chlorophylls vs Venus albedo (Barker 1975; Wallace) and MESSENGER residuals (Figs. 6, 7) | Visual overlay, **no quantitative fit** | "Reasonable overlap"; overlaps "may be obtained from abiotic and biotic sources". Speculative. Biomass budget 0.2 to 14 mg m^-3 in lower-cloud particles | [V, PMC6150942] |
| **Spacek 2021** (arXiv:2108.02286) | Humic-like substances in concentrated sulfuric acid (Limbeck et al. 2003) vs the 245 to 500 nm absorber | Qualitative | Proposes red oil as the absorber, with spectral evolution tied to altitude | [V] |
| **Hartley, Wolff & Travis 1989** (Icarus 77, 382) | Croconic acid | Original proposal | Superseded by Perez-Hoyos 2018 chi2 | [S] |
| **Petkowski et al. 2024** (arXiv:2401.04708) | Review: organics, graphite, carbon suboxide polymer | Table 1 | Carbon suboxide polymer and fine graphite: "Not good fit to the Venus spectra". Limaye-type fits are arbitrary without evidence of presence | [V] |

I found **no published fit of humic or fulvic acid, BrC or tholin spectra to Venus albedo data** [S, two searches]. That gap is what our test would fill.

---

## 4. Carbon availability in the Venus clouds

### 4.1 Carbon sources

- **CO2**: about 96.5% of the atmosphere; inert without a strong reductant [NV].
- **CO**: about 40 +/- 10 ppmv at 65 to 70 km (VIRTIS nightside, Irwin et al.); 60 to 70 ppm at 65 to 75 km (Grassi et al. 2014); CO increases with height (scale height 4 km night, 9 km day; Marcq) [S]. CO dissolves in concentrated H2SO4 and is stored as [HCO]+. In 85% H2SO4, CO + HCHO gives glycolic acid (Koch-type), which slowly turns into coloured, fluorescent products [V, Spacek 2024].
- **HCHO**: modelled at **1 to 50 ppt** at 60 to 70 km. H atoms come from H2S photolysis, so the result is limited by H2S. NO at 5.5 ppb would cut HCHO by 50x [V, Spacek 2024].
- **Steady-state dissolved organic carbon from HCHO plus CO**: about **1.4e-4 M (0.14 mM) at 60 km** [V, Spacek 2024; restated in Spacek 2026].
- **OCS**: a few ppm at 30 to 35 km (1.1e-5 at 30 km, 3e-6 at 33 km), decreasing upward; photolysed above the cloud tops. OCS to CO conversion is supported by vertical and latitudinal gradients (Yung et al. 2009) [S]. I found no sourced value at 65 km [S].
- **Meteoric input**: total cosmic dust about **31 +/- 18 t/day** (Carrillo-Sanchez et al. 2020, Icarus); about 40% ablates. Only about **14 kg/day of intact carbon** survives entry, mostly delivered below the clouds (the same study) [S]. Earlier studies give about 32 t/day (Frankland et al. 2017) [S].

### 4.2 Upper limits on organics

- **"Venus Express SOIR, about 1% of droplet volume"**: I could **not** find a source for this. SOIR (2.2 to 4.3 um solar occultation) gives gas upper limits above the clouds: HCN, H2CO, NH3 (28.4 ppt), NOx and others (Mahieux et al. 2023), plus haze extinction near 3.0 um [V via Petkowski 2024; S]. I found no SOIR-based organic fraction for droplets. **Treat the 1% figure as unverified** [NV]; ask whoever supplied it for the citation.
- **Refractive index**: the polarimetric real index of about 1.44 to 1.46 (Hansen & Hovenier 1974) fits 75 to 85% H2SO4. Some retrievals need a higher index than pure acid can give, which leaves room for an n about 1.5 to 1.7 component [S]. Example: about 10% by volume of tholin-like material (n about 1.65) would raise n by about 0.02 [calc, volume mixing, NV]. That is near the polarimetric uncertainty of +/- 0.015, so polarimetry only weakly limits a roughly 10% organic inclusion.
- **Pioneer Venus LNMS**: no organic upper limit in the cloud particles was found. The m/z 78 "benzene" signal at 13 to 17 km is probably instrumental (see `lnms_contamination_sources.md`). Mogul et al. raise insoluble organic matter as a possible aerosol component but give no amount [V via that note].
- **Early statements**: Dayhoff et al. 1967, "no free carbon, hydrocarbons, formaldehyde, or any other organic molecule present in more than trace amounts" [V, quoted in Spacek 2026]. This is a theoretical position, not a measurement.

### 4.3 Carbon mass needed [calc]

Inputs: absorber optical depth at 365 nm of about 0.21 (equator); absorption treated as volume-proportional (small, weakly absorbing droplets); Venus area 4.6e14 m^2; pressure at 60 km about 0.24 bar [NV, VIRA-like]; CO 40 ppmv.

| Absorber class (MAC365, m^2/g) | Column (g/m^2) | Global mass (if planet-wide) |
|---|---|---|
| Porphyrin-like (25.6) | 0.008 | about 4e6 t |
| Tholin-like (2.8) | 0.075 | about 3.5e7 t |
| SRFA-like (0.93) | 0.23 | about 1.0e8 t |
| Weak BrC (0.5) | 0.42 | about 1.9e8 t |

- **Supply in the gas phase is ample.** The CO column above 60 km is about 6.1e4 mol/m^2 of gas x 40e-6, about 2.5 mol CO/m^2, about **29 g C/m^2**. That is 100 to 4000 times the carbon needed [calc].
- **Chemical conversion is the bottleneck.** Spacek 2026: the 0.14 mM equilibrium organic inventory, assembled into 50-carbon chromophores (2.8 uM) with eps 1e5, gives a375 about 0.28 cm^-1, about **4560 times too low** [V]. For SRFA-like material the gap is larger: 380 g/L needed vs about 0.14 mM C (about 1.7 mg C/L), about 2e5 times [calc].
- **Meteoric carbon fails by a wide margin.** At about 1 to 3 t C/day (31 t/day dust with roughly 3 to 10% C [NV]), or 14 kg/day intact, supplying 4e6 to 1e8 t of organics needs about 1e3 to 1e5 yr of accumulation. Spacek 2021 says red oil is turned into CO "within months" [V for that statement]. Meteoric organics can supply only a negligible part of the absorber (Spacek 2021 says the same for a cycle fed only by meteors and volcanism) [V].
- **Implication for the fit test**: a good spectral fit with humic, BrC or tholin material implies 7 to 25% organic by volume in mode-1 and mode-2 droplets. That is hard to reconcile with the refractive index, with the lack of a mechanism, and with the steep 375 to 455 nm slope. A defined chromophore needs about 1% by volume but has no known abiotic source at that level [calc + V].

---

## 5. Suggested inputs for the fitting test

1. Target: Spacek 2026 Fig. 2 (digitise; a375 = 1278 cm^-1 decadic, < 54 at 455) and Perez-Hoyos 2018 Fig. 14 imaginary index (digitise). Optionally the Gaussian form (340 nm, FWHM 140 nm).
2. Organic templates ready now: SRFA-I (250 to 700 nm, m^-1 per 0.25 or 0.50 mg/L; divide by concentration to get MAC), tholin k(lambda) (9 points from 264 to 689 nm; convert to alpha = 4 pi k / lambda).
3. Templates to digitise: Spacek 2026 Figs. 4 and 5 (red oil, glucose); Spacek 2024 Fig. 6B (glycolic acid product); Van Wyngarden 2015 Fig. 7a and 7b (aldol products in 48 and 76 wt%).
4. Free parameters: concentration (g/L) and, for mixtures, a second band. Report AAE(375 to 455) and the implied g/L and volume fraction for every fit.
5. Expected outcome from section 2.4: single broad organics fail on slope (AAE 4 to 8 vs above 16). The early-stage, defined-band acid products (glucose 320 nm peak, 76 wt% aldol 365 and 388 nm bands) are the organic templates most likely to fit the shape.

---

## Sources

- Spacek, Lee, Rimmer, Petkowski 2026: https://arxiv.org/abs/2505.00880 (PDF read)
- Spacek, Rimmer, Owens, Cady, Sharma, Benner 2024, ACS Earth Space Chem 8, 89: https://doi.org/10.1021/acsearthspacechem.3c00261 ; accepted manuscript https://par.nsf.gov/servlets/purl/10556862 (read)
- Spacek 2021, arXiv:2108.02286: https://arxiv.org/abs/2108.02286 (read)
- Perez-Hoyos et al. 2018: https://arxiv.org/abs/1801.03820 (read)
- Petkowski et al. 2024: https://arxiv.org/abs/2401.04708 (read)
- Limaye et al. 2018: https://pmc.ncbi.nlm.nih.gov/articles/PMC6150942 (read via fetch summary)
- Van Wyngarden et al. 2015, ACP 15, 4225: https://acp.copernicus.org/articles/15/4225/2015/ (read)
- Nozière & Esteve EGU abstracts: https://meetings.copernicus.org/www.cosis.net/abstracts/EGU06/01619/EGU06-J-01619.pdf ; https://meetings.copernicus.org/www.cosis.net/abstracts/EGU05/08768/EGU05-J-08768.pdf (read)
- Nozière & Esteve 2005 GRL: https://doi.org/10.1029/2004GL021942 (not accessible, [S])
- Casale et al. 2007: https://digitalcommons.oberlin.edu/faculty_schol/2473 ([S])
- IOCCG CDOM protocol draft 2019: https://ioccg.org/wp-content/uploads/2019/10/cdom_abs_protocol_public_draft-19oct-2019-sm.pdf (read)
- OCdb Khare 1984 tholin: https://ocdb.smce.nasa.gov/dataset/Khare_1984_Icarus_dataset-1_gastholin_N2-CH4_90-10_300K (file read)
- Phillips, Bellcross, Smith 2017 preprint: https://par.nsf.gov/servlets/purl/10026262 (read)
- Hecobian et al. 2010: https://acp.copernicus.org/articles/10/5965/2010/ (abstract read)
- Hennigan et al. 2023: https://acp.copernicus.org/articles/23/14437/2023/ ([S])
- Saleh 2020 class summary: https://par.nsf.gov/servlets/purl/10196233 ([S])
- Carrillo-Sanchez et al. 2020 cosmic dust at Venus: https://eprints.whiterose.ac.uk/149268/ ([S])
- CO and OCS profiles: Yung et al. 2009, https://authors.library.caltech.edu/14440/1/Yung2009p1346J_Geophys_Res-Planet.pdf ([S])
- Jiang et al. 2024 (iron-sulfur absorber, non-organic, for comparison; dataset doi:10.7910/DVN/LQX7FT): https://pmc.ncbi.nlm.nih.gov/articles/PMC10776003/ ([V page metadata only])
