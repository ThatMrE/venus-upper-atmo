# Open Venus atmosphere datasets (spectroscopy, hyperspectral imaging, in-situ mass spectrometry) and how to access them

Notes compiled 2026-12-14. Labels used throughout:

- **[FIRST-HAND]** = I reached the archive or file myself in this session (HTTP listing, TAP query, or downloaded file) and the statement is what I saw.
- **[SECOND-HAND]** = taken from a paper, archive description page, or web search summary; I did not open the underlying data.
- **[BACKGROUND, UNVERIFIED]** = from my own prior knowledge, no source fetched in this session. These are only listed in Gaps or Inferences and should be checked before being quoted.

Target region: the temperate cloud deck, roughly 48 to 60 km. For orientation, the Pioneer Venus Large Probe atmospheric-structure values merged into the LNMS table I downloaded give 0.22 bar / 269 K at 59.9 km, 0.47 bar / 295 K at 55.4 km, 0.84 bar / 336 K at 51.3 km and 1.23 bar / 361 K at 48.4 km [FIRST-HAND, from `gas_samples.csv`, see last section].

---

## Q1. Which instruments have open archives, where, in what format, and with what tooling?

### Takeaway
Almost everything relevant is nominally public, but access friction differs sharply as of December 2026: NASA PDS Atmospheres (Pioneer Venus, Vega, MESSENGER, Akatsuki mirror), JAXA DARTS (Akatsuki), the ALMA archive, CADC (JCMT), IRSA (SOFIA) and Zenodo all answered anonymous requests from my session, whereas the ESA PSA file tree (Venus Express: VIRTIS, SPICAV, SOIR, VMC, VeRa) now returns HTTP 401 and demands an ESA COSMOS account login. The only in-situ composition dataset for the cloud layer with a proper machine-readable archive is the Pioneer Venus LNMS table, which has existed as a PDS4 bundle only since 2025.

### Cited Findings

**In-situ probes**

