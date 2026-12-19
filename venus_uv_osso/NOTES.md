# OSSO search in ultraviolet data (MESSENGER MASCS VIRS, Venus flyby 2, 5 June 2007)

Data: PDS Geosciences Node, mess-e_v_h-mascs-3-virs-cdr-caldata-v1/messmas_2101/data/cdr/vf2/mascs20070605/virs/vis/virsvc_vf2_07156_225458.dat
(960 spectra, 214 to 1053 nm, 2.3 nm pixels). Solar spectrum: TSIS-1 HSRS (LASP LISIRD), smoothed to 5 nm.
Cross-sections: cis and trans OSSO calculated (Frandsen 2020, MPI-Mainz atlas); SO2 Bogumil 2003.
Downloads live in the scratchpad (dl_mascs, dl_solar, dl_osso_xs, dl_so2); run Python with -I.

Scripts
- 01_read_virs.py: parses the CDR binary (offsets from label/virsvc.fmt).
- 02_reflectance.py: I/F = pi L d^2 / F, d = 0.7205 AU; keeps 256 footprints with incidence < 75 and emission < 70 deg.
- 03_fit_osso.py: fits ln R = a + b x + c (500/lam)^4 minus sum N sigma to (a) the median spectrum and (b) PC1 of colour residuals
  (ln R minus ln R at 650 nm, after a quadratic airmass trend). PC1 holds 94.7% of the colour variance and is the absorber contrast spectrum.
  Also scans rigid energy shifts (up to 0.4 eV) and 1.5x broadening of the calculated bands.
- 04_figure.py: osso_uv_test.png.

Results (results.json)
- PC1 rms: no absorber 0.0251; cis only 0.0250; trans only 0.0112; cis+trans as calculated 0.0099;
  one Gaussian (370 nm, FWHM 110 nm) 0.0041; cis+trans with bands 1.5x broader, no shift 0.0036; with free shifts up to 0.4 eV 0.0026.
  Bootstrap over footprints: rms spread about 1% of each value, so the ranking is stable.
- Calculated OSSO fails at 400 to 440 nm (too little absorption) and 470 to 560 nm (too much continuum curvature).
- With broadened bands the trans:cis column ratio from PC1 is 1.04.
- Median spectrum, broadened shapes: effective slant columns cis 1.5e16, trans 2.3e16 per cm2; divided by median airmass 3.18:
  5e15 and 7e15 (above-cloud equivalent). Real vertical columns are larger if the absorber is mixed into the cloud.
- SO2 is not separable from the continuum terms in this range (fitted column 0).

Interpretation
- The spectral shape neither confirms nor excludes OSSO. A cis+trans pair with bands 1.5x broader than calculated fits as well as any
  single broad band. Shape alone cannot pick between OSSO, ferric chloride and other broad absorbers at VIRS resolution and SNR.
- Abundance is the problem: the needed columns are 25 to 100 times the photochemical prediction (about 2e14).
- The cis share (about 5e15 above-cloud equivalent) sits at the top of the ALMA cis-OSSO ceiling (1.1e15 to 4.8e15). Trans is invisible to ALMA.
- Infrared: not tested. VIRS NIR (850 to 1450 nm) has no predicted OSSO bands; S=O stretches near 8 to 9 um overlap SO2 and H2SO4 aerosol.
  VEx SPICAV/VIRTIS need an ESA login (HTTP 401).

