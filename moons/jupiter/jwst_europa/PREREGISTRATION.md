# Pre-registered test: Europa surface organics and plume water in JWST NIRSpec, with Io, Ganymede, Callisto and Enceladus as controls

Written 2027-01-02, before any JWST spectrum was downloaded or viewed. Only MAST metadata (programme IDs,
observation IDs, dates, gratings, exposure times, file sizes) had been looked at. This file is committed and pushed
before the download starts.

## 1. Data (MAST, all public, calibration level 3 combined cubes `*_s3d.fits`)

| Target | Programme / observation | Date | Gratings |
|---|---|---|---|
| Europa | 1250 o002 | 2022-11-23 | G235H, G395H |
| Enceladus | 1250 o006 | 2022-11-09 | G235H, G395H |
| Io | 1373 o016 (G140H), o024 (G395H) | 2022-11-15 | G140H, G395H |
| Ganymede | 1373 o019 | 2022-08-07 | G395H |
| Callisto | 2060 o002 | 2022-11-25 | G395H |

## 2. Shared band statistic

For a feature at centre l0 (microns) in a spectrum:
1. Recipes: half-width h in {0.010, 0.020} microns and polynomial order k in {1, 2, 3} (6 recipes).
2. Fit the polynomial over l0 +/- 0.12 microns, excluding |l - l0| < h and the masks, subtract it.
3. SNR = s * mean(residual within h) / (rms of fitted residuals / sqrt(N within h)), with s = -1 for an absorption
   feature and +1 for emission. T(l0) = max over recipes.
4. Surrogates: the same T at centres every 0.005 microns over the grating range, excluding masks and keeping only
   centres whose whole window is in the band. p = (1 + #{T_surrogate >= T(l0)}) / (1 + N_surrogates).
5. Masks (+/- 0.06 microns): 3.10 (water ice), 3.50 (H2O2), 4.27 (CO2), 4.38 (13CO2), 4.07 (SO2 on Io), the detector
   gap, every test feature, and any spectral element flagged NaN.
6. Threshold: a feature passes if p < 0.01 / (number of features in that test).
7. Injection: add a Gaussian feature (sigma = h/2) of known depth at 50 surrogate centres, rerun, and report the
   depth recovered at p < 0.01 in 50% of cases as the upper limit.

## 3. Tests

- J0a (control): Io SO 1.707 micron emission in the G140H disk spectrum. Must pass.
- J0b (control): Io SO2 4.07 micron absorption in the G395H disk spectrum (run with that mask lifted). Must pass.
- J0c (control): Europa CO2 4.27 micron absorption in the disk spectrum (mask lifted). Must pass.
- J1 (Europa organics): regions defined from the CO2 control: the 25% of on-disk spaxels with the deepest 4.27
  micron band ("CO2-rich") and the 25% with the shallowest ("CO2-poor"). Spaxels with under 50% of the median disk
  flux are off-disk. Test spectrum: CO2-rich sum divided by CO2-poor sum. Features: aromatic C-H 3.29, aliphatic C-H
  3.38 and 3.42, nitrile 4.44, CO 4.67, OCS 4.93 microns (6 features; threshold p < 0.00167), all as absorption.
- J1 controls: the same six features, same split, on Ganymede and Callisto (using their own CO2 maps), and the same
  six on the Io G395H disk spectrum. The count of passes on the controls is the empirical false-positive rate.
  A Europa pass that also passes on any control is reported as not specific to Europa.
- J2a (control): Enceladus off-disk H2O. Spectrum: sum of spaxels more than 3 spaxels from the disk centroid.
  Statistic: least-squares amplitude of the H2O nu3 emission template (below) plus a cubic continuum over
  2.60 to 2.80 microns, divided by its standard error; surrogates: the template shifted to centres over 1.75 to 2.55
  and 2.85 to 3.10 microns in 0.002 micron steps. Must pass at p < 0.01.
- Template: the J2a residual spectrum itself (after the cubic), smoothed over 2 spectral elements. If J2a fails,
  a PSG fluorescence model at the Enceladus geometry is used instead and the change is recorded.
- J2b (Europa plume): the same statistic on Europa's off-disk spectrum (spaxels more than 1.2 disk radii from the
  centroid), with the template Doppler-shifted to Europa's geocentric range rate. Limit on the production rate:
  Q_Eur = Q_Enc x (F_Eur / F_Enc) x (rho_Enc / rho_Eur) x (r_h,Eur / r_h,Enc)^2 x (Delta_Eur / Delta_Enc)^2,
  with F the 3-sigma template-amplitude limit (Europa) and measured amplitude (Enceladus), rho the aperture's mean
  projected radius in km, r_h and Delta from JPL Horizons, and Q_Enc = 300 kg/s (Villanueva et al. 2023). This
  assumes the same outflow speed and a radially expanding gas.

