# Pre-registration: formaldehyde and other small molecules in public millimetre spectra of Venus

Written and committed before running the search. The spectra were already downloaded and used for earlier tests
(phosphine, glycine, OSSO), but I have not looked at the line positions of the species below.

## Question

Do the public millimetre spectra of Venus show absorption lines of formaldehyde (H2CO), or of other small molecules
that acid-driven organic chemistry or the phosphine and life debate could produce?

## Data

| Set | Data | Coverage (Venus frame) | Notes |
|---|---|---|---|
| J22 | JCMT Feb 2022 (D3 of the phosphine test) | about 265.95 to 267.6 GHz | continuum kept |
| J23 | JCMT May to Sep 2023 (D4) | same | cleanest, Venus range rate sweeps about 26 km/s |
| J25 | JCMT Apr 2025 (D5) | same | continuum kept |
| A12 | ALMA 2019 12 m archive cubes (2 windows) | 266.10 to 266.22, 266.89 to 267.00 GHz | archive cube shows only about 15% of a disc-wide line |
| ACA | ALMA 2019 ACA cubes of 2018.1.00879.S (11 windows) | 245.2 to 262.0 GHz, gaps | continuum-weighted template spectrum, response about 0.14 |

JCMT: the same files, quality cut and Doppler correction (VELOSYSA, Venus range rate) as the phosphine test.
Each observation is divided by its own continuum level, resampled to the Venus rest frame, and stacked with
weights 1/rms^2. D1 and D2 (2017, 2020) are not used: they cover 236 MHz and their continuum was removed.

## Species

- Formaldehyde family: H2CO, CH3OH, HCOOH, CH3CHO, CH2CO
- Other organics and nitrogen or sulfur organics: HCN, HNC, CH3CN, NH2CHO, CH2NH, CH3NH2, HNCO, H2CS, CS, C2H5OH, CH3OCH3, CH3COCH3, CH3OCHO, CH3CCH
- Other volatiles of interest: H2S, NH3, NO, N2O, HO2, H2O2, ClO, HNO3, NaCl, KCl
- Positive controls (known Venus absorbers): SO2, HDO, SO, OCS

Line lists: JPL catalogue. A species is tested in a set only if it has at least one line in that set with strength
within 2 dex of its strongest line in the set.

## Statistic

Multi-line matched filter, the same as the OSSO search (alma_glycine/04_osso_stack.py):

1. For each catalogued line i, take a window of +-40 km/s around it. Fit a cubic in velocity to the window with
   +-max(5 km/s, FWHM) masked around every line of the species and around every control line with log I300 > -4.5.
2. Model depth of line i is Neff x sigma_i, with sigma_i the peak cross-section at T = 200 K for a Gaussian of the
   given FWHM. Fit Neff by weighted least squares over all lines, using the box mean of the residual within +-FWHM/2.
3. Two widths: FWHM 2 and 5 km/s.
4. Null: the same statistic with every line shifted by u, for u from -100 to +100 km/s in 1 km/s steps, |u| >= 15,
   skipping shifts that put any box within 10 km/s of a control line. z = estimate / sd(null).
   Empirical one-sided p = (1 + number of null z >= z0) / (1 + number of shifts).
5. Injection: add the model at random shifts (|u| 20 to 90 km/s) at 3 and 5 times the null sd, recover with the same
   fit, report the share recovered at z >= 3.

## Decision rule

- Absorption sign only (one-sided).
- About 30 species x 5 sets x 2 widths is about 300 tests. A detection needs z >= 4 (Gaussian p about 3e-5, about
  0.01 after the 300-test correction), the empirical p at its floor, and the same sign (z >= 2) in any other set
  that covers the species. Without a second set, a z >= 4 result is reported as a candidate, not a detection.
- 3 <= z < 4 is reported as a weak feature, not a detection.
- A set counts as sensitive only if its positive controls (SO2 or HDO where in band) reach z >= 4. Otherwise its
  results are reported but not used for limits.
- Limits: 3 x null sd in Neff, converted to column with the contrast factor (1 - Tex/Tb) for Tex 200 K and
  Tb 250 and 300 K.

Changes after this commit will be listed in NOTES.md with the reason.

## Amendment 1 (committed before extracting the new spectra)

Reason: the first run showed that the sets above contain no useful formaldehyde line. JCMT and the ALMA 12 m windows
hold no H2CO line at all, and the ACA windows hold only one weak line (258.296 GHz, log I300 -5.43, 3.4 dex below
the strongest H2CO line near 281.5 GHz). So formaldehyde was not tested. The ALMA archive has public Venus data that
cover stronger H2CO lines:

| Set | Data | H2CO line | Control in the same window |
|---|---|---|---|
| TP21 | 2021.2.00096.S, total power, member uid://A001/X15a9/X68b | 225.698 GHz (log I300 -2.33), 0.65 km/s channels | HDO 225.897 GHz |
| ACA21 | 2021.2.00096.S, 7 m, member uid://A001/X15a9/X689 | same | same |
| TP16 | 2016.1.01489.T, total power, member uid://A001/X898/Xda | 218.476 and 218.760 GHz (log I300 -3.09), 1.55 km/s | C18O 219.560 GHz if present, SO2 |

The same statistic, species list, widths and decision rule apply. The total-power sets see the whole disc, so no
interferometer filtering applies. For the 7 m set the continuum-weighted template spectrum is used, as for ACA.
Positive control rule: HDO (TP21, ACA21) or SO2 (TP16) must reach z >= 4, otherwise the set is reported but not used
for limits. If an archive product cube is missing or unusable, the set is dropped and the reason recorded in NOTES.md.

## Amendment 2: gas-phase infrared search in SOIR (committed before the line lists were downloaded or fitted)

Reason: the millimetre data cannot test formaldehyde (see NOTES.md). Venus Express SOIR solar occultations resolve
single rotational lines near 3.5 um, where H2CO (nu1 2782 and nu5 2843 cm-1) and CH4 (nu3 3019 cm-1) have strong
bands. HCl lines (2800 to 2990 cm-1) are a known SOIR detection and serve as the positive control.

Data: the SOIR level 3 order files already on disk from the aerosol C-H test (orders 107 to 194), transmittance
spectra at tangent altitudes 70 to 100 km, mean transmittance 0.05 to 0.97, bin 1 unless absent.

Species (HITRAN, those with lines in 2600 to 3200 cm-1): H2CO, CH4, C2H6, C2H4, CH3Cl, C2H2, HCN, H2S, OCS, NH3, PH3.
Controls: HCl (positive control), CO2 and H2O/HDO (masked and used for the wavenumber shift only).
HITRAN has no CH3OH or HCOOH lines in this range, so they are not tested here.

Statistic, per order file:
1. y = -ln T per spectrum. Continuum: quadratic in pixel (pixels 30 to 289), iterative 2.5 sigma clipping of
   points above the fit (absorption lines). Residual r and its sd s.
2. Model: tau(p) = x * N_air(z) * sum over orders m = n-4..n+4 of W_m(p) * sum_i S_i(200 K) * G(m g(p) - nu_i - d),
   with W the AOTF weights of the aerosol test, G a Gaussian of FWHM 0.18 cm-1 (area 1), N_air(z) the slant air column
   (1.8e17 cm^-3 at 80 km, scale height 4.2 km, path sqrt(2 pi R H)), and x the volume mixing ratio. The model gets
   the same quadratic continuum removal as the data.
3. Shift d per file: the value in [-0.4, 0.4] cm-1 (step 0.01) that maximises the fit of the CO2 + H2O + HCl template
   to the mean residual over the file's spectra. If that fit has z < 5, d = 0.
4. x by weighted least squares over all pixels of all spectra of all files (weights 1/s^2), pixels within 0.2 cm-1 of a
   control line deeper than 1% excluded.
5. Null: the same fit with the species template shifted by D in [-6, 6] cm-1, |D| >= 0.8, step 0.1. z = x / sd(null),
   empirical one-sided p as before. Injection at 3 and 5 null sd at random D, recovered at z >= 3.

Decision rule: as for the millimetre search. HCl must reach z >= 4 for the test to count as sensitive.
Limits: 3 x sd(null) in x, as a mixing ratio near 70 to 100 km (order of magnitude, because N_air is a simple model).

## Amendment 3 (committed before any red-oil fit and before the raw total-power data were calibrated)

### 3A. Red oil in the MESSENGER ultraviolet spectrum

Reason: acid-catalysed formaldehyde chemistry would leave its products in the cloud droplets as "red oil", a mixture
of conjugated compounds whose absorption broadens and spreads to longer wavelengths as it ages. Gas-phase searches
above 70 km cannot see it. The test asks whether the measured spectra of such mixtures fit the Venus ultraviolet
absorber.

Lab spectra: Spacek, Lee, Rimmer and Petkowski, arXiv 2505.00880 (CC BY 4.0). No numeric data are published, so the
curves are digitized from the figure images (venus_uv_osso/red_oil/01_digitize.py, with an overlay check image):
- Fig. 4: formaldehyde after 60 min at 120 C in 85% w/w H2SO4 (310 to 694 nm).
- Fig. 5: glucose products in 85% H2SO4 at 60 C, initial, 1 h and 5 h, an ageing series (used from 300 nm).
Only the shapes are used. The amount is a free parameter.

Fits, on the same MESSENGER VIRS spectra as before:
1. Layered radiative transfer (13_layered_rt.py model): each candidate in the haze, the upper cloud or the lower cloud.
2. Beer-Lambert fit to PC1, the contrast spectrum (05_fit_iron.py model).
3. Two components: FeCl3 in 12.2 M HCl plus each red-oil shape, layered model, upper cloud.
All fits use 310 to 690 nm, the range where every candidate has data. No absorber, FeCl3 (12.2 M) and the
Perez-Hoyos absorber are refitted on that range so that the comparison is like for like.

Decision rule. Earlier work put model error at about 0.005 in rms. With the best placement for each candidate:
- Favoured: rms below the FeCl3 rms by more than 0.005.
- Comparable: within 0.005.
- Disfavoured: worse than FeCl3 by more than 0.005.
In the two-component fit, red oil counts as a contributor only if adding it lowers the FeCl3-only rms by more than
0.005 with a non-zero red-oil amount. The glucose initial, 1 h and 5 h shapes are reported in order of age, to see
whether ageing moves the fit towards or away from Venus. That ordering is descriptive, not a test.

### 3B. Raw total-power data of 2021.2.00096.S, without baseline subtraction

Reason: the TP21 archive cubes failed the positive control (HDO z = +2.1), apparently because the pipeline baseline
fit removed the broad Venus lines.

Data: ASDM uid://A002/Xf8816f/X749f (2.1 GB) and the observatory calibration tables from the member's auxiliary
products. Processing in CASA 6.7:
- importasdm (autocorrelations).
- applycal with the stored Tsys, sky (position switch) and Jy/K tables, as in the archive calapply.txt.
- sdatmcor with the pipeline's parameters.
- No sdbaseline.
- tsdimaging for spws 17, 19, 21 and 23, all four antennas, on the pipeline's grid, in the source (Venus) frame.

Spectrum: mean of the 3 x 3 pixels at the ephemeris centre, y = S / median(S) - 1 for each spw (line to continuum,
as for JCMT). Search: 02_search.py unchanged (species, widths, null, injections, decision rule). The positive
control is HDO 225.897 GHz, which must reach z >= 4. Formaldehyde 225.698 GHz is the main target. If the control
fails, the set is reported as insensitive and no limits are given.

## Amendment 4 (2026-12-16): iron delivery budget and Jiang 2024 iron sulfate spectra

