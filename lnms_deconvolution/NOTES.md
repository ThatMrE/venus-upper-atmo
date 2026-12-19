# LNMS notes

## Aerosol-pyrolysis test (06 to 08), 15 Dec 2026
Data: PDS4 pv_lnms_gas_samples gas_samples.csv (scratchpad copy). Run:
  python3 -I 06_aerosol_pyrolysis.py gas_samples.csv .   -> aerosol_pyrolysis.json
  python3 -I 07_pyrolysis_checks.py gas_samples.csv aerosol_pyrolysis.json -> aerosol_pyrolysis_checks.json
  python3 -I 08_pyrolysis_figure.py gas_samples.csv aerosol_pyrolysis.json lnms_aerosol_pyrolysis.png
Model per channel, 70 eV scans 64.2 to 32.3 km: bkg + a*CO2 + b*(excess SO2) + c*(excess H2O), all >= 0, Poisson.
Controls: O+ (15.995) goes to outside gas; SO+ (47.966) goes to released gas.
Results:
- Released gas starts at 50.3 km (H2O/CO2 x4, x13, x29 at 50.3, 49.4, 48.4 km). 51.3 km shows none.
- P+ 30.973: outside-gas model beats released-gas model by 68 log-units; 0 counts in all six clog scans;
  6 to 14 ppm of CO2 counts in cloud, 2 to 17 below; not raised at 51.3 (11 obs, 18 exp).
  At 22 eV P+/CO2 stays ~13 ppm while O+/CO2 drops 19x (7 counts only).
- Clog-released mass 34 (33.992 sum 35, 45.2 to 32.3 km) with P+ = 0: phosphine would give ~11 P+ (p 1e-5),
  or 8 with fragment ratio 25% lower (p 2e-4). So released mass-34 gas is H2S.
- 51.3 km: 33.992 obs 19 vs 10 predicted from other in-cloud scans (p 0.008); 33.966+33.992+34.005 obs 55 vs 33 (p 2e-4).
  Released-gas share at 51.3 < 1%. S+ at 51.3 is low (128 vs 192 expected); O2 normal.
- Released H2O/SO2 molar 13.5 (x2 sensitivity: 6.7 to 27; 5.5 to 9.2 if SO2 continued through 30.1/28.1 km scans).
  Predictions: 75 to 98% acid 1.1 to 2.8; 2025 composition 10.6 to 16.3. Implied acid ~30 wt% (17 to 49).
  Caveat: SO3 (80) channel zero; sulfur stuck in inlet would mimic wet aerosol. O2/SO2 molar 0.18 vs 0.5.
Sensitivity factors: 70 eV total ionization x parent fraction: H2O 2.28 x 0.74, SO2 5.9 x 0.50, O2 2.44 x 0.85 (approx.).

## Printout check of the 51.3 km scan (09_scan51_checks.py, 10_nonlinearity.py)
- Scanned printout (pspa00649_pv_lnms_data.pdf, 29 pages) matches the CSV exactly: ~576 in-cloud values on pages 2, 6-10; blanks at 55.4 and 48.4 km on the low-mass pages are blank on paper too.
- Compression: every value >= 64 is m*2^k, 32 <= m <= 63 (3471/3471); values < 64 exact. CO2 step at 51.3 km about +/-0.9%.
- Mass-34 excess at 51.3 km holds for all seven flow tracers (09).
- 51.3 km has the highest in-cloud CO2 count (1.77M, ~2x any other in-cloud 70 eV scan; only near-surface scans are higher). Many weak channels are raised; off-peak positions 9-11 amu read 70-78 vs <=16 elsewhere in cloud.
- Off-peak floor at 51.3 km = 1.38x (68%: 1.16-1.63) the linear prediction from 64.2-58.3 km. Floor ~ CO2^1.4 aloft, ~CO2^2.0 near surface.
- Mass-34 group with that factor: ref 64.2-55.4 km -> 44.6 predicted vs 55 (P 0.07; range 0.005 to 0.4); ref 64.2-58.3 km -> 55.9 vs 55 (P 0.57). 33.992 alone: excess vanishes without the 55.4 km reference.
- Reading: the 19 counts are real but their excess is consistent with an instrument background effect at high gas load. Next: full background model over the descent.

## Background model over the whole descent (11_background_model.py): corrects the section above
- LNMS had two multiplier channels read simultaneously: 1-16 amu and 15-208 amu (bundle user guide). The 9-11 amu off-peak positions are on the low-mass detector; mass 34 is on the high-mass one. The 1.38 factor from 10_nonlinearity.py does not apply to mass 34.
- Low-mass detector: off-peak / C+(12) fraction = 2.0e-4 + 3.7e-10 x CO2 above the clog (51.3 km on the line); steeper after the clog (1.8e-3 near surface). Pressure-scattering tail.
- High-mass detector: 113 empty channels sum to 39 at 51.3 km vs 14-34 above and 36 pre-launch. No floor rise.
- Leave-one-out (two nearest scans in same regime, CO2-scaled) residuals of weak high-mass channels: pooled robust sd 1.31 x Poisson (n 1421); 51.3 km 1.40, typical.
- Mass-34 group 55 vs 29.7: p 0.005 (Gaussian with null sd) to 0.03 (empirical 3-channel null; exceedances are real gas changes at 20.3, 25.9, 7.0 km).
- 32.985 (HS+/PH2+) 18 vs 5.2 (z 3.5); 18.034 66 vs 33 (z 3.7). P+ 11 obs: PH3 would give 26.5 (p 0.0006), H2S 18.4 (p 0.05).
- Reading: modest real excess, not instrumental; H2S from first droplets favoured over PH3.

## Release-term refit of the 51.3 km scan (12_h2s_release_fit.py)
- Outside gas: joint Poisson fit of reference sums (64.2-55.4 km) and 51.3 km, CO2-scaled, gas-load factor g shared by weak channels (lognormal prior sd 0.2), free for strong ones; 34S+ in 33.966 follows S+. Peak shape R 732, offset 195 ppm (script 04).
- 2 dlnL vs outside gas alone: H2S 8.8 (p 0.0015, boundary half chi-square), PH3 5.4 (p 0.01); both = H2S (PH3 adds nothing).
- H2S parent counts 13.9 (68% 10-18, 95% 6-22). PH3 95% upper limit with H2S free: 11.
- Water release at 51.3 km (18.010+18.034): 435 +/- 140 counts. Clog ratio: 3.2e-3 mass-34 group counts per released water count. Tied H2S = 0.6 counts, no improvement (2 dlnL 0.7).
- Needed release is ~22x richer in H2S than the clog; molar H2S/H2O ~0.02 (factor 2).
- Reading: excess is H2S, either early desorption of dissolved/adsorbed H2S from first droplets, or a real ambient rise. The baseline from scans above is unresolved between PH3 and H2S.

## H2S-equivalent profile vs the 2025 reanalysis (13_h2s_mixing_ratio.py, 14_h2s_profile_figure.py)
- Source: Mogul et al. 2025 JGR Planets (10.1029/2024JE008582), section on sulfides: preliminary H2S about 14 to 600 ppm (about 17 to 2,000 counts) rising toward the surface; read as released from decomposing aerosol in the inlet. No point-by-point profile given.
- Conversion: (33.992+34.005 - bk)/1.86 parent share, x (3.5*0.77)/(4.5*0.54)*0.965 / CO2 counts. Matches the 2025 high-end pair (implied 0.53-0.65 vs 0.58 here); low-end pair implies ~2.5x higher.
- Profile (ppm H2S-eq): 59.9-55.4 km 4-6; 51.3 km 12.9 (10.8-15.3); clog 50.3/49.4/48.4: 15/10/4; after clog 25.9-23.0: 38-50; near surface ~1000.
- Refit excess 8.4 ppm (95% 3.6-13.3) on 5.2 ppm baseline.
- Shape supports an outside-gas step (mass 34 follows CO2 throughput, not water, through the clog onset; 51.3 km ~2x a smooth curve). Size does not: models ~32 ppb at 47 km (Krasnopolsky EPSC 2013), cloud-top limit 23 ppb. Reading: in-cloud mass 34 is mostly not ambient H2S; likely sulfur gas made in the inlet.

## P+ overlap with 15NO+ and CF+ (15_pplus_overlap.py)
- 15NO+ excluded: 29.997 is explained by C18O+; even all-NO gives 15NO+ <= 1.4 of 11 counts in 30.973 at 51.3 km.
- CF+ unlikely: if 31.006 were all CF+, partners missing: CF2+/CF+ < 0.35, C2F3+/CF+ < 0.20, C2F4+/CF+ < 0.12 (95%). No channel at CF3+ 69.00.
- Decomposition (eps, R interpolated to 31 from calibration at 15 and 40 amu): neighbour tail share of in-cloud 30.973: 15NO 79%, CF 54%, HNO 24%, CH3O 6%.
- Model-free: below-cloud 30.973/31.006 = 0.219 bounds the tail ratio; in cloud 27 vs tail <= 9.6 -> excess >= 17.4 (p 3e-6); 51.3 km 11 vs <= 5.7 (p 0.03).
- P+ peak >= 17.8 vs mass-34 parent 30.8 in cloud: ratio >= 0.58 vs 0.32 for PH3 (chance ~0.07). Too strong for a PH3 fragment alone.
- Corrects earlier "P+ shows no cloud-layer signal". 2025 paper (Sec 4.3.2): P+ <= 8 counts in clouds, none in clog, <= 30 below 25 km.

## Identity of the 31.006 ion (16_ion_31006.py)
- Mass constraint from below-cloud 30.973/31.006 = 0.219 (509/2321): neighbour mass >= ~31.003. Allowed fraction of draws: 15NO+ 7%, CF+ 20%, SiH3+ 32%, HNO+ 72%, CH3O+ 99%.
- Best tracer C2H5+ (29.039): ratio cloud 0.024, clog 0.032, below 0.056 (within 2.3x), scatter 0.21 below. CO2 changes 5x; water/SO2/HF+ 10-50x.
- Steps 17 -> 46 counts between 20.3 and 19.1 km at constant CO2, then 110-160; rises 4x per CO2 at 50.3 km (clog onset, warm inlet). Inlet organic outgassing -> CH3O+/CH2OH+ most likely.
- Consequence: tail into 30.973 ~3%; below-cloud 30.973 is also a real ion. P+-position ion follows CO2 (scatter 0.22 below), ~8 ppm of CO2 counts in cloud, ~13 below, zero in clog. Real at all altitudes, not cloud-specific; supersedes the "below the clouds mostly neighbour tail" wording.

## Joint P+ / mass-34 fit with the instrument's own fragment ratios (17_instrument_fragments.py)
- Instrument/NIST at 70 eV (peak amplitudes, per-scan responses): OH+/H2O+ 1.08, SO+/SO2+ 1.17, S+/SO2+ 0.86, O+/CO2+ 1.70 (CO2+ read 1.14x low by 13CO2 check), HS+/H2S+ 0.89 (clog release, 0.37 vs 0.42; 68% 0.25 to 0.55).
- Law: inst/NIST = (m_f/m_p)^-0.24 +/- 0.28, molecule scatter 19%. PH3 instrument ratios: P+ 0.33 (90% 0.22 to 0.49), PH+ 0.13, PH2+ 0.33.
- In-cloud pooled: needed P+/PH3+ 0.61; chance PH3 alone 0.094.
- 51.3 km refit: NIST 2dlnL(H2S vs PH3) 3.46, PH3 < 11.4; instrument central 2.99, < 12.5; PH3-favourable end 0.63, < 20.2. The single scan does not separate the gases within instrument-ratio uncertainty.
- Low energy: fragment ratio at 22 eV / 70 eV: O+/CO2+ 0.02 to 0.04, OH+/H2O+ ~0, S+/SO2+ 0.23, SO+/SO2+ 0.67. At 52.7 km (22 eV) P+ 7, mass-34 group 8: p(PH3) 0.040 with no fall, 0.019 with SO+-like fall, 0.0047 with S+-like fall. P+/CO2+ 13.4 ppm at 22 eV vs 8.1 at 70 eV: parent-like.
- Fisher combination with in-cloud test (approximate): 0.025 (no fall), 0.004 (S+-like fall).
- Runtime about 12 min (part 3 profiles).

## P+-position ion from its 30 and 22 eV behaviour (18_pplus_energy.py)
- Yield ratio R(E) = (ion/CO2)_E / (ion/CO2)_70, CO2 from 13CO2+ (44.991), Poisson profile likelihood, background + CH3O+ tail (per-scan mass scale).
- In cloud (70 eV 59.9 to 51.3; 30 eV 54.0; 22 eV 52.7): R30 1.02 (95% 0.42 to 2.14), R22 1.18 (0.39 to 2.75). Parent-like.
- Below clouds (70 eV 12.2 to 6.2; 30 eV 9.1; 22 eV 8.2): R30 0.32 (0 to 0.86), R22 0 (< 0.20); 0 counts at 8.2 km vs ~14 expected. Fragment-like.
- Equal R22 in and below clouds: 2dlnL 10.7, p 0.001. Robust to tail x0, x0.5, x1.
- References: parents R22 0.70 to 1.10; SO+/SO2+ 0.67; S+/SO2+ 0.23; OH+/H2O+ 0.00 to 0.15; O+/CO2+ 0.04; CO2++ and Xe++ (raw, internal standard) ~0 at 30 and 22 eV.
- Singly charged (R30 too high for doubly). Only P+ (30.974) or 30SiH+ (30.982) fit; 30SiH+ would need hundreds of 28Si counts in 31.006. So phosphorus.
- P+ from PH3 appearance energy 17.2 eV (Innsbruck PH3/PD3 electron-impact study); thermochemical minimum 16.0 eV (P+ + H2 + H).
- Phosphine-fragment expectation R22: 0.25 (S+-like x max parent rise) -> in-cloud one-sided p 0.006; most generous 0.73 (SO+-like) -> 0.18. Fisher with in-cloud strength test 0.094: 0.005 / 0.08.
- Parent-like P+ needs free P atoms (IE 10.49 eV); P2, PO, PN, PCl3 break at 15.5 to 17 eV or more. Possible route: P gas or deposit cracked on the hot filament (would also deplete PH3+, raising P+/mass 34). Lab test with a hot-filament source needed.
- Partner channels: 47.000 is 13C16O18O+, not PO+; 62.994 does not follow P+; SiH+ region swamped by 13CO+.

