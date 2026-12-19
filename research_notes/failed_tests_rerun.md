# Rerun of failed, negative and untestable pre-registered tests (2026-12-19)

Purpose: a bug check. Every script whose recorded outcome (lnms_deconvolution/NOTES.md) is a failure, a negative
verdict, "not testable", "inconclusive", "no result" or an unfinished run was rerun unchanged and its output compared
with the committed output and with the numbers in NOTES. No script logic, threshold, rule, verdict or
PREREGISTRATION.md was changed.

How: Python 3.13 with `python3 -I`, run from the repository (never from a data directory). Inputs are the scratchpad
copies the NOTES and docstrings name (`<scratch>` = /tmp/claude-0/s/021007630995/scratchpad). Rerun outputs are in
`<scratch>/rerun_failed/` (lnms/, uv/, so2/). Comparison: every numeric leaf of the committed json against the rerun
json (relative tolerance 1e-6), plus a diff of the stdout log where a committed log exists. The LNMS input
`dl_pds4_lnms/gas_samples.csv` is byte-identical (md5) to the other scratchpad copy `lnms_dl_1797401416/gas_samples.csv`.

| Test | Registered outcome (from NOTES) | Script | Rerun reproduces? | Notes |
|---|---|---|---|---|
| Aerosol pyrolysis (06/07) | P+ goes to outside gas (+68 log-units); clog mass 34 is H2S not PH3 (p 1e-5, 2e-4); 51.3 km mass-34 excess 19 vs 10 (p 0.008), 55 vs 33 (p 2e-4); released H2O/SO2 molar 13.5 (6.7 to 27; 5.5 to 9.2); acid about 30 wt% (17 to 49); O2/SO2 0.18 | lnms_deconvolution/06_aerosol_pyrolysis.py, 07_pyrolysis_checks.py | yes for every number quoted in NOTES. The json differs from the committed one in the emcee posterior quantities only (55 leaves, typically 0.2 to 8%), e.g. P+ outside counts at 51.3 km 14.00 vs 14.10, O2/SO2 molar 0.1814 vs 0.1828; all round to the NOTES values. Max-likelihood fits (dlogL, H2O/SO2 13.48, acid 30 wt%) are identical | Cause: `emcee.EnsembleSampler` draws from the unseeded global NumPy generator, so the MCMC part is not bit-reproducible (the start points are seeded). Not a bug in the results. 06 about 25 s, 07 about 1 s |
| 6A FeO vs Cl2 | R = 0.275 (0.221 to 0.335): "mixed"; Cl2 14% (11 to 18%) | 31_feo_vs_cl2.py | yes, json and log identical | 1 s |
| 7A to 7E artifact tests | 7A constant (chi2 32.9/19, p 0.025); 7B robust; 7C transient tied to inlet event; 7D "hardware Cr indicated" (rho 0.92 / -0.09); 7E "crosstalk candidate" (CV 0.27 to 0.28) | 32_artifact_tests.py | yes, json and log identical | 1 s |
| 8A to 8D benzene fragments (LNMS) | 8A not consistent (2 of 5 pass); 8A low energy not consistent (0.125 vs 0.195; 0.189 vs 0.173); 8B inlet source; 8D < 4.4 ppm | lnms_deconvolution/34_benzene.py | yes, json and log identical | Reference `<scratch>/dl_nist_benzene_18987/benzene.jdx`. 1 s |
| 8E SPICAV benzene | not detected: (1.5 +- 0.6)e15 cm-2, z 2.56; nulls -1.1e15, -2.0e15, +0.2e15; 3 sigma UL 3.3e15 | venus_uv_osso/14_spicav_benzene.py | yes, json identical (2511 spectra, 26 orbits) | Inputs: spicav_wavecal.json, `dl_so2/blackie198.txt`, `dl_bz_agent/uv/C6H6_Dawes(2017)_298K_115-330nm.txt`, all 46 FITS in `dl_spicav/fits` (orbits with too few usable spectra are dropped by the script, leaving 26). 19 s |
| 8F SOIR benzene | not detected in every bin (z 6.4, 3.3, 0.6, 2.9; nulls larger) | venus_express_soir/soir_benzene.py | yes, json and log identical | Inputs: `soir_npz` (15 order-136 files), `dl_hitran` (.par files), `bz_conv/benzene_ir_298K_3000-3100.txt`. My first attempt passed the raw HITRAN `.xsc` file, which the script cannot read (crash); the docstring asks for a two-column text file, and the converted file is the right input. 12 s |
| 8G | not testable (recorded without analysis) | none | not applicable | No script |
| 10A SO2 sink budget | every stoichiometric sink "not capable" except photochemical O2 ("capable" if Kzz < 1.4e4); NH3, Fe/Mn, dissolution "untestable" | so2_budget/01_so2_sink_budget.py | yes, json and log identical | under 1 s |
| 10B organic shapes | organics not formally disfavoured (exponential "comparable" alone); all disfavoured with SO2. Power 0.0575/0.0504, exp 0.0521/0.0480, SRFA 0.0631/0.0460, tholin 0.0641/0.1042 | venus_uv_osso/iron_tests/09_organic_shapes.py, 10_organic_spectra.py | yes, both json identical; MAC 0.935 and 2.54 m2/g | Inputs: `dl_mascs/refl.npz`, results.json, results_iron.json, `dl_so2/x_SO2_Bogumil%.txt` (the Bogumil file named in venus_uv_osso/NOTES.md), `dl_organic_uv/derived/srfa_I_0.50mgL_ioccg_tableB2.csv` (0.5 mg/L, as the script's MAC divisor assumes), `dl_organic_uv/derived/tholin_khare1984_nk_utf8.tsv`. 79 s and 7 s |
| 10C P+ carrier | instrument source not indicated (rho 0.40); PCl3 excluded (pred 160 to 1550, obs 0 to 2); P4 excluded (pred >= 50, obs 1, 3 x UL95 14) | lnms_deconvolution/37_p_carrier.py | yes, json identical (rho 0.396; PCl2+ pred 161 to 1548; UL95 3.0 to 6.3) | Invoked with an empty P4 argument and `dl_p_ms/PCl3_7719-12-2.jdx`, matching the committed json (PCl3 test only). The P4 numbers are not produced by the script; recomputed by hand from the rerun counts: 11 / 0.22 = 50, 51.3 km P4+ obs 1, 3 x UL95 = 14.2: matches. Minor: the PCl3 list holds 26 scans, 25 excluded; the 0.2 km scan has blank PCl channels (NaN), so "every scan" in NOTES means every scan with data. 1 s |
| 10D mode 3 radio | not testable to marginal (ceiling median 5.8e-4, p84 1.48e-3 dB/km, n 119) | venus_express_occultation/45_cloud_liquid_ceiling.py, 46_mode3_rule.py | yes, both json and the 46 log identical | Input `venus_express_occultation/out/offset_diag.npz` (repo product). Under 1 s |
| 11A Akatsuki discriminator | FeCl3 not ruled out; slopes 0.97, 0.00, 0.78, 0.00, 0.00; observed p16 0.72, median 1.17, p84 1.54 | venus_uv_osso/iron_tests/13_akatsuki_discriminator.py | yes, json identical | Extra input `akatsuki_uvi/uvi_pairs.json` (repo). 3 s |
| 11B TD-DFT ladder | registered n=1..3 assignment FAILS (247, 317, 382 nm vs 300, 372, 455); shift +8.9 nm | venus_uv_osso/enal_tddft/02_ladder_rule.py (scoring); 01_enal_tddft.py (TD-DFT) | scoring: yes, json identical. TD-DFT spot check of n=1 neutral, n=1 cation and n=2 cation: yes, wavelengths and oscillator strengths agree with the committed enal_n*_q*.json to 1e-8 (cation 238 nm f 0.64; 308 nm f 1.08) | 02 must run with cwd `enal_tddft` (it globs `enal_n*_q*.json` there). 01 needs pyscf, which lives in the user site-packages that `-I` hides; it was run as `python3 -I -c "sys.path.append('/root/.local/lib/python3.13/site-packages'); runpy.run_path(...)"` with OMP_NUM_THREADS=2 (invocation only). n=2 neutral, n=3 and n=4 were not rerun (30 to 50 min each); runtimes 429 s, 470 s, 1621 s (single thread) |
| 12A locked ladder | NOT CONFIRMED: rms 0.0519 (+SO2 0.0511) vs criteria 0.0353 / 0.0355; -15 nm 0.0273 | venus_uv_osso/iron_tests/16_locked_ladder.py | yes, json identical | Extra input enal_tddft/ladder_rule.json. 16 s |
| 13A to 13C S, NH3, H2 | 13A registered "excess" (7.8, x6.0, p 2e-65), read as inconclusive post hoc; 13B no NH3 signal, route B not constrained; 13C no evidence for J | lnms_deconvolution/40_s_nh3_h2.py | yes, json and log identical | 1 s |
| 14 lab bands | L1 0.0337 fits, L2 0.0335 fits, L3 0.0503 does not fit, L4 0.1302 (+SO2 0.0357) does not fit | venus_uv_osso/iron_tests/17_lab_bands.py | yes, json identical | 9 s |
| 15A to 15H | 15A LIGHT and STORE disfavoured; 15B not testable; 15C deep forcing excluded, no class; 15D latitude consistent, solar no evidence; 15E supported; 15F, 15G, 15H consistent | so2_budget/08_run_amendment15_tests.py | yes, both json and the log identical | The script writes to fixed paths next to itself. To avoid overwriting committed outputs it was run as an unchanged copy (md5 checked) in `<scratch>/rerun_failed/so2/mirror/so2_budget/`, with copies of f107_yearly.json and the two research_notes md files it reads. Under 1 s |
| 16A to 16C | 16A not testable; 16B not testable (dln 0.24, error 0.25 > half the change); 16C r 0.78 / 0.90, n 4, p 0.22 / 0.10: no result | none found (scores are stored as text in so2_budget/amendment16_data.json) | not rerunnable as a script. Arithmetic check: ln(160/126) = 0.239, 32/126 = 0.254 > 0.12; t-test of r with n = 4 gives p 0.220 and 0.100: matches | The correlation inputs (paired deep and top SO2) are not stored in a form that a script reads |
| 16E 22 GHz model | not testable by design (water misses thresholds by about 50x and 12x) | so2_budget/09_venus_22ghz_model.py | yes, json identical (line only -0.472 K, SO2 -61.5 K, tau=1 at 18.75 km, 24.6 bar, 586 K) | Input `<scratch>/dl_jplcat` (c018003.cat, c064002.cat). 3 s |
| Script 26 joint 70 + 22 eV PO+ | TECHNICAL FAILURE: stopped at 60 min after 17 of 18 cases; json not written | lnms_deconvolution/26_po_joint22.py | yes for the 17 cases in po_joint22_partial.log (log lines identical, same seed); the 18th case now exists (below). json written to lnms_deconvolution/po_joint22.json and rerun_failed/lnms/po_joint22.json | Runtime 4010 s (67 min) with OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=1, run detached. A first attempt with default BLAS threading ran at 400% CPU but was far slower (the first all-20 case was still unfinished after about 35 min) and was stopped; that thread oversubscription is the likely cause of the original 60 min overrun. Environment change only |

No input was missing for any listed test.

## Script 26: completed run

Command (from lnms_deconvolution/): `python3 -I 26_po_joint22.py <scratch>/dl_pds4_lnms/gas_samples.csv calibration_fits.csv <out> 24_po_below.py 25_po_water.py`,
single-threaded BLAS. All 18 cases finished; the first 17 printed lines match po_joint22_partial.log exactly.

The missing case, 'all 20 scans | parent-like | rest 2.35':
- best PO+/P+ k = 8.36; P+ yield at 22 eV 0.00; rest rise 2.35 (at its bound); PO+ yield parameter t 0.94.
- k = 0 costs 15.5 (2 dlogL); toys p 0.010 (the floor for 100 toys, 1/101).
- 95% upper about 10 (asymmetric, from the grid); profile 0:15.5 1:18.3 2:16.3 3:11.6 4:6.5 6:1.2 8:0.0 10:1.2 12:6.4 15:19.3.
  Like several earlier profiles it is not monotonic between k = 0 and 2 (NOTES already flags this).

Does it change the NOTES conclusion? No. NOTES says that with all 20 scans the coupled and parent-like cases (and
SO+-like with rest 2.35) give k_hat 6 to 12 with k = 0 rejected at the toy floor (p 0.01 to 0.02), and that only
SO+-like with water or 1.1 rest allows k near 0. The 18th case falls in the same group: k_hat 8.4, k = 0 cost 15.5,
p 0.010, close to the SO+-like 2.35 case (7.3, 15.3). The five-scan set (all 9 cases k_hat 0) is unchanged. The
reading stays: with all 20 scans k = 0 is rejected in every case except SO+-like PO+ with the water or 1.1 rest,
and the five scans near 8 km alone do not require PO+. The NOTES line "json not written" is
now out of date: the json exists at lnms_deconvolution/po_joint22.json (NOTES itself was not edited).