# Ferric chloride test (05_fit_iron.py, 06_iron_figure.py -> fecl3_uv_test.png, results_iron.json)
Lab spectra: Egan et al. 2025, Zenodo 10.5281/zenodo.15364165 (CC BY 4.0), Figure 5 (molar absorptivities of FeCl3 in HCl,
ferric sulfate in H2SO4) and Figure 7 (mixed FeCl3 + ferric sulfate sample in H2SO4, its fitted chloride part, and the
Perez-Hoyos 2018 absorber from MESSENGER). Fit range 300 to 700 nm (several lab spectra start at 300). All amounts held >= 0.
Two cloud approximations: linear (ln R ~ -N sigma, thin absorbing layer) and deep cloud (ln R ~ -sqrt(absorption), semi-infinite).
rms on PC1, linear / deep:
- one Gaussian 0.0041 / 0.0041; no absorber 0.0282
- OSSO as calculated 0.0102 / 0.0052; OSSO 1.5x broader 0.0036 / 0.0078
- Perez-Hoyos absorber 0.0109 / 0.0070
- FeCl3 in H2SO4 day 1 (chloride part) 0.0168 / 0.0085; FeCl3 4.15 M HCl 0.0178 / 0.0089; 12.2 M 0.0195 / 0.0112; 1.54 M 0.0252 / 0.0189
- ferric sulfate fits as zero (peaks near 220 to 290 nm). Best chloride+sulfate mix = 90% chloride, no gain.
Linear-mode Fe effective slant columns from the mean spectrum: 3e16 to 5e16 Fe per cm2.
Reading: the ranking flips with the cloud model, and the retrieved MESSENGER absorber itself only scores 0.007 to 0.011,
so differences below about 0.005 are model error, not evidence. Proper radiative transfer is the missing step.
Earlier bug noted: first pass allowed negative amounts in PC1 fits (sulfate fitted as an anti-absorber); fixed.

# Infrared and other ESA data
VEx PSA ftp is open without login as of 15 Dec 2026: VIRTIS (VEX-V-VIRTIS-2-3-*), SPICAV UV cleaned RDRs (VEX-V-SPI-2-UVRDR-CLEANED-*),
SPICAV IR, VMC. No credentials used.

# SPICAV UV below-320 nm test (07 to 10)
Data: PSA VEX-V-SPI-2-UVRDR-CLEANED-V1.0 (level 1A, dark-corrected counts, no radiometric or wavelength calibration), open without login.
46 dayside nadir files (2006 to 2007; GEO_VENUS.TAB incidence < 70, emission < 30), 1.1 GB in scratchpad dl_spicav/fits.
- 07: wavelength from solar lines (TSIS-1 HSRS): lambda = 214.9 - 0.526 (pixel - 200) nm, PSF 2.5 nm FWHM, corr 0.67 to 0.69, same in 3 files.
- 08: PCA of within-orbit ln-count variations (2587 spectra of 20 s, 46 orbits). Dominated by smooth shapes; any smooth candidate
  (FeCl3, sulfate, even with negative amount) lowers the misfit as a curvature term. Not interpretable. Kept for the record.
- 09: DOAS-style fit in 285 to 312 nm: cubic + band part of SO2 (Blackie 2011, 198 K) + shift + offset terms; smooth tilt from the cubic.
  Within-orbit SO2 slant-column scatter 4.7e16 cm-2 (formal error 0.7e16). Null tests (env NULL): template shifted by
  -3/-2/-1.3/-0.6/+0.6/+1.3/+2/+3 nm gives 3.1/3.6/4.6/5.1/4.1/3.5/2.7/2.0e16; mirrored 3.4e16. So the band signal is at most a weak
  excess over structured instrument noise. Smooth tilt vs SO2: r = -0.95 (real), -0.91 (mirrored), opposite sign to SO2's own effect:
  an instrument common mode, not chemistry.
- Conclusion: the below-320 nm test cannot be done with public level 1A counts. It needs calibrated reflectance (the SPICAV team's
  level 1B/2 or published SO2 maps) and a full radiative-transfer fit.

