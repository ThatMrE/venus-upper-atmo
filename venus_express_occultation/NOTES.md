# Venus Express VeRa two-frequency (S/X) occultation test

Data: ESA PSA VRA volumes (closed-loop IFMS, New Norcia), NAIF VEX orbit kernels (ORVV monthly), DE405.
Scripts (run with python3 -I, data paths as arguments):
- 01_fetch.sh: download L02 Doppler + L1B carrier-level files for chosen volumes
- 02/03 survey: signal levels vs straight-line height (ICL3 = S band, ICL1/2 = X band)
- 04_invert.py: SPICE geometry, bending from X residual Doppler, Abel, p/T, defocusing, onion-peel absorptivity, joint H2SO4/SO2 solve. Use KF=1.
- 05_kf_check.py: measures the effective Doppler factor from the deep linear residual (0.94 to 0.95, so KF = 1, not 2)
- 06_lock_test.py, 07_sband_reach.py: does each band track real signal through the atmosphere
- 08_figure.py -> vex_two_frequency_test.png

Findings
- 184 of 222 occultation volumes (2006 to 2011) include S-band Doppler files.
- S-band free-space carrier is only 7 to 16 dB above its noise floor (X: 28 to 42 dB).
- In every pass checked (0076, 0152, 0203, 0277) the S-band loop loses lock 50 to 190 km
  straight-line height, i.e. with rays still above about 70 km, before the cloud deck.
  Below that, S Doppler is fill values or a constant coasting offset; S carrier is at noise.
- X-band inversion of 0203 egress validated to about 66 km: predicted defocusing matches observed
  X power loss within about 0.2 dB. Below about 62 km the retrieved ray height stalls (unphysical);
  closed-loop X is not trustworthy for absorption there with this processing.
- Result: closed-loop VeRa data cannot support an S/X H2SO4 vs SO2 separation at 35 to 55 km.
- Route that could: DSN open-loop RSR recordings with both S and X in 2007:
  NMP-0112 (25 May, S 193 MB + X 386 MB), NMP-0114 (27 May, S 3 x 438 MB + X 277 MB), NMP-0123 (9 Jun, 37 MB each).
  Offline carrier tracking of raw samples can follow S band well below closed-loop lock threshold.

## Open-loop test, NMP-0123 (DSS-43, 2007-06-09, orbit 414)
Scripts: 10_rsr_coarse.py, 11_rsr_track.py (X fine track), 12_rsr_sband_aided.py (X-aided S line search),
13_rsr_invert.py (bending inversion attempt: FAILED calibration, not used), 14_rsr_differential.py (model-free S-X),
15_model_mapping.py (altitude labels from a VIRA-like model, checked against X loss), 16_rsr_figure.py -> vex_openloop_0123.png
- X carrier 61 dB in 1 s (free), 15 mHz frequency noise. S carrier only ~12-15 dB per 1 s FFT even in free space.
- Mode switches: two-way lock lost ~1124 s (ingress), regained ~3594 s (egress). Between them, one-way (USO).
- S drifts 0.15-0.19 Hz/s relative to 3/11 x X; with that drift removed S is detected in the egress only.
- Estimator floor (no-signal test): S/Sfree = 0.034 +- 0.045 per 4 s block. Free-space per-block scatter 36%.
- S detected to ray altitude ~51 km (model); below that at the floor. X tracked to ~46 km; X shows ~5-10 dB
  more loss than model defocusing below 49 km (absorption, consistent with H2SO4 vapor below the clouds).
- Differential (S loss - X loss = A_X - A_S): 58-64 km 1.1 dB (1 sigma 0.2-1.9, includes an unknown mode/reference offset);
  52-58 km 3.0 dB (1 sigma 2.3-3.5). Expected change over that step ~0.3-1 dB (CO2 + 0.5-2 ppm vapor + SO2).
  Observed step ~1.9 dB, about 1.5 sigma high. Errors are rough (empirical scatter).
