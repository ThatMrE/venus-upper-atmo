# Moons of Jupiter and Saturn: plume and upper-atmosphere method

This folder extends the Venus method to the plumes and thin atmospheres of the moons of Jupiter and Saturn. The first tests ran on 2027-01-02: see the results table below.

| Folder | Moons | Start with |
|---|---|---|
| [`jupiter/`](jupiter/PLAN.md) | Europa, Io, Ganymede, Callisto | Io as a control, then organics at Europa's Tara Regio in JWST data |
| [`saturn/`](saturn/PLAN.md) | Enceladus, Titan, Dione, Rhea | Titan and the JWST Enceladus plume as controls, then the Enceladus H2, CO2 and CH4 budget in Cassini INMS data |

## First results (2027-01-02)

| Test | Result |
|---|---|
| Titan INMS control | Pass: CH4/N2 2.5% |
| Enceladus plume H2, CO2, CH4 (Cassini INMS, E21) | 1.34%, 0.26%, 0.33% of H2O: all overlap Waite et al. 2017 |
| Instrument-made H2 | Closed source reads about 6 times the open-source H2 in the same pass |
| Methanogenesis affinity | 47 to 126 kJ/mol: energy for life, not evidence of it |
| Methanogen vs abiotic models (Affholder et al. 2021 tables) | Our ratios still favour methanogens (38 of 38 matches); with more rock-made methane allowed, 62% |
| Enceladus plume water (JWST control) | Pass: SNR 19 |
| Europa plume water (JWST, 23 Nov 2022) | Not seen: below about 130 kg/s |
| Propene in INMS, per-flyby posteriors (S6) | Not calibrated: BF 34 (E14) and 59 (E18), joint sum above all nulls, but the Titan and coverage controls failed. See [NOTES](saturn/inms_plume/NOTES.md#s6-per-flyby-posteriors-for-propene-amendments-7-to-10) |
| Europa surface organics (JWST bands) | No result: two versions of the band test both failed their CO2 and SO2 controls |

Details: [`saturn/inms_plume/NOTES.md`](saturn/inms_plume/NOTES.md) and [`jupiter/jwst_europa/NOTES.md`](jupiter/jwst_europa/NOTES.md).

Each test gets its own subfolder inside the planet folder, with a `PREREGISTRATION.md` committed before any data are downloaded.

## What carries over from Venus, and what is new

The Venus rules stay: significance from line-free positions in the data, injection-recovery on raw data, and pre-registration. Three things are new:

1. **Control bodies.** Io (volcanic sulfur, no ocean), Titan (abiotic organics), and Dione and Rhea (radiolysis only). Running the same pipeline on them measures how often it raises a false alarm. The research found no published study that does this.
2. **A mass-spectrometry branch** for Cassini INMS and CDA data, starting from the Pioneer Venus mass-spectrometer code in [`lnms_deconvolution/`](../lnms_deconvolution/).
3. **Non-LTE forward models** (PSG, SUBLIME, LIME, RADEX), because the plumes are too thin for the exoplanet retrieval codes.

The honest ceiling for any result from archive data is level 1 or 2 on the seven-level CoLD scale. The realistic output is calibrated upper limits, registered as predictions for Europa Clipper and a future Enceladus mission.

Full reasoning and sources: [`reports/Jupiter and Saturn moon plume signatures.md`](../reports/Jupiter%20and%20Saturn%20moon%20plume%20signatures.md).