## Script 19: filament-cracking check (19_filament_cracking.py -> filament_cracking.json)
- H2S control below clouds: HS+/H2S+ 0.372 at 70 eV (clog 0.37); falls to 0.89 (30 eV) and 0.61 (22 eV). No cracking.
- Hydride parent rise (H2S+ per CO2): 1.29 at 30 eV, 2.35 at 22 eV. Script 18 wrongly used a flat parent (about 1.1).
- Corrected phosphine-fragment test: in cloud p 0.05 (30 eV) / 0.07 (22 eV), steep case 0.021, gentle >0.25. Below cloud still p 0.001.
- In-cloud PH2+/HS+ (32.985) R22 0.17 (fragment-like, p 0.0004 vs hydride). PH+ position mostly O2+ tail.
- In-cloud mass-34 group R30 0.17, R22 0.53 vs hydride 1.29/2.35 (p 1e-9, 3e-8; without 51.3 km 4e-5, 8e-4).

## Script 20: oxygen ions and P-O carriers (20_po_oxygen.py -> po_oxygen.json)
- 13C18O+ predicted from 13CO+ (28.997 at 70 eV; O+-like fall-off at low energy) x 18O/16O. Check: 12C16O18O+/13CO2+ at 0.95 of prediction.
- In cloud 70 eV: 13C18O+ gives 25.4 of 44 counts at 31.006 and 5.6 of 27 at 30.973. 14N17O+ under 1. HC18O+ dropped (29.003 not a clean HCO+ channel).
- P+ net: cloud 20.4 / 7.6 / 5.9 (70/30/22 eV); below 319 / 4.3 / -4.9. Needed P+/PH3+ in cloud 0.74.
- Cloud PO+/P+ <= 2.8 (95%); POCl3 4.0 p 0.004; SO2 analogue 6.4 p 1.5e-6; 1.0 allowed (p 0.59). Heavy P-O ions <= 0.03 to 0.55 x P+.
- Below cloud: 47 excess vs P+ r 0.65; PO+/P+ allowed up to about 6; at 22 eV 47 excess R 1.44 while P+ is 0.

## Script 21: 22 eV test with 13C18O+ removed (21_pplus_energy_o18.py -> pplus_energy_o18.json)
- In cloud: 70 eV net 20.4 (13C18O+ and 14N17O+ 5.8 of 6.6 background). R30 1.12 (95% 0.41 to 2.68), R22 1.44 (0.44 to 3.61). Script 18: 1.02, 1.18.
- Below clouds: R30 0.31 (0 to 0.90), R22 0 (<0.22). Equal R22 in and below: p 0.001.
- Phosphine fragment (script 19 expectation): cloud typical p 0.051 (30 eV), 0.047 (22 eV), combined (Fisher) 0.017; steep 0.015; gentle 0.42. Below: 0.0015 typical, 5.5e-7 gentle.
- Robustness, 13C18O+ x0 to 1.5 and CH3O+ tail x0 to 1: cloud R22 1.18 to 1.80, phosphine p 0.010 to 0.073, equal-R22 p 2.5e-5 to 0.0012.

## Script 22: same-scan mass-34 parent test (22_mass34_parent.py -> mass34_parent.json; runtime about 15 min, mostly toys)
- H0: all net P+ (script 21 background) is phosphine; P+/PH3+ at E = 0.33 (or 0.49) x fragment drop (script 19 expectation / H2S+ rise). Mass 34 bounds PH3+ from above (any excess allowed).
- In cloud, mass 34 summed: 30 eV needs 36 to 137 PH3+ counts vs 4.2 net (toys p 0.001 to 0.002); 22 eV needs 44 to 284 vs 8.2 (toys 0.001 to 0.006). Joint 30+22: toys <= 0.001 (toy floor) in every case.
- 70 eV in cloud summed: needs 90 to 134 vs 77; toys 0.015 (median ratio) to 0.07 (90% high).
- Channel-by-channel version stronger (70 eV p 0.001 to 0.004) but depends on peak shape; not quoted.
- 95% upper phosphine share of low-energy P+: about 7 to 8% (typical fall), 27 to 36% (gentlest fall, high ratio).
- Below clouds: mass 34 has thousands of counts, no constraint.

## Script 23: same-scan PO+ test for P-O carriers (23_po_parent.py -> po_parent.json)
- Per scan: P+ ~ Pois(bP + A rP); 47.000 ~ Pois(CO2 isotopologues + kE A rPO + X), X >= 0. kE = k70 (flat) or k70 x SO+/S+ rise (2.56 at 30, 2.97 at 22 eV).
- 47.000 excess in cloud: 70 eV 16.2, 30 eV 1.0, 22 eV -0.2.
- Toy-calibrated p (asymptotic overstates at 70 eV): 70 eV alone k 2.8 0.35, 4.0 0.12, 5.0 0.043, 6.4 0.013.
- 30+22 eV: flat k70 max about 2.6 (k 2.8 toys 0.079); SO2-like k70 max about 1 (k 1.0 0.076, k 2.0 0.002).
- All six cloud scans: flat k 2.8 0.14, 4.0 0.026, 6.4 0.0005; SO2-like k 2.0 0.025, 2.8 0.0035, 4.0 0.0015.
- Correction: script 20's in-cloud limit (k <= 2.8, POCl3 p 0.004, SO2 1.5e-6) fixed the P+ amplitude; superseded.
- Below clouds: 47 excess hundreds of counts, k70 up to about 16 allowed.

## Script 24: same-scan PO+ test below the clouds at 70 eV (24_po_below.py -> po_below.json)
- 20 scans, 23.0 to 0.9 km. Bound with X >= 0 per scan, toys: k 8 p 0.098, 9 0.073, 10 0.025 -> PO+/P+ <= about 9.5.
- Limiting scans 19.1 to 23.0 km (P+ present, 47 excess small): alone k 6 0.16, 8 0.028 -> about 7.5. 12.2 to 6.2 km: no bound to 12. 4.5 to 0.9 km: k 12 0.044.
- Estimate is tracer-dependent: rest of 47 = CO2, 62.994 or SO+ -> k about 11 (at grid edge); rest = H2O -> k 0. Not a measurement.
- CCl+ (46.9685) degenerate with PO+; 37Cl check in 48.974 fails (2815-count unrelated excess, r 0.07 with 47 excess).
- Subset bounds run with scratchpad helper po_below_sub.py (2000 toys).

## Script 25 and 25b: PO+ test with water as tracer (25_po_water.py -> po_water.json; 25b_po_water_k0.py -> po_water_k0.json)
- Vectorised fit with analytic gradients and tracer rescaling. Script 24's "water gives k = 0" was an optimiser failure (unscaled H2O counts); superseded.
- Below clouds, 20 scans: k_hat CO2+H2O 8.37 (k=0 costs 15.5, toys p 0.007); +62.994 4.97 (6.7, p 0.037); +SO+ 8.38 (14.8, p 0.007). CO2-only family 10.8 to 11.8.
- Below-cloud upper limits with water: toys p 0.15 to 0.22 up to k 12; no ceiling.
- In cloud, 4 scans: k_hat 1.32 for every tracer; k=0 costs 0.4. Water: k 4 p 0.10, 5 0.04, 6 0.025; +SO+: 0.13 to 0.15 at 4 to 6.
- Tension: 22 eV 47 excess R 1.44 at 8.2 km while P+ R22 < 0.22; a PO+ half-share would need the rest to rise about 3x. Not yet quantified.

## Script 26: joint 70 + 22 eV PO+ fit near 8 km (26_po_joint22.py; po_joint22_partial.log, 17 of 18 cases; rerun completes all 18, po_joint22.json)
- 22 eV scan 40 (8.2 km): P+ 0 (bg 5.2); 47.000 200 (CO2 pred 36.4, excess 163.6). H2O per CO2 at 22 eV about 0.81 of the 70 eV neighbours; 47 excess about 1.4.
- Rest cases: 'water' (rest follows H2O counts measured in scan 40 plus CO2-like part <= 1.1), <= 1.1, <= 2.35. PO+ cases: coupled SO2-like (RPO <= 2.97 RP), SO+-like (<= 0.67), parent-like (<= 1.1).
- Five scans 12.2 to 6.2 km: k_hat 0 in all 9. SO+-like with water or 1.1 rest: k <= about 1 (k 1 costs 2.0). Coupled with water/1.1: k 1 to 4 cost 4.4 to 7.7, but large k not excluded (profile falls to 2.6 at 15). Hydride rest: k up to 6 to 8. Parent-like: no limit.
- All 20 scans: coupled water 10.8 (k0 cost 21.8), coupled 1.1 8.7 (8.1), coupled 2.35 6.0 (14.1), SO+-like 2.35 7.3 (15.3), parent water 11.9 (23.2), parent 1.1 7.7 (9.9); toys p 0.01 to 0.02 (toy floor 0.01, 100 toys). SO+-like water 0 (k <= about 0.5); SO+-like 1.1 4.4 but k0 costs 0.2.
- First run had non-monotonic profiles from poor scaling; rescaled to order 1, Powell polish, forward and backward profile sweeps. Some profiles still bimodal.
- Run stopped at the 60 min limit before 'all 20 | parent-like | 2.35'; json not written.
- Rerun 2026-12-19 (unchanged code, single-thread BLAS, 4010 s): first 17 lines identical; 18th case 'all 20 | parent-like | 2.35':
  k 8.36, k0 costs 15.5, toys p 0.010 (floor), 95% upper about 10. Same group as above. json now written (po_joint22.json).
  Likely cause of the first overrun: BLAS thread oversubscription.

## Script 27: identity of the 47.000 excess below the clouds (27_mass47_identity.py -> mass47_identity.json)
- NIST spectra in scratchpad dl_nist_m47 (methanethiol, DMS, ethanethiol, DMDS, chloromethane, formic acid, OCS); HNO3 and HONO not in NIST.
- Energy (9.1 / 8.2 km vs 12.2 to 6.2 km): 47 excess R30 1.30 (1.10 to 1.49), R22 1.49 (1.26 to 1.78). H2S+ 1.35 / 2.42; H2O+ 0.72 / 0.89; C2H5+ 1.06 / 1.39; OCS+ 1.66 / 1.78; SO2+ 1.55 / 1.21.
- "Rises at low energy" means low threshold relative to CO2 (IE 13.8), not only hydrides; earlier wording corrected.
- Tracking (log-ratio scatter, 20 scans): CH3O+ 0.31, H2O 0.32, H2S 0.35, C2H5+ 0.41; OCS 0.62, CO2 0.66, SO2 0.66.
- Excluded: CH3Cl (m/z 50 needs 40832 vs room 9381), HONO (NO+ needs 3063 vs 2212), formic acid (no 47), DMS (H3S+ 990 vs 653). Ethanethiol: m/z 62 short in 6 lowest scans (at most about 2/3).
- Methanethiol: 47.966 fit (free SO+/SO2+ 0.587) wants m/z 48 at 0.48 per 47 (zero p 0.021; 0.90 p 0.042); 47.966 rest falls at 22 eV (R22 0, < 0.61). Disfavoured.
- 45.995 companion checks unusable: channel model off by -0.8% (about 1000 counts), larger than the needed CH2S+.
- SO+/SO2+ in the clog scans scatters 0.50 to 0.69, so the 47.966 room is uncertain by about 800 counts; part D fits the ratio instead.

## Script 28: mass-47 excess as a mix of sulfur organics
- Usage: python3 -I 28_sulfur_organic_mix.py gas_samples.csv calibration_fits.csv outdir nist_dir [ntoys, default 50] -> sulfur_organic_mix.json. Runtime about 50 s.
- Model over the 20 scans at 70 eV: 47.000 = CO2 isotopologues + a_i CH3S+ (a_i free per scan); 47.966 = background + rho SO2+ (rho free) + a_i f48 CH4S+; ceilings (only a shortfall costs) at 61.977, 60.968, 35.005, 78.924, 93.920, 29.039 (ethanethiol only), 33.992. Companion ratios from NIST per m/z 47.
- Shares on a simplex grid (step 0.05 forced; 0.1 with a 'none' share). Free reference fit: f48 free, no other companions; f48 0.59.
- Forced best: methanethiol 0.65, ethanethiol 0.35 (DMS interchangeable), rho 0.576; 2dlnL vs free 0.0; toys (50) p 0.92. 95% ranges: MeSH 0.30 to 1.00, DMS 0 to 0.50, EtSH 0 to 0.70, DMDS 0 (needs m/z 94 at 5.2 per 47; 93.920 holds 83 counts total). Alone: MeSH +1.7, DMS +161, EtSH +65, DMDS +3608.
- With 'none': none share 0 to 0.80; companions do not require sulfur organics.
- rho held fixed: 0.50 -> f48 1.35; 0.55 -> 0.85; 0.60 -> 0.35; 0.65 and 0.69 -> 0. The methanethiol signal exists only if SO+/SO2+ (pure SO2, 70 eV) < ~0.62.
- 22 eV (scan 40): 47.966 296 counts vs SO+ 376 at the 70 eV ratio, so SO+/SO2+ must fall by >= 0.79 at 22 eV. Script 27's "47.966 rest R22 0" assumed no fall and is withdrawn. At fall 0.67: mix flat p 0.48, MeSH alone with parent rising 1.6x p 0.0002; at fall <= 0.5 all fit. Not decisive without a lab SO+/SO2+ calibration.
- Report: new sub-bullet after the script 27 bullet; script 27 22 eV clause withdrawn; lab gaps row added.

