# Existing and repurposed telescopes for plumes, thin atmospheres and surfaces of the Jupiter and Saturn moons (status as of early 2027)

Scope note: research done with about 25 web searches and fetches. Numbers come from the linked papers and abstracts. Where a claim is my own reasoning or a speculative repurposing idea, it is in "Inferences" and marked **[SPECULATIVE]**. Items I could not source are in "Gaps".

## 1. Radio and (sub)millimetre: ALMA, Herschel, other arrays, and calibrator data

### Takeaway
ALMA is the most productive current facility for these moons. It has detected SO2, NaCl and KCl at Io, mapped thermal emission on Ganymede, Callisto and Europa, and put strict upper limits on organics in Europa plumes. Several groups have turned ALMA's routine **flux-calibrator scans of Titan and Callisto** into science papers. This shows that ALMA's calibrator archive is a large, proven, under-used data source. Herschel HIFI (2009–2013, now archive-only) gives the only direct submillimetre detection of the Enceladus water torus.

### Cited Findings
**ALMA, Io**
- Redwing, de Pater et al. (2022) compiled ALMA observations of NaCl and KCl in Io's atmosphere taken 2012–2018. The gases are spatially confined, with temperatures of about 500–1000 K, which points to a volcanic source. The NaCl:KCl ratio was about 5–6 in June 2015 and about 3.5–10 in June 2016. This implies a magma temperature near 1300 K. SO2 was detected on every date that NaCl and KCl were detected. — [Redwing et al. 2022, arXiv:2209.12974](https://arxiv.org/abs/2209.12974)
- A 2024 ALMA study of Io wind fields found that SO2 and NaCl wind speeds often differ in direction and magnitude, so the two species may be driven by different processes. — [Io's SO2 and NaCl Wind Fields From ALMA, arXiv:2412.07002](https://arxiv.org/html/2412.07002v1)

**ALMA, Europa plume search (the key organic limits)**
- Cordiner et al. (2024) observed Europa with ALMA Band 7 (~0.9 mm, near 353 GHz) on four dates in May–June 2021 (project 2018.1.01114.S), about 40 min on source per line. Lines: HCN J=4–3 at 354.505 GHz, H2CO 5(1,5)–4(1,4) at 351.769 GHz, SO2 5(3,3)–4(2,2) at 351.257 GHz, CH3OH 4(0)–3(−1) E at 350.688 GHz. Spectral resolution was 122 kHz (61 kHz for CH3OH). Beam was 0.11–0.24 arcsec on a disk of 0.8–0.9 arcsec. 1σ noise was 1.8–5.0 K. — [Cordiner et al. 2024, arXiv:2404.05525](https://arxiv.org/html/2404.05525v1)
- The 3σ production-rate upper limits were: HCN < 3.8×10^24 s^-1, H2CO < 1.6×10^25 s^-1, SO2 < 9.0×10^25 s^-1, CH3OH < 8.6×10^26 s^-1. If the total gas production is 10^29 s^-1, these give H2CO < 0.016% and HCN < 0.004%. The H2CO limit is more than 10 times lower than the Cassini INMS Enceladus plume value (~0.02%). The calibrated data are public on Zenodo (doi:10.5281/zenodo.10912574). — [Cordiner et al. 2024](https://arxiv.org/html/2404.05525v1)
- The methanol limit (< 0.86%) was too weak to detect CH3OH at the Enceladus plume abundance of 0.02%. — [Universe Today summary](https://www.universetoday.com/166571/if-europa-has-geysers-theyre-very-faint/)
- The paper found "no evidence for gas phase molecular absorption or emission" despite near-complete coverage of the leading and trailing hemispheres. It summarizes the earlier HST plume claims as roughly 4–5σ intermittent activity near the south pole, with 1–2×10^32 water molecules in total. — [astrobiology.com summary of arXiv:2404.05525](https://astrobiology.com/2024/04/09/alma-spectroscopy-of-europa-a-search-for-active-plumes/)

**ALMA, thermal surface mapping of Ganymede and Callisto**
- de Kleer et al. (2021) mapped Ganymede with ALMA in 2016–2019 at 97.5, 233 and 343.5 GHz (3, 1.3, 0.87 mm), at 300–900 km spatial resolution. The data probe the top ~0.5 m of the surface. Emissivity was 0.75–0.78 and porosity was 10–40%. — [de Kleer et al. 2021, arXiv:2101.04211](https://arxiv.org/pdf/2101.04211)
- The same paper reports that pipeline calibrator flux values can be off by more than 10%, in a non-systematic way. A 2019 abstract reports corrections of up to 15% to the default pipeline flux calibration. — [de Kleer et al. 2021](https://ar5iv.labs.arxiv.org/html/2101.04211); [EPSC-DPS 2019 abstract](https://meetingorganizer.copernicus.org/EPSC-DPS2019/EPSC-DPS2019-917-1.pdf)
- Camarca et al. (2023) made a resolved 343 GHz thermal image of Callisto's leading hemisphere. The Valhalla basin is about 3 K colder than the model. — [Camarca et al. 2023, arXiv:2308.13621](https://arxiv.org/pdf/2308.13621)
- Camarca et al. (2025) made the first global ALMA thermal maps of Callisto at 3, 1.3 and 0.87 mm. Callisto's mm emissivity is 0.85–0.97, compared with 0.75–0.85 for Europa and Ganymede. One thermal inertia value cannot fit the data. — [Camarca et al. 2025, arXiv:2507.12671](https://arxiv.org/html/2507.12671v1)

**Calibrator-scan science (the "free data" opportunity)**
- Thelen et al. (2018) got Titan temperature profiles from CO lines in **short ALMA flux-calibration scans from 2012–2015**, both disk-averaged and at three latitudes. The retrieved profiles are public on Mendeley Data. — [Thelen et al. 2018, arXiv:1809.10891](https://ar5iv.labs.arxiv.org/html/1809.10891); [Mendeley dataset](https://data.mendeley.com/datasets/xk3nkvz28b/1)
- Thelen et al. (2019) made the first submillimetre detection of CH3D on Titan from a May 2015 ALMA flux-calibration scan (project 2013.1.00227.S). They re-ran the ALMA calibration scripts but stopped them from flagging Titan's spectral lines (CO, HC3N), and used an updated Titan flux model. — [Thelen et al. 2019, arXiv:1905.00576](https://ar5iv.arxiv.org/html/1905.00576)
- The same calibrator method was used for CH3CN and its 14N/15N ratio, and for mesospheric HCN and temperature changes over 2012–2017. — [Iino et al., arXiv:2001.01484](https://arxiv.org/pdf/2001.01484); [arXiv:2402.01957](https://arxiv.org/pdf/2402.01957)
- Meyer, Camarca, de Kleer and Thelen, "Revealing Callisto's Near-subsurface Thermophysical Properties with ALMA Calibration Data", used Callisto calibrator scans. It reports a disk-averaged brightness temperature of 133 ± 15 K, fits a two-part thermal inertia mixture, and states that ALMA flux-calibrator data are valuable for extending frequency coverage. (I could read only the abstract listing; full text was blocked.) — [Princeton listing](https://collaborate.princeton.edu/en/publications/revealing-callistos-near-subsurface-thermophysical-properties-wit/), as summarized in search results

**Herschel HIFI (archive only; mission ended 2013)**
- Hartogh et al. (2011) detected the Enceladus water torus with HIFI in four water lines (557, 987, 1113 and 1670 GHz). It appeared as unexpected absorption in Saturn disk spectra from 2009. The line-of-sight H2O column was about 4×10^13 cm^-2 near the equatorial plane, the vertical scale height about 50,000 km, and the 1113 GHz excitation temperature 16 K. — [Hartogh et al. 2011, A&A 532, L2](https://www.aanda.org/articles/aa/abs/2011/08/aa17377-11/aa17377-11.html)
- An EGU 2011 abstract from the same work estimates Enceladus's water ejection at about 0.75×10^28 molecules s^-1. — [EGU2011-6235](https://meetingorganizer.copernicus.org/EGU2011/EGU2011-6235.pdf)
- ESA described this as the first Solar System case of a moon directly changing its host planet's atmosphere. — [ESA press release](https://sci.esa.int/web/herschel/-/48988-herschel-confirms-enceladus-as-water-supply-for-saturn)

**Low-frequency radio (Jupiter-moon interaction)**
- LOFAR international stations (IE613, FR606, DE604) observed Io-induced decametric emission in June 2021, using prediction tools (ExPRES simulations, probability maps). — [arXiv:2111.09599](https://arxiv.org/pdf/2111.09599)
- The first clear Europa- and Ganymede-controlled decametric emissions were found in **archival** Voyager/PRA (1979) and Cassini/RPWS (2000–2003) data by comparison with ExPRES simulations (Louis et al. 2017, JGR). — [HAL hal-01599667](https://hal.sorbonne-universite.fr/hal-01599667/document)
- Nançay Decameter Array and NenuFAR observed Europa- and Ganymede-Jupiter events. Emission angles and electron energies are similar to Io-Jupiter events. A NenuFAR periodicity search found no significant power at the Europa or Ganymede beat periods. — [Tara/TCD record](https://www.tara.tcd.ie/items/373c1620-1cd4-43f0-9709-df901a3b1de8); [arXiv:2503.18733](https://arxiv.org/pdf/2503.18733)

### Inferences
- ALMA has used Titan and Callisto as flux calibrators, and Meyer et al. already show that Callisto scans give usable science. Ganymede is in the same position. The inference: short calibrator scans of **Ganymede and Callisto** from 2012 onward are in the ALMA archive across Bands 3–7 and many dates. They could give (a) a multi-epoch thermal light curve, and (b) a search for weak atmospheric lines (for example H2O 183 GHz is not in ALMA bands, but SO2, CO, H2CO or HCN lines could fall in calibrator spectral windows by chance). **[SPECULATIVE, needs an archive query for how many scans have line-free versus line-covering windows]**
- The calibrator-scan method is a good target for AI or automated pipelines. The hard step is already documented (turn off line flagging, re-image, apply a corrected flux model). So a batch pipeline over all Titan/Callisto/Ganymede calibrator scans is mostly engineering. **[SPECULATIVE]**
- Europa is **not** normally a flux calibrator, so the Europa plume question depends on dedicated programs such as Cordiner et al. The Zenodo release makes that one dataset ready for reanalysis (for example, stacking, matched-filter or ML searches for short transient lines).
- Herschel HIFI Saturn spectra are archival only. Reanalysis of the full HIFI Saturn/Enceladus-torus set for time variation in the torus is possible in principle. **[SPECULATIVE]**

### Gaps
- I did not find a count of Ganymede or Callisto calibrator scans in the ALMA archive, or which bands and spectral windows they used.
- I did not verify NOEMA/IRAM 30m, SMA, JCMT, APEX, Odin, GBT, FAST, Parkes or MeerKAT programs on these moons in this pass. Odin and IRAM have known Titan and Saturn water work, but I have no sourced numbers here.
- I did not find a sourced VLA centimetre thermal map of Europa or Ganymede. The de Kleer 2021 paper notes only that Europa and Ganymede are "particularly cold" at cm wavelengths ([arXiv:2101.04211](https://ar5iv.labs.arxiv.org/html/2101.04211)). Juno MWR (600 MHz to 22 GHz) observed Ganymede in June 2021 ([AGU 2021 abstract](https://ui.adsabs.harvard.edu/abs/2021AGUFM.P25H2242B)), but that is a spacecraft, not a telescope.
- Thelen's own 2024 Europa ALMA brightness-temperature paper is cited by Cordiner et al. but I did not read it.

## 2. SETI and technosignature observations (Breakthrough Listen and similar)

### Takeaway
I found **no** Breakthrough Listen or other SETI program that targeted Europa, Enceladus or the other icy moons. Breakthrough Listen's GBT archive is large and public but aimed at stars and galaxies.

### Cited Findings
- The Breakthrough Listen GBT archive, as of July 2023, was searched as a whole. Fewer than 1% of stars host transmitters brighter than ~0.3 Arecibo-radar equivalents in the band covered. — [arXiv:2412.05786](https://arxiv.org/pdf/2412.05786)
- Other Breakthrough Listen GBT work covers 97 nearby galaxies and Kepler transit-timed observations, not Solar System moons. — [arXiv:2312.03943](https://arxiv.org/pdf/2312.03943); [arXiv:2212.05137](https://www.arxiv.org/pdf/2212.05137)
- A technosignature workshop report lists Titan and Enceladus only as future mission-relevant targets, not as observed targets. — from search result summary of [Breakthrough Listen overview literature](https://arxiv.org/pdf/1907.05519) (weak source, treat as context only)

### Inferences
- The GBT, FAST and Parkes are very sensitive to narrowband radio lines. But the science lines at these moons (for example OH at 1.6 GHz, or H2O at 22 GHz masers) are not expected to be strong from thin icy-moon atmospheres. So repurposing SETI data for plume science is **[SPECULATIVE, low value]**. The useful reuse would be if any SETI pointing happened to include Jupiter or Saturn in the beam.

### Gaps
- I did not find any record of GBT technosignature observations of Europa or Enceladus. If such observations exist, they are not in the papers surfaced here.

## 3. Stellar and radio occultations

### Takeaway
Ground-based stellar occultations now measure Titan's winds and the Galilean moons' shapes. The first recorded occultation by Europa happened in 2017. I found no ground-based stellar occultation of the Enceladus plume: Enceladus plume occultations came only from Cassini UVIS.

### Cited Findings
- The first observed stellar occultation by Europa was on 31 March 2017. Chords gave an equivalent radius of 1561.2 ± 3.6 km, oblateness 0.0010 ± 0.0028, and position to 0.8 mas. No atmosphere limits were reported. The authors asked professionals and amateurs to observe predicted Galilean-moon events from 2019 to 2021, when Jupiter crossed the Galactic plane. — [Morgado et al., arXiv:1905.12520](https://arxiv.org/abs/1905.12520)
- A Keck/NIRC2 adaptive-optics stellar occultation by Titan on 5 September 2022 measured middle-atmosphere zonal winds, compared with simultaneous ALMA and GCM results. Stronger winds appeared in the southern hemisphere in late northern summer. — [arXiv:2509.16937](https://arxiv.org/html/2509.16937v1)
- NOIRLab noted that another Titan occultation on 30 November 2022 crossed Chile (VLT, ALMA, SOAR, Gemini South). — [NOIRLab blog](https://noirlab.edu/public/blog/forecast-for-titan)
- The Lucky Star project (Paris Observatory) lists Titan occultations, for example 9 July 2022. — [Lucky Star event page](https://lesia.obspm.fr/lucky-star/occ.php?p=105946)
- Cassini observed stellar and solar occultations through the Enceladus plume. — [NASA](https://science.nasa.gov/?p=65031)

### Inferences
- A ground-based stellar occultation **through** the Enceladus plume would need a star behind the plume, which reaches ~10,000 km (about 1.6 arcsec at ~8.5 au, my calculation from the JWST plume extent below). A plume column of ~10^16 cm^-2 H2O would absorb in the FUV, which does not reach the ground. So only UV space telescopes (HST STIS/COS) could do a UVIS-style plume occultation, and the event odds are low. **[SPECULATIVE]**
- Europa occultations by amateur networks give shape and position, not atmosphere: Europa's atmosphere (~10^15 cm^-2 O2) is far too thin to bend starlight. **[inference, not sourced]**

### Gaps
- I found no published HST or JWST occultation of a star by any icy-moon plume.

## 4. Optical and UV: Hubble, Hisaki, Keck, JWST, and sodium monitoring

### Takeaway
Hubble's plume claims at Europa (Roth 2014; Sparks 2016, 2017) remain unconfirmed. Keck saw water on only 1 of 17 dates. JWST mapped the Enceladus plume and torus directly in 2022 and its data are public. Long-running small-telescope sodium monitoring of Io (IoIO, 35 cm) has produced peer-reviewed volcanic-event detections, and amateurs with 25 cm telescopes can image Io's sodium cloud.

### Cited Findings
**Hubble (MAST archive)**
- Roth et al. (2014) reported off-limb FUV H and O emission at Europa's southern high latitudes, read as water plumes. — [summarized in Sparks et al. 2016](https://ntrs.nasa.gov/api/citations/20230001216/downloads/Sparks_2016_ApJ_829_121.pdf)
- Sparks et al. (2016) used HST STIS in time-tag mode for 10 Europa transits across Jupiter, with a filter that removes geocoronal Lyman-alpha. 3 of 10 showed possible plumes; 2 were statistically significant at latitudes near Roth's. — [HST release PDF](https://assets.science.nasa.gov/content/dam/science/missions/hubble/releases/2016/09/STScI-01EVSR3B5326AJHCPHKECXS2ES.pdf); [OSTI record](https://www.osti.gov/biblio/22667716-probing-evidence-plumes-europa-hst-stis)
- Sparks et al. (2017) saw a second event at the same place as a 2016 candidate. — [arXiv:1704.04283](https://web3.arxiv.org/pdf/1704.04283)
- Roth's team observed within a week of one Sparks detection and saw no plume. Sparks said the data were "at the limit" of what Hubble can do. — [NASA news](https://www.nasa.gov/news-release/nasas-hubble-spots-possible-water-plumes-erupting-on-jupiters-moon-europa); [NASA APPEL](https://appel.nasa.gov/2016/10/06/new-evidence-spurs-hope-in-search-for-habitability/)

**Keck and Subaru (near-IR)**
- Paganini et al. (2020, Nature Astronomy) searched Europa with Keck NIRSPEC on 17 dates (Feb 2016 to May 2017). Only 26 April 2016 gave a detection: 2,095 ± 658 t of water over the leading hemisphere (~3.1σ). Other dates gave ~10^19 H2O m^-2 upper limits, with 3σ limits of 1.9×10^18 CH3OH m^-2 and 3.0×10^17 C2H6 m^-2. — [Paganini et al. 2020](https://www.nature.com/articles/s41550-019-0933-6.pdf); [NASA NTRS](https://ntrs.nasa.gov/api/citations/20200000711/downloads/20200000711.pdf)
- A Subaru/IRCS paper quotes a JWST leading-hemisphere Europa water 3σ upper limit of 2.71×10^18 m^-2 on one date. — [arXiv:2409.19053](https://arxiv.org/html/2409.19053v1)

**JWST (MAST archive)**
- Villanueva et al. (2023, Nature Astronomy) used NIRSpec IFU (GTO program 1250) to detect H2O fluorescence from a plume up to ~10,000 km (~40 Enceladus radii) at ~25 K. Outgassing was ~300 kg/s, like Cassini 15 years earlier. ~30% of the water stays in the torus and ~70% escapes. The torus column was ~4.5×10^17 m^-2, consistent with Herschel. CO2, CO, CH4, C2H6 and CH3OH were searched for and not detected. Data are public in the STScI archive. — [arXiv:2305.18678](https://arxiv.org/abs/2305.18678); [Nature Astronomy](https://www.nature.com/articles/s41550-023-02009-6); [NASA feature](https://www.nasa.gov/solar-system/webb-maps-surprisingly-large-plume-jetting-from-saturns-moon-enceladus)

**Hisaki / EXCEED (JAXA EUV satellite, 2013–2023)**
- Hisaki mapped atomic oxygen 130.4 nm emission around Io's orbit in 2014–2015. Peak O density was ~80 cm^-3 and O-ion source rate ~410 kg/s. — [Koga et al. 2018 record](https://eld.bl.uk/catalog/100085701164_0x000001)
- A 35-day quiet-period baseline of ~12 Rayleighs was reported. — [JpGU 2018 abstract](https://pub-files.atlas.jp/fs/public/jpgu2018/ver_3/abstract/ja/E_PPS01-P13.pdf)
- Hisaki data are held in JAXA DARTS (hisaki.darts.isas.jaxa.jp, not verified directly). — [Koga thesis](https://core.ac.uk/download/328101047.pdf)

**Sodium and potassium monitoring (small telescopes)**
- Io's sodium emission has been imaged with ground coronagraphs as small as 10 cm aperture (Mendillo and others). — [Morgenthaler et al. 2019, arXiv:1901.08996](https://ar5iv.labs.arxiv.org/html/1901.08996)
- The IoIO instrument (Planetary Science Institute) is a 35 cm telescope with a custom coronagraph, designed by Jeffrey Baumgardner (Boston University), now at San Pedro Observatory, Arizona. IoIO sodium brightening was used to infer a large volcanic event on Io that surface thermal monitoring did not show. — [arXiv:1901.08996](https://ar5iv.labs.arxiv.org/html/1901.08996); [phys.org](https://phys.org/news/2019-01-sodium-reveals-volcanic-jupiter-moon.amp)
- IoIO monitored the Jovian sodium nebula and Io torus S+ from 2017 to 2023. — [arXiv:2403.03131](https://ar5iv.labs.arxiv.org/html/2403.03131)
- Mendillo's earlier wide-field sodium nebula imaging ran about once a year from 1990 to 1998. — [arXiv:1901.08996](https://ar5iv.labs.arxiv.org/html/1901.08996)
- UK amateur Chris Hooker made the first amateur images of Io's sodium cloud with a 254 mm reflector and a narrowband sodium filter. The BAA says this opens possible amateur monitoring. — [British Astronomical Association](https://britastro.org/section_news_item/imaging-the-sodium-cloud-of-io)

### Inferences
- Europa plume evidence is a set of marginal (~3–5σ) detections and many non-detections across HST, Keck, ALMA and JWST. This is a good case for a joint archival reanalysis: put HST STIS transit images, Keck NIRSPEC spectra, ALMA cubes (Zenodo) and JWST NIRSpec data on one timeline with a single detection statistic. **[SPECULATIVE, but all data are public]**
- Amateur sodium imaging (10–35 cm) plus ML denoising could give a nightly Io volcanic-activity index, a cheap complement to Juno-era work. **[SPECULATIVE]**
- Europa and Enceladus also have faint Na/K, but much weaker than Io. I found no sourced evidence that small telescopes can detect them. **[SPECULATIVE, likely not feasible]**

### Gaps
- Roth et al. 2014 numeric limits were not retrieved.
- I did not check HST COS archival programs or Ganymede aurora HST data (Saur 2015 ocean result) in this pass.
- Hisaki Europa-specific data: none found.

## 5. Solar and non-astronomy space instruments (SOHO, STEREO, TESS, Kepler/K2, Gaia, NEOWISE)

### Takeaway
SOHO LASCO and STEREO COR1 have imaged Jupiter with its Galilean moons near solar conjunction, but I found no quantitative science from these images. I found no Kepler/K2 or TESS light curves of Jupiter's or Saturn's moons. K2 did measure Uranus's irregular moons, a precedent.

### Cited Findings
- STEREO-B COR1 imaged Jupiter and its four large moons over 30 h in March 2009, a few degrees from the Sun. — [SOHO pick of the week / STEREO](https://soho.nascom.nasa.gov/pickoftheweek/old/27mar2009/)
- SOHO LASCO C2 imaged Ganymede and Callisto near Jupiter in 2005 and 2011. Jupiter saturates and blooms the detector. — [SOHO](https://soho.nascom.nasa.gov/pickoftheweek/old/28oct2005/); [Planetary Society, Lakdawalla 2011](https://www.planetary.org/articles/2990)
- LASCO C2 covers 1.5–6 solar radii at 12 arcsec per pixel; C3 reaches 30 solar radii. A new photometric calibration of C2 and C3 over SOHO's lifetime exists (used for Phaethon sodium). — [arXiv:2303.17625](https://arxiv.org/pdf/2303.17625)
- K2 long-cadence data detected light variation of Uranus's irregular moon Ferdinand, but not fainter ones. — [arXiv:1706.06837](https://arxiv.org/pdf/1706.06837)
- Galilean moon rotational light curves exist from Cassini imaging, not from Kepler or TESS. — [arXiv:2009.05467](https://arxiv.org/pdf/2009.05467)

### Inferences
- LASCO and COR1 have 12 arcsec pixels, so the moons are point sources blended with a saturated Jupiter. Plume or atmosphere science is **not feasible**. The only use is broadband photometry at high phase angles, which ground telescopes can't reach. **[SPECULATIVE, low value]**
- The LASCO Phaethon sodium result shows LASCO filters can see sodium emission. A search for Jupiter's sodium nebula (which extends to hundreds of Jupiter radii) in LASCO C3 near conjunctions is a **[SPECULATIVE]** idea. I found no evidence it has been tried.
- TESS avoids the ecliptic in most sectors, and Jupiter would saturate its detectors. **[inference]**

### Gaps
- No sourced Gaia, NEOWISE or WISE science on Galilean or Saturnian moon atmospheres was found.

## 6. Radar: archival Arecibo/Goldstone and capability after Arecibo

### Takeaway
Arecibo (13 cm) and Goldstone (3.5 cm) radar data on Europa, Ganymede and Callisto from 1977–2000 give the odd high radar albedos of icy surfaces. Since Arecibo collapsed in 2020, Goldstone is the only active US planetary radar. The Green Bank ngRADAR project plans a 500 kW, 13.7 GHz transmitter, but I found no confirmed Jupiter-moon results.

### Cited Findings
- Ostro et al. (1992, JGR) reported 1987–1991 Arecibo 13 cm and Goldstone 3.5 cm radar of the icy Galilean moons. Mean radar albedos: Europa 2.60, Ganymede 1.39, Callisto 0.69. Callisto lagged its ephemeris by 200 ± 50 km. — [Ostro et al. 1992](https://www.ee.iitm.ac.in/uday/2014a-EEL760/Ostro1992.pdf)
- Earlier Arecibo 12.6 cm observations (1977, 1979) found circular polarization ratios above 1. — [NASA NTRS](https://ntrs.nasa.gov/citations/19810048215)
- Arecibo and Goldstone observed the moons again in 1999 and 2000. — [NASA NTRS](https://ntrs.nasa.gov/citations/20010044622)
- Whether echoes have a quasi-specular part is disputed between studies. — [NTRS thesis record](https://ntrs.nasa.gov/api/citations/19940006889/downloads/19940006889.pdf)
- After Arecibo's collapse, Goldstone is the only other active planetary radar. ngRADAR would use the 100 m GBT to transmit (500 kW at 13.7 GHz) with VLBA antennas receiving. — [Scientific American](https://www.scientificamerican.com/article/new-space-radar-will-hunt-planet-threatening-asteroids/); [AAS 241 talk, Taylor](https://aas.org/sites/default/files/2023-01/AAS241_Tue1_PatrickTaylor.pdf)
- From 2000 to 2020 Arecibo's planetary radar was about 10 times more sensitive than Goldstone 70 m. — [arXiv:2604.00332](https://arxiv.org/pdf/2604.00332)
- A 2021 poster listed Jovian moon observation goals for ngRADAR by 2026 as a planning target; I found no report that this happened. A 2025 Keck Institute study on next-generation planetary radar exists. — [Universe Today](https://www.universetoday.com/articles/part-2-the-history-and-future-of-planetary-radar); [KISS final report 2025](https://www.kiss.caltech.edu/final_reports/NextGeneration-PlanetaryRadar-final%202025-09-19.pdf)

### Inferences
- Radar probes the surface and near subsurface, not plumes or atmospheres. Its use here is surface context (for example, ice purity and porosity near claimed plume sources). **[inference]**
- Digitized Arecibo/Goldstone Galilean echo spectra would be a small dataset. Reanalysis with modern scattering models is possible if raw spectra were archived. **[SPECULATIVE; archive location not found]**

### Gaps
- I found no public archive location for the raw Arecibo/Goldstone Galilean radar data.
- I did not source Titan Earth-based radar results in this pass.

## 7. Feasibility limits: angular size, Jupiter glare, sensitivity

### Takeaway
Europa (~0.8–0.9 arcsec) is resolved by ALMA and HST. Enceladus (~0.07–0.08 arcsec disk) is not resolved by most facilities, but its plume and torus are large (10^4 km plume, torus spanning Saturn's system) and detectable. The biggest sensitivity gains come from long integrations with JWST and ALMA, and from stacking many archival epochs.

### Cited Findings
- Europa was 0.8–0.9 arcsec across at 4.6–5.2 au; ALMA Band 7 beams were 0.11–0.24 arcsec, so 4–8 beams across the disk. — [Cordiner et al. 2024](https://arxiv.org/html/2404.05525v1)
- The Enceladus plume seen by JWST extends ~10,000 km (~40 Enceladus radii), more than 20 times the moon's diameter. — [arXiv:2305.18678](https://arxiv.org/abs/2305.18678); [NASA](https://www.nasa.gov/solar-system/webb-maps-surprisingly-large-plume-jetting-from-saturns-moon-enceladus)
- Herschel detected the torus in absorption against Saturn, with no need to resolve Enceladus. — [Hartogh et al. 2011](https://www.aanda.org/articles/aa/abs/2011/08/aa17377-11/aa17377-11.html)
- Ganymede ALMA maps reached 300–900 km resolution. — [de Kleer et al. 2021](https://arxiv.org/pdf/2101.04211)

### Inferences
- My calculation: Enceladus (504 km) at 8.5–10.5 au is 0.066–0.082 arcsec. The JWST plume (10,000 km) at ~8.5 au is ~1.6 arcsec. So the plume is a better target than the disk. **[calculation]**
- Europa plume claims are ~10^32 molecules total. ALMA limits are set per molecule with an assumed 10^29 s^-1 total rate. A joint reanalysis across instruments should use one plume model so the limits can be compared directly. **[SPECULATIVE]**
- Best gains: (1) stack all archival ALMA calibrator scans of Titan/Callisto/Ganymede; (2) multi-epoch stacking of JWST NIRSpec Enceladus/Europa data; (3) ML-based transient searches in HST STIS time-tag data. **[SPECULATIVE ranking]**

### Gaps
- I did not source Jupiter scattered-light levels at Europa's separation for HST or JWST, or ALMA's longest-baseline resolution.
- I did not source a Herschel HIFI beam size for the torus detection.

## Summary table (status early 2027)

| Facility | Moons | What it sees | Public archive data | Status |
|---|---|---|---|---|
| ALMA | Io, Europa, Ganymede, Callisto, Titan | SO2, NaCl, KCl (Io); HCN, H2CO, SO2, CH3OH limits (Europa); thermal maps; Titan CO, HCN, CH3D via calibrator scans | ALMA Science Archive; Europa cubes on Zenodo | Operating |
| Herschel HIFI | Enceladus torus | H2O at 557, 987, 1113, 1670 GHz | ESA Herschel archive | Ended 2013 |
| JWST NIRSpec | Enceladus, Europa | H2O fluorescence, plume and torus; organics limits | MAST (GTO 1250) | Operating |
| HST STIS/ACS | Europa, Io | FUV H/O emission; plume-transit imaging | MAST | Operating |
| Keck NIRSPEC | Europa | H2O, CH3OH, C2H6 | Keck Observatory Archive | Operating |
| Hisaki EXCEED | Io torus | EUV/FUV O, S ions | JAXA DARTS | Ended 2023 (per my knowledge; not re-sourced) |
| IoIO (35 cm), amateurs | Io | Na nebula, S+ torus | PSI (2017–2023 data in paper) | Operating |
| LOFAR, NenuFAR, NDA | Io, Europa, Ganymede | Moon-controlled decametric radio | Station archives | Operating |
| Arecibo/Goldstone radar | Europa, Ganymede, Callisto | Radar albedo, polarization | Not located | Arecibo lost 2020; Goldstone only; ngRADAR in development |
| SOHO LASCO / STEREO COR1 | Galilean moons (point sources) | Broadband photometry only | SOHO/STEREO archives | Operating (SOHO) |
| Breakthrough Listen GBT | None found | Narrowband technosignatures | BL data center | No moon targets found |