# Comparison with the SPICAV team's published SO2 (11, 12)
Published products: no derived SO2 table or map is public. Marcq et al. 2020 (Icarus 335, 113368) reprocessed 2006 to 2014 and
planned PSA delivery, but the PSA SPICAV ftp holds only EDR/RDR level 1A (checked 15 Dec 2026). Compared instead with the values
printed in Marcq et al. 2011 (Icarus 211, 58) and Marcq et al. 2013 (Nature Geoscience 6, 25): low latitudes 5 to 50 um-atm
(median about 10), falling poleward of about 25 deg to below 5; conversion about 10 ppbv at 72 km per um-atm (2013).
- Overlap: 15 of the 19 orbits in Marcq 2011 Table 2 are in our 46 files (86, 100, 108, 110, 111, 149 to 153, 325, 326, 328, 332, 334).
- Only within-orbit deviations can be compared (orbit mean is removed), so absolute columns and the 2007 rise cannot be tested.
- Poleward gradient of vertical SO2 (|lat| > 25, 19 orbits): real template +0.030 +/- 0.006 um-atm/deg; Marcq-like expectation
  -0.1 to -0.3. Wrong sign and 3 to 10 times too small. Null templates give the same sign: mirrored +0.019, shifts -2 to +1.3 nm
  +0.016 to +0.030; only +3 nm gives about zero.
- Within-orbit vertical scatter 0.65 um-atm (real) against 0.28 to 0.70 for null templates; published variation is tens of um-atm.
- Conclusion: the level 1A band fit does not recover the published latitude structure. The fitted "SO2" is dominated by an
  instrument or viewing-geometry common mode, which confirms that the below-320 nm test needs the calibrated products.

# Layered radiative-transfer fit (13_layered_rt.py -> results_layered.json), item 4
Two-stream, delta-Eddington adding model with these layers:
- CO2 Rayleigh.
- Haze: tau free, conservative.
- Upper cloud: tau 10, g 0.75.
- Semi-infinite lower cloud: flat co-albedo free.
- I/F scale and a linear calibration tilt, both free.

The absorber column is placed in the haze, the upper cloud or the lower cloud. The fit covers 300 to 700 nm, mean MESSENGER spectrum.
- No absorber: rms 0.187 in ln I/F.
- Calculated cis+trans OSSO: best 0.129 (upper cloud). Worse than every ferric chloride spectrum; its narrow calculated bands cannot match the broad absorber once multiple scattering shapes them.
- FeCl3 in 12.2 M HCl: 0.064 (upper cloud). Egan chloride part: 0.068. FeCl3 in 4.15 M: 0.080. FeCl3 in 1.54 M: 0.076.
- Perez-Hoyos empirical absorber: 0.081 (haze). It does not fit better than FeCl3, so the remaining misfit is mostly the model's continuum, not the candidate.
- Placement: every lab candidate fits best in the upper cloud (57 to 70 km). Haze-only is worse by 0.01 to 0.05. The lower cloud is excluded (rms 0.15 or worse), consistent with the absorber sitting at or near the cloud tops.
- Ranking reverses relative to the Beer-Lambert fits (OSSO 0.040 against FeCl3 0.074 there). The empirical fit's lambda^-4 term let a narrow band pair imitate a broad absorber. With layering and only a linear tilt, the broad iron band is preferred.
- Limits:
  - Two-stream, not a full phase function.
  - Disc-mean geometry.
  - Fixed cloud optical depth.
  - No SO2 (minor above 300 nm).
  - Calculated OSSO bands only; no measured gas-phase spectrum exists.
  - VIRTIS spectra were not fitted (download not attempted, size). The latitude and year band-shape map uses Akatsuki 283/365 nm instead (akatsuki_uvi).

# Red oil test (red_oil/, pre-registered in organics_lines/PREREGISTRATION.md, Amendment 3A)
Lab spectra: Spacek, Lee, Rimmer and Petkowski, arXiv 2505.00880 (CC BY 4.0). No numeric data are public, so the
curves were digitized from the PDF figure images (red_oil/01_digitize.py; overlay check in digitize_check.png;
values in redoil_digitized.csv):
- Fig. 4: formaldehyde after 60 min at 120 C in 85% w/w H2SO4, "red oil" (310 to 694 nm).
- Fig. 5: glucose products in 85% H2SO4 at 60 C, fresh, 1 h and 5 h (an ageing series; used from 275 nm, the 253 nm
  peak was not digitized).