Written and committed before any fit or Monte Carlo below was run. The only data looked at so far are the Jiang
2024 raw absorbance files (plotted once, to read the readme mapping and see which spectra carry a UV band).

### 4A. Can volcanoes or meteoroids supply the iron the UV fit needs?

Required iron. The FeCl3 layered fit needs a slant column of about 4.6e16 Fe/cm2, or about 1.5e16 vertical
(airmass 3). Jiang et al. 2024 propose 1 wt% rhomboclase in the cloud acid; with 5 mg/m3 of liquid over 10 km
that is about 9e16 Fe/cm2. The required vertical column N_req is drawn log-uniform from 1e16 to 1e17 Fe/cm2.
Iron leaves the cloud with the sedimenting droplets. The residence time tau is drawn log-uniform from 30 days to
3 years. Steady column N = F tau, where F is the delivery flux to the cloud deck.

Meteoric source. Carrillo-Sanchez et al. 2020 (Icarus 335, 113395): 31 +/- 15.5 t/day of cosmic dust at Venus,
41% ablated at 95 to 130 km. Fe is 18.5 wt% of CI material. As an upper bound, all of the Fe (ablated and
unablated) reaches the cloud and dissolves. Flux drawn normal (truncated at 1 t/day), spread over the whole planet.

Volcanic source.
1. Plume height: my own 1D steady buoyant-plume model after Woods (1988): top-hat profiles, entrainment 0.09,
   mixed bulk density (gas plus 2500 kg/m3 solids), magmatic H2O as the gas, no particle fallout, no wind.
   No fallout and no wind make plumes too high, so the model is an upper bound on height. Atmosphere: VIRA
   profile (Seiff et al. 1985) from 0 to 90 km, air Cp(T) = 1000 (T/460)^0.35 J/kg/K (Lefevre et al. 2025).
   Vent: 1300 K, 200 m/s, vent elevation 1 to 8 km, H2O 2 to 7 wt%.
   Validation: the same code in the US standard atmosphere must give heights within 30% of Mastin et al. 2009,
   H = 2.00 V^0.241 km (V in m3/s dense rock) at 1e6, 1e7, 1e8 and 1e9 kg/s. If it fails, the volcanic result is
   reported as unvalidated.
   Output: the mass eruption rate needed for the column top to reach 48 km (cloud base) and 57 km (upper cloud).
2. Monte Carlo over 1000-year histories (10,000 draws):
   - Total eruption rate log-uniform 0.01 to 1 km3/yr dense rock (crater-based range); sensitivity case to
     10 km3/yr.
   - Explosive fraction log-uniform 0.01 to 0.2.
   - Event sizes: cumulative number N(>V) proportional to V^-0.7 between 1e-3 and 1e3 km3; duration log-uniform
     1e4 to 3e5 s; mass eruption rate = mass / duration.
   - An event delivers iron to the cloud only if its plume top (vent elevation and H2O drawn per event) reaches
     48 km. It then delivers: mass x fine-ash fraction (log-uniform 0.05 to 0.5) x Fe 7.8 wt% x
     acid-leachable fraction (log-uniform 0.1 to 1), spread over the planet.
   - Column N(t) decays with tau between events.
3. Gas channel: equilibrium Fe2O3(hematite) + 6 HCl = 2 FeCl3(g) + 3 H2O and the Fe2Cl6 and FeCl2/magnetite
   analogues at 740 K, 92 bar, HCl 0.5 ppm, H2O 30 ppm, using NIST-JANAF delta-f G. The resulting Fe vapour
   flux upward is mixing ratio x n x K_eddy / H with K_eddy 1e4 cm2/s, H 15 km.

Outputs and decision rule, per source: P_time = fraction of simulated time (pooled over draws) with
N(t) >= N_req; P_persist = fraction of draws in which N(t) >= N_req for at least 95% of a randomly placed 46-year
window (1978 to 2024, the span over which the UV absorber has been seen).
- A source is "able" if P_persist > 0.5.
- "Marginal" if 0.05 < P_persist <= 0.5.
- "Unable" if P_persist <= 0.05.
Also reported: the residence time each source would need to meet the central N_req of 3e16.

### 4B. Jiang et al. 2024 iron sulfate spectra against MESSENGER

Data: Harvard Dataverse doi:10.7910/DVN/LQX7FT, raw cuvette absorbance (Ocean Optics, 178 to 879 nm). The readme
maps the files as follows. C1 to C6 are 51.3, 74.2, 79.1, 84.1, 90.2 and 98 wt% H2SO4. CX-1 is the liquid only,
CX-2 is liquid plus suspended solid. The solid spectrum is CX-2 minus CX-1. Jiang et al. assign rhomboclase to
74 to 79 wt% and acid ferric sulfate (AFS) to 84 wt% and above.

Candidates (9-channel boxcar, then 5 nm Gaussian onto the VIRS grid):
- Rhomboclase solid: C2-2 minus C2-1.
- AFS solid: C4-2 minus C4-1.
- Dissolved Fe(III) in the saturated liquid at 74 wt% (C2-1) and 84 wt% (C4-1).
For each, the mean over 750 to 850 nm is subtracted (a grey offset from cuvette scattering, which the model's
scale and tilt already absorb) and the result is clipped at zero.

