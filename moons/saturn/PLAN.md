# Saturn system: plan and candidates

Status: **first tests run on 2027-01-02.** Titan control passed; Enceladus H2, CO2 and CH4 reproduce Waite et al. 2017; the wall-made H2 term is measured. See [`inms_plume/NOTES.md`](inms_plume/NOTES.md). Ranks 2 to 7 not started.

Moons in scope: Enceladus, Titan (organic control), Dione and Rhea (radiolysis controls).

Source: [the research report](../../reports/Jupiter%20and%20Saturn%20moon%20plume%20signatures.md), section "Ranked candidates: Saturn system", and its notes in [`research_notes/Jupiter and Saturn moon plume signatures/`](../../research_notes/Jupiter%20and%20Saturn%20moon%20plume%20signatures/). Items marked [PK], [KB] or [not fetched] are unverified citations or programme IDs: check each one before a test depends on it.

## First steps

1. **Titan control (rank 0).** Re-reduce ALMA flux-calibrator scans of Titan from raw visibilities and recover HCN, HC3N, CH3CN and c-C3H2. Use line-to-continuum ratios, because Titan is its own flux standard. Run the same INMS fragmentation library on Titan INMS passes.
2. **Enceladus JWST control (rank 0).** Recover the H2O plume in JWST NIRSpec programme 1250 with PSG fluorescence.
3. **Enceladus redox budget (rank 1).** Fetch INMS L1A (PDS PPI, CO-S-INMS-3-L1A-U-V1.0; plume spectra DOI 10.17189/1519605). Adapt [`lnms_deconvolution/`](../../lnms_deconvolution/) with nuisance terms for titanium-wall H2, CO and CH4 regressed on flyby speed. Then compare abiotic, methanogen and fermenter plus methanogen models with the Affholder 2021 code.

## Rules before any test runs

These carry over from the Venus work (see [`../README.md`](../README.md)):

1. **Controls first.** The rank 0 rows run first. The pipeline does not touch ranks 1 and up until it recovers the controls at their published strength.
2. **Pre-register each test.** Before downloading data, commit a `PREREGISTRATION.md` in the test's folder: data, baseline recipe, statistic, null positions, threshold, look-elsewhere trial set. Use [`jcmt_phosphine/PREREGISTRATION.md`](../../jcmt_phosphine/PREREGISTRATION.md) as the template.
3. **Significance from the data.** Estimate noise from the same statistic at line-free positions, not from a Gaussian formula.
4. **Injection-recovery.** Inject synthetic signals into raw visibilities or raw spectra, before any baseline step.
5. **Detection rule.** At least two transitions of a species at consistent ratios, at the ephemeris velocity, in at least two independent epochs or instruments.

## Ranked candidates

Run the rank 0 controls first, with the Titan INMS control set against the same fragmentation library used for Enceladus.