Fits (red_oil/02_fit_redoil.py -> results_redoil.json, fit.log), 310 to 690 nm, layered model of 13_layered_rt.py,
best placement each:

| Candidate | Best rms | Against FeCl3 (0.050) | Verdict |
|---|---|---|---|
| no absorber | 0.177 | | |
| FeCl3, 12.2 M HCl | 0.050 (upper cloud) | reference | |
| Perez-Hoyos absorber | 0.055 (haze) | +0.005 | comparable |
| red oil from formaldehyde | 0.099 (haze) | +0.049 | disfavoured |
| glucose products, fresh | 0.155 (lower) | +0.104 | disfavoured |
| glucose products, 1 h | 0.170 (haze) | +0.120 | disfavoured |
| glucose products, 5 h | 0.136 (haze) | +0.086 | disfavoured |

- Two components (upper cloud): FeCl3 + red oil gives no gain (red-oil amount fitted to zero), and the same holds
  for the 1 h and 5 h glucose shapes. FeCl3 + fresh glucose product lowers rms to 0.040 (gain 0.010), so it passes
  the "contributes" rule.
- Exploratory check of that gain (red_oil/03_exploratory_320nm.py, not pre-registered): any band of the same width
  centred at 290 to 320 nm does as well or better (rms 0.032 to 0.044), and SO2 does better still (FeCl3 + SO2 0.0305).
  With SO2 in the fit, the fresh glucose product adds nothing (0.0304). The gain is short-wavelength absorption that
  SO2 already supplies, not evidence for a glucose-like product.
- PC1 (Beer-Lambert contrast spectrum) ranks red oil (0.014) between FeCl3 (0.020) and the Perez-Hoyos absorber
  (0.009). PC1 fits were shown earlier to depend on the cloud model, and the layered model is the decisive one.
- Ageing: the 5 h glucose shape fits better than 1 h but both are far worse than FeCl3. Red oil and aged products
  keep absorbing to 700 nm (half of their 375 nm value at 500 nm), while the Venus absorber falls to near zero by
  500 nm. Ageing moves the spectrum further from Venus, not towards it. The authors of the lab paper reach the same
  conclusion from their own model of the absorber.
Conclusion: tar-like red oil, fresh or aged, does not explain the MESSENGER ultraviolet absorber. Limits: digitized
curves, one formaldehyde preparation (120 C, much hotter than the clouds), relative shapes only, two-stream model.
Figure: red_oil/redoil_uv_test.png.

# Iron supply and iron sulfate spectra (iron_source/, iron_sulfate/; Amendment 4 in organics_lines/PREREGISTRATION.md)
Question: if the UV absorber is iron, where does the iron come from, and do the Jiang et al. 2024 iron sulfate
spectra fit? Pre-registered in commit 044d0f8 before any run.

## 4B. Jiang 2024 raw spectra (iron_sulfate/01_fit_jiang.py -> results_jiang.json, fit.log)
- Data: Harvard Dataverse doi:10.7910/DVN/LQX7FT. Solid = (liquid + solid) minus liquid, per the readme.
- After the pre-registered removal of the 750 to 850 nm grey offset, the rhomboclase and AFS solid spectra are
  flat to 0.02 absorbance. The cuvette difference is mostly scattering. Fits: 0.170 and 0.177, the same as no
  absorber (0.177). Rhomboclase + AFS: 0.170.
- The UV absorbance in these files is in the saturated liquid (dissolved Fe(III) sulfato complexes), peaking at
  310 nm (74 wt%) and 328 nm (84 wt%). Best fit (upper cloud) 0.095 and 0.096 against FeCl3 0.050: disfavoured.
  With SO2: 0.079 and 0.086 against FeCl3 + SO2 0.0305: disfavoured.