## 4. Changes

Any change after this commit is added as a dated amendment below, with the reason, before the affected step runs.

### Amendment 1 (2027-01-02, before any test was run)

What was seen first: the cube dimensions, wavelength ranges and the peak and size of each cube's median image, to
check the downloads. No spectrum was extracted or viewed.

1. Disk definition. "On-disk" means spaxels within the target's angular radius (JPL Horizons, as seen from JWST at
   the observation time, saved in `horizons.json`) of the centroid of the median image (pixels above 10% of the
   maximum). Reason: Io o016 was observed in eclipse, so its median image is one hot spot and the "50% of the median
   disk flux" rule in Section 3 cannot define a disk. J1 still drops on-disk spaxels below 50% of the on-disk median.
2. J2 template. The rule in Section 3 (template = the Enceladus residual spectrum itself) is circular: fitting a
   spectrum with a template built from its own noise gives a high SNR even with no signal. The stated fallback is
   used instead for both J2a and J2b: a PSG H2O fluorescence model (coma structure, 1e28 molecules/s, 50 K,
   resolving power 2700, 3 arcsec beam), generated at each target's own geometry. Configs and outputs are saved as
   `psg_config_*.txt` and `psg_h2o_*.txt`.
3. J2b 3-sigma limit. F_Eur = max(a, 0) + 3 x (standard error of a) x max(1, standard deviation of the surrogate
   SNRs), so that the limit widens if the surrogates show more scatter than the formal error.

### Amendment 2 (2027-01-02, before any test was run)

With the PSG templates of Amendment 1.2, each template already carries its own target's heliocentric and
geocentric distance, so those factors leave the J2b formula. The fitted amplitude a is the data divided by the
1e28 molecules/s model in a 3 arcsec beam, and for a radially expanding gas the signal in an aperture scales with
the aperture's angular size at fixed Q and geometry. The limit is therefore
Q_Eur = 300 kg/s x (F_Eur / F_Enc) x (theta_Enc / theta_Eur), with F the fitted amplitudes (Europa: the 3-sigma
limit of Amendment 1.3) and theta the mean angular radius (arcsec) of each off-disk aperture.

### Amendment 3 (2027-01-02): a new band test, registered after the first one failed its controls

**What I had seen.** All first-run results (J0a p = 0.76, J0b p = 0.18, J0c p = 0.26; J1 with the 3.38 micron
masking artifact; 10%-deep injected bands recovered 10% of the time), and one labelled post-hoc check (CO2 with
comparison positions restricted to 3.7 to 5.2 micron: p = 0.20). The first J1 result stays on record as failed.
This amendment replaces the band statistic for a second run. It does not change J2.

**Changes.**
1. *Solar division.* Each disk spectrum is divided by a PSG model of sunlight reflected from a surface of constant
   albedo (no atmosphere, no gas), at the target's date and geometry from `horizons.json`, at the grating's resolving
   power (2700). This removes solar lines with the right Doppler shift. If PSG will not run that model, the fallback
   is PSG's stellar spectrum shifted by the Horizons velocities. The J1 ratio spectra are divided too (the solar term
   cancels in a ratio, so this changes them only through rounding).
2. *Statistic.* At centre l0: fit the points within +/-0.06 micron by a quadratic continuum plus one Gaussian at l0
   with fixed FWHM w in {0.010, 0.020} micron. T = amplitude / its standard error (residual scatter), signed so that
   the expected sign (absorption or emission) is positive; take the larger T over the two widths.
3. *Masks.* Other listed features and gaps are masked by +/-0.03 micron (not 0.06). A centre with fewer than 30
   unmasked points in its window is "not testable": no T is computed and, if it is a test band, it is reported as
   not testable.
4. *Comparison positions.* Every 0.005 micron across the grating, excluding +/-0.03 of masks and test bands and
   windows that touch a gap. p = (1 + number of positions with T >= T0) / (1 + number of positions).
5. *Controls.* Same three as before (J0a Io SO 1.707 emission, G140H; J0b Io SO2 4.07; J0c Europa CO2 4.27); each
   must give p < 0.01. Also, on the Europa J1 ratio spectrum, a 5%-deep injected band (FWHM 0.010) must be recovered
   at p < 0.01 in at least half of 50 injections. If any control fails, J1 is reported as not validated again and
   the band work stops here.
6. *J1 rule.* Features, spectra and threshold as before (p < 0.00167). Added: a Europa band counts only if no
   control body (Ganymede, Callisto, Io) gives p < 0.01 at the same band; otherwise it is reported as a common-mode
   artifact.