- Conclusion: first S/X differential from VeRa reaches ~52 km only. The H2SO4 vapor peak (~48 km) and SO2 layer
  (35-50 km) are not reached by S, so the gases cannot be separated with this pass. Altitudes are model-based (+-2 km).

## Stacked open-loop passes 0112 + 0123 (0114 attempted)
New scripts: 09_rsr_scan.py (native-rate quicklook), 09b_rsr_to2k.py (any RSR rate -> 2 ksps 0123 layout; folds mix and LO retunes into F1/F2;
identity-tested on 0123, corr 0.9999998), 09c_mixtrack.py (X-predicted S mix track), 17_rsr_stack.py (multi-segment stack in model ray-altitude bins),
18_expected.py (limb-path A_X - A_S from Akins 2023 laws, VIRA), 19_so2_fit.py, 20_stack_figure.py -> vex_openloop_stack.png.
12_rsr_sband_aided.py gained: off-line control windows (per-block estimator bias removal), SWIN (window half-width), XSMOOTH.
- Sign convention G=+1 measured on 0112 (S - 3/11 X smooth through a 3.7 kHz common-mode swing; G=-1 is not).
- 0112 (25 May 2007, DSS-43): S free-space 22 dB per 4 s block (10 dB better than 0123). Ingress D 15100 km, egress D 2700 km.
- Two estimator problems found and fixed:
  1) median noise estimate biases S/Sfree by +0.003 (matters at depth) -> subtract per-block off-line control.
  2) S line broadens in the atmosphere (S and X scintillate differently): +-0.6 Hz holds 25-80% of the power, +-5 Hz ~all.
     The narrow window under-reads S by 1-2 dB, mimicking X absorption. All results now use SWIN=5.
     0123's earlier +1.1/+3.0 dB was partly this artifact plus a ~1.4 dB mode/reference offset.
- Anchored stack (each segment zeroed on its own 57-80 km bins), errors inflated by sqrt(chi2/dof):
  60-64 +0.17+-0.34 | 57-60 +0.27+-0.41 | 54-57 -0.31+-0.49 | 51-54 -0.05+-0.26 | 48-51 +3.0+-0.8 | 45-48 +7.2+-1.4 | <45 +23.0+-1.7 dB
- Below 51 km: matches H2SO4 vapor absorption; straight-path fit gives a 20 ppm peak (14-25), an overestimate since the bent path is longer.
- 51-57 km: below even CO2-only expectation by ~0.5 dB (systematic floor). With 0.5 dB floor, SO2 scale s < 0.71 (2 sigma)
  of a 150 ppm (sub-cloud) / 100 ppm (57 km) profile: in-cloud SO2 depletion favoured, not yet robust.
- 0114 (27 May 2007): X fine (70 dB), but S carrier absent at the X-predicted frequency for all drifts; only a broad weak hump drifting 6 Hz/s
  ~3 kHz away. Not used.

## Bending-angle inversion and two-band split (22a, 22, 23 -> vex_bending_split.png)
- 22a_doppler_diag.py: 1 Hz one-way relativistic Doppler prediction (SSB, Sun/Venus/Earth/Moon potentials) vs observed X sky frequency.
- 0112 ingress (85 S, 22 h LST, D 16500 km): clean one-way; quadratic baseline over 300-1660 s, rms 0.05 Hz. Bending rate -33 Hz/s
  matches (f/c) v_perp^2 / D = 35 Hz/s for KF = 1. Abel T(p) within 5-20 K of VIRA at 40-50 km; atmosphere ~1.8 km lower than VIRA in altitude
  (results are binned in pressure-matched VIRA altitude).
- 0112 egress: downlink rides an uplink acquisition sweep (-55 Hz/s, accelerating, continues above the atmosphere). Not invertible without DSN ramp records.
- 0123 egress: one-way with unknown offset until ~3582 s, then sweep and two-way relock at 3594 s. No free-space one-way baseline. Not inverted.
- Absolute X absorption (0112 ingress, defocusing removed) is stable to ~0.3 dB across smoothing choices: 51-54 km 0.76, 48-51 1.41, 45-48 2.55,
  42-45 7.2 dB; below the low-latitude VIRA expectation with 150 ppm SO2 and 5-10 ppm vapor at every level (polar profile and/or SO2 depletion).