- PC1: the NNLS gives the dissolved spectra zero weight; AFS 0.020, FeCl3 0.020.
- Verdict: no Jiang iron sulfate spectrum replaces FeCl3. The Venus absorber peaks near 360 to 370 nm and reaches
  450 nm; Fe(III) in sulfuric acid absorbs 30 to 50 nm too far to the blue. Chloride complexes are what move Fe(III)
  absorption to the red, and chloride should not stay in the droplets (cloud_conditions/, section 3).
  Limit: Jiang's paper matches Venus with processed (normalized) spectra; this test uses the raw files as published.

## 4A. Delivery budget (iron_source/)
- 01_plume.py: Woods-type plume, no fallout, no wind. Earth validation passed (+15%, +2%, -9%, -8% against Mastin
  2009 at 1e6 to 1e9 kg/s). Venus with the pre-registered vent (1300 K, 200 m/s, 2 to 7 wt% H2O, vent 1 to 8 km):
  every column collapses within 1 to 3.5 km of the vent at any rate up to 1e11 kg/s. At 92 bar the gas phase is
  dense, so the jet never becomes lighter than the air.
- Deviation (02_plume_sensitivity.py, not pre-registered): with Lefevre et al. 2025's extreme exits (1600 K,
  340 m/s) or a pyroclast heat capacity of 1600 J/kg/K the column flips to buoyant and rises through the near-neutral
  lower atmosphere to 70 km or more. The outcome is bimodal and set by vent conditions, so my model cannot give a
  cloud-reach probability. The Monte Carlo therefore uses three cases: pre-registered (p_cloud = 0), Lefevre et al.
  2025's published share of plumes reaching 45 km (2.5 to 11%), and a bound where every explosive event delivers
  its fine ash. Event duration and eruption rate are not used (the reach probability does not depend on them here).
- 03_budget_mc.py (budget.json, budget.log), 10,000 draws of 1000 years:

| Source | Mean column, 1-year residence (Fe/cm2) | P_persist | Verdict | Residence needed for 3e16 |
|---|---|---|---|---|
| Meteoric, all Fe (31 t/day) | 4.9e12 | 0 | unable | 6100 yr |
| Volcanic, pre-registered | 0 | 0 | unable | never |
| Volcanic, Lefevre odds | 6e12 (p95 1.3e14) | 0 | unable | 4900 yr |
| Volcanic, bound | 1.2e14 (p95 2.5e15) | 0 | unable | 250 yr |
| Volcanic, bound, up to 10 km3/yr | 3.7e14 (p95 1.8e16) | 0.0001 | unable | 82 yr |
| FeCl3 vapour (hematite + HCl) | 7.6e10 | | unable | |
| FeCl2 vapour (magnetite-hematite buffer) | 1.0e14 | | unable | |

  Required: 1e16 to 1e17 Fe/cm2 with residence 30 days to 3 years.
- The strongest steady source is FeCl2 vapour from surface rocks (x 5e-13, flux 3e6 Fe/cm2/s), about 20 times the
  meteoric flux (1.6e5 Fe/cm2/s), still about 300 times short. It scales with eddy diffusion (1e4 cm2/s assumed) and
  with HCl squared over H2O. In the clouds it would oxidise to Fe(III) and lose its chloride as HCl.
- Conclusion: no known supply route holds 1e16 Fe/cm2 in the clouds. Only the most extreme volcanic corner
  (10 km3/yr, every explosive eruption reaching the cloud, all fine-ash iron leached) touches the required range, and
  only for a few years after a large eruption, not for 46 years. Either the residence time of iron in the cloud
  system is centuries (recycling of solids below the cloud base, which is not modelled), or the absorber needs far
  less iron than FeCl3 implies, or it is not iron.
- Limits: global mixing assumed; no recycling of iron between the haze below the clouds and the droplets; JANAF
  values at 740 K with surface minerals at unit activity; meteoric Fe treated as all delivered and soluble.