## Script 29: published SO+/SO2+ fall, and DMSO
- Usage: python3 -I 29_so_fall_dmso.py gas_samples.csv calibration_fits.csv 28_sulfur_organic_mix.py nist_m47_dir dmso_jdx > so_fall_dmso.log (seconds). Reuses script 28's setup by exec of its top part.
- Lindsay et al. 1996 (JGR 101, 21151; doi 10.1029/96JE02264; Rice data page table): SO+/SO2+ 0.019 at 15 eV, 0.271 at 20, 0.630 at 25, 0.800 at 30, 0.82 at 70 (interp). Fall vs 70 eV: 0.50 at 22 eV, 0.97 at 30 eV. NIST 70 eV spectrum (no. 191): 48/64 = 0.493. LNMS about 0.58. Absolute ratio is collection dependent.
- Scan 39 (30 eV) allows SO+ fall <= 0.91 (rho 0.576), so effective energy >= 1.5 eV below nominal on the Lindsay curve. Offsets 0 to 4 eV: implied m/z 48 per 47 is 0 to 0.81 at 30 eV and 1.40 to 2.88 at 22 eV. Script 28's "fall 0.67" reference is not supported by the published curve (which gives 0.21 to 0.50).
- DMSO (NIST C67685) per m/z 47: 63 10.1, 78 7.7, 61 1.71, 62 1.08, 48 0.91, 35 0.62. 62.994 (CH3SO+ 62.990, resp 0.98) needs 29,921 vs 7,131 above background; 19 of 20 scans short; corr with 47 excess 0.11. Also short at 35.005 and 60.968. DMSO <= about 25% overall, about 12% near the surface. 78.053 unusable (large unrelated signal).

## Script 30: DMSO as a solvent, and apparent water
- Usage: python3 -I 30_dmso_solvent_water.py gas_samples.csv calibration_fits.csv 28_sulfur_organic_mix.py nist_m47_dir dmso_jdx outdir > dmso_solvent_water.log. Output dmso_solvent_water.json.
- Assumptions: 70 eV total cross sections CO2 3.52, H2O 2.28, SO2 4.1, DMSO 8 to 12 (no measurement; 1e-16 cm2). Ion-current shares CO2+ 0.77, H2O+ 0.79, SO2+ 0.48, DMSO m/z 63 0.289 (NIST). CO2+ from 44.991 / 0.0120. Mass-dependent transmission not modelled (factor about 2).
- In-cloud (64.2 to 51.3 km): m/z 63 raw 1, background 2.0. DMSO < 0.61 to 0.91 ppm (95%).
- Clog (50.3 to 32.3 km): DMSO/SO2 < 0.0034 to 0.0050 (95%). m/z 63/78 counts 0.025 against 1.57 for DMSO; DMSO could give at most 10 of the 639 m/z 78 counts.
- Apparent water (cross-section scaled): 370 to 880 ppm at 59.9 to 51.3 km; 6,000 to 52,000 ppm below the clouds, peak near 10 km. Clog ratios are not mixing ratios (CO2 throttled). Literature gas: about 30 ppm below the clouds (Marcq et al. 2018). So LNMS water is inlet water from acid and hydrates.

## Amendments 6A and 7 (2026-12-16): is the "FeO" at mass 72 real, an instrument artifact, or a measurement artifact?

### 6A result (31_feo_vs_cl2.py, feo_vs_cl2.json)
R = counts(69.971) / counts(71.973) below 23 km = 0.275 (95%: 0.221 to 0.335). FeO predicts 0.064, Cl2 1.56.
Verdict by the rule: mixed. If only FeO and Cl2 contribute, Cl2 is 14% (11 to 18%) of mass 72.
No 37Cl2 channel (73.93) exists, so a third isotope check is not possible.

### Amendment 7 (32_artifact_tests.py, artifact_tests.json); rules written after a first look at the counts
| Test | Kind | Result | Verdict by rule |
|---|---|---|---|
| 7A ratio constant? | measurement | chi2 32.9 / 19 dof, p = 0.025; slope p = 0.023 | constant within counting noise (p > 0.01; marginal) |
| 7B background choice | measurement | R 0.256 to 0.292 for 4 other backgrounds | robust |
| 7C pressure scaling | instrument | n72/CO2 CV 0.74; n72 peaks at 13.3 km (51.5), falls to 9.5 at 0.9 km; CO2 rises monotonically | transient tied to an inlet event |
| 7D hardware Cr (51.980) | instrument | rho(52, 72) 0.92, rho(52, HCl) -0.09 | "hardware Cr indicated" (see below: likely not Cr) |
| 7E crosstalk | instrument | 77.040 and 77.916 track n72 with CV 0.27 to 0.28 | "crosstalk candidate" (see below: co-released fragments, not crosstalk) |

Measurement error is ruled out: the ratio does not depend on the background choice and the scatter is
consistent with counting noise. The signal is not ambient gas and not a pressure-scaled ion-source background:
it appears only after the clogged inlet clears (about 25 km), peaks at 13 to 15 km and decays toward the surface.

