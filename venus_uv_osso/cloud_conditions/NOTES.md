# OSSO and ferric chloride under Venus cloud conditions (15 Dec 2026)

Question: what do the UV spectra of OSSO (cis and trans S2O2) and of ferric iron/ferric chloride look like at cloud conditions? Cloud conditions here means 230 to 300 K and 75 to 98 wt% H2SO4. And does that change how well each one explains the unknown UV absorber?

No wet lab was available. This folder holds three things:

- the computational part (OSSO);
- a literature and solubility analysis (iron);
- a lab protocol for the measurements that are still missing (LAB_PROTOCOL.md).

Nothing was committed.

## 1. OSSO cross sections at cloud temperatures (computational)

### Method

- **Ground states** (01_osso_opt_freq.py): CAM-B3LYP/aug-cc-pVDZ with density fitting in PySCF 2.15.1, geomeTRIC optimizer, analytic RKS Hessian.
  - cis (C2v): S-S 2.020, S-O 1.502 A, OSS 110.9 deg. Frequencies 158, 323, 498, 584, 1113, 1173 cm-1.
  - trans (C2h): S-S 2.022, S-O 1.508 A, OSS 109.4 deg. Frequencies 232, 236, 381, 653, 1106, 1141 cm-1.
  - trans lies 11.3 kJ/mol above cis.
- **Ensembles** (02_osso_ensemble_td.py): 140 geometries per isomer.
  - Geometries are drawn from the harmonic Wigner position distribution. Each normal coordinate has variance (hbar/2 omega) coth(hbar omega / 2kT).
  - The draws use a proposal temperature of 350 K. Each target temperature (0, 230, 300 K) is then obtained by importance reweighting of the same geometries (03_osso_spectra.py).
  - Effective sample sizes: 91 to 97 at 0 K, 127 at 230 K, 137 to 138 at 300 K, out of 140.
  - Using the same geometries makes the temperature differences nearly free of sampling noise. Paired bootstrap errors are given below.
- **Excitations**: TDA CAM-B3LYP/aug-cc-pVDZ, 6 singlet states per geometry. This covers about 230 to 600 nm.
  - All SCF and TDA runs converged.
- **Line shape**: each transition is broadened with a 0.1 eV FWHM Gaussian (the Frandsen 2020 choice). The cross section uses the Crespo-Otero and Barbatti form: sigma(E) = 1.0976e-16 cm2 eV / E * sum dE f g(E - dE).
- **Calibration**:
  - Equilibrium-geometry TDDFT bright state (state 2 for both isomers): cis 340.2 nm, f 0.1045; trans 372.8 nm, f 0.1222.
  - Energy shifts to the CC3 vertical values (Frandsen 2016; cis 316 nm, trans 364 nm): cis +0.279 eV, trans +0.080 eV.
  - Oscillator-strength scale factors f_CC3 / f_TDDFT: cis 0.737, trans 0.606. Both differ by more than 20%, so they were applied to all states.
- **Sensitivity run**: the same 230 K ensemble shifted instead to the Frandsen 2020 equilibrium EOM-CCSD values (cis 333 nm, trans 374 nm). Shifts: cis +0.078 eV, trans -0.011 eV.

Outputs:

- osso_xs_T.csv and osso_xs_T.npz: absolute cross sections in cm2/molecule, 250 to 600 nm on a 1 nm grid.
  - Columns: cis and trans at 0, 230 and 300 K, the 230 K alternative-shift version, and the Frandsen 2016 Lorentzian.
- osso_xs_T_summary.json: all metrics.
- osso_xs_T.png: figure.

Compute time: about 1.5 h of wall time on 4 cores, including about 10 min lost to a bad starting geometry. aug-cc-pVTZ TDDFT took about 200 s per geometry, too slow for an ensemble. So the whole chain uses aug-cc-pVDZ and 140 geometries per isomer, against the 2000 of Frandsen 2020.