Figure: iron_source/iron_source_and_sulfate.png.

# Three explanations for the iron shortfall (iron_tests/, akatsuki_uvi/03_localtime.py; Amendment 5)
Pre-registered in a37b180 before any step ran. Literature inputs: research_notes/iron_uv_cross_sections.md and
research_notes/venus_cloud_iron_insitu.md (each value marked verified, read off a figure, or snippet).

| Step | Hypothesis | Result | Verdict (pre-registered rule) |
|---|---|---|---|
| 1 | H2 less iron | tau365 floor 0.24 (Perez-Hoyos shape in the haze). Lowest N_min measured at 365 nm: deoxyhemoglobin 1.8e15, oxyhemoglobin 2.8e15; FeCl4- 1.3e16; hematite 3.9e16; Fe(III) in H2SO4 2.1e17 | H2 dead for iron |
| 2 | iron fingerprint | FeCl4- 315:362 ratio 0.96 x lab; forcing lab ratio costs 0.0000 | fingerprint present, but see power check |
| 3 | H1 recycling | tau_eff 0.2 to 18.5 yr over the whole grid (needed 280, kill line 28) | H1 dead |
| 4 | H1 reservoir | H1 best case predicts 2e-4 mg/m3 Fe at 48-51 km; Mogul et al. 2027 report 0.8 +/- 0.5 | "supported" by the letter of the rule |
| 5 | in-situ vs inert | only 5 of 14 pairs cover both 8-11 h and 13-16 h; all 5 same sign | inconclusive |
| 6 | probe target | iron absorber Fe/S 8e-4 to 5e-2; supply-limited 5e-6 to 5e-5 | (no rule) a probe needs about 1e-4 |

Notes on each step:
- Step 1. The only way under 1e15 is a heme Soret band (131,000 per Fe at 414 nm) moved to 365 nm, an upper bound
  that no known heme meets, and heme's narrow Soret band does not match the broad Venus absorber. Missing data:
  Fe2(OH)2 4+, ferrihydrite, schwertmannite, jarosite, ferrioxalate, FeSCN2+, goethite (limonite stand-in only).
  Band-maximum values used as upper bounds favour H2, so the verdict is conservative for those rows.
- Step 2 power check (02b_power.py, not pre-registered): rms 0.0407 with no 315 nm band (rho 0), 0.0381 at rho 1,
  0.0398 at rho 2, 0.0442 at rho 4. Removing the 315 nm band costs 0.0026, below the 0.005 model error, because SO2
  covers the same range. The test passes but has little power: the spectrum allows FeCl4- without requiring it.
- Step 3. Recycled particles mix through the whole column and about 98% of the air is below 48 km, so even iron that
  never leaves the atmosphere (settling-only surface, total residence up to 420 yr) spends little of it in the cloud.
  Fe2(SO4)3 stays stable to within 0.3 km of the surface (JANAF, SO3 1 to 10 ppm), so breakdown is not the limit.
  Deposition velocities of 0.01 and 0.1 cm/s (deviation, added) change nothing.
- Step 4. The Mogul et al. (EPSL 699, 120500; Pioneer Venus LNMS reanalysis) Fe is 3600 times what the best recycling
  case can hold, and as a column (2.6e18 Fe/cm2 at 48-51 km) 30 to 260 times what the UV fits need, but in the lower
  cloud, under most of the cloud optical depth. Formally H1 "supported", physically a contradiction: either the LNMS
  Fe is not cloud iron (inlet or instrument origin), or a process not in any model here holds iron in the cloud.
  The Fe:sulfate mole ratio of 2 is also 40 to 2500 times the iron-absorber prediction for the upper cloud.
  Literature note: the Petryanov et al. 1981 Fe/Cl X-ray detection is Venera 12; Titov 2018 and Petkowski 2024
  attribute it to Venera 13/14.