### Post hoc (33_posthoc_tracers.py, posthoc_tracers.json; not pre-registered)
The 7D and 7E hits share one cause. A large transient at 78.053 (30,000 counts at 13.3 km) has the same shape.
Its companions at 77.040, 62.994 and 51.980 match the benzene electron-impact pattern (NIST MSDC 114388):
observed/NIST fragment ratios 0.48 (m/z 52), 0.45 (63), 0.67 (77). Channel 78.053 sits 0.006 amu from C6H6+.
- n72 tracks 78.053 with Spearman 0.95 and a near-constant ratio 0.0013 (CV 0.21).
- n72 does NOT track 54.004 (Mogul's 54Fe+): Spearman 0.28, ratio CV 0.89. 54.004 stays flat at about 90 counts
  below 10 km while n72 falls fivefold. If both were Fe, their shapes should match.
- 51.980 is then more likely C4H4+ (a benzene fragment) than 52Cr+. Read as Cr it would give Cr/Fe near 2,
  not the 0.25 of stainless steel.
- NIST lists no m/z 72 for benzene, but its table stops at 0.47% of m/z 78. The 0.13% seen here is below that
  floor, so C6+ from benzene at mass 72 is neither confirmed nor excluded by the reference.
Interpretation: most of the mass-72 counts follow a benzene-like transient released when the inlet cleared, not
the 54Fe channel. This weakens the 56FeO+ assignment at mass 72 more than the chlorine test did. Whether the
benzene-like species came from the captured cloud droplet or from the instrument (heated inlet outgassing)
cannot be decided from these data. A next test: a 70 eV benzene spectrum on a magnetic-sector instrument with
the m/z 72 and 70 abundances measured below 0.5%.

## Amendment 8 (2026-12-16): benzene across the datasets
Scripts: lnms_deconvolution/34_benzene.py (benzene_lnms.json), venus_uv_osso/14_spicav_benzene.py
(benzene_spicav.json), venus_express_soir/soir_benzene.py (benzene_soir.json).
References: NIST MSDC 114388 (EI pattern); UV Dawes et al. 2017, 298 K (MPI-Mainz atlas); IR HITRAN2012 C6H6_IR08.xsc
(Sharpe/Rinsland PNNL), 298 K, peak 2.15e-19 cm2 at 3047.2 cm-1.

| Test | Result | Verdict by rule |
|---|---|---|
| 8A fragments (70 eV, 21 scans) | 77/78 = 0.19 (NIST 0.28, CV 0.06); 63/78 0.019 (NIST 0.050, CV 0.15); 52, 51, 50 at 0.06 to 0.15 of NIST, CV 0.56 to 0.63 | benzene pattern not consistent (2 of 5 pass) |
| 8A low energy | 77/78 at 22 eV 0.125 vs 0.195 at 70 eV (lower); at 30 eV 0.189 vs 0.173 (higher) | not consistent |
| 8B source | 78/CO2: above cloud 6.4e-6; clogged inlet 8.4e-3; after clearing 1.1e-2 | inlet source |
| 8C release | onset at 25.9 km, ambient 526 K (253 C); peak at 14.5 km, 617 K (344 C) | descriptive |
| 8D ambient limit above cloud | < 4.4 ppm (95%), rough sensitivity scaling | upper limit |
| 8E SPICAV 235-265 nm, 26 orbits, 2511 spectra | vertical column (1.5 +- 0.6)e15 cm-2, z 2.6; nulls -1.1e15, -2.0e15, +0.2e15 | not detected; 3 sigma limit 3.3e15 cm-2 (about 2 to 7 ppm above 65 km) |
| 8F SOIR order 136, 15 occultations | 60-70 km z 6.4 but shift nulls +1.8e17 and -1.6e17 exceed it; 70-80 z 3.3, nulls larger; 80-90 z 0.6; 90-110 z 2.9 | not detected in every bin |

SOIR limits (rule: max(N,0) + 3 se; rough conversion to mixing ratio): 60-70 km 1.3 ppb, 70-80 km 1.5 ppb,
80-90 km 1.3 ppb, 90-110 km 61 ppb. The shifted templates give responses as large as the true one, so the
baseline structure in order 136, not noise, sets the floor. A safer limit takes the largest null: about 1.5 ppb
at 60-70 km and 2.7 ppb at 70-80 km.
Deviations: SPICAV used the Dawes 2017 cross-section (Etzkorn 1999 starts at 235.8 nm, too close to the window
edge for the convolution) and the Blackie 198 K SO2 cross-section (Bogumil starts at 239 nm). Orbit means are
removed, so the SPICAV estimator is the within-orbit slope of slant column against airmass, not the mean column.
SOIR ignores AOTF leakage from neighbouring orders.
8G not testable: ALMA, JCMT (no dipole), MESSENGER VIRS and Akatsuki UVI (no benzene absorption above 275 nm),
radio occultation.

Reading: the remote data allow no more than about 1.5 to 3 ppb of benzene gas at 60 to 80 km and a few ppm in
the UV-sounded layer. The LNMS mass-78 signal comes out of material held in the inlet, appears as the inlet heats
past about 250 C, and only partly matches benzene's fragment pattern. That is the behaviour of something made by
heating trapped cloud material (pyrolysis, or desulfonation of an aromatic sulfonic acid), not of ambient benzene.

## Amendment 10: open items (partial results; 10A and 10D pending literature)

### 10B, organic UV absorber (venus_uv_osso/iron_tests/09_organic_shapes.py, 10_organic_spectra.py)
Comparison: FeCl3 alone rms 0.0501; FeCl3 + SO2 0.0305. Same layered model and plus or minus 0.005 rule.

| Shape | Alone | With SO2 |
|---|---|---|
| Power law, best AAE 12 (grid edge) | 0.0575, disfavoured | 0.0504, disfavoured |
| Exponential, best S 0.0475 per nm | 0.0521, comparable | 0.0480, disfavoured |
| Suwannee River fulvic acid I (measured, water) | 0.0631, disfavoured | 0.0460, disfavoured |
| Khare 1984 tholin (measured k) | 0.0641, disfavoured | 0.1042, disfavoured |

Mass budget: MAC at 365 nm is 0.94 m2/g (fulvic) and 2.5 m2/g (tholin), so the tau365 floor of 0.238 needs 0.25 and 0.09 g/m2.
That is below 1% of an upper-cloud column of order tens of g/m2, so mass is not the limit. The "SOIR 1%" ceiling named in the
pre-registration has no source the literature agent could find; treat it as unverified.
Verdict under the rule: not every shape is disfavoured (one steep exponential is comparable without SO2), so organics are
NOT formally disfavoured. With SO2 included, which the data require, every organic shape tested is disfavoured.
Only a sharp-edged chromophore (e-folding about 20 nm) comes close; broad humic, brown-carbon and tholin-like material does not.
Deviation: the pre-registration asked for red oil and aldol spectra; those exist only as figures and were not digitised.
Spacek 2026 reached the same conclusion for red-oil tars independently (research_notes/organic_uv_absorber.md).

### 10C, P+ carrier (lnms_deconvolution/37_p_carrier.py, p_carrier.json)
- Instrument source: rho(P+/CO2, 78/CO2) = 0.40, below 0.6. Not indicated.
- PCl3 (NIST pattern, PCl2+ at 32 x P+): excluded in every 70 eV scan with P+ of 5 or more, in cloud (58.3 to 50.3 km)
  and below. Predicted PCl2+ 160 to 1550 counts, observed 0 to 2 (95% UL 3 to 6).
- P4: NIST has no spectrum. Using P+/P4+ of 0.08 to 0.22 from the J. Phys. 45 (1984) 77 abstract (literature agent),
  P+ = 11 at 51.3 km predicts P4+ of at least 50; observed 1, 3 x UL95 = 14. Excluded. Deviation: ratio from an abstract, not a NIST file.
- Caveat for both: the PCl2+ and P4+ channels sit 0.025 to 0.08 amu from the exact ion masses; sensitivity there is assumed equal.
- Literature notes (research_notes/phosphorus_carrier.md): PH3, P4, P2 and PCl3 have P+ appearance energies of 14 to 21 eV,
  yet P+ persists at 22 eV. A P-bearing species cracked to P atoms on the hot filament fits that, but is an inference.
- Post hoc lead only: below 26 km the 61.977 and 62.994 channels rise to 50 to 720 counts; isobars (Na2O+, Cu+) not assessed.

### 10A, SO2 sink budget (so2_budget/01_so2_sink_budget.py, so2_sink_budget.json)
Required flux across the 50 to 57 km gradient (Venera 14: 50 to 10 ppm): phi = 8.4e8 x Kzz cm-2 s-1.
Literature Kzz 1e2 to 5e8 gives phi 8.4e10 to 4.2e17. The literature agent's scaling (2e9 x Kzz) agrees within a factor of 2.4.

| Mechanism | Max supply (SO2 cm-2 s-1) | Verdict | Works only if Kzz below |
|---|---|---|---|
| Meteoric Fe, 1 per SO2 | 1.6e5 | not capable | 2e-4 |
| Best Fe supply (Amendment 4) | 3.4e6 | not capable | 4e-3 |
| Exogenous hydroxide salts | 6e6 | not capable | 7e-3 |
| Polysulfur aerosol flux | 5.5e8 | not capable | 0.65 |
| Photochemical O2 above 47 km, 2 SO2 per O2 | 1.2e13 | capable | 1.4e4 |
| NH3 (Bains 2021) | no independent bound | untestable | |
| Fe/Mn catalysed autoxidation | catalytic, no rate law in 75 to 98 wt% acid | untestable | |
| Physical dissolution | needs 1 to 40 M S(IV), solubility gives 1e-5 to 1e-4 M | untestable as coded; fails by 4 to 6 orders on the literature numbers | |

Reading: every delivered stoichiometric sink is short by 4 to 6 orders. Only oxidation by O2 has enough supply, and only if
mixing in the gradient is slow (Kzz under about 1e4). Caveats: most O2 is made above 60 km, cloud-top O2 limits are low
(under 3 ppm), and that O2 already feeds H2SO4 production, so 1.2e13 is an upper bound. At Dai 2023's high Kzz no listed
mechanism comes close. The SO2 loss stays unexplained; the test narrows it to "slow mixing plus O2" or "an unknown base or oxidant".

### 10D, mode 3 radio test (venus_express_occultation/45_cloud_liquid_ceiling.py, 46_mode3_rule.py, out/mode3_rule.json)
Ceiling at 51 to 54 km: median 5.8e-4, p84 1.48e-3 dB/km (n 119). Liquid acid absorption at X band 0.03 to 0.19 dB/km per g/m3
(lab model extrapolated from 30 to 100 GHz; static permittivity and ionic conduction unknown).

| Mass loading | Predicted (dB/km) | Verdict |
|---|---|---|
| Middle cloud mean 6.7 mg/m3 (the altitude of the ceiling) | 2.0e-4 to 1.3e-3 | not testable to marginal |
| Lower cloud mean 20 mg/m3 | 6.0e-4 to 3.8e-3 | marginal |
| Table 4 peak 93 mg/m3 at 49 km | 2.8e-3 to 1.8e-2 | marginal to excluded |

Verdict: at the altitude the ceiling covers, a liquid mode 3 is not testable to marginal. The only "excluded" case uses the
paper's peak at 49 km, below the ceiling's altitude range, and the high end of an extrapolated absorption, so it does not count.
The VeRa data cannot decide whether mode 3 is liquid. Caveats: the ceiling profiles are mostly polar, the LCPS entry was at 4 N.
Literature notes (research_notes/mode3_particles.md): the LCPS raw data are not archived anywhere found; the nephelometer forced
a factor 3 cut in mode 3 numbers; Toon 1984 fits all probe data with mode 3 as the tail of the acid mode. Dual X/Ka occultation
(Akins 2023) reaches about 10 to 18 mg/m3, roughly the mode 3 signal, and is the realistic next test.

## Post hoc follow-ups to Amendment 10 (not pre-registered)

### Slow O2 mixing model for the SO2 loss (so2_budget/02_slow_mixing_model.py, 03_slow_mixing_figure.py, slow_mixing_model.png)
1D steady state, 40 to 80 km: SO2 + 1/2 O2 in the droplets (48 to 70 km), O2 made at 72 km (5.8e12 cm-2 s-1, all of it
allowed to reach SO2), rate constant fitted per mixing case. Results (misfit in dex against 52, 57, 62, 70 km points):

| K in cloud | misfit | SO2 at 57 km (ppm) | O2 at 70 km (ppm) | O2 column above 65 km |
|---|---|---|---|---|
| 1e3 | 3.8 (SO2 gone above 59 km) | 9.4 | 3.5e4 | 5e22 |
| 3e3 | 0.70 | 31 | 264 | 4e20 |
| 1e4 | 0.83 | 49 | 54 | 8e19 |
| 3e4 | 1.20 | 89 | 5.1 | 1.6e19 |
| 1e5 | 1.68 | 103 | 1.0 | 1e19 |

Observed limits: O2 under 3 ppm above the clouds, column under 8e17. Every case slow enough to remove SO2 overshoots O2 by
1 to 4 orders; the cases that respect the O2 limit leave SO2 nearly untouched in the cloud. Slow O2 mixing therefore cannot
explain the SO2 loss on its own. This is the known "O2 problem" of Venus models seen from the SO2 side.

### P+ energy dependence and gas-flow test (lnms_deconvolution/38_p_energy_dependence.py, p_energy_dependence.json)
Efficiency at E = [P+(E)/P+(70)] / [13CO2+(E)/13CO2+(70)], neighbours log-interpolated, exact Poisson 95% intervals.
- In cloud, 22 eV (52.7 km): 1.47 [0.59, 3.03]; 30 eV (54.0 km): 1.08 [0.49, 2.04].
- Below cloud, 22 eV (8.2 km): 0 counts, expected 14.1 if CO2-like, upper bound 0.26 (P = 7e-7); 30 eV (9.1 km): 0.44 [0.21, 0.80].
- Predicted ratios (research_notes/p_filament_tests.md: BEB for P atoms, threshold estimates for parents, Song 2024 CO2):
  free P atoms 1.3 to 2.0, P4 1.0 to 1.4, P2 0.9 to 1.1, PH3 0.56 to 0.73.
- Reading: below the clouds P+ is a high-threshold fragment (onset near 20 eV), not atoms, P4, P2 or PH3. In the cloud the
  value favours atoms or P4 mildly but cannot exclude PH3 (7 counts). With the coarse 43.991 peak instead: 1.89 [0.76, 3.88].
- Gas-flow test, in-cloud 70 eV scans: P+ proportional to 13CO2 beats a constant background by delta logL 12.6.
  The literature agent's clog test (10 frames, 1 count vs 6.4 per frame expected) excludes a stored filament reservoir at P about 1e-26.
- Not excluded: an incoming P-bearing gas cracked to atoms on the hot tungsten filament. Ruling that in or out needs lab
  scans (protocol in research_notes/p_filament_tests.md) or the filament settings in the PVLP Final Report at NASA Ames.
- Caveat: the 31.006 neighbour (8 to 26 counts in cloud, 90 to 150 below) is not deconvolved here.

### Acid-stable dye candidates against MESSENGER (venus_uv_osso/iron_tests/11_dye_bands.py, 12_dye_fairness.py)
Gaussian bands from research_notes/acid_stable_dyes.md, same layered model and rule (FeCl3 0.0501; FeCl3 + SO2 0.0305).
- Single bands are all disfavoured, alone and with SO2: protonated dienal/dienone 372/60 (0.1246; +SO2 0.0458),
  polymethylbenzenium 380/65 (0.1496; 0.0568), dienyl cation 396/60 (0.1715; 0.0796), triphenylpyrylium (0.1471; 0.0624),
  quinine-like 348/45 (0.0716; 0.0700). The band alone is too narrow; the data need absorption down to 310 nm as well.
- Ladder fit, three free bands at 300/45, 372/60 and 455/70 (one-, two- and three-double-bond rungs of a protonated enal
  oligomer series, per the literature agent's reading of Van Wyngarden 2015): rms 0.0304, +SO2 0.0303 (comparable).
  Band peak amounts about 3.1 : 1.1 : 0.07, i.e. falling with chain length, which is what an aldol oligomer mix would give.
- Fairness check with equal free bands: FeCl3 + 300/45 + 455/70 gives 0.0349, +SO2 0.0294. So the ladder and FeCl3 tie
  once both get the same extra freedom. In the ladder fit the 300 nm band takes the place of SO2 (SO2 amount near zero),
  which conflicts with the SO2 known to sit at the cloud top; the ladder is not preferred.
- The 455 nm rung comes out at about 6% of the 372 nm band, above the about 3.5% the literature agent estimated the
  Spacek 2026 target allows. Band strengths (eps) for these cations are unverified, so no mass budget is computed.

## Amendment 11 results and follow-ups

### 11A. Akatsuki 283/365 discriminator (pre-registered b417c37; venus_uv_osso/iron_tests/13_akatsuki_discriminator.py)
Observed contrast slope (12 pairs, r >= 0.6): p16 0.72, median 1.17, p84 1.54.
| Model | MESSENGER rms | Predicted slope | Verdict |
|---|---|---|---|
| (1) FeCl3 | 0.0501 | 0.97 | consistent |
| (2) FeCl3 + SO2 | 0.0305 | 0.00 | needs SO2 co-variation |
| (3) enal ladder + SO2 | 0.0303 | 0.78 | consistent |
| (4) single 372/60 + SO2 | 0.0458 | 0.00 | needs SO2 co-variation |
| (5) FeCl3 + 300/45 + 455/70 + SO2 | 0.0294 | 0.00 | needs SO2 co-variation |
FeCl3 is not ruled out by 11A. Post hoc diagnosis (14_posthoc_283_ratio.py, 15_posthoc_discriminator_276.py): with the fit
starting at 310 nm the SO2 amount is unconstrained and saturates the 283 nm band in the cloud layer; refitting from 276 nm
(data set SO2) worsens every fit (rms 0.071 to 0.13) and leaves all SO2 models with slopes 0.00 to 0.04. The layered
two-stream model cannot predict 283 nm contrast; the test has no power to separate FeCl3 from the ladder. Its one
robust reading: in every SO2-bearing model the 283 nm contrast seen by Akatsuki must come from SO2 varying with the absorber.

### Ferric chloride: combined verdict
Spectrally tied with the enal ladder, but excluded physically by earlier tests: the absorber needs at least about 1e16 Fe/cm2
and no supply or recycling route holds more than about 1e14 (Amendments 4A and 5); chloride leaves the droplets as HCl,
and without it Fe(III) absorbs 30 to 50 nm too blue (4B); the LNMS "iron" signal follows the sealant artifact (Amendment 7).
FeCl3 is treated as ruled out on supply and chemistry, not on spectrum.

### Where could the oxygen go? (research_notes/oxygen_sinks.md)
- Known sinks (ClCO cycle 57%, S + O2 43% in Krasnopolsky 2012) are already in every model, and every model still exceeds
  the O2 column limit by 2 to 10 times; the "O2 problem" is open (Calder 2025 calls for an undiscovered sink).
- Hidden carriers fail on supply: total chlorine about 0.4 ppm (280 times short), O3 10 to 20 ppb (about 2000 times short),
  H2O2 production at most 1.5% of the need, droplet-borne peroxides would need 8 to 80 O per H2SO4.
- Carrier-independent CO test: each O atom from CO2 photolysis leaves a CO. Oxidizing 130 ppm SO2 photochemically should
  leave about 130 ppm extra CO above the cloud; observed CO rises only 10 to 20 ppm (about 25 to 30 ppm at 35 km to about
  40 ppm at the cloud top). At most about 10 to 15% of the SO2 loss can be oxidation by photochemical oxygen.
- Answer: the oxygen never existed in the needed amount. Most of the SO2 must be removed without photochemical oxidation:
  stored by a base (salts, NH3) or dissolved, or oxidized by something made inside the cloud whose reduced partner is not CO.

### What P carrier matches the quantity? (lnms_deconvolution/39_p_quantity.py, p_quantity.json; post hoc)
P+/CO2+ at 70 eV in cloud 7.9e-6. Needed mixing ratio: free P atoms 5.7 ppm, PH3 20 ppm, P4 17 ppm, POCl3 81 ppm,
TMP 73 ppm, PF3 110 ppm, PCl3 157 ppm (molecular cross sections estimated, +/-50%; inlet enrichment ignored).
Remote PH3 limits are about 1 to 20 ppb, so PH3 is 1000 to 20000 times too little; any P gas at tens of ppm would be a
major trace gas seen remotely. Aerosol phosphorus at the VeGa level (P of the order of S, 1 to 5 mg/m3) equals 0.9 to 4.6
ppm of P atoms if fully captured and atomized: the only candidate that matches the quantity. Fits the clog test (no flow,
no P+), the atom-like 22 eV behaviour in cloud, and a different, fragment-like P+ below the cloud (inlet deposits
volatilized as oxides). Tension: VeGa saw no P above 52 km, while LNMS P+ is present from 59.9 km.

### Amendment 11B results: TD-DFT stand-in for protonated enal spectra

Stand-in for the requested lab spectra (crotonaldehyde, sorbaldehyde, octatrienal in 75 to 96% H2SO4). Method: venus_uv_osso/enal_tddft/01_enal_tddft.py, O-protonated CH3-(CH=CH)n-CHO, B3LYP/def2-SVP geometry, TD-CAM-B3LYP with PCM (eps 100). Scoring: 02_ladder_rule.py -> ladder_rule.json.

| n | cation | calibrated peak (nm) | f | eps_max | registered target | shifted target (post hoc) |
|---|---|---|---|---|---|---|
| 1 | crotonaldehyde-H+ | 247 | 0.64 | 13,900 | 300: miss | none |
| 2 | sorbaldehyde-H+ | 317 | 1.08 | 39,000 | 372: miss | 300: hit |
| 3 | octatrienal-H+ | 382 | 1.52 | 80,200 | 455: miss | 372: hit |
| 4 | decatetraenal-H+ | 445 | 1.96 | 139,700 | not registered | 455: hit |

Registered verdict: the n=1..3 ladder assignment FAILS (each rung 50 to 70 nm too blue).
Post hoc: the ladder shifted by one double bond (n=2, 3, 4) lands within 17 nm of all three fitted bands (300, 372, 455). This is a post hoc fit with one free choice (the offset) and must be pre-registered before it counts.
Mass budget: n=3 cation alone needs a column of 9.8e14 cm-2 (about 2 mg/m2) to match the 365 nm absorption; with the fitted ladder amounts the n=4 rung is a minor component.
Deviations: idealised planar start geometry with density fitting (the full builder was too slow); calibration shift (+8.9 nm) set from neutral literature peaks quoted without a checked citation (crotonaldehyde 220 nm, 2,4-hexadienal 270 nm); acid strength and temperature (250 to 300 K) not modelled; geometries optimised in vacuum. TD-DFT peak error is roughly +/-15 nm.
Next: a real lab measurement of these cations in 75, 85 and 96% H2SO4 is still required.

### Amendment 12A results: TD-DFT-locked ladder (pre-registered, commit b69ff85)
Script venus_uv_osso/iron_tests/16_locked_ladder.py -> locked_ladder.json/log.
- Locked at 317, 382, 445 nm (FWHM 4000 cm-1): rms 0.0519 (+SO2 0.0511). Criterion (i) needs <= 0.0353: FAIL.
  Criterion (ii) needs <= 0.0355: FAIL. Criterion (iii) (columns fall with n): pass, but only because the fit gives the
  n=4 band essentially zero amount. Verdict: NOT CONFIRMED.
- Robustness (reported, not part of the verdict): a common shift of -15 nm (302, 367, 430) gives rms 0.0273, the
  best of any absorber tried (FeCl3 + SO2 0.0305), with falling amounts 6.2 : 1.9 : 0.14. At -10 nm rms 0.0308;
  at -5 nm 0.0400; at 0 and positive shifts 0.052 to 0.066. FWHM 5000 cm-1 at 0 shift: 0.0415. Dropping n=2: 0.16.
- Reading: the exact TD-DFT positions are about 15 nm too red for MESSENGER. That is inside the method error, so the
  ladder is neither confirmed nor excluded. The -15 nm fit is a post hoc lead. It agrees with an unverified search-summary
  report of 363 and 440 nm aldol-product bands in concentrated H2SO4 (Noziere and Esteve 2007).
- Next: lab protocol in venus_uv_osso/enal_tddft/LAB_PROTOCOL.md (predictions P1 to P7 to be committed before measuring).

### Post hoc: where can SO2 go without a CO leftover? (so2_budget/04_storage_hypotheses.py)
Needed sink phi = 8.4e11 to 8.4e12 cm-2 s-1 (Kzz 1e3 to 1e4). Water limit: any route that uses w H2O per SO2 can remove
at most 27 / (w x 50 to 130 ppm) of the SO2. That caps plain oxidation to H2SO4 (w = 1) at 21 to 54%.
| Route | w | Co-reactant needed (Kzz 1e4) | Known supply | Leftover | Solid that rains out | g/m2/yr |
|---|---|---|---|---|---|---|
| B ammonium pyrosulfite | 0.5 | NH3 8.4e12 | unknown (NH3 unobserved at cloud level) | none | (NH4)2S2O5 slurry | 40 to 400 |
| C, D Ca/Mg sulfite from dust | 0.5, -1 | base 8.4e12 | about 2e6 (exogenous): 1e-6 of need | CO2 or H2O | CaSO3, MgSO3 | 46 to 570 |
| E polysulfone | 0 | alkene 8.4e12 | none known | none | poly(alkene sulfone) | 40 to 400 |
| F aldehyde-bisulfite adducts | 1 | carbonyl 8.4e12 | unknown | none | dissolved sulfonic acids | 49 to 490 |
| G S disproportionation (light or life) | 0.67 | none (needs energy) | sunlight ample | elemental S | S8, polymeric S | 5 to 47 |
| H Claus/Wackenroder | -2 | H2S 1.7e13 | about 1e11: 0.6% of need | S, polythionates | S8 + polythionic acids | 42 to 420 |
| I S(IV) photoautotrophy / CO2 photoreduction | 1.5 | CO2 (plenty) | plenty | organic C | organic matter | 7 to 66 |
| J water splitting with S(IV) | 2 | none (needs energy) | sunlight | H2 gas | none | 0 |
| K nitrosylsulfuric acid | 0.5 | NOx (catalytic) | ppb | still needs O2 | NOHSO4 crystals | not an O source |
Dissolution (A) was already excluded (solubility 4 to 5 orders short, Amendment 10A).
Every storage route except G and I would put 1.5 to 15 times the photochemical H2SO4 sedimentation flux (5.7e11) into
falling solids, so it would make solids a major part of the lower cloud mass. That is the size of the mode 3 puzzle.

### Amendment 13 results: LNMS sulfur, ammonia, hydrogen (pre-registered, commit 52ae55f)
Script 40_s_nh3_h2.py -> s_nh3_h2.json/log.
- 13A registered outcome: pooled in-cloud S+/SO2+ = 7.8, 6.0 times the below-cloud median 1.29, p 2e-65: "excess" by
  the rule. Energy test: no in-cloud 22/30 eV scan has SO2+ counts, so undecided in cloud; at 28 to 30 km
  fragment-like (e 0.18 to 0.33); at 8 to 9 km atom-like (e 0.74 to 1.02).
- 13A post hoc diagnostic (not pre-registered; this changes the reading): 31.972 tracks its neighbour 31.990 (O2+
  position) with log-correlation 0.92 to 0.99 at all heights, and the 31.972/31.990 ratio is LOWER in cloud (0.51)
  than deep (0.88). So the "excess" comes from SO2 being depleted in the cloud while the shared mass-32 peak is not.
  It is not evidence for extra sulfur. 33.966/31.972 is 0.25 to 0.5 deep (34S/32S would be 0.044), so 33.966 is not
  34S and the isotope check cannot be done. Verdict: inconclusive; these channels cannot test elemental sulfur.
- 13B: 16.018/17.026 is 25 to 190 (NH3 needs 0.4 to 1.6), and 17.026/17.002 is the same in cloud and below (1.21 vs
  1.22). No NH3 signal. Upper limits from 17.026 are 185 to 3700 ppm at 48 to 60 km, far above the 10 ppm that matters,
  so route B is "not constrained".
- 13C: the 2.016 channel is dominated by background (tens of thousands of ppm equivalent), and in-cloud H2/13CO2 is
  0.49 times the below-cloud value. "No evidence for J"; not a useful limit.
- Channel caveat for all earlier LNMS fractional-mass work (post hoc check): every neighbour pair at one nominal mass
  co-varies strongly (30.973/31.006 log-corr 0.90 cloud and 0.92 deep, ratio 0.78 cloud vs 0.24 deep; 17.026/17.002
  0.97 deep; 43.991/44.991 1.00). The listed masses are samples of partly resolved peaks, not independent species.
  A ratio change between regions (as for P+ at 30.973) still means a second contributor, but its size needs a
  peak-shape deconvolution before any ppm value is quoted. The P+ quantities of script 39 are upper-end estimates.

### Amendment 14 results: lab-measured aldol band positions vs MESSENGER (pre-registered, commit d95cf4b)
Script venus_uv_osso/iron_tests/17_lab_bands.py -> lab_bands.json/log.
| Set | rms | +SO2 | long/mid band ratio | Verdict |
|---|---|---|---|---|
| L1 270+365+458 (Van Wyngarden 2015) | 0.0337 | 0.0337 | 0.023 | fits |
| L2 270+365+388+458 | 0.0335 | 0.0335 | 0.027 | fits |
| L3 255+341+430 (Noziere 2005, snippet) | 0.0503 | 0.0499 | 0.004 | does not fit |
| L4 365+458 | 0.1302 | 0.0357 | 0.000 | does not fit |
FeCl3 0.0501, FeCl3 + SO2 0.0305. L1 and L2 fit (comparable to FeCl3 + SO2, not favoured). The 270 nm band enters only
through its long wing (fit starts at 310 nm) and takes SO2's place. The fitted 458/365 ratio (0.023 to 0.027) meets the
Spacek et al. droplet target (under 0.042), so the mix must be dominated by the 365 nm product, as in young lab mixtures.
Literature check: the quoted "363 and 440 nm" pair was not found as stated; the measured bands are about 364 to 365 nm
(Casale 2007, Van Wyngarden 2015) and 430 to 458 nm (Noziere 2005 snippet, Van Wyngarden 2015). Protonated
crotonaldehyde is at 256 nm (TD-DFT 247), so TD-DFT is about 9 nm too blue at n=1; this argues against the -15 nm shift
of 12A being a TD-DFT error correction.

### Literature results for the S, H2, NH3 tests (research_notes/sulfur_h2_nh3_cloud_level.md)
- LNMS resolving power is about 440 to 471 (Mogul), which confirms the 13 caveat: listed fractional masses are fitted
  positions in blended peaks. Mogul's deconvolution gives S+ at 31.972 of 8 counts or fewer at 51.3 km (our channel
  value 128 is mostly O2+), and 17.026 is mostly 13CH4+ from the methane calibrant. Also: m/z 2 has a 3810 count
  pre-opening background (He2+).
- Elemental sulfur: no measured S8 mass fraction in upper-cloud particles. Vega reaction GC (tentative, middle and
  lower cloud) gives H2SO4:Sn about 7 to 10 by mass. Post hoc note: pure route G (3 SO2 + 2 H2O to 2 H2SO4 + S) makes
  H2SO4:S = 6.1 by mass, near that value; photochemical acid alone would make far less S. A lead, not a test.
  Lefevre et al. 2026: polysulfur cannot be the cloud-top UV absorber, and photochemical sulfur allotropes are "a
  substantial sulfur sink but not large enough to explain the SO2 vertical gradient". S3/S4 photolyse in about 1 s,
  and S8 absorbs little at 320 to 400 nm, so no sulfur spectral fit to MESSENGER was run (no usable S8 or solid-S table).
- H2: Pioneer Venus gas chromatograph found no H2 at 52 to 22 km (under 10 ppm). Route J at 10% of the sink would make
  about 8e11 H2 cm-2 s-1 and reach 10 ppm in about 900 years if H2 had no loss, so the limit only bites if H2 lives
  longer than that.
- NH3: cloud-top limits 0.2 to 0.3 ppbv (SOIR, TEXES; snippet only), but storage would use NH3 up below the cloud top.
  Venera 8 (0.01 to 0.1% at 32 to 45 km) is doubtful. Route B stays open; it needs an in situ NH3 measurement in the
  middle cloud.

### Post hoc SO2 shift model (so2_budget/05, 06, 07; predictions registered as Amendment 15)
Time-dependent 1D model, 40 to 80 km, tracers SO2, H2O and a stored reagent; acid rain returns its water at 46 km.
- Photochemistry alone leaves 97 to 114 ppm SO2 at 70 km (misfit 1.75 to 1.98 dex): an in-cloud sink is needed.
- Every tuned sink fits the SO2 points equally well (0.67 to 0.74 dex), so the SO2 profile cannot pick the sink.
- Water picks it: LIGHT and ammonium storage dry the cloud above 52 km to under 0.01 ppm, against 1 to 3 ppm observed at
  70 km. Only water-free storage (DRY) keeps cloud water; with cloud mixing about 4e3 it gives 3.5 ppm at 70 km.
- DRY needs 100 to 300 ppm of a reagent below the clouds and rains out 0.7 to 2.1 kg m-2 yr-1 of salt at 48 to 51 km.
- Shifts: in-cloud sinks amplify below-cloud SO2 changes (cloud-top x1.47 for +20% with storage, x2.2 with LIGHT,
  x1.23 with photochemistry only; -20% gives x0.65 and x0.07). Response time 3 to 6 years.
- Caveats: one column, fixed K, no droplet water reservoir, no latitude; water at 70 km is set partly by acid
  equilibrium, which the model leaves out. Water test conclusions are model-dependent.

## Amendment 15 results (2026-12-17): SO2 shift model tests 15A to 15H
Rules: organics_lines/PREREGISTRATION.md, Amendment 15 and its addendum (commit 7542b19, before any data were
gathered). Data: research_notes/amendment15_timeseries.md and amendment15_insitu.md (gathered after 7542b19, every row
tagged V, F or S), F10.7 from NOAA (so2_budget/f107_yearly.json). Script so2_budget/08_run_amendment15_tests.py;
outputs amendment15_results.json/.log and amendment15_data.json.

| Test | Registered verdict | Key numbers |
|---|---|---|
| 15A cloud water | LIGHT and STORE disfavoured as the main sink | 14 of 30 retrievals at 60 to 65 km are 1 ppm or more: Fedorova 2016 SPICAV-IR 5.4 to 7.2 ppm [V]; Venera 15 10 to 20 ppm; TEXES 0.5 to 1.5 ppm (D/H dependent). Model LIGHT/STORE give under 0.01 ppm |
| 15B water and SO2 in time | not testable | only 3 dated below-cloud H2O years (2006, 2009, 2010); 6 needed |
| 15C amplification | deep SO2 forcing excluded as driver of top variation; no class | below-cloud SO2 130, 140, 126 ppm (2006.7, 2009.2, 2010.9): dln under 0.11. Top SO2 in the same window varies 4.7x (Marcq 2013) to 9.3x (Marcq 2020 recalibration). At strict epoch pairs the top changes only 1.4x to 2.3x; the verdict rests on the within-window reading of "while the top changes by more than 3 times" |
| 15D latitude | LIGHT consistent | Venera 15 (1983) 62 km: high/equator 3.75 (2 to 6.7). But at 70 km SPICAV gives 0.18 to 0.3 and UVI 0.76; VeRa about 52 km 1.7 |
| 15D solar cycle | no evidence for LIGHT | pooled anomalies (19 years) r = -0.09, +0.14, +0.47 at lags 3, 4, 5; no lag passes. TEXES lag 5 r = +0.71 (p_bonf 0.04) has the wrong sign; UVI lag 3 r = -0.65 (p_bonf 0.35) |
| 15E sink height | cloud-base sink supported | ISAV2 52 km / 42 to 43 km = 0.31 to 0.46 (secondary values); ISAV1 shows no drop (1.2) and falls only above 52 km |
| 15F solids | consistent | mode 3 Stokes 0.30 cm/s (mass-weighted 0.51): 0.64 to 3.2 kg m-2 yr-1 vs model 0.7 to 2.1 |
| 15G reagent | consistent (no real constraint) | only Venera 8 indicator (100 to 1000 ppm, doubtful) and Venera 9/10 limit 500 ppm |
| 15H mixing | consistent | published 45 to 60 km Kzz 1e2 to 1e8; LES at 50 to 56 km 2e5 to 1e8 is far above 4e3 |

Reading (not part of the registered rules):
- 15A is the strongest result. Measured water at 60 to 65 km is 1 to 20 ppm, and the water-using sinks in this model
  dry that layer out completely. Of the fitted sinks, only DRY storage (or PHOTO with Kzz near 4e3 to 6e3) keeps it.
  This argues against light-driven (including biological) sulfur disproportionation as the main SO2 sink in this
  model, unless its water is returned faster than the model allows.
- 15C says the large cloud-top SO2 swings are not driven from below. This is what PHOTO and dynamics-driven
  variability at the cloud top predict, and it is also not specific to any sink.
- The 15D latitude pass depends on a single 1983 data set at 62 km; at 70 km the gradient is reversed. Polar
  downwelling (the Hadley cell) can also explain higher polar SO2 at 62 km, so this pass does not single out LIGHT.
- 15E rests on ISAV2 secondary values and a probe whose inlet may have clogged; ISAV1 points the other way.
- 15F, 15G and 15H pass, but they are weak tests (wide windows, no tight limits).
Net: the model's water-using sinks (LIGHT, STORE) are disfavoured; DRY storage survives every test that could be run.
The two time-series tests (15B, and 15C as a class test) need dated below-cloud H2O and SO2 from 2011 on.

## Amendment 16E result (2026-12-19): the 22 GHz water test cannot work by design
Script so2_budget/09_venus_22ghz_model.py -> venus_22ghz_model.json. JPL catalog line 22235.08 MHz, log I -5.8825
(S = 4.4e-25 cm/molecule at 300 K, E'' 446.5 cm-1). Model disk Tb 551 K at 18 GHz to 486 K at 26 GHz.
| Case (against H2O 0, SO2 150 ppm) | Band-mean shift | Shape residual after quadratic |
|---|---|---|
| H2O 30 ppm, line only | -0.47 K (0.09%) | 0.61 K (0.12%) |
| H2O 30 ppm, line + continuum (CO2 factor 1 to 3) | -0.63 to -0.93 K (0.12 to 0.18%) | 0.61 K (0.12%) |
| H2O 60 ppm | -1.8 K (0.36%) | 1.2 K (0.24%) |
| SO2 150 vs 0 ppm | -61.5 K (12%) | 5.4 K (1.05%) |
| CO2 CIA coefficient +10% | -3.2 K (0.63%) | 0.07 K |
Registered thresholds: 9% absolute or 1.5% shape. Water misses them by about 50 and 12 times: "not testable by design".
Why: at the level the 22 GHz emission comes from (unit optical depth near 19 km, 25 bar, 586 K) the opacity is CO2
CIA 0.052 and SO2 0.034 per km, against H2O line 0.0003 and continuum 0.001 per km. At 25 bar the line is about 4
cm-1 (120 GHz) wide, so it has no shape inside K band, and the water continuum goes as frequency squared like CO2 CIA.
The water signal is also 5 to 10 times smaller than the uncertainty of the CO2 CIA coefficient and of SO2 line
broadening. Per the rule, VLA data cannot measure deep water and are not downloaded for that purpose.
Post hoc reading: the same model shows that radio is a strong probe of deep SO2 (12% of Tb for 150 ppm). A 3% flux
scale gives about +/-25% on SO2, comparable to the 2.3 um retrievals, so VLA multi-band data from 2011 on could supply
the deep SO2 epochs that test 16B needs. That would need its own registered rule (H2SO4 vapour and CIA degeneracies).

### Amendment 16F validation: deep SO2 from published VLA disk Tb (so2_budget/10, vla_so2_validation.json)
- Data (16F-1 substitution): Perley and Butler VLA disk Tb at 11.6, 13.4, 17.1 and 20 mm, as compiled in Dahal et al.
  2023 Table 2. Retrieval: one constant SO2 below 48 km, 54-point registered nuisance grid, flux scale prior 3%.
- Nominal (CIA x1, broadening x1, H2SO4 tau22 0.015): SO2 110 to 120 ppm (1 sigma 80 to 155), chi2/dof 1.5 to 2.0.
- Registered envelope over all nuisances: best fits 85 to 140 ppm, 1 sigma envelope 55 to 175 ppm, chi2/dof 1.16 to 2.6.
- Verdict under the 16F-1 rule: PASS (overlaps 35 to 105 ppm, chi2/dof < 3).
- Caveats: the pass sits on the high side. The result does not agree with Butler et al. 2001 (at most about 50 ppm).
  Four points, one free parameter, and a simple temperature profile. Post hoc: +4 and +8 K warmer profiles move the
  best fit up by 5 to 10 ppm and worsen chi2. The epoch of the Perley and Butler points was not confirmed.
- 2011+ series: not run. The NRAO archive download needs an NRAO account or a user email; no data were obtained.
  16B and 16C stay not testable from radio until VLA visibilities are downloaded and calibrated.

### Amendment 16D: candidate water-free storage solids (research_notes/amendment16_storage_solids.md)
| Candidate | (i) w <= 0 | (ii) acid-stable | (iii) supply | (iv) releases SO2 below 45 km | Verdict |
|---|---|---|---|---|---|
| Polysulfones (olefin + SO2) | yes | no: ceiling T 175 to 293 K at cloud SO2; acid eats olefins | olefins not seen | yes (unzip) | excluded |
| CaSO3 / MgSO3 | yes | no: acid releases SO2 | no: meteoric Ca/Mg 5 to 6 orders short | yes | excluded |
| Ammonium (bi)sulfite, pyrosulfite | no (0.5 to 1, plus 2.5 for NH3) | partly | NH3 not seen | yes | excluded |
| NOHSO4 | no (cycle uses 1) | melts at 343 K | needs ppm NOx | yes | excluded |
| Elemental sulfur from SO2 + 2CO | yes | likely (no data at 330 to 370 K) | CO ample; no uncatalysed rate | yes (returns to SO2 near 10 km) | open |
| Claus sulfur (SO2 + 2H2S) | yes | yes | no: H2S absent in acid cloud | yes | open (rule: only (i) or (ii) exclude) |
| Polythionic acids, SO2 clathrate, Fe sulfite | n/a | no | n/a | n/a | excluded |
- Answer: no known solid is viable. Two are open: elemental sulfur made by CO reduction of SO2 (no measured rate) and
  Claus sulfur (no H2S supply in the acid cloud). Both open candidates are elemental sulfur. Lefevre et al. 2026 find polysulfur stores only 0.5 to 4 ppm of S.
- No candidate solid matches the mode 3 refractive index (1.32 for spheres); all are above 1.45.
- Mass check: the 16D supply floor (8.4e11 cm-2 s-1) gives only 0.04 to 0.5 kg m-2 yr-1 of product. The 05 model's
  0.7 to 2.1 kg is right for its own sink column (1.5e13 to 4.5e13 cm-2 s-1). The model needs 5 to 50 times the
  floor flux because it removes SO2 that mixing resupplies. Both numbers stand; they answer different questions.

### Amendment 16A to 16C: below-cloud data from 2011 on (research_notes/amendment16_below_cloud_data.md, so2_budget/amendment16_data.json)
- Survey result: the only published 30 to 45 km value from 2011 on is Marcq et al. 2021 (IRTF iSHELL, 2019-01-03:
  160 +/- 8 ppm at -12 deg; latitude mean about 180 ppm, 2020-08 nights also used). No 2011+ H2O value at 30 to 45 km.
  VeRa and Akatsuki radio occultation give 80 to 180 ppm at 51 to 54 km only (cloud base, outside the data rule).
- 16A: not testable (no 2011+ deep H2O epoch).
- 16B: not testable. The one pair with a large enough change (2010.91 126 +/- 32 to 2019.01 160 +/- 8, dln 0.24)
  fails the error rule: the 2010.91 error (0.25 in ln) exceeds half the change.
- 16C: r = 0.78 (UVI in 2019) or 0.90 (TEXES in 2019) between ln deep and ln top SO2, n = 4, p = 0.22 or 0.10.
  Not significant: no result. Post hoc remark: the sign is positive, as a below-cloud driver would give.
- Net for Amendment 16: DRY is neither supported nor disfavoured by new data; no water-free solid is known to work.
- Routes that could close it: reprocess archived iSHELL 2019/2020 frames (validation on identical data) and later
  public iSHELL runs (2017 to 2025); VIRTIS-H cubes Jan to Jun 2011; VLA 21A-260 (2021) and TCAL blocks
  (2011 to 2025, needs an NRAO download request); ALMA 2015.1.01531.S and 2022.1.01080.S.

### Amendment 17: iSHELL 2019-01-03 reduction, steps 1 to 5 (wavelength solution done; retrieval not yet run)
Scripts in `ishell/`, products in `ishell/out/`. Status: reduction and wavelength calibration complete for the
validation night. The registered retrieval and stop rule (SO2 within 25% of 160 ppm and within 2 combined sigma
of 160 +/- 8; CO within 15% of 27.7 ppm) have NOT been run yet.

| Step | Result |
|---|---|
| Orders (01) | 27 orders traced from the 1.5" K3 flats (00134 to 00138), edge rms about 0.3 px |
| Slit geometry (02, 03) | from guider images only (no offsets logged). Hemisphere ambiguity: H2 adopted because it puts frames 96 to 103 at -11.5 deg, next to Marcq's -12.3 deg; H1 has no bin near -12 deg. This uses the paper's stated latitude and is disclosed as such. |
| Extraction (04) | Venus 96 to 103 (sky 88 to 91), star HR4567 1 to 4 (sky 5 to 8). SNR about 70 (star) and 120 (Venus) per pixel. Flat pixels < 5% masked; spikes repaired. |
| Wavelength (05f, 05h, 05i) | echelle orders m = 207 + k (k = trace index 0 to 26), nu(k, x) = m G(x) + small terms; centres 3927.6 to 4420.9 cm-1, dispersion 0.0154 to 0.0174 cm-1/px, nu increasing with pixel. 150 star lines matched to a Mauna Kea telluric template within 0.03 cm-1 (controls with shifted line lists: 49 to 68); rms 0.015 cm-1 (0.9 px). All 27 orders cross-correlate with the template at NCC 0.59 to 0.94. |
| Resolution | arc lines 11 px FWHM in the 1.5" slit (slit image 12 px at 0.125"/px), so Venus R about 21,500 at 4200 cm-1, consistent with Marcq's R about 20,000. |