Basis check at a non-optimized test geometry, cis bright state: aug-cc-pVDZ 331 nm, aug-cc-pVTZ 327 nm, def2-TZVPD 324 nm. The basis error is about 0.05 eV, and the CC3 shift absorbs it.

### Results (230 and 300 K against 0 K)

Two width measures are used:

- Band FWHM: the FWHM of the full spectrum.
- Gaussian FWHM: 2.355 x the standard deviation of the bright-state energy, f-weighted. This one is robust to sampling noise.

| | 0 K | 230 K | 300 K |
|---|---|---|---|
| cis: band peak (nm) | 318.0 +/- 5 | 317.4 | 317.6 |
| cis: peak sigma (1e-17 cm2) | 1.66 | 1.56 | 1.47 |
| cis: band FWHM (eV) | 0.50 | 0.50 | 0.51 |
| cis: bright-state mean (nm) | 322.8 | 323.8 | 324.4 |
| cis: bright-state Gaussian FWHM (eV) | 0.488 | 0.511 | 0.532 |
| trans: band peak (nm), flat-topped | 354 to 368 (+/- 10) | 368.0 | 368.0 |
| trans: peak sigma (1e-17 cm2) | 1.49 | 1.39 | 1.35 |
| trans: band FWHM (eV) | 0.49 | 0.52 | 0.53 |
| trans: bright-state mean (nm) | 368.1 | 369.7 | 370.8 |
| trans: bright-state Gaussian FWHM (eV) | 0.500 | 0.500 | 0.509 |

Changes from 0 K, with paired bootstrap 1 sigma:

- **cis**:
  - Bright-state mean red-shifts 0.013 +/- 0.008 eV at 230 K (+1.0 nm) and 0.019 +/- 0.012 eV at 300 K (+1.6 nm).
  - Gaussian FWHM grows by 4.7 +/- 2% at 230 K and 8.9 +/- 3% at 300 K.
  - Peak cross section falls by 6% at 230 K and 12% at 300 K.
- **trans**:
  - Red-shifts 0.014 +/- 0.006 eV at 230 K (+1.6 nm) and 0.024 +/- 0.008 eV at 300 K (+2.7 nm).
  - Gaussian FWHM changes by 0 +/- 2% at 230 K and +1.8 +/- 3% at 300 K.
  - Peak cross section falls by 7% at 230 K and 10% at 300 K.
- The apparent 14 nm jump of the trans maximum between 0 and 230 K is not physical. The trans band has a flat top, and its argmax moves between two shoulders (bootstrap sd 10 nm). The bright-state mean is the reliable measure.

Why the temperature effect is small: most of the ensemble width is zero-point motion. Only the lowest modes have hbar omega comparable to kT: the cis torsion at 158 cm-1, and the trans modes at 232 and 236 cm-1. For the cis torsion, the Wigner variance grows by a factor 2.2 at 230 K and 2.8 at 300 K, but that mode moves the bright state little.

Against the 0.6 eV Lorentzian of Frandsen 2016:

- The physically broadened band has a similar FWHM: about 0.50 to 0.53 eV, against 0.60 eV.
- Its peak is about 1.6 times higher: 1.56 against 0.90 (cis) and 1.39 against 0.86 (trans), in 1e-17 cm2 at 230 K.
- Its wings are nearly Gaussian, so it has almost no red wing. Ratio of sigma to peak sigma at 230 K, this work against the Lorentzian:

| | cis 400 nm | cis 450 nm | trans 450 nm | trans 500 nm |
|---|---|---|---|---|
| this work, 230 K | 1e-5 | 9e-5 | 3e-3 | 4e-5 |
| Lorentzian 0.6 eV | 0.12 | 0.06 | 0.18 | 0.09 |