Fits: identical to Amendment 3A (310 to 690 nm, layered model in haze, upper or lower cloud; PC1 Beer-Lambert),
the same decision rule against FeCl3 (best rms 0.050): favoured if better by more than 0.005, comparable within
0.005, disfavoured if worse by more than 0.005. Also:
- Rhomboclase + AFS (Jiang's best match), upper cloud.
- Each candidate + SO2 (Bogumil cross-section), upper cloud, compared against FeCl3 + SO2 (rms 0.0305, found in the
  exploratory 320 nm run, not pre-registered then).
An iron sulfate candidate "replaces FeCl3" if it is comparable or favoured both alone and with SO2.

## Amendment 5 (2026-12-16): three explanations for the iron shortfall

Amendment 4 found that no supply route holds the 1e16 to 1e17 Fe/cm2 the iron fits need (best steady route:
meteoric 1.6e5 plus FeCl2 vapour 3.2e6 = 3.4e6 Fe/cm2/s). Three explanations, H1 iron is recycled for centuries,
H2 the absorber needs much less iron, H3 the absorber is not iron. Six steps. Written and committed before any of
them was run or any literature value for them was collected.

Step 1 (H2): minimum iron column.
- Required absorption optical depth at 365 nm, tau365 = tau_abs_peak x shape(365)/max(shape), from the layered fits
  in results_layered.json (300 to 700 nm), for FeCl3 (12.2 M) and the Perez-Hoyos empirical absorber, every
  placement with rms within 0.005 of that shape's best. The floor is the smallest such tau365.
- Per-Fe cross-section at 365 nm (sigma365) for this list, from published values (sources recorded):
  FeCl4- (ours, 12.2 M HCl); Fe(III) sulfate in 73 and 80 wt% H2SO4 (ours); FeOH2+ and Fe2(OH)2 4+; FeSO4+;
  hematite, goethite and ferrihydrite or schwertmannite nanoparticles (small-particle absorption from n, k at about
  365 nm, in a medium of index 1.43, per Fe atom); jarosite; [2Fe-2S] and [4Fe-4S] proteins; Fe(III) catecholate
  siderophore; ferrioxalate; Fe(III) thiocyanate; Prussian blue; heme (Fe porphyrin, Soret band).
- N_min = tau365 / sigma365.
- Rule: H2 is dead for iron if N_min >= 1e15 Fe/cm2 for every species (ten times the best steady supply column of
  about 1e14). Otherwise H2 survives for the species that fall below 1e15, which are named.

Step 2 (H3, iron fingerprint): FeCl4- two-band ratio.
- Decompose the 12.2 M HCl FeCl3 spectrum into Gaussians in wavenumber (bands near 240, 315 and 362 nm, 230 to
  600 nm). Lab ratio = A315/A362.
- Layered model, upper cloud, 300 to 690 nm, MESSENGER mean spectrum: absorber = A362 G362 + A315 (G315 + G240 at
  its lab ratio to G315), plus SO2 (Bogumil), all amplitudes free and non-negative. rho = fitted ratio / lab ratio.
  Second fit with rho fixed at 1.
- Rule: FeCl4- fingerprint present if 0.5 <= rho <= 2 and forcing rho = 1 costs <= 0.005 rms. Absent if rho
  outside 0.5 to 2 or forcing costs > 0.005. Absent counts against the chloride complex only, not all iron.

Step 3 (H1): recycling column model.
- 1D steady state, 0 to 70 km, VIRA air density. Fe enters at the cloud top. In the cloud (48 to 70 km) it rides in
  droplets (mode 2, r 1 um, or mode 3, r 3.5 um) that settle (Stokes-Cunningham); below 48 km it is in dry residues
  (r 0.1, 0.3 or 1 um). Eddy diffusion K: 1e3, 1e4 or 1e5 cm2/s below the cloud, 1e3 to 1e5 in the cloud. Surface:
  perfect sink, or settling only.
- Output: tau_eff = in-cloud (48 to 70 km) Fe column / supply flux.
- Needed: 3e16 / 3.4e6 = 280 yr. Rule: H1 dead if tau_eff < 28 yr everywhere on the grid; alive if tau_eff >= 280 yr
  somewhere on the grid; marginal otherwise.
- Also reported (no rule): the altitude below which Fe2(SO4)3 is unstable to Fe2O3 + SO3 (JANAF), with SO3 from
  H2SO4 vapour at 1 to 10 ppm below the cloud.

Step 4 (H1, observation): is there an iron reservoir in the lower haze?
- Collect in-situ particle composition and size data below and in the clouds (Vega 1 and 2 X-ray fluorescence,
  Venera 12 to 14, Pioneer Venus LCPS lower haze).
- H1's prediction: the steady Fe mass density in the haze for the best grid point of step 3.
- Rule: H1 contradicted if a published Fe upper limit is below the prediction; supported if Fe is reported at or
  above it; inconclusive otherwise.

Step 5 (H3, behaviour in time): Akatsuki UVI morning against afternoon.
- The 14 usable 283/365 nm pairs (akatsuki_uvi/). Per image, |lat| < 30 deg, incidence and emission < 70 deg:
  fit ln(I/F) = a + k ln(mu0) + (k - 1) ln(mu) (Minnaert), keep residuals. A = median residual for local time 13 to
  16 h minus 8 to 11 h. A365 and A283 per pair.
- In-situ photochemistry from SO2 predicts opposite signs (365 nm darker in the afternoon while SO2, 283 nm, is used
  up). An inert transported absorber (iron or any other) predicts the same sign (both follow the same air).
- Rule: favours in-situ production if >= 10 of 14 pairs have opposite signs; favours an inert absorber if >= 10 have
  the same sign; else inconclusive. Thermal tides confound this, so it is a consistency test, not a kill.

Step 6: what a probe must measure.
- Predicted Fe/S atom ratio in upper-cloud particles (57 to 70 km, H2SO4 mass loading 0.3 to 3 mg/m3, 80 wt%) for
  (a) the iron absorber (1.5e16 to 9e16 Fe/cm2) and (b) supply-limited iron (1e14 Fe/cm2). No rule: this gives the
  detection limit an X-ray fluorescence or mass spectrometer must reach to tell them apart.

## Amendment 6 (2026-12-16): inlet isotope test of the LNMS iron, and more absorber candidates

### 6A. Is the LNMS "FeO+" signal chlorine? (written before channel 69.971 was looked at)
Mogul et al. (EPSL 699, 120500) assign LNMS signals at <= 23 km to Fe-bearing ions including 56FeO+ and 54FeO+.
At LNMS resolution (R ~ 730) 56FeO+ (71.930) cannot be separated from 35Cl37Cl+ (71.935), nor 54FeO+ (69.935) from
35Cl2+ (69.938). Cl2 could form from HCl and the hot inlet. The isotope pattern separates them:
- FeO: counts(69.971) / counts(71.973) = 54Fe/56Fe = 0.0585/0.9175 = 0.064.
- Cl2: 35Cl2 / 35Cl37Cl = 0.574/0.367 = 1.56.
Both ions sit 0.033 to 0.038 amu below their channels, so the channel response cancels in the ratio.
Data: gas_samples.csv (PDS4), 70 eV scans. Background per channel = mean of 70 eV scans 25.9 to 64.2 km, subtracted.
Signal = sum over 70 eV scans at <= 23.0 km. R = S70 / S72, 95% interval from Poisson counts (parametric bootstrap).
Mixture: R = 1.56 f + 0.064 (1 - f), f = Cl2 share of the 72 channel.
Rule:
- FeO supported if the 95% interval of R contains 0.064 and excludes values above 0.5 (f < 0.3).
- Chlorine (inlet chemistry) indicated if the interval excludes 0.064 and f > 0.5.
- Mixed otherwise; f is reported.
Not blind (already seen in the counts table while checking channels): the 54.004 and 71.973 profiles. Any
comment on their shape with altitude is post hoc.

### 6B. More absorber candidates in the MESSENGER fit
Candidates, each used only if a digital or digitizable absolute or relative spectrum is found (sources recorded in
research_notes/iron_uv_cross_sections_2.md and research_notes/uv_absorber_alternatives_and_probes.md):
- Heme family: hemin (Fe protoporphyrin IX), Fe(TPP)Cl, Fe phthalocyanine, protoporphyrin IX dication (acid form);
  also the minimum column test of Amendment 5 step 1 for each, against the same 1e15 line.
- Iron species with no 365 nm data in Amendment 5: Fe2(OH)2 4+, ferrihydrite, schwertmannite, jarosite,
  ferrioxalate, FeSCN2+ (step 1 test; shape fit if a spectrum exists).
- Non-iron: S3, S4, polysulfur Sx, NOHSO4, Cl2, and any other candidate with a spectrum.
Fits and decision rule: identical to Amendment 3A/4B (layered model, best placement, 310 to 690 nm, against FeCl3
0.050: favoured < -0.005, comparable within 0.005, disfavoured > +0.005; with SO2 against FeCl3 + SO2 0.0305).

## Amendment 7 (2026-12-16): is the LNMS 70/72 signal an instrument artifact or a measurement artifact?
Prompt: the user notes that a ratio that sits at the same value in every altitude band could be an error.
Two kinds of error are tested separately.
- Measurement error: counting noise, background choice, the analysis itself.
- Instrument error: counts the instrument makes itself (pressure-scaled ion-source background, electronic
  crosstalk from a large peak, metal from the inlet hardware).
Note on the premise: one real species also gives one fixed isotope ratio at every altitude, so a constant ratio
alone does not separate a real signal from an artifact. The tests below look at what the counts follow.
Not blind: the 70 eV per-scan counts of 43.991 (CO2), 69.971, 71.973, 74.927 and the HCl channels were printed
before this amendment was written. Rules were set after that view and are marked as such.
Data and background as in 6A unless stated. Per-scan net counts n70, n72 = raw minus 6A background.

7A (measurement: is the ratio constant within counting noise?). Chi-square test of the 70:72 split over the
21 signal scans (scans with n70 + n72 < 5 pooled with their neighbour). Logistic slope of the split vs altitude.
Rule: p < 0.01 in either test = ratio varies beyond counting noise.
7B (measurement: background choice). R recomputed with 4 other backgrounds: none; 55.4 to 64.2 km only;
32.3 to 48.4 km (clogged inlet) only; 24.4 to 25.9 km only. Rule: robust if every R falls in the 6A interval
(0.221 to 0.335).
7C (instrument: pressure-scaled background). Ratio n72 / CO2(43.991) per scan. Rule: if its coefficient of
variation over the signal scans is < 30% the 72 counts scale with ion-source pressure (instrument or ambient
gas). If n72 has an interior maximum (peak scan not at the lowest altitude, and lowest-altitude n72 < 50% of
peak) while CO2 rises monotonically, the signal is a transient tied to an inlet event, not ambient gas.
7D (instrument: hardware metal). Stainless steel corroded by acid would release Cr with Fe. Channel 51.980 is
52Cr+ (51.940) or HOCl+ (51.971). Spearman correlation over the signal scans of n52 (background subtracted)
with n72 and with H37Cl (37.968). Rule: hardware Cr indicated if rho(52, 72) > 0.6 and rho(52, 72) >
rho(52, HCl) + 0.2. Not indicated otherwise. Ni (58, 60) has no usable channel.
7E (instrument: crosstalk). For each channel with a peak count > 500 in the signal scans, the coefficient of
variation of n72 / channel. Rule: crosstalk candidate if any CV < 30% and that channel is within 6 amu of 72.

## Amendment 8 (2026-12-16): benzene across the datasets we have
Prompt: the user asks for a benzene search in every dataset we can reach, after the post hoc finding (Amendment 7)
that LNMS channel 78.053 carries a large benzene-like transient. Not blind for LNMS: the 70 eV profiles of 78.053,
77.040, 51.980, 62.994 and the non-70 eV counts at 78.053 and 43.991 were seen before this was written.
Reference: NIST MSDC 114388 (70 eV benzene pattern). UV and IR cross-sections recorded in NOTES when found.

8A LNMS identification. Fragments 77.040, 62.994, 51.980, 50.969, 49.974 relative to 78.053, 70 eV scans with
raw 78.053 > 1000, background as in 6A. Benzene pattern consistent if at least 4 of 5 ratios have CV < 30% across
scans and a mean within a factor 3 of NIST (channel centres are offset from the ion masses).
Low electron energy: 77/78 at each 22 and 30 eV scan below 25.9 km against the mean of the two nearest 70 eV
scans. Benzene (ionization energy 9.24 eV) predicts less fragmentation at low energy: consistent if lower in
every such scan.
8B Source. Ratio raw 78.053 / 43.991 (CO2) in three regimes: above cloud (55.4 to 64.2 km), clogged inlet
(32.3 to 48.4 km), after clearing (<= 25.9 km). Ambient gas if the three ratios are within a factor 3 of each
other. Inlet source if the clogged ratio exceeds the above-cloud ratio by more than 10.
8C Release temperature (descriptive). Ambient temperature at onset (first post-clear 70 eV scan with n78 > 100)
and at the peak.
8D Ambient upper limit above the clouds from the 55.4 to 64.2 km scans: 95% Poisson upper limit of 78.053 counts
relative to CO2 counts, converted with 70 eV total ionization cross-sections (benzene 16 A2, CO2 3.5 A2) and
parent-ion fractions (benzene from NIST; CO2 0.75). Equal channel response assumed.
8E SPICAV UV (nadir, Level 1A, same 46 orbits as 09_spicav_doas.py). Window 235 to 265 nm. Per binned spectrum:
ln residual = cubic + SO2 term + benzene differential term (template minus its own cubic). Detection if the mean
benzene column is > 3 sigma (sigma = standard error over orbits) and the +-3 nm shifted and mirrored templates each
give < 1/3 of it. Otherwise report the 3 sigma upper limit on the slant column.
8F SOIR (solar occultation, 65 to 110 km). The diffraction order covering 3040 to 3055 cm-1 (benzene nu12 Q
branch). Per spectrum, continuum-removed ln T regressed on the benzene template convolved to SOIR resolution,
with pixels near known lines (HITRAN files at hand) masked. Same detection rule as 8E, with a +-2 cm-1 shift
null. Otherwise 3 sigma upper limit on the slant column per altitude bin.
8G Not testable, recorded without analysis: ALMA and JCMT (benzene has no permanent dipole, so no pure rotational
lines), MESSENGER VIRS and Akatsuki UVI (no benzene absorption above 275 nm), radio occultation (no species
identification).

## Amendment 9 (2026-12-16): SO2 co-release, aromatic sulfonic acids, contamination, lab analogues
Not blind: the 70 eV 63.962 (SO2+) profile was printed earlier (Amendment 7 table). 47.966 (SO+) and 79.958
(SO3+ 79.957) have not been examined.
9A SO2/SO3 co-release. 70 eV scans at <= 25.9 km. x = net n78 / CO2(43.991); y = channel / CO2 for 63.962,
47.966 and 79.958. Spearman rho(y, x): co-release indicated if rho > 0.6, not indicated if rho < 0.3,
unclear between. For 63.962, linear fit y = a + b x; desulfonation (one SO3 or SO2 per ring) predicts
b = 0.47 (SO2+ per SO2 2.9 A2 x 0.5 parent share; C6H6+ per benzene 16 A2 x 0.387); consistent if the 95%
bootstrap interval of b overlaps 0.16 to 1.4 (factor 3). Interpretation limit set now: hot trapped H2SO4 also
gives SO3 + H2O by itself, so co-release cannot prove desulfonation; absence of co-release argues against it.
9B Candidate compounds in LNMS (benzenesulfonic acid, mesitylene, toluene, phenol, p-toluenesulfonic acid,
dibenzothiophene, if NIST EI spectra are obtained). For each of the 6 strongest NIST peaks, the LNMS channel
within 0.08 amu of the exact ion mass, if any. Each available channel: Spearman with n78 over post-clear 70 eV
scans and ratio to n78 against NIST. Verdict per compound: inconsistent if a peak >= 50% of base has a channel
and that channel shows no transient (rho < 0.3); consistent if every available peak >= 20% tracks (rho > 0.6);
untestable if no channel; mixed otherwise.
9C Spectra. If a mesitylene gas UV cross-section is found: SPICAV search as 8E. If a gas IR cross-section is
found: SOIR order 136 as 8F. If a UV spectrum of benzenesulfonic acid or a sulfonated tar in acid is found:
layered MESSENGER fit as 3A (rule against FeCl3 0.050). The earlier red-oil fit (Amendment 3A) stands for
formaldehyde-derived tars.
9D Literature only: probe material outgassing/pyrolysis and lab tests of desulfonation, pyrolysis and heated
formaldehyde or acetone in sulfuric acid (research_notes/lnms_contamination_sources.md,
research_notes/aromatic_sulfonic_lab_tests.md).

## Amendment 10 (2026-12-16): the four open items
Written before the data tests below were run and before the four literature notes (research_notes/so2_depletion.md,
organic_uv_absorber.md, phosphorus_carrier.md, mode3_particles.md) came back. Already known: the VeRa SO2 retrieval
at 51 to 54 km (median 49 ppm, Amendment notes in venus_express_occultation/NOTES.md), the in-cloud P+ result
(preprint Appendix B.1). LNMS channels 61.977, 65.961, 100.990, 123.920 have not been looked at in this session.

10A SO2 sink budget. Needed loss flux phi = Kzz n dX/dz across the depletion layer, from published SO2 profiles and
the published Kzz range (numbers taken from so2_depletion.md, written down before computing). For each proposed
sink, the largest published or computed reactant supply (cations: the iron budget of Amendment 4 plus dust,
volcanic and meteoric delivery; NH3; O2; photochemical oxidant). Stoichiometric sink: capable if its largest
supply >= the smallest needed phi; incapable otherwise. Catalytic sink: capable if a published rate law, applied at
cloud conditions with the measured or bounded catalyst and oxidant amounts, reaches the smallest phi; untestable if
no rate law exists for 75 to 98 wt% H2SO4.
10B Organic UV absorber. Shapes fitted with the layered model, 310 to 690 nm, rule of 3A/4B (against FeCl3 0.0501;
with SO2 against 0.0305): (1) power law sigma ~ lambda^-AAE, AAE from 1 to 12 in steps of 0.5, best AAE reported
(one extra free parameter, noted); (2) exponential sigma ~ exp(-S (lambda - 365)), S from 0.005 to 0.05 per nm;
(3) every digital organic spectrum found. Mass budget: organic column needed = tau365 floor (0.238) / MAC(365);
MAC range from the literature note. Compare with the SOIR organic limit (1% of droplet volume) applied to the
cloud mass column above 57 km (from the literature). Verdict: organics allowed if a shape is not disfavoured and the
needed column is below the SOIR-based ceiling; disfavoured if every shape is disfavoured or the column exceeds the
ceiling by > 3.
10C P+ carrier (LNMS). At the 51.3 km scan and below-cloud scans: predicted counts of P4+ (123.920), P2+ (61.977),
PCl+ (65.961), PCl2+ (100.990) from NIST 70 eV patterns of P4 and PCl3 (if obtained), scaled to the P+ counts.
Carrier excluded at a scan if a prediction exceeds the observed count's 95% upper limit by more than 3x; allowed
otherwise. Channel offsets (0.02 to 0.08 amu from the ions) reduce response; a prediction that fails only through a
0.08 amu channel is reported as weak. Instrument-source test: Spearman of P+/CO2 with n78/CO2 over post-clear 70 eV
scans; instrument source indicated if > 0.6.
10D Mode 3 particles. Ceiling on cloud liquid X-band absorption: per profile, the median of (alpha minus CO2) at 51
to 54 km in out/offset_diag.npz (polar, HGA1, 2008 to 2012); report the population median and 84th percentile.
Prediction: Rayleigh absorption of liquid H2SO4 (75 to 98 wt%, permittivity at 8.4 GHz from mode3_particles.md)
for the published LCPS mode 3 mass loading at 51 to 54 km. Verdict: mode 3 as liquid acid excluded at that loading
(for polar clouds) if prediction > 3x the 84th percentile ceiling; not testable if below the median; marginal
between. Pioneer Venus sampled 4 N; the occultations are polar: stated as a caveat.

## Amendment 11 (2026-12-16): ferric chloride against the enal ladder, and the ladder's band positions
Written and committed before either test below is run. The FeCl3 cross-section at 270 to 375 nm was looked at (to confirm
coverage at 283 nm); no prediction was computed.

### 11A. Akatsuki 283/365 contrast discriminator
- Absorber models, each at its own MESSENGER best fit (layered model of 09_organic_shapes.py, same fit range 310 to 690 nm):
  (1) FeCl3 alone; (2) FeCl3 + SO2; (3) enal ladder, free bands 300/45 + 372/60 + 455/70, + SO2; (4) single 372/60 + SO2;
  (5) FeCl3 + 300/45 + 455/70 + SO2 (the equal-freedom FeCl3 case).
- Prediction: change the absorber amount(s) alone by +10% and -10% (all absorber bands scaled together, SO2 fixed);
  slope = [dln I/F averaged over 276 to 290 nm] / [dln I/F averaged over 358 to 372 nm] (Akatsuki UVI filter widths),
  mean of the two signs.
- Observed: orthogonal contrast slopes of the akatsuki_uvi pairs with contrast r >= 0.6; p16, median, p84.
- Rule: SO2 that rises with the absorber (upwelling) can only add 283 nm contrast, so a model is DISFAVOURED if its own
  slope exceeds the observed p84; CONSISTENT if it lies between p16 and p84; "NEEDS SO2 CO-VARIATION" if below p16.
- Ferric chloride is ruled out by this test only if models (1), (2) and (5) are all disfavoured.
- Caveats fixed now: Lambert-normalised UVI, MESSENGER is one global spectrum, 283 nm is outside the fit range.

### 11B. Where do protonated enals absorb? (computational stand-in for the lab test)
- Molecules: O-protonated all-trans enals with 1 to 4 C=C (crotonaldehyde, sorbaldehyde, 2,4,6-octatrienal,
  2,4,6,8-decatetraenal, each H+ on the carbonyl O) and their neutrals.
- Method (PySCF): geometry B3LYP/def2-SVP (geomeTRIC), vertical excitations TD-CAM-B3LYP/def2-SVP, PCM with eps = 100
  for the acid (eps = 24.5 for the neutral calibration, ethanol). Lowest bright state (f > 0.1).
- Calibration: shift = mean(experimental - computed) for the neutrals with literature lambda_max in ethanol; applied to the cations.
- Rule: the ladder assignment of the fitted bands holds if the calibrated cation lambda_max are within 30 nm of 300 (n=1),
  372 (n=2) and 455 (n=3). Any miss means the three fitted bands are not this ladder.
- The oscillator strength gives eps_max for a Gaussian of the fitted width; from it, the column needed for tau365 = 0.238.

## Amendment 12 (2026-12-17): locked-position check of the shifted enal ladder
Written and committed before the test below is run. Motivation: the 11B shifted ladder (n = 2, 3, 4 at 317, 382, 445 nm)
was chosen after seeing the TD-DFT results, and the 11 dye fits let all three band positions float. This test removes
that freedom. Known before writing: the free-ladder rms (0.0303), FeCl3 + SO2 rms (0.0305), and an unverified
search-result statement that acid-catalysed aldol products in concentrated H2SO4 show bands near 363 and 440 nm
(Noziere and Esteve 2007, Atmos. Environ. 41, 1150; full text not read).

### 12A. TD-DFT-locked ladder against MESSENGER
- Shapes: three Gaussians in wavenumber, centres fixed at the calibrated TD-DFT cation peaks 317, 382, 445 nm,
  FWHM 4000 cm-1 each (typical for polyene cation bands in solution), amounts free; layered model and fit range of 09.
  Best layer chosen as in 11; also fitted with SO2 added (upper layer).
- Confirmation criteria (all three needed for "spectral fit confirmed"):
  (i) locked rms within 0.005 of the free ladder (rms <= 0.0353);
  (ii) not disfavoured against FeCl3 + SO2 by the plus or minus 0.005 rule (locked + SO2 rms <= 0.0355);
  (iii) fitted molecule columns (amount / eps_max, eps_max from the 11B f values) fall with chain length, n2 >= n3 >= n4,
       as an aldol chain grown one unit at a time must give.
- Robustness (reported, not part of the verdict): common shift of all three centres by -15 to +15 nm in 5 nm steps;
  FWHM 3000 and 5000 cm-1; drop-one-band fits.
- A pass means the ladder is spectrally consistent, not identified. Identification needs the lab test.

## Amendment 13 (2026-12-17): sulfur, ammonia and hydrogen in the LNMS channels
Written and committed before any value in these channels is read. Only the column list of gas_samples.csv was looked at
(it has 31.972, 63.962, 59.966, 17.002, 17.026, 16.018, 2.016, 18.010, 44.991). Motivation: the SO2-sink screen
(so2_budget/04) leaves elemental-sulfur disproportionation (G), ammonium storage (B) and water splitting with an H2
leftover (J) as routes that a measurement could favour or reject. In-cloud = 47 to 62 km; below cloud = under 47 km.
Mixing ratios use 13CO2 (44.991) = 0.0107 of the gas and 70 eV partial ionisation cross sections CO2+ 2.13e-16,
NH3+ 1.4e-16, H2+ 0.96e-16 cm2 (order of magnitude; no mass discrimination correction). All counts treated as Poisson.

### 13A. Extra sulfur (S+ at 31.972, normalised to SO2+ at 63.962)
- R_S = S+/SO2+ per 70 eV scan. Reference: median below-cloud R_S (SO2 cracking plus COS and SO3 fragments).
- Excess sulfur carrier in the clouds if pooled in-cloud R_S is more than 2 times the reference with p < 0.003.
- Energy test (as script 38): e(E) = [S+(E)/S+70]/[SO2+(E)/SO2+70] at 22 and 30 eV. S+ from SO2 needs about 16 eV, so
  an SO2 fragment gives e(22) well below 1. Atom-like (S, or S2 broken in the hot inlet) if the 95% lower bound of e(22)
  in cloud exceeds 0.5; fragment-like if the upper bound is under 0.5; otherwise undecided.
- Caveat fixed now: S8 itself gives mostly S8+, S6+, S2+ (no S2+ or S8+ channels here), so a null here does not exclude
  particulate S8. Aerosol captured at 51 to 48 km may release SO2 and SO3 in the inlet.

### 13B. Ammonia (NH3+ at 17.026, NH2+ at 16.018)
- NH3 detected only if, in the same scans, 17.026 and 16.018 are both above zero at p < 0.003 and their ratio
  C(16.018)/C(17.026) lies between 0.4 and 1.6 (NH3 cracking about 0.8), and C(17.026)/C(17.002) in cloud exceeds the
  below-cloud value (OH+ tail check).
- Otherwise: 95% upper limit on NH3 from 17.026 counts (all counts attributed to NH3) at each in-cloud 70 eV scan.
- Route B (ammonium storage) disfavoured if the in-cloud upper limit is under 10 ppm at 48 to 60 km; supported if NH3 is
  detected above 10 ppm.

### 13C. Hydrogen (H2+ at 2.016)
- H2 mixing ratio per 70 eV scan (all counts attributed to H2; instrument background makes these upper limits).
- Route J (water splitting with an H2 leftover) gets support only if the pooled in-cloud H2/13CO2 exceeds the
  below-cloud value by more than 3 times with p < 0.003 (an in-cloud source). Otherwise "no evidence for J".

## Amendment 14 (2026-12-17): MESSENGER fit with band positions measured in the lab
Written and committed before the fit is run. Known before writing (research_notes/aldehyde_acid_bands.md): measured
aldol-product bands in strong H2SO4: Van Wyngarden et al. 2015 (propanal, 76 wt%) 270, 365, 388 (shoulder), 458 nm;
Nozière and Esteve 2005 (acetaldehyde, 70 to 96 wt%; snippet only) 255, 341, 430 nm; Casale et al. 2007 (75 wt%)
245/266 and 364 nm. Protonated crotonaldehyde 256 nm (Zalewski and Dunn via Brenninger 2018). The 363/440 pair first
quoted is not confirmed as stated.
- Sets (Gaussians in wavenumber, FWHM 4000 cm-1, free amounts, layered model and range of script 09; best layer; also
  with SO2 in the upper layer): L1 = 270 + 365 + 458; L2 = 270 + 365 + 388 + 458; L3 = 255 + 341 + 430; L4 = 365 + 458.
- Rule as 12A: a set "fits" if rms <= 0.0353 (free ladder + 0.005) and, with SO2, rms <= FeCl3 + SO2 + 0.005 (0.0355).
  Favoured over FeCl3 + SO2 if with-SO2 rms < 0.0255.
- Also reported: the fitted 458 (or 430) to 365 (or 341) peak-absorbance ratio, against the Spacek et al. droplet
  target a455/a375 < 54/1278 = 0.042.

## Amendment 15 (2026-12-17): predictions of the SO2 shift model, registered for future data
The model (so2_budget/05_so2_shift_model.py, 06, figure 07) is post hoc. These are its predictions, written before any
time series, latitude map or new profile is compared with them. Sinks: LIGHT (light- or life-driven S
disproportionation, water-using), STORE (ammonium-salt storage, some water), DRY (water-free storage: dust or polymer),
PHOTO (cloud-top photochemistry only). Numbers are for cloud mixing 1e4 cm2/s unless stated.
- 15A Cloud water. LIGHT and STORE leave under 0.01 ppm H2O vapour at 62 to 70 km; DRY and PHOTO leave 5 to 21 ppm at
  62 km. A measured H2O of 1 ppm or more at 60 to 65 km disfavours LIGHT and STORE as the main sink.
- 15B Water and SO2 together in time. LIGHT: a 20% drop in below-cloud H2O raises cloud-top SO2 about 2 times, with a
  response time of about 5 years. STORE and DRY: no SO2 response to water. Test: cloud-top SO2 against below-cloud H2O
  (2006 to now), lag 0 to 8 years. LIGHT is favoured if the lagged correlation is negative with |r| >= 0.5.
- 15C Amplification. The cloud-top response to a below-cloud SO2 change, A = dln(SO2 at 70 km)/dln(SO2 at 40 km):
  PHOTO about 1.1, STORE/DRY about 2 (x1.47 for +20%, x0.65 for -20%), LIGHT 4 (for +20%) to 12 (for -20%), with a
  4 to 6 year lag. Test: below-cloud SO2 (2.3 um night-side window) against cloud-top SO2 over the same years.
- 15D Sunlight. LIGHT only: 20% less sunlight raises cloud-top SO2 by about 24%. Predicts more SO2 at 57 to 62 km at
  high latitudes than at the equator, and a negative correlation of cloud-top SO2 with solar UV-blue output at a 3 to 5
  year lag. The sink-weighted SO2 lifetime is 2 to 11 years, so no day-night contrast is expected for any sink.
- 15E Where the sink works. All fitted sinks work mostly at 48 to 51 km (cloud base), not near the cloud top.
- 15F Solids. STORE/DRY rain out 0.7 to 2.1 kg m-2 yr-1 of salt (25 to 70 times the photochemical acid flux), formed
  at 48 to 51 km, the height of mode 3 particles; LIGHT rains out about 0.2 to 0.27 kg m-2 yr-1 of sulfur.
- 15G Reagent. STORE/DRY need 100 to 300 ppm of reagent at 40 km falling to near zero above 52 km; 30 ppm fails
  (misfit 1.5 to 1.9 dex).
- 15H Mixing. Cloud-top H2O of 1 to 3 ppm needs cloud mixing of about 4e3 cm2/s in this model (1e3 gives 0, 1e4 gives 15).

### Amendment 15 addendum (2026-12-17): operational rules, written before any data are gathered for the tests
Known before writing: Encrenaz et al. 2020 report cloud-top SO2 rising and H2O falling at the cloud top after 2015;
Marcq et al. 2013 report a tenfold decline of cloud-top SO2 from 2007 to 2014; below-cloud SO2 is stable at about
100 to 200 ppm in published retrievals; mode 3 mass about 6.7 mg/m3 (middle cloud) and 20 mg/m3 (lower cloud);
literature cloud Kzz values from 1e3 to 5e8 cm2/s. Data for each test come from published values gathered after this
commit; every value used is listed in so2_budget/amendment15_data.json with its source.
- 15A: any published H2O vapour retrieval of 1 ppm or more at 60 to 65 km gives "LIGHT and STORE disfavoured as the
  main sink". If all such retrievals are under 1 ppm, "DRY and PHOTO disfavoured". If there are none, "not testable".
- 15B: needs 6 or more years with both cloud-top SO2 and below-cloud H2O, else "not testable". Pearson r of
  ln(SO2 top) against below-cloud H2O at lags 0 to 8 years; LIGHT favoured if some lag has r <= -0.5 with
  Bonferroni-corrected p < 0.05 (9 lags). Otherwise "no evidence for LIGHT from water".
- 15C: A = change in ln(top SO2) / change in ln(below-cloud SO2) between published epochs. A < 1.5 photo-like,
  1.5 to 3 storage-like, > 3 light-like. If the below-cloud change is within its errors (|dln| < 0.15) while the top
  changes by more than 3 times, "deep SO2 forcing excluded as the driver of the top variation"; then A is unbounded and
  no class is assigned.
- 15D: (i) latitude: ratio of SO2 at the highest level near 57 to 62 km (or the nearest available) at 60 to 75 deg
  latitude over the equator; LIGHT consistent if > 1.2, inconsistent if < 0.8. (ii) solar cycle: Pearson r of
  ln(top SO2) with yearly F10.7 at lags 3, 4, 5 years; LIGHT consistent if r <= -0.5 with Bonferroni p < 0.05 (3 lags).
- 15E: Vega in situ SO2 profiles. Cloud-base sink supported if SO2 at 50 to 52 km is under 50% of the 42 to 45 km
  value in either profile; contradicted if both show the drop only above 56 km.
- 15F: mode 3 mass flux = mass loading x Stokes settling speed (radius 3.6 um, density 2 g/cm3, Venus gas at 50 km).
  Consistent if within a factor of 3 of 0.7 to 2.1 kg m-2 yr-1 (that is, 0.23 to 6.3); inconsistent otherwise.
- 15G: consistent if any NH3 measurement at 40 to 48 km allows 100 ppm or more; disfavoured if a limit regarded as
  reliable in the literature is under 100 ppm.
- 15H: consistent if 4e3 cm2/s lies in the range of published cloud Kzz estimates at 45 to 60 km.

## Amendment 16 (2026-12-19): below-cloud H2O and SO2 from 2011 on, and the identity of the falling solid
Written and committed before any below-cloud data from 2011 on are gathered or downloaded. Purpose: test the one
sink class that survived Amendment 15 (DRY, water-free storage) against new below-cloud data, and name its solid.
Known before writing: the Amendment 15 data (deep SO2 130, 140, 126 ppm in 2006.7, 2009.2, 2010.9; 170 ppm, range
120 to 220, in 2019 [S]; deep H2O 31 to 34 ppm 2006 to 2010); cloud-top SO2 series 2006 to 2025 (SPICAV, TEXES, UVI).
Data rules: any public data set or published retrieval of SO2 or H2O at 30 to 45 km dated 2011 or later counts, from
night-side near-infrared windows (1.74, 2.3 um) or from radio (cm and mm continuum or lines, including interferometers).
A value I derive myself from raw data counts only if the same pipeline reproduces a published 2006 to 2010 value
within its stated error first. Every value used goes into so2_budget/amendment16_data.json with source and tag.
- 16A (repeats 15B with the new data): needs 6 or more years with both cloud-top SO2 and below-cloud H2O. Pearson r
  of ln(top SO2) with below-cloud H2O at lags 0 to 8 years; LIGHT favoured if r <= -0.5 with Bonferroni p < 0.05.
  DRY predicts no relation; DRY is disfavoured only if LIGHT is favoured.
- 16B (repeats 15C): A = dln(top SO2)/dln(deep SO2) between dated deep epochs, using one cloud-top instrument per
  pair (nearest yearly mean). Classes as 15C: under 1.5 PHOTO-like, 1.5 to 3 storage-like (DRY), over 3 LIGHT-like;
  only pairs with |dln deep| >= 0.15 and deep errors below half that change are scored. DRY is supported if the
  median scored A is 1.5 to 3, disfavoured if under 1.2 or over 4. Fewer than 2 scored pairs: "not testable".
- 16C (deep SO2 trend): DRY with a constant reagent predicts deep SO2 that does not trend with cloud-top SO2 on
  less than 3 year timescales. Pearson r of ln(deep SO2) with ln(top SO2) in the same year; |r| >= 0.7 with p < 0.05
  disfavours a below-cloud driver being absent (reported, not a DRY verdict).
- 16D (solid identity, literature and chemistry): each candidate solid is scored on four registered criteria:
  (i) it forms from SO2 without using water (w <= 0); (ii) it survives 75 to 98 wt% H2SO4 at 330 to 370 K for at
  least a settling time (about 1e6 s); (iii) its reagent has a known supply at 8.4e11 cm-2 s-1 or more; (iv) it
  releases SO2 (or is destroyed) below 45 km so that deep SO2 stays at about 130 ppm. A candidate passing all four
  is "viable"; failing (i) or (ii) is "excluded"; otherwise "open". Candidates at least: CaSO3, MgSO3, ammonium
  pyrosulfite, polysulfones, elemental sulfur from SO2 + 2 CO, Claus products (S, polythionates), metal-SO2
  complexes, SO2 clathrate or adsorbate.

### Amendment 16E (2026-12-19): the 22 GHz water test with VLA data
Written before the forward model is run and before any VLA data are searched for or downloaded.
- Forward model (so2_budget/09_venus_22ghz_model.py): disk-averaged brightness temperature of Venus at 18 to 26.5 GHz
  (VLA K band), simple temperature profile, CO2 and N2 collision-induced absorption (Ho et al. 1966 form), H2O 22.235
  GHz line from the JPL catalog with a Van Vleck-Weisskopf shape and CO2 broadening, H2O continuum (Liebe MPM89 form,
  foreign term times 1 to 3 for CO2), SO2 lines from the JPL catalog. Cases: H2O 0, 30 and 60 ppm; SO2 0 and 150 ppm.
- Two signatures: (a) absolute: band-mean Tb(30 ppm) minus Tb(0); (b) spectral: the residual of Tb(30) minus Tb(0)
  after fitting a quadratic in frequency across the band (a VLA flux scale and bandpass absorb such terms).
- Precision assumed for VLA K band on Venus: absolute flux scale 3%, relative spectral shape 0.5% (conservative
  published VLA calibration levels; to be checked). Decision: if |(a)| < 3 x 3% of Tb and max|(b)| < 3 x 0.5% of Tb,
  the test is "not testable by design" and no VLA data are needed to reach that verdict. Archive data, if found,
  are then analysed only as a check of the band-shape precision, not as a water measurement.
- If either signature passes, download the VLA K-band Venus data, calibrate in CASA, fit the disk flux spectrum with
  the model (free H2O, free flux scale), and report H2O with its error. Water at 30 ppm is "consistent" if inside 2 sigma.

### Amendment 16F (2026-12-19): deep SO2 from VLA disk brightness, 2011 on
Written after the 16E model (which showed SO2 changes disk Tb by about 12% at 18 to 26 GHz) and before any VLA
archive search or download. This is a follow-up registered after a post hoc observation, and is labelled as such.
- Data: Jansky VLA (2011 on) Venus observations in any band from 4 to 26.5 GHz (C, X, Ku, K) with a flux calibrator.
  Above 26.5 GHz is excluded (H2SO4 vapour and cloud absorption grow). Pipeline-calibrated or self-calibrated data.
- Measurement: disk brightness per spectral window from a uniform limb-darkened disk model fitted to the visibilities
  (diameter from ephemeris, limb-darkening exponent free 0 to 0.5), using only baselines inside the first null.
- Retrieval: the 09 model extended to 4 to 26.5 GHz, one free constant SO2 below 48 km. Nuisances, varied on a grid and
  folded into the error: flux scale +/-3% (5% at K band), CO2 CIA coefficient +/-10%, SO2 CO2-broadening +/-30%,
  H2SO4 vapour 0 to 9 ppm below the clouds (Kolodner and Steffes form), surface emissivity 0.8 to 0.9.
- Validation first: the retrieval is applied to a published VLA disk Tb spectrum (Butler et al. 2001 or Jenkins et al.
  2002, whichever has a table) and must recover that paper's SO2 within its stated error. If it fails, stop: no 2011+
  value is reported as a measurement. A published Tb for the same epoch, if any exists, must also be reproduced by the
  calibration within 5%.
- Use: each validated, dated SO2 value (with its full error) joins the deep SO2 epochs for 16B and 16C. A value whose
  1 sigma error exceeds 50% of its value is reported but not used for 16B.

### Amendment 16F-1 (2026-12-19): validation target substitution (deviation, written before the retrieval is run)
- No per-frequency table from Butler et al. 2001 or Jenkins et al. 2002 could be retrieved. The only published VLA disk
  Tb spectrum available with errors is the Perley and Butler VLA set as compiled in Table 2 of the CLASS paper
  (Dahal et al. 2023, arXiv 2304.07367). In band (up to 26.5 GHz): 11.6 mm 477 +/- 5.5 K, 13.4 mm 496 +/- 5.8 K,
  17.1 mm 528 +/- 5.8 K, 20 mm 554 +/- 4.7 K.
- That source states no SO2 of its own. The reference SO2 is therefore the published retrievals from the same kind of
  data: Butler et al. 2001 (at most about 50 ppm below the clouds) and the CLASS fit (0.7 x a profile of 50 ppm at low
  latitudes and 150 ppm at the poles, so 35 to 105 ppm). Validation passes if the retrieved 1 sigma SO2 range overlaps
  35 to 105 ppm and the best fit has chi2 per degree of freedom below 3. Otherwise the 16F chain stops.
- H2SO4 vapour: the Kolodner and Steffes coefficients could not be retrieved. It is modelled as a slab at 40 to 48 km
  with optical depth tau22 x (nu/22 GHz)^2, tau22 from 0 to 0.03 (the nuisance range), and this form is a deviation.
- A flux scale factor common to all points is fitted with a 3% Gaussian prior.
- Post hoc sensitivity only (not part of the pass rule): a uniform temperature offset of 0 to +8 K, as in the CLASS fit.

### Amendment 17 (2026-12-19): reprocessing archived IRTF iSHELL night-side spectra for SO2 at 30 to 40 km
Written and committed before any iSHELL frame or archive file list is downloaded or opened.
- Data: public IRTF iSHELL frames in the IRSA IRTF archive with Venus as target, any program, that cover the SO2 band
  near 2.45 um on the night side. First the Marcq et al. 2021 nights (2019-01-03, 2020-08-09, 2020-08-10), then every
  other public Venus iSHELL night from 2017 to 2025 that covers the same wavelengths. Nights where the night-side slit
  position cannot be established, or where scattered day-side light exceeds 50% of the night-side continuum, are
  excluded before any SO2 fit.
- Reduction: dark and flat correction, A minus B (or sky) subtraction, order tracing and extraction, wavelength
  solution from telluric or arc lines. Spectra binned along the slit in latitude bins of about 10 deg.
- Retrieval: a line-by-line forward model of night-side thermal emission (HITRAN or HITEMP lines for CO2, CO, SO2,
  OCS and H2O; CO2 far wings and CIA scaled as one free continuum factor) through the project temperature profile,
  convolved to the instrument resolution and multiplied by a telluric transmission model. Free: constant SO2 and
  CO below 40 km, the continuum factor, a cloud transmission factor, a wavelength shift and the resolution.
  SO2 error: fit error combined with the spread over line list choice (HITRAN vs HITEMP for CO2) and a +/-30%
  change in CO2 far-wing shape.
- Validation first (stop rule): for 2019-01-03 near -12 deg latitude the pipeline must give SO2 within 25% of 160 ppm
  and within 2 combined sigma of 160 +/- 8 ppm, and CO within 15% of 27.7 ppm. If it fails, no iSHELL value is
  reported as a measurement and the chain stops. If a validated night is reproduced, the latitude trend (about +30%
  from 15S to 35N) is checked and reported, but it is not part of the stop rule.
- Use: each validated night adds one dated deep SO2 value (equatorial bins, within 30 deg) to the Amendment 16 data.
  16B and 16C are then rerun with their registered rules, unchanged. The 2019 and 2020 Marcq nights are the same
  data as the published value and do not count as a new epoch for 16B; only nights not in Marcq et al. 2021 do.
- If raw frames are proprietary, missing, or lack calibration files, the night is reported as unavailable.

### Amendment 17A (2026-12-19): fixing open choices in the Amendment 17 retrieval
Written and committed after the 2019-01-03 frames were reduced and wavelength calibrated, and before any Venus
forward model was run or any Venus line depth was fitted. Nothing below was tuned on Venus spectra.
- Line list (deviation): HITEMP files sit behind a hitran.org account login that this pipeline cannot use. The
  high-temperature CO2 list is replaced by ExoMol UCL-4000 for 12C16O2 (minor isotopologues from HITRAN 2020).
  "HITRAN vs HITEMP" in Amendment 17 becomes "HITRAN 2020 vs UCL-4000"; both use the same broadening rule
  (HITRAN CO2 self-broadening, J-dependent; UCL lines take the HITRAN mean value at their lower-state J).
- Line shape: Lorentz with a sub-Lorentzian CO2 far-wing factor chi = 1 for |dnu| <= 3 cm-1 and
  exp(-(|dnu| - 3)/b) beyond, b = 20 cm-1, cut at 25 cm-1. The +/-30% far-wing change is b = 14 and b = 26.
  Other gases: Lorentz, cut 25 cm-1. CIA: constant cross-section times density squared, scaled by the free
  continuum factor.
- Atmosphere: the project profile in so2_budget/09_venus_22ghz_model.py (735 K, 92.1 bar at 0 km). Layers
  0 to 60 km every 2 km. Clouds: a grey layer at 48 km with free transmission; no cloud emission. H2O 30 ppm,
  OCS 0.5 ppm at 33 km decreasing to 0 at 40 km (fixed). SO2 and CO constant below 40 km (free), above 40 km
  SO2 0 and CO 30 ppm. Emission angle from the frame latitude table (mu = 0.92 for frames 96 to 103).
- Telluric model: H2O, CH4, CO2 at Mauna Kea, with PWV and CH4 scale fitted once to the HR4567 spectrum and
  scaled to the Venus airmass. Fixed in the Venus fit.
- Spectral windows: trace orders k = 4 to 26 (about 4000 to 4430 cm-1), pixels 150 to 1890, pixels with telluric
  transmission below 0.3 masked. SO2 information comes from orders 4 to 12 (HITRAN SO2 lines end at 4160 cm-1).
- Scattered day-side light (exclusion test): a first fit of orders 13 to 26 only (no SO2 lines) includes an
  additive term s x telluric transmission. If s exceeds 50% of the model night-side continuum at 4250 cm-1, the
  frame group is excluded before the SO2 fit.
- Errors: fit error from the covariance scaled by reduced chi2; combined in quadrature with half the spread
  between the two line lists and half the spread between b = 14 and b = 26.

### Amendment 17B (2026-12-19): reduction fixes and remaining forward-model choices for Amendment 17
Written and committed after the telluric fit to the star HR4567 was finished (ishell/06b, 06c) and before any
Venus forward model was run or any Venus line depth was fitted. Nothing below was tuned on Venus spectra.
- Reduction fix (no Venus data used): the wavelength solution gains a common quadratic and cubic term in pixel and
  per-order quadratic deviations (06c), found from a local shift map of the star against the telluric model.
  Telluric model: 8 layers from 4.2 to 40 km, Voigt lines, H2O (2 km scale height), CH4, CO2 and N2O. Fitted to the
  star: PWV 0.813 mm, CH4 scale 0.971, CO2 scale at its 0.3 lower bound (CO2 has almost no telluric depth here),
  star FWHM 0.109 cm-1, rms 2.65%. This model, at the Venus airmass 1.234 (header TCS_AM), is fixed in the Venus fit.
- Blaze: each Venus order is divided by a smooth blaze from the star (star / convolved telluric model, median
  filter 101 px, then a 4th-degree polynomial). A free linear term per order remains (flux is not calibrated).
- Cloud transmission factor: with a free scale per order it is fully degenerate with the normalization, so it is
  not fitted (set to 1). This is a deviation from Amendment 17 and does not change line-depth information.
- Water isotopes: Venus D/H is about 120 times terrestrial, so HITRAN HDO lines (H2O isotopologue 4) are multiplied
  by 120. H2O is 30 ppm (17A).
- Broadening: CO2 lines use HITRAN self-broadening and its temperature exponent; UCL-4000 lines take the HITRAN
  mean self-broadening and exponent at their lower-state J (17A). CO, SO2, OCS and H2O use 1.3 times their HITRAN
  air-broadening (CO2 as broadener), with the HITRAN temperature exponent.
- Line lists: HITRAN 2020 12C16O2 vs UCL-4000 12C16O2 for nu >= 4000 cm-1; below 4000 cm-1 both use HITRAN
  (the UCL file used starts at 4000 cm-1). Minor isotopologues from HITRAN in both. The reported SO2 and CO are the
  mean of the two line-list fits at b = 20 cm-1. Error: fit error (largest of the two) in quadrature with half the
  line-list difference and half the b = 14 vs b = 26 difference (on the HITRAN list).
- Continuum: CO2-CO2 CIA 3.5e-8 cm-1 amagat-2, constant over the window. The free continuum factor multiplies the
  CIA and the CO2 far-wing part (|dnu| > 3 cm-1). OCS is 0.5 ppm below 33 km.
- Doppler: the free wavelength shift moves the Venus spectrum only; the telluric spectrum stays fixed.
- Scattered light: model = order scale x [V + s x T], with V the convolved night-side model normalized to 1 at its
  continuum peak near 4250 cm-1 and T the convolved telluric transmission. s > 0.5 excludes the frame group.
- Errors on the data: per-pixel errors from the extraction; fit covariance scaled by reduced chi2 (17A).

### Amendment 18 (2026-12-19): VIRTIS-H night-side spectra, January to June 2011
Written and committed before any VIRTIS-H file or archive file list is searched for, downloaded or opened.
Known before writing: the Amendment 17 line-by-line model failed on iSHELL (its 2.3 um window is far too opaque at
3990 to 4060 cm-1). So this amendment does not use an absolute retrieval. It uses a differential band-ratio method
anchored on a published VIRTIS-H value.
- Data: public Venus Express VIRTIS-H calibrated spectra (PSA) from 2011-01-01 to 2011-06-30 (test set) and from
  2006-05-01 to 2007-12-31 (reference set, the Marcq et al. 2008 period). Night side only: solar incidence > 95 deg,
  emission angle < 60 deg, latitude 50S to 50N. Spectra flagged bad in the archive are dropped. If VIRTIS-H took no
  usable night-side data in the test period, the result is "not available".
- Quality: for each set, noise = robust sd of the 2.20 to 2.27 um radiance about a straight line, per spectrum. If the
  2011 median noise is more than 3 times the reference median, the 2011 set is "not usable".
- Averaging: spectra are averaged in 10 deg latitude bins and in emission angle bins (0 to 30, 30 to 60 deg). Only
  bins present in both sets are compared.
- Indices (radiance ratios; each is a feature window over a reference window):
  SO2: 2.455 to 2.465 um over 2.440 to 2.446 um. H2O: 2.385 to 2.395 over 2.360 to 2.370 um.
  Control (CO): 2.305 to 2.320 over 2.290 to 2.300 um.
  If an index window turns out to fall off the detector range of an order, the nearest wavelengths within 0.01 um
  that stay in range are used and the shift is reported.
- Change per bin: d = ln R(2011) - ln R(reference), error from 1000 bootstrap resamples of spectra in each bin.
  Combined over bins by inverse-variance weighting.
- Conversion: d ln q = d / s, with s = d ln R / d ln q from the 08/09 forward model degraded to VIRTIS-H resolution
  (FWHM 0.0015 um near 2.4 um), at nominal SO2 130 ppm and H2O 30 ppm. Because that model failed its absolute test,
  s is given a factor 2 error (s/2 to 2s), folded into the result. SO2(2011) = 130 x exp(d/s) ppm with the Marcq 2008
  error (+/-50 ppm) and the s range combined. H2O(2011) = 31 x exp(d/s) ppm likewise (31 +/- 2, Marcq 2008).
- Validation (null test, must pass first): the same method applied to 2006 against 2007 within the reference set
  must give |d| < 2 sigma for SO2 and H2O, and the control index must give |d| < 2 sigma between 2011 and reference
  after the latitude matching. If either fails, stop: no 2011 value is reported as a measurement.
- Use: a validated SO2(2011) joins the deep SO2 epochs for 16B and 16C (registered rules unchanged), and a validated
  H2O(2011) is the first 2011+ deep water epoch for 16A. A value whose 1 sigma error exceeds 50% of its value is
  reported but not used for 16B.

### Amendment 18A (2026-12-19): VLA data selection for 16F from 2011 on
Written before any NRAO archive search or download request is made.
- Data: VLA project 21A-260 and every VLA calibration or test project (TCAL, TSKY, TDEM and similar codes) with Venus
  scans from 2011 to 2025, in bands C, X, Ku and K (4 to 26.5 GHz), plus any other public project with Venus scans in
  those bands. Downloads are requested through the NRAO archive with the user's email (approved by the user).
- Calibration: the VLA pipeline (CASA) or the archive's calibrated products, flux scale from 3C286, 3C138 or 3C48
  (Perley and Butler 2017 scale). Measurement and retrieval exactly as Amendment 16F and 16F-1 (validation already
  passed). One epoch per observing day.
- If the data are not delivered within this work session, the VLA epochs are "pending", not failed.

### Amendment 19 (2026-12-19, POST HOC): night-side radiative transfer with scattering clouds
Written after the Amendment 17 forward model failed on iSHELL 2019-01-03 (scattered-light term 0.66, reduced chi2
131, window far too opaque at 3990 to 4060 cm-1). It is labelled post hoc for that reason. It is committed before
the new model is run on any Venus spectrum and before any VIRTIS-H index is computed.
- Radiative transfer: thermal emission with multiple scattering. Two-stream fluxes (Toon et al. 1989, hemispheric
  mean for thermal sources, delta-M scaled Henyey-Greenstein phase function), then the emergent intensity at the
  observed mu by integrating the two-stream source function along the line of sight (Toon et al. 1989 source-function
  method). Layers every 2 km from 0 to 70 km. Same spectral grid and gas cross sections as 08 (17A/17B choices kept).
- Clouds: 75 wt% H2SO4 droplets, log-normal modes 1, 2, 2' and 3 with the Pollack et al. 1993 radii and widths
  (0.30 um / 1.56, 1.0 / 1.29, 1.4 / 1.23, 3.65 / 1.28) and their nominal vertical number-density profiles
  (lower haze 31 to 48 km, cloud 48 to 70 km). Mie optical properties at 2.4 um from the 75% H2SO4 refractive index
  of Palmer and Williams 1975. If a citable value cannot be found, n = 1.42 and k = 1e-3 are used, with k x 3 and
  k / 3 as a nuisance pair. One free factor scales the total cloud optical depth (replaces the grey cloud of 17A).
- Fit: as 09 (per-order linear scale, telluric fixed, Doppler shift, FWHM, continuum factor, SO2, CO free) plus
  the cloud factor. The scattered-light test is unchanged (s > 0.5 excludes the frame group).
- Validation: the Amendment 17 stop rule, unchanged (frames 96 to 103: SO2 within 25% of 160 ppm and within 2
  combined sigma of 160 +/- 8; CO within 15% of 27.7 ppm). Error budget as 17A/17B.
- Code checks done before any Venus fit, without Venus data: (a) no scattering, (b) isothermal atmosphere gives
  B(T) for any cloud, (c) zero cloud reproduces the 09 radiance within 1%. Only errors found by such checks may be
  fixed after the first Venus fit, and each fix is logged in NOTES.
- Link to Amendment 18: if this model passes validation, its d ln R / d ln q replaces the 08/09 value in the
  Amendment 18 conversion, with a factor 1.5 error. If it fails, Amendment 18 keeps the 08/09 value with a factor 2.

### Amendment 20 (2026-12-19, POST HOC): published CO2 far-wing line shape for the iSHELL retrieval
Written after Amendment 19 failed its stop rule (SO2 to 0 ppm, CO 21% high, continuum factor 1.4 in orders 13 to 26
but 0.45 in orders 4 to 26). Labelled post hoc. Committed before any new cross section is computed and before any
fit is run. This is the second model change judged on the same validation night, so a pass is weaker evidence
than a pass on an untouched night, and is labelled "validated post hoc" wherever it is used.
- Line shape for every CO2 line: Lorentz times the Perrin and Hartmann 1989 (JQSRT 42, 311) chi factor, as used for
  the 2.3 um window by Meadows and Crisp 1996 and Cotton et al. 2012: chi = 1 for |dnu| < 3 cm-1;
  exp(-B1 (|dnu| - 3)) to 30 cm-1; then exp(-27 B1 - B2 (|dnu| - 30)) to 120 cm-1; then
  exp(-27 B1 - 90 B2 - B3 (|dnu| - 120)); chi constant beyond 300 cm-1; lines cut at 500 cm-1.
  B1 = 0.0888 - 0.160 exp(-0.0041 T), B2 = 0.0526 exp(-0.00152 T), B3 = 0.0232 (cm).
- Lines: HITRAN 2020 CO2, all isotopologues, 3450 to 4950 cm-1 (so the 2.7 and 1.6 um band wings are included).
  For the UCL-4000 case, UCL lines replace HITRAN 12C16O2 lines inside 3965 to 4460 cm-1; HITRAN lines are used
  outside that range.
- Continuum: no separate CIA term (the far wings are the continuum, as in Meadows and Crisp 1996). The free
  continuum factor of 17 now scales the CO2 wing absorption beyond 3 cm-1 (registered 17 retrieval, unchanged).
- Everything else as Amendment 19 (scattering cloud, free cloud factor, telluric, orders, masks, scattered-light
  test, error budget). The +/-30% far-wing change of 17A becomes B1, B2, B3 x 0.7 and x 1.3.
- Validation: the Amendment 17 stop rule, unchanged. Added safeguard, because no second night has a published
  per-night value: the SO2 fitted from orders 4 to 8 alone and from orders 9 to 12 alone (other parameters free as in
  the full fit) must agree within 2 combined sigma. If the stop rule passes and the safeguard fails, the result is
  "not validated".
- If this fails, the iSHELL chain stops for good in this project. No further model change will be judged on
  2019-01-03.

## Amendment 21 (2026-12-19): formaldehyde production with and without nitric oxide

Question (from the user): rerun the Spacek et al. 2024 formaldehyde model with no NO. Their model code and SI are
not public to me (ACS SI returns 403), so this is my own reduced model, registered here before any run.

Model (formaldehyde/hcho_no.py). Local photochemical steady state at 60, 65 and 70 km (VIRA T and p: 263 K
0.236 bar, 243 K 0.098 bar, 230 K 0.036 bar; air is CO2), justified because the lifetimes of H, HCO, SH, HNO and
gas HCHO (seconds to days) are far shorter than vertical mixing (about a year at K = 1e4 cm2/s). Fixed gases: CO
35 ppm, H2S, O2, NO, Cl2 as grid values. Species solved: H, HCO, HCHO, SH, HNO (stiff time integration to steady
state). Reactions and rates (cm3/s; termolecular in falloff form with CO2 third-body efficiency 2.5 over N2):
- H2S + hv -> H + SH, J_H2S grid 1e-6 to 1e-3 s-1 (attenuation unknown; a free parameter)
- H + CO + M -> HCO + M, k0 = 5.3e-34 exp(-370/T), kinf = 1.96e-13 exp(-1366/T)
- HCO + M -> H + CO + M, 6.0e-11 exp(-7721/T) x 2.5
- H + H2S -> H2 + SH, 1.5e-11 exp(-850/T); H + SH -> H2 + S, 2.5e-11; SH + SH -> H2S + S, 1.5e-11
- H + HCO -> H2 + CO, 1.5e-10; HCO + HCO -> HCHO + CO, 3.0e-11; HCO + HCO -> 2CO + H2, 2.0e-11
- HCO + O2 -> HO2 + CO, 5.2e-12; H + O2 + M -> HO2 + M, k0 = 4.4e-32 (T/300)^-1.3, kinf = 7.5e-11
- HCO + NO -> HNO + CO, 1.2e-11; H + NO + M -> HNO + M, k0 = 1.34e-31 (T/300)^-1.32, kinf = 2.4e-10
- H + HNO -> H2 + NO, 3.0e-11 exp(-500/T); HNO + hv -> H + NO, J = 1e-3 s-1
- HCO + Cl2 -> HCOCl + Cl, 7.0e-12 (Cl treated as lost)
- HCHO + hv -> H + HCO (J 1.2e-5) and H2 + CO (J 1.8e-5); H + HCHO -> H2 + HCO, 2.1e-16 T^1.62 exp(-1090/T)
Rate values are standard JPL/IUPAC/Baulch values as I recall them; each is listed in the script and any I later find
to be wrong is corrected and reported as a deviation. Droplet uptake of HCHO is not in the gas model (as in the
paper's gas step); it is reported separately as the column production rate of HCHO, P_HCHO, which is the carbon
flux into the droplets if uptake wins.

Grid: H2S 1, 10, 100 ppb; J_H2S 1e-6, 1e-5, 1e-4, 1e-3; O2 0, 1, 10, 100, 300 ppb; Cl2 0 and 10 ppt; NO 0 and 5.5 ppb.

Validation (must pass before any NO = 0 result is used): Spacek et al. 2024 report that 5.5 ppb NO lowers HCHO
50 times and HCO 10 times, with HCHO 1 to 50 ppt near 60 to 70 km. The model passes if at least one grid point at
65 km gives HCHO(NO=0) in 1 to 50 ppt (or HCHO(NO=5.5) in that range), an HCHO drop of 25 to 100 times and an HCO
drop of 5 to 20 times. Passing points define the "paper-like" region. If none pass, the model is reported as
unvalidated and its NO = 0 numbers are not used.

Outputs: (1) HCHO and HCO gain from removing NO, per grid point and in the paper-like region; (2) the dependence of
that gain on O2; (3) P_HCHO (column, 60 to 70 km) with NO = 0, compared with the dye carbon flux needed:
1.25e16 to 1.9e16 C/cm2 (absorption optical depth 0.24 at 365 nm, 30,000 per M per cm, 6 to 9 C per dye) over a
droplet residence of 30 days to 1 year, that is 4e8 to 7e9 C/cm2/s at 100% yield, with 2 C delivered per HCHO
(glycolic acid from HCHO plus CO). Decision: the NO lever "closes the gap" only if P_HCHO x 2 reaches the need at
some paper-like point with O2 at or below the 300 ppb observed limit. Known gap in the comparison: whether the
paper's 0.14 mM already assumed no NO is not stated in the main text; I will report both readings.

## Amendment 22 (2026-12-19): molecular oxygen at the Venus cloud tops from the 762 nm A band in archive spectra

Question (from the user): measure O2 at 60 to 70 km. Radio data cannot do it (no O2 line in our bands; Earth's O2
is opaque at the radio lines). The O2 A band (759 to 771 nm) in sunlight reflected from the cloud tops can, if
Venus's O2 lines are shifted off Earth's by Venus's radial velocity. This is the method of Trauger and Lunine 1983
(2-sigma limit 0.3 ppm). Registered before any spectrum is downloaded or opened. Before writing this I queried
archive metadata only (target names, dates, exposure times, signal-to-noise): ESO Phase 3 holds 17 reduced ESPRESSO
spectra of Venus (programme 1102.C-0744(C), 2018-09-02 and 2018-09-03, R = 190,000, 2 to 10 s, listed S/N 59 to
177). Horizons gives Venus's radial velocity from Paranal on 2018-09-02 as -12.95 km/s and phase angle 102.6 deg.

Data. All 17 ESPRESSO products. Other archives are out of scope for this run: UVES (370 raw frames, needs a pipeline
reduction I cannot validate here), CFHT ESPaDOnS (the CADC query timed out), CRIRES+ (does not cover 762 nm). Any
later use of them is a new amendment.

Model (script oxygen_aband/o2_aband.py). Window 759.0 to 771.0 nm. For each spectrum, observed flux =
continuum polynomial x LSF convolution of [solar spectrum shifted by v_sol] x [Venus O2 transmission shifted by
v_ven] x [Earth O2 and H2O transmission at rest]. v_ven = Horizons topocentric range rate at mid-exposure;
v_sol = v_ven + Venus heliocentric range rate. Earth transmission: HITRAN 2020 16O2 A-band lines, one layer, Voigt,
fitted column scale and temperature (200 to 290 K); water as a fitted HITRAN layer if any water line falls in the
window. Solar spectrum: Kurucz 2005 flux atlas, with a fitted depth scale. LSF: Gaussian, fitted width.
Wavelength: fitted zero-point shift. Continuum: Legendre polynomial of degree 3 on each of four sub-windows.
Pixels where the Earth transmission is below 0.3 are masked. Venus O2: a single reflecting level at 70 km (VIRA,
230 K, 36 mbar), O2 uniformly mixed above at volume ratio f, two-way airmass 3.5; line widths use CO2 broadening
taken as 1.3 x the HITRAN air width. f enters linearly through the optical depth; it is fitted jointly with the
nuisance parameters, then all spectra are combined by inverse variance.

Null test (empirical noise). Refit f with the Venus template moved to trial velocities from -60 to +60 km/s in
0.5 km/s steps, excluding within 8 km/s of 0 (Earth lines) and of v_ven. sigma_emp = 1.4826 x median absolute
deviation of the combined f over the trial velocities. This noise includes telluric and solar residuals.

Validation (must pass before the f at v_ven is read). Inject Venus O2 at f = 0.1, 0.3, 1, 3 and 10 ppm at v_ven
into each real spectrum and run the full pipeline. Pass if, for every injection at or above 5 sigma_emp, the
recovered f is within 30% of the injected value and the peak of f against trial velocity is within 3 km/s of
v_ven. Also inject 1 ppm at v_ven + 25 km/s and require recovery there within 30% (if 1 ppm is above 5 sigma_emp).
If validation fails, the result is reported as undefined and f at v_ven is not read.

Decision rules (on the combined fit at v_ven, after validation passes):
- Detection: f / sigma_emp >= 5, f > 0, the velocity peak within 3 km/s of v_ven, and each night alone at >= 2 sigma
  with the same sign.
- Otherwise an upper limit: f_2sigma = max(f, 0) + 2 sigma_emp, reported for airmass 2.5 and 5 and for a
  reflecting level of 65 and 70 km as the systematic range. A limit below 0.3 ppm improves on the 1983 limit.
- Meaning for the dyes (Amendment 21): a detection above 10 ppb counts strongly against formaldehyde supplying the
  dye carbon. An upper limit above 80 ppb does not constrain the dye route.

Prediction: a non-detection with a 2-sigma limit between 0.3 and 3 ppm (the spectra total about 2.5 minutes).

### Amendment 18B (2026-12-19): deviations for the delivered 21A-260 data (written before any Venus Tb is seen)
- The NRAO delivery (request 341136917) holds four 21A-260 execution blocks as raw measurement sets: the processing
  ran import and online flagging only (casa_commands.log), with no calibration. Bands: X+Ku (2021-08-17, 48 GB),
  K (2021-08-22, 57 GB), Ka (2021-08-31, excluded by 16F) and Ku 12 to 18 GHz (2021-09-10, 14 GB).
- Calibration (deviation from "VLA pipeline or archive calibrated products"): standard VLA continuum steps in CASA
  6.7 without the pipeline package (so2_budget/13_vla_calibrate.py): channel average 16 and 10 s time average, flags
  (autocorrelations, shadowing, 10 s quack, zeros, tfcrop on calibrators), gain curve and opacity (gencal), 3C286
  Perley-Butler 2017 with the band model image, delay, bandpass and amplitude-phase gains, fluxscale to the phase
  calibrator, linear interpolation to Venus.
- Measurement as 16F (so2_budget/11_vla_disk_tb.py): Horizons angular diameter (VLA site), uniform limb-darkened
  disk, baselines inside the first null, Stokes I from RR and LL, 10% channel edges dropped, CMB occultation added.
- Retrieval as 16F/16F-1 (so2_budget/12_vla_so2_epoch.py, which reproduces the 16F validation on the published points:
  best 90 to 145 ppm against 85 to 140). Per-window error floor 1% of Tb (window-to-window calibration). Flux scale
  prior 3% for X and Ku, 5% for K, as registered.
- Order: 2021-09-10 first (it fits on the disk). The 48 and 57 GB blocks do not fit in this session's disk; they stay
  pending unless a smaller (Venus-only, averaged) product can be obtained.
- Sanity check before any Venus Tb is used: the phase calibrator's transferred flux must have a smooth spectrum
  (no spectral window more than 10% from a power-law fit). If it fails, the epoch is reported as not calibrated.

### Amendment 18C (2026-12-19, POST HOC): 2021-09-10 rerun without the satellite TV downlink windows

Written after the 18B sanity check failed on this epoch (four windows more than 10% off: spw 40, 44, 34, 10).
This is post hoc: the cause was guessed after seeing which windows failed. Any result from it is labelled post hoc
and cannot stand alone as evidence; it needs another epoch analysed under 18B to count.
- Exclusion, fixed by frequency alone: drop every Ku window whose 128 MHz band overlaps the 12.2 to 12.7 GHz
  direct-broadcast satellite downlink, a documented VLA Ku band interference source. That is spw 39, 40, 41, 42, 43.
  Spw 38 (12.01 to 12.14 GHz) and spw 44 (12.78 to 12.91 GHz) do not overlap and stay in. No other window is dropped,
  and spw 10 and 34 are not dropped, though they failed.
- Same calibration tables as 18B; the exclusion applies to the phase calibrator check and to the Venus windows alike.
- Sanity check rerun on the remaining windows: refit the power law; no window more than 10% off. If any window still
  fails, the epoch stays not calibrated, and no further window is dropped for this epoch.
- If it passes: Venus Tb (11_vla_disk_tb.py) and SO2 retrieval (12_vla_so2_epoch.py, 1% floor, 3% flux prior) on the
  remaining windows only, reported as post hoc.

## Amendment 23 (2026-12-19): is the 1978 cloud phosphorus phosphoric acid?

Question (from the user): test whether the phosphorus in the clouds is phosphoric acid (H3PO4) or its anhydrides
(P4O10, P4O6), as a carrier of the large particles in the lower cloud. Registered before any reference mass spectrum
of these species is downloaded or opened. Data: the Pioneer Venus LNMS gas samples (the same file as scripts 18 to 39)
and the instrument calibration table. What I have already seen, so the parts below are not blind to it: per-scan
P+ (30.973) and 47.000 counts in and below the cloud (scripts 18 to 26 and 37), the in-cloud PO+/P+ bounds of
script 23 (flat case, all six cloud scans: k 2.8 p 0.14, 4.0 p 0.026; SO2-like: k 2.0 p 0.025), the in-cloud P+
energy behaviour of script 21 (R30 1.12, R22 1.44, 95% 0.44 to 3.61), and the post hoc remark in NOTES.md that
LNMS P+ appears from 59.9 km while VeGa saw no P above 52 km. Nothing new is fitted in 23B and 23C; they put
registered decision rules on numbers already in hand. 23A uses reference patterns not yet seen.

Two ways a phosphoric acid droplet could reach the ion source: (i) intact vaporisation on the heated inlet (as
H3PO4, HPO3 or P4O10 vapour) and ionisation by the 70, 30 and 22 eV beam; (ii) full breakdown to P atoms on hot
surfaces (the route script 39 favours for aerosol phosphorus). Route (ii) leaves no compound signature, so this test
can only exclude or allow route (i). If route (i) fails, the verdict is "phosphoric acid not shown; any aerosol
phosphorus would have to be atomised", not "phosphoric acid excluded".

23A. Fragment pattern (script lnms_deconvolution/41_phosphoric_acid.py). Reference patterns, in this order of
preference: NIST EI (70 eV) JCAMP for phosphoric acid (CAS 7664-38-2), P4O10 (16752-60-6) and P4O6 (12440-00-5);
if NIST lacks one, a published electron-impact or Knudsen-effusion mass spectrum of that species found by a
literature search, cited and quoted in NOTES.md (recorded as a deviation). A species with no pattern found is "not
testable". For each species k70 = I(PO+, m/z 47) / I(P+, m/z 31). Using the model of script 23 unchanged (same
scans 7, 8, 10, 13 at 70 eV, 11 at 30 eV, 12 at 22 eV; same backgrounds; X >= 0 at 47), compute the joint
six-scan likelihood ratio at k70 in the 'flat' case (k_E = k70, most lenient) and the 'SO2-like' case, with
2000 toys. Verdict per species: excluded if flat-case toy p < 0.01; disfavoured if flat p < 0.05, or SO2-like
p < 0.01; allowed otherwise. Secondary (reported, not part of the verdict): predicted PO2+ (62.964) counts in the
62.994 channel (response from the calibration table) against its 95% Poisson upper limit, with the 3x rule of 10C.

23B. Energy behaviour (same script). Under route (i), P+ is a fragment that needs every P-O bond broken, so its
yield at low energy falls at least as fast as S+ from SO2 on this instrument (AE 16.3 eV; the reference in
pplus_energy.json, 'clog' entry). Expected R_E = that S+ ratio at 30 and 22 eV. One-sided p from the in-cloud
profile likelihoods in pplus_energy_o18.json (script 21, main case) at R_E. Verdict: route (i) excluded if p < 0.01
at 22 eV; disfavoured if p < 0.05 at 22 eV or at 30 eV; allowed otherwise.

23C. Height (same script). VeGa found P only at 47 to 52 km. Prediction if the P carrier is a lower-cloud
phosphoric acid particle with the VeGa profile: no net P+ in the 70 eV scans above 52 km (59.9, 58.3, 55.4 km).
Model: summed P+ counts above 52 km ~ Poisson(bP + A), bP from script 21's background (13C18O+ and CH3O+ tail
included); likelihood-ratio test of A = 0, one-sided. Verdict: "P present above 52 km at the PV entry" if p < 0.01;
"consistent with no P above 52 km" if p >= 0.05; marginal between. Also reported: net P+ per 13CO2+ above 52 km
divided by the same at 51.3 km (ratio and 95% interval). Caveats stated with the result: PV (4 N, Dec 1978) and
VeGa (1985) sampled different places and times; the inlet clogged from 50.3 km, so the lower cloud has one usable
70 eV scan.

Overall verdict. Phosphoric acid as an intact carrier of the 1978 P+ is excluded if 23A excludes every testable
species or 23B excludes route (i); supported only if 23A and 23B both allow it. 23C speaks only to the VeGa-like
height profile, not to the compound. Results go to lnms_deconvolution/NOTES.md as "Amendment 23".