Dead ends, kept for the record (scripts 05, 05b to 05e, 05g): they assumed a dispersion of 0.0093 cm-1/px
(one free spectral range per detector width), which is wrong by a factor 1.75; adjacent orders overlap by
about 1170 px. The NIST ThAr list has almost no Ar I lines in this band, so the arc alone could not anchor the
scale. Post hoc engineering choices (no effect on any registered decision rule): template PWV 1.5 mm, line
prominence 0.05, tolerance 0.03 cm-1.

#### Amendment 17 status after 17A (2026-12-19, later the same day)
- Amendment 17A registered (commit b56c741) before any Venus fit: UCL-4000 replaces HITEMP (login wall), plus
  line shape, atmosphere, telluric, window, scattered-light and error rules.
- First telluric fit to HR4567 (06_telluric_fit.py) is not usable yet: FWHM went to 0.38 cm-1 (star lines are
  about 0.16), CO2 hit its bound, residual rms 8.9%. Two causes seen in the plots: a one-layer template, and
  local wavelength errors of 0.1 to 0.25 cm-1 that the global echelle polynomial did not capture.
- Per-order linear correction (05j) from 400 px star segments: offsets -0.24 to +0.12 cm-1, smooth in order
  number; segment scatter 0.03 to 0.1 cm-1. So the 0.015 cm-1 rms quoted above understates the true error.
  Next: multi-layer telluric model, then iterate wavelength and telluric together until segment scatter is
  below about 0.02 cm-1 (SO2 lines need that), then the Venus forward model and the registered stop rule.
