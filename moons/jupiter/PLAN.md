# Jupiter system: plan and candidates

Status: **first tests run on 2027-01-02.** The JWST plume test passed its Enceladus control and set a Europa limit of about 130 kg/s; the band test failed its controls, so no organic result. See [`jwst_europa/NOTES.md`](jwst_europa/NOTES.md). The Io ALMA control and ranks 3 to 7 not started.

Moons in scope: Europa, Io (lifeless control), Ganymede and Callisto (controls).

Source: [the research report](../../reports/Jupiter%20and%20Saturn%20moon%20plume%20signatures.md), section "Ranked candidates: Jupiter system", and its notes in [`research_notes/Jupiter and Saturn moon plume signatures/`](../../research_notes/Jupiter%20and%20Saturn%20moon%20plume%20signatures/). Items marked [PK], [KB] or [not fetched] are unverified citations or programme IDs: check each one before a test depends on it.

## First steps

1. **Io control (rank 0).** Query the ALMA archive for the 8 Io dates from 2012 to 2018 listed by Redwing 2022. Reduce with CASA using the attached ephemeris tables, then recover the published SO2, SO, NaCl and KCl columns. The rate at which the candidate-flagging code fires on Io is the Jupiter false-positive rate.
2. **Europa Tara Regio (rank 1).** Pull the JWST NIRSpec IFU cube of 23 Nov 2022 from MAST. Verify the programme ID first (GTO 1250 is unverified). Refit for reduced organics, CO, OCS and H2O2 with PSG, using the Ganymede and Callisto cubes as controls.
3. **Europa plume retest (rank 2).** Write the pre-registration before touching the HST, Keck and Subaru data: an independent disk-centring model, off-limb nulls and a joint duty-cycle limit.

## Rules before any test runs

These carry over from the Venus work (see [`../README.md`](../README.md)):

1. **Controls first.** The rank 0 rows run first. The pipeline does not touch ranks 1 and up until it recovers the controls at their published strength.
2. **Pre-register each test.** Before downloading data, commit a `PREREGISTRATION.md` in the test's folder: data, baseline recipe, statistic, null positions, threshold, look-elsewhere trial set. Use [`jcmt_phosphine/PREREGISTRATION.md`](../../jcmt_phosphine/PREREGISTRATION.md) as the template.
3. **Significance from the data.** Estimate noise from the same statistic at line-free positions, not from a Gaussian formula.
4. **Injection-recovery.** Inject synthetic signals into raw visibilities or raw spectra, before any baseline step.
5. **Detection rule.** At least two transitions of a species at consistent ratios, at the ephemeris velocity, in at least two independent epochs or instruments.

## Ranked candidates

Run the rank 0 controls first; the pipeline is not used on ranks 1 to 7 until it recovers the controls at published strength.