| Rank | Target | Signature | Dataset | Tool | Abiotic explanation to beat | Pass means | Fail means |
|---|---|---|---|---|---|---|---|
| 0 (control) | Titan | Known nitriles (HCN, HC3N, CH3CN, c-C3H2) as positive controls; stacked search for heavier nitriles and isotopologues | ALMA flux-calibrator scans from 2012, re-reduced from raw visibilities ([Iino et al.](https://arxiv.org/pdf/2001.01484)); Cassini INMS Titan passes | CASA with ephemeris tables; NEMESIS or PSG; jackknife by epoch; Peter-style model averaging on Titan INMS | N2 and CH4 photochemistry; Titan is its own flux standard, so use line-to-continuum ratios | Pipeline recovers known lines; its "biotic" flag rate on Titan sets the organic-complexity false-positive rate; new species add prebiotic context | Known lines missed, or high flag rate: fix before Enceladus |
| 0 (control) | Enceladus JWST plume | H2O fluorescence to about 10,000 km; CO2 and CH4 limits | JWST NIRSpec GTO 1250, MAST ([Villanueva 2023](https://arxiv.org/abs/2305.18678)) | PSG fluorescence | Not applicable (positive control) | Recovers published plume strength (about 300 kg/s [PK]) | IR branch not ready for Europa rank 2 |
| 0 (control) | Dione and Rhea | O2 and CO2 exospheres | Cassini INMS and CAPS ([Teolis and Waite 2016](https://meetingorganizer.copernicus.org/EPSC-DPS2011/EPSC-DPS2011-1651.pdf)) | Same INMS deconvolution | Radiolysis only, seasonal adsorption | Empirical radiolysis O2:CO2 signature for comparison with Enceladus | Radiolysis baseline stays model-only |
| 1 | Enceladus plume gas | CH4 excess with H2 drawdown against CO2 | INMS CSN from E14, E17, E18 (DOI 10.17189/1519605) and OSNB from E21, PDS PPI | Joint refit with separate likelihoods per mode; titanium-wall H2, CO and CH4 as nuisance terms regressed on flyby speed; then Affholder GitLab model comparing abiotic, methanogen, and fermenter plus methanogen hypotheses | Serpentinization H2, Fischer-Tropsch-type CH4, primordial CH4, instrument-made H2, crustal vapour source (JWST Dec 2026) | CH4 excess survives all nuisance terms and the biotic model wins across a range of priors: CoLD 1 to 2, and a concrete case for CH4 isotopes | Abiotic model fits once artifacts and priors are honest: Enceladus stays a habitability result |
| 2 | Enceladus ice grains | Acetate and NH4+ at levels consistent with the gas fluxes | CDA Type 2 and 3 spectra, including E5 fresh grains (PDS IDs unverified); INMS NH3 | Laboratory analogue matching; injection of synthetic acetate-bearing spectra at the predicted level ([Nasreldine 2026](https://arxiv.org/abs/2610.13434)) | Hydrothermal CO2 reduction to acetate; primordial NH3 | Acetate and NH4+ at the predicted ratio: supports the community model, still not life | An upper limit below the prediction weakens or rules out the fermenter model |
| 3 | Enceladus fresh grains | Organic family and molecular weight distribution, esters, ethers, aromatics | CDA E5 ([Khawaja 2025](https://www.jpl.nasa.gov/news/nasa-cassini-study-finds-organics-fresh-from-ocean-of-enceladus/)) | Comparison with abiotic hydrothermal lab analogues; ML clustering for triage only | Hydrothermal organic synthesis | A distribution no abiotic analogue reproduces: a lead for SUDA-class follow-up | Matches abiotic analogues: organics stay prebiotic context |
| 4 | Enceladus plume gas | C2H6 plus C3H6 to CH4 ratio (about 0.15) | Peter 2024 posteriors, refit under rank 1 | Comparison with serpentinization and Fischer-Tropsch-type product distributions | Fischer-Tropsch-type synthesis; thermogenic alkanes | Ratio outside all abiotic distributions: supports a biological CH4 fraction | Ratio inside them, or C2H6 not robust (presence probability 0.70): no discrimination |
| 5 | Enceladus gas and grains | Reduced P (PH3, phosphite), H2S, DMS, CH3SH | INMS (PH3 below 0.002%, H2S below 0.003%); CDA (phosphite below detection) | Model averaging with these species added to the library; CDA peak search | Oxidized P from mineral dissolution; cometary and ISM DMS | Reduced P in a phosphate-rich ocean would be new and demand a source budget | Tighter limits; these stay off the candidate list |
| 6 | Enceladus grains | Fatty acid even/odd chain preference; amino acid abundance ranking | CDA high-mass spectra | Feasibility study against lab detection limits (below 10 ppb for some fatty acids) | Smooth, parity-free abiotic chain distributions; Gly > Ala abiotic ranking | A parity or ranking signal above the lab-calibrated threshold would be the strongest archival lead of all | Expected: CDA cannot resolve it; defines SUDA targets |
| 7 | Titan upper atmosphere | New nitriles, cyclic species, 15N and 13C isotopologues | Full stacked ALMA calibrator corpus, Cycles 0 onward | Stacking and jackknife by epoch; multi-line rule | N2 and CH4 photochemistry | New prebiotic species for Dragonfly (launch July 2028) | Tighter limits for photochemical models |

## Data and tools

- Reusable Venus code: [`lnms_deconvolution/`](../../lnms_deconvolution/) for mass-spectrometer deconvolution and model comparison, [`alma_visibility_injection/`](../../alma_visibility_injection/) for Titan.
- Abiotic floor for Enceladus: serpentinization H2, Fischer-Tropsch-type CH4, primordial CH4, H2 made on the instrument's titanium walls, and vapour from the ice shell rather than the ocean (JWST, Dec 2026, not yet peer reviewed).
- Missions: Dragonfly launches no earlier than July 2028; an ESA Enceladus orbiter and lander is in study (launch about 2042, if funded).

All branches, from the report:

| Branch | Data and archive | Query and reduction | Forward model | Main artifact to control |
|---|---|---|---|---|
| Millimetre and submillimetre | ALMA (Titan calibrators from 2012; Io 2012 to 2018; Callisto, Ganymede calibrators) via the [ALMA archive](https://almascience.org/aq); JCMT at [CADC](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/jcmt/), IRAM with [GILDAS](https://www.iram.fr/IRAMFR/GILDAS/), SMA, VLA and GBT at [NRAO](https://data.nrao.edu/) [not fetched] | TAP/ADQL on `ivoa.obscore` by `target_name`, not cone search; CASA with [`getephemtable`](https://casadocs.readthedocs.io/en/latest/api/tt/casatasks.data.getephemtable.html), ephemeris-attached fields, `uvcontsub` at order 0 to 1 | SUBLIME, LIME or RADEX for plumes; NEMESIS/archNEMESIS or PSG for Titan; PSG or LIME for Io [not fetched] | Polynomial baselines, wrong ephemeris smearing, Titan as its own flux standard |
| Line catalogues | [CDMS](https://cdms.astro.uni-koeln.de/), [JPL](https://spec.jpl.nasa.gov/), [HITRAN](https://hitran.org/), Splatalogue, LAMDA [not fetched] | astroquery `linelists.cdms`, `jplspec`, `splatalogue`, `lamda`; freeze each query as a versioned file | Not applicable | Blends: list all lines within the Doppler and velocity window; an unresolved blend is a non-detection |
| Infrared and ultraviolet | JWST (Europa, Io, Ganymede, Callisto, Enceladus program 1250, Titan), HST/STIS, Keck NIRSPEC at [KOA](https://koa.ipac.caltech.edu/), Subaru | `astroquery.mast` by target name; jwst pipeline with moving-target resampling; PypeIt or the NIRSPEC DRP [not fetched] | [PSG](https://psg.gsfc.nasa.gov/helpapi.php) fluorescence with telluric model, local install | Disk-centring and position systematics; telluric water |
| Neutral mass spectrometry | Cassini INMS L1A at [PDS PPI](https://pds-ppi.igpp.ucla.edu/search/?dataset=CO-S-INMS-3-L1A-U-V1.0), plume spectra DOI 10.17189/1519605 | PDS IDL library and calibration in [EXTRAS/SOFTWARE](https://pds-ppi.igpp.ucla.edu/data/CO-S-INMS-3-L1A-U-V1.0/EXTRAS/SOFTWARE/); [Teolis 2015](https://link.springer.com/article/10.1007%2Fs11214-014-0133-8) sensitivities; SPICE geometry | Fragmentation-matrix forward model (Venus LNMS code, Peter et al. library) | Titanium-wall H2 and wall chemistry; mass 28, 32 and 44 degeneracy |
| Dust mass spectrometry | Cassini CDA (PDS dataset IDs not verified); E5 fresh grains | Manual Type 1, 2, 3 classes; ML for triage only ([ADS](https://ui.adsabs.harvard.edu/abs/2022AGUFM.P32A..03N)) | Laboratory analogue spectra ([PMC10959401](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10959401/); [Klenner 2020](https://journals.sagepub.com/doi/10.1089/ast.2019.2188)) | Salinity suppression; impact-speed dependence |
| Fields and particles | Galileo MAG, PWS, EPD; Juno JADE, UVS, JIRAM at PDS PPI and Atmospheres [PK] | SPICE geometry; compare plume passes with matched null passes | MHD plume and pickup-ion models | One-pass, model-dependent inference |