- [FIRST-HAND] Pioneer Venus Large Probe Neutral Mass Spectrometer (LNMS): PDS4 bundle `pv_lnms_gas_samples` at the PDS Atmospheres Node. Contents: `data/gas_samples.csv` (38 kB, one table), `data/gas_samples.xml` (PDS4 label), `document/bundle_user_guide.pdf` (262 kB), plus the scanned originals (`pspa00649_pv_lnms_data.pdf`, 2.9 MB, data notes and cover letter). Directory timestamps 2025-08-19 / 2025-09-09. - [PDS4 bundle directory](https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/)
- [FIRST-HAND] Bundle citation as shown on the node page: Belkhodja, I., D. R. Williams, Hoffman, J. H., Hodges, R. R., and Seiff, A. (2025), "Pioneer Venus Large Probe Neutral Mass Spectrometer Gas Sampling Data (1-15amu and 15-208amu) Bundle", DOI 10.17189/n23p-9r21. The page states the original results were "submitted and stored at the NSSDCA as 29 pages of hard copy" and that NSSDCA used optical character recognition on the scans, combined them with interpolated atmospheric structure (LAS) data, and output a CSV. - [PDS Atmospheres LNMS page](https://atmos.nmsu.edu/data_and_services/atmospheres_data/PIONEER_Venus/lnms.html)
- [FIRST-HAND] NSSDCA collection PSPA-00649 ("Gas Sampling Tables, 1-15amu and 15-208amu (Digitized)") is the scanned printout; the original microfilm collection is PSPA-00037. Direct PDF: `https://nssdc.gsfc.nasa.gov/planetary/temp/PSPA00649_pv_lnms_data.pdf`. Page footer in my fetch: "Version 5.3.0, 16 October 2026". - [NSSDCA PSPA-00649](https://nssdc.gsfc.nasa.gov/nmc/dataset/display.action?id=PSPA-00649)
- [FIRST-HAND] Zenodo holds three related LNMS records: 10.5281/zenodo.15159583 ("Pioneer Venus Large Probe Neutral Mass Spectrometer Data", creator Hoffman, J. H., published 2025-04-05, CC-BY-4.0, one file `PSPA00037_Pioneer_Venus_Data.pdf`, 1.28 MB); 10.5281/zenodo.15160195 ("Laboratory Notebooks for the Pioneer Venus Large Probe Neutral Mass Spectrometer", Hoffman and Mogul, 2025-04-05); 10.5281/zenodo.17148805 ("Abundances of CO2, SO2, and H2O from the Pioneer Venus Large Probe Neutral Mass Spectrometer Data", Mogul, 2025-09-18, CC-BY-4.0, one file `LNMS.CompiledResults.Zenodo.xlsx`, 30.6 kB). - [Zenodo 15159583](https://zenodo.org/records/15159583); [Zenodo 15160195](https://zenodo.org/records/15160195); [Zenodo 17148805](https://zenodo.org/records/17148805)
- [FIRST-HAND] A GitHub search returned one LNMS code repository, `GalacticBobster/LNMS` ("Scientific codes for analyzing Pioneer Venus Large Probe Neutral Mass Spectrometer (LNMS)", last push 2025-09-09). I could not open the repository contents (GitHub repository access is not enabled in my session), so its quality is unassessed. - [GitHub repository](https://github.com/GalacticBobster/LNMS)
- [SECOND-HAND] The PDS Atmospheres "Venus Data Archive" matrix lists, for Pioneer Venus Multiprobe: LAS/SAS (atmospheric structure), DLBI, LSFR, LIR, SNFR, LNMS, LGC (gas chromatograph), LCPS and LN/SN (cloud particle size spectrometer and nephelometers); for Venera: Venera 5-8, 9-14, 15/16 entries; and VeGa. I only opened the LNMS and Vega links. - [PDS Atmospheres Venus matrix](https://pds-atmospheres.nmsu.edu/data_and_services/atmospheres_data/VENUS/venus_matrix.html)
- [FIRST-HAND] Vega balloon and lander archive: PDS3 volume `vega_5001` (AAREADME dated 2015-05-29), data files `vg1bl_edr.dat`, `vg1bl_rdr.dat`, `vg2bl_edr.dat`, `vg2bl_rdr.dat`, `vg2lr.dat` with `.lbl` labels. The README says the balloons floated "at roughly 50km altitude" for about 46 hours each and transmitted "pressure, temperature, light and cloud backscatter levels, and counts from a vertical anemometer"; Vega-2 lander pressure/temperature are also included. No composition data are in this volume. - [vega_5001 volume](https://atmos.nmsu.edu/PDS/data/vega_5001/)

**Venus Express (ESA PSA)**

- [FIRST-HAND] The PSA file tree `https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/` returned HTTP 401 on 2026-12-14 with the message "Access to the data provided by this service is now restricted to authenticated users. Authentication uses your COSMOS account", with instructions for `curl -u username`, `wget --user`, and Python `requests`. The same 401 applied to documents (for example the SOIR `EAICD.PDF`) and to the `pub/mirror` path. - [PSA file tree](https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/)
- [FIRST-HAND] `https://psa.esa.int/` answered with an HTTP 302 redirect to `http://psa.esa.int/downtime_page.html` from my session, so I could not use the PSA web interface or its TAP service. I cannot tell whether this was a short maintenance window or something specific to my network route. - [PSA home](https://psa.esa.int/)
- [SECOND-HAND] Dataset identifiers follow the pattern `VEX-V-VIRTIS-2-3-V1.0` (plus `-EXT1` to `-EXT4` for mission extensions), `VEX-Y-V-SPICAV-2-SOIR-...`, `VEX-V-VMC-3-RDR-V1.0`, `VEX-V-VRA-1-2-3-...` (radio science). The PDS Atmospheres Venus Express page links each dataset straight into the PSA tree. - [PDS Atmospheres Venus Express page](https://pds-atmospheres.nmsu.edu/ve/)
- [SECOND-HAND] VIRTIS data are distributed through the PSA (search interface plus direct HTTPS), and the PSA-wide EPN-TAP interface supports cross-searches; LESIA (Paris Observatory) runs a separate service with detailed observation descriptions that link to the PSA files. VIRTIS operated at Venus from June 2006 to October 2014; the two infrared channels stopped in 2011. - [LESIA VIRTIS/Venus Express archive](https://sites.lesia.obspm.fr/data-services/virtis-venus-express-archive/)
- [SECOND-HAND] First public Venus Express data release (2008) covered VMC, SPICAV-SOIR, VIRTIS and MAG. - [ESA release note](https://sci.esa.int/web/venus-express/-/43446-first-venus-express-public-data-release)

**Akatsuki (JAXA DARTS)**

- [FIRST-HAND] DARTS serves anonymous HTTPS directory listings at `https://data.darts.isas.jaxa.jp/pub/pds3/`. PDS3 datasets seen: `vco-v-uvi-2-edr-v1.0`, `vco-v-uvi-3-cdr-v1.0`, `vco-v-uvi-3-sedr-v1.0`, and the same three levels for `ir1`, `ir2`, `lir`; radio science `vco-v-rs-3-occ-v1.0` and `vco-v-rs-5-occ-v1.0`; SPICE kernels `vco-v-spice-6-v1.0` (also as `.tar.gz`). An `extras/` tree holds higher-level products: `vco_uvi_l3_v1.0` and `v1.1`, `vco_ir1_l3_v1.0`, `vco_ir2_l3_v1.0`, `vco_lir_l3_v1.0` and `v1.1`, and cloud-motion vectors `vco_cmv_v1.0` to `v1.3`. Each volume is also offered as a single `.zip` or `.tar.gz`. - [DARTS PDS3 tree](https://data.darts.isas.jaxa.jp/pub/pds3/)
- [FIRST-HAND] The same Akatsuki volumes are mirrored at the PDS Atmospheres Node (`vcouvi_0001` to `_2007`, `vcoir1_*`, `vcoir2_*`, `vcolir_*`, `vcors_1001` to `_2004`). - [PDS Atmospheres data root](https://atmos.nmsu.edu/PDS/data/)
- [FIRST-HAND] DARTS news as of my fetch: most recent entries are 2025-07-18 (5th release of PDS3 and 2nd release of PDS4 radio science; data through 2024-04-25) and 2025-05-22 (5th release of PDS4 UVI and LIR bundles, with L3 NetCDF; data 2023-12-02 to 2024-03-24). PDS4 bundle identifiers: `urn:jaxa:darts:vco_uvi::5.0`, `urn:jaxa:darts:vco_lir::5.0`, `urn:jaxa:darts:vco_rs::2.0`, `urn:jaxa:darts:vco_spice::4.0`, `urn:jaxa:darts:vco::3.0`. A data-assimilation reanalysis, ALERA-V v1.0, was released 2025-02-06. - [AKATSUKI Science Data Archive](https://darts.isas.jaxa.jp/missions/akatsuki/index_en.html)
- [FIRST-HAND] File format: Level 2b products are FITS with a PDS3 detached label; the UVI file I downloaded has an empty primary HDU and a 1024 x 1024 32-bit float image extension named `UVI-LEVEL2b` in units of W/m2/sr/m. - [UVI L2b directory](https://data.darts.isas.jaxa.jp/pub/pds3/vco-v-uvi-3-cdr-v1.0/vcouvi_1001/data/l2b/r0008/)

**Ground-based and airborne**

- [FIRST-HAND] ALMA Science Archive TAP (`https://almascience.eso.org/tap/sync`, table `ivoa.obscore`) answers anonymous ADQL. Venus projects it returned: 2011.0.00136.S (Encrenaz, Band 7, "Sulfur and water mapping in the mesosphere of Venus"), 2012.1.01123.S (Sagawa, Band 9, chlorine species), 2015.1.01531.S (Sagawa, Bands 3 and 4, "Probing Venus lower-cloud level atmosphere with mm-wave continuum emission"), 2015.A.00015.S (Sagawa, Band 6, coordinated with Akatsuki), 2016.1.01206.S (Piccialli, Band 7, H2O/HDO), 2016.1.01489.T (Maezawa, Bands 6 and 7), 2018.1.00879.S (Vissapragada, Band 6, "Detecting and Mapping cis-OSSO on Venus"), 2018.A.00023.S (Greaves, Band 6, "Confirming Phosphine in the Atmosphere of Venus"), 2021.2.00096.S (Cordiner, Band 6, "Investigating a bottleneck in the phosporous cycle, and a search for active volcanism on Venus", release dates 2023-08-16 and 2024-10-27), 2022.1.01080.S (Akins, Bands 3 and 4, "Dynamics in Venus' Sub-cloud Atmosphere", release 2024). All listed release dates are in the past, so all are public. - [ALMA TAP service](https://almascience.eso.org/tap/sync)
- [FIRST-HAND] CADC (Canadian Astronomy Data Centre) TAP service `argus` answers anonymous ADQL on the `caom2` tables for the JCMT collection; see Q3 for the Venus project list. - [CADC argus TAP](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync)
- [FIRST-HAND] IRSA SOFIA archive: TAP tables `sofia.observation`, `sofia.plane`, `sofia.artifact`, `sofia.proposals` exist. Venus observations returned: GREAT plan IDs 75_0059 (8 observations), 75_0068 (3), 83_0916 (7), all with observation IDs beginning `2021-11-10_GR_F789...`; EXES plan IDs 04_0078 (6) and 86_0007 (2), January 2017. Target name is stored as `@VENUS` for GREAT and `Venus` for EXES. - [IRSA TAP](https://irsa.ipac.caltech.edu/TAP/sync)
- [SECOND-HAND] MESSENGER MASCS (UVVS and VIRS) EDR and CDR products from the Earth and Venus passes, 2004 to 2008, are at the PDS Atmospheres Node; I saw the volumes `messmas_1001`, `messmas_2001`, `messmas_2101` in the data root listing but did not open them. - [PDS Atmospheres Venus matrix](https://pds-atmospheres.nmsu.edu/data_and_services/atmospheres_data/VENUS/venus_matrix.html); [data root](https://atmos.nmsu.edu/PDS/data/)
- [SECOND-HAND] Parker Solar Probe data are on NASA CDAWeb; Solar Orbiter data are in ESA's Solar Orbiter archive; BepiColombo MPO-MAG Venus flyby data "will be available" in the PSA but were on Zenodo at the time of a 2024 paper. - [Venus magnetotail flyby paper](https://arxiv.org/pdf/2410.21856)
- [FIRST-HAND] Other Venus holdings visible in the PDS Atmospheres data root: `pvouvs_0001` and `pv01_1001/1002` (Pioneer Venus Orbiter UV spectrometer images, 1978 to 1992), `pvoro_bundle` and `pvo_otur_bundle` (PDS4, Pioneer Venus Orbiter radio occultation and turbulence), `pv_sed_bundle`, `pvmp_dlbi`, `magellan_rss_raw` (Magellan radio science). - [data root](https://atmos.nmsu.edu/PDS/data/); [PDS4 root](https://atmos.nmsu.edu/PDS/data/PDS4/)

### Inferences
- The practical "open today, no account needed" set for cloud-layer work is: LNMS (PDS4 CSV), Vega balloons (PDS3 tables), Akatsuki (PDS3/PDS4 FITS and NetCDF), ALMA, JCMT (CADC), SOFIA (IRSA). Venus Express is open in the licensing sense but now sits behind a free registration wall, which breaks older scripted mirrors and any tutorial that uses anonymous `wget` on `archives.esac.esa.int/psa/ftp`.
- Tooling implied by the formats I saw: plain CSV or `pds4_tools` for the LNMS bundle; any FITS reader for Akatsuki L2b; NetCDF readers for Akatsuki L3; SPICE (SpiceyPy plus the `vco_spice` kernels) for geometry; TAP clients (`pyvo`, `astroquery`) for ALMA, CADC and IRSA; CASA for ALMA calibration; Starlink for JCMT heterodyne data. Of these I only exercised raw HTTP, TAP over HTTP, CSV parsing and a hand-written FITS header reader.

### Gaps
- Venus Express file layout, formats and current dataset versions could not be checked first-hand because of the 401. [BACKGROUND, UNVERIFIED]: VIRTIS products are PDS3 `.QUB`/`.CAL`/`.GEO` cubes, SOIR and SPICAV are PDS3 tables, and community readers exist (for example the LESIA `virtispds` IDL/GDL library and Python PDS3 readers such as `pdr` or `planetarypy`).
- Venera in-situ composition (gas chromatographs, mass spectrometers, X-ray fluorescence of aerosols on Venera 12/14 and Vega) and the Vega ISAV UV spectrometer: I found no machine-readable public archive. The PDS matrix has Venera rows that I did not open; [BACKGROUND, UNVERIFIED] these results exist mainly as tables in the 1980s literature.
- Pioneer Venus gas chromatograph (LGC), nephelometer and cloud particle size spectrometer (LCPS): listed in the PDS matrix but I did not open the links, so format and completeness are unconfirmed.
- Parker Solar Probe WISPR nightside images, BepiColombo MERTIS Venus flyby spectra, HST STIS Venus programmes, and IRTF TEXES/iSHELL Venus data: no first-hand confirmation. The PDS matrix still labels BepiColombo as "for release in 2022". My MAST TAP query failed on column names, so HST holdings are unverified. [BACKGROUND, UNVERIFIED]: TEXES is a visitor instrument whose data are generally held by the instrument team, not in a public archive.
- Magellan has no atmospheric spectrometer; its relevance is limited to radio occultation (H2SO4 vapour absorption and temperature profiles). I saw `magellan_rss_raw` listed but did not inspect it.
- I could not open any GitHub repository page or API record for specific repositories (session policy), only run repository searches.

---

## Q2. Wavelength range, type of instrument, and altitude actually sensed

### Takeaway
There is exactly one true hyperspectral imager with a Venus archive (VIRTIS-M on Venus Express); everything else is a filter imager, a point or occultation spectrometer, a disc-integrated or interferometric mm/sub-mm spectrometer, or an in-situ probe. Only the nightside near-infrared windows (VIRTIS, Akatsuki IR2, SPICAV-IR) and in-situ probes carry information from at or below the cloud deck, and the windows mostly sense 30 to 50 km, below the temperate layer, with the clouds acting as a modulating screen.

### Cited Findings
- [SECOND-HAND] VIRTIS has two optical heads. VIRTIS-M is the imaging spectrometer, "moderate spectral resolution in the range between 0.25 um and 5.2 um", split into M-VIS (0.25 to 1 um) and M-IR (1 to 5.2 um). VIRTIS-H is a high spectral resolution point spectrometer covering 2 to 5 um. - [ESA VIRTIS instrument description](https://sci.esa.int/documents/34571/36233/1567256521119-VIRTISweb.pdf)
- [SECOND-HAND] On the nightside, radiance at 1.74 um is "a direct measurement of cloud opacity", while the window near 2.3 um carries CO, H2O, OCS and SO2 information; VIRTIS-H spectra have been used to model these gases over 30 to 40 km as a function of latitude. - [ESA note on VIRTIS nightside spectra](https://sci.esa.int/web/venus-express/-/40000-virtis-nightside-spectra-of-venus-deep-atmosphere)
- [SECOND-HAND] The 1.74 and 2.3 um windows are sensitive to H2SO4 clouds between about 48 and 80 km, and cloud-base altitude retrieval from VIRTIS-M alongside CO, H2O and OCS has been proposed. - [EPSC 2009 abstract](https://meetingorganizer.copernicus.org/EPSC2009/EPSC2009-249.pdf)
- [SECOND-HAND] SOIR (solar occultation, part of SPICAV) records atmospheric transmission at 2.2 to 4.3 um at about 0.15 cm-1 resolution, the highest spectral resolution on Venus Express, and probes "above the cloud layer (65 to 150 km)", in some conditions to 185 km. - [SOIR in-flight performance paper (PSA document; now behind login)](https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/SPICAV-SOIR/VEX-Y-V-SPICAV-2-SOIR-EXT3-V3.0/DOCUMENT/INSTRUMENT_CALIB_PAPER.DOC); [SPICAV/SOIR compendium](https://hal-insu.archives-ouvertes.fr/insu-01297495v1)
- [SECOND-HAND] SPICAV-IR observed the 1.10 and 1.18 um nightside windows; combined SPICAV-IR and VIRTIS results support a uniform H2O profile below 40 km. - [Bezard et al. 2011, Icarus](https://ui.adsabs.harvard.edu/abs/2011Icar..216..173B)
- [FIRST-HAND, archive description text] Akatsuki instruments as described by DARTS: UVI images at 283 nm and 365 nm (SO2 and the unknown UV absorber; the DARTS sentence pairs them in the opposite order, which looks like a wording slip); IR1 filters at 0.90 um (day and night), 0.97 um and 1.01 um, sensing "mostly from the surface and a little from the atmosphere"; IR2 uses windows at 1.74, 2.26 and 2.32 um where "the outgoing infrared radiation originates from the altitudes 35 -- 50 km", the 2.32 um filter containing a CO band; LIR is an 8 to 12 um camera mapping cloud-top temperature; RS is radio occultation with an ultra-stable oscillator. - [AKATSUKI Science Data Archive](https://darts.isas.jaxa.jp/missions/akatsuki/index_en.html)
- [SECOND-HAND] SOFIA GREAT (far-infrared heterodyne) Venus observations over three flights in November 2021 gave a PH3 upper limit of 0.8 ppb "between 75-110 km". - [Cordiner et al. 2022 preprint](https://web3.arxiv.org/pdf/2210.13519)
- [SECOND-HAND] For the 267 GHz PH3 J=1-0 line (JCMT and ALMA), the claimant team quotes abundances "in the gas column above ~55 km", while the independent reanalysis argues the line core that survives processing only constrains ">75 km, above the cloud decks". - [Greaves et al. 2021, "Recovery of Spectra of Phosphine in Venus' Clouds"](https://arxiv.org/pdf/2104.09285); [Villanueva et al. 2021](https://arxiv.org/pdf/2010.14305)
- [FIRST-HAND] LNMS is in situ: 51 scans of 232 preselected mass channels from 1.008 to 208.019 amu, with atmospheric scans from 64.2 km to 0.2 km, at roughly 1.2 km per 64 s scan (my reading of the CSV; the altitude step is 1.0 to 2.3 km through the cloud layer). - [PDS4 LNMS data](https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/data/)
- [FIRST-HAND] Vega balloons are in situ at "roughly 50km altitude" but carried no composition instrument (pressure, temperature, light level, cloud backscatter, vertical wind). - [vega_5001 AAREADME](https://atmos.nmsu.edu/PDS/data/vega_5001/aareadme.txt)

Summary table (source column says where each row comes from):

| Instrument | Type | Spectral coverage | Altitude sensed | Basis |
|---|---|---|---|---|
| VEx VIRTIS-M | Hyperspectral imager (cubes) | 0.25 to 5.2 um, moderate resolution | Dayside: cloud tops and above. Nightside windows: below-cloud thermal emission, modulated by 48 to 80 km cloud opacity | SECOND-HAND (ESA, EPSC 2009) |
| VEx VIRTIS-H | Point spectrometer, high resolution | 2 to 5 um | Nightside 2.3 um window: gases at 30 to 40 km | SECOND-HAND (ESA) |
| VEx SPICAV-IR | Point spectrometer | includes 1.10 and 1.18 um windows | Nightside: H2O below 40 km | SECOND-HAND (Bezard 2011) |
| VEx SOIR | Solar occultation echelle spectrometer | 2.2 to 4.3 um, ~0.15 cm-1 | 65 to 150 km (to 185 km) | SECOND-HAND |
| Akatsuki UVI | Filter imager | 283, 365 nm | Cloud top (reflected sunlight) | DARTS text; altitude is BACKGROUND |
| Akatsuki IR2 | Filter imager | 1.74, 2.26, 2.32 um | 35 to 50 km emission, cloud silhouettes | DARTS text |
| Akatsuki IR1 | Filter imager | 0.90, 0.97, 1.01 um | Surface and lowest atmosphere | DARTS text |
| Akatsuki LIR | Thermal imager | 8 to 12 um | Cloud-top temperature | DARTS text |
| ALMA / JCMT | mm/sub-mm heterodyne (interferometer / single dish) | e.g. Band 6 near 266 to 267 GHz | Line cores: mesosphere; disputed whether 55 km or 75 km and up | SECOND-HAND, contested |
| SOFIA GREAT | Far-IR heterodyne | PH3 rotational lines | 75 to 110 km | SECOND-HAND |
| PV LNMS | In-situ mass spectrometer | 1 to 208 amu, 232 channels | 64 to 0 km, compromised 50 to ~26 km | FIRST-HAND |
| Vega balloons | In-situ meteorology | n/a | ~50 km | FIRST-HAND (README) |

### Inferences
- "Hyperspectral imaging of the habitable cloud layer" is a slight misnomer for the existing data: VIRTIS-M night cubes image the lower and middle clouds as opacity patterns against deeper thermal emission, and the gas information in those cubes refers mostly to 30 to 45 km. Cloud-layer composition from remote sensing is therefore indirect (aerosol optical depth, particle-size mode ratios, acid concentration proxies), not a direct gas inventory at 48 to 60 km.
- The two ALMA continuum projects (2015.1.01531.S "lower-cloud level", 2022.1.01080.S "Sub-cloud Atmosphere") are the mm-wave datasets most likely to bear on the 48 km region, judging from their titles alone; I have not read the associated papers.

### Gaps
- Quantitative spectral resolving powers and spatial sampling for VIRTIS-M and VIRTIS-H, SPICAV-UV range, VMC filters, and VeRa/Akatsuki radio-occultation altitude ranges were not confirmed from a fetched source. [BACKGROUND, UNVERIFIED]: VIRTIS-M-IR sampling about 10 nm, VIRTIS-H resolving power about 1000 to 2000; SPICAV-UV 118 to 320 nm; SPICAV-IR 0.65 to 1.7 um; radio occultations give temperature from roughly 40 to 90 km and H2SO4 vapour absorption near and below the cloud base (about 35 to 50 km); Akatsuki IR2 also has 2.02 um (CO2 band, cloud-top altitude) and 1.65 um filters; IR1 and IR2 stopped working in December 2016, so their archive covers under one year.
- Weighting functions for each nightside window (peak altitude and width) were not sourced; the 30 to 40 km and 35 to 50 km figures above are the only cited numbers.

---

## Q3. Phosphine claim datasets: ALMA and JCMT project codes, and whether reprocessing scripts are public

### Takeaway
The raw data for every phosphine observation are public and I located them first-hand: ALMA 2018.A.00023.S (one member ObsUnitSet, uid://A001/X13b3/X1f), JCMT S16BP007 (the 2017 discovery data), JCMT M22AL006 (the JCMT-Venus long-term programme; note the code is M22AL006, PI Clements, not M22AL003), plus later JCMT runs, and SOFIA GREAT plan 75_0059 and companions. Scripts are a weaker story: the original reduction scripts were published as journal supplementary software and ALMA staff released corrected calibration scripts, but I found no maintained, citable GitHub or Zenodo repository from the Greaves, Villanueva, Snellen or Akins groups.

### Cited Findings
- [FIRST-HAND] ALMA TAP query result for `proposal_id='2018.A.00023.S'`: PI "Greaves, Jane"; title "Confirming Phosphine in the Atmosphere of Venus"; Band 6; single member OUS `uid://A001/X13b3/X1f`; targets Venus (t_min MJD 58547.542, i.e. 2019-03-05), Callisto (MJD 58547.516) and J2000-1748; spectral windows centred near 266.12 and 266.90 GHz; `obs_release_date` 2020-11-15. - [ALMA TAP](https://almascience.eso.org/tap/sync)
- [SECOND-HAND] The 2020-11-15 release date matches the re-release: a spurious ripple was identified, the data were withdrawn, and JAO/ESO staff reprocessed the raw data and "provided new scripts" handling bandpass and non-linearity problems. - [ALMA announcement](https://www.almaobservatory.org/?p=62731)
- [SECOND-HAND] The discovery paper credits JCMT Service Programme S16BP007 and ALMA DDT programme 2018.A.0023.S, states the raw data are public via the JCMT and ALMA archives, and provides reduction scripts as "Supplementary Software 1 (JCMT) and 2-4 (ALMA)"; processed data are "available from the corresponding author upon reasonable request". - [Greaves et al. 2020 preprint](https://arxiv.org/pdf/2009.06593)
- [FIRST-HAND] CADC `caom2` query (collection JCMT, target Venus, after MJD 57500) returned these projects: S16BP007 (PI Jane S. Greaves, RxA3m-ACSIS, 64 planes, MJD 57862.7 to 57920.8, i.e. about 2017-04-19 to 2017-06-16, rest wavelength 1.12305 mm which is about 266.94 GHz); M20AD002 (PI Jessica Dempsey, 'U'u-ACSIS, 80 planes, MJD 59058.6 to 59060.8, about 2020-07-28 to 07-30, about 266.9 GHz); M22AL006 (PI David Clements, 'U'u-ACSIS, 2362 planes, MJD 59604.96 to 60211.70, about 2022-01-25 to 2023-09-24); R25AP008 (PI Wei Tang, 'U'u-ACSIS, 454 planes, MJD 60786.7 to 60796.9, about 2025-04-21 to 05-01). Unrelated Venus programmes by Hideo Sagawa (M16BP079, M17AP081, M18BP064, M20BP058, M21BF010, R25AP006; HARP and other receivers) also appear. - [CADC argus TAP](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync)
- [SECOND-HAND] JCMT-Venus is described by its team as a long-term programme monitoring Venus at mm wavelengths, with 200 hours awarded across four campaigns and a "Period 4" run of 10 days from 21 April to 1 May 2025; they report "PH3 still found, but possibly variable in both time and across face of Venus". This is a conference talk, not a refereed result. The dates match the R25AP008 planes I found at CADC. - [NAM 2025 slides](https://conference.astro.dur.ac.uk/event/7/contributions/238/attachments/137/323/venus_nam_2025.pdf)
- [SECOND-HAND] A JCMT-Venus summary was scheduled for EPSC in September 2026. I did not read the abstract. - [EPSC2026-1119](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-1119.html)
- [SECOND-HAND] Independent reanalyses used the public data and scripts: Snellen et al. reanalysed 2018.A.00023.S and found no statistically significant PH3; Villanueva et al. could not reproduce the detection and set upper limits; Greaves et al. replied that PH3 is recovered at about 5 sigma with ALMA and later released "a data-processing script that enables the whole-planet result to be reproduced". - [Snellen et al. 2020](https://arxiv.org/pdf/2010.09761); [Villanueva et al. 2021](https://arxiv.org/pdf/2010.14305); [Greaves et al. reply](https://arxiv.org/abs/2011.08176v2); [Greaves et al. 2021 recovery paper](https://arxiv.org/pdf/2104.09285)
- [FIRST-HAND for the archive rows, SECOND-HAND for the science] SOFIA GREAT Venus data sit at IRSA under plan IDs 75_0059, 75_0068 and 83_0916 (flight F789 on 2021-11-10 and following). Cordiner et al. derived an upper limit of 0.8 ppb at 75 to 110 km; Greaves et al. reprocessed the same data and claim a 5.7 sigma recovery at about 3 ppb. - [IRSA TAP](https://irsa.ipac.caltech.edu/TAP/sync); [Cordiner et al. 2022](https://web3.arxiv.org/pdf/2210.13519); [Greaves et al. SOFIA reanalysis](https://web3.arxiv.org/pdf/2211.09852)
- [FIRST-HAND] Zenodo search (title contains Venus and phosphine/PH3) returned: record 7692288 (the Greaves SOFIA preprint), 10721337 ("Phosphine in Venus' clouds: news from far-IR and mm spectra", Greaves, 2024-02-28), and a brand-new record 25159245, "Blind Reanalysis of Venus Phosphine (PH3 266.944 GHz) in ALMA QA3 Recalibrated Data" (creator Ricardo Pinho, dated 2026-12-13), with a matching GitHub repository `rpinho/venus-phosphine-alma-qa3-2026` ("Pre-registered blind multi-estimator reanalysis..."). These last two appeared one day before this note was written; they are not peer reviewed and I have not read or run them. - [Zenodo 10721337](https://zenodo.org/records/10721337); [Zenodo 25159245](https://zenodo.org/records/25159245); [GitHub repository](https://github.com/rpinho/venus-phosphine-alma-qa3-2026)
- [FIRST-HAND] GitHub repository search for "venus phosphine" returned only 3 repositories in total, none from the original or rebuttal teams. - [GitHub search](https://github.com/search?q=venus+phosphine&type=repositories)

### Inferences
- A user can reprocess the ALMA result end to end: request member OUS uid://A001/X13b3/X1f from the ALMA archive (raw ASDMs plus the QA3 calibration scripts), run in the CASA version named in the delivered scripts, then apply either the Greaves supplementary scripts or their own imaging and baseline-fitting choices. The scientific disagreement is almost entirely about those downstream choices (polynomial baseline order, which baselines and which parts of the disc to keep), so any reprocessing should pre-register them.
- For JCMT the discovery data are small (64 planes under S16BP007) and need the Starlink ORAC-DR/SMURF/KAPPA stack; the 2022 to 2023 JCMT-Venus set is much larger (2362 planes) and appears public by plane count, but I did not check per-plane release dates or download a file.
- The absence of maintained public repositories from the main protagonists means "reprocessing scripts are public" is only true in the weak sense of journal supplements and observatory-provided calibration scripts.

### Gaps
- I did not download any ALMA or JCMT visibility/spectral data (ALMA raw data for this project are multi-gigabyte), so nothing about the PH3 line itself was verified here.
- I could not confirm where the Greaves 2021 "data-processing script" is hosted, whether Villanueva et al. published their PSG configuration files, or whether Akins et al. 2021 ("Complications in the ALMA detection of phosphine at Venus") released code; searches returned no repository links. Lincowski et al. 2021 and Thompson 2021 were not checked.
- Proprietary status of individual JCMT planes (M22AL006, R25AP008) was not checked; R25AP008 is recent enough that some planes may still be proprietary.
- The ALMA 2021.2.00096.S (Cordiner) phosphorus-cycle dataset is public by release date, but I found no published result from it in this session.

---

## Q4. Is the Mogul et al. 2021 LNMS re-analysis dataset public? What masses and altitudes?

### Takeaway
Yes, and better than in 2021: the underlying LNMS count table is public three ways (NSSDCA scan PSPA-00649, Zenodo 10.5281/zenodo.15159583, and since 2025 a machine-readable PDS4 CSV, DOI 10.17189/n23p-9r21), and Mogul has posted a derived-abundance spreadsheet (10.5281/zenodo.17148805). The table covers 232 mass channels from 1.008 to 208.019 amu in 46 atmospheric scans from 64.2 km to 0.2 km, but only 9 full-energy (70 eV) scans with data fall inside 64 to 48 km, and the inlet was choking from about 50 km downward.

### Cited Findings
- [SECOND-HAND] Paper: Mogul, Limaye, Way and Cordova, "Venus' Mass Spectra Show Signs of Disequilibria in the Middle Clouds", GRL 48, e2020GL091327 (2021), DOI 10.1029/2020GL091327. Its data statement points to NSSDC ID PSPA-00649, says the full archive data were posted by NSSDC on 2020-10-08, and names no Zenodo deposit at the time. - [Mogul et al. 2021 (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8244101)
- [SECOND-HAND] Altitudes used: main focus 64.1 to 51.3 km (before the clog), with 51.3 km the primary altitude for the assignment table; 50 to 25 km treated as clogged by aerosol solutes (indicated as sulfuric acid) and used only for limited purposes. - [Mogul et al. 2021 (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8244101)
- [SECOND-HAND] Mass assignments at 51.3 km include H2 (2.016), CH4 (16.031), NH3 (17.026, tentative, dominated by 13CH4), H2O (18.010), HCN (27.010), CO (27.988/27.995), N2 (28.012), C2H6 (30.046), 32S (31.972), O2 (31.990), a PH3 + H2S composite at 33.992, PH2D/HDS near 35.005, HCl (35.981), HNO2 (47.000), HNO3 (62.995), SO2 (63.962), C6H6 (78.053), NSCl (80.947, tentative). - [Mogul et al. 2021 (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8244101)
- [SECOND-HAND] PH3 (33.997382 amu) and H2S (33.987721 amu) differ by 0.00966 amu; separating them needs resolving power of roughly 3400 to 3500, whereas the fitted LNMS resolving power was 471 at 16 amu (reported value at least 440). The authors therefore fitted a composite: about 82% PH3 (about 19 counts) and 18% H2S (about 4 counts) at 51.3 km, against CO2+ of about 1,769,472 counts. They describe the phosphine and disequilibrium findings as suggestive, not confirmed, and note that archive lacks in-flight correction data, peak profiles and control spectra. - [Mogul et al. 2021 (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8244101)
- [FIRST-HAND] The PDS4 table has 245 columns: 13 housekeeping/atmospheric-state columns (scan number, frame, altitude, electron energy, ground received time, pressure, temperature, density, and frame-interpolated versions) followed by 232 mass channels from 1.008 to 208.019 amu, with no duplicated headers. 51 rows: scans 1 to 4 are pre-opening background, scan 5 is empty, scans 6 to 51 are atmospheric (64.2 km to 0.2 km). - [gas_samples.csv](https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/data/gas_samples.csv)
- [FIRST-HAND] Scans inside or bracketing the cloud layer in the table: 64.2, 61.9, 59.9, 58.3, 56.8 (row present but all count fields blank), 55.4, 54.0 (30 eV), 52.7 (22 eV), 51.3, 50.3, 49.4, 48.4 km, then a jump to 45.2 km. So between 60 and 48 km there are 10 scans, of which 1 is blank and 2 are low-electron-energy scans, leaving 7 normal 70 eV scans (59.9, 58.3, 55.4, 51.3, 50.3, 49.4, 48.4 km); only the first 4 of those precede the inlet blockage. - [gas_samples.csv](https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/data/gas_samples.csv)
- [FIRST-HAND] The bundle user guide states the electron energy was cycled to 30 and 22 eV beginning at 54, 30 and 9 km; that the secondary (larger) microleak was open about 12 minutes and valved off shortly before parachute jettison at about 47 km; and that "from approximately 50 to 28 km altitude the microleaks were blocked by an overcoating of cloud particle materials", with the primary leak reopening below about 30 to 28 km. - [bundle_user_guide.pdf](https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/document/bundle_user_guide.pdf)
- [FIRST-HAND] Zenodo 17148805 description: "The evolved gases of SO2 and H2O arise from decomposing aerosols captured at ~ 51-48 km. CO2 abundances are from Mogul et al, Icarus 2023", with associated references Mogul et al. JGR Planets 2025, MethodsX 2023, Icarus 2023 and GRL 2021. The spreadsheet has one sheet (50 rows by 20 columns) with altitude, electron energy, pressure, density, normalised CO2 counts, apparent CO2 densities under three treatments, and SO2 apparent mixing ratios with errors (further columns not inspected). - [Zenodo 17148805](https://zenodo.org/records/17148805)

### Inferences
- The 2021 GRL paper did not come with its own processed dataset; what is public is the raw count table plus a later (2025) derived-abundance spreadsheet. Reproducing the 2021 peak fits requires re-implementing the Gaussian peak-shape fitting described in the paper and its supplement (the supplement is on NASA NTRS).
- The PDS4 CSV and the Mogul papers both descend from the same scanned printout, but the PDS4 version went through OCR at NSSDCA. Anyone doing low-count work (single-digit counts at 33.992 or 30.973 amu) should diff the CSV against the scanned PDF for the rows they use.
- The altitude count matters for any cloud-layer claim: the entire in-situ mass-spectrometric record for the 48 to 60 km layer is a handful of 64-second scans from one probe at one location on one day in 1978.

### Gaps
- I did not open the GRL supporting information or the 2023 Icarus / 2025 JGR Planets papers, so the later revisions of the assignments (and whether the PH3 interpretation was strengthened or weakened) are not covered here.
- I did not verify the OCR accuracy of the PDS4 CSV against the scan. One cross-check passed: the CSV value for 43.991 amu at 51.3 km (1,769,472) equals the CO2+ count quoted in Mogul et al. 2021.

---

## Q5. Open radiative-transfer and retrieval tools, line lists, and the CO2 line-shape problem

### Takeaway
I could not do a proper first-hand survey of tools (GitHub repository pages were not reachable from my session), so this section is the weakest: the only sourced content concerns the CO2 far-wing and line-mixing problem, which is the dominant systematic for any retrieval that uses the nightside windows to reach the lower clouds. Tool names and URLs are listed under Gaps as background knowledge to verify.

### Cited Findings
- [SECOND-HAND] In the far wings of CO2 bands the true absorption is orders of magnitude below a Lorentzian prediction; a line-mixing model in the strong-collision approximation gives a fourth-power decay of band wings. - [Rodin et al., Venus 2010 conference](https://venus2010.lesia.obspm.fr/sites/venus2010/IMG/pdf/09-02_Rodin.pdf)
- [SECOND-HAND] Opacity in the Venus transparency windows "is determined by absorption in far wings of CO2 vibrational bands and pressure-induced continuum", and window spectroscopy is a key input to routine mapping. - [EGU 2007 abstract](https://www.meetings.copernicus.org/www.cosis.net/abstracts/EGU2007/04980/EGU2007-J-04980.pdf)
- [SECOND-HAND] Measurements and modelling of high-pressure pure CO2 spectra (Tran et al. 2011) address line-coupling that transfers absorption from wings to band centres. - [Tran et al. record](https://researchportal.ip-paris.fr/en/publications/measurements-and-modelling-of-high-pressure-pure-cosub2sub-spectr/)
- [SECOND-HAND] A 2025 Venus Planetary Climate Model abstract reports that after updating collision-induced absorption and CO2 line shapes, the windows are "not opaque enough to reproduce the observed temperature profile", and the authors tested extra continuum opacity. - [EPSC-DPS 2025 abstract](https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-591.html)
- [SECOND-HAND] A recent open model of scattered thermal radiation for Venus from 3 to 5 um exists as a preprint. - [arXiv:2402.03926](https://web3.arxiv.org/pdf/2402.03926)
- [SECOND-HAND] Villanueva et al. used independent radiative-transfer analyses of the ALMA and JCMT data for their PH3 upper limits, and argued the claimed feature could be mesospheric SO2. - [Villanueva et al. 2021](https://arxiv.org/pdf/2010.14305)
- [FIRST-HAND, reachability only] `https://psg.gsfc.nasa.gov/` and `https://hitran.org/` both returned HTTP 200 from my session. I did not run a PSG calculation or download line lists. - [NASA PSG](https://psg.gsfc.nasa.gov/); [HITRAN](https://hitran.org/)

### Inferences
- For the 48 to 60 km question the usable remote-sensing forward problem is: thermal emission from 30 to 45 km at about 1.74 and 2.3 um, passed through multiply scattering H2SO4 clouds. Errors in CO2 continuum and far-wing opacity trade directly against retrieved cloud opacity and trace-gas abundance, so published trace-gas numbers from the windows carry a model-dependent systematic that is usually larger than the noise.
- For mm/sub-mm work (PH3, SO2, HDO, SO) the limiting spectroscopy is different: CO2 pressure-broadening coefficients for the target lines and the instrumental baseline, since lines formed near 55 km are several GHz wide and are largely removed by baseline fitting.

### Gaps
- [BACKGROUND, UNVERIFIED] Tools a user would normally consider, none confirmed in this session: NASA Planetary Spectrum Generator (web and API at psg.gsfc.nasa.gov; Docker images for local installs; has Venus templates and was the tool used by Villanueva et al.); NEMESIS (Oxford; Fortran `radtrancode`) and its Python successor archNEMESIS; petitRADTRANS (exoplanet-oriented; its correlated-k tables are not built for CO2-broadened, 1 to 90 bar Venus conditions); SMART (Meadows and Crisp; long used for Venus nightside modelling; distribution by request); KOPRA; RADIS and ExoJAX for line-by-line work; HITRAN2020 with CO2-broadening parameters for some species; HITEMP CO2 and the Ames/ExoMol CO2 lists for hot bands in the deep atmosphere; ExoMol PH3 (SAlTY) list; HITRAN collision-induced absorption tables for CO2-CO2.
- Whether PSG, NEMESIS or archNEMESIS ship a ready Venus cloud model (four-mode H2SO4 aerosol with 75 to 96% acid refractive indices) was not checked.
- No source was found comparing these codes on a common Venus nightside benchmark.

---

## Q6. Practical limits: which datasets resolve the 48 to 60 km layer, and which only see above the cloud tops?

### Takeaway
No open remote-sensing dataset measures trace-gas composition inside the 48 to 60 km layer directly. Composition there is constrained by (a) one compromised in-situ mass-spectrometer descent (LNMS, plus older probe results available mainly in the literature), (b) nightside near-infrared windows that sense gas at 30 to 45 km and cloud opacity above it, and (c) mm/sub-mm and occultation data that are robust only above about 65 to 75 km. Claims about cloud-layer gases from the latter category rest on extrapolating a vertical profile downward.

### Cited Findings
- [SECOND-HAND] Above the clouds only: SOIR 65 to 150 km (to 185 km); SOFIA GREAT PH3 limit applies to 75 to 110 km. - [SPICAV/SOIR compendium](https://hal-insu.archives-ouvertes.fr/insu-01297495v1); [Cordiner et al. 2022](https://web3.arxiv.org/pdf/2210.13519)
- [SECOND-HAND, contested] mm-wave PH3: the claimants say the absorption arises in "the gas column above ~55 km"; the rebuttal says the data constrain only ">75 km, above the cloud decks". - [Greaves et al. 2021](https://arxiv.org/pdf/2104.09285); [Villanueva et al. 2021](https://arxiv.org/pdf/2010.14305)
- [SECOND-HAND / archive text] Below the temperate layer: Akatsuki IR2 windows originate at 35 to 50 km; VIRTIS-H 2.3 um gas retrievals refer to 30 to 40 km; SPICAV-IR and VIRTIS H2O refers to below 40 km. - [AKATSUKI Science Data Archive](https://darts.isas.jaxa.jp/missions/akatsuki/index_en.html); [ESA VIRTIS note](https://sci.esa.int/web/venus-express/-/40000-virtis-nightside-spectra-of-venus-deep-atmosphere); [Bezard et al. 2011](https://ui.adsabs.harvard.edu/abs/2011Icar..216..173B)
- [SECOND-HAND] Cloud structure itself (48 to 80 km) modulates the 1.74 and 2.3 um windows, so VIRTIS-M and IR2 map cloud opacity in the layer of interest even though they do not measure its gas composition. - [EPSC 2009 abstract](https://meetingorganizer.copernicus.org/EPSC2009/EPSC2009-249.pdf)
- [FIRST-HAND] In situ: LNMS has scans at 59.9, 58.3, 55.4, 51.3, 50.3, 49.4 and 48.4 km at 70 eV, but my tabulation shows the CO2 (43.991 amu) count rate collapsing from 1,769,472 at 51.3 km to 442,368 at 50.3 km, 83,968 at 49.4 km, 65,536 at 48.4 km and 264 at 45.2 km while ambient pressure was rising, the signature of the inlet blockage. Only scans at or above 51.3 km are free of it. - [gas_samples.csv](https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/data/gas_samples.csv)
- [FIRST-HAND] Vega balloons sampled about 50 km for about 46 hours each, but with meteorological sensors only. - [vega_5001 AAREADME](https://atmos.nmsu.edu/PDS/data/vega_5001/aareadme.txt)

### Inferences
- A defensible one-line summary for the report writer: "Open data let you image the cloud deck (VIRTIS-M, Akatsuki IR2/UVI/LIR), profile temperature and pressure through it (radio occultation, probes), and measure gases above it (SOIR, mm/sub-mm, SOFIA) and below it (near-IR windows), but the only direct gas-phase composition measurements inside 48 to 60 km are a few 1978 LNMS scans plus older probe gas-chromatograph and aerosol results."
- The blockage that ruins LNMS as a gas analyser from 50 to about 26 km is also what makes it interesting for aerosol chemistry: the gases evolved from the trapped droplets (H2O, SO2 and others) are the basis of the 2023 to 2025 Mogul re-analyses. That is aerosol composition from roughly 51 to 48 km, obtained by accident.
- Any new claim about a cloud-layer biosignature gas from existing archives will hinge on either re-fitting single-digit LNMS counts at unresolved isobars or on contested mm-wave baselines; neither can be settled by more analysis of the same data, only by new in-situ measurements.

### Gaps
- Pioneer Venus gas chromatograph (LGC) sample altitudes (commonly quoted as about 52, 42 and 22 km) and the Venera 11 to 14 and Vega gas chromatograph / aerosol analyser altitudes were not confirmed from a fetched source. [BACKGROUND, UNVERIFIED].
- I did not source averaging kernels for radio-occultation H2SO4 vapour or for the mm-continuum ALMA datasets, both of which probably reach the 45 to 50 km region.
- Status of future in-situ missions (Rocket Lab / MIT Venus Life Finder probe, DAVINCI, Shukrayaan/VOM, EnVision) is outside this note's scope and was not researched here.

---

## First-hand data access attempt (what actually worked on 2026-12-14)

### Takeaway
Network access worked for most archives. I downloaded and inspected three real products: the Pioneer Venus LNMS PDS4 count table (fully tabulated; the inlet-clogging signature and cloud-layer evolved-gas behaviour are plainly visible), Mogul's Zenodo derived-abundance spreadsheet (opened and read), and one Akatsuki UVI 283 nm Level 2b FITS image (header and pixel statistics read). I did not obtain any Venus Express, ALMA, JCMT or SOFIA data files; for those I only queried metadata. No figures were made; results below are tabulated numbers read straight from the files.

### Cited Findings

**Access log**

| Archive | Result from my session | URL |
|---|---|---|
| PDS Atmospheres Node (NMSU) | OK, anonymous directory listings and downloads | https://atmos.nmsu.edu/PDS/data/ |
| NSSDCA master catalogue | OK | https://nssdc.gsfc.nasa.gov/nmc/dataset/display.action?id=PSPA-00649 |
| Zenodo API | OK, search and file download | https://zenodo.org/api/records |
| JAXA DARTS | OK, anonymous listings and download | https://data.darts.isas.jaxa.jp/pub/pds3/ |
| ALMA archive TAP | OK (metadata only) | https://almascience.eso.org/tap/sync |
| CADC TAP (JCMT) | OK (metadata only) | https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync |
| IRSA TAP (SOFIA) | OK (metadata only) | https://irsa.ipac.caltech.edu/TAP/sync |
| ESA PSA file tree | BLOCKED: HTTP 401, COSMOS login required | https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/ |
| ESA PSA web UI / TAP | BLOCKED: redirect to downtime page | https://psa.esa.int/ |
| MAST TAP (HST) | Query failed (my column names were wrong); not retried | https://mast.stsci.edu/vo-tap/api/v0.1/caom/sync |
| GitHub | Repository search OK; individual repository API/pages refused by session policy | https://api.github.com/search/repositories |
| Two old PDS3 volumes `pv01_1001/1002` | Directory listing gave an empty reply; `aareadme.txt` was readable | https://atmos.nmsu.edu/PDS/data/pv01_1001/ |

**Files downloaded** (each in its own directory under `/tmp/claude-0/s/021007630995/scratchpad/`; scripts kept separately in `/tmp/claude-0/s/021007630995/scratchpad/scripts/`; all Python run with `-I`; the scratchpad is temporary and may not persist)

- `/tmp/claude-0/s/021007630995/scratchpad/dl_pds4_lnms/gas_samples.csv` (38,892 bytes, sha256 `99b4dd31...15d28`), plus `gas_samples.xml` and `bundle_user_guide.pdf`. Source: [PDS4 LNMS data](https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/data/)
- `/tmp/claude-0/s/021007630995/scratchpad/dl_zenodo_mogul/LNMS.CompiledResults.Zenodo.xlsx` (30,592 bytes, sha256 `863763df...9378e`). Source: [Zenodo 17148805](https://zenodo.org/records/17148805)
- `/tmp/claude-0/s/021007630995/scratchpad/dl_akatsuki_uvi/uvi_20160303_053112_283_l2b_v10.fit` (4,216,320 bytes, sha256 `551c84f6...80940`). Source: [DARTS UVI L2b r0008](https://data.darts.isas.jaxa.jp/pub/pds3/vco-v-uvi-3-cdr-v1.0/vcouvi_1001/data/l2b/r0008/)

**LNMS sanity analysis [FIRST-HAND]** (script: `/tmp/claude-0/s/021007630995/scratchpad/scripts/lnms_look.py`; raw counts per channel, no background subtraction, no calibration, no peak fitting)

Structure check: 245 columns, 51 data rows, all rows the same length, 232 mass channels (1.008 to 208.019 amu), no duplicate channel headers.

Selected raw counts through the cloud layer and below (columns are channel masses in amu; species labels are the conventional nominal assignments, not something I derived):

| Scan | Alt (km) | eV | P (bar) | T (K) | 43.991 (CO2) | 18.010 (H2O) | 63.962 (SO2) | 33.992 (PH3+H2S region) | 30.973 (P region) | 135.907 (136Xe calibrant) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 to 4 | background | | | | 0 to 6 | 42 to 78 | 1 to 3 | 0 to 2 | 0 | 8448 to 8704 |
| 6 | 64.2 | 70 | 0.104 | 246.8 | 5,504 | 4 | 0 | 1 | 0 | 11,520 |
| 7 | 61.9 | 70 | 0.158 | 255.3 | 73,728 | 20 | 1 | 2 | 0 | 10,240 |
| 8 | 59.9 | 70 | 0.224 | 268.8 | 237,568 | 122 | 1 | 2 | 3 | 9,984 |
| 9 | 58.3 | 70 | 0.292 | 274.2 | 434,176 | 232 | 0 | 4 | 6 | 9,472 |
| 10 | 56.8 | 70 | 0.374 | 282.3 | blank | blank | blank | blank | blank | blank |
| 11 | 55.4 | 70 | 0.466 | 295.2 | 819,200 | 472 | 3 | 2 | 7 | 9,728 |
| 12 | 54.0 | 30 | 0.576 | 309.6 | 933,888 | 288 | 0 | 1 | 9 | 13,824 |
| 13 | 52.7 | 22 | 0.695 | 322.8 | 524,288 | 296 | 0 | 3 | 7 | 7,296 |
| 14 | 51.3 | 70 | 0.844 | 335.8 | 1,769,472 | 1,088 | 5 | 19 | 11 | 9,728 |
| 15 | 50.3 | 70 | 0.965 | 344.9 | 442,368 | 1,152 | 8 | 6 | 5 | 6,912 |
| 16 | 49.4 | 70 | 1.088 | 351.4 | 83,968 | 608 | 6 | 1 | 0 | 7,168 |
| 17 | 48.4 | 70 | 1.235 | 361.1 | 65,536 | 1,056 | 19 | 1 | 1 | 7,168 |
| 18 | 45.2 | 70 | 1.833 | 383.4 | 264 | 1,792 | 52 | 0 | 0 | 15,872 |
| 19 | 42.2 | 70 | 2.600 | 400.2 | 288 | 2,880 | 228 | 0 | 0 | 13,568 |
| 20 | 39.3 | 70 | 3.599 | 419.5 | 608 | 6,016 | 704 | 7 | 0 | 12,032 |
| 21 | 36.8 | 70 | 4.713 | 436.9 | 1,184 | 8,192 | 1,008 | 6 | 0 | 11,520 |
| 23 | 32.3 | 70 | 7.448 | 472.1 | 2,624 | 4,480 | 1,088 | 9 | 0 | 10,240 |
| 26 | 25.9 | 70 | 13.49 | 525.7 | 491,520 | 3,008 | 800 | 26 | 1 | 9,216 |
| 30 | 20.3 | 70 | 21.62 | 572.9 | 983,040 | 4,864 | 296 | 180 | 9 | 8,960 |
| 50 | 0.9 | 70 | 87.03 | 723.6 | 2,162,688 | 44,032 | 480 | 2,048 | 38 | 12,032 |

What this shows, stated conservatively:

1. The file is real instrument data with the documented structure: four background scans, an empty fifth, then atmospheric scans, with low-energy scans (30 and 22 eV) at 54.0/52.7, 30.1/28.1 and 9.1/8.2 km.
2. CO2 counts rise with ambient pressure from 64.2 km to 51.3 km, then fall by a factor of about 6,700 between 51.3 km and 45.2 km while pressure doubles, and recover abruptly at 25.9 km. That is the inlet blockage described in the user guide and by Mogul et al.; it is unambiguous in the raw table.
3. The internal calibrant channel (135.907 amu) stays within roughly 7,000 to 16,000 counts across the whole descent, so the collapse is an inlet effect, not a detector failure.
4. During the blockage, the 18.010 (H2O) and 63.962 (SO2) channels climb to their maxima (8,192 at 36.8 km and about 1,088 at 34.5 to 32.3 km respectively) while CO2 is near zero. This is consistent with the published interpretation that gases were evolving from trapped cloud material. I am reporting the count behaviour, not confirming the interpretation.
5. At 51.3 km the 33.992 amu channel reads 19 counts (neighbouring channels 33.966 = 15, 34.005 = 21) against 1,769,472 at 43.991, a raw count ratio near 1e-5. This is the datum behind the "PH3 or H2S" discussion. With an instrument resolving power in the hundreds, these raw numbers cannot separate PH3 from H2S, and the same channel reads 0 to 7 counts in the scans above and immediately below. I did no fitting and draw no conclusion about phosphine.
6. Large counts appear only as multiples of large powers of two (for example 1,769,472 = 27 x 65,536; 819,200 = 100 x 8,192), which suggests compressed counter telemetry with coarse precision at high count rates. I did not confirm the encoding from the documentation.
7. Cross-check passed: the 43.991 amu value at 51.3 km equals the CO2+ count quoted in Mogul et al. 2021.

**Mogul Zenodo spreadsheet [FIRST-HAND, read only]**: one sheet, "Gas Abundances from the Large Probe Neutral Mass Spectrometer". Example values as stored in the file: SO2 "apparent mixing ratio" 2.7 +/- 0.56 ppm at 51.3 km, 12.2 +/- 2.5 ppm at 48.4 km, 177 +/- 37 ppm at 45.2 km, 697 +/- 144 ppm at 42.2 km, peaking near 2,800 ppm at 32.3 km, then about 350 to 650 ppm below 20 km. The file's pressure and density columns differ slightly from the PDS4 table (for example 0.881 bar versus 0.844 bar at 51.3 km), so the two products use different atmospheric-structure interpolations. I did not reproduce any of these derived numbers.

**Akatsuki UVI [FIRST-HAND]** (script: `/tmp/claude-0/s/021007630995/scratchpad/scripts/fits_look.py`, a minimal hand-written FITS reader because `astropy` is not installed): header reads `INSTRUME = Ultra Violet Imager`, `FILTER = 283 nm`, `OBJECT = VENUS`, `DATE-OBS = 2016-03-03T05:31:12.022`, `BUNIT = W/m2/sr/m`, `EXPOSURE = 0.25`, spacecraft-to-Venus distance `S_DISTAV = 141331` (km), apparent diameter `S_APPDIA = 4.965` (deg), sub-spacecraft latitude 0.55. Image 1024 x 1024 float32; median 9.1e4, 99th percentile 2.5e7, maximum 3.6e7 in the stated units, so the illuminated disc occupies a small fraction of the frame at radiances of order 1e7 W/m2/sr/m. This confirms format and access only; a single-filter image carries no spectral information and I did not look for the SO2 band contrast against 365 nm.

### Inferences
- A newcomer can go from zero to a meaningful look at real Venus cloud-layer composition data in minutes using only the LNMS CSV; it is the highest value-per-byte dataset in this catalogue.
- Getting a real absorption-band spectrum (for example the 2.3 um CO band in a VIRTIS-H night spectrum, or CO2 lines in SOIR) now requires a COSMOS account first. Steps a user would follow: (1) register at the ESA COSMOS self-registration page linked from the 401 notice; (2) `curl -u <username> -O https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/VIRTIS/<DATASET_ID>/...` or use the PSA web UI at https://psa.esa.int/ once it is up; (3) read the PDS3 label and cube with a PDS3 reader; (4) use the dataset's `DOCUMENT/` directory (EAICD) for calibration and geometry conventions. I could not test steps 2 to 4.
- For ALMA, the equivalent path is the archive web query for project 2018.A.00023.S (or `astroquery.alma`), downloading the member OUS uid://A001/X13b3/X1f products and raw data, and restoring calibration with the delivered `scriptForPI.py` in the matching CASA version. Not tested here.

### Gaps
- No Venus Express product was accessed, so the "spectrum showing a known absorption band" part of the brief was not achieved.
- No plot was produced; the analysis is tabular only.
- The OCR-derived PDS4 CSV was not diffed against the scanned original.
- The UVI check used one arbitrary file; I did not open the 365 nm companion image, the L3 NetCDF maps, IR2 data, or the PDS4 bundles.

---

## Items flagged as changed or likely to change (state as of 2026-12-14)

### Takeaway
Three things differ from what older guides and papers describe: ESA PSA now requires login, the LNMS data are finally machine-readable, and Akatsuki's archive appears to be in its closing phase.

### Cited Findings
- [FIRST-HAND] ESA PSA file access is "now restricted to authenticated users" (COSMOS account). Older documentation and the PDS Atmospheres link tables still point at anonymous paths. - [PSA file tree](https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/)
- [FIRST-HAND] LNMS: PDS4 bundle (2025, DOI 10.17189/n23p-9r21) and Zenodo deposits (April and September 2025) postdate the 2021 GRL paper, which could only cite the NSSDCA scan. - [PDS Atmospheres LNMS page](https://atmos.nmsu.edu/data_and_services/atmospheres_data/PIONEER_Venus/lnms.html); [Zenodo 17148805](https://zenodo.org/records/17148805)
- [FIRST-HAND] Akatsuki: the latest DARTS releases (May and July 2025) carry data only up to March and April 2024, and no newer release is listed as of my fetch. - [AKATSUKI Science Data Archive](https://darts.isas.jaxa.jp/missions/akatsuki/index_en.html)
- [FIRST-HAND] JCMT phosphine monitoring continued into 2025 (R25AP008, April to May 2025), and a new third-party ALMA reanalysis appeared on Zenodo and GitHub on 2026-12-13. - [CADC argus TAP](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync); [Zenodo 25159245](https://zenodo.org/records/25159245)
- [FIRST-HAND] The NSSDCA direct PDF links for PSPA-00649 live under a `/planetary/temp/` path, which looks provisional; the PDS4 bundle carries copies of the same PDFs. - [NSSDCA PSPA-00649](https://nssdc.gsfc.nasa.gov/nmc/dataset/display.action?id=PSPA-00649)

### Inferences
- The data cut-off in April 2024 is consistent with the end of Akatsuki operations. [BACKGROUND, UNVERIFIED]: contact with the spacecraft was lost in spring 2024 and JAXA formally ended the mission in 2025; if so, the DARTS archive is essentially final apart from reprocessing.
- Scripts and tutorials written before the PSA login change will fail silently with HTML 401 pages saved in place of data; anyone automating downloads should check content types.

### Gaps
- I did not determine when the PSA authentication requirement started or whether an anonymous mirror remains (for example via the PDS or the VESPA/EPN-TAP services; `https://vespa.obspm.fr/planetary/data/` was reachable but not queried).
- The status and review state of the December 2026 "blind reanalysis" record are unknown.