- Split fails: a common-mode defocusing error moves A_X and A_S together and is amplified 4.8x in the vapor term. Evidence of a ~1.5 dB systematic:
  +3 dB fake absorption at the cloud tops (58-62 km) and A_S = -1.65 +- 0.78 dB (unphysical) at 48-51 km, where the defocus-free A_X - A_S = 3.06 +- 0.79.
  Vapor term V at 48-51 km: -9 +- 4 (stat) +- 7 (sys) dB. No constraint.
- Needed: defocusing to ~0.3 dB, i.e. a small-D egress with clean one-way Doppler (0112/0123 egress if DSN uplink ramp files can be found), or more passes.

## Correction and multi-pass extension (uplink ramp request)

- No uplink ramp records exist for 0112, or for 0102, 0114, 0117, 0123. Every ODF Doppler record is one-way (data type 11, no transmitting station). The "uplink sweep" seen earlier was a bug.
- The bug: the RSR baseband sign. Correct is sky = K - fsub - fbb (G = -1). Checked against the ODF closed-loop X Doppler: 0.00 to 0.02 Hz sd, no time offset, including where |fbb| reaches 3.7 kHz. The old G = +1 left a 2 fbb error. That produced the sweep, the 3.7 kHz swing, the 0112 egress ramp, the 0123 "relock" and the 0.75 s offset. The earlier S-band stacks (vex_openloop_stack.png) used G = +1 and are superseded.
- S is not coherent with 3/11 X in one-way mode. Its offset drifts smoothly (0112: 1281 to 510 Hz over the pass). 26_s_native.py fits the offset as a cubic before integrating.
- S status: 0112 detected (about 25 dB per 4 s in free space). 0123 weak. 0114 not detected: 40 s incoherent sums at 6 epochs over +-10 kHz around the prediction give only noise peaks that move each time.
- X bending inversion now runs on 10 segments (25_bend_x.py, out/bend_all.npz). Polar T at 1.07 bar is 318 to 324 K, against 350 K in VIRA low latitude. Absolute A_X rises from about 1 dB at 1 bar to 9 to 16 dB at 3 bar. Below 1.5 bar this is above the CO2 + SO2 model and inside the 5 to 10 ppm H2SO4 vapor band. The defocusing systematic grows with depth.
- Two-band split, 4 segments (27_two_band_multi.py, out/two_band_multi.npz). A_X - A_S does not depend on defocusing. But A_S comes out negative in several bins, so the S free-space normalization has a bias of about 1 to 5 dB (blocks scatter 16 to 21 percent). Below 1.2 bar, S is lost on 0123 and on 0112 ingress. The best bins (0112 egress) give V = -3 +- 3 (stat) +- 7 (sys) dB. Vapor and SO2 are still not separated.
- Figure: vex_multipass_bending.png (28_multi_figure.py).

## S calibration fixed (30_two_band_v2.py, out/two_band_v2.npz, vex_multipass_bending_v2.png)