- Nothing has been fitted to the Venus spectrum. The stop rule has not been applied.

#### Amendment 17 result for 2019-01-03 (2026-12-19): stop rule applies, no iSHELL value is reported
Telluric and wavelength (no Venus data used; registered in 17B, commit b601a89):
- 06b (8-layer Voigt telluric model) still gave rms 8.3% and FWHM 0.29 cm-1. A local shift map
  (`out/tell_shiftmap_before.txt`) showed the same bowl in every order (+0.15 cm-1 at the ends, -0.09 at the centre).
- 06c adds a common quadratic and cubic wavelength term plus per-order quadratic deviations. Star fit: PWV
  0.813 +/- 0.002 mm, CH4 x 0.971, star FWHM 0.109 cm-1, rms 2.65%, residual shifts robust sd 0.004 cm-1
  (`out/telluric_fit_06c.png`, `out/tell_shiftmap_after.txt`).
- The Venus frames sit 0.026 +/- 0.002 cm-1 below the star grid (median of 141 telluric windows). This constant was
  applied as a reduction step before any Venus fit. It is a wavelength calibration, not a line-depth fit.

Forward model (08_venus_xsec.py, 09_venus_fit.py), exactly as registered in 17A/17B:
- Scattered-light exclusion test (orders 13 to 26, `out/venus_fit/fit_scatter_*.json`): s = 0.662 +/- 0.004 of
  the night-side continuum (HITRAN, b = 20). Same with UCL-4000 (0.664) and b = 14 or 26 (0.662). The registered
  limit is 0.5, so frames 96 to 103 are excluded before the SO2 fit.
- The fit itself is poor: reduced chi2 131, CO at its 200 ppm upper bound, continuum factor 9. So s is not a clean
  measurement of scattered light. It is a registered exclusion all the same.
- Registered consequence: the validation night cannot be validated. No iSHELL SO2 or CO value is reported as a
  measurement, the chain stops, and 16B and 16C are not rerun with iSHELL data.

Post hoc diagnostics (not part of any rule; they only explain the failure):
- Cloud transmission 0.05 instead of 1 (17B called it fully degenerate with the order scale; that was wrong,
  because it sets the weight of the cool gas above 48 km): s = 0.42, reduced chi2 114, CO still at 200 ppm.
- Full SO2 fit run anyway (orders 4 to 26): every case runs to its bounds (SO2 1000 ppm, FWHM 0.6 or CO 200,
  continuum factor 20), reduced chi2 265 to 914 (`out/venus_fit/fit_so2_*.json`).
