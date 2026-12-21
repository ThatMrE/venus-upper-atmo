# Data and scripts index

This is the map of the repository. For each analysis folder it tells you:

- the question the folder answers,
- the public data it uses, and where to get them,
- the scripts to run, in order,
- where I wrote down the results,
- whether I registered the test before I read the data.

Everything here is taken from the folder notes (`NOTES.md`), the script headers, `organics_lines/PREREGISTRATION.md`, `jcmt_phosphine/PREREGISTRATION.md` and the reports. Where a folder has no notes, this file says so. When this file and a folder's `NOTES.md` disagree, `NOTES.md` wins.

Words used below:

- **Committed** means the file is in this repository.
- **Download** means you must fetch it yourself from the archive named.
- **Amendment N** means a section of `organics_lines/PREREGISTRATION.md`.
- **Post hoc** means the test was designed after the data, or part of it, had been seen. The notes label these.
- **Not stated** means the notes do not say whether the test was registered.
- **Preprint B.n** means Appendix B.n of `reports/Venus clouds preprint.md`.

## Contents

| Folder | Question | Data | Registered? | Result |
|---|---|---|---|---|
| [akatsuki_rs](#akatsuki_rs) | How much X-band radio absorption is there below the clouds, and how much acid vapor does it imply? | Akatsuki radio occultation, JAXA DARTS (download) | Not stated | 69 of 99 profiles pass. Low latitudes hold several times more sub-cloud acid vapor than the poles |
| [akatsuki_uvi](#akatsuki_uvi) | Do the 283 nm (SO2) and 365 nm (unknown absorber) images darken together? | Akatsuki UVI, JAXA DARTS (download) | 03 is Amendment 5 step 5. Rest not stated | The two bands darken together (12 of 14 pairs, r 0.64 to 0.94). Local-time step inconclusive |
| [alma_glycine](#alma_glycine) | Does the ALMA data behind the glycine claim show glycine, or OSSO? | ALMA 2018.1.00879.S (download, spectra committed) | Not stated | No glycine line. The claimed line sits next to an OSSO line. OSSO not detected |
| [alma_injection_recovery](#alma_injection_recovery) | Does the polynomial-baseline method make false lines in the 2019 ALMA phosphine cube? | ALMA 2018.A.00023.S QA3 cubes (download, spectra committed) | Not stated | Calibrated probability 0.04 to 0.83 at the phosphine position: no meaningful line |
| [alma_visibility_injection](#alma_visibility_injection) | Does the image-plane result hold when the raw visibilities are recalibrated and lines are injected? | ALMA 2018.A.00023.S raw ASDMs, about 98 GB (download) | Not stated | Archive cube shows about 15% of a disc-wide line. Two-sided global p 0.17: no detection |
| [formaldehyde](#formaldehyde) | Can formaldehyde made without nitric oxide supply the carbon for acid-made dyes? | Model only (no archive data) | Amendment 21. Glycolic_cold.py post hoc | Validation passed. Enough carbon only if O2 at 60 to 70 km is very low |
| [interactive](#interactive) | (Not an analysis.) Builds the interactive evidence page from the result files. | Result files in this repository, plus the LNMS table (download) | Not applicable | Not applicable |
| [ishell](#ishell) | Can archived IRTF iSHELL night-side spectra measure SO2 at 30 to 40 km? | IRTF iSHELL, IRSA archive, night 2019-01-03 (download) | Amendments 17, 17A, 17B. 19 and 20 post hoc | Stop rule failed every time. No iSHELL SO2 value is reported |
| [jcmt_phosphine](#jcmt_phosphine) | Is there phosphine absorption in public JCMT spectra, 2017 to 2025? | JCMT, CADC, 692 reduced spectra (download) | Yes, `jcmt_phosphine/PREREGISTRATION.md` | No detection in any dataset |
| [lnms_deconvolution](#lnms_deconvolution) | What do the Pioneer Venus probe mass-spectrometer counts say about phosphine, H2S, phosphorus and other species? | Pioneer Venus LNMS table, PDS4 (download) | Mixed: see table in section | Mass-34 excess at 51.3 km favours H2S over phosphine. The phosphorus is real but does not behave like phosphine |
| [norh_transit](#norh_transit) | What radius does Venus's silhouette have in Nobeyama 17 GHz transit images? | Nobeyama Radioheliograph images (source not stated) | Not stated | Not stated in notes |
| [organics_lines](#organics_lines) | Do public millimetre and SOIR infrared spectra show formaldehyde or other small molecules? | JCMT, ALMA, SOIR (download) | Yes: base registration and Amendments 1, 2, 3B | No species reaches z >= 3. Formaldehyde not tested in a sensitive millimetre set |
| [oxygen_aband](#oxygen_aband) | Can the O2 A band in archive ESPRESSO spectra measure O2 at the cloud tops? | ESO ESPRESSO, programme 1102.C-0744(C) (download) | Amendment 22 | Validation failed. Result undefined |
| [reports](#reports) | (Figure scripts for the preprint.) | Result files in this repository | Not applicable | Not applicable |
| [so2_budget](#so2_budget) | Where does SO2 go in the clouds, and can deep SO2 or water be measured from 2011 on? | Published values (committed), JPL catalogues, VLA (download) | Amendments 10A, 15, 16, 16E, 16F, 16F-1, 18A, 18B, 18C. Several post hoc | Water-free storage survives. VLA epoch failed its calibration check |
| [venus_express_occultation](#venus_express_occultation) | Can Venus Express two-frequency radio occultations separate acid vapor from SO2 below the clouds? | ESA PSA VeRa volumes, NAIF kernels (download) | 45 and 46 are Amendment 10D. Rest not stated | Closed-loop data cannot do the S/X split. Open-loop S band reaches about 52 km only |
| [venus_express_soir](#venus_express_soir) | Is there an organic C-H band in the upper haze seen by SOIR? | ESA PSA SPICAV-SOIR level 3 (download) | C-H test not stated. Soir_benzene.py is Amendment 8F | No C-H excess. Formal 95% limit f < 0.011 to 0.015 |
| [venus_occultation](#venus_occultation) | Two-frequency test on Magellan occultation absorptivity (orbits 3212 to 3214) | Magellan absorptivity tables (source not stated) | Not stated | Not stated in notes |
| [venus_uv_osso](#venus_uv_osso) | What absorbs the ultraviolet light: OSSO, ferric chloride, organics, or dyes? | MESSENGER MASCS VIRS (PDS), SPICAV UV (PSA), lab spectra (download) | Mixed: Amendments 3A, 4, 5, 6B, 8E, 10B, 11A, 11B, 12A, 14. Some post hoc | Ferric chloride fits the shape but fails on supply. Calculated OSSO fits worse. Dye bands fit but are not favoured |
| [virtis](#virtis) | Do VIRTIS-H night-side band ratios show a change in deep SO2 or water between 2006 to 2007 and 2011? | ESA PSA VIRTIS (download) | Amendment 18 | Null tests undefined, so no 2011 value is reported |
| [vla](#vla) | Which archived VLA Venus data could give deep SO2 from 2011 on? | NRAO archive metadata (download needs NRAO request) | Amendment 18A | Only two 2011 blocks fit the design. The VLA test stays stopped |

## Data hygiene

Please follow these rules when you rerun anything.

1. **Keep downloads outside the repository.** Put each download in its own new, empty directory, away from this checkout. Do not put archive files inside the analysis folders. Downloaded files are untrusted input.
2. **Pass paths as arguments.** The scripts take their input and output paths on the command line, as the usage lines below show. Do not `cd` into a data directory to run a script.
3. **Run Python that reads downloaded data with `python3 -I`.** Isolated mode stops Python from importing a stray module that happens to sit next to the data or in the current directory. The usage lines below already include `-I` where the authors used it.
4. **Some scripts break rule 2.** A few shell drivers and scripts contain fixed scratch paths from the original session (for example `/tmp/...` or `/home/user/...`). They are listed in each section. Edit those paths before you run them.

Python dependencies used across the scripts include numpy, scipy, astropy, matplotlib, pandas and emcee. Some folders need extra packages: CASA (`casatasks`, `casatools`), PySCF, RDKit, sbi or miepython. Each section names them.

---

## akatsuki_rs

**Question.** How much X-band radio absorption is there below the clouds in the Akatsuki radio occultations, and how much sulfuric acid vapor does it imply?

**Input data.**
- JAXA DARTS, no login:
  - L2 Doppler and signal level (84 passes): https://data.darts.isas.jaxa.jp/pub/pds3/vco-v-rs-3-occ-v1.0/
  - L3 bending and refractivity, and L4 T(p) profiles (137 profiles, 2016-03-03 to 2024-04-24): https://data.darts.isas.jaxa.jp/pub/pds3/vco-v-rs-5-occ-v1.0/
- Download. The file lists `l2_urls.txt`, `l3_urls.txt` and `l4_urls.txt` are committed. Put L2, L3 and L4 in separate directories.
- `03_vapor.py` also needs `occ_lib.py` (in `venus_occultation/`) and `18_expected.py` (in `venus_express_occultation/`).

**Scripts, in run order.**
1. `python3 -I 01_absorption.py l2dir l3dir l4dir absorption.json > absorption.log`
2. `python3 -I 02_summary.py absorption.json summary.json`
3. `python3 -I 03_vapor.py absorption.json l4dir occ_lib_dir exp18.py out.json`

**Outputs.** Committed: `absorption.json`, `absorption_pass.json`, `absorption.log`, `summary.json`, `vapor.json`, `vapor.log`. Results are in `akatsuki_rs/NOTES.md` (Results, Vapor).

**Registration.** Not stated.

**Result.** 99 profiles were built and 69 pass the above-cloud check. Fitted vapor peak: median 23 ppm at |lat| < 30, 16 ppm at 30 to 60, about 0 ppm polar. The notes read this as "low latitudes carry several times more sub-cloud acid vapor than the poles", not as precise ppm.

**Special requirements.** None beyond the download.

---

## akatsuki_uvi

**Question.** Do the Akatsuki UVI 283 nm (SO2 band) and 365 nm (unknown absorber) images darken together, and how does their ratio change with latitude and time?

**Input data.**
- JAXA DARTS, no login:
  - Calibrated radiance (L2b): `vco-v-uvi-3-cdr-v1.0` (volumes `vcouvi_1001` to `vcouvi_1007`).
  - Geometry: `vco-v-uvi-3-sedr-v1.0` (volumes `vcouvi_2001` to `vcouvi_2007`).
  - Base URL used by the fetch script: https://data.darts.isas.jaxa.jp/pub/pds3
- `picks.txt` (32 orbits) is committed. `01_fetch_pairs.sh` downloads the pairs.
- Solar spectrum: TSIS-1 HSRS (`TSIS_HSRS.csv`), download. `venus_uv_osso/NOTES.md` names LASP LISIRD as the source.

**Scripts, in run order.**
1. `01_fetch_pairs.sh picks.txt outdir`
2. `python3 -I 02_pair_analysis.py pairdir solar_csv out.json` (notes: `python3 -I 02_pair_analysis.py dir TSIS_HSRS.csv uvi_pairs.json > uvi_pairs.log`)
3. `python3 -I 03_localtime.py pairdir solar_csv out.json`

**Outputs.** Committed: `uvi_pairs.json`, `uvi_pairs.log`, `localtime.json`, `localtime.log`. Results are in `akatsuki_uvi/NOTES.md`. Step 5 of Amendment 5 is reported in `venus_uv_osso/NOTES.md` ("Three explanations for the iron shortfall"). `uvi_pairs.json` is also an input to `venus_uv_osso/iron_tests/13_akatsuki_discriminator.py` (Amendment 11A).

**Registration.** `03_localtime.py` is Amendment 5, step 5. The pair analysis: not stated.

**Result.** 14 usable pairs (December 2015 to June 2021). 12 of 14 have contrast correlation r 0.64 to 0.94. The 283/365 ratio is lowest near the equator. The local-time test (Amendment 5 step 5) is inconclusive.

**Special requirements.** None beyond the download.

---

## alma_glycine

**Question.** Does the ALMA data behind the glycine claim (arXiv 2010.06211) show glycine, and does it show OSSO (cis-S2O2), which the same project was built to find?

**Input data.**
- ALMA project 2018.1.00879.S, ACA 7 m, 8 Jan 2019, member `uid://A001/X133d/X16a2`. Archive product tar (513 MB) from the ESO ALMA portal. Only the `Venus_sci` cube and continuum pbcor FITS are used. Download.
- CDMS line catalogue `.cat` files in one directory (`CATDIR`). Download.
- Committed: `spectra.npz` (the extracted spectra), so steps 2 onward can run without the ALMA download.

**Scripts, in run order.**
1. `python3 -I 00_line_census.py CATDIR OUT.txt`
2. `python3 -I 01_extract_spectra.py <dir with product FITS> spectra.npz`
3. `python3 -I 02_injection_recovery.py spectra.npz CATDIR results.json`
4. `python3 -I 03_figure.py spectra.npz results.json out.png`
5. `[REGION=template] python3 -I 04_osso_stack.py spectra.npz CATDIR results_osso.json`
6. `python3 -I 05_osso_figure.py results_osso_template.json out.png`

**Outputs.** Committed: `line_census.txt`, `spectra.npz`, `results.json`, `results_osso.json`, `results_osso_template.json`, `osso_disc.log`, `osso_template.log`, `alma_glycine_test.png`, `alma_osso_test.png`. Results are in `alma_glycine/NOTES.md` and preprint B.4 and B.5.

**Registration.** Not stated.

**Result.** At the claimed 261.879 GHz line the whole-disc SNR is -0.2 to -3.4 over 9 recipes. That line is 1.35 km/s from an OSSO line. OSSO is not detected (template SNR +0.3 to +1.4). The notes give 3-sigma column limits.

**Special requirements.** None beyond the download.

---

## alma_injection_recovery

**Question.** Does the polynomial-baseline method used in the phosphine dispute make false lines in the 2019 ALMA cube, and what is the calibrated probability of the dip at the phosphine frequency?

**Input data.**
- ALMA project 2018.A.00023.S, QA3 product cubes (the three product FITS files: continuum, `spw25_45_65` cube, `spw27_47_67` cube). Member OUS `uid://A001/X13b3/X1f` (preprint B.2). Download from the ALMA archive.
- Committed: `spectra.npz`, so steps 2 and 3 run without the download.

**Scripts, in run order.**
1. `python3 -I 01_extract_spectra.py <dir with the three product FITS files> spectra.npz`
2. `python3 -I 02_injection_recovery.py spectra.npz results.json`
3. `python3 -I 03_figure.py` (reads `spectra.npz` and `results.json` from the current directory)

**Outputs.** Committed: `spectra.npz`, `results.json`, `alma_injection_recovery.png`. There is no `NOTES.md` in this folder. Results are in preprint B.2.

**Registration.** Not stated.

**Result.** Measured depth at the phosphine frequency -4.2e-5 to +1.5e-5 of the continuum. Calibrated one-sided probability 0.04 to 0.83 across 15 recipes. Line-free surrogates exceed naive 3 sigma in 30% to 82% of cases. No statistically meaningful line.

**Special requirements.** None beyond the download.

---

## alma_visibility_injection

**Question.** Does the image-plane result hold when the raw ALMA visibilities are recalibrated, and how much of a disc-wide line does the archive cube recover?

**Input data.**
- ALMA project 2018.A.00023.S, raw ASDMs of two execution blocks, `uid___A002_Xd90607_X10526` and `uid___A002_Xd90607_X10f75`. Fetch URL pattern (from `02_fetch_scan.sh`): `https://almascience.eso.org/dataPortal/2018.A.00023.S_uid___A002_Xd90607_<EB>.asdm.sdm.tar`. About 98 GB in total (preprint B.3). Download.
- The observatory's stored calibration tables for each block. Download.
- Raw and intermediate data were in a session scratch area and are not preserved.

**Scripts, in run order.**
1. `python3 00_tar_index.py <url> <index.json>`
2. `python3 01_fetch_members.py <url> <index.json> <destdir> <regex> [<regex> ...]`
3. `02_fetch_scan.sh <EB suffix, X10526 or X10f75> <scan number>`
4. `python3 03_import_calibrate_scan.py <X10526|X10f75> <scan> <workdir> <outdir> [keep]`
5. `04_batch_driver.sh <EB> <scan> [<scan> ...]` (runs steps 3 and 4 per scan)
6. `python3 03b_commutation_test.py <lazy raw MS of the scan> <binned calibrated MS of the scan> <workdir> <out.json>`
7. `python3 04b_concat.py <binned dir> <out Venus.ms> <EB> [<EB>]`
8. `python3 05_selfcal_image.py <Venus.ms (pre-selfcal, spw 0,1,2 = science spw 25,45,65)> <casedir> <tag> [--inject FWHM_kms DEPTH V0_kms] [--uvmin METRES] [--keepms]`
9. `07_run_queue.sh <queue name> "<fwhm> <depth> <v0>" ...` (runs step 8 for each injection case)
10. `python3 -I 06_analyze.py <casedir> <archive product dir> <image-plane results.json> <out results.json> [<checkpointA json>]`
11. `python3 -I 08_figure.py results.json alma_visibility_injection.png`
12. `python3 -I 09_surrogate_pvalues.py <casedir> <out.json>`

Helpers: `extract_lib.py` (spectrum extraction and baseline recipes), `inject_lib.py` (visibility-plane injection).

**Outputs.** Committed: `results.json`, `results_partial_2cases.json`, `checkpointA_EB1_results.json`, `commutation_test.json`, `selfcal_gain_perturbation.json`, `surrogate_pvalues.json`, `surrogate_pvalues.log`, `surrogate_injection.log`, `alma_visibility_injection.png`. Results are in `alma_visibility_injection/NOTES.md` and preprint B.3.

**Registration.** Not stated.

**Result.** The archive-style cube shows about 0.15 of a disc-wide line, at any position and depth tested. Two-sided global p 0.17 (0.22 with baselines over 33 m): no detection. Even an injected line of depth 1e-4 gives two-sided p 0.07 to 0.15, so this data set cannot confirm such a line.

**Special requirements.**
- CASA 6.7.6 (`casatasks`, `casatools`) for steps 4 and onward.
- About 98 GB of raw data, processed in scan batches.
- Fixed scratch paths in `02_fetch_scan.sh`, `04_batch_driver.sh`, `07_run_queue.sh`, `03_import_calibrate_scan.py`, `03b_commutation_test.py` and `extract_lib.py`. Edit them first.

---

## formaldehyde

**Question.** If nitric oxide is removed from a formaldehyde photochemistry model, can formaldehyde supply enough carbon to the droplets for acid-made dyes?

**Input data.** None from archives. This is a reduced photochemical model, with rates listed in Amendment 21 and in the script. `glycolic_cold.py` reads TD-DFT results committed in `venus_uv_osso/enal_tddft/`.

**Scripts, in run order.**
1. `python3 -I hcho_no.py <out_dir>`
2. `python3 -I o2_threshold.py <out_dir>`
3. `python3 -I fig_o2.py <out_dir>`
4. `python3 -I glycolic_cold.py <repo_root> <out_dir>`

**Outputs.** Committed in `formaldehyde/out/`: `hcho_no_grid.json`, `o2_threshold.json`, `hcho_o2_no.png` (copied to `reports/fig_hcho_o2_no.png`), `dye_eps_glycolic_cold.json`. There is no `NOTES.md` in this folder. Results are in `lnms_deconvolution/NOTES.md` ("Amendment 21 result" and "Dye absorption strength and cold glycolic acid timing") and preprint B.13.

**Registration.** `hcho_no.py`, `o2_threshold.py`, `fig_o2.py`: Amendment 21. `glycolic_cold.py`: post hoc.

**Result.** Validation passed (12 of 120 grid points reproduce the published NO effect). The NO-free carbon flux meets the registered need at paper-like points, but only if O2 at 60 to 70 km is very low (below about 1 to 20 ppb for mid-range H2S).

**Special requirements.** None.

---

## interactive

**Question.** Not an analysis. This folder builds the interactive evidence walkthrough, live at https://venus-cloud-evidence.netlify.app.

**Input data.** The result files of each test (committed), plus the Pioneer Venus LNMS table `gas_samples.csv` from https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/data/gas_samples.csv (download).

**Scripts, in run order.**
1. `python3 -I interactive/build_evidence.py <path to gas_samples.csv> interactive/evidence.json` (run from the repository root)
2. `interactive/deploy/prepare_site.sh <empty output dir>`. It also copies the preprint PDF, `reports/arxiv/venus_clouds_preprint.pdf`, so rebuild that first (`reports/arxiv/build_pdf.py`) after any edit to the preprint.
3. Column figure (optional, after any edit to the layer data in `template.html`): see `interactive/atmo_figure/README.md`. It extracts the layer ledgers from the page and redraws `atmo_breakdown.webp`. It needs matplotlib, pypubfigs and Pillow.

**Outputs.** Committed: `evidence.json`, `index.html`, `template.html`, `dyes.webp`, `atmo_breakdown.webp`, the figure ledgers and SVG and PDF in `interactive/atmo_figure/`, and the deploy files in `interactive/deploy/`.

**Registration.** Not applicable.

**Result.** Not applicable. The header of `build_evidence.py` says every number except the published claim values is read from the results files.

**Special requirements.** None.

---

## ishell

**Question.** Can archived IRTF iSHELL night-side spectra measure SO2 at 30 to 40 km, after first reproducing a published value on the same night?

**Input data.**
- NASA IRTF archive at IRSA (https://irsa.ipac.caltech.edu/Missions/irtf.html). iSHELL program 2018B028, night 2019-01-03 (`research_notes/amendment16_below_cloud_data.md`). Download.
- Frames used (`lnms_deconvolution/NOTES.md`, Amendment 17): Venus 96 to 103 (sky 88 to 91), star HR4567 1 to 4 (sky 5 to 8), K3 flats 00134 to 00138, guider (ike) images, ThAr arc.
- Line lists and constants, download: HITRAN 2020. ExoMol UCL-4000 12C16O2 (Amendment 17A, used because HITEMP needs a hitran.org login). NIST Th and Ar lines. A 75 wt% H2SO4 refractive index file from the HITRAN aerosol archive. A JPL Horizons table.
- Committed: reduction products in `ishell/out/` (wavelength grids, telluric fits, frame latitudes, fit results).

**Scripts, in run order.** The notes name 05f, 05h, 05i and 05j as the wavelength steps that worked, and 06b then 06c as the telluric steps used.
1. `python3 -I 01_trace_orders.py <out.npz> <flat1.fits> [flat2.fits ...]`
2. `python3 -I 02_guider_geometry.py <out.json> <Venus diameter arcsec, 0 = fit radius> <ike fits ...>`
3. `python3 -I 03_frame_latitudes.py <guider_geom.json> <horizons.txt> <out.json> <venus frame fits ...>`
4. `python3 -I 04_extract.py <orders.npz> <out.npz> --sky <sky fits ...> --obj <venus fits ...>`
5. `python3 -I 05f_wide_xcorr.py <hitran_wide dir> <star spec.npz> <out.json> <order> [<order> ...]`
6. `python3 -I 05h_wavecal_lines_final.py <template_T.npy> <star spec.npz> <05g json> <out.json>`
7. `python3 -I 05i_write_wavegrid.py <05h json> <template_T.npy> <star.npz> <venus.npz> <out.npz> <out.png>`
8. `python3 -I 05j_wavecal_perorder.py <template_T.npy> <star.npz> <wavegrid.npz> <out wavegrid.npz>`
9. `python3 -I 06b_telluric_layers.py <hitran dir> <star.npz> <wavegrid.npz> <star airmass> <out prefix> [n_iter=3]`
10. `python3 -I 06c_telluric_quadwave.py <tau cache.npz> <star.npz> <wavegrid.npz> <airmass> <out prefix> [n_iter=4]`
11. `python3 -I 07_ucl4000_extract.py <states.bz2> <trans.bz2> <pf> <out.npz>`
12. `python3 -I 08_venus_xsec.py <hitran dir> <ucl npz> <out npz> [top km, default 60]`
13. `python3 -I 09_venus_fit.py <xsec.npz> <telluric.npz> <wavegrid.npz> <star.npz> <venus.npz> <venus airmass> <grid offset> <mode: scatter|so2> <linelist: H|U> <b: 20|14|26> <out json> [tc=1]` (Amendment 17)
14. `python3 -I cloud_optics.py <palmer_williams_h2so4.dat> <out.npz>` (Amendment 19)
15. `python3 -I 10_venus_fit_scatter.py <xsec70.npz> <cloud_optics.npz> <telluric.npz> <wavegrid.npz> <star.npz> <venus.npz> <venus airmass> <grid offset> <mode> <linelist: H|U> <b: 20|14|26> <out json> [eval params]` (Amendment 19, with env `A20_WINGS`, `A20_VAR`, `A20_ORDERS` for Amendment 20)
16. `python3 -I 08b_ph_wings.py <CO2_ph.data (3450-4950)> <ucl npz> <xsec70.npz> <out.npz>` (Amendment 20)
17. `python3 -I 11_virtis_sensitivity.py <m09|m19> <xsec.npz> <linelist H|U> <b> <fc> <out.json> [cloud_optics.npz fcl] [mu]` (conversion factor for Amendment 18)

Dead ends, kept for the record (notes: they assumed a wrong dispersion): `05_wavecal.py`, `05b_wavecal_global.py`, `05c_wavecal_lines.py`, `05d_wavecal_arc.py`, `05e_wavecal_global_arc.py`, `05g_wavecal_refine.py`. `06_telluric_fit.py` was not usable. Helpers: `lbl.py`, `rt_scatter.py`. Diagnostics with no documented usage: `diag_shiftmap.py`, `diag_vplot.py` (usage: see script header).

**Outputs.** Committed in `ishell/out/`, including `out/venus_fit/`, `out/rt_scatter/` and `out/a20/`. There is no `NOTES.md` in this folder. Results are in `lnms_deconvolution/NOTES.md` (Amendment 17, 17A, 19 and 20 results), preprint B.11, and `reports/fig05_ishell_validation.png`.

**Registration.** Amendments 17, 17A and 17B. Amendment 19 (scattering cloud) and Amendment 20 (CO2 far-wing shape) are labelled post hoc.

**Result.** Validation failed every time. Amendment 17 excluded the validation frames (scattered-light term 0.66, limit 0.5). Amendments 19 and 20 fitted SO2 to 0 ppm against the target 160 +/- 8. No iSHELL SO2 or CO value is reported, and the iSHELL chain is stopped for this project.

**Special requirements.** HITRAN and ExoMol downloads. HITEMP needs a hitran.org account (not used).

---

## jcmt_phosphine

**Question.** Is there phosphine 1-0 absorption (266.9445 GHz) in the public JCMT Venus spectra from 2017 to 2025, under a test registered before any spectrum was downloaded?

**Input data.**
- CADC, collection JCMT, target Venus. Projects S16BP007 (D1, 2017), M20AD002 (D2, 2020), M22AL006 (D3 2022 and D4 2023), R25AP008 (D5, 2025). See the table in `jcmt_phosphine/PREREGISTRATION.md`, section 2.
- 692 per-observation reduced spectra (CADC calibration level 2, `_obs_` products covering 266.9445 GHz). Download.
- The CADC query is recorded in `research_notes/Open items December 2026/jcmt_phosphine_data.md` and `jcmt_venus_cadc_tap_2026-12-15.csv` (committed).
- JPL line catalogue directory (`catdir`), download. `01_index.py` queries JPL Horizons online.
- Committed: `linelist.json`, `results_blinded.json`, `results_unblinded.json`. The FITS files and `index.json` are not committed.

**Scripts, in run order.**
1. `python3 -I 00_linelist.py catdir out.json`
2. `python3 -I 01_index.py <fits dir> <out index.json>`
3. `python3 -I 02_test.py <fits dir> <index.json> <linelist.json> <out.json> [--unblind] [--velosys-sign +1|-1] [--no-inject]` (blinded unless `--unblind`)
4. `python3 -I 03_figure.py results_unblinded.json out.png`

**Outputs.** Committed: `results_blinded.json`, `results_unblinded.json`, `jcmt_preregistered_test.png`. Results are in `jcmt_phosphine/NOTES.md` (with five recorded deviations) and preprint B.10.

**Registration.** Yes. `jcmt_phosphine/PREREGISTRATION.md`, commit f06a7ff, pushed before any spectrum was downloaded. Unblinded once, after commit cb7fba6.

**Result.** No detection in any dataset (one-sided p 0.09 to 1.00 against the registered p <= 0.01).

**Special requirements.** None beyond the download. Three 2017 observations have no reduced product in the archive. The raw-data fallback needs the Starlink ACSIS chain and was not run.

---

## lnms_deconvolution

**Question.** What do the Pioneer Venus Large Probe neutral mass spectrometer (LNMS) counts from 1978 say about phosphine, H2S, phosphorus, iron, benzene and other species in and below the clouds?

**Input data.**
- PDS4 bundle `pv_lnms_gas_samples` at the PDS Atmospheres Node: https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/data/gas_samples.csv (DOI 10.17189/n23p-9r21, per `research_notes/Venus cloud biosignatures and life detection/open_datasets_and_access.md`). Download. Not committed.
- The scanned printout used for the transcription check is NSSDCA collection PSPA-00649 (same research note).
- Reference spectra for some scripts (NIST mass spectra: `nist_dir`, `benzene.jdx`, `dmso_jdx`, `p4.jdx`, `pcl3.jdx`). Download.
- Committed: `calibration_fits.csv` and every results file listed below.

**Scripts, in run order.** Each script's usage is copied from its header. `gas_samples.csv` is the downloaded table and `calibration_fits.csv` is committed.

| Script | Usage | Main output (committed) | Registration |
|---|---|---|---|
| 01_calibrate_peak_shape.py | usage: see script header | `calibration_fits.csv` | not stated |
| 02_deconvolve.py | `python3 -I 02_deconvolve.py gas_samples.csv calibration_fits.csv outdir [h2o2]` | `results.csv`, `results_h2o2.csv`, `run_base.log`, `run_h2o2.log` | not stated |
| 03_model_comparison.py | `python3 -I 03_model_comparison.py gas_samples.csv calibration_fits.csv` | stdout | not stated |
| 04_key_scan_51km.py | `python3 -I 04_key_scan_51km.py gas_samples.csv calibration_fits.csv` | `key_scan_51km.json`, `chain_51km_baseline.npy` | not stated |
| 05_figure.py | `python3 -I 05_figure.py` | `lnms_deconvolution.png` | not stated |
| 06_aerosol_pyrolysis.py | `python3 -I 06_aerosol_pyrolysis.py gas_samples.csv outdir` | `aerosol_pyrolysis.json` | not stated |
| 07_pyrolysis_checks.py | `python3 -I 07_pyrolysis_checks.py gas_samples.csv aerosol_pyrolysis.json` | `aerosol_pyrolysis_checks.json` | not stated |
| 08_pyrolysis_figure.py | from NOTES.md: `python3 -I 08_pyrolysis_figure.py gas_samples.csv aerosol_pyrolysis.json lnms_aerosol_pyrolysis.png` | `lnms_aerosol_pyrolysis.png` | not stated |
| 09_scan51_checks.py | `python3 -I 09_scan51_checks.py gas_samples.csv outdir` | `scan51_checks.json` | not stated |
| 10_nonlinearity.py | `python3 -I 10_nonlinearity.py gas_samples.csv outdir` (superseded by 11) | `nonlinearity.json` | not stated |
| 11_background_model.py | `python3 -I 11_background_model.py gas_samples.csv outdir` | `background_model.json`, `background_model_z.csv` | not stated |
| 12_h2s_release_fit.py | `python3 -I 12_h2s_release_fit.py gas_samples.csv aerosol_pyrolysis.json outdir` | `h2s_release_fit.json` | not stated |
| 13_h2s_mixing_ratio.py | `python3 -I 13_h2s_mixing_ratio.py gas_samples.csv h2s_release_fit.json outdir` | `h2s_mixing_ratio.json` | not stated |
| 14_h2s_profile_figure.py | `python3 -I 14_h2s_profile_figure.py h2s_mixing_ratio.json out.png` | `lnms_h2s_profile.png` | not stated |
| 15_pplus_overlap.py | `python3 -I 15_pplus_overlap.py gas_samples.csv calibration_fits.csv outdir` | `pplus_overlap.json` | not stated |
| 16_ion_31006.py | `python3 -I 16_ion_31006.py gas_samples.csv calibration_fits.csv outdir` | `ion_31006.json` | not stated |
| 17_instrument_fragments.py | `python3 -I 17_instrument_fragments.py gas_samples.csv calibration_fits.csv outdir` | `instrument_fragments.json` | not stated |
| 18_pplus_energy.py | `python3 -I 18_pplus_energy.py gas_samples.csv calibration_fits.csv outdir` | `pplus_energy.json` | not stated |
| 19_filament_cracking.py | `python3 -I 19_filament_cracking.py gas_samples.csv calibration_fits.csv outdir` | `filament_cracking.json` | not stated |
| 20_po_oxygen.py | `python3 -I 20_po_oxygen.py gas_samples.csv calibration_fits.csv outdir` | `po_oxygen.json` | not stated |
| 21_pplus_energy_o18.py | `python3 -I 21_pplus_energy_o18.py gas_samples.csv calibration_fits.csv outdir` | `pplus_energy_o18.json` | not stated |
| 22_mass34_parent.py | `python3 -I 22_mass34_parent.py gas_samples.csv calibration_fits.csv outdir` | `mass34_parent.json` | not stated |
| 23_po_parent.py | `python3 -I 23_po_parent.py gas_samples.csv calibration_fits.csv outdir` | `po_parent.json` | not stated |
| 24_po_below.py | `python3 -I 24_po_below.py gas_samples.csv calibration_fits.csv outdir` | `po_below.json` | not stated |
| 24b_po_below_subsets.py | `python3 -I 24b_po_below_subsets.py gas_samples.csv calibration_fits.csv outdir 24_po_below.py` | see NOTES.md | not stated |
| 25_po_water.py | `python3 -I 25_po_water.py gas_samples.csv calibration_fits.csv outdir 24_po_below.py` | `po_water.json` | not stated |
| 25b_po_water_k0.py | `python3 -I 25b_po_water_k0.py gas_samples.csv calibration_fits.csv outdir 24_po_below.py 25_po_water.py` | `po_water_k0.json` | not stated |
| 26_po_joint22.py | `python3 -I 26_po_joint22.py gas_samples.csv calibration_fits.csv outdir 24_po_below.py 25_po_water.py` | `po_joint22.json`, `po_joint22_partial.log` | not stated |
| 27_mass47_identity.py | `python3 -I 27_mass47_identity.py gas_samples.csv calibration_fits.csv outdir nist_dir` | `mass47_identity.json` | not stated |
| 28_sulfur_organic_mix.py | `python3 -I 28_sulfur_organic_mix.py gas_samples.csv calibration_fits.csv outdir nist_dir [ntoys]` | `sulfur_organic_mix.json` | not stated |
| 29_so_fall_dmso.py | `python3 -I 29_so_fall_dmso.py gas_samples.csv calibration_fits.csv 28_sulfur_organic_mix.py nist_m47_dir dmso_jdx` | `so_fall_dmso.log` | not stated |
| 30_dmso_solvent_water.py | `python3 -I 30_dmso_solvent_water.py gas_samples.csv calibration_fits.csv 28_sulfur_organic_mix.py nist_dir dmso_jdx outdir` | `dmso_solvent_water.json`, `.log` | not stated |
| 31_feo_vs_cl2.py | `python3 -I 31_feo_vs_cl2.py gas_samples.csv out.json` | `feo_vs_cl2.json`, `.log` | Amendment 6A |
| 32_artifact_tests.py | `python3 -I 32_artifact_tests.py gas_samples.csv out.json` | `artifact_tests.json`, `.log` | Amendment 7 (notes: rules written after a first look at the counts) |
| 33_posthoc_tracers.py | `python3 -I 33_posthoc_tracers.py gas_samples.csv benzene.jdx out.json` | `posthoc_tracers.json`, `.log` | post hoc |
| 34_benzene.py | `python3 -I 34_benzene.py gas_samples.csv benzene.jdx out.json` | `benzene_lnms.json`, `.log` | Amendment 8A to 8D |
| 35_so2_corelease.py | `python3 -I 35_so2_corelease.py gas_samples.csv out.json` | `so2_corelease.json`, `.log` | Amendment 9A |
| 36_posthoc_sealant.py | `python3 -I 36_posthoc_sealant.py gas_samples.csv out.json` | `posthoc_sealant.json`, `.log` | post hoc |
| 37_p_carrier.py | `python3 -I 37_p_carrier.py gas_samples.csv out.json [p4.jdx] [pcl3.jdx]` | `p_carrier.json` | Amendment 10C |
| 38_p_energy_dependence.py | `python3 -I 38_p_energy_dependence.py gas_samples.csv out.json [normalizer mass]` | `p_energy_dependence.json`, `p_energy_dependence_co2main.json`, `.log` | post hoc |
| 39_p_quantity.py | `python3 -I 39_p_quantity.py p_energy_dependence.json out.json` | `p_quantity.json`, `.log` | post hoc |
| 40_s_nh3_h2.py | `python3 -I 40_s_nh3_h2.py gas_samples.csv out.json` | `s_nh3_h2.json`, `.log` | Amendment 13 |
| 41_phosphoric_acid.py | `python3 -I 41_phosphoric_acid.py gas_samples.csv calibration_fits.csv outdir` | `phosphoric_acid.json`, `.log` | Amendment 23 |

**Outputs.** Also committed: `lnms_deconvolution.png`, `lnms_aerosol_pyrolysis.png`, `lnms_h2s_profile.png`. Results for every script are in `lnms_deconvolution/NOTES.md`, one section per script or amendment. This file also holds the result write-ups for Amendments 10 to 23 from other folders. See also preprint B.1.

**Registration.** See the table. Scripts 01 to 30: not stated in the notes.

**Result.** The mass-34 excess at 51.3 km is modest and real, and H2S is favoured over phosphine. The phosphorus ion is real but does not behave like a phosphine fragment (README: more like phosphorus in cloud particles than phosphine gas). Amendment 23: phosphoric acid reaching the ion source intact is excluded (route (i), p 0.0039 at 22 eV).

**Special requirements.** emcee (scripts 02, 04, 06), pandas. Script 22 runs for about 15 minutes.

---

## norh_transit

**Question.** What radius does Venus's silhouette have in Nobeyama Radioheliograph 17 GHz images taken during a transit?

**Input data.** Nobeyama Radioheliograph 17 GHz transit images (`ifa` files). The archive and the exact files are not stated in the repository. The output file names refer to 2004 and 2012. The scripts take the Venus distance in AU as an argument.

**Scripts, in run order.**
1. `python3 -I 01_measure_venus.py <dir_of_ifa_files> <out.json> <AU_distance>`
2. `python3 -I 02_radius_grid.py <dir> <res.json from 01> <out.json>`

Helper: `01_model.py` (disc model, imported by 02).

**Outputs.** Committed: `res2004.json`, `res2012.json`, `grid2004.json`, `grid2012.json`. There is no `NOTES.md`, and no report section was found for this folder.

**Registration.** Not stated.

**Result.** Not stated in notes.

**Special requirements.** None known.

---

## organics_lines

**Question.** Do public millimetre spectra (JCMT, ALMA) and Venus Express SOIR infrared spectra show formaldehyde or other small molecules that acid-driven organic chemistry or life could make?

**Input data.**
- Base search (sets J22, J23, J25, A12, ACA, see the table in `PREREGISTRATION.md`, "Data"):
  - JCMT: the same files, index and quality cut as `jcmt_phosphine`. Download.
  - A12: ALMA 2019 12 m archive cubes (2018.A.00023.S, as in `alma_injection_recovery`).
  - ACA: ALMA 2018.1.00879.S cubes (as in `alma_glycine`).
- Amendment 1 sets: TP21 and ACA21 (ALMA 2021.2.00096.S) and TP16 (ALMA 2016.1.01489.T). Download.
- Amendment 3B: raw total-power ASDM `uid://A002/Xf8816f/X749f` of 2021.2.00096.S. Download.
- Amendment 2: SOIR order files (npz, made by `venus_express_soir/soir_fetch.sh`), SOIR calibration files, and HITRAN line lists 2450 to 3350 cm-1 from the HITRAN API. Download.
- JPL line catalogue directory and a CDMS-style `catdir.cat`. Download.
- Spectra and archive downloads are not committed.

**Scripts, in run order.**
1. `python3 -I 01_build_spectra.py <jcmt fits dir> <jcmt index.json> <alma 12m spectra.npz> <aca spectra.npz> out.npz`
2. `python3 -I 03_build_extra.py <TP21 dir> <ACA21 dir> <TP16 dir> out.npz` (Amendment 1)
3. `python3 -I 02_search.py spectra.npz[,more.npz] <JPL catalogue dir> <catdir.cat> out.json`
4. `python3 -I 04_figure.py results.json out.png`
5. `python3 -I 05_soir_gas.py <soir npz dir> <soir calib dir> <hitran par dir> out.json` (Amendment 2)
6. `python3 -I 06_soir_figure.py soir_gas.json out.png`
7. `python3 -I 07_tp21_raw.py <asdm dir> <member calibration dir> <outdir>` (run from an empty work directory, Amendment 3B)
8. `python3 -I 08_tp21_spectrum.py <fits dir> out.npz`
9. `python3 -I 09_tp21_figure.py org_spectra_tp21raw.npz out.png`

**Outputs.** Committed: `results.json`, `search.log`, `organics_mm_search.png`, `soir_gas_results.json`, `soir_gas.log`, `soir_gas_search.png`, `results_tp21raw.json`, `search_tp21raw.log`, `tp21raw_search.png`. Results are in `organics_lines/NOTES.md`.

**Registration.** Base search: `PREREGISTRATION.md` (commit 6f81fe0). Amendment 1 (commit b51df3f), Amendment 2 (SOIR gas search), Amendment 3B (TP21 raw data). This file also holds Amendments 3A to 23 for other folders.

**Result.** No tested species shows absorption with z >= 3 in any set. Formaldehyde is not tested in a sensitive millimetre set. In SOIR it is not detected at 70 to 100 km (3-sigma about 0.4 ppb on the model scale, 5 to 20 ppb after the HCl scale correction). The TP21 raw rerun stays a non-result (HDO control z 3.6, below the z >= 4 bar).

**Special requirements.** CASA 6.7.6 for `07_tp21_raw.py`.

---

## oxygen_aband

**Question.** Can the O2 A band (759 to 771 nm) in archive ESPRESSO spectra measure molecular oxygen at the Venus cloud tops?

**Input data.**
- ESO Phase 3, 17 reduced ESPRESSO spectra of Venus, programme 1102.C-0744(C), 2018-09-02 and 2018-09-03, R = 190,000. Download. The script expects `dl_<ADP id>/spec.fits` in the data directory.
- HITRAN records `o2a.par` and `h2o.par`. Download.
- A 2005 high-resolution solar irradiance file with telluric lines removed, `irradthuwl.dat` (named in the script header). Download.
- The script queries JPL Horizons online.

**Scripts, in run order.**
1. `python3 -I o2_aband.py <data_dir> <hitran_dir> <kurucz_file> <out_dir> [stage]` (stage `validate` or `final`)
2. `python3 -I fig_null.py out`

**Outputs.** Committed: `out/o2_aband_validate.json`, `out/validate_run.txt`, `out/o2_null_scan.png` (copied to `reports/fig_o2_null_scan.png`), `out_validate.log`. There is no `NOTES.md` in this folder. Results are in `lnms_deconvolution/NOTES.md` ("Amendment 22 result").

**Registration.** Amendment 22.

**Result.** Validation failed (empirical noise 34.8 ppm, no injection reached 5 sigma), so the result is undefined and no upper limit is claimed. The notes also report a breach of blinding in full.

**Special requirements.** None beyond the downloads.

---

## reports

**Question.** Not an analysis. These two scripts draw figures for the preprint.

**Input data.** Result files in this repository. `research_notes/acid_stable_dyes.md` for the dye structures.

**Scripts.**
1. `python3 -I 04_chemistry_figures.py <repo root> <out dir>` (figures 5 to 10 of the preprint)
2. `python3 -I reports/05_acid_dye_structures.py reports/fig_acid_dyes.png` (run from the repository root)

**Outputs.** Committed: `fig05_ishell_validation.png` to `fig10_so2_storage.png`, `fig_acid_dyes.png`. The reports themselves are `reports/venus_life_signals_review.md`, `reports/Venus clouds preprint.md` and `reports/Findings summary.md`.

**Registration.** Not applicable.

**Result.** Not applicable.

**Special requirements.** RDKit for `05_acid_dye_structures.py`.

---

## so2_budget

**Question.** Where does SO2 go inside the clouds, which sink survives the tests, and can deep SO2 or water below the clouds be measured from 2011 on?

**Input data.**
- Published values gathered into JSON blocks in `research_notes/amendment15_timeseries.md` and `research_notes/amendment15_insitu.md` (committed), F10.7 yearly values in `f107_yearly.json` (committed, from NOAA per the notes), and `amendment16_data.json` (committed).
- JPL catalogue files `c018003.cat` and `c064002.cat`. Download.
- VLA project 21A-260, execution block eb40146874 (2021-09-10, Ku band), delivered by NRAO as raw measurement sets. Download through an NRAO archive request.

**Scripts, in run order.**
1. `python3 -I 01_so2_sink_budget.py out.json` (Amendment 10A)
2. `python3 -I 02_slow_mixing_model.py out.json fig.png` (post hoc)
3. `python3 -I 03_slow_mixing_figure.py slow_mixing_model_profiles.npz fig.png` (post hoc)
4. `python3 -I 04_storage_hypotheses.py out.json` (post hoc)
5. `python3 -I 05_so2_shift_model.py out.json profiles.npz` (post hoc, its predictions are registered as Amendment 15)
6. `python3 -I 06_water_consistent_case.py 05_so2_shift_model.py out.json` (post hoc)
7. `python3 -I 07_so2_shift_figure.py profiles.npz fig.png` (post hoc)
8. `08_run_amendment15_tests.py`: usage: see script header. It reads the research-note JSON blocks and `f107_yearly.json` and writes `amendment15_results.json` and `amendment15_data.json`. (Amendment 15)
9. `python3 -I 09_venus_22ghz_model.py <dir with JPL c018003.cat and c064002.cat> <out json>` (Amendment 16E)
10. `python3 -I 10_vla_so2_validation.py <dir with JPL c018003.cat and c064002.cat> <out json>` (Amendments 16F and 16F-1)
11. `python3 -I 13_vla_calibrate.py <raw .ms> <work dir> <band model letter, e.g. U or K or X>` (Amendments 18A, 18B, 18C)
12. `python3 -I 11_vla_disk_tb.py <calibrated .ms> <out json> [field name, default VENUS]` (Amendments 16F, 18A)
13. `python3 -I 12_vla_so2_epoch.py <dir with JPL c064002.cat> <tb json> <out json> <flux-scale prior, e.g. 0.03 or 0.05>` (Amendments 16F, 18A)

**Outputs.** Committed: `so2_sink_budget.json`, `slow_mixing_model.json`, `slow_mixing_model.png`, `slow_mixing_model_profiles.npz`, `storage_hypotheses.json`, `so2_shift_model.json`, `so2_shift_model.png`, `water_consistent_case.json`, `amendment15_results.json`, `amendment15_data.json`, `venus_22ghz_model.json`, `vla_so2_validation.json`, `out_vla_cal_59471.json`, `out_vla_cal_59471_18C.json`, and logs. There is no `NOTES.md` in this folder. Results are in `lnms_deconvolution/NOTES.md` (10A, post hoc SO2 sections, Amendments 15, 16, 18B, 18C) and preprint B.11 and B.12.

**Registration.** Per script, as listed above. Amendment 16A to 16D use `amendment16_data.json` and the research notes.

**Result.** Amendment 15: the water-using sinks (LIGHT, STORE) are disfavoured, and water-free storage (DRY) survives every test that could be run. 16E: deep water at 22 GHz is "not testable by design". 16F validation on published VLA points: pass. 16A to 16C: not testable. 18B and 18C: the 2021-09-10 VLA epoch failed its calibration check, so no VLA SO2 value exists.

**Special requirements.**
- CASA (`casatasks`, `casatools`) for `11_vla_disk_tb.py` and `13_vla_calibrate.py`.
- VLA data need an NRAO archive request (the notes say it needs an NRAO account or a user email). The 21A-260 blocks are 14 GB to 57 GB each, and NRAO marks them "Do Not Calibrate", so no pipeline-calibrated product exists.

---

## venus_express_occultation

**Question.** Can Venus Express VeRa two-frequency (S and X band) radio occultations separate sulfuric acid vapor from SO2 below the clouds, and what vapor do the X-band profiles imply?

**Input data.**
- ESA PSA, VRA volumes: https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/ (path from the reports). Download.
  - Closed-loop IFMS data (New Norcia), for example `VEX-V-VRA-1-2-3-NMP-0081`, `DATA/LEVEL1B/CLOSED_LOOP/IFMS/{AG1,AG2,DP1,DP2}`.
  - DSN open-loop RSR recordings for the 2007 passes NMP-0112, NMP-0114 and NMP-0123 (also 0102 and 0117).
  - 240 north-polar volumes from 2008 to 2012. The list is committed as `out/np_vols.txt`.
- NAIF Venus Express SPICE kernels (ORVV monthly orbit files, `EARTHFIXEDITRF93.TF`) and DE405. Download.
- Committed: `agc_survey.npz`, `vex_bending_split.npz`, `vex_ifms_northpolar_2008_2012_rows.npy`, everything in `out/` (about 70 npz, json and text files), `sbi-logs/`, and the figures.

**Scripts, in run order.** Grouped as in `NOTES.md`.

Closed-loop survey (2006 to 2011):
1. `01_fetch.sh IDXDIR OUTDIR VOLNUM [VOLNUM...]`
2. `python3 -I 02_survey.py DATADIR OUTPNG`
3. `python3 -I 03_agc_survey.py DATADIR OUTPNG OUTNPZ`
4. `python3 -I 04_invert.py VOL DATADIR KERNELDIR1 KERNELDIR2 OUTJSON OUTNPZ`
5. `python3 -I 05_kf_check.py VOL DATADIR KDIR1 KDIR2 SEG`
6. `python3 -I 06_lock_test.py VOLDIR T0 T1 OUTPNG`
7. `python3 -I 07_sband_reach.py DATADIR`
8. `python3 -I 08_figure.py VOLDIR NPZ_KF1 OUTPNG`

`00_quicklook.py`: usage: see script header.

Open-loop passes (2007):
9. `python3 -I 09_rsr_scan.py OUTNPZ RSRFILE [RSRFILE ...]`
10. `python3 -I 09b_rsr_to2k.py OUTFILE G FMIX RSRFILE [RSRFILE ...]`
11. `python3 -I 09c_mixtrack.py XFILE XSCAN_NPZ OUT_NPZ SFILE [SFILE ...]`
12. `python3 -I 10_rsr_coarse.py RSRFILE OUTNPZ`
13. `python3 -I 11_rsr_track.py XFILE SFILE OUTNPZ`
14. `python3 -I 12_rsr_sband_aided.py SFILE XONLY_NPZ GX GS T0 T1 OUTNPZ`
15. `python3 -I 13_rsr_invert.py XONLY_NPZ S_EGRESS_NPZ S_FREE_NPZ KDIR T0 T1 OUTNPZ` (notes: failed calibration, not used)
16. `python3 -I 14_rsr_differential.py XONLY_NPZ S_EGRESS_NPZ S_FREE_NPZ KDIR OUTNPZ`
17. `python3 -I 15_model_mapping.py DIFF_NPZ D_KM`
18. `python3 -I 16_rsr_figure.py DIFF_NPZ OUTPNG`
19. `python3 -I 17_rsr_stack.py KDIR OUTNPZ SEGSPEC [SEGSPEC ...]`
20. `python3 -I 18_expected.py`
21. `python3 -I 19_so2_fit.py STACK_NPZ`
22. `python3 -I 20_stack_figure.py STACK_NPZ OUTPNG`
23. `python3 -I 21_sbi_retrieval.py STACK_NPZ OUTPREFIX`

Bending-angle inversion and two-band split:
24. `python3 -I 22a_doppler_diag.py XONLY_NPZ KDIR STATION OUTNPZ`
25. `python3 -I 22_bending.py OUTNPZ SEGSPEC [SEGSPEC ...]`
26. `python3 -I 23_bending_figure.py BENDING_NPZ OUTPNG`
27. `python3 -I 24_rsr_native_sky.py OUTNPZ RSRFILE [RSRFILE ...]`
28. `[YEAR=2008] python3 -I 22b_geom.py NATIVE_NPZ KDIR STATION OUTNPZ`
29. `python3 -I 25_bend_x.py OUTNPZ label:GEO_NPZ:KIND [label:GEO_NPZ:KIND ...]`
30. `python3 -I 26_s_native.py GEO_X_NPZ S_NATIVE_NPZ OUTNPZ SRSRFILE [SRSRFILE ...]`
31. `python3 -I 27_two_band_multi.py BEND_ALL_NPZ OUTNPZ SEG:GEO_NPZ:S_NPZ ...`
32. `python3 -I 28_multi_figure.py BEND_ALL_NPZ TWO_BAND_NPZ OUTPNG`
33. `python3 -I 29_s_track.py S_NPZ GEO_NPZ`
34. `python3 -I 30_two_band_v2.py BEND_ALL_NPZ OUTNPZ SEG:GEO_NPZ:S_NPZ ...`
35. `python3 -I 31_model_retrievedT.py BEND_ALL_NPZ OUTNPZ`
36. `python3 -I 32_excess_figure.py MODEL_RETT_NPZ OUTPNG`
37. `python3 -I 33_hga2_pointing.py BEND_ALL_NPZ MODEL_RETT_NPZ OUT_NPZ`

Closed-loop IFMS pipeline and north-polar passes (2007 to 2012):
38. `python3 -I 34_ifms_read.py IFMS_DIR CHAIN DPTYPE AGTYPE OUTNPZ`
39. `python3 -I 35_ifms_native.py IFMS_NPZ OUTNPZ`
40. `python3 -I 36_ifms_sky.py GEO_NPZ OUTNPZ`
41. `python3 -I 37_ifms_figure.py BEND_0103 MODEL_0103 BEND_ALL OUTPNG`
42. `python3 -I 38_screen_passes.py VRA_D2X_TXT KDIR [KDIR ...] > table`
43. `39_batch_ifms.sh VOLUME`
44. `python3 -I 40_pass_angles.py SCREEN_TXT KDIR > table`
45. `python3 -I 41_merge_np.py SCREEN_SEV_TXT OUT_BEND_NPZ OUT_META_TXT`
46. `python3 -I 42_np_summary.py BEND_NP MODEL_NP META_TXT OUTPNG [OFFSET_DIAG_NPZ]`
47. `python3 -I 43_offset_diagnostics.py BEND_NP MODEL_NP META_TXT OUTNPZ`
48. `python3 -I 44_offset_figure.py OFFSET_DIAG_NPZ OUTPNG`

Mode 3 cloud-liquid test (Amendment 10D):
49. `python3 -I 45_cloud_liquid_ceiling.py out/offset_diag.npz out.json`
50. `python3 -I 46_mode3_rule.py cloud_liquid_ceiling.json out.json`

**Outputs.** Committed in `out/` (for example `bend_all.npz`, `model_retT.npz`, `ifms_np_summary.txt`, `offset_diag.npz`, `cloud_liquid_ceiling.json`, `mode3_rule.json`) and the figures (`vex_two_frequency_test.png`, `vex_openloop_0123.png`, `vex_openloop_stack.png`, `vex_bending_split.png`, `vex_multipass_bending_v2.png`, `vex_co2_tempcorr.png`, `vex_co2_tempcorr_pointing.png`, `vex_ifms_0103.png`, `vex_ifms_northpolar_2008_2012.png`). Results are in `venus_express_occultation/NOTES.md`, the 10D section of `lnms_deconvolution/NOTES.md`, and preprint B.8.

**Registration.** Scripts 45 and 46: Amendment 10D. All others: not stated.

**Result.** Closed-loop VeRa data cannot support an S/X split of H2SO4 vapor and SO2 at 35 to 55 km. The open-loop S band reaches about 52 km only. North-polar vapor peak, limb fit after the SO2 fix: median 6.4 ppm (late 2008 to 2012, HGA1, n 54). Local values agree with a published VeRa analysis to about 20% at matched altitudes. Amendment 10D: the data cannot decide whether mode 3 particles are liquid.

**Special requirements.**
- sbi (for `21_sbi_retrieval.py`).
- SPICE kernels.
- Fixed paths in `04_invert.py`, `05_kf_check.py`, `16_rsr_figure.py`, `18_expected.py`, `19_so2_fit.py`, `20_stack_figure.py`, `21_sbi_retrieval.py`, `22_bending.py`, `23_bending_figure.py`, `28_multi_figure.py`, `31_model_retrievedT.py`, `39_batch_ifms.sh` and `43_offset_diagnostics.py`. Edit them first.
- ESA PSA access changed during this work: it returned HTTP 401 ("restricted to authenticated users", COSMOS account) on 2026-12-14, then was open again without login by 2026-12-15 (preprint Appendix A). No credentials were used.

---

## venus_express_soir

**Question.** Is there organic C-H absorption (2850 to 2960 cm-1) in the upper-haze aerosol extinction measured by Venus Express SOIR, beyond what sulfuric acid droplets produce?

**Input data.**
- ESA PSA: https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/SPICAV-SOIR/
  - Level 3 volumes V5.0, EXT1 to EXT3 V5.0, EXT4 V2.0.
  - CALIB files `AOTF_TF_BINNING16`, `AOTF_F_WN`.
  - The order inventory comes from the `INDEX.TAB` files: 1,019 order files from 255 occultations.
  - Download. The observation list given to `soir_fetch.sh` (`ch_obs.txt`) is not committed.
- Sulfuric acid optical constants from the HITRAN aerosol archive: https://lweb.cfa.harvard.edu/hitran/HITRAN2012/Aerosols/ascii/ (download).
- For `soir_benzene.py`: HITRAN files and a benzene cross-section file (`benzene_xs.txt`). Download.

**Scripts, in run order.**
1. `soir_fetch.sh ch_obs.txt rawdir npzdir` (calls `soir_extract.py`)
2. `python3 -I soir_extract.py outdir file1.TAB [file2.TAB ...]`
3. `python3 -I soir_ch_test.py npzdir calibdir pw_nk_file outdir [wt=75] [sg=1.3]` (settings through env `SOIR_WIN`, `SOIR_FIXR`, `SOIR_DZ`, `SOIR_MODES`, `SOIR_LEAK`)
4. `python3 -I soir_ch_band_excess.py pw_nk_file out.json points1.json [points2.json ...]`
5. `python3 -I soir_ch_figure.py outdir summary_window.json points_window.json summary_wide.json pw_nk_file out.png`
6. `run_cold.sh` (cold acid and two-size haze, set `SCRATCH` first)
7. `python3 -I soir_leakage.py npzdir calibdir out.json`
8. `run_leak.sh` (leakage scaling)
9. `python3 -I soir_ext30.py npzdir out.json`
10. `python3 -I soir_benzene.py npzdir hitran_dir benzene_xs.txt out.json` (Amendment 8F)

Libraries: `soir_mie.py` (Mie code), `soir_model.py` (acid plus C-H model), `soir_acid_nk.py` (optical constant readers).

**Outputs.** Committed: `results/`, `results_cold/`, `results_leak/`, `results_ext30/`, `benzene_soir.json`, `benzene_soir.log`, `soir_ch_test.png`, `soir_ch_test_cold.png`. Results are in `venus_express_soir/NOTES.md` and preprint B.9. The benzene result is in the Amendment 8 section of `lnms_deconvolution/NOTES.md`.

**Registration.** C-H test: not stated. `soir_benzene.py`: Amendment 8F.

**Result.** No C-H excess: the on-band orders sit about 3% below the baseline in every variant. Formal 95% limit f < 0.015 (first fit) and f < 0.011 (cold-acid refit), both for the most permissive variant. f could reach about 0.1 to 0.2 if the unexplained deficit hides a real band.

**Special requirements.** Fixed paths in `run_cold.sh` and `run_leak.sh`. Edit them first. ESA PSA access note: see `venus_express_occultation`.

---

## venus_occultation

**Question.** A two-frequency test on Magellan radio occultation absorptivity (orbits 3212 to 3214, 5 and 6 Oct 1991, about 65 N), from the header of `02_two_gas_test.py`.

**Input data.** Two tables, `mgn_abs.dat` and `mgn_rtpd.dat`. The archive they come from is not stated in the repository.

**Scripts, in run order.**
1. `01_explore.py`: usage: see script header.
2. `python3 -I 02_two_gas_test.py <dir with mgn_abs.dat, mgn_rtpd.dat> <out.json>`
3. `03_figure.py`: usage: see script header.

Library: `occ_lib.py` (opacity models in dB/km). It is also used by `akatsuki_rs/03_vapor.py`.

**Outputs.** Committed: `results.json`, `magellan_occultation_test.png`. There is no `NOTES.md`, and no report section was found for this folder.

**Registration.** Not stated.

**Result.** Not stated in notes. The fitted SO2 and H2SO4 values per layer are in `results.json`.

**Special requirements.** None known.

---

## venus_uv_osso

**Question.** What absorbs the ultraviolet light at the cloud tops? This folder tests OSSO, ferric chloride, iron sulfates, organics and acid-made dyes against MESSENGER and SPICAV spectra, and asks whether any iron source could supply enough iron.

**Input data.**
- MESSENGER MASCS VIRS, Venus flyby 2 (5 June 2007), PDS Geosciences Node: `mess-e_v_h-mascs-3-virs-cdr-caldata-v1/messmas_2101/data/cdr/vf2/mascs20070605/virs/vis/virsvc_vf2_07156_225458.dat` (960 spectra). Download.
- Solar spectrum: TSIS-1 HSRS (LASP LISIRD). Download.
- OSSO cross sections (calculated, MPI-Mainz atlas) and SO2 cross sections. Download.
- Ferric chloride and ferric sulfate lab spectra: Zenodo 10.5281/zenodo.15364165 (CC BY 4.0). Download.
- SPICAV UV: ESA PSA `VEX-V-SPI-2-UVRDR-CLEANED-V1.0` (level 1A), 46 dayside nadir files, 1.1 GB. Download.
- Iron sulfate spectra (Amendment 4B): Harvard Dataverse doi:10.7910/DVN/LQX7FT. Download.
- Red oil spectra (Amendment 3A): digitized from figures of arXiv 2505.00880 (CC BY 4.0). The digitized values are committed as `red_oil/redoil_digitized.csv`.
- Other inputs named in usage lines: a JANAF directory, an OMLC directory, `srfa.csv`, `tholin.tsv`. Download. See `venus_uv_osso/NOTES.md`.
- Downloads are not committed. All results files are committed.

**Scripts, in run order.**

Main folder:
1. `python -I 01_read_virs.py VIS_DAT OUT_NPZ`
2. `python -I 02_reflectance.py VIS_NPZ SOLAR_CSV OUT_NPZ`
3. `python -I 03_fit_osso.py REFL_NPZ CIS_TXT TRANS_TXT SO2_TXT OUT_JSON`
4. `python -I 04_figure.py REFL_NPZ RESULTS_JSON OUT_PNG`
5. `python -I 05_fit_iron.py REFL_NPZ RESULTS_JSON FIG5_CSV FIG7_CSV OUT_JSON`
6. `python -I 06_iron_figure.py RESULTS_JSON RESULTS_IRON_JSON OUT_PNG`
7. `python -I 07_spicav_wavecal.py FITS SOLAR_CSV OUT_JSON`
8. `python -I 08_spicav_contrast.py WAVECAL_JSON SO2_TXT FIG5_CSV CIS TRANS OUT_NPZ FITS...`
9. `python -I 09_spicav_doas.py WAVECAL_JSON SO2_TXT OUT_JSON FITS...` (env `NULL` for null templates)
10. `python -I 10_spicav_figure.py REAL_JSON NULL_DIR OUT_PNG`
11. `11_compare_marcq.py`: usage: see script header.
12. `12_marcq_figure.py`: usage: see script header.
13. `python3 -I 13_layered_rt.py refl.npz results.json results_iron.json out.json`
14. `python3 -I 14_spicav_benzene.py WAVECAL_JSON SO2_TXT BENZENE_TXT OUT_JSON FITS...` (Amendment 8E)

`red_oil/` (Amendment 3A):
1. `python3 -I 01_digitize.py fig4.png fig5.png out.csv check.png`
2. `python3 -I 02_fit_redoil.py refl.npz results.json results_iron.json redoil_digitized.csv out.json`
3. `python3 -I 03_exploratory_320nm.py refl.npz results.json results_iron.json redoil_digitized.csv so2.txt out.json` (exploratory, not pre-registered)
4. `python3 -I 04_figure.py results_redoil.json results_exploratory_320nm.json out.png`

`iron_sulfate/` (Amendment 4B):
1. `python3 -I 01_fit_jiang.py refl.npz results.json results_iron.json jiang_dir so2.txt out.json`

`iron_source/` (Amendment 4A):
1. `python3 -I 01_plume.py out.json`
2. `python3 -I 02_plume_sensitivity.py out.json` (deviation, not pre-registered)
3. `python3 -I 03_budget_mc.py janaf_dir out.json`
4. `python3 -I 04_figure.py budget.json results_jiang.json refl.npz out.png`

`iron_tests/`:
1. `python3 -I 01_min_iron.py results_layered.json results_iron.json results.json out.json` (Amendment 5, step 1)
2. `python3 -I 02_band_ratio.py refl.npz results.json results_iron.json so2.txt out.json` (Amendment 5, step 2)
3. `python3 -I 02b_power.py refl.npz results.json results_iron.json so2.txt` (writes `power.json`, not pre-registered)
4. `python3 -I 03_recycling.py janaf_dir out.json` (Amendment 5, step 3)
5. `python3 -I 04_reservoir.py janaf_dir out.json` (Amendment 5, step 4)
6. `python3 -I 06_probe_prediction.py out.json` (Amendment 5, step 6)
7. `python3 -I 07_figure.py min_iron.json recycling.json probe_prediction.json out.png`
8. `python3 -I 08_amendment6b.py min_iron.json refl.npz results.json results_iron.json so2.txt omlc_dir out.json` (Amendment 6B)
9. `python3 -I 09_organic_shapes.py refl.npz results.json results_iron.json so2.txt out.json` (Amendment 10B)
10. `python3 -I 10_organic_spectra.py 09_organic_shapes.py refl.npz results.json results_iron.json so2.txt srfa.csv tholin.tsv out.json` (Amendment 10B)
11. `python3 -I 11_dye_bands.py 09_organic_shapes.py refl.npz results.json results_iron.json so2.txt out.json` (post hoc)
12. `python3 -I 12_dye_fairness.py 09_organic_shapes.py refl.npz results.json results_iron.json so2.txt out.json` (post hoc)
13. `python3 -I 13_akatsuki_discriminator.py 09_organic_shapes.py refl.npz results.json results_iron.json so2.txt uvi_pairs.json out.json` (Amendment 11A)
14. `14_posthoc_283_ratio.py`: same arguments as `13_akatsuki_discriminator.py` (post hoc)
15. `15_posthoc_discriminator_276.py`: the header gives the usage line of script 13 (post hoc)
16. `python3 -I 16_locked_ladder.py 09_organic_shapes.py refl.npz results.json results_iron.json so2.txt ladder_rule.json out.json` (Amendment 12A)
17. `python3 -I 17_lab_bands.py 09_organic_shapes.py refl.npz results.json results_iron.json so2.txt out.json` (Amendment 14)

`enal_tddft/` (Amendment 11B):
1. `python3 01_enal_tddft.py n charge out.json`
2. `python3 02_ladder_rule.py out.json`

`cloud_conditions/` (computational and literature work, see its own `NOTES.md`):
1. `python3 01_osso_opt_freq.py [basis] [xc]`
2. `python3 02_osso_ensemble_td.py osso_modes.json isomer N seed out_prefix [nproc] [T_proposal]`
3. `python3 03_osso_spectra.py osso_modes.json ens_cis ens_trans ../results.json out_prefix`
4. `python3 04_hcl_solubility.py out.json`
5. `python3 05_figure.py osso_xs_T.npz ../results.json out.png`
6. `python3 -I 14_layered_rt_osso_T.py refl.npz results.json results_iron.json osso_xs_T.npz out.json`

**Outputs.** Committed: `results.json`, `results_iron.json`, `results_spicav.json`, `results_doas.json`, `results_doas_nooffset.json`, `results_marcq_compare.json`, `results_layered.json`, `spicav_wavecal.json`, `benzene_spicav.json`, the figures (`osso_uv_test.png`, `fecl3_uv_test.png`, `spicav_below320_test.png`, `spicav_marcq_compare.png`), and the json, log and figure files in each subfolder. Results are in `venus_uv_osso/NOTES.md`, `venus_uv_osso/cloud_conditions/NOTES.md`, the Amendment 10 to 14 sections of `lnms_deconvolution/NOTES.md`, and preprint B.6 and B.7. Lab protocols: `cloud_conditions/LAB_PROTOCOL.md` and `enal_tddft/LAB_PROTOCOL.md`.

**Registration.** Main scripts 01 to 13: not stated. Amendments per subfolder as listed above.

**Result.**
- Calculated OSSO fits worse than ferric chloride in the layered model.
- Ferric chloride fits the shape, but no known supply holds the iron it needs (Amendments 4 and 5). The notes treat it as ruled out on supply and chemistry, not on spectrum.
- Iron sulfate spectra and red oil are disfavoured. The SPICAV below-320 nm test cannot be done with public level 1A data.
- 11B fails, 12A is not confirmed, and the lab band sets L1 and L2 of Amendment 14 fit (comparable to FeCl3 plus SO2, not favoured).

**Special requirements.**
- PySCF for `enal_tddft/` and `cloud_conditions/01` to `02`.
- Fixed path in `11_compare_marcq.py`. Edit it first.
- ESA PSA access note: see `venus_express_occultation`. `venus_uv_osso/NOTES.md` reports both an HTTP 401 and, on 15 Dec 2026, open access without login.

---

## virtis

**Question.** Do Venus Express VIRTIS-H night-side band ratios show a change in deep SO2 or water between 2006 to 2007 and January to June 2011?

**Input data.**
- ESA PSA, VIRTIS calibrated H-channel cubes and geometry files: https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/VIRTIS/ (the base URL in `01_extract.py`). The script streams each cube and deletes it after reading.
  - Test set: 23 cubes, 2011-01 to 2011-06.
  - Reference set: 1,093 cubes, 2006-05 to 2007-12.
- The input file list (`list.json`) is not committed.
- The conversion factors s(SO2) and s(H2O) come from `ishell/11_virtis_sensitivity.py` (`ishell/out/rt_scatter/s_m09_H20.json`).

**Scripts, in run order.**
1. `python3 -I 01_extract.py <list.json> <set: ref|test> <work dir> <out.npz> [n_workers=4]`
2. `python3 -I 02_indices.py <test.npz> <ref.npz> <s_so2> <s_h2o> <F> <out.json>`

Library: `vh_read.py` (VIRTIS-H CAL and GEO readers).

**Outputs.** Committed in `virtis/out/`: `a18_result.json`, `a18_posthoc_dropneg.json`, `ref2006_07_log.json`, `test2011_log.json`. There is no `NOTES.md` in this folder. Results are in `lnms_deconvolution/NOTES.md` ("Amendment 18 result") and preprint B.11.

**Registration.** Amendment 18. The drop-negative diagnostic is post hoc.

**Result.** The registered null tests are undefined (low radiances, negative bin means), which is not a pass. No 2011 SO2 or H2O value is reported.

**Special requirements.** A large streamed download (219,057 spectra used). ESA PSA access note: see `venus_express_occultation`.

---

## vla

**Question.** Which archived VLA Venus observations from 2011 on could give deep SO2 under the registered design (Amendments 16F and 18A)?

**Input data.**
- NRAO archive, project TPLA0001 (delivered by NRAO as SDM metadata tables only, no visibilities), plus the 21A-260 blocks used in `so2_budget/`.
- Committed: `amendment18A_request_list.csv` (date, project, execution block ID, frequency range, configuration, size) and `tpla0001_sdm_meta.json`.

**Scripts.**
1. `scripts/sdm_meta.py`: usage: see script header. Its first argument is a directory that holds `TPLA0001/observation.*/*` SDM tables.

**Outputs.** `tpla0001_sdm_meta.json` (committed). There is no `NOTES.md` in this folder. Results are in `lnms_deconvolution/NOTES.md` ("TPLA0001 metadata check" and "Pipeline-calibrated product for 21A-260: not available").

**Registration.** Amendment 18A (data selection). The metadata check reads metadata only. No Venus data were seen.

**Result.** 21 of 23 TPLA0001 blocks do not fit the design. Only 2011-09-24 and 2011-09-25 (X and Ku band, 3C286 flux calibrator) do, and they would need the hand calibration that failed on 2021-09-10. The VLA test stays stopped.

**Special requirements.** NRAO archive requests need an NRAO account or a user email. The two candidate 2011 blocks are 15 GB and 23 GB raw. CASA for any calibration (see `so2_budget`).

## Known gaps

I would rather you hear these from me than find them yourself. Each one is a good first issue.

1. **No notes, so no stated data source or result:** `norh_transit/` (the archive for the Nobeyama 17 GHz images) and `venus_occultation/` (where the Magellan tables `mgn_abs.dat` and `mgn_rtpd.dat` came from).
2. **Results live only in another folder's notes:** `ishell/`, `so2_budget/`, `formaldehyde/`, `oxygen_aband/`, `virtis/` and `vla/` have no `NOTES.md`. Their results are in `lnms_deconvolution/NOTES.md`. The iSHELL program ID (2018B028) is only in `research_notes/amendment16_below_cloud_data.md`. The data and result for `alma_injection_recovery/` are only in preprint B.2.
3. **Input lists that are not committed:** `virtis/list.json`, `venus_express_soir/ch_obs.txt` and `jcmt_phosphine/index.json`. The CADC query in `research_notes/` can rebuild the JCMT files.
4. **Scripts with no `Usage:` line:**
   - `lnms_deconvolution/01_calibrate_peak_shape.py`
   - `so2_budget/08_run_amendment15_tests.py`
   - `vla/scripts/sdm_meta.py`
   - `venus_express_occultation/00_quicklook.py`
   - `venus_uv_osso/11_compare_marcq.py` and `12_marcq_figure.py`
   - `ishell/diag_shiftmap.py` and `diag_vplot.py`
   - `venus_occultation/01_explore.py` and `03_figure.py`
   - `alma_injection_recovery/03_figure.py`, which reads its files from the current folder
   - `venus_uv_osso/iron_tests/15_posthoc_discriminator_276.py`, whose header shows the usage of script 13
5. **Fixed scratch paths,** against the rule that scripts take paths as arguments:
   - `alma_visibility_injection/`: 02, 03, 03b, 04, 07 and `extract_lib.py`
   - `venus_express_soir/`: `run_cold.sh` and `run_leak.sh`
   - `venus_uv_osso/11_compare_marcq.py`
   - `venus_express_occultation/`: 04, 05, 16, 18 to 23, 28, 31, 39 and 43
6. **Registration not stated** in the notes for: `akatsuki_rs`, the `akatsuki_uvi` pair analysis, `alma_glycine`, `alma_injection_recovery`, `alma_visibility_injection`, the SOIR C-H test, most of `venus_express_occultation` (all but 45 and 46), `venus_uv_osso` scripts 01 to 13, LNMS scripts 01 to 30, `norh_transit` and `venus_occultation`. Treat these as not registered until someone checks the commit history.
7. **ESA PSA access:** `venus_uv_osso/NOTES.md` says the archive needed a login, and also that it was open again by 15 December 2026. Both were true at different times.
