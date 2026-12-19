# Venus cloud "mode 3" large particles: literature and data notes for a quantitative test

Compiled 2026-12-16. Scope: Pioneer Venus Large Probe (PVLP) Cloud Particle Size Spectrometer (LCPS) "mode 3" particles (radius above about 3.5 um), 47.5 to 57 km.

Tag convention:
- [V] = verified in this session by reading the primary source text (or the source named) directly; page or table given where possible.
- [S] = secondary: taken from a review, an abstract, a search snippet, or my own derivation/calculation; check before quoting in a paper.
- [C] = my own calculation in this session (a subtype of [S]); inputs and method given so it can be re-run.

Working copies of the PDFs read are in /tmp/claude-0/s/021007630995/scratchpad/papers_kh/ (scratch, may be cleared). Calculation scripts: /tmp/claude-0/s/021007630995/scratchpad/calc/mass.py and eps.py.

---

## 1. Reported mode 3 properties (Knollenberg and Hunten 1980 and derived)

Primary source: Knollenberg, R. G. and Hunten, D. M. (1980), The microphysics of the clouds of Venus: Results of the Pioneer Venus Particle Size Spectrometer Experiment, J. Geophys. Res. 85(A13), 8039 to 8058. PDF: https://www.astrobio.k.u-tokyo.ac.jp/imamura/wp/wp-content/uploads/2020/08/Knollenberg_Hunten_1980.pdf

### 1.1 Instrument facts relevant to mode 3
- LCPS = Optical Array Spectrometer (OAS, shadow imaging, 3 linear 12-element photodiode arrays, nominal ranges 5 to 50, 20 to 200, 50 to 500 um diameter, 10 bins each) plus Scattering Subrange Spectrometer (SSR, 0.5 to 5 um, pulse-height). 2 mW He-Ne laser; readout every 8 s; vertical resolution about +/-400 m; data from 66 km to the surface. Source: NSSDCA experiment page 1978-078D-03, https://nssdc.gsfc.nasa.gov/nmc/experiment/display.action?id=1978-078D-03 [V]
- KH1980: resolution of the imaging ranges 2 and 3 is 5 um and 20 um; a single element needs 62.5% shadowing; for spheres range 3 minimum detectable size is about 18 um; particles above 22 um should be 100% accepted (KH1980 p. 8048 to 8049, Fig. 14a). [V]
- Mode 3 sits in the lowest few bins of the 5 um resolution imaging range (diameter about 7 to 8 um). This is the crux of the calibration/sizing critique (section 2). [V for numbers, S for interpretation]
- Mode 3 is statistically thin: "Mode 3 is sampled in sufficient number to give only two distributions in the middle cloud region and three in the lower cloud region" (KH1980 p. 8046). [V]
- Range 2 vs range 3 count ratio in the overlap region was 5 (30/3 x 2) where sample-area arguments predict range 3 should have 50% more; KH1980 say chance fluctuation probability is below 1% and invoke non-spherical particles with aspect ratio at least 3:1 (columns, needles or plates) (p. 8049). [V]

### 1.2 Number density and size versus altitude (KH1980 Table 4, log-normal mode 3 fits) [V]
Columns: altitude range (km), N3 (cm-3), sigma_g, D_g (um diameter). Mass computed [C] for spheres, density 2 g cm-3 (same density KH1980 used), M = N (pi/6) D_g^3 exp(4.5 ln^2 sigma_g) rho.

| Altitude (km) | N3 (cm-3) | sigma_g | D_g (um) | r_g (um) | r_eff (um) [C] | Mass (mg m-3) [C] |
|---|---|---|---|---|---|---|
| 56.20 to 55.40 | 17 | 1.25 | 7.40 | 3.70 | 4.19 | 9.0 |
| 55.40 to 54.80 | 30 | 1.25 | 7.40 | 3.70 | 4.19 | 15.9 |
| 54.80 to 54.30 | 37 | 1.25 | 7.40 | 3.70 | 4.19 | 19.6 |
| 54.30 to 53.90 | 32 | 1.25 | 7.40 | 3.70 | 4.19 | 17.0 |
| 53.90 to 53.25 | 50 | 1.26 | 7.28 | 3.64 | 4.16 | 25.7 |
| 53.25 to 52.80 | 38 | 1.26 | 7.28 | 3.64 | 4.16 | 19.5 |
| 52.80 to 51.30 (as printed) | 35 | 1.26 | 7.28 | 3.64 | 4.16 | 18.0 |
| 51.30 to 52.70 (as printed, sic) | 48 | 1.26 | 7.28 | 3.64 | 4.16 | 24.7 |
| 52.70 to 51.10 (as printed) | 40 | 1.27 | 7.41 | 3.71 | 4.27 | 22.0 |
| 51.10 to 50.60 | 39 | 1.27 | 7.41 | 3.71 | 4.27 | 21.5 |
| 50.60 to 50.10 | 14 | 1.27 | 7.41 | 3.71 | 4.27 | 7.7 |
| 50.10 to 49.70 (Tml, lower transition) | 15 | 1.27 | 7.41 | 3.71 | 4.27 | 8.3 |
| 49.70 to 49.25 | 126 | 1.29 | 7.20 | 3.60 | 4.23 | 65.9 |
| 49.25 to 48.75 | 177 | 1.29 | 7.20 | 3.60 | 4.23 | 92.6 |
| 48.75 to 48.30 | 72 | 1.29 | 7.20 | 3.60 | 4.23 | 37.7 |
| 48.30 to 47.75 | 33 | 1.29 | 7.20 | 3.60 | 4.23 | 17.3 |