- Step 5. All five usable pairs are brighter in the afternoon in both bands, which looks like leftover photometry
  (Minnaert k differs strongly between bands and images). The archive sample does not test the question.
- Step 6. A probe resolving Fe/S near 1e-4 in 57 to 70 km particles separates an iron absorber from supply-limited
  iron by more than a factor of 10 on either side.
Conclusion: within iron, the absorber needs at least about 1e16 Fe/cm2 (every measured species), and nothing in the
supply or recycling physics holds more than about 1e14. H1 and H2 fail. The one datum that points the other way is
the LNMS iron, which is far larger than either and sits below the absorbing layer. H3 (not iron) is the simplest
reading, unless the LNMS iron is real and its holding mechanism is found.
Figure: iron_tests/iron_hypotheses.png.

## Amendment 6B (2026-12-16): heme family, missing iron species, non-iron candidates (iron_tests/08_amendment6b.py)
Sources: research_notes/iron_uv_cross_sections_2.md, research_notes/uv_absorber_alternatives_and_probes.md.
Minimum column (tau365 floor 0.238; under 1e15 Fe/cm2 needs eps > 62,000 per Fe):
| Species | eps ~365 (per Fe or molecule) | N_min | status |
|---|---|---|---|
| hematin, acetic acid | 72,800 | 8.6e14 | verified |
| hemin monomer / pi-pi dimer / mu-oxo dimer | 36,000 / 55,000 / 46,000 | 1.7e15 / 1.1e15 / 1.4e15 | figure |
| Fe(TPrP)Cl (Fe(TPP)Cl analogue, 378 nm) | 57,500 | 1.1e15 | proxy |
| Fe2(OH)2 4+ | 315 (table) to 500 (figure) | 1.2e17 to 2.0e17 | verified table |
| ferrioxalate | 625 | 1.0e17 | figure |
| FeSCN2+ (band max, not water) | 13,700 | >= 4.5e15 | upper bound |
| PPIX ester / H4TPP2+ / chlorin e6 / B12 (no Fe) | 42,900 / 25,300 / 47,800 / 24,900 | 1.5e15 / 2.5e15 / 1.3e15 / 2.5e15 molecules | verified |
| ferrihydrite, schwertmannite, jarosite | no UV n,k found | - | - |
By the letter of the step 1 rule, H2 survives for one iron species: hematin (Fe protoporphyrin IX) in acetic acid.
Chemistry caveat: Fe porphyrins are demetallated by 96% H2SO4 within 15 min (Pleyer et al. 2022, Astrobiology,
doi 10.1089/ast.2021.0144); the ligand survives as the dication, which carries no iron.
Shape fits (310 to 690 nm, rule of 3A/4B, FeCl3 0.0501, FeCl3 + SO2 0.0305): every digital spectrum is disfavoured.
| Candidate | best layer | rms | vs FeCl3 | +SO2 rms | vs FeCl3+SO2 |
|---|---|---|---|---|---|
| hematin | upper | 0.1532 | +0.103 | 0.0796 | +0.049 |
| PPIX dimethyl ester | lower | 0.1744 | +0.124 | 0.0904 | +0.060 |
| H4TPP2+ dication | lower | 0.1580 | +0.108 | 0.1202 | +0.090 |
| chlorin e6 | lower | 0.1598 | +0.110 | 0.0864 | +0.056 |
| vitamin B12 | haze | 0.1761 | +0.126 | 0.1203 | +0.090 |
Porphyrin Soret bands are 30 to 40 nm wide; the Venus absorber spans about 300 to 500 nm.
Deviation: no fit for S3, S4, Sx, NOHSO4 or Cl2. Only hot-gas (723 to 843 K) S3/S4 spectra exist, Sx has no
lab spectrum, and the literature already rejects Cl2 and NOHSO4 (Petkowski et al. 2024) and polysulfur at
cloud top (Lefevre et al. 2026). Recorded here, not run.