- Main cause: the model window is far too opaque at 3990 to 4060 cm-1. Order-median radiance relative to
  4420 cm-1, model (continuum factor 1) vs data / nu^2: 4003 cm-1 0.02 vs 0.60, 4042 cm-1 0.19 vs 0.72,
  4307 cm-1 0.36 vs 0.74. Orders 4 to 6 drive the SO2 fit, and there the model has deep CO2 and H2O structure
  that the data do not show (`out/venus_fit/eval_nominal_orders4_14.png`). The data instead show many narrow
  features about 0.5 to 1.8 cm-1 apart in every order. The FFT has no single period, so this is not a detector fringe.
- Likely missing physics: multiple scattering in the cloud (this model has a grey, non-emitting cloud), the
  published CO2 line-shape and line-mixing treatment, and hot-band completeness at 735 K. A retrieval that can
  meet the stop rule needs a validated Venus RT code (the type used by Marcq et al. 2021). Writing one is outside
  Amendment 17.

## Amendment 19 result (2026-12-19, POST HOC model): scattering cloud fixes the scattered-light term, stop rule still applies
Code: `ishell/rt_scatter.py` (two-stream adding with hemispheric-mean thermal sources and delta-M HG, then the
source-function line-of-sight integral at mu = 0.92), `ishell/cloud_optics.py`, `ishell/10_venus_fit_scatter.py`.
Results in `ishell/out/rt_scatter/`.

Deviations from the registered wording (all fixed before the first Venus fit):
- Cloud number densities: Knollenberg and Hunten 1980 (JGR 85, 8039), Table 4 (Pioneer Venus LCPS). The Pollack
  1993 / Haus 2014 tables could not be retrieved (403). The Pollack mode radii and widths are used as registered.
  Above 66.1 km modes 1 and 2 decay with an assumed 3.5 km scale height. Nominal cloud: total extinction optical
  depth 58 at 4300 cm-1, about twice the usual near-IR value, mostly mode 3 in the lower cloud.
- Refractive index: Palmer and Williams 1975, 75% H2SO4 (HITRAN aerosol file), so the fallback index was not used.
- 08 was extended to 70 km (optional 4th argument; T above 60 km as so2_budget/09). The 0.01 cm-1 grid does not
  resolve Doppler cores above 60 km. This affects line cores only.
- Each 2 km layer is split into 4 identical sublayers for the numerics only. 4 and 16 sublayers differ by 0.04%.

Code checks (`out/rt_scatter/rt_checks.json`):
- (a) no scattering: matches the independent line-of-sight loop to 2e-15. Pass.
- (c) zero cloud: matches the 09 radiance to 5e-15. Pass.
- (b) isothermal: FAILED as first written, by 49%. The check definition was wrong, not the code. A scattering slab
  with nothing incident from above emits B (1 - R), not B. The check now uses the closed cavity (pi B incident at the
  top) and passes to 2e-15 at 300 and 600 K, cloud factor 1 and 3. This is the only fix after the checks, and it
  changes no part of the model used on Venus data. The open-slab values are kept as information (I/B 0.44 to 0.51).
- Information: the nominal cloud gives 0.001 W/m2/sr/um near 2.35 um, about 30 times below typical night-side
  values. The free cloud factor has to come out below 1.

Venus fits, frames 96 to 103, 2019-01-03 (`out/rt_scatter/rt_fit_*.json`):
- Scattered-light test (orders 13 to 26): s = 0.312 +/- 0.003 (HITRAN b 20, 14, 26), 0.314 (UCL-4000). Below the
  0.5 limit in every case, so the frames are NOT excluded. Cloud factor 0.55, reduced chi2 94 (Amendment 17: s 0.66,
  chi2 131).
- SO2 fit (orders 4 to 26): SO2 runs to its lower bound, 0.0003 +/- 33 ppm, in every case. CO 33.4 +/- 1.4 ppm
  (HITRAN), 32.1 (UCL). Cloud factor 0.72, continuum factor 0.45, reduced chi2 205.
- Stop rule (unchanged from 17): SO2 must be within 25% of 160 ppm and within 2 combined sigma of 160 +/- 8. It is
  0 ppm, so it fails. CO must be within 15% of 27.7 ppm. It is 21% high, so it fails.
- Registered consequence: Amendment 19 fails validation. No iSHELL SO2 or CO value is reported. Amendment 18 keeps
  the 08/09 conversion factor with a factor 2 error.

Reading (post hoc, not a rule): multiple scattering was a real part of the Amendment 17 failure (s fell from
0.66 to 0.31). It is not the whole failure. The SO2 bands still pull SO2 to zero, which points at the gas side:
CO2 line shape and far wings near 4000 to 4100 cm-1 (the continuum factor moves from 1.4 to 0.45 between the two
fits), and possibly the SO2 band data. I stop the iSHELL chain here, as registered.

Amendment 18 conversion factor, 08/09 model, HITRAN b 20, nominal SO2 130 ppm and H2O 30 ppm, VIRTIS-H resolution
(`ishell/11_virtis_sensitivity.py`, `out/rt_scatter/s_m09_H20.json`): s(SO2) = -0.198, s(H2O) = -0.078, each with
the registered factor 2 range.

Correction to the Amendment 18A wording: it says "Written before any NRAO archive search". A Venus list from the
NRAO archive (scratch `vla_venus.csv`) had already been made during the 16F work. The 18A data selection did not
use that list to choose epochs, but the statement as written is not strictly true.

## Amendment 18 result (2026-12-19): VIRTIS-H 2011 vs 2006-2007, null tests not passed, no 2011 value
Code: `virtis/vh_read.py`, `virtis/01_extract.py`, `virtis/02_indices.py`. Results: `virtis/out/a18_result.json`.
- Data: test set 23 calibrated H-channel cubes (2011-01 to 2011-06), 12 with night-side spectra in the selection,
  13,550 spectra. Reference set 1093 cubes (2006-05 to 2007-12), 437 used, 205,507 spectra (2006: 87,726; 2007:
  117,781). No download errors. Index windows fell inside one order each (bands: SO2 7/5, H2O 7/7, CO 13/9).
- Extractor bug fixed before any index was computed: the save step crashed on a key named "file" (renamed "src"),
  and a per-file cache was added. No selection or window changed.
- Quality: median relative noise 0.29 (2011) and 0.48 (reference). The 2011 set is usable (ratio 0.60 < 3).
- Null tests: undefined. Window radiances are about 0.01 W/m2/sr/um, about 5% of single spectra are negative, and
  in the 2006-2007 equatorial bin the SO2 feature-window mean is negative. The registered ln(bin-mean ratio) is
  then undefined, and the inverse-variance combination is NaN for every index. An undefined null test is not a pass.
- Registered consequence: Amendment 18 stops. No 2011 SO2 or H2O value is reported. 16A, 16B and 16C get no
  VIRTIS-H epoch.
- Post hoc diagnostic only (`virtis/out/a18_posthoc_dropneg.json`, bins with a non-positive mean dropped): the null
  test still fails grossly in single bins. 2006 vs 2007, 50S, emission 0-30: SO2 index d = -0.050 +/- 0.003, H2O
  +0.231 +/- 0.004, CO control -0.125 +/- 0.003. 40S, emission 30-60: H2O +0.519 +/- 0.006, CO -0.313 +/- 0.005.
  The control index moves by up to 0.3 between years. With s(H2O) = -0.078, a 0.2 shift would be a factor 13 in
  water. So year-to-year systematics (additive calibration offsets at these low radiances, local time and cloud
  opacity changes) dominate the band ratios. A usable VIRTIS-H result needs offset removal and a full retrieval
  per spectrum (as in Marcq et al. 2008), not a band-ratio difference.
- The 2011 test indices were computed by the same run (all NaN) and were not examined further.

## Amendment 20 result (2026-12-19, POST HOC): Perrin and Hartmann CO2 wings, iSHELL 2019-01-03
Registered in PREREGISTRATION.md (Amendment 20) before any wing table or fit was computed.
Code: ishell/08b_ph_wings.py (wing table, |dnu| > 3 cm-1, HITRAN 2020 CO2 3450 to 4950 cm-1, 135,799 lines) and
ishell/10_venus_fit_scatter.py with A20_WINGS / A20_VAR / A20_ORDERS. Outputs: ishell/out/a20/.

| Fit | SO2 ppm | CO ppm | cont. factor | cloud factor | s | red. chi2 |
|---|---|---|---|---|---|---|
| scatter, H, nominal | (free) | 22.4 | 12.0 | 0.69 | 0.207 | 114 |
| scatter, U, nominal | (free) | 24.9 | 11.0 | 0.67 | 0.229 | 109 |
| SO2, H, nominal | 0 (sigma 170) | 22.6 +/- 0.9 | 6.4 | 0.78 | | 216 |
| SO2, U, nominal | 0 (sigma 92) | 22.3 +/- 0.9 | 3.4 | 0.77 | | 212 |
| SO2, H, B x 1.3 (lo) | 0 | 33.7 +/- 1.2 | 17.8 | 0.74 | | 199 |
| SO2, H, B x 0.7 (hi) | 0 | 6.7 +/- 0.3 | 0.05 | 0.88 | | 234 |
| SO2, H, orders 4 to 8 | 70 (no valid sigma) | 180 | 20 (bound) | 5 (bound) | | 218 |
| SO2, H, orders 9 to 12 | 0 | 46 +/- 2.5 | 3.6 | 0.65 | | 139 |

Verdict under the unchanged Amendment 17 stop rule:
- Scattered-light test passes (s = 0.21 and 0.23, limit 0.5).
- SO2: FAIL. Every full fit drives SO2 to 0 ppm (target 160 +/- 8).
- CO: FAIL. 22.6 ppm is 18% below 27.7 (limit 15%). The wing-strength variants move CO from 7 to 34 ppm, so CO
  is set by the wing model, not by the CO lines.
- Split-order safeguard: FAIL. Orders 4 to 8 run to parameter bounds; orders 9 to 12 give 0 ppm.
- The wing change raised the continuum factor from 0.45 (Amendment 19) to 3 to 12, so the PH wings are too weak
  in this setup by that factor, or the missing absorber is not CO2 wings at all. Reduced chi2 stays near 200.

Result: Amendment 20 is "not validated". As registered, the iSHELL chain stops for good in this project and no
further model change will be judged on 2019-01-03. The 08/09 conversion factor s (with its factor 2 error) stays
the only iSHELL-based number, and it carries no validation.
Deviations: HITRAN 2020 lacks some hot bands that HITEMP has; the UCL case only replaces 3965 to 4460 cm-1.
Neither is likely to explain a total SO2 loss, but both are recorded.

## Amendment 21 result (2026-12-19, registered in c74330a): formaldehyde with and without NO

Model: formaldehyde/hcho_no.py (reduced local steady-state photochemistry at 60, 65, 70 km; H, HCO, HCHO, SH, HNO;
rates as listed in the amendment, standard values from memory, not re-checked against JPL 19-5 line by line).
Grid outputs: formaldehyde/out/hcho_no_grid.json, o2_threshold.json; figure formaldehyde/out/hcho_o2_no.png
(copied to reports/fig_hcho_o2_no.png). All 120 x 3 x 2 solutions converged (largest fractional imbalance 2e-15).

Validation: PASSED. 12 of 120 grid points reproduce the paper (65 km HCHO 1 to 50 ppt, NO 5.5 ppb lowers HCHO 28 to
93 times and HCO 5.3 to 9.6 times; paper: 50 and 10). Every passing point has O2 at or below 1 ppb. With O2 of 10 ppb
the NO effect on HCHO falls to about 4 times, and at 100 to 300 ppb to 1.1 to 1.3 times.

Results:
1. Removing NO raises HCHO 28 to 93 times in the paper-like region (HCO 5 to 10 times), as the paper says. The gain
   exists only when O2 is near zero; O2 at 60 to 70 km, not NO, is the master variable. HCO + O2 (5.2e-12) removes
   HCO faster than HCO + NO once O2 exceeds a few ppb.
2. Carbon delivered to droplets (2 C per HCHO, as glycolic acid with CO), 60 to 70 km column:
   - Paper-like points, no NO: 5.6e9 to 9e11 C/cm2/s. With NO 5.5 ppb: 1.4e8 to 7e9.
   - Need (registered): 4e8 to 7e9 C/cm2/s at 100% conversion to dye.
   - Decision rule: met. At paper-like points the NO-free flux reaches the need, and exceeds it 1 to 100 times,
     which leaves room for conversion yields down to about 1 to 10%.
3. O2 ceiling: the NO-free flux reaches 4e8 only if O2 is below 0.05 to 230 ppb, depending on the unknown H2S and
   its photolysis rate (o2_threshold.json). For H2S 10 ppb the ceiling is 0.4 to 80 ppb. The observed limit above
   58 km is 300 ppb; photochemical models predict more (ppm level, research_notes/oxygen_sinks.md).

Caveats:
- This is my model, not the paper's. The validation tests only the NO factors and the HCHO range.
- The carbon budget assumes formaldehyde reaching the droplets is locked into glycolic acid and stays there for the
  droplet residence (30 days to 1 year). Spacek et al. 2024 show glycolic acid survives weeks at 120 C, which
  supports this, but its formation rate at cloud temperatures is not measured.
- Flux versus inventory: the paper's 0.14 mM is a dissolution-equilibrium steady state. A gas-phase HCHO of 1 to
  50 ppt with photolysis as its only gas sink already implies a production of about 1e8 to 4e9 molecules/cm2/s
  [calc: 3e-5 s-1 x HCHO x 10 km]. Locked into droplets for a month, that would reach far more than 0.14 mM. So the
  1,000 to 4,600 times gap holds only if dissolved formaldehyde does not accumulate as a stable product. Which
  reading is right is a lab question (rate of glycolic acid formation at 250 to 300 K at sub-micromolar HCHO).