- The ensemble bands are asymmetric, with red shoulders (cis 340 to 360 nm, trans 400 to 420 nm) from the low-frequency modes. The smaller bumps are partly sampling noise from 140 geometries.
- The ensemble width depends on the per-transition Gaussian: with delta = 0.05 eV the cis spectrum is under-smoothed (FWHM 0.26 to 0.35 eV, spiky); with 0.15 eV it is 0.51 to 0.53 eV. The bright-state Gaussian FWHM (about 0.5 eV) does not depend on delta.

Against the Frandsen 2020 ensemble used in 13_layered_rt.py (EOM-CCSD, 2000 geometries, 0 K, peaks at 340 and 379 nm on the VIRS grid):

- Our trans band at 368 to 371 nm agrees within about 10 nm.
- Our cis band is about 20 nm bluer. This comes from the calibration: anchoring to the CC3 316 nm value, which was computed at an MRCI geometry, versus 333 nm from EOM-CCSD at the CCSD(T) geometry. Frandsen 2020 discuss this difference themselves. The 230 K alternative-shift spectrum peaks at 335 nm (cis) and 378 nm (trans).

## 2. Layered RT refit (14_layered_rt_osso_T.py, results_layered_osso_T.json, 14_layered.log)

Setup:

- 14_layered_rt_osso_T.py is a copy of 13 with the RT model and fitting unchanged. 13 was not modified.
- cis:trans is 1:1 per molecule, as in 13.
- Column per isomer = tau_abs(peak) / max(sigma_cis + sigma_trans) over 300 to 700 nm. It is the column inside the best layer.
- The 13 result is reproduced exactly (rms 0.1285).
- Run: `python3 -I 14_layered_rt_osso_T.py <scratchpad>/dl_mascs/refl.npz ../results.json ../results_iron.json osso_xs_T.npz results_layered_osso_T.json`

| Absorber | rms haze | rms upper | rms lower | Best | Column per isomer (cm-2) |
|---|---|---|---|---|---|
| no absorber | | | | | rms 0.187 |
| OSSO, Frandsen 2020 ensemble (= script 13) | 0.154 | 0.129 | 0.152 | upper | 3.3e17 (tau_abs 8.5) |
| OSSO, Frandsen 2016 Lorentzian 0.6 eV | 0.088 | 0.087 | 0.174 | upper | 1.5e17 (tau 1.7) |
| OSSO, this work 0 K | 0.107 | 0.085 | 0.141 | upper | 5.2e16 (tau 0.96) |
| OSSO, this work 230 K | 0.109 | **0.089** | 0.143 | upper | **5.0e16** (tau 0.88) |
| OSSO, this work 300 K | 0.112 | 0.093 | 0.144 | upper | 4.7e16 (tau 0.85) |
| OSSO, this work 230 K, shifted to EOM-CCSD 2020 | 0.156 | 0.147 | 0.159 | upper | 1.5e17 (tau 3.2) |
| FeCl3 in 12.2 M HCl (reference) | 0.080 | 0.064 | 0.152 | upper | 4.6e16 Fe (per Fe) |
| Perez-Hoyos absorber (reference) | 0.081 | 0.085 | 0.168 | haze | arbitrary units |

Reading:

- With the CC3-anchored, physically broadened cross sections, OSSO improves from 0.129 to 0.089 at 230 K. The required column falls about 7-fold, from 3.3e17 to 5e16 per isomer.
- The improvement does not come from temperature. Temperature changes rms by only +0.004 (0 to 230 K) and +0.008 (0 to 300 K), slightly worse because the peak dilutes. Those differences are below the model error of about 0.005 to 0.01.
- It also does not come mainly from width. It comes from where the cis band sits: the same 230 K ensemble anchored to EOM-CCSD (cis 335 nm) gives 0.147.
- So the OSSO fit quality is controlled by the uncertain cis band position (316 versus 333 to 340 nm), which is a 0.2 eV question for the electronic structure, not for temperature.
- The 0.6 eV Lorentzian fits about as well (0.087) as the 230 K ensemble, but needs 3 times the column, because its peak is lower and it spreads absorption into the long red wing.
- FeCl3 (12.2 M HCl) still fits better at 0.064. As noted in section 3, that spectrum is not cloud-representative.
- Column versus chemistry: even the most favourable OSSO case (5e16 per isomer within the upper cloud) is about 250 times the photochemical column of about 2e14 (main NOTES), and Egan et al. 2025 GRL model about 3 orders of magnitude too little OSSO. So the abundance problem remains.