| Rank | Target | Signature | Dataset | Tool | Abiotic explanation to beat | Pass means | Fail means |
|---|---|---|---|---|---|---|---|
| 0 (control) | Io | SO2, SO, NaCl, KCl lines; SO 1.707 µm and [S I] emission; δ34S | ALMA, 8 dates 2012 to 2018 ([Redwing 2022](https://arxiv.org/abs/2209.12974)); JWST NIRSpec ERS 1373 [PK]; IRAM 30 m NaCl (Lellouch 2003) [PK] | CASA with ephemeris tables; CDMS/JPL lines; PSG or LIME; the same candidate-flagging code as ranks 1 to 7 | All of it: volcanism, photochemistry, electron impact, escape fractionation | Pipeline recovers published columns and isotope ratio; the rate at which it flags "candidates" on Io sets the Jupiter false-positive rate | Pipeline is miscalibrated or degenerate for sulfur species; stop and fix before ranks 1 to 7 |
| 1 | Europa, Tara and Powys Regio | Reduced organics (C-H stretch), CO, OCS, H2O2 co-located with interior CO2; 13CO2 refit | JWST NIRSpec IFU, 23 Nov 2022, MAST (GTO 1250 [PK]) | jwst pipeline with moving-target resampling; PSG surface and exosphere model; injection into the cube; Ganymede and Callisto cubes as controls | Radiolysis of CO2, H2O and S ice; irradiation of delivered organics; Iogenic sulfur (avoid trailing hemisphere) | Reduced carbon out of equilibrium with the 12 kg/s O2 source, confined to chaos terrain and absent on Ganymede and Callisto: interior organic supply, habitability evidence at CoLD 1 | Radiolytic suite only; sets an organic upper limit and confirms 12C/13C cannot discriminate at present S/N |
| 2 | Europa plume | H2O (and CO, CH3OH, CH4 fluorescence) in repeat epochs | HST/STIS archive (GO 13040, 13620, 13829 [PK]); Keck NIRSPEC 17 nights 2016 to 2017 (KOA); Subaru IRCS 2021; JWST Nov 2022 | Pre-registered joint limit; independent disk-centring model; PSG fluorescence with telluric model; off-limb and opposite-hemisphere null regions | Disk-centring error of 1 to 2 pixels; telluric water; single-epoch noise; H exosphere from surface ice | A detection repeated in independent epochs and instruments: plume exists and gas chemistry becomes testable | A combined duty-cycle and rate limit below 300 kg/s, registered as a prediction for Clipper MASPEX and SUDA in 2031 |
| 3 | Europa exosphere and surface | H2CO, CH3OH, HCN, H2S, HDO upper limits | ALMA Europa survey ([arXiv 2404.05525](https://arxiv.org/pdf/2404.05525.pdf)); ALMA calibrator scans | Blind, pre-registered multi-line search; SUBLIME or RADEX non-LTE; visibility-plane injection | Sputtered and radiolytic products; Iogenic S; line blends | A multi-line detection at the ephemeris velocity in two epochs: a first exosphere organic, needing a source budget | Tighter limits than H2CO below 0.016% of water; constrains plume organics before Clipper |
| 4 | Europa oxidant budget | O2 rate, H2O2, O2 against H corona | Juno JADE, UVS, 29 Sep 2022 (PDS PPI and Atmospheres [PK]); HST/STIS Lyman-alpha | SPICE geometry; pickup-ion model; comparison with Ganymede and Callisto O2 | Surface radiolysis alone | Oxidant flux pinned to about 12 kg/s with a documented uncertainty: the denominator for any ocean redox argument | A rate far from 12 kg/s would reopen the oxidant budget; either way this is habitability, not life |
| 5 | Europa E12 and E26 flybys | Field rotation, density spike, energetic-particle depletion read as plume crossings | Galileo MAG, PWS, EPD, PDS PPI | MHD plume model fitted alongside matched non-plume passes as nulls | Ordinary plasma variability; model dependence | Signatures stand out from every null pass: plume activity in 1997 to 2000 | Signatures sit inside null-pass variability: one-pass claims withdrawn from the evidence base |
| 6 | Ganymede and Callisto | Patchy CO2 gas; Callisto O2 excess; any organic line | JWST NIRSpec and MIRI; ALMA thermal maps and calibrator spectral windows ([Camarca 2025](https://arxiv.org/abs/2507.12671)) | PSG; blind ALMA line search with the Io-calibrated pipeline | Radiolysis plus crustal outgassing; models already miss Callisto O2 by 100 to 1,000 times | First published organic upper limits; a species present here too is removed from Europa's candidate list | Nothing found: confirms these as clean controls for Europa |
| 7 | Europa carbon isotopes | 12C/13C in CO2 ice below ± 19 | Same JWST cube, plus any later epoch | Injection-calibrated band fitting | Abiotic fractionation overlap (Higgins 2026) | Only a several-fold S/N gain would make the ratio informative | Expected: ratio stays uninformative; leave isotopes to future missions |

## Data and tools

- Reusable Venus code: [`alma_visibility_injection/`](../../alma_visibility_injection/) for injection into raw visibilities, [`jcmt_phosphine/`](../../jcmt_phosphine/) for null-position statistics.
- Abiotic floor for Europa: radiolysis of H2O, CO2 and sulfur ice, and Iogenic sulfur on the trailing hemisphere. Juno measured O2 production at about 12 kg/s (Szalay 2024).
- Missions: Europa Clipper arrives in 2030 and starts Europa flybys in 2031; JUICE arrives in 2031. Neither has returned moon data yet.

All branches, from the report:

| Branch | Data and archive | Query and reduction | Forward model | Main artifact to control |
|---|---|---|---|---|
| Millimetre and submillimetre | ALMA (Titan calibrators from 2012; Io 2012 to 2018; Callisto, Ganymede calibrators) via the [ALMA archive](https://almascience.org/aq); JCMT at [CADC](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/jcmt/), IRAM with [GILDAS](https://www.iram.fr/IRAMFR/GILDAS/), SMA, VLA and GBT at [NRAO](https://data.nrao.edu/) [not fetched] | TAP/ADQL on `ivoa.obscore` by `target_name`, not cone search; CASA with [`getephemtable`](https://casadocs.readthedocs.io/en/latest/api/tt/casatasks.data.getephemtable.html), ephemeris-attached fields, `uvcontsub` at order 0 to 1 | SUBLIME, LIME or RADEX for plumes; NEMESIS/archNEMESIS or PSG for Titan; PSG or LIME for Io [not fetched] | Polynomial baselines, wrong ephemeris smearing, Titan as its own flux standard |
| Line catalogues | [CDMS](https://cdms.astro.uni-koeln.de/), [JPL](https://spec.jpl.nasa.gov/), [HITRAN](https://hitran.org/), Splatalogue, LAMDA [not fetched] | astroquery `linelists.cdms`, `jplspec`, `splatalogue`, `lamda`; freeze each query as a versioned file | Not applicable | Blends: list all lines within the Doppler and velocity window; an unresolved blend is a non-detection |
| Infrared and ultraviolet | JWST (Europa, Io, Ganymede, Callisto, Enceladus program 1250, Titan), HST/STIS, Keck NIRSPEC at [KOA](https://koa.ipac.caltech.edu/), Subaru | `astroquery.mast` by target name; jwst pipeline with moving-target resampling; PypeIt or the NIRSPEC DRP [not fetched] | [PSG](https://psg.gsfc.nasa.gov/helpapi.php) fluorescence with telluric model, local install | Disk-centring and position systematics; telluric water |
| Neutral mass spectrometry | Cassini INMS L1A at [PDS PPI](https://pds-ppi.igpp.ucla.edu/search/?dataset=CO-S-INMS-3-L1A-U-V1.0), plume spectra DOI 10.17189/1519605 | PDS IDL library and calibration in [EXTRAS/SOFTWARE](https://pds-ppi.igpp.ucla.edu/data/CO-S-INMS-3-L1A-U-V1.0/EXTRAS/SOFTWARE/); [Teolis 2015](https://link.springer.com/article/10.1007%2Fs11214-014-0133-8) sensitivities; SPICE geometry | Fragmentation-matrix forward model (Venus LNMS code, Peter et al. library) | Titanium-wall H2 and wall chemistry; mass 28, 32 and 44 degeneracy |
| Dust mass spectrometry | Cassini CDA (PDS dataset IDs not verified); E5 fresh grains | Manual Type 1, 2, 3 classes; ML for triage only ([ADS](https://ui.adsabs.harvard.edu/abs/2022AGUFM.P32A..03N)) | Laboratory analogue spectra ([PMC10959401](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10959401/); [Klenner 2020](https://journals.sagepub.com/doi/10.1089/ast.2019.2188)) | Salinity suppression; impact-speed dependence |
| Fields and particles | Galileo MAG, PWS, EPD; Juno JADE, UVS, JIRAM at PDS PPI and Atmospheres [PK] | SPICE geometry; compare plume passes with matched null passes | MHD plume and pickup-ion models | One-pass, model-dependent inference |
