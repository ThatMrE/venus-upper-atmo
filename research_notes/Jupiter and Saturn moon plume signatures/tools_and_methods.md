# Tools and methods for reanalysing radio, mm, IR and in-situ mass-spectrometry data of outer-planet moons (Europa, Io, Ganymede, Enceladus, Titan)

Scope note: research done 2027-01-02 with 15 tool calls. Items tagged **[verified]** were confirmed in a page fetched or returned by search this session. Items tagged **[not fetched]** are standard tool or archive URLs given from background knowledge. They are very likely correct, but the report writer should click-check them and their current version numbers before publication. I could not confirm version numbers "as of December 2026" for most packages. See the Gaps sections.

## 1. ALMA and other radio/mm archives: query, reduction, moving targets, continuum

### Takeaway
The ALMA archive holds a large, mostly untapped set of short Titan flux-calibrator scans (about 157 s each, from 2012 onward). These scans have already produced peer-reviewed molecular detections. Io has a published record of ALMA SO2/NaCl/KCl work. Since Cycle 3, ALMA raw data carry their own ephemeris tables, and CASA can attach a JPL Horizons ephemeris with `getephemtable`. For a moon search, the main reduction risks are spectral smearing from a wrong ephemeris and baseline or continuum fitting artifacts. The second risk is the same failure mode as Venus phosphine.