Notes:
- Mode 3 absent in the upper cloud (above about 56.5 km), in the precloud layers and in the lower haze (Table 4, Table 5). [V]
- Altitude intervals in the middle cloud are printed non-monotonically in the table (likely typesetting errors in the original; pdftotext shows them as above). Treat the 52.8 to 51.1 km rows with caution. [V that it is printed so]
- Internal inconsistency: Table 1 and the text give average mode 3 N of about 10 cm-3 (middle cloud, "10 cm-3 from 55 to 51 km") and about 50 cm-3 (lower cloud, "a five-fold increase"), while Table 4 values average about 35 (middle) and about 100 (lower). Table 4 is therefore about 2 to 3.5 times higher than Table 1. [V for numbers; ratio is C]
- KH1980 smoothed mode 3 by holding the size-distribution shape invariant and scaling only N with altitude, "without the noisy effects created when the isolated large particles appear (which particularly dominate the mass)" (p. 8050). [V]
- Pollack et al. (1980) reduced mode 3 N by a factor of 3 at all altitudes to reconcile LCPS with the PV nephelometer backscatter; McGouldrick (2017) adopts the same factor-of-3 "nominal" case and also runs "absent" (no mode 3) and "full" (unaltered KH1980) cases. Source: McGouldrick, K. (2017), Effects of variation in coagulation and photochemistry parameters on the particle size distributions in the Venus clouds, Earth Planets Space 69:161, https://link.springer.com/article/10.1186/s40623-017-0744-x [V for McGouldrick text; S for Pollack 1980 which I did not read]

### 1.3 Table 1 summary values (KH1980, reproduced as Esposito et al. 1983 Table and Titov et al. 2018 Table 1) [V]
| Region | Altitude (km) | Optical depth | Mean diameters (um) modes 1/2/3 | Average N (cm-3) modes 1/2/3 |
|---|---|---|---|---|
| Upper cloud | 56.5 to 70 | 6.0 to 8.0 | 0.4 / 2.0 / none | 1500 / 50 / none |
| Middle cloud | 50.5 to 56.5 | 8 to 10 | 0.3 / 2.5 / 7.0 | 300 / 50 / 10 |
| Lower cloud | 47.5 to 50.5 | 6 to 12 | 0.4 / 2.0 / 8.0 | 1200 / 50 / 50 |

Composition column in Table 1: "H2SO4 + crystals" for middle and lower cloud (KH1980 p. 8040). [V]

### 1.4 Mass loading and share of mass (KH1980 Table 5 and Fig. 18) [V unless marked]
Table 5, columnar mass (g cm-2), modes 1 / 2 / 3 / total; optical depth modes 1 / 2 / 3 / total:
- Upper cloud: mass 1.1e-4 / 9.5e-4 / 0 / 10.6e-4; tau 2.15 / 5.12 / 0 / 7.27
- Middle cloud: mass 0.2e-4 / 4.7e-4 / 0.004 / 0.0045; tau 0.34 / 3.53 / 6.2 / 11.07
- Lower cloud: mass 0.2e-4 / 3.8e-4 / 0.006 / 0.0064; tau 0.48 / 1.82 / 9.9 / 12.20
- Totals: mass 1.5e-4 / 18.7e-4 / 0.01 / 0.012; tau 3.23 / 9.76 / 16.1 / 31.09
- Density 2 g cm-3 used for all particles and mode 3 assumed spherical (Fig. 18 caption).

Derived [C]:
- Mode 3 share of total column cloud mass: 0.010 / 0.012 = about 83%.
- Mode 3 share of middle cloud mass: 0.004/0.0045 = 89%; lower cloud: 0.006/0.0064 = 94%.
- Mode 3 share of total cloud optical depth: 16.1/31.09 = 52%. KH1980 text: mode 3 is 59 to 70% of total cross section in the middle cloud and 80% in the lower cloud. [V]
- Column-averaged mode 3 mass loading: middle cloud 0.004 g cm-2 over 6 km = about 6.7 mg m-3; lower cloud 0.006 g cm-2 over 3 km = about 20 mg m-3.
- Per-particle mode 3 mass (spheres, rho 2): about 5.2e-10 g for the lower-cloud fit (D_g 7.2 um, sigma_g 1.29). So N = 10 cm-3 gives about 5.3 mg m-3 and N = 50 cm-3 gives about 26 mg m-3, consistent with Table 5 averages and Table 1 N, but not with the Table 4 N values (which give a peak of about 93 mg m-3 at 49 km).
- If mode 3 particles are 3:1 columns instead of spheres, KH1980 say the cross section drops by a factor of 1.5 and mass "by as much as a factor of 2" (p. 8049). [V]
- KH1980 Table 6 (Venus vs Earth): average mass loading 0.01 to 0.02 g m-3; maximum 0.1 to 0.2 g m-3; crystal number density 10 to 50 cm-3. [V]

Secondary restatements:
- Limaye et al. (2018) restate: total cloud column about 32 mg m-3 (12.5 km column), about 70% in the lower cloud (about 21 mg m-3), of which about 94% is mode 3 (about 20 mg m-3), diameter 8.0 +/- 2.5 um; middle cloud 24% of column mass. https://pmc.ncbi.nlm.nih.gov/articles/PMC6150942/ [V that Limaye states this; S as a primary value]
- Mogul et al. (2025) quote LCPS about 5 mg m-3 at about 51 km (citing KH1980 and Ragent et al. 1985), compared with their LNMS-derived total aerosol 6.8 +/- 0.5 mg m-3 in the middle/lower cloud. https://ntrs.nasa.gov/api/citations/20250009634/downloads/MWayJGRReanalysesReprint.pdf [V]

