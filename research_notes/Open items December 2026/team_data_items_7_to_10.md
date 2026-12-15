# Team-held Venus data: items 7 to 10

Compiled 2026-12-15 from web and archive checks (PSA FTP listings read directly, IVOA registry and the BIRA EPN-TAP service queried, papers read in full where open). Only institutions and public request channels are named; no personal contact details.

---

## Item 7. Venus Express SPICAV/SOIR (BIRA-IASB): AOTF transfer function, adjacent-order leakage, upper-haze aerosol spectra

### What is public

**1. Tabulated AOTF transfer function per diffraction order, in the PSA.**
- The level 3 volumes (for example [VEX-Y-V-SPICAV-3-SOIR-V5.0/CALIB](https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/SPICAV-SOIR/VEX-Y-V-SPICAV-3-SOIR-V5.0/CALIB/)) contain:
  - `AOTF_TF_BINNING03/04/12/16.TAB`, one file per detector binning case.
  - `AOTF_F_WN.TAB`, the RF to wavenumber polynomials.
  - `BLAZE.TAB`.
  - `RESOL_BINNINGxx.TAB`.
- Five new V5.0 volumes were posted in September 2025 (see the [SOIR folder index](https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/SPICAV-SOIR/)). The CALIB labels carry a product creation date of 2017-03-22.
- Format of `AOTF_TF_BINNING03.TAB`, from its [label](https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/SPICAV-SOIR/VEX-Y-V-SPICAV-3-SOIR-V5.0/CALIB/AOTF_TF_BINNING03.LBL) and my parse of the file:
  - 752 rows, which is 94 orders (101 to 194) times 8 detector bins.
  - Each row has 2001 transmittance values on a grid of -100 to +100 cm-1 in 0.1 cm-1 steps.
- The grid spans about plus or minus 4.5 free spectral ranges (FSR = 22.38 cm-1), so the table already holds the adjacent-order wings. It is an empirical table, not a parametric model.
- My quick check of orders 128, 130 and 132 (bin 4 of binning case 03) gave:
  - A peak value of about 1.11. The table is not normalised to 1.
  - Values of about 0.30 at +1 FSR and about 0.19 at -1 FSR.
  - Only about 50% of the integrated transfer function lies within plus or minus half an FSR of centre. These are my own numbers, not published ones.
- [SOIR_CALIBRATION_DESC.TXT](https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/SPICAV-SOIR/VEX-Y-V-SPICAV-3-SOIR-EXT4-V1.0/DOCUMENT/SOIR_CALIBRATION_DESC.TXT) (Issue 002, April 2013) documents the files. It refers the reader to Nevejans et al. 2006, Mahieux et al. 2008 and Mahieux et al. 2009 for the physics. It does not describe the functional form behind the table.
- There is no separate "leakage correction" product. The adjacent-order contribution is computed inside the retrieval from this transfer function.

