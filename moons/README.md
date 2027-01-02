# Moons of Jupiter and Saturn: plume and upper-atmosphere method

This folder extends the Venus method to the plumes and thin atmospheres of the moons of Jupiter and Saturn. It is a plan: no moon test has been run yet.

| Folder | Moons | Start with |
|---|---|---|
| [`jupiter/`](jupiter/PLAN.md) | Europa, Io, Ganymede, Callisto | Io as a control, then organics at Europa's Tara Regio in JWST data |
| [`saturn/`](saturn/PLAN.md) | Enceladus, Titan, Dione, Rhea | Titan and the JWST Enceladus plume as controls, then the Enceladus H2, CO2 and CH4 budget in Cassini INMS data |

Each test gets its own subfolder inside the planet folder, with a `PREREGISTRATION.md` committed before any data are downloaded.

## What carries over from Venus, and what is new

The Venus rules stay: significance from line-free positions in the data, injection-recovery on raw data, and pre-registration. Three things are new:

1. **Control bodies.** Io (volcanic sulfur, no ocean), Titan (abiotic organics), and Dione and Rhea (radiolysis only). Running the same pipeline on them measures how often it raises a false alarm. The research found no published study that does this.
2. **A mass-spectrometry branch** for Cassini INMS and CDA data, starting from the Pioneer Venus mass-spectrometer code in [`lnms_deconvolution/`](../lnms_deconvolution/).
3. **Non-LTE forward models** (PSG, SUBLIME, LIME, RADEX), because the plumes are too thin for the exoplanet retrieval codes.

The honest ceiling for any result from archive data is level 1 or 2 on the seven-level CoLD scale. The realistic output is calibrated upper limits, registered as predictions for Europa Clipper and a future Enceladus mission.

Full reasoning and sources: [`reports/Jupiter and Saturn moon plume signatures.md`](../reports/Jupiter%20and%20Saturn%20moon%20plume%20signatures.md).
