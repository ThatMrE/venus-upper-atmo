# Lab protocol: UV absorbers under Venus cloud conditions

Written 15 Dec 2026 for a collaborating laboratory. Two parts:

- Part A: Fe(III) speciation and UV-visible absorption (200 to 700 nm) in 75, 85 and 96 wt% H2SO4, with chloride from 0 to saturation, at 230, 260 and 295 K.
- Part B: gas-phase UV cross sections of OSSO (S2O2, cis and trans) at 200 to 260 K.

Section A9 and section B8 list the exact outputs that our layered radiative-transfer fit needs. The fit is `cloud_conditions/14_layered_rt_osso_T.py`.

Why these measurements:

- Every published ferric chloride spectrum used for Venus so far was measured at room temperature, and most were measured in HCl or with chloride far above what a cloud droplet can hold.
- HCl is only sparingly soluble in 75 to 90 wt% H2SO4. At 1 atm of HCl it dissolves to about 0.05 to 0.4 mol per kg of water (see NOTES.md, section 3). At the cloud-top HCl partial pressure (about 1e-8 to 1e-7 atm) this implies dissolved HCl of about 1e-9 to 5e-8 M.
- So the key unknowns are:
  - whether chloro complexes exist at realistic chloride;
  - what the sulfato and bisulfato Fe(III) spectrum looks like in 85 to 96 wt% acid at cloud temperatures.
- No gas-phase OSSO spectrum exists at any temperature. Only 15 K matrix spectra exist, with relative absorbance only.

---

## Part A. Fe(III) in concentrated sulfuric acid with chloride

### A1. Matrix of conditions

| Factor | Levels |
|---|---|
| H2SO4 | 75.0, 85.0 and 96.0 wt%, each verified to +/- 0.2 wt% by density (oscillating U-tube) and acid-base titration |
| Temperature | 295, 260 and 230 K, measured in the liquid to +/- 0.5 K |
| Chloride | 6 levels set by the HCl partial pressure above the sample: 0, 1e-4, 1e-3, 1e-2, 0.1 and 1 atm (1 atm is saturation) |
| Fe(III) | 2 concentrations per condition: "band" and "tail" (section A4) |
| Time | 1 h, 1 d, 7 d and 30 d after preparation; samples stay sealed between readings |

Chloride levels:

- The lowest non-zero levels bracket what cloud droplets could hold.
- The higher levels let you assign the spectra of the chloro species, which a speciation model needs.
- Also include one series where the chloride comes from dissolving anhydrous FeCl3 in a closed cell, with no added HCl. This repeats the Egan et al. 2025 approach at the new temperatures.

Freezing and supercooling:

- 85 wt% H2SO4 lies near the composition of the monohydrate H2SO4.H2O, which melts near 8 C. At 260 and 230 K, bulk 85 wt% samples are therefore supercooled.
- Check the freezing curve for all three compositions before starting (DSC on 10 mg aliquots).
- Cool slowly, at 1 K/min or less, in clean cells.
- Log any crystallization. You will see it as a step in baseline absorbance at 700 nm, or as visible opacity.
- Discard frozen samples. Do not re-melt and reuse them. Venus droplets are supercooled liquid, so only liquid spectra are wanted.

### A2. Reagents

- H2SO4: 96 to 98 wt%, trace-metal grade, Fe below 0.2 ppm. Dilute by weight with ultrapure water (18.2 MOhm cm), adding acid to water in an ice bath.
- Fe(III), chloride-free stock:
  - Use Fe2(SO4)3.xH2O (99.99%, trace metal basis). Standardize the Fe content by ICP-OES.
  - Alternatively dissolve high-purity Fe2O3 in hot 96 wt% H2SO4. Then dilute with acid of the target strength.
  - Do not use Fe(ClO4)3. Perchlorate in hot concentrated H2SO4 is a serious explosion hazard.