### 1.5 Other KH1980 numbers useful for a test [V]
- Nephelometer-derived refractive index in the lower cloud lower than H2SO4; KH1980 discuss adding imaginary index 1e-3 to 5e-3 to mode 3 (larger than 5 um) but note that at 10 um n_i = 1e-3 gives single scattering albedo 0.98, too low for Tomasko's LSFR results (Table 6 footnote area, p. 8055).
- Mode 3 refractive index "difficult to estimate"; m = 1.3 to 2.0 acceptable for some crystalline forms (p. 8049).
- Chlorine: Surkov (personal communication 1979) found about 2 mg m-3 Cl averaged over 63 to 46 km, about a factor of 10 less than the integrated LCPS mode 3 mass for the same column even with large aspect ratio (p. 8055).
- "Mode 3 correlates best with the nephelometer backscattering profile" (p. 8051); mode 3 structure in the lower cloud "correlates closely with the nephelometer [Ragent and Blamont, 1979]" (p. 8050).
- Conclusion 4 and summary: "Mode 3 in the middle and lower cloud regions is surely made up of crystalline, high aspect ratio particles" (p. 8057).

---

## 2. Critiques and consistency checks

### 2.1 Artifact or tail-of-mode-2 critiques
- Toon, O. B., Ragent, B., Colburn, D., Blamont, J., Cot, C. (1984), Large, solid particles in the clouds of Venus: Do they exist? Icarus 57(2), 143 to 160, doi:10.1016/0019-1035(84)90063-0. Abstract (NTRS 19840045314): LCPS sampling characteristics reviewed; "relatively small differences in interpreting the measurements of this instrument could produce systematic errors"; "all of the Pioneer Venus and Venera measurements can be understood if it is assumed that the large particles observed by the LCPS form the tail of the mode 2, H2SO4 size distribution." NTRS API: https://ntrs.nasa.gov/api/citations/search?q=Mode%203%20Venus%20cloud%20particles (record 19840045314). [V abstract only]
  - Mechanism as described by McGouldrick (2017): a possible mismatch in calibration between detector ranges would size the largest particles slightly too large; shifting them smaller turns mode 3 into a large-radius tail of mode 2. [V for McGouldrick's statement]
- Knollenberg, R. G. (1984), A reexamination of the evidence for large, solid particles in the clouds of Venus, Icarus 57, 161 onward (same issue). Reaffirms mode 3; per Petkowski et al. (2024) it reaffirms the third mode but the non-spherical, crystalline nature "remains uncertain and can only be resolved with new in situ measurements". https://www.sciencedirect.com/science/article/abs/pii/0019103584900642 (abstract not retrievable here, 403) [S]
- Esposito, L. W., Knollenberg, R. G., Marov, M. Ya., Toon, O. B., Turco, R. P. (1983), The clouds and hazes of Venus, in Venus (Hunten et al., eds.), Univ. Arizona Press, 484 to 564. Source of the standard mode table; Titov et al. (2018) reproduce it with the caveat "this terminology should be used with caution in representing other data sets". [V via Titov; S for the chapter itself]
- Esposito et al. (1997), Venus II chapter: Titov et al. (2018) cite it for "the controversy whether large particles form a separate mode or they are just a tail of the mode 2 is still not resolved". [V via Titov]
- James, E. P., Toon, O. B., Schubert, G. (1997), A numerical microphysical model of the condensational Venus cloud, Icarus 129(1), 147 to 171. Cited (with Toon 1984 and Zasova et al. 1996) for mode 3 as a tail of liquid mode 2 after calibration errors. [S]
- Titov, D. V., Ignatiev, N. I., McGouldrick, K., Wilquet, V., Wilson, C. F. (2018), Clouds and hazes of Venus, Space Sci. Rev. 214:126. Mode radii: 0.15 to 0.2 um (mode 1), 1 to 1.25 um (mode 2), 3.5 to 4.0 um (mode 3); "The existence of a separate mode 3 of large particles is still a controversy." Also: presence of mode 3 and particles with r > 5 um "was not confirmed by the particle size spectrometers onboard Vega descent probes (Zasova et al. 1996)". Open copy: https://ora.ox.ac.uk/objects/uuid:8b6555b8-41b1-4d29-a949-7a805020fcc4 ; ADS https://ui.adsabs.harvard.edu/abs/2018SSRv..214..126T [V]
- Young, A. T. (1983), Venus cloud microphysics, Icarus 56: sulfur-coated drops are immune to coalescence, "this sets a limit to growth that may explain 'Mode 3' particles"; sulfur coating "probably responsible for the anomalously low refractive indices derived from entry-probe nephelometer data". NTRS 19840037455, https://ntrs.nasa.gov/citations/19840037455 [V abstract]
- Gao, P. et al. (2014), CARMA modelling of upper haze (SPICAV/SOIR): cited by Woitke et al. (2025) as further support for "non-existence" of mode 3 (bimodal distribution where mode 3 is a grown mode 2). Note: Gao 2014 concerns the upper haze, so this support is indirect. [S]
- Woitke, P. et al. (2025), Prediction of sulphate hazes in the lower Venus atmosphere, arXiv:2508.20790: summarizes the debate; finds that surface-derived particles larger than about 1 um stay below about 10 km, "indicating that the larger, so-called mode 3 particles, if they exist, cannot originate from the surface." https://arxiv.org/pdf/2508.20790 [V]
- Karyu, H. et al. (2026, arXiv:2612.16500, posted 10 Dec 2026), Origin of Venus' clouds investigated with a cloud microphysics model: liquid mode 3 (about 4 um radius) appears only between 48 and 57 km where eddy diffusion, sedimentation and condensation compete; solid S8 particles reach about 1 cm-3 above 2 um, and they propose the PV high-aspect-ratio crystals "could be composed of solid sulfur allotropes". https://arxiv.org/pdf/2612.16500 [V; preprint, not peer reviewed]
- Gillmann et al. (2024), Venus review, arXiv:2404.07669: mode 3 "non-spherical larger particles with a mean radius between 3.0 and 4.0 um ... existence of this mode is controversial". https://arxiv.org/pdf/2404.07669 [V]
- No dedicated 2015 to 2026 reanalysis of the raw LCPS counts was found. Mogul et al. (2025, JGR Planets 10.1029/2024JE008582) re-analysed LNMS and LGC and "considered" LCPS, nephelometer and LIR for altitude scales and comparison, not a mode 3 re-derivation. [V]

### 2.2 Consistency with other in situ instruments
- PV Large Probe nephelometer (LN) and small probe nephelometers (SN, Day/Night/North): Ragent and Blamont (1980, JGR 85, 8089) and Ragent et al. (1985, Adv. Space Res. 5(11), 85). KH1980 report mode 3 correlates best with LN backscatter; layering is seen on all four probes, so KH1980 infer mode 3 is "planetary in its distribution" (p. 8056). [V for KH1980 statements; S for the Ragent papers]
- Refractive index at 49 km from the PV nephelometer: 1.32 +/- 0.03 assuming spheres (Knollenberg et al. 1980; Ragent and Blamont 1979), lower than any plausible H2SO4 solution, explained by non-sphericity or non-acid composition. Stated in Petkowski et al. (2024). [V that Petkowski states it; S as a primary value]
- Pollack et al. (1980): LCPS mode 3 N needed to be reduced by about 3x to match nephelometer backscatter (via McGouldrick 2017). This is the main quantitative inconsistency on record. [S]
- SNFR on the small probes is the Net Flux Radiometer, not a particle instrument. It constrains net radiative flux and hence cloud absorption/heating; not a direct mode 3 test. Data in PDS (section 3). [V for instrument identity]
- LSFR (Tomasko et al.): KH1980 use LSFR to rule out mode 3 imaginary index of 1e-3 at 10 um (single scattering albedo too low). [V for KH1980 statement]
- Venera 9 and 10 nephelometers (Marov et al. 1980, Icarus 44; Marov, Lystsev et al.): layers II and III "at least bimodal", consistent with H2SO4 droplets; mean volume scattering coefficient about 2e-5 cm-1. Venera nephelometry gave less conclusive modality than PV, and Petkowski et al. (2024, Table) note mode 3 "is not supported by Venera nephelometer measurements". [S]
- Vega 1 and 2 (1985): ISAV-A optical particle spectrometer (Moshkin et al. 1986; Gnedykh et al. 1987) detected very few particles with r > 2.5 um and did not confirm mode 3 (Titov et al. 2018). McGouldrick (2017): Vega-1 showed a single mode 1 with a tail to micron sizes, Vega-2 bimodal without mode 3, but Vega-2 did detect mode 3-sized particles near 60 km. Zhulanov, Mukhin and Nenarokov (1986) photoelectric aerosol counter: D about 0.4 um concentrations up to 190 cm-3 (layer B), 10 cm-3 (C), 130 cm-3 (D), consistent with PV and Venera 9/10 (NTRS 19860021146). Lower size resolution than LCPS. [V for the cited review texts and NTRS abstract]
- Vega in situ chemistry: H2SO4 about 0.4 to 1 mg m-3 by reaction gas chromatography; sulfate >= 2 mg m-3 by pyrolysis mass spectrometry (Vega 1); bulk Fe 0.2 +/- 0.1 mg m-3 by XRF (as summarized by Mogul et al. 2025). These total masses are small compared with the 20 mg m-3 mode 3 average for the lower cloud claimed by LCPS. [V for Mogul's summary]

### 2.3 Remote sensing consistency
- Galileo NIMS (Carlson et al. 1993; Grinspoon et al. 1993): the 1.74/2.30 um nightside radiance correlation splits into five branches interpreted as different mode 2' to mode 3 mixes, from nearly pure mode 2' to almost wholly mode 3; tau(1 um) 25 to 40. NTRS 19950043559. Model dependent; supports variable large-particle content in the deep cloud, not specifically solids. [V abstract]
- Venus Express VIRTIS-M-IR: Wilson et al. (2008), Barstow et al. (2012, Icarus), Haus et al. (2013, 2014, 2016) retrieve mode 2' and mode 3 abundance factors from nightside windows; polar and collar regions show anomalous (larger or compositionally different) deep-cloud particles; higher acidity near the polar collar. Titov et al. (2018) summary. [S for individual numbers; V for Titov summary]
- Akatsuki IR1/IR2 phase curves: Satoh et al. (2015) needed micron particles up to 75 km and "large mode 3 particles in the upper cloud" to fit low phase angles (via Titov 2018). [V via Titov]
- Venus Express VeRa and other radio occultations: sensitive to H2SO4 vapour and SO2 below the clouds, not directly to particle size. Liquid cloud absorption is small at S and X band (section 4). The older PV radio occultation analysis (Cimino 1982, section 4.3) found that pure liquid droplets cannot simultaneously fit the observed wavelength dependence and probe mass content, and preferred a non-absorbing core with an acid shell (q = core/total radius = 0.98). That is a radio-based hint for composite (solid-core) cloud particles. [S]

### 2.4 Crystalline / non-spherical interpretation
- KH1980: range 2/range 3 response anomaly requires asymmetric particles of aspect ratio at least 3:1 (columns, needles, thin plates; also open dendritic forms). Crystal distribution has fewer small, more large particles; cross section down 1.5x, mass down up to 2x (p. 8049, Fig. 15). [V]
- Alternative explanations for the same anomaly: range-to-range calibration offsets (Toon et al. 1984), coincidence/overlap of two or more shadows in the OAS (Petkowski et al. 2024), sulfur-coated drops (Young 1983). [V for statements as quoted]
- Note: Petkowski et al. (2024) say the "Pioneer Venus Optical Array Spectrometer (OAS) (Esposito et al. 1983) also support[s] non-spherical particles", as if a separate instrument. The OAS is the imaging part of the LCPS itself (NSSDCA 1978-078D-03), so this is not independent confirmation. [V]

---

## 3. LCPS data availability (tested with curl 2026-12-16)

Bottom line: no LCPS data set (raw counts or size distributions) is archived at PDS or NSSDCA. Only a PDS4 context product exists. The only route to "data" is digitizing KH1980 Tables 4 and 5 and Figures 11, 12, 16 to 18 (and Knollenberg and Hunten 1979, Science 205, 70; Knollenberg 1984).

Downloads were saved to /tmp/claude-0/s/021007630995/scratchpad/dl_lcps/ (HTML/JSON only; nothing executed).

| Item | ID | URL | Result |
|---|---|---|---|
| NSSDCA LCPS experiment page | 1978-078D-03 | https://nssdc.gsfc.nasa.gov/nmc/experiment/display.action?id=1978-078D-03 | HTTP 200; PI R. G. Knollenberg; lists PDS context URN |
| NSSDCA data collection query for LCPS | none | https://nssdc.gsfc.nasa.gov/nmc/dataset/query.action?spacecraftName=Pioneer+Venus+Large+Probe&experimentName=Cloud+Particle+Size+Spectrometer+%28LCPS%29 | HTTP 200, "There were no data collections returned." |
| NSSDCA all Large Probe collections | 28 entries | https://nssdc.gsfc.nasa.gov/nmc/dataset/query.action?spacecraftName=Pioneer+Venus+Large+Probe | HTTP 200; none for LCPS (SED, LNMS, LGC, LIR, LSFR, nephelometer, DLBI, MPRO only) |
| PDS4 LCPS context product | urn:nasa:pds:context:instrument:pvmp.lp.lcps::1.2 | https://pds.nasa.gov/api/search/1/products/urn:nasa:pds:context:instrument:pvmp.lp.lcps ; label https://pds.nasa.gov/data/pds4/context-pds4/instrument/pvmp.lp.lcps_1.2.xml | HTTP 200; context only (updated 2025-12-24) |
| PDS API: products referencing LCPS | none | https://pds.nasa.gov/api/search/1/products?q=ref_lid_instrument%20eq%20%22urn:nasa:pds:context:instrument:pvmp.lp.lcps%22 | HTTP 200, 2 hits, both context (mission, Large Probe host), no data |
| PDS Atmospheres PV instrument page | n/a | https://pds-atmospheres.nmsu.edu/data_and_services/atmospheres_data/PIONEER_Venus/pioneer_ins.html | HTTP 200; text: "No data is listed for BNMS, BIMS, LMNS LCPS and MWIN" |

Related archived data useful for a consistency test (all HTTP 200 on retry; the NMSU server intermittently returned empty replies):
- PV Special Events Data bundle (PDS4) urn:nasa:pds:pv_sed::1.0, NSSDCA PSPA-01173, https://pds-atmospheres.nmsu.edu/PDS/data/PDS4/pv_sed_bundle/ ; derived from NSSDCA PSPA-00034 (original SED).
- Nephelometer collection urn:nasa:pds:pv_sed:data_neph::1.0, NSSDCA PSPA-01179, https://pds-atmospheres.nmsu.edu/PDS/data/PDS4/pv_sed_bundle/data_neph/ . Files: ln_backscatter.csv (90 KB), ln_backscatter_angular_weighting.csv, ln_background_uv.csv, ln_background_vis.csv, ln_background_uv_vis_h_units.csv, ln_temperature.csv, and the same set for sn_day, sn_night, sn_north.
- Small probe net flux radiometers urn:nasa:pds:pv_sed:data_snfr, https://pds-atmospheres.nmsu.edu/PDS/data/PDS4/pv_sed_bundle/data_snfr/ (snfr_day/night/north_net_flux.csv plus descriptions).
- LSFR urn:nasa:pds:pv_sed:data_lsfr, NSSDCA PSPA-01178, https://pds-atmospheres.nmsu.edu/PDS/data/PDS4/pv_sed_bundle/data_lsfr/ (empty reply on first try, directory listing at bundle root shows it exists).
- Documents: https://pds-atmospheres.nmsu.edu/PDS/data/PDS4/pv_sed_bundle/document/ (bundle_user_guide.pdf, pspa00034.pdf, pspa00034_errata.txt, pspa00034_vs_pds_file_list.pdf).
- LNMS gas sampling bundle: NSSDCA PSPA-01225 to 01229 (used by Mogul et al. 2025).

Suggested test with archived data [S]: forward-model LN backscatter (and its angular weighting file) at 47.5 to 57 km from the KH1980 Table 4 modes with (a) full mode 3, (b) mode 3 divided by 3 (Pollack 1980), (c) mode 3 replaced by a mode 2 tail, for spheres and for 3:1 columns, and compare with ln_backscatter.csv. The small probe SN files test planet-wide presence.

---

## 4. Microwave properties of liquid H2SO4 and Venus cloud absorption at S and X band

### 4.1 Laboratory dielectric measurements
- Fahd, A. K. and Steffes, P. G. (1991), Laboratory measurement of the millimeter wave properties of liquid sulfuric acid (H2SO4), J. Geophys. Res. 96(E2), 17,471 to 17,476. Measured at 30 to 40 GHz and 90 to 100 GHz (85% and 99% solutions; Ka and W band). Abstract: https://planetary.ece.gatech.edu/h2so4fahd.htm . Fahd (1992) PhD thesis, Georgia Tech: https://ui.adsabs.harvard.edu/abs/1992PhDT.........2F/abstract . No S or X band measurements in these. [V abstract]
- Cole-Cole fit parameters (from Fahd and Steffes 1991 as tabulated by Akins et al. 2023, PSJ, Table 2; arXiv:2304.02006, https://arxiv.org/html/2304.02006 ; https://iopscience.iop.org/article/10.3847/PSJ/accae3): [V]
  - 85 wt%: eps_inf = 3.393 +/- 0.290; tau = (1.78 +/- 0.02) x 1e-11 s; a = 0.113 +/- 0.0046
  - 99 wt%: eps_inf = 2.319 +/- 0.065; tau = (2.576 +/- 0.04) x 1e-10 s; a = 0.390 +/- 0.0020
  - Model: eps = eps_inf + (eps_s - eps_inf) / (1 + (j omega tau)^(1-a)). The static constant eps_s is NOT printed in Akins Table 2 (checked both arXiv and PSJ versions). It must be taken from Fahd and Steffes (1991) itself, which I could not access. Gillespie and Cole (1956, Trans. Faraday Soc. 52, 1325) give about 100 for anhydrous H2SO4 [S].
  - Absorption for Rayleigh particles: alpha (dB/km) = 246 M eps'' / (rho lambda [(eps' + 2)^2 + eps''^2]), M = aerosol mass per atmospheric volume, rho = liquid density in the same units, lambda in km (Akins et al. 2023 Eq. 22; my check: 246 = 18 pi x 4.343). [V]
  - Akins et al. note the fits are to Ka and W band data, and that Venus cloud acid may range 75 to 99 wt%. They assume scattering negligible for particles of tens of microns. [V]
- Kolodner, M. A. and Steffes, P. G. (1998), Icarus 132(1), 151 to 169: gaseous H2SO4 opacity in CO2 (gold-plated resonators), power-law expressions; Magellan sub-cloud H2SO4 vapour 10 to 14 ppm (equator), 3 to 7 ppm (67 deg), 6 to 10 ppm (88 deg). https://planetary.ece.gatech.edu/h2s041abst.htm [V abstract]. This is a vapour study, not a liquid permittivity study.
- Jenkins, J. M. and Steffes, P. G. (1991), Icarus, 13 cm absorptivity and H2SO4 profiles from PV Orbiter Season 10 occultations; Jenkins et al. (1994), Icarus, Magellan occultations. Both treat vapour as the main sub-cloud absorber. [S]
- Cimino, J. B. (1982), Caltech PhD thesis, The composition and vertical structure of the lower cloud deck of Venus (PV dual-frequency radio occultation): includes laboratory dielectric measurements of liquid H2SO4 at S and X band. Abstract (https://thesis.caltech.edu/7458/): gas is 10 to 20% of total absorption in the main cloud deck; H2SO4 vapour 60 to 100% at the bottom of the absorbing layer; clouds dominate at 1 to 3 bar; a pure liquid droplet model needs "several g/m3" and gives 1/lambda^2 wavelength dependence while the data show about 1/lambda^1.2 (and 1.35 cm emission needs 1/lambda^1.2 to 1/lambda^1.5); a non-absorbing dielectric core with acid shell, q = 0.98, matches probe mass contents and gives 1/lambda^1.0 to 1/lambda^1.4; absorption rises by more than 10x at high q. PDF https://thesis.library.caltech.edu/7458/1/Cimino-jb-1982.pdf (connection reset repeatedly, not read). [V abstract only; the numbers inside the thesis are not verified]
- Akins, A. B. and Steffes, P. G. (2020), Ka band opacity of H2SO4 vapour, Icarus: https://www.sciencedirect.com/science/article/abs/pii/S0019103520303043 [S]

### 4.2 Vapour opacity model at S and X band (Kolodner and Steffes 1998; Akins and Steffes 2020; as tabulated in Akins et al. 2023 Table 1) [V]
alpha = a1 p^a2 theta^a3 q (dB/km), p in atm, theta = 553/T, q volume mole fraction:
- S (2.26 GHz): a1 = 106.58 +/- 2.90, a2 = 1.333 +/- 0.02, a3 = 3.2 +/- 0.2
- X (8.39 GHz): a1 = 451.76 +/- 3.04, a2 = 1.283 +/- 0.005, a3 = 3.0 +/- 0.2
- Ka (32 GHz): a1 = 2586.66 +/- 421.64, a2 = 1.092 +/- 0.12, a3 = 3.0 +/- 0.2

Evaluated [C] (p, T rough VIRA values):
| Altitude | p (atm), T (K) | S band, 1 / 5 / 10 ppm (dB/km) | X band, 1 / 5 / 10 ppm (dB/km) |
|---|---|---|---|
| 50 km | 1.07, 350 | 0.0005 / 0.0025 / 0.0050 | 0.0019 / 0.0097 / 0.019 |
| 48 km | 1.35, 366 | 0.0006 / 0.0030 / 0.0060 | 0.0023 / 0.0115 / 0.023 |
| 45 km | 1.9, 390 | 0.0008 / 0.0038 / 0.0077 | 0.0029 / 0.0147 / 0.029 |
| 40 km | 3.0, 417 | 0.0011 / 0.0057 / 0.011 | 0.0043 / 0.022 / 0.043 |

Note: inside the cloud (above about 48 km) H2SO4 vapour is near saturation and typically well below 1 ppm at 50 to 55 km, so in-cloud vapour opacity is much smaller than the sub-cloud values. [S]

### 4.3 Liquid absorption per unit mass at S and X band [C, extrapolation, use with care]
Fahd and Steffes Cole-Cole parameters extrapolated down to 2.3 and 8.4 GHz with eps_s scanned (eps_s unknown here), rho = 1.8 g cm-3, Rayleigh formula above. Values are dB/km per g m-3 of liquid; multiply by 1e-3 for per mg m-3.

| Model | eps_s | eps at 2.3 GHz | alpha S (dB/km per g/m3) | eps at 8.4 GHz | alpha X | alpha Ka 32 GHz |
|---|---|---|---|---|---|---|
| 85 wt% | 20 | 18.0 - j4.1 | 0.010 | 12.1 - j6.9 | 0.108 | 0.83 |
| 85 wt% | 60 | 53.2 - j14.0 | 0.005 | 33.0 - j23.6 | 0.051 | 0.56 |
| 85 wt% | 100 | 88.5 - j23.8 | 0.003 | 54.0 - j40.4 | 0.032 | 0.38 |
| 99 wt% | 20 | 7.0 - j3.8 | 0.041 | 4.5 - j2.3 | 0.185 | 0.59 |
| 99 wt% | 60 | 17.7 - j12.3 | 0.024 | 9.5 - j7.5 | 0.153 | 0.80 |
| 99 wt% | 100 | 28.4 - j20.9 | 0.016 | 14.5 - j12.8 | 0.113 | 0.71 |

Caveats [S]:
- Ionic conduction is not in this Cole-Cole fit (it was fitted at 30 to 100 GHz). A conductivity of 10 S/m adds eps'' about 78 at 2.3 GHz and 21 at 8.4 GHz (1 S/m adds 7.8 and 2.1). Concentrated H2SO4 is a good ionic conductor, so true S band eps'' is probably higher than above, which, given the Rayleigh factor, may raise or lower alpha depending on eps'. Use measured S/X data (Cimino 1982) if obtainable.
- For orientation: Steffes (1985 NASA report NAGW-533, Fig. 5, https://ntrs.nasa.gov/api/citations/19850003652/downloads/19850003652.pdf) plots 13 cm opacities on a 0 to 0.005 dB/km axis including "liquid H2SO4 (100 mg per cubic meter in the 48 to 50 km altitude range)" next to 20 ppm gaseous H2SO4, which dominates 35 to 48 km. Exact liquid value not legible in text extraction. [V for caption]
- Cimino's statement that pure liquid needs "several g/m3" to produce observed in-cloud S band absorption is consistent with per-mass values of order 0.003 to 0.04 dB/km per g/m3 above if observed absorptivity is of order 0.01 dB/km. [C, order of magnitude only]

Implication for a mode 3 mass test [C]:
- If mode 3 were liquid acid at the KH1980 lower-cloud average of 20 mg m-3: S band 0.00006 to 0.0008 dB/km; X band 0.0006 to 0.004 dB/km; Ka 0.008 to 0.017 dB/km. Compare sub-cloud vapour 0.0025 to 0.006 dB/km (S) and 0.01 to 0.02 dB/km (X) at 5 to 10 ppm. At S and X band, even a fully liquid mode 3 is at most about 5 to 20% of typical vapour opacity, so S/X occultations alone cannot confirm or reject the LCPS mode 3 mass. X/Ka dual band (EnVision, VERITAS) has better leverage: Akins et al. (2023) simulate retrieval uncertainties of about 10 mg m-3 for cloud aerosol bulk density (abstract says "of the order of ... 10 mg/m3 for H2SO4 aerosol"; average 1-sigma 18 mg m-3 in one test set). That is comparable to the mode 3 average itself. [V for Akins numbers]
- A solid (non-absorbing) mode 3 would contribute almost nothing at S/X unless it carries an acid shell; Cimino's core-shell result shows a thin acid shell on a solid core can raise absorption by more than 10x relative to the same acid mass in pure droplets. This is a possible radio discriminant between "crystal + acid coating" and "pure acid" mode 3. [S]

---

## 5. Composition proposals for mode 3

| Proposal | Key references | Notes |
|---|---|---|
| Pure H2SO4 droplets (tail of mode 2) | Toon et al. 1984 (Icarus 57, 143); James, Toon and Schubert 1997 (Icarus 129, 147); Zasova et al. 1996; Esposito et al. 1983, 1997 | Explains PV and Venera optics without solids (Toon abstract) [V]. Karyu et al. 2026 model reproduces a liquid 4 um mode between 48 and 57 km [V]. |
| Crystalline sulfates or chlorides, high aspect ratio | Knollenberg and Hunten 1980; Knollenberg 1984 | KH1980 candidates: crystalline sulfate hydrates; FeCl3 (and hydrate), AlCl3, NH4Cl; "If chlorine turns out to be a measurement artifact, then sulfates are the preferred choice. Compounds with both sulfur and chlorine may also exist." Problem: hydrates too volatile, anhydrides too involatile (p. 8055) [V]. |
| Ferric chloride | KH1980; Zasova et al. 1981 and Krasnopolsky 1985, 2017 (FeCl3 as UV absorber, vapour from surface) | Chlorine from Venera/Vega XRF (Surkov, Andreichikov 1987). Mogul et al. 2025 note Krasnopolsky's FeCl3 vapour hypothesis is uncertain and that iron oxides, not chlorides, are stable at the surface (Zolotov 2021) [V]. |
| Ferric sulfate and other hydrated sulfates (mixed salts) | Mogul, Zolotov, Way, Limaye 2025, JGR Planets, doi:10.1029/2024JE008582 | LNMS/LGC reanalysis: aerosol about 62 wt% H2O (from hydrates), about 22 wt% H2SO4 (1.5 mg m-3), about 16 wt% ferric sulfate (1.1 mg m-3); total 6.8 +/- 0.5 mg m-3; source likely cosmic dust. Mentions KH1980 sulfates for mode 3 [V]. |
| Hydroxide/mineral salts from dust neutralization | Rimmer et al. 2021 (Planet. Sci. J., hydroxide salts) | Salt formation alters droplets away from pure acid (via Petkowski 2024) [S]. |
| Ammonium salts (semisolid, partly neutralized) | Bains et al. 2021, PNAS (production of ammonia), arXiv:2112.10850; Mogul et al. 2021a, Astrobiology 21(10), 1237 (refractive index reanalysis suggests NH4HSO4) | In Bains model all H2SO4 in mode 3 reacts with NH3 to ammonium sulfate: solid or slurry, pH about -1 to 1 (via Petkowski 2024) [V for Petkowski's account]. |
| Elemental sulfur coats or solid S8 | Young 1983 (Icarus 56); Krasnopolsky 2016 (Icarus 274, 33, sulfur aerosol); Karyu et al. 2026 | Young: S-coated drops stop coalescing, may explain mode 3 and low nephelometer index [V abstract]. Karyu: solid S allotropes as the high-aspect-ratio crystals [V]. |
| Crystals coated with acid / core-shell | Grinspoon et al. 1993; Carlson et al. 1993; Cimino 1982 (radio, q = 0.98) | [S] |
| Biological (cells, cell aggregates, sulfur-coated microbes) | Grinspoon 1997 (Venus Revealed); Schulze-Makuch et al. 2004 (Astrobiology, sulfur-based survival strategy); Limaye et al. 2018 (Astrobiology 18(9), 1181, doi:10.1089/ast.2017.1783); Seager et al. 2021 (Astrobiology 21(10), 1206, life cycle); Bains et al. 2021; Petkowski et al. 2024 | Limaye 2018: mode 3 about 8.0 +/- 2.5 um carries about 94% of lower-cloud mass (about 20 mg m-3), sizes comparable to terrestrial bacteria; lower-cloud LCPS extinction 500 to 5000 cm2 g-1 at 600 nm vs about 2e5 cm2 g-1 for chlorophyll a; notes Grinspoon's suggestion that irregular mode 3 particles might be "creatures" [V]. Schulze-Makuch 2004: mode 3 as microbes coated in elemental sulfur (via Woitke 2025) [S]. |

Petkowski et al. (2024): Petkowski, J. J., Seager, S., Grinspoon, D. H., Bains, W., Ranjan, S., Rimmer, P. B., Buchanan, W. P., Agrawal, R., Mogul, R., Carr, C. E., Astrobiological potential of Venus atmosphere chemical anomalies and other unexplained cloud properties, arXiv:2401.04708 (journal version Astrobiology 2024 [S, venue not verified here]). Section 3.2 "Mode 3 Particle Composition": mode 3 (> 7 um diameter) composition unknown; non-spherical means not liquid; nephelometer index 1.32 +/- 0.03 at 49 km; lists the artifact/tail critiques and Knollenberg 1984 reaffirmation; calls for in situ measurement of shape, pH and NH3/O2. https://arxiv.org/pdf/2401.04708 [V]

Venus Life Finder mission study (Seager et al. 2022, arXiv:2112.05153) and the Autofluorescence Nephelometer concept (Baumgardner et al. 2022, arXiv:2209.02054) target mode 3 shape and composition directly. [S]

---

## 6. Key numbers for a quantitative test (summary)

- Mode 3 size: D_g 7.2 to 7.4 um (r_g 3.6 to 3.7 um), sigma_g 1.25 to 1.29, r_eff about 4.2 um [V/C].
- Altitude: present about 56.2 to 47.75 km; nearly absent 50.6 to 49.7 km (Tml transition); peak at 49.25 to 48.75 km [V].
- N: Table 1 averages 10 cm-3 (middle), 50 cm-3 (lower); Table 4 values 14 to 50 (middle), 33 to 177 (lower) [V].
- Mass: column averages 6.7 mg m-3 (middle) and 20 mg m-3 (lower) from Table 5 [C]; Table 4 implies 8 to 26 (middle) and 17 to 93 mg m-3 (lower) [C]; Table 6 max 0.1 to 0.2 g m-3 [V].
- Share: 83% of total column cloud mass, 89% (middle) and 94% (lower) of regional mass, 52% of total optical depth, 59 to 70% (middle) and 80% (lower) of cross section [V/C].
- Pollack et al. 1980 nephelometer reconciliation: mode 3 N / 3 [S].
- Non-sphericity evidence: range 2/range 3 ratio 5 vs about 0.67 expected for spheres; aspect ratio >= 3:1 needed [V].
- Microwave: liquid H2SO4 roughly 0.003 to 0.04 dB/km per g m-3 at S band and 0.03 to 0.19 at X band (Cole-Cole extrapolation, eps_s unknown, conduction ignored) [C]; vapour 0.0025 to 0.006 dB/km (S) and 0.01 to 0.02 dB/km (X) at 5 to 10 ppm near 45 to 50 km [C from published fits].
- Data: no LCPS archive at PDS or NSSDCA; nephelometer (LN, SN) and SNFR/LSFR data are in PDS4 pv_sed_bundle [V].

## 7. Open items
- Obtain Fahd and Steffes (1991) eps_s values and Cimino (1982) S/X permittivities (thesis PDF connection reset repeatedly from this environment).
- Read Toon et al. 1984 and Knollenberg 1984 full text (Icarus 57) for the specific calibration offsets proposed.
- Read Pollack et al. 1980 (JGR 85) for the factor-of-3 derivation and Ragent et al. 1985 for the mass loading table.
- Digitize KH1980 Figs. 11, 12 (size spectra at 54.2 and 49.0 km) and Fig. 18 (mass partition profile) as the only available LCPS "data".