## 3. Ferric iron and chloride under cloud conditions (literature)

### What has been measured

- **Egan, James and Plane 2025**, [ACS Earth Space Chem. 9, 2127, doi 10.1021/acsearthspacechem.5c00132 (PMC full text)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376184/). Data: [Zenodo 10.5281/zenodo.15364165](https://doi.org/10.5281/zenodo.15364165), already used by 05/13.
  - FeCl3 (9e-5 to 5e-4 M) in 77 to 78 wt% H2SO4 with 0.001 to 0.1 M HCl; 200 to 600 nm, 10 mm cells.
  - Fe2(SO4)3 (2.2e-4 M) in 15 to 98 wt% H2SO4 for 118 days.
  - Molar absorptivities: FeCl3 in HCl, and Fe2(SO4)3 in 73 to 80 wt% H2SO4.
  - Sulfato bands: FeSO4+ near 300 nm (about 2200 L/mol/cm); Fe(SO4)2- at 289 nm (about 3000). The sulfate peak grows and blue-shifts as the acid gets stronger.
  - Every measurement was at room temperature. The authors say cloud temperatures would slow sulfate formation.
  - Chloride is lost as HCl (bubbles). Chloride-dominated absorption at 350 to 400 nm decays: first-order k = 5.2e-7 s-1 (batch x) and 7.1e-8 s-1 (batch y) at 298 K, limited by HCl escape. In sample x0C the chloride:sulfate ratio went from 82:18 on day 1 to 40:60 on day 18.
  - The paper says no FeCl3 spectrum in concentrated H2SO4 had been measured before.
- **Jiang et al. 2024**, [Sci. Adv. 10, eadg8826 (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10776003). Data: [Harvard Dataverse doi 10.7910/DVN/LQX7FT](https://doi.org/10.7910/DVN/LQX7FT), file listing checked with the Dataverse API.
  - Copiapite and rhomboclase in 50 to 98 wt% H2SO4 at 298 K.
  - Rhomboclase turns into acid ferric sulfate (AFS) in 79.1 wt% within 14 days, in 83.5 wt% within 2 h, and in 97.4 wt% within 5 min. It is stable in 74.2 wt% for 30 days.
  - Best match to the 365 nm absorber: 1 wt% rhomboclase in 74.2 wt% plus 1.25 wt% AFS in 83.5 wt%.
  - The Dataverse holds raw absorbance files (Ocean Optics, 1 mm path) for 51.3, 74.2, 79.1, 84.1, 90.2 and 98 wt%, with and without suspended solid. A readme and one file were downloaded to the scratchpad (dl_jiang2024_dataverse). These are tabulated and usable as **spectral shapes only**: the solid loading in the beam is not quantified, so they give no absolute cross section. They also include a file, Rhomb_AFS_Venus.dat, with the AFS-rhomboclase boundary (about 72 to 75 wt%) mapped onto the Venus T profile.
  - Room temperature only. Not yet fitted here. This is a natural next candidate for 14.
- **Liu et al. 2006**, Chem. Geol. 231, 326, doi 10.1016/j.chemgeo.2006.02.005. Only the [abstract was opened](https://repository.geologyscience.ru/items/404b964b-b36e-414b-a645-4798559313b4/full).
  - Fe(III) chloro complexes in LiCl up to 15 m, 25 to 90 C.
  - As temperature rises, the fields of FeCl3(aq) and FeCl4- extend to lower chloride.
  - Read in reverse for cloud temperatures (230 to 260 K): the higher-order chloro complexes that give the 12.2 M HCl spectrum its 360 nm strength should be **less** stable than at room temperature. This is an extrapolation outside their range.
- **Uchikoshi et al. 2022**, [ISIJ Int. 62, 912](https://www.jstage.jst.go.jp/article/isijinternational/62/5/62_ISIJINT-2021-323/_article). Five aqua and chloro species fitted from UV-vis in HCl. The thermodynamic parameters are not in the abstract, and the temperature range is not stated.
- **Krasnopolsky 2017** (Icarus 286, 134, "On the iron chloride aerosol in the clouds of Venus") is known only from a search snippet. The abstract page returned HTTP 405, so it is not cited for specifics.

**Not found:** any measured UV-vis spectrum of Fe(III), with or without chloride, in 85 to 98 wt% H2SO4 below room temperature. Nor any measured temperature dependence of Fe(III) sulfato or chloro spectra in sulfuric acid. That gap is what LAB_PROTOCOL.md Part A addresses.

### HCl solubility in 75 to 90 wt% H2SO4 (04_hcl_solubility.py, hcl_solubility.json)

Data: measured solubilities at p(HCl) = 1 atm, from the [E-AIM Model I data page for H+ - SO4 2- - Cl-](https://www.aim.env.uea.ac.uk/aim/accent/h-so4-cl.htm). The original sources are Cupr 1928 and Coppadoro 1909.

| H2SO4 | T | Dissolved HCl at 1 atm | H (M/atm) |
|---|---|---|---|
| 75.8 wt% | 273 K | 1.70 mol/kg water | 0.69 |
| 83.2 wt% | 273 K | 0.43 mol/kg water | 0.13 |
| 77.6 wt% | 290 K | 0.14 mol/kg water | 0.05 |
| 89.1 wt% | 290 K | 0.17 mol/kg water | 0.03 |
| 79 to 84 wt% | 313 K | 0.05 to 0.22 mol/kg water | 0.01 to 0.08 |

The two sources disagree by about a factor of 3 to 4 at 313 K. There are no data above 89 wt% and none below 273 K at these strengths.

Extrapolation:

- Van't Hoff from 0 to 40 C at about 83 wt% gives -dH/R of about 2000 K. That gives H of about 0.5 M/atm at 230 K and 0.18 at 260 K, at 83 wt%.
- With HCl at 0.4 ppm (cloud-top level, as used by Rimmer et al. 2021), p(HCl) at 60 to 70 km is about 1e-8 to 1e-7 atm.
- Dissolved HCl at equilibrium is therefore **about 1e-9 to 5e-8 M**.

Context:

- [Williams and Golden 1993, GRL 20, doi 10.1029/93GL02607](https://www.osti.gov/biblio/5416585) (abstract only: 50 to 60 wt%, 220 to 230 K, Knudsen cell) conclude that very little HCl dissolves in sulfate aerosol.
- [Rimmer et al. 2021 (arXiv 2101.08582)](https://arxiv.org/pdf/2101.08582) take H* of about 1e5 M/bar for 50 wt% and also conclude that pure sulfuric acid droplets hold very little HCl. Their capacity is about 1.6e-5 of the gas-phase HCl.
- A 2023 Planetary and Space Science paper turned up in search with H spanning 2.5e-6 to 60 M/atm across 47 to 70 km. The page did not load, so it is not used.

Implication:

- An absorbing Fe level of about 1 wt% FeCl3-equivalent is about 0.1 M Fe. At equilibrium Cl:Fe is then below about 1e-5 to 1e-6.
- So Fe(III) chloro complexes **cannot be an equilibrium species in 75 to 98 wt% droplets**. They can only persist kinetically, where FeCl3 is delivered faster than HCl escapes:
  - Egan's bulk-cuvette lifetimes are about 20 to 160 days.
  - Escape from micron droplets is diffusion-limited and should be much faster. This was not quantified here.
- The cloud-relevant iron spectrum is therefore most likely a sulfato or bisulfato Fe(III) spectrum, plus AFS or rhomboclase solids (Jiang 2024).
  - Those absorb mainly below 320 nm in the dissolved form (Egan 2025 sulfate fits as zero in 05).
- This weakens the FeCl3 (12.2 M HCl) fit of 0.064 as evidence. That spectrum is dominated by FeCl4-, which needs about 10 M chloride.

## 4. Lab protocol

LAB_PROTOCOL.md has two parts:

- **(A)** Fe(III) in 75, 85 and 96 wt% H2SO4.
  - Chloride is set by HCl partial pressure (0 to 1 atm), not by salts.
  - Temperatures 295, 260 and 230 K in an LN2 optical cryostat.
  - Fe "band" and "tail" concentrations with 1, 10 and 50 to 100 mm cells, chosen for absorbance 0.1 to 1.
  - Ion chromatography for chloride, ICP-OES and ferrozine for iron.
  - Raman and XAS speciation, SVD and mass-action analysis.
  - Time series to 30 days.
- **(B)** Gas-phase OSSO from SO (193 nm SO2 photolysis, ethylene episulfoxide pyrolysis, or discharge), in a jacketed multipass cell at 200 to 260 K.
  - Time-resolved broadband absorption, global fitting, and sulfur mass-balance calibration.
  - SOCl2 is avoided because Cl destroys OSSO.

Both parts include calibration, safety notes, and the exact file layout that 14_layered_rt_osso_T.py can read.

## Caveats

- **Level of theory.**
  - TDDFT (TDA, CAM-B3LYP) with a double-zeta basis, not EOM-CCSD.
  - Single-reference treatment of a molecule with some multireference character.
  - The absolute position comes entirely from the CC3 anchor, and the strength from the CC3 f. The ensemble provides only shape, width and temperature dependence.
- **The cis band position is the dominant uncertainty.** It moves the RT misfit from 0.089 to 0.147.
- **Harmonic Wigner sampling.**
  - Harmonic sampling is crude for the low cis torsion.
  - It ignores cis-trans isomerization and the trig-S2O2 isomer.
  - Hot-band population is included only through the coth widths, which is exact for a harmonic oscillator.
- **Sampling.**
  - 140 geometries per isomer, against 2000 in Frandsen 2020, so small spectral bumps are noise.
  - The temperature differences use paired sampling and have the stated paired bootstrap errors.
- **Pressure.** No collisional or rotational broadening is included. Both are negligible next to the 0.5 eV vibronic width.
- **RT model.** All limits of 13 apply: two-stream, disc-mean geometry, fixed cloud tau. Rms differences below about 0.005 to 0.01 are not meaningful.
- **HCl solubility.** The numbers come from 1909 and 1928 bulk measurements at 1 atm, extrapolated by Henry's law and van't Hoff to trace pressure and 230 K. Treat them as order-of-magnitude values. There are no data at 96 to 98 wt%.

## Files

| File | Contents |
|---|---|
| 01_osso_opt_freq.py, 01_opt.log, osso_modes.json | geometries, frequencies, normal modes |
| 02_osso_ensemble_td.py, ens_cis.jsonl, ens_trans.jsonl, ens_*_meta.json | ensemble excitations (raw) |
| 03_osso_spectra.py, 03_spectra.log | spectra script and log |
| osso_xs_T.csv, osso_xs_T.npz, osso_xs_T_summary.json | cross sections and metrics |
| 04_hcl_solubility.py, hcl_solubility.json | HCl solubility analysis |
| 05_figure.py, osso_xs_T.png | figure |
| 14_layered_rt_osso_T.py, results_layered_osso_T.json, 14_layered.log | RT refit |
| LAB_PROTOCOL.md | lab protocol |

Software: PySCF 2.15.1 and geomeTRIC 1.1.1, installed in the user site with pip.
