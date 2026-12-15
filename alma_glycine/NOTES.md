# Glycine claim test (Manna, Pal and Hazra 2020, arXiv 2010.06211)

Data: ALMA 2018.1.00879.S, ACA 7 m, 8 Jan 2019, member uid://A001/X133d/X16a2, public since 2020-01-16. Archive product
tar (513 MB) from the ESO portal; only Venus_sci cube/cont pbcor FITS kept (scratchpad dl_gly_prod/x, not preserved).
Proposal title: "Detecting and Mapping cis-OSSO on Venus" (PI Vissapragada).

Scripts: 00_line_census.py (CDMS catalogues near claimed lines and window rest frequencies), 01_extract_spectra.py,
02_injection_recovery.py, 03_figure.py. Outputs: line_census.txt, spectra.npz, results.json, alma_glycine_test.png.

Findings
- Every window rest frequency is a cis-S2O2 (OSSO) line (spw28: SO). 261.879 GHz glycine I 13(13)-12(12) is 0.80 MHz
  (1.35 km/s) from OSSO 261880.18 MHz (logI300 -3.05 vs -4.70). 261.845 is 1.46 km/s from SO 6_7-5_6. 245.203 GHz is
  outside every window in the SOURCE frame.
- ACA resolves out the disc (LAS ~16", Venus 24.5"); continuum image over disc mean 39, min -113, max 128 Jy/beam.
  Spectra kept in Jy/beam; disc from phase centre and diameter; l:c quoted against nominal 338 Jy/beam (Tb 240 K).
- Per-channel rms about 9.5e-4 of nominal continuum (0.27 to 0.43 Jy/beam).
- 261.879: whole-disc SNR -0.2 to -3.4 over 9 recipes (orders 1/3/6, half-windows 0.7/1.5/3 km/s, W 30 km/s).
- Line-free offsets, all 11 windows: |SNR|>3 in 11 to 31%, >5 in 1 to 12%. Surrogates: 14 to 46%.
- Injection (FWHM 1.38 km/s): detection at SNR<-3 is 0.15/0.19/0.28/0.52 at 0.25/0.5/1/2 x channel rms; floor about 0.11 to 0.15.
- Published columns at 230 K (rigid-rotor Q): tau 1.4e-4 (v2, 5e14) and 2.2e-6 (v1, 7.8e12); 16.7 sigma needs depth
  7.2e-3, N about 2.6e16 cm^-2.
- Expected strength at 230 K relative to 261.879 for high-E glycine I lines: 0.04 to 0.15.
Caveats: image plane only, archive pipeline cubes (not the authors' own reduction or self-calibration); region split
uses image y, not the Venus pole.

## OSSO search (04_osso_stack.py, 05_osso_figure.py)
- Matched filter over all catalogued cis-S2O2 lines in the 11 windows (37 at FWHM 1 km/s), SO control (2 lines: 261.8437, 258.2558).
  Cubic baseline per window with all OSSO/SO positions masked. Neff = N x (1 - Tex/Tb); Q rigid-rotor scaled; T 230 K (OSSO), 190 K (SO).
- REGION=template (default for results): continuum-weighted spectrum, sum(cont*cube)/sum(cont^2), corrects to first order for
  the ACA filtering a disc-wide line like the disc. Its rms is 6.3 to 7.3x the plain disc mean (response about 0.14).
- Template results: OSSO SNR +0.3/+1.1/+1.4 (FWHM 0.5/1/2); 3-sigma Neff < 2.8e14/3.8e14/5.6e14. SO SNR +1.1 to +1.3; Neff < 5e13 to 1.4e14.
  Plain disc mean (results_osso.json) gives limits about 6x tighter; not used.
- Column limits (FWHM 1): OSSO 4.8e15/1.6e15/1.1e15 for continuum Tb 250/300/350 K (Tex 230); SO 3.5e14/2.3e14/1.9e14 (Tex 190).
- References: UV absorber needs about 4e16 cm^-2 (EPSC2017-17); photochemical model about 190x less. SO above 84 km 0.7 to 31 ppb
  (Sandor 2010) = 2e13 to 9e14 cm^-2 using an air column of 2.9e22 cm^-2 above 84 km (VIRA 4.76 mbar at 80 km, H 4.2 km).
- trans-OSSO is centrosymmetric (no dipole), so it cannot be seen in rotational lines.
- Main caveat: line contrast vanishes if OSSO sits where T is near the 1 mm continuum Tb (upper cloud).