**2. How the retrievals treat the AOTF (published).**
- [Mahieux et al. 2010, JGR 115, E12014](https://www.issibern.ch/teams/venusso2/multimedia/pdf/Mahieux_SOIR_Venus_Asimat_JGR10.pdf) ([doi:10.1029/2010JE003589](https://doi.org/10.1029/2010JE003589)) gives the model:
  - The transfer function is "approximated by the sum of sinc squared functions" in RF, with a main-lobe FWHM of about 24 cm-1. Its shape varies along the wavenumber range.
  - The AOTF FWHM exceeds the FSR, so adjacent orders contribute to every spectrum.
  - "Usually, 3 diffraction orders are taken into account" (the central order plus or minus 1). More orders are added when strong lines fall further out.
  - The transfer function is refitted per spectrum: it is adapted on nAOTF points and shifted by dAOTF (their Eq. 6 and 7).
- In-flight calibration papers:
  - [Mahieux et al. 2008, Applied Optics 47(13)](https://doi.org/10.1364/AO.47.002252); a copy is in the PSA as [INSTRUMENT_CALIB_PAPER.DOC](https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/SPICAV-SOIR/VEX-Y-V-SPICAV-2-SOIR-EXT3-V3.0/DOCUMENT/INSTRUMENT_CALIB_PAPER.DOC).
  - [Mahieux et al. 2009, Optics Express 17(3), 2005](https://doi.org/10.1364/OE.17.002005), which measured the transfer function from solar-line miniscans ([BIRA repository record](https://orfeo.belnet.be/handle/internal/3307)).
  - Vandaele et al. 2013, "Improved calibration of SOIR/Venus Express spectra", Optics Express ([HAL record](https://hal.archives-ouvertes.fr/hal-00867226v1)).

**3. Retrieved SOIR gas profiles through VESPA.**
- BIRA runs an EPN-TAP service (`ivo://bira-iasb/soir/soir_q/epn_core`, endpoint `http://vespa-ae.oma.be/tap`, table `soir.epn_core`), also searchable through the [VESPA portal](https://vespa.obspm.fr).
- I queried it on 2026-12-15. It holds only gas profiles (CO2, H2O, HDO, CO, HCl, HF, SO2, OCS, NO, NO2, HCN, NH3, H2CO, O3 and others) in HDF5 and VOTable.
- It holds no aerosol extinction and no calibration products.

### Was an improved AOTF model (sinc-squared plus Gaussian side lobes) applied to SOIR?

- I found no publication applying a Liuzzi-type sinc-squared plus Gaussian model to SOIR. Liuzzi et al. 2019 developed that model for NOMAD ([Icarus, doi:10.1016/j.icarus.2018.09.021](https://doi.org/10.1016/j.icarus.2018.09.021)).
- The newest SOIR work is [EPSC2026-1019](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-1019.html) ("Towards Probabilistic Modelling of Venus Express/SOIR's AOTF", UNamur and BIRA-IASB).
  - It states that the multi-sinc-squared model reproduces the main lobe but leaves discrepancies "in the sidelobes and in regions with order overlap".
  - It notes that nearly 500 miniscans exist, but earlier calibrations used 42 and then about 300.
  - It proposes a Gaussian-process model that uses the analytical model as its prior mean. Results were described as preliminary.
- Conclusion: no improved side-lobe transfer function for SOIR is public yet. The archived table is the only public one.

### Upper-haze aerosol extinction across diffraction orders

Note: orders 128 to 132 are at about 2865 to 2955 cm-1 (about 3.39 to 3.49 micron), from FSR times order.

**[Wilquet et al. 2009, JGR 114, E00B42](https://www.issibern.ch/teams/venusso2/multimedia/pdf/Wilquet_SOIR_aerosols_JGR2008JE003186.pdf) ([doi:10.1029/2008JE003186](https://doi.org/10.1029/2008JE003186))**
- Uses four orders per occultation, for a few orbits (482 to 487):
  - Orbit 482: orders 111, 121, 137, 171.
  - Orbit 484: orders 125, 149, 172, 180.
  - Orbits 485 to 487: orders 121, 149, 171, 190.
- None of the orders is in the range 128 to 132. Orders 125 and 137 bracket it.
- Numbers it publishes:
  - The SOIR spectral dependence is "slight and not monotonic", so the Angstrom power law (their Eq. 1) is not applied to SOIR. Fitted Angstrom exponents are given for SPICAV UV and IR only.
  - Their Table 2 gives theoretical Angstrom exponents for 0.3 to 1.55 micron, not for 3 micron.
  - Example values: in orbit 486 at 78.5 km (inside a detached layer), extinction was about 4e-5 km-1 in order 171 (about 2.6 micron) and about 3e-4 km-1 in order 121 (about 3.7 micron).
  - Bimodal haze: modes of about 0.1 to 0.3 micron and 0.4 to 1.0 micron.

**[Wilquet et al. 2012, Icarus 217, 875](https://www.issibern.ch/teams/venusso2/multimedia/pdf/Wilquet_12.pdf) ([doi:10.1016/j.icarus.2011.11.002](https://doi.org/10.1016/j.icarus.2011.11.002))**
- Uses a single window at 2.96 to 3.02 micron (orders 148 to 150) and 424 profiles from 2006 to 2010.
- Numbers it publishes:
  - At 80 km, equatorial to mid-latitude extinction is 1.3e-3 to 5.5e-3 km-1. The exception is season 4, at 2.0e-4 km-1.
  - Polar extinction is at least 10 times lower.
  - The slant opacity reaches 1 at 73 plus or minus 2 km near the north pole and at 82 plus or minus 1 km at the equator and mid-latitudes.
  - Evening values are up to about 2 to 2.5 times morning values.
- It gives no value at 3.4 micron.

**Overall**
- No published SOIR multi-order extinction spectrum covers orders 128 to 132.
- No SOIR-derived Angstrom exponent near 3.0 or 3.4 micron is published.
- EPSC2013-171 notes that a bimodal fit improves the 2.3 to 2.5 micron region ([abstract](https://meetingorganizer.copernicus.org/EPSC2013/EPSC2013-171-1.pdf)).
- The public level 3 transmittances in the PSA would let anyone derive extinction in orders 128 to 132 for the occultations where those orders were scheduled. I did not check which orbits these are.

### Holder and request route

- **Holder:** BIRA-IASB (Royal Belgian Institute for Space Aeronomy), Planetary Aeronomy division (the SOIR/NOMAD team), Brussels.
- **Routes:**
  - The [BIRA-IASB institutional contact page](https://www.aeronomie.be/en/contact), asking for the SOIR team for:
    - the per-order AOTF fit parameters (sinc-squared coefficients versus RF);
    - the miniscan archive;
    - the per-occultation aerosol slant opacities.
  - The [ESA PSA contact page](https://www.cosmos.esa.int/web/psa/contact-us) for archive questions.

---

## Item 8. SPICAV UV (LATMOS): calibrated reflectance and SO2 maps

### What is public

- The [PSA SPICAV folder](https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/SPICAV/) holds only level 0 and level 1A data:
  - UV EDR raw volumes for cruise, nominal, EXT1 and EXT2.
  - `VEX-V-SPI-2-UVRDR-CLEANED` (nominal plus EXT1 to EXT4, posted 2014).
  - Newer raw EDR versions under [pds3_extra_datasets](https://archives.esac.esa.int/psa/ftp/pds3_extra_datasets/VENUS-EXPRESS/SPICAV/).
- The cleaned RDR [DATASET.CAT](https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/SPICAV/VEX-V-SPI-2-UVRDR-CLEANED-V1.0/CATALOG/DATASET.CAT) (LATMOS) describes data "corrected from the dark charge and the electronic noise" and cleaned of cosmic rays and saturation. These are counts, not radiance factor.
- The documentation cites a UV calibration technical note (`SPICAV_NT_UVCALIB_V1.PDF`), which is not in the DOCUMENT folder.
- There is no level 2 or 3 product (reflectance, SO2, cloud-top altitude) in the PSA.
- Searching the IVOA registry for SPICAV services found only the BIRA SOIR service. There is no SPICAV UV EPN-TAP service in VESPA.
- I found no Zenodo or GitHub deposit of SPICAV UV reflectances or SO2 maps. The Zenodo API was blocked from here, so I used web search instead.

### Papers and new work

- Earlier SPICAV UV nadir papers:
  - [Marcq et al. 2011, Icarus](https://www.issibern.ch/teams/venusso2/multimedia/pdf/Marcq_Icarus_11.pdf)
  - [Marcq et al. 2013 (Nature Geoscience) summary](https://sci.esa.int/web/venus-express/-/51189-marcq-e-et-al-2012)
  - [EPSC2017 reanalysis abstract](https://meetingorganizer.copernicus.org/EPSC2017/EPSC2017-165.pdf)
- [Marcq et al. 2020, Icarus 335, 113368](https://hal-insu.archives-ouvertes.fr/insu-02196097v1) covers the full 2006 to 2014 nadir dataset. HAL blocked automated access, so I could not read its data statement.
- [EPSC2026-549](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-549.html) (Salugova, Marcq, Bertaux at LATMOS, with LIRA at Observatoire de Paris; ANR RaD3-net):
  - It reanalyses the whole SPICAV UV dataset, including near-terminator spectra that were previously discarded, with htrdr-planets 3D Monte Carlo combined with DISORT.
  - It says nothing about releasing the products.

### Holder and request route

- **Holder:** LATMOS (IPSL, CNRS / UVSQ), Guyancourt, France: the SPICAV PI team and the Venus cloud-top SO2 group.
- **Routes:**
  - The [LATMOS contact page](https://latmos.ipsl.fr/fr/contact/), asking for the SPICAV UV team for the radiance-factor calibration and the Marcq et al. 2020 retrieval tables.
  - Also ask whether the RaD3-net reanalysis will be archived. A PDS4 delivery or a VESPA service would be the natural places.
  - The [ESA PSA contact page](https://www.cosmos.esa.int/web/psa/contact-us) to ask whether any SPICAV level 2 or 3 delivery is planned.

---

## Item 9. Venus Express VeRa (RIU, University of Cologne): open-loop recordings and H2SO4 vapour profiles

### What is in the PSA (checked volume by volume)

- The [PSA VRA folder](https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/VRA/) has 372 volumes, one per measurement day. Each is labelled `VEX-V-VRA-1-2-3-<phase>-<nnnn>-V1.0`, plus `VEX-X-...` for solar-conjunction volumes.
- Volumes by phase and year:

| Phase | Years (volumes) |
|---|---|
| NMP | 2006 (27), 2007 (39) |
| NMP solar conjunction (VEX-X) | 2006 (20) |
| EXT1 | 2007 (3), 2008 (71), 2009 (1) |
| EXT2 | 2009 (36), 2010 (21), 2011 (55), 2012 (78) |
| EXT3 | 2012 (21) |

- There are no volumes for 2013 or 2014.
- Data levels present:
  - 347 volumes hold `LEVEL1A`, `LEVEL1B` and `LEVEL02`, all under `CLOSED_LOOP` only.
  - Closed loop is ESA IFMS (AG1, AG2 for AGC signal level; DP1, DP2 for Doppler) or DSN.
  - There is no `LEVEL03` or level 4 directory anywhere. The PSA has no temperature, pressure, density, absorptivity or H2SO4 profiles.
- Open-loop data exists in only 25 volumes, all as level 1A DSN RSR:
  - 20 solar-conjunction volumes from 2006 (DOY 281 to 339).
  - 5 occultation volumes from 2007 (DOY 127, 145, 147, 151, 160).
- There are no IFMS open-loop recordings, and no open-loop data at all for 2008 to 2012. The AAREADME directory template lists IFMS and DSN open-loop folders at levels 1a, 1b and 2, but they are empty in practice (example: [volume for 2012/092](https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/VRA/VEX-V-VRA-1-2-3-EXT2-0584-V1.0/AAREADME.TXT)).
- ESA DOI landing pages exist per volume set, for example [doi:10.5270/esa-swzcnen](https://doi.org/10.5270/esa-swzcnen).
- NASA PDS has no VeRa holdings that I could find: the [PDS PPI Venus Express page](https://pds-ppi.igpp.ucla.edu/mission/Venus_Express) lists ASPERA and MAG, and the PDS Atmospheres Node has no VeRa holdings.

### Papers and supplements

- Oschlisniok et al. 2012, Icarus used closed-loop data around 50 km.
- [Oschlisniok et al. 2021, Icarus 362, 114405](https://kups.ub.uni-koeln.de/58128/) ([doi:10.1016/j.icarus.2021.114405](https://doi.org/10.1016/j.icarus.2021.114405)) used more than 800 X-band absorption profiles from 2006 to 2014. No data deposit is visible on the repository record, and I found no supplement holding the profiles.
- [Oschlisniok 2020 PhD thesis, Universitaet zu Koeln (KUPS, open PDF)](https://kups.ub.uni-koeln.de/20750/1/Dissertation_Oschlisniok.pdf):
  - It states that the work relies on VeRa open-loop recordings from ESA and NASA stations, because closed loop loses lock below about 50 km.
  - Chapter 6 compares closed loop with open loop.
  - Appendix E shows the 2006 X- and S-band H2SO4(g) profiles.
  - No tabulated profile archive is attached.
- Related abstracts: [EPSC2020-139](https://meetingorganizer.copernicus.org/EPSC2020/EPSC2020-139.html) and [EPSC2021-196](https://meetingorganizer.copernicus.org/EPSC2021/EPSC2021-196.html).

### Holder and request route

- **Holder:** Rheinisches Institut fuer Umweltforschung (RIU) an der Universitaet zu Koeln, Abteilung Planetenforschung (the VeRa PI team). It holds:
  - the IFMS and DSN open-loop recordings for 2008 to 2014;
  - all 2013 to 2014 data;
  - the level 3 profiles (T, p, n, absorptivity, H2SO4(g)).
- **Routes:**
  - The University of Cologne RIU Planetary Research department, through its institutional web contact. The riu.uni-koeln.de site returned a certificate error from here, so check it in a browser.
  - The [ESA PSA contact page](https://www.cosmos.esa.int/web/psa/contact-us), asking whether a VeRa level 3 or open-loop delivery is pending.
  - NASA DSN open-loop RSR files for 2008 to 2014 may also exist at JPL. That is unverified; ask through PDS.

---

## Item 10. Pioneer Venus Large Probe Neutral Mass Spectrometer (LNMS)

**Correction:** the Mogul et al. 2021 PH3 and H2S reanalysis was published in Geophysical Research Letters, not Nature Astronomy:
- Mogul, Limaye, Way and Cordova, "Venus' Mass Spectra Show Signs of Disequilibria in the Middle Clouds", GRL 48, e2020GL091327 ([PMC record](https://pmc.ncbi.nlm.nih.gov/articles/PMC8244101); [arXiv:2009.12758](https://arxiv.org/abs/2009.12758)).

### What is public

**Point-by-point raw counts**
- NSSDCA [PSPA-00649](https://nssdc.gsfc.nasa.gov/nmc/dataset/display.action?id=PSPA-00649) holds scans of the 29-page hard-copy table.
  - It covers 51 scans and 232 mass positions, from 64.2 km to 0.2 km.
  - The NSSDCA note says counts "can be taken relative to the rate measured for CO2 (43.99 amu) to give the approximate mixing ratio".
- In 2025 PDS Atmospheres released an OCR'd PDS4 bundle: [pv_lnms_gas_samples](https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/) (`data/gas_samples.csv`, 245 columns, merged with LAS p, T and rho).
  - Landing page: [LNMS page](https://atmos.nmsu.edu/data_and_services/atmospheres_data/PIONEER_Venus/lnms.html).
  - Citation: Belkhodja et al. 2025, [doi:10.17189/n23p-9r21](https://doi.org/10.17189/n23p-9r21).
- The CSV has separate columns for 33.966, 33.992 and 34.005 amu (and 32.985 for S). This gives a public altitude profile of the 34 amu counts, which are H2S+ and/or PH3+. Example values at 33.992 amu:

| Altitude (km) | Counts at 33.992 amu |
|---|---|
| 51.3 | 19 |
| 50.3 | 6 |
| 21.6 | 96 |
| 10.2 | 656 |
| 0.9 | 2048 |

**H2S results in the papers**
- Mogul et al. 2021 gives the H2S and PH3 split only at selected altitudes, in the text and Table S1:
  - 51.3 km: about 18% H2S+ (about 4 counts) and about 82% PH3+.
  - 50.3 km: about 50%.
  - 55.4 km: about 28% (about 2 counts).
  - 58.3 to 61.9 km: about 4 to 2 counts.
- Its data statement says all data came from published reports and the NSSDC archive. No H2S profile table is deposited.

**Count-to-mixing-ratio conversion**
- [Mogul et al. 2023, Icarus 392, 115374](https://www.cpp.edu/faculty/rmogul/mogul.icarus.2023-copy.pdf) ([preprint](https://arxiv.org/abs/2211.12557)) gives the CO2 profile and an analytical model of the instrument.
- [Mogul, Avice, Limaye and Way 2023, MethodsX 11, 102305](https://rcastoragev2.blob.core.windows.net/3cc25ffb8652752f05b72a790ec02129/main.PMC10415784.pdf) publishes the method:
  - sensitivity factors (p_i);
  - bulk correction factors (k_ai, internal and external scales);
  - the original LNMS noble-gas conversion factors (k'_i), recovered from the 1980 and 1981 papers.
- Its data statement reads "data is already shared by NASA". No H2S-specific factor table or code repository is given.
- [EPSC-DPS2025-1089](https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-1089.html) (aerosol composition) cites LNMS project reports held in the NASA Ames Research Center History Archives (Collection AFS8100.15A).

**Original 1980 values:** Hoffman et al. 1980 derived H2S (about 3 ppm below 20 km) against 36Ar ([JGR 85, 7882](https://doi.org/10.1029/JA085iA13p07882)).

### What does not exist publicly

- A tabulated H2S mixing-ratio profile versus altitude.
- A per-species count-to-ppm factor table for H2S as a file.
- Fit code on GitHub or Zenodo. None was found.

### Flight spare and laboratory runs

- MethodsX 2023 states that, according to J.H. Hoffman's laboratory notebooks at the University of Texas at Dallas, the original 36Ar and CO2 calibration data "were obtained on Earth using the LNMS flight spare".
- So a flight spare existed. It was a UT Dallas instrument (Hoffman and Hodges), not a Goddard one. Goddard built the Pioneer Venus Orbiter neutral mass spectrometer, a different instrument.
- I found no statement on where the spare is now, and no report of new laboratory runs on it.
- Mogul et al. 2023 (Icarus) notes that the engineering, pre-flight test and diagnostic records are restricted documents in the Pioneer Venus archive at NASA Ames.

### Holder and request route

- **NSSDCA** (NASA Goddard), through its Coordinated Request and User Support Office ([about CRUSO](https://nssdc.gsfc.nasa.gov/about/about_cruso.html), [obtaining data](https://nssdc.gsfc.nasa.gov/nssdc/obtaining_data.html)), for:
  - the PSPA-00037 microfilm original;
  - the data notes and cover letter linked from PSPA-00649.
- **PDS Atmospheres Node** ([contact page](https://pds-atmospheres.nmsu.edu/contact_us/contact_us.htm)), for the OCR bundle.
- **NASA Ames Research Center History Office archives** (Collection AFS8100.15A), for the restricted Pioneer Venus engineering records.
- **University of Texas at Dallas** (special collections or the Physics department), about the Hoffman notebooks and the flight spare.
- **The reanalysis team** (Cal Poly Pomona, Blue Marble Space Institute of Science, University of Wisconsin SSEC, NASA GISS), through institutional channels, for the H2S and PH3 fit tables.