- Cause 1, S normalisation: S block power in free space scatters by 10 to 15 percent between 4 s blocks (scintillation; the radiometer noise is only about 1 percent). The old code used a median far from the limb. The fix: track the S line centre block by block (it moves within -5 to +2.5 Hz), then normalise S and X together on the 27 to 40 free-space blocks closest to the limb (phi > 0.95).
- Cause 2, X pointing: after 0112 egress, X power is about 1.4 dB low and recovers over about 100 s while S stays flat. The X beam is 3.7 times narrower than S, so this is antenna pointing. Normalising at the limb removes the part of it that is present at the limb.
- Check: above the clouds (p < 0.5 bar) A_S must be about 0. 0112 egress passes: -0.45+-0.31, 0.03+-0.36, 0.86+-0.49 dB. 0112 ingress mostly passes. 0123 fails (A_S -1.4+-0.7 at 0.1 to 0.3 bar, -5 dB at 1 bar; S block scatter 18 to 26 percent). 0123 is excluded.
- Result, 0112: a weighted fit of Delta = A_X - A_S against A_X over the egress bins gives a slope of 1.02 +- 0.13 (stat), about +-0.2 (defocus systematic on A_X). All SO2 + CO2 predicts 0.93; all H2SO4 vapor predicts 0.74. At 1.2 to 2.6 bar over the north pole, the X excess scales with frequency like SO2/CO2 rather than vapor. That is 2.2 sigma statistically, about 1.2 sigma with the systematic. A cold polar atmosphere would also raise CO2 collision-induced absorption (it goes roughly as T^-5): 30 K colder gives about 1.5 times more.
- Below 2.6 bar, S drops below 2 sigma on 0112 as well.

## CO2 temperature correction (31_model_retrievedT.py, 32_excess_figure.py, out/model_retT.npz, vex_co2_tempcorr.png)

- The absorption model is now evaluated on each segment's retrieved p(h), T(h) instead of VIRA. That covers CO2 (p^2 T^-5), the shorter limb path from the smaller scale height of colder air, and the T dependence of SO2 and vapor. Mixing-ratio profiles are placed by pressure.
- Polar segments are 25 to 30 K colder than VIRA. That raises modelled CO2 absorption by 1.3 to 1.6 times (net of the path effect); the CO2 + SO2 total goes up by about 1 dB at 2 to 2.6 bar. Mid-latitude 0123 ingress is close to VIRA, so its correction is about zero.
- After the correction, the excess at 2 to 3 bar is still 1.5 to 9 dB. The vapor peak needed to explain it (good to about +-1 to 2 ppm from the defocus systematic):
  - polar south ingress (0112, 0114, 0117): 2.5 to 3.4 ppm
  - polar north egress (0112, 0114, 0117 at 87 N): 0 to 2 ppm
  - 0102 egress (77 N), 0123 (49 S, 83 N): 4 to 8 ppm
- Consistency with the 0112 two-band result: CO2 + SO2 on retrieved T gives about 5.4 dB at about 2.2 bar, and A_X is 6.8 dB, which leaves V of about 1.4 dB (about 1.5 ppm). That predicts Delta of about 6.0 dB; 6.6 +- 1.0 dB was measured. Consistent. The earlier "SO2/CO2-like slope" therefore means cold CO2 plus SO2 dominates on that egress, with a small vapor term.
- The 1.5 bar level is inside the +-1.5 dB systematic, and the vapor term there is small, so no vapor is inferred there.

## Comparison with VeRa team results; HGA2 pointing (33_hga2_pointing.py, out/model_retT_pc.npz, vex_co2_tempcorr_pointing.png)

- PSA VRA has 352 volumes, all raw or partly processed: DSN RSR open loop only for our 5 2007 passes; IFMS closed loop (AG = carrier level in dBm at 10 Hz, D1X/D2X/D2S Doppler, ASCII TAB) for about 340 passes, 2006 to 2012. No derived T/p or H2SO4 profiles. The per-volume index is in scratchpad/vra_index.
- Oschlisniok thesis (Cologne; downloaded to scratchpad/dl_thesis_osch): in quadrature (Sun-S/C-Earth 75 to 95 deg; 2007, 2012 to 2014) VEX used HGA2 (0.3 m, X only, 8 deg beam) with no limb-tracking slews. The pointing error is about the bending angle, giving up to about 4.5 dB X loss near 42 km. Our 0112 to 0123 are at 81 to 90 deg (quadrature); 0102 is at 72 deg.
- Correction: L = 12 (bending / 8 deg)^2 dB, which is 1.5 to 4 dB at 2 to 3 bar. After it, implied vapor is: polar south 0.5 to 1.6 ppm; polar north about 0 (overcorrected, down to -1.5); 0123 2 to 5.5 ppm; 0102eg (uncorrected) 5 to 7 ppm.
- S on the HGA2 passes cannot come from HGA2, so it comes off-axis from another antenna. The S amplitude is unreliable, and the two-band results (30_two_band_v2) are void for these passes.
- Team values: mission means of 13 ppm (equator), 5 to 7 ppm (mid-latitude), 9 to 14 ppm (high latitude); north polar lowest in 2007 (column 0.51e30 vs 1.38e30 per km^2 in 2008 to 2012); 2006 single profiles 3 to 6 ppm polar, 4 to 8 ppm cold collar. Tellmann 2009: about 30 K equator-pole contrast at 1 bar, which matches our 26 to 32 K.
- Next, if wanted: IFMS closed-loop reprocessing of HGA1 passes, starting with 2007-01-03 (NMP-0081, the thesis Fig 6.3 example, 83.3 N ingress).