### Cited findings
- Titan is often observed as an ALMA flux calibrator, which gives many short (~157 s) observations from 2012 onward. [verified] [Thelen et al., arXiv:1907.04374 / search result](https://arxiv.org/pdf/1907.04374); see also [arXiv:1905.00576 (CH3D on Titan)](https://arxiv.org/pdf/1905.00576)
- Peer-reviewed detections have come from these public calibration data: H13C15N from early-2014 flux-calibration data [verified] [arXiv:1606.00348](https://pdf.arxiv.org/pdf/1606.00348); C2H3CN (vinyl cyanide) mapped from 2014 Band 6 archival data [verified] [Lai et al. / Cordiner, arXiv:1710.06411](https://arxiv.org/pdf/1710.06411); CH3D J=2-1 lines at 4.6σ and 5.7σ [verified] [arXiv:1905.00576](https://arxiv.org/pdf/1905.00576). Thelen et al. (2018) showed that these scans also constrain stratospheric temperature. [verified] [arXiv:1907.04374](https://arxiv.org/pdf/1907.04374)
- The first ALMA Titan maps of HNC and HC3N came from data taken while ALMA was observing a comet (Titan was the calibrator). [verified] [Cordiner et al. 2014, arXiv:1408.6461](https://www.arxiv.org/pdf/1408.6461)
- The standard processing follows Cordiner et al. (2015), with the continuum scaled to the Butler-JPL-Horizons 2012 Titan flux model. Absolute flux accuracy is quoted as within 15%. Limitation: early calibration scans have few antennas and short integrations, so spatial resolution is low. [verified] [search summary of Cordiner-group papers, ORA Oxford](https://ora.ox.ac.uk/objects/uuid:6da480ee-da68-481e-88ea-8911ea8bc91d/files/m52941b0fa6c8edba15d722beb89e60bf)
- Caution: the Butler-JPL-Horizons flux model of Titan is itself the flux standard. A science analysis that uses Titan calibration scans must not use Titan to calibrate Titan's absolute flux. The published analyses scale to the model, so absolute continuum levels are model-dependent, and line-to-continuum ratios are the robust observable. (Inference from the finding above.)
- Io: de Pater et al. 2020 (PSJ 1:60) observed SO2, SO and KCl with ALMA at 1 mm as Io went into and came out of Jupiter eclipse on 20 March 2018. [verified] [arXiv:2009.07729](https://arxiv.org/pdf/2009.07729.pdf); [PSJ PDF](https://pure.tudelft.nl/ws/portalfiles/portal/111181583/Pater_2020_Planet._Sci._J._1_60.pdf)
- Redwing et al. (2022) compiled every ALMA NaCl/KCl observation of Io on eight dates from 2012 to 2018. This is a ready-made list of program IDs and dates for reanalysis. NaCl was first detected by Lellouch et al. (2003). KCl was tentatively reported by Moullet et al. (2013). [verified] [arXiv:2209.12974](https://arxiv.org/pdf/2209.12974)
- Io SO2 and NaCl wind fields from ALMA (2024 preprint) give a Doppler-mapping method. [verified] [arXiv:2412.07002](https://arxiv.org/html/2412.07002v1)
- Moving-target handling in ALMA Io observations: frequency tunings tracked Io's changing line-of-sight velocity, and the ephemeris was sampled at 10-minute intervals, which gives spectral smearing < 2 kHz. [verified] [de Kleer et al. Science supplement](https://authors.library.caltech.edu/records/1r9ne-53v15/preview/science.adj0625_sm.pdf)
- CASA `getephemtable` queries JPL Horizons and writes a CASA ephemeris table (Titan is a recognised name). [verified] [CASA docs: getephemtable](https://casadocs.readthedocs.io/en/latest/api/tt/casatasks.data.getephemtable.html)
- Since ALMA Cycle 3, every raw dataset (SDM) contains the ephemerides used during observation. When an ephemeris is attached to a FIELD, CASA gets the position by linear interpolation in time, not from the FIELD direction columns. [verified] [CASA ephemeris notebook](https://casadocs.readthedocs.io/en/v6.5.6/notebooks/ephemeris_data.html)
- Astroquery's ALMA module queries the archive with TAP/ADQL against `ivoa.obscore`. I found no documented solar-system `query_object` route. Moving targets have no fixed RA/Dec, so query by `target_name` (e.g. `target_name LIKE '%Titan%'`) or by `proposal_id`, not by cone search. [partly verified: TAP/obscore from search; target_name strategy is inference] [astroquery ALMA docs, not fetched](https://astroquery.readthedocs.io/en/latest/alma/alma.html)
- JPL Horizons is also reachable from Python through `astroquery.jplhorizons`. [not fetched] [Horizons](https://ssd.jpl.nasa.gov/horizons/); [astroquery.jplhorizons](https://astroquery.readthedocs.io/en/latest/jplhorizons/jplhorizons.html)
- Keck Observatory Archive has VO interfaces with moving-target support. [verified] [KOA infrastructure paper, arXiv:1608.02642](https://arxiv.org/pdf/1608.02642)
- Other archives (all [not fetched]): JCMT at CADC [CADC JCMT](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/jcmt/) (Starlink/ORAC-DR reduction [Starlink](https://starlink.eao.hawaii.edu/)); IRAM 30m/NOEMA via [IRAM archive](https://www.iram.fr/) with [GILDAS CLASS/MAPPING](https://www.iram.fr/IRAMFR/GILDAS/); SMA via the [SMA archive](https://lweb.cfa.harvard.edu/cgi-bin/sma/smaarch.pl) (MIR/IDL or `pyuvdata` to CASA); GBT and VLA via [NRAO archive](https://data.nrao.edu/) (VLA uses the CASA pipeline; GBT uses GBTIDL or [dysh](https://dysh.readthedocs.io/)).

### Inferences
- The best first target for a reanalysis with injection-recovery is the Titan calibration-scan corpus. It has many independent epochs, each one the same short setup. That supports stacking and jackknife by epoch, and known Titan lines (HCN, HC3N, CH3CN, CO) serve as built-in positive controls.
- For Io, the Redwing 2022 compilation gives eight dates that can be re-imaged uniformly. NaCl/KCl are good positive controls before searching for weaker species.
- Pipeline vs manual imaging: the ALMA pipeline product (calibrated MS, "restore" via scriptForPI) is the right starting point. Manual `tclean` with the ephemeris-attached field (`phasecenter='TRACKFIELD'` for ephemeris sources in recent CASA) and `specmode='cube'` with `outframe` appropriate to the source velocity is needed for a line search. **Continuum subtraction**: do it in the uv-plane (`uvcontsub`) with a low-order fit (order 0-1) and line-free channel ranges defined *before* looking at the target line (preregistered). High-order polynomials are exactly what created the Venus PH3 false positive (section 6).
- Titan and Io are resolved. Use a disk-integrated spectrum from a fixed aperture plus visibility-plane fitting to avoid cleaning artifacts on weak lines.

### Gaps
- I did not confirm the exact CASA parameter name for moving-source imaging in the current release (CASA 6.7.x is believed current at end 2026, not verified).
- I found no source on whether astroquery.alma has a solar-system-specific helper as of late 2026.
- No public list of all Titan calibrator scans; must be built from an obscore query.
- JCMT/IRAM/SMA/GBT/VLA moon-specific workflows were not researched in depth. Only archive entry points are given.

## 2. Spectral line catalogs and which transitions fall in ALMA bands

### Takeaway
Use CDMS and JPL for rotational lines (via astroquery `Splatalogue`, `Lamda`, `linelists.cdms` and `jplspec` modules) and HITRAN for IR. Pull the frequency list programmatically per band, and do not hand-type it. I could not verify a transition-by-transition table in this session, so the table below is a build recipe, not a result.

### Cited findings
- The ALMA/JCMT Venus PH3 work used the PH3 1-0 transition near 266.9 GHz; reanalysis found only a ~2σ feature there. [verified] [Snellen et al. 2020, arXiv:2010.09761](https://arxiv.org/abs/2010.09761)
- ALMA Titan lines already detected and usable as controls: HNC, HC3N [verified] [arXiv:1408.6461](https://www.arxiv.org/pdf/1408.6461); H13C15N [verified] [arXiv:1606.00348](https://pdf.arxiv.org/pdf/1606.00348); C2H3CN [verified] [arXiv:1710.06411](https://arxiv.org/pdf/1710.06411); CH3D J=2-1 [verified] [arXiv:1905.00576](https://arxiv.org/pdf/1905.00576); c-C3H2 near 251 GHz (Band 6, 2016) and 352 GHz (Band 7, 2017) [verified] [Nixon et al. 2020, arXiv:2010.12743](https://arxiv.org/pdf/2010.12743).
- Io ALMA lines: SO2, SO, NaCl, KCl at 1 mm (Band 6/7). [verified] [arXiv:2009.07729](https://arxiv.org/pdf/2009.07729.pdf), [arXiv:2209.12974](https://arxiv.org/pdf/2209.12974)
- Catalog endpoints [not fetched]: [CDMS](https://cdms.astro.uni-koeln.de/); [JPL Molecular Spectroscopy](https://spec.jpl.nasa.gov/); [HITRAN](https://hitran.org/) with [HAPI](https://hitran.org/hapi/); [Splatalogue](https://splatalogue.online/); [LAMDA collision rates](https://home.strw.leidenuniv.nl/~moldata/); astroquery modules [splatalogue](https://astroquery.readthedocs.io/en/latest/splatalogue/splatalogue.html), [jplspec](https://astroquery.readthedocs.io/en/latest/jplspec/jplspec.html), [linelists.cdms](https://astroquery.readthedocs.io/en/latest/linelists/cdms/cdms.html), [lamda](https://astroquery.readthedocs.io/en/latest/lamda/lamda.html).

### Inferences
- Recipe: for each species in {H2O, HDO, SO2, NaCl, KCl, CH3OH, HCN, HC3N, CH3CN, CO, CH4, NH3, PH3, H2S, glycine}, query CDMS/JPL for 84-950 GHz with an Einstein-A or intensity cut at the expected temperature (~150 K Titan stratosphere, ~100-600 K Io plume gas, ~100-200 K Europa/Enceladus plume gas). Then cross-match against ALMA band edges and atmospheric transmission. Keep the raw query result as a frozen, versioned file (catalogs change).
- Known physical limits (background knowledge, should be checked): CH4 has no permanent dipole, so it has no usable pure-rotation lines (only very weak centrifugal-distortion lines). CH4 must come from IR (JWST, Keck) or INMS. Ground-based H2O rotational lines are mostly blocked by telluric water, except the 183 GHz (Band 5) and 325 GHz lines, which are hard to use. HDO lines at 225.9 and 241.6 GHz are in Band 6. Glycine has many weak lines in every band, so any claim must require multiple lines with correct relative intensities (the classic ISM glycine controversy).
- Line-confusion guard: for every candidate line, list all catalog lines within ±(Doppler width + velocity uncertainty) from all species plausible in that atmosphere (Titan's nitrile forest is dense). Treat an unresolved blend as non-detection.

### Gaps
- I did not build or verify the species-by-band transition table. It needs a scripted CDMS/JPL query (recommend as step 1 of the method).
- I did not verify current CDMS/JPL catalog versions or whether astroquery.jplspec still works against the JPL site in late 2026.

## 3. Retrieval and forward models, especially for tenuous non-LTE plumes

### Takeaway
PSG is the most practical forward model for moons. It has a documented curl API, handles geometry and ephemerides and Earth atmosphere transmission, and has non-LTE fluorescence (it was used for the JWST Enceladus and Europa water work). For thin, collisionally-poor plumes in the mm range, use a non-LTE line code (LIME/SUBLIME family or RADEX with LAMDA rates). Exoplanet retrieval codes (petitRADTRANS, TauREx, POSEIDON, pyratbay) assume hydrostatic, mostly LTE atmospheres. They fit Titan's thick atmosphere but not Enceladus or Europa plumes.

### Cited findings
- PSG runs simulations on NASA servers via one `curl` call with a config file: `curl --data-urlencode file@psg_cfg.txt https://psg.gsfc.nasa.gov/api.php`; options `type=trn` (transmittance), `type=cfg -d wephm=y -d watm=y` (fill ephemeris and atmosphere). It can also be installed locally (`http://localhost:3000/api.php`). Modules (geometry, atmosphere, continuum, PUMAS/CEM, generator) run in sequence and can be toggled. [verified] [PSG API help](https://psg.gsfc.nasa.gov/helpapi.php); [PSG handbook PDF](https://psg.gsfc.nasa.gov/images/help/handbook.pdf); [PSG retrieval page](https://psg.gsfc.nasa.gov/retrieval.php); [Villanueva et al. 2018 PSG paper, arXiv:1803.02008](https://export.arxiv.org/pdf/1803.02008)
- A search result carried a notice that NASA was not updating the PSG site during a federal funding lapse. Check the live server status; a local install removes that dependence. [verified, date of notice unknown] [PSG help](https://psg.gsfc.nasa.gov/help.php)
- Python wrappers exist: `pypsg` [verified exists] [PyPI pypsg](https://pypi.org/project/pypsg); VSPEC PSG API module [verified exists] [VSPEC docs](https://vspec.readthedocs.io/modules/psg_api.html).
- PSG has a Europa app/page. [verified exists] [PSG Europa PDF](https://psg.gsfc.nasa.gov/apps/Europa.pdf)
- SUBLIME: a non-LTE, time-dependent, 3D radiative transfer code for rotational lines in comae, built on LIME 1.9.3. It includes collisions with H2O and electrons and solar radiative pumping (Cordiner et al. 2022, ApJ, doi:10.3847/1538-4357/ac5893). A companion `SUBLIMED1DFIT` is a Python optimal-estimation code that fits a 1D SUBLIME model to a spectrum. It has been applied to ALMA comet data (46P, C/2017 K2, C/2026 A1). [verified] [NASA GSFC 691 tools page](https://science.gsfc.nasa.gov/691/theory/tools.html); [arXiv:2202.11849](https://arxiv.org/pdf/2202.11849); [arXiv:2305.04822](https://arxiv.org/pdf/2305.04822); [arXiv:2511.05662](https://arxiv.org/pdf/2511.05662); [arXiv:2611.03417](https://arxiv.org/pdf/2611.03417)
- Other codes [not fetched]: [LIME](https://github.com/lime-rt/lime); [RADEX](https://home.strw.leidenuniv.nl/~moldata/radex.html) (and Python wrapper [SpectralRadex](https://github.com/uclchem/SpectralRadex)); [NEMESIS](https://github.com/nemesiscode/radtrancode) (Irwin et al., used for Titan and giant planets; Python port [archNEMESIS](https://github.com/juanaldayparejo/archnemesis-dist)); [petitRADTRANS](https://petitradtrans.readthedocs.io/); [TauREx 3](https://taurex3-public.readthedocs.io/); [POSEIDON](https://poseidon-retrievals.readthedocs.io/); [pyratbay](https://pyratbay.readthedocs.io/).

### Inferences
- Regime map: Titan (dense, near-LTE below ~500 km) fits NEMESIS/archNEMESIS and PSG, and Titan ALMA work has used NEMESIS. Io's SO2 atmosphere (patchy, partly collisional, in sunlight or eclipse) suits PSG or LIME with a prescribed 3D density field. Enceladus/Europa plumes and Ganymede's exosphere are collision-poor, so level populations are set by fluorescence and radiative decay. Use PSG fluorescence (IR) or SUBLIME/LIME/RADEX-type non-LTE (mm). The comet heritage transfers directly because plume gas densities are coma-like.
- The exoplanet retrieval codes are still useful as a Bayesian wrapper (nested sampling, evidence) around a custom forward model. POSEIDON and pyratbay are the most modular. Using them out of the box for a plume would impose wrong physics.
- For false-positive control, the forward model must also predict *which other lines of the same molecule* should appear. A real detection needs consistent multi-line ratios under the chosen excitation model.

### Gaps
- Could not confirm SUBLIME public code location (no GitHub found; may be by request).
- Did not verify current versions of petitRADTRANS (v3 expected), TauREx, POSEIDON, pyratbay, NEMESIS, or whether any has added a non-LTE plume mode.

## 4. JWST, HST and Keck for moons

### Takeaway
JWST NIRSpec has already detected Enceladus' plume directly in H2O fluorescence, out to ~10,000 km. It found no plume at Europa and set limits. Keck NIRSPEC found Europa water vapour on only 1 of 17 dates. HST Lyman-α and OI plume claims at Europa have been revisited, and the 2026 reanalyses by the original team do not support localized water vapour. These give a clean positive control (Enceladus) and a cautionary tale (Europa).

### Cited findings
- JWST NIRSpec directly sampled H2O fluorescence and revealed an Enceladus plume extending up to ~10,000 km (~40 Enceladus radii) that feeds the torus; no CO2 was detected in the plume or on the surface. Nature Astronomy 2023. [verified] [arXiv:2305.18678](https://arxiv.org/abs/2305.18678); [Nature Astronomy article](https://www.nature.com/articles/s41550-023-02009-6); [NASA release](https://www.nasa.gov/solar-system/webb-maps-surprisingly-large-plume-jetting-from-saturns-moon-enceladus)
- JWST Europa study: "Endogenous CO2 ice mixture on the surface of Europa and no detection of plume activity". CO2 ice concentrated in Tara Regio; 12C/13C = 83 ± 19; no plume detected. [verified via search snippet; venue not confirmed in this session] [search results incl. NASA/PSG](https://psg.gsfc.nasa.gov/apps/Europa.pdf)
- Keck NIRSPEC (Paganini et al. 2019, Nature Astronomy): direct H2O search from Feb 2016 to May 2017. 16 of 17 dates were non-detections, with upper limits below earlier estimates. One detection on 26 April 2016 gave 2,095 ± 658 tonnes at the leading hemisphere. Telluric water was modelled (PSG-based). [verified] [Nature Astronomy PDF](https://www.nature.com/articles/s41550-019-0933-6.pdf); [NTRS copy](https://ntrs.nasa.gov/api/citations/20200000711/downloads/20200000711.pdf); [Keck release](https://keckobservatory.org/europa-vapor/)
- HST Europa plume claims were based on H Lyman-α and OI emission (Roth et al. 2014), and Sparks et al. 2016 used transit absorption. A reanalysis led by Lorenz Roth found a persistent H exosphere but no localized water vapour, and attributed earlier signals to Europa's positioning in the images. An SwRI team reviewing 14 years of HST data said the evidence "isn't as strong as we first understood it", while not ruling plumes out (coverage dated ~May 2026). [verified, news coverage; primary papers not fetched] [Space.com](https://www.space.com/astronomy/solar-system/hubble-telescope-watched-jupiters-moon-europa-for-14-years-and-now-scientists-arent-sure-if-its-ejecting-water-after-all); [Universe Today](https://www.universetoday.com/articles/it-looks-like-europa-doesnt-have-plumes-of-water-vapour-after-all); [AIP](https://www.aip.org/news-and-analysis/aas/evidence-of-water-plumes-from-jupiters-moon-europa-vanishes)
- Galileo magnetometer reanalysis (Jia et al. 2018) was read as supporting venting. [verified, news] [National Geographic](https://www.nationalgeographic.com/science/article/europa-plumes-geysers-moon-jupiter-galileo-nasa-space-science)
- Tools [not fetched]: [astroquery.mast](https://astroquery.readthedocs.io/en/latest/mast/mast.html) (`Observations.query_criteria(target_name='ENCELADUS', obs_collection='JWST')`; moving targets must be queried by target name, not coordinates); [jwst pipeline docs](https://jwst-pipeline.readthedocs.io/) (moving-target observations carry `TARGTYPE=MOVING`; resampling onto a target-fixed frame is needed for IFU cubes); [HST STIS/COS via MAST](https://mast.stsci.edu/); [KOA](https://koa.ipac.caltech.edu/) with [PypeIt](https://pypeit.readthedocs.io/) or the [NIRSPEC reduction tools](https://github.com/Keck-DataReductionPipelines/NIRSPEC-Data-Reduction-Pipeline).

### Inferences
- The Europa record gives the required design rule: single-epoch, near-noise-level, image-position-sensitive detections do not survive reanalysis. The preregistered method should require (a) repeat detection at independent epochs, (b) a systematics model including target position on the detector/aperture, and (c) simultaneous null-region spectra (off-limb sky, opposite hemisphere) processed identically.
- Enceladus JWST H2O is the positive control for the IR branch: any pipeline must recover it at the published strength before being used on Europa or Ganymede.

### Gaps
- Did not confirm the JWST Europa paper's journal or exact limits (believed Villanueva et al. 2023, Science; not verified).
- Did not verify current jwst pipeline version or moving-target resampling details.
- Did not research Ganymede-specific HST/JWST work.

## 5. Cassini INMS and CDA: formats, artifacts, deconvolution

### Takeaway
INMS L1A counts are in PDS PPI (dataset CO-S-INMS-3-L1A-U-V1.0) with a SIS, user guides, an IDL library and calibration files. Teolis et al. (2015) revised the sensitivities. The known artifacts are serious: hypervelocity ice grains hitting the titanium antechamber make H2 (and alter other species), H2 scales with flyby speed, and the ~M/ΔM 100 resolution forces deconvolution of overlapping fragmentation patterns (the mass-28 CO/N2/C2H4/HCNH+ problem). The cleanest H2 result used the open-source neutral beam mode on the slow E21 flyby.

### Cited findings
- Datasets: L1A science (REDRs) at [PDS PPI CO-S-INMS-3-L1A-U-V1.0](https://pds-ppi.igpp.ucla.edu/search/?dataset=CO-S-INMS-3-L1A-U-V1.0); housekeeping at [CO-S-INMS-2-PKT-U-V1.0](https://pds-ppi.igpp.ucla.edu/data/CO-S-INMS-2-PKT-U-V1.0/); calibration file and INMS IDL library under [EXTRAS/SOFTWARE](https://pds-ppi.igpp.ucla.edu/data/CO-S-INMS-3-L1A-U-V1.0/EXTRAS/SOFTWARE/); INMS Data Access Guide [PDF](https://pds-ppi.igpp.ucla.edu/ditdos/download?id=pds://PPI/CO-S-INMS-3-L1A-U-V1.0/DOCUMENT/INMS_PDS_UG/INMS_PDS_UG_JUL2011.PDF); Titan Neutrals Guide [PDF](https://pds-ppi.igpp.ucla.edu/ditdos/download?id=pds://PPI/CO-S-INMS-3-L1A-U-V1.0/DOCUMENT/TITAN_NEUTRALS_UG/TITAN_NEUTRALS_UG_ITAR_SEP2011.PDF); SIS and Analysis Guide linked from the PDS Atmospheres node page; table of satellite flybys (Dione, Enceladus, Methone, Rhea, Titan) as CSV. [verified] [PDS Atmospheres INMS page](https://atmos.nmsu.edu/data_and_services/atmospheres_data/Cassini/inst-inms.html)
- Teolis et al. 2015 revised the sensitivity model and gives a pointing-dependent correction factor. INMS was pointing-sensitive; SPICE WebGeocalc is suggested for geometry. [verified] [PDS page](https://atmos.nmsu.edu/data_and_services/atmospheres_data/Cassini/inst-inms.html); [Teolis 2015, Space Sci Rev](https://link.springer.com/article/10.1007%2Fs11214-014-0133-8); [WebGeocalc](https://wgc.jpl.nasa.gov:8443/webgeocalc/#NewCalculation)
- Mass range 1-8 and 12-99 Da; M/ΔM ≈ 100 at 10% peak; cyclic organics like C6H6 require deconvolution of electron-impact dissociative ionization patterns. Closed source ~2π sr; open source 2-3° half-angle. [verified] [PDS page](https://atmos.nmsu.edu/data_and_services/atmospheres_data/Cassini/inst-inms.html)
- Closed-source H2 of ~15% mole fraction in low-speed flybys; H2 varies with flyby speed, attributed to ice grains hitting the titanium antechamber walls, exposing fresh Ti that reacts with water to make H2. Grains < 500 nm dominate Ti reactions; micron grains explain mass-2 spikes. [verified] [AGU 2016 abstract](https://ui.adsabs.harvard.edu/abs/2016AGUFM.P33A2122B)
- Reactive-dynamics simulations: hypervelocity impacts may make the wall act as a titanium sublimation pump that alters readings. The INMS signal is a convolution of parent-species peaks, ionizer fragments, and wall-impact products. [verified] [PRL accepted manuscript](https://link.aps.org/accepted/10.1103/PhysRevLett.109.213201)
- Waite et al. 2017 (Science 356:155) used the open-source neutral beam mode on E21 (28 Oct 2015) to measure native plume H2 and interpreted it as hydrothermal and favourable for methanogenesis. [verified] [Waite 2017 PDF](https://sseh.uchicago.edu/doc/Waite_et_al_2017.pdf). A critique asked whether H2 is an instrument surface artifact. [verified] [PDS-hosted Glein 2017 slides](https://atmos.nmsu.edu/data_and_services/atmospheres_data/Cassini/Cassini/1919-3644/99-20170523_Cassini_Habitability_of_Enceladus.pdf)
- Published deconvolution: Peter, Nordheim & Hand (2023 preprint) deconvolve overlapping species from INMS flight data; plume species identified so far include H2O, CO2, CH4, NH3, H2. [verified] [arXiv:2301.05259](https://web3.arxiv.org/pdf/2301.05259). Serigano et al. use a newer deconvolution algorithm for Saturn's upper atmosphere from Grand Finale INMS data. [verified] [arXiv:2005.06554](https://ar5iv.arxiv.org/html/2005.06554). Earlier deconvolution (Magee et al. 2009; Cui et al. 2009 for Titan) is background knowledge, not fetched.
- CDA ice-grain spectra fall into Type 1 (near-pure water), Type 2 (organic-bearing), Type 3 (salt-rich). An MNRAS study analysed 731 Type 2 spectra (2004-2008) for low-mass organic signatures, manually. [verified] [MNRAS 489:5231](https://academic.oup.com/mnras/article/489/4/5231/5573821). A 2026 Science Advances paper (Postberg et al.) analysed 961 Type 3 grains. [verified via news only] [sci.news](https://sci.news/space/cassini-diversity-salt-grains-enceladus-ocean-15092.html)
- Lab-analogue work on identifying cell material in single ice grains (Europa/Enceladus) gives calibration spectra for grain-impact mass spectrometry. [verified exists] [PMC10959401](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10959401/)

### Inferences
- Mass-28 degeneracy: at M/ΔM ~100, CO, N2, C2H4 (and HCNH+ in ion mode) all sit at m/z 28. Separation depends on fragment peaks (12, 14, 26, 27) and on the assumed fragmentation library. Treat any CO or N2 abundance as model-dependent and report it with a fit that includes all three.
- Artifact controls for an INMS reanalysis: compare open vs closed source; regress species against flyby speed (wall-reaction products scale with speed); compare with off-plume and background segments from the same flyby as null channels; and inject synthetic species through the same fragmentation matrix to test deconvolution recovery.

### Gaps
- Did not read the SIS itself, so record layout details (binary vs ASCII tables, column names) are unconfirmed. The INMS Data Access Guide PDF above is the place to check.
- No source quantified the wall-artifact bias on CH4 specifically.
- CDA PDS dataset URLs were not retrieved (CDA data are at PDS Small Bodies / PPI; not verified).

## 6. Statistical practice and cautionary cases

### Takeaway
The Venus phosphine case is the template failure: high-order polynomial baseline fits on a rippled passband created spurious high-S/N lines, and proper analysis left ~2σ. Europa plumes are a second template (position-dependent systematics, single-epoch detections). The moons method should build in injection-recovery through the full pipeline, null and off-line channels for correlated-noise estimation, multi-line and multi-epoch requirements, and preregistration. Titan c-C3H2 is not retracted. It was published as a firm multi-line, two-dataset detection and is a good example of how to do it.

### Cited findings
- Snellen et al. (A&A letter, submitted Oct 2020): the 12th-order polynomial fit to the passband in Greaves et al. produces spurious high-S/N lines. With a 3rd-order fit, the PH3 1-0 feature is ~2σ, not significant. [verified] [arXiv:2010.09761](https://arxiv.org/abs/2010.09761); [A&A](https://www.aanda.org/articles/aa/abs/2020/12/aa39717-20/aa39717-20.html)
- A JCMT reanalysis found the polynomial fitting produced false positives in the JCMT spectrum, and Villanueva et al. also concluded the ALMA line is a false positive. [verified, via search summary] [arXiv:2010.15188](https://arxiv.org/pdf/2010.15188v1); [Science News](https://www.sciencenews.org/article/venus-phosphine-possible-sign-life-doubts-how-science-works)
- Titan c-C3H2: Nixon et al. 2020 (AJ 160:205) detected multiple lines in two independent datasets (~251 GHz 2016; ~352 GHz 2017), columns (3-5)e12 and (1-2)e12 cm^-2, consistent with photochemistry. The EPSC 2020 abstract was more cautious ("several weak lines that we identified as c-C3H2"). I found no retraction or formal dispute. [verified] [arXiv:2010.12743](https://arxiv.org/pdf/2010.12743); [ADS](https://ui.adsabs.harvard.edu/abs/2020AJ....160..205N); [EPSC2020-380](https://meetingorganizer.copernicus.org/EPSC2020/EPSC2020-380.html)
- Europa plumes: see section 4 (HST reanalyses, Keck 1/17, JWST non-detection). [verified] links in section 4.
- Enceladus H2: artifact debate, see section 5.

### Inferences (method design, for the user's preregistration)
- **Injection-recovery**: inject synthetic lines (forward-modelled with the correct line shape and the Doppler shift from the Horizons ephemeris) into the *raw visibilities or raw spectra*, before baseline/continuum steps. Run the identical pipeline and measure the recovered-amplitude distribution and false-alarm rate across many line-free frequencies. The user's Venus work already did ALMA visibility-plane injection, so reuse that code.
- **Correlated noise**: estimate σ from the empirical distribution of the same statistic at many off-line frequency windows (the "null channels"), not from the per-channel rms. Use block bootstrap along frequency with block length ≥ the ripple period, and jackknife by execution block, scan, or antenna subset. For Titan calibrator scans, jackknife by epoch.
- **Look-elsewhere**: fix in advance the number of species, transitions, velocity window and spatial apertures searched. Compute the global p-value over that trial set, or calibrate it empirically from injection into null windows.
- **Baseline policy**: preregister polynomial order (0-1, or a spline with fixed knots set from instrument ripple period) and line-free windows. Report results for a grid of orders to show stability. A line that appears only at high order is rejected.
- **Bayesian comparison**: nested sampling (e.g. dynesty, UltraNest, PyMultiNest, all [not fetched]) of line+baseline vs baseline-only with noise covariance estimated from null channels. Use the Bayes factor, with a prior-sensitivity check. This is how POSEIDON/pyratbay-style retrievals report detection significance.
- **Positive controls**: Titan HCN/HC3N/CH3CN, Io SO2/NaCl, Enceladus JWST H2O must each be recovered at published strength before running the blind search.
- **Detection criteria**: ≥2 transitions of the same species at consistent ratios under the chosen excitation model, at the ephemeris velocity within resolution, and seen in ≥2 independent epochs or instruments.

### Gaps
- Did not find a planetary-specific methods paper that formalises look-elsewhere correction for multi-species line searches. Astrophysics precedents (e.g. exoplanet cross-correlation significance tests) were not researched here.
- Did not verify the current status of the Venus PH3 debate (Greaves team has published follow-ups; not checked).

## 7. Machine learning tools actually used for these moons

### Takeaway
ML use is thin. I found a University of Idaho dataset for ML analysis of Cassini VIMS Enceladus plume spectra, and an AGU abstract proposing ML functional-group analysis of mass spectra (needs lab validation before use on CDA hypervelocity impact spectra). I found no published neural retrieval or classifier in routine use for INMS or CDA moon data. CDA classification (Type 1/2/3) remains largely manual.

### Cited findings
- "Noisy spectra to particle properties: a machine learning analysis of Enceladus plume spectral data using Cassini-VIMS observations" (dataset, University of Idaho). [verified exists] [UIdaho data 1](https://data.nkn.uidaho.edu/dataset/data-noisy-spectra-particle-properties-machine-learning-analysis-enceladus-plume-spectral-1); [UIdaho data 2](https://data.nkn.uidaho.edu/dataset/data-noisy-spectra-particle-properties-machine-learning-analysis-enceladus-plume-spectral-2)
- AGU 2022 abstract: automated functional-group analysis of mass spectrometry with ML; must first be validated on known-compound spectra before use on hypervelocity impact spectra like CDA. [verified] [ADS 2022AGUFM.P32A..03N](https://ui.adsabs.harvard.edu/abs/2022AGUFM.P32A..03N)
- CDA Type 2 organic study (731 spectra) was manual. [verified] [MNRAS](https://academic.oup.com/mnras/article/489/4/5231/5573821)

### Inferences
- ML is best used here for triage and anomaly flagging (e.g. clustering CDA spectra, flagging INMS spikes from grain impacts), not as a detection statistic. Any ML-flagged candidate should go through the same injection-recovery and null-channel tests.
- Neural retrieval (e.g. for PSG-style forward models) could speed up posterior sampling but adds a surrogate-model error term that must itself be injection-tested.

### Gaps
- Did not find whether the 2026 Postberg CDA paper used ML.
- Did not search for neural-network retrieval applied to Titan/Io ALMA or JWST moon spectra. A targeted ADS search is recommended.