- Vertical column crude (three levels); no transport, no Cl chemistry beyond a Cl2 sink (10 ppt changes < 3%), no
  sulfur-radical reactions with HCO (unknown rates). Spectrum not addressed: the HCHO route still gives tar in hot lab
  runs.
Net: removing NO helps only if the cloud layer is almost free of O2 (below about 1 to 20 ppb for mid-range H2S). In
that case the formaldehyde route could supply enough carbon for the dyes, by a flux budget, if the carbon is kept as
glycolic acid. The first number to measure is O2 at 60 to 70 km; the second is the cold-acid rate HCHO + CO.

## Dye absorption strength and cold glycolic acid timing (2026-12-19, POST HOC estimates, not lab results)
Script formaldehyde/glycolic_cold.py; output formaldehyde/out/dye_eps_glycolic_cold.json. Lab steps and registered
predictions: venus_uv_osso/enal_tddft/LAB_PROTOCOL.md, "Update (2026-12-19)".
- No measured absorption strength for protonated dienals or trienals was found. Two 1960s and 1970s theses that may
  hold them could not be read (McMaster bot block; Caltech HTTP 503).
- Anchored estimate: measured protonated crotonaldehyde 20,400 per M per cm, scaled by computed oscillator strengths:
  n=2 about 34,500, n=3 about 48,600. Band-width conversion of the computed strengths: 39,000 to 74,000.
- Carbon needed in the droplets: 0.14 to 0.22 M, 1,000 to 1,600 times the 0.14 mM inventory. The lab value can shift
  the inventory gap by about 2 times at most; it cannot close it.
- Glycolic acid colour timing (Arrhenius through "weeks at room temperature, hours at 100 C", Ea 24 to 72 kJ/mol), at lab
  concentration: 45 days to 20 years at 250 K; 26 days to 3.7 years at 263 K; 13 days to 6 months at 280 K. Droplet
  residence 30 days to 1 year. Route A may be too slow at cloud-top temperatures in the dark; a second-order step at
  sub-mM would be slower still. Two loosely stated time points; treat as order of magnitude.

## Amendment 22 result (2026-12-19): O2 A band in archive ESPRESSO spectra. VALIDATION FAILED; result undefined
Script oxygen_aband/o2_aband.py (stage validate); output oxygen_aband/out/o2_aband_validate.json, log
oxygen_aband/out/validate_run.txt, figure oxygen_aband/out/o2_null_scan.png (copied to reports/fig_o2_null_scan.png).
Data: 17 ESO Phase 3 ESPRESSO spectra of Venus (1102.C-0744(C), 2018-09-02/03, UHR, R = 190,000, 2 to 10 s each),
Venus topocentric velocity -12.9 km/s (Horizons), phase angle 103 deg, telescope airmass about 2.

Registered result:
- Empirical noise from the null velocity scan: sigma_emp = 34.8 ppm (combined, all 17 spectra); formal noise 2.8 ppm.
  Residuals from Earth's O2 lines and the solar spectrum dominate the noise by about 12 times.
- No injection reached 5 sigma_emp (the largest, 10 ppm, is 0.3 sigma_emp), so no injection could be tested and
  validation failed by the registered rule. As registered, the value at Venus's velocity is not reported and no
  upper limit is claimed. For scale only: 2 sigma_emp is about 70 ppm, about 230 times the 1983 limit (0.3 ppm).
- The prediction (a 2-sigma limit of 0.3 to 3 ppm) failed: these data are far less sensitive than I expected.

Deviations from the registration (all made before the validation run; none used the value at Venus's velocity):
1. Solar template: the registered Kurucz 2005 flux atlas contains Earth's saturated O2 A band (it is a ground
   spectrum). I used the Kurucz 2005 high-resolution irradiance (irradthuwl.dat, vacuum nm, telluric lines removed),
   normalised to its local continuum.
2. Line list: HITRAN 16O2 alone left deep unmodelled lines; I added 16O18O and 16O17O (HITRAN isotopologues 2 and
   3). Fit quality went from chi2/pixel about 126 to 1.7 to 5.6. The Venus template uses the same list.
3. Fitting is two-step: nuisance parameters fitted with f = 0, then f and the continuum solved jointly (linear) with
   the nuisance fixed. Injections refit the nuisance, so any absorption of signal by the nuisance is included.
4. Wavelengths: the Phase 3 products are barycentric; I removed the barycentric correction computed with astropy for
   Paranal and the header coordinates. The vacuum scale fitted far better than air (chi2/pixel 126 vs 4066 with the
   first model), so vacuum was used.
5. Venus line widths use the reflecting-level pressure (36 mbar), as registered; the lines are Doppler-dominated.

Breach of blinding (reported in full): while debugging a scaling bug I printed f at Venus's velocity for one
spectrum (-835 +/- 14 ppm, formal), and the injection printout of the validation run shows the combined value under
each injection (about -216 ppm before injection). Both are negative, which is not physical, and both lie well
outside the formal noise, which matches the systematic residuals seen in the null scan. They are not used. A
corrected script should report recovered minus uninjected values.

Post hoc reading (not registered):
- Injection response is linear: going from 0.1 to 10 ppm injected moved the fitted value by 9.2 ppm (93%).
- Even with perfect telluric and solar modelling, these 2.5 minutes of data give 2 sigma = 5.7 ppm (formal),
  about 19 times the 1983 limit. Reaching 0.3 ppm needs about 350 times more photons at this noise and the
  systematics cut by more than 10 times. Reaching the 1 to 80 ppb that the dye route needs (Amendment 21) is out of
  reach for ground-based A-band spectroscopy at any realistic exposure (the photon need scales as 1/f^2: millions of
  times more data for 1 ppb). Only an in-situ measurement in the cloud (probe) can test that level.
- Archives not used here: UVES raw frames (needs a pipeline reduction) and CFHT ESPaDOnS (CADC timed out).
- UVES coverage check (2026-12-19, headers only, no spectra opened). Correction: an earlier version of this note
  said UVES holds about 9,500 s covering the band, 60 times the ESPRESSO time. That was wrong. Almost all of that
  time is nightside frames (1,200 s each, 079.C-0344(B)) with cross-disperser CD#3 centred at 580 nm behind a 700 nm
  short-pass filter, which covers about 476 to 684 nm, not 762 nm. Only the CD#4 frames centred at 860 nm (OG590
  filter, about 660 to 1060 nm) cover the A band: 42 frames in 2007 (079.C-0344(A), 21 s in all, 0.3 arcsec slit)
  and 51 frames in 2018 (2101.C-5020(A), 52 s in all, 0.5 arcsec slit). That is about 73 s at R of about 80,000 to
  110,000, less light and lower resolution than the 17 ESPRESSO spectra. UVES cannot improve on Amendment 22, so no
  UVES analysis is registered.

## Amendment 18B result: 2021-09-10 VLA Ku epoch (21A-260, eb40146874)

- Calibrated by hand in CASA with so2_budget/13_vla_calibrate.py (3C286 flux scale, delay, bandpass, gains,
  fluxscale to J1337-1257). Spectral windows 0 and 1 got no solution (insufficient data); 48 windows remain.
- Registered sanity check: J1337-1257 transferred flux against a weighted power law (S at 15 GHz 2.83 Jy,
  index -0.33). Four windows sit more than 10% off: spw 40 (12.33 GHz, -16.8%), 34 (14.64 GHz, -11.6%),
  10 (17.71 GHz, -11.1%) and 44 (12.84 GHz, +10.3%). Window-to-window rms is 5.6%, larger than the 3% flux prior.
- Verdict: FAIL. Under the 18B rule the epoch is reported as not calibrated. No Venus brightness temperature was
  computed from the calibrated data and no SO2 value exists for this epoch. Output: so2_budget/out_vla_cal_59471.json.
- Possible cause (not tested): 12.2 to 12.7 GHz is the satellite TV downlink band, a known VLA Ku RFI source,
  which fits spw 40 and 44 but not spw 10 or 34. Flagging those windows and retrying would be post hoc and is not done.
- An earlier Tb run on the uncalibrated DATA column (Tb of about 2.7 K, meaningless) was deleted, never used.
- The 48 GB (2021-08-17, X+Ku) and 57 GB (2021-08-22, K) blocks remain pending on disk space.

## Amendment 18C result (POST HOC): 2021-09-10 without the satellite downlink windows

- Dropped spw 39 to 43 (bands overlapping 12.2 to 12.7 GHz), as registered. 43 windows remain. Power law refit:
  S at 15 GHz 2.83 Jy, index -0.38. Rms 5.1% (was 5.6%), worst window 11.9% (was 16.8%).
- Three windows are still more than 10% off: spw 34 (14.64 GHz, -11.9%), spw 10 (17.71 GHz, -10.6%) and
  spw 20 (15.92 GHz, +10.0%, just over the line after the refit).
- Verdict: FAIL. The epoch stays not calibrated, and under 18C no further window is dropped. No Venus Tb or SO2
  value is computed for 2021-09-10. Output: so2_budget/out_vla_cal_59471_18C.json.
- Reading: the satellite band explained the worst window but not the scatter. A 5% window-to-window scatter on a
  bright point source points to a calibration limit (bandpass or gain solutions on this short block), not a few bad
  windows. Only the larger 21A-260 blocks, or a pipeline-calibrated product from NRAO, can still give a VLA SO2 value.

## Pipeline-calibrated product for 21A-260: not available (checked 2026-12-19)

- The NRAO archive marks all four 21A-260 execution blocks (59447, 59452, 59461, 59471) cal_status "Do Not Calibrate",
  with no calibration records (cals: []). The portal offers a Calibrated Measurement Set only for blocks with an
  existing calibration, so no pipeline-calibrated request can be submitted. Only a manual request to the NRAO
  helpdesk could change this.

## TPLA0001 metadata check (2026-12-19): not worth reopening the VLA test

NRAO delivered the TPLA0001 request (Amendment 18A list) as SDM tables only: metadata, no visibilities. I read the
small tables of all 23 blocks (vla/scripts/sdm_meta.py; summary in vla/tpla0001_sdm_meta.json). Only metadata was
read; no Venus data were seen.
- 21 of 23 blocks are single-band, narrow X band (8.07 to 8.66 GHz or 8.33 to 8.46 GHz), or C band. One band gives no
  spectral shape for an SO2 retrieval. None of them has a standard flux calibrator (only phase calibrators), so the
  absolute flux scale the retrieval needs is not set. The 2015 blocks are solar test observations (SUN fields).
- Only 2011-09-24 and 2011-09-25 (sb4950359) fit the registered design: X and Ku band, 24 windows from 8.07 to
  17.38 GHz, 3C286 as flux and bandpass calibrator, J1246-0730 as phase calibrator, 16 and 32 minutes on Venus,
  shortest baselines 40 m (median 376 m) during the move from A to D configuration.
- Against them: the archive marks both "Do Not Calibrate" with no calibration, so they would need the same hand
  calibration that failed on 2021-09-10 (18B, 18C). They miss the K band, where the 16F validation fits (15 to 26 GHz).
  They are 15 and 23 GB raw, more than this session's free disk (about 9.6 GB). They are ephemeris test scans
  (fields VENUS, VENUSFIXED, VENUSPOLY), not a science observation.
- Verdict: the VLA test stays stopped, as decided. These two blocks are the only public VLA Venus data with the
  right design found so far; anyone with VLA calibration experience should start there.

## Amendment 23: is the 1978 cloud phosphorus phosphoric acid? (41_phosphoric_acid.py -> phosphoric_acid.json, phosphoric_acid.log)
Registered in organics_lines/PREREGISTRATION.md (commit 94e94ef) before any reference spectrum was opened. 23B and 23C
apply registered rules to numbers already seen (scripts 21 and 23); only 23A was blind.

- 23A fragment pattern: NOT TESTABLE. NIST WebBook has no mass spectrum for phosphoric acid (7664-38-2), P4O10
  (16752-60-6) or P4O6 (12440-00-5); JCAMP requests return "Spectrum not found". Four literature searches found no
  70 eV PO+/P+ intensity ratio (two candidate papers unreadable: one PDF off topic, one HTTP 403). NIST lists P4O10
  appearance energies only (Muenow, Uy and Margrave 1970, J. Inorg. Nucl. Chem. 32, 3459): PO2+ 22.5, P2O5+ 22.9,
  PO+ 23.6, P4O9+ 20.0, P3O7+ 17.8 eV; no P+ row. Phosphoric acid: no IE or AE data.
- 23B energy: in-cloud P+ yield ratio vs fragment expectation (S+ from SO2 on this instrument, the most lenient):
  30 eV expected <= 0.38, observed 1.12 (95% 0.41 to 2.68), p 0.021; 22 eV expected <= 0.23, observed 1.44
  (0.44 to 3.61), p 0.0039. Verdict: route (i) EXCLUDED (p < 0.01 at 22 eV).
  Supporting, not part of the rule: from P4O10 even PO+ needs 23.6 eV and PO2+ 22.5 eV, so P+ from intact P4O10 at
  22 eV should be near zero; the registered expectation is generous.
- 23C height: 70 eV scans at 59.9, 58.3, 55.4 km hold 16 P+ counts on a background of 3.4 (net 12.6); exact Poisson
  p 5.6e-7. At 51.3 km: 11 counts, background 3.2, net 7.8. Net P+ per 13CO2+, above 52 km over 51.3 km: 1.72
  (95% 0.63 to at least 5.0, the grid edge). Verdict: P PRESENT ABOVE 52 km at the PV entry, at a per-CO2 level
  similar to 51.3 km. Caveats: PV (4 N, Dec 1978) and VeGa (1985) sampled different places and times; the inlet
  clogged from 50.3 km, so the lower cloud has one usable 70 eV scan.
- Overall (registered rule): phosphoric acid or its anhydrides reaching the source intact are EXCLUDED as the carrier
  of the 1978 cloud P+ (23B). Route (ii), aerosol phosphorus broken to atoms on hot inlet surfaces, stays open and
  says nothing about the compound. The 1978 phosphorus also does not follow the VeGa height profile (23C): whatever
  carries it is present at 55 to 60 km, not only in the lower cloud.