## IFMS closed-loop pipeline and the 2007-01-03 pass (NMP-0081)

Data: PSA VEX-V-VRA-1-2-3-NMP-0081, DATA/LEVEL1B/CLOSED_LOOP/IFMS/{AG1,AG2,DP1,DP2} (local copy in the scratchpad, dl_vex_ifms0081/). Station NN12 (New Norcia). Chains: ICL1 (AG1, AG2, D1X = RGD), ICL2 (AG1, D2X = RCD), ICL3 (AG1, D2S). X used ICL2 D2X with ICL2 AG1; S used ICL3.
The .CFG frequency keywords (uplink, transponder ratio, downlink conversion) are all "N/A in input Data" for this pass, so absolute frequency cannot be built from the label.

Scripts:
- 34_ifms_read.py IFMS_DIR CHAIN DPTYPE AGTYPE OUT: NCO frequency = d(unwrapped phase)/dt at 10 Hz; time from the ET column (ISO strings are truncated to ms). T = DOY*86400 + UTC s.
- 35_ifms_native.py IFMS_NPZ OUT: drops loop dropouts (AGC frozen for 0.9 s or more while 6 dB or more below free space, or |f - running median| > 20 Hz, widened 0.3 s), then 1 s means using the mean time of kept samples (Doppler ramps to 90 Hz/s, so bin centres bias the mean). NMIN (env, default 8) samples per second. pc = AGC power minus the noise floor.
- 22b_geom.py with station NEW_NORCIA (needs EARTHFIXEDITRF93.TF and ORVV_T19_070101000000_00097.BSP in the kernel dir; both added).
- 36_ifms_sky.py: free-space fit NCO = c0 + k(ratio - 1) gives k = +8.418389e9 Hz, rms 0.018 Hz: one-way, positive sign. sky = NCO - c0 + k.
- 25_bend_x.py: new env switches GAPAWARE=1 (time-based second difference of the detrended sky, for irregular sampling), SNRMIN (default 22), D2MAX (default 15). Defaults leave the DSN results unchanged. Run here with GAPAWARE=1 SNRMIN=10.
- 31_model_retrievedT.py on out/ifms0081/bend_0103.npz gives out/ifms0081/model_retT_0103.npz.
- 37_ifms_figure.py gives vex_ifms_0103.png.

Results:
- Ingress tangent point 86°N, LST 17.9; egress 69°S, LST 16.3. Ingress reaches h 41.2 km (3.1 bar); egress 44.2 km (2.2 bar).
- Ingress loop dropouts at about +7 s and +12 s after the straight-line limb (near 50 km): AGC frozen at -90 dBm and NCO coasting about 2 kHz off. Removed.
- Defocusing 15.5 dB near 42 km (the thesis says more than 15 dB at polar latitudes at 40 km). Total loss 27 dB at 41 km.
- T: ingress 319 K at 1.07 bar and 284 K at 0.53 bar; egress 347 and 303 K.
- Excess after CO2 + SO2 (150 ppm) on retrieved T, and the implied vapor peak:
  - ingress: 0.15 dB, 0.2 ppm (1.99 bar); 1.87 dB, 1.1 ppm (2.6 bar); 2.75 dB, 1.3 ppm (3.0 bar)
  - egress: 1.86 dB, 3.0 ppm (1.99 bar)