- Fe(III), chloride series: anhydrous FeCl3 (99.99%), handled in a dry glovebox.
- HCl gas:
  - Use a certified cylinder of 1.00% HCl in N2 and a cylinder of anhydrous HCl, with mass-flow controllers.
  - Set the HCl partial pressure by dilution with dry N2. Material: PTFE or 316SS; no brass.
- Check reagents:
  - Holmium oxide wavelength standard.
  - NIST SRM 935a (K2Cr2O7) for photometric accuracy.
  - 12 g/L KCl solution for stray light at 200 nm.
  - Acid blanks of each strength, prepared in the same way as the samples.

### A3. Setting the chloride level

You cannot add chloride as NaCl or LiCl. In concentrated H2SO4 the salt simply releases HCl gas, and it adds cations. Equilibrate with gas instead:

1. Put 20 mL of the Fe-containing acid in a jacketed glass bubbler. Hold it at the measurement temperature.
2. Sparge with the HCl/N2 mixture at 50 mL/min until the dissolved chloride is constant. Equilibration usually takes 2 to 6 h at 295 K and longer at 230 K, so check by sampling.
3. Fill the optical cell (section A5) from the bubbler with a gas-tight syringe, leaving no headspace. Seal it.
4. Measure the dissolved chloride in every sample. Dilute a weighed 0.2 g aliquot 1:200 into ice-cold ultrapure water and analyse by ion chromatography (Cl-) against matrix-matched standards that contain the same diluted sulfate.
   - Expected values at 1 atm HCl: about 0.05 to 1.7 mol per kg water, which is about 0.01 to 0.7 M.
   - At 1e-4 atm, expect 1e-5 M or less, which is near the IC detection limit. In that case report the value as "below X".
5. Measure Fe in the same aliquot by ICP-OES. Measure Fe(II) by ferrozine after dilution. Report Fe(II)/Fe(total), because chloride and light can reduce Fe(III).

Record the HCl partial pressure, the dissolved chloride and the temperature of equilibration for every sample.

### A4. Fe concentrations and path lengths for absorbance 0.1 to 1

Approximate molar absorptivities (L/mol/cm):

- Sulfato Fe(III), 280 to 300 nm: about 2000 to 3000 (FeSO4+ near 300 nm, about 2200; Fe(SO4)2- near 289 nm, about 3000; Egan et al. 2025).
- Chloro Fe(III), 330 to 370 nm: about 1000 to 5000.
- Visible tail, 450 to 700 nm: about 1 to 100.

Use A = eps c l and pick:

| Purpose | Fe(III) | Path | Covers |
|---|---|---|---|
| Band, 200 to 420 nm | 2e-5 to 2e-4 M | 10 mm | eps 500 to 5000 |
| Band, high-Fe check | 2e-4 to 1e-3 M | 1 mm | same range, tests for dimers and oligomers (Beer's law) |
| Tail, 400 to 700 nm | 1e-3 to 5e-3 M | 50 mm or 100 mm | eps 0.2 to 20 |

Notes:

- Fe2(SO4)3 is not very soluble at 85 and 96 wt%. Rhomboclase turns into acid ferric sulfate within minutes at 97 wt% (Jiang et al. 2024).
- Before running the tail series, check that 5e-3 M stays clear for 30 days at each temperature. Measure the scattering baseline at 700 nm and inspect under a microscope. If it does not stay clear, use the highest Fe that does, and report it.
- Measure at least 3 Fe concentrations in each band series to verify Beer's law.

### A5. Cells and temperature control

Cells:

- Use synthetic fused-silica cells (Suprasil) with PTFE stoppers or a fused-on PTFE valve. The 1, 10 and 50 mm cells must be gas-tight.
- Leave no headspace. This keeps HCl from escaping into a gas volume, which is the loss route Egan et al. 2025 identified.

Temperature control:

- Use a liquid-nitrogen optical cryostat with a sample-cell holder and quartz or fused-silica windows (Oxford Optistat DN class or a Specac variable-temperature cell). Peltier holders do not reach 230 K reliably.
- Purge the space between windows with dry N2 to stop frost forming.
- Place a calibrated Pt100 in a dummy cell filled with the same acid, in the same holder. Do not rely on the cryostat sensor.
- Equilibrate 20 min after the reading is stable to +/- 0.2 K.

Cold acid:

- Cold 96 wt% acid is viscous. Fill the cells at 295 K, then cool them.
- Correct the concentrations for the thermal change in density, using density from tabulated H2SO4/water data, so that eps is per litre at the measurement temperature.

### A6. Spectral measurement

- Use a double-beam UV-vis-NIR spectrophotometer (Cary 5000 or Lambda 1050 class). Settings: 200 to 700 nm, 1 nm step, 1 nm bandwidth, 0.5 s integration. Average 3 scans.
- Use as reference an Fe-free acid of the same strength, equilibrated at the same HCl partial pressure and held at the same temperature in a matched cell. Concentrated H2SO4 absorbs below about 210 nm, so report data below 210 nm only where reference absorbance is below 1.5.
- Before each session:
  - Wavelength: holmium oxide, +/- 0.2 nm.
  - Photometric scale: SRM 935a at 235, 257, 313 and 350 nm, at 295 K.
  - Stray light: KCl at 200 nm, transmittance below 1%.
- At every condition, record a cell-in-cell-out baseline at the measurement temperature. Window condensation and strain show up here.
- Timing:
  - Record each sample at 1 h, 1 d, 7 d and 30 d.
  - Keep the samples dark between readings, because Fe(III) chloro complexes photoreduce.
  - Shutter the beam between scans.

### A7. Speciation measurements (complementary)

- Raman (532 or 785 nm), same samples, at 295 K and at 230 K if a cold stage is available:
  - HSO4- / SO4 2- band ratio (1050 / 980 cm-1).
  - Fe-Cl stretch of FeCl4- near 330 cm-1.
  - Signs of solid acid ferric sulfate or rhomboclase.
- If you have beamtime, take Fe K-edge XANES/EXAFS on the 295 and 230 K extremes. This gives the Fe-Cl versus Fe-O coordination directly (compare Liu et al. 2006).
- Data analysis:
  1. Assemble, for each acid strength, the matrix A(lambda, sample) over the chloride levels and temperatures.
  2. Use singular value decomposition to find the number of absorbing species.
  3. Fit a mass-action model (FeSO4+ / Fe(HSO4)n, FeCl2+, FeCl2+, FeCl3, FeCl4-) with species molar spectra shared across temperature and constants K_i(T) = K_i(298) exp(-dH_i/R (1/T - 1/298)).
  4. Report the K_i, dH_i and species spectra, with covariance.

### A8. Safety (Part A)

- Concentrated H2SO4:
  - Use face shield, acid-resistant gloves (butyl or Viton), apron, and work in a fume hood.
  - Always add acid to water, in an ice bath.
  - Cold acid feels less hot but still burns.
- HCl gas:
  - Toxic and corrosive. Use a gas cabinet or a hood with an HCl detector, and a scrubber on the exhaust (NaOH bubbler).
  - Leak-test fittings with N2 first.
  - Never let HCl gas reach the cryostat vacuum space.
- Liquid nitrogen: cryogenic gloves, face shield, and an O2 monitor in the room.
- Anhydrous FeCl3 is hygroscopic and corrosive, and releases HCl with moisture. Handle it in a glovebox.
- Waste: collect acid and iron waste separately. Neutralize slowly on ice.

### A9. Outputs needed by the layered RT fit (Part A)

For each condition (acid wt%, T, p(HCl), time), deliver one CSV with:

- A header that lists: acid wt% (titrated), T_K, Fe_total_M, FeII_fraction, Cl_dissolved_M (with detection limit if below), pHCl_atm, path_cm, days since preparation, and the 700 nm scattering baseline.
- Columns `wavelength_nm` (200 to 700 at 1 nm), `eps_L_per_mol_cm` (per Fe, baseline-corrected, Fe-free reference subtracted), and `eps_err` (1 sigma, from replicate concentrations and the photometric uncertainty).
- These convert to the cross section the fit uses: sigma (cm2 per Fe) = eps x ln(10) x 1000 / N_A. This is the conversion in `05_fit_iron.py`.
- The RT fit uses 300 to 700 nm on the MESSENGER VIRS grid. It is essential that each condition covers 290 to 700 nm. Below 290 nm is useful for the SPICAV comparison.

In addition, deliver:

1. The species molar spectra and K_i(T), dH_i from section A7, so we can compute the spectrum at any droplet composition, including the cloud-relevant 1e-9 to 1e-7 M chloride.
2. Raman spectra and phase observations (solids, freezing) per sample.
3. Time series: eps(lambda) at 1 h, 1 d, 7 d and 30 d. We need these to judge whether chloro species persist in droplets.

---

## Part B. Gas-phase OSSO cross sections at 200 to 260 K

### B1. Approach

1. Make SO in a cold flow cell.
2. Let it recombine to (SO)2: SO + SO + M -> OSSO + M.
3. Record time-resolved broadband UV absorption from 200 to 500 nm.
4. Separate the spectra of SO, SO2 and OSSO by global fitting, and put OSSO on an absolute scale by sulfur mass balance against the known SO and SO2 cross sections.

Run at least at 200, 230 and 260 K, and at 295 K to connect with any room-temperature work.

### B2. SO sources (choose one, preferably two to cross-check)

- **193 nm photolysis of SO2** (ArF excimer, 5 to 50 mJ/cm2): SO2 + hv -> SO + O.
  - O atoms react with SO and OSSO. Add excess CO2 or N2O-free buffer, and model O loss, or scavenge O with a small amount of C2H4 or CF3I-free quencher.
  - Check that the scavenger products do not absorb at 300 to 450 nm.
- **Pyrolysis of ethylene episulfoxide** (thiirane 1-oxide), at about 100 C upstream of the cell. It releases SO with no O or Cl.
  - The precursor has to be synthesized and is thermally unstable. Store it below -20 C.
- **Not recommended:** SOCl2 photolysis. It makes Cl atoms, and Cl reacts rapidly with OSSO (Egan et al. 2025 GRL).
- **Microwave discharge in SO2/Ar**, upstream of the cell. A continuous source suited to steady-state, high-signal work. It gives less clean kinetics.

### B3. Cell, optics and temperature

- Cell:
  - Jacketed fused-silica or stainless-steel flow cell with a White-type multipass mirror set, 10 to 20 m total path.
  - Alternatively, use broadband cavity-enhanced absorption with mirrors at 300 to 450 nm. This needs calibration with a known absorber, for example NO2 or SO2.
- Coolant: ethanol or a silicone fluid from a recirculating chiller, -75 C capable, through the jacket.
- Gas: pre-cool the gas in a coiled inlet inside the jacket.
- Temperature measurement: thermocouples at 3 points along the cell. Gradient below 1 K.
- Windows: purge with dry N2 to prevent frost and photolysis products depositing on them.
- Light source: laser-driven Xe lamp or deuterium + halogen.
- Detector: CCD or EMCCD spectrograph, 200 to 500 nm, 0.5 nm resolution, 1 ms to 10 ms time resolution after the photolysis pulse. Or step-scan with a PMT.

### B4. Concentrations for absorbance 0.1 to 1

OSSO:

- Predicted peak cross section about 1e-17 to 4e-17 cm2: the CC3 values with 0.3 to 0.6 eV widths, and this work's ensembles.
- With L = 1000 to 2000 cm, absorbance 0.1 to 1 (base e) needs [OSSO] of about 2e12 to 1e14 cm-3.

SO:

- Start with [SO]0 at 5e14 to 3e15 cm-3, in 20 to 200 Torr of N2 or Ar, so that a percent-level conversion to OSSO gives that range.
- Measure [SO] itself on the B-X bands (190 to 240 nm), with the cross sections taken at the cell temperature.

SO2:

- SO2 for photolysis: 1e16 to 5e16 cm-3. At 200 K check its vapour pressure, which is far from limiting at these densities.
- Measure SO2 directly at 280 to 320 nm. Use temperature-dependent cross sections, for example the 198 K data of Blackie et al. 2011 that we already use.

### B5. Measurement sequence

1. Record a background with buffer only.
2. Record the precursor only, to get the SO2 or precursor absorbance.
3. Record a photolysis (or discharge) sequence: 50 to 500 shots averaged, with the time axis from -1 ms to 1 s.
4. Vary [SO]0 by a factor of 4 at fixed T and pressure. OSSO formation should scale as [SO]0^2, and its absorbance at 320 to 400 nm should grow with the second-order kinetics of SO loss.
5. Vary pressure (20, 50, 100, 200 Torr) to confirm termolecular formation.
6. Repeat at 260, 230 and 200 K, and at 295 K.
7. Cis and trans:
   - Photochemical models predict a cis-rich mixture: Krasnopolsky 2018 gives 82:18 cis:trans, and Pinto et al. 2021 give 64:16:20 including trig-S2O2 (both as summarized by Egan et al. 2025 GRL).
   - Look for two spectral components that differ in growth or decay. Isomerization or photolysis at a second wavelength (for example 405 nm LED illumination), applied selectively, can change the cis:trans ratio.

### B6. Analysis and absolute calibration

- Model the absorbance as A(lambda, t) = L x sum_i sigma_i(lambda) c_i(t). Here i covers SO, SO2, the precursor and up to two OSSO components.
- Hold the known spectra (SO, SO2, precursor) fixed at the cell temperature.
- Obtain the OSSO spectral shapes from SVD of the residual.
- Fix the absolute scale by sulfur mass balance: d[OSSO] = -(1/2) (d[SO] - d[SO]_other), where d[SO]_other is the loss to wall, SO2 and S2O. Constrain it by a kinetic model fitted to all [SO]0 and pressures together.
- Give the uncertainty, including the SO cross-section uncertainty.
- Cross-check against the measured 15 K matrix relative spectrum (Wu et al. 2018).
- Cross-check against the computed ensembles in `cloud_conditions/osso_xs_T.csv`. Compare band centre, width and the 400 to 450 nm wing.

### B7. Safety (Part B)

- SO2: toxic. Use a gas cabinet, an SO2 monitor in the room, and an exhaust scrubber.
- Excimer laser at 193 nm: class 4 UV laser. Use interlocks, enclosed beam paths, UV-rated eyewear, and an ozone exhaust.
- Microwave discharge: RF shielding and leak checks.
- Ethylene episulfoxide: thermally unstable and of unknown toxicity. Use small quantities, a blast shield for pyrolysis, and store cold.
- Cryogenic chiller fluids and frost: gloves, and keep windows purged.
- Pressurized cylinders: secure them and use proper regulators.

### B8. Outputs needed by the layered RT fit (Part B)

For each temperature, deliver:

1. A CSV with `wavelength_nm` (250 to 600 at 1 nm), `sigma_cm2` (absolute, per OSSO molecule) and `sigma_err`, for each separable isomer. If the isomers cannot be separated, give the total with the estimated cis:trans ratio and its uncertainty.
2. Instrument resolution (FWHM), and the temperature, pressure and buffer gas.
3. The kinetic parameters that set the absolute scale, with covariance.

The 14_layered_rt_osso_T.py script reads an npz with keys `wl_nm`, `cis_<T>K` and `trans_<T>K`, the same layout that 03_osso_spectra.py writes. A measured spectrum in that layout can be dropped in without changing the code.