- Ingress excess is negative above 1.5 bar (-0.6 to -1.2 dB): the SO2 assumption is probably too high there.
- S (ICL3) free-space margin is only 8 dB and lock is lost by about -30 s, so there is no two-band test on this pass.
- The thesis distance of 8647 km equals |r| at receive time. At transmit time (light time 806 s) the spacecraft was about 6370 km from Venus centre, with D about 2000 km.

## North polar closed-loop passes, 2008 to 2012

Selection (38_screen_passes.py, 40_pass_angles.py): the volume table out of vra_index was rebuilt from label names (later volumes list .CFG, not .TAB, in the index), giving 346 volumes with X Doppler, 283 of them from 2008-2012. These were screened with New Norcia geometry every 10 s. 240 volumes have an ingress or egress at 60°N or more (out/screen_0812_sev.txt, with the Sun-Venus-Earth angle; 29 events fall in the 75-95° quadrature window, HGA2).
Batch (39_batch_ifms.sh, two xargs -P 4 runners from either end of out/np_vols.txt): download ICL2 D2X + AG1 tables into a fresh directory, run 34, 35, 22b (YEAR from the stamp), 36, 25 (GAPAWARE=1 SNRMIN=10), keep npz and log, delete tables. Kernels: dl_naif_all (links to dl_naif_vex plus 60 monthly ORVV_T19 2008-2012).
Fixes made on the way:
- 22b: the year was hard-coded as 2007. It now comes from env YEAR. Also added an up-leg ratio (ratio_up) for two-way tests; not used, since every pass fitted one-way.
- 34: later files round ET to 1 ms and write DOY without leading zeros. Doppler times now come from the 17.5 MHz NCO count, and DOY from int(float()).
- 36: free-space fit now has quadratic drift terms. Only the sign of k is used (positive on all passes), and sky = sign(k)(NCO - median) + 8.4184e9. One pass (EXT1-0151) shows a smooth Doppler misfit of plus or minus 20 Hz that the one-way and two-way models both fail. It is absorbed by the drift and the 25 baseline (rms 0.38 Hz).
- 31: segments with fewer than 10 valid levels are skipped.
- Eight volumes were rerun after the timing fix; all 240 produced segments. The free-space drift-fit rms has a median of 0.010 Hz and p90 of 0.031 Hz.
Aggregation: 41_merge_np.py gives out/ifms_np_bend.npz and out/ifms_np_meta.txt (202 segments at 60°N or more). 31 gives out/ifms_np_model.npz. 42_np_summary.py gives out/ifms_np_summary.txt and vex_ifms_northpolar_2008_2012.png. HGA2 pointing loss is removed for SVE 75-95.
Quality: 100 of 200 segments pass (T at 1.07 bar within 280-380 K and reaching 1.9 bar or more). Of the rest, 56 lose the carrier above 1.75 bar and 31 have no 1.07 bar level.
Results, polar 75°N and up, vapor peak q (mean of 2.6 and 3.0 bar where present, else 2.0 bar):
- all polar: median 3.7 ppm, IQR 2.5-4.6, n 86; HGA1 only: 3.8 (2.9-4.8), n 79
- early 2008 (Jan-Jul): 2.8, n 20; late 2008 to 2012 HGA1: 4.1, n 54; 3 Jan 2007 single profile: 1.2
- season medians range from 2.4 (Feb 2008) to 6.4 (Feb 2011), and 5.0-5.2 (Apr-Jul 2012)
- HGA2 passes (Jan 2011, Aug 2012) come out lower (0.2-3.8): the beam model probably overcorrects, as it did on the 2007 DSN north egresses.
- collar 60-75°N: median 3.1 ppm, n 14
- T(1.07 bar): polar 318-333 K (one outlier at 378 K), collar 322-340 K; VIRA is 351 K.
Thesis comparison (Oschlisniok, sec. 7.3, Fig 7.13-7.14): north polar (75-90°N) mean about 4 ppm at 40-46 km in 2006-07, and a peak of 10 ppm near 43 km from late 2008 to mid 2012. The 42-47 km column is 0.51e30 per km² in 2007 and 1.38e30 per km² from late 2008 to mid 2012. The rise is reproduced in relative terms (1.2, then 2.8, then 4.1 ppm). Absolute values here are about 2.5 times lower than the thesis peak. Candidate causes: the vapor absorption coefficients and assumed profile shape in 18_expected.py, the fixed 150 ppm SO2 (the thesis finds polar SO2 high in 2008-2011), and AGC calibration. These were not resolved.

## Offset vs the Oschlisniok thesis (scripts 43, 44)
- 43_offset_diagnostics.py: thesis method on our polar HGA1 profiles. Abel-invert tau(a) (dB, 0.1 km grid, 1 km smoothing, zeroed at the segment top) to alpha (dB/km); subtract Ho CO2 and SO2 150 ppm; divide by the H2SO4 coefficient. Output out/offset_diag.npz.
- 44_offset_figure.py: median local q vs altitude against Fig 7.14 means read by eye (+-0.5 ppm), and a censoring test. Figure: reports/vex_offset_thesis.png.
- Late 2008 to 2012 (n 88): local q 1.4 / 3.2 / 5.4 / 5.5 ppm at 47 / 46 / 45 / 44 km (n 64 / 51 / 28 / 9); thesis 2.2 / 4.0 / 6.3 / 8.6. Jan to Sep 2008: 1.0 / 2.7 / 4.3 / 4.6 vs thesis 2006-07 1.3 / 2.8 / 3.5 / 3.3. 2 km smoothing changes values by 0.3 ppm or less.
- Loss of lock: median 45.0 km; 19 of 88 reach 44 km, 3 reach 43 km. The thesis peak (10 ppm) is at 43 to 43.5 km, from open-loop data (mean reach 43 km).
- Censoring: tau at 47 km vs loss-of-lock altitude, Spearman +0.53 (p<1e-4, n 69). Wetter profiles drop out higher, so deep closed-loop levels are biased dry.
- Above 48 km local q is about -0.3 to -0.6 ppm: a small baseline offset (CO2 or zero level). Not corrected.
- Conclusion: coefficients and SO2 are not the cause. The 2.5x comes from comparing a limb-fit "peak" weighted at about 45 km with the thesis 43 km peak. At matched altitudes the values agree to within about 20%.
- UPDATE (SO2 fix): the negative q above 48 km was SO2, not CO2 (our CO2 is thesis eq 4.20a with N2 terms). 43 now retrieves SO2 per profile at 51-54 km with eq 4.20e (vapor forced to ~0 there, thesis sec 7.2), constant below 55 km; SO2MODE=fixed150 keeps the old run (out/offset_diag_fixed150.npz).
- Per-profile SO2: late median 49 ppm (IQR 16 to 96, n 86), early 2008 30 ppm (IQR -3 to 67; 25 of 120 negative). Thesis 150-180 ppm (upper limits): about 0.0015 dB/km less absorptivity at 52 km here. Unresolved.
- Local q late: 1.1 / 2.3 / 4.1 / 5.9 / 6.3 ppm at 48 / 47 / 46 / 45 / 44 km vs thesis 1.0 / 2.2 / 4.0 / 6.3 / 8.6. Early 2008: 0.8 / 1.8 / 3.3 / 4.9 / 5.1.
- 42 takes the 43 output as optional 5th arg and rescales the SO2 term per profile. Limb-fit table: Jan-Jul 2008 4.3 ppm (n 25), late HGA1 6.4 (IQR 5.1 to 8.0, n 54), all polar 5.3 (IQR 4.1 to 7.5, n 86); fixed 150 ppm gave 3.1 / 4.1 / 3.7. Figure and out/ifms_np_summary.txt regenerated.
