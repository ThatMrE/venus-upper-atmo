# Venus cloud evidence

Independent reanalyses of public Venus data that test the claimed signs of life in the Venus clouds. Every claim is rerun on its own archive data with code you can run yourself. Most tests were written down and committed here **before** the data were read.

[![check](https://github.com/ThatMrE/venus-upper-atmo/actions/workflows/check.yml/badge.svg)](https://github.com/ThatMrE/venus-upper-atmo/actions/workflows/check.yml)

**Interactive walkthrough:** https://venus-cloud-evidence.netlify.app (descend through the cloud layers, the five claims, ten open questions and the bounties that would answer them).

## Summary in plain language

I reran the main claimed signs of life in the Venus clouds on public data. None of them holds up.

- **Phosphine and glycine.** The telescope signals do not pass checks that I wrote down before I looked. Ammonia rests on a tentative, unpublished radio report and a tight upper limit at the cloud tops, so it stays unconfirmed. The phosphorus seen by the Pioneer Venus probe in 1978 is real, but it behaves more like phosphorus in cloud particles than like phosphine gas.
- **Four puzzles stay open:** where the SO2 goes inside the clouds, what absorbs the ultraviolet light, what the large cloud particles are, and that phosphorus. None of them needs life. Ten open questions in all are listed in section 9 of the findings summary.
- **The ultraviolet absorber.** Iron chloride, the usual answer, fails on supply: the clouds need at least 100 times more iron than any known source can keep there. Dyes made from small organic molecules in the acid are now the strongest candidate, but not yet a likely one. Whether there is enough carbon for them depends on how much oxygen is at the cloud tops. I tried to measure that oxygen in archive telescope spectra, and the data were not good enough.
- **SO2 below the clouds after 2019 is not measured.** I tried three routes: infrared spectra from iSHELL, Venus Express spectra from VIRTIS-H, and radio data from the Very Large Array (VLA). Each had to pass a check first, and each failed. For the VLA, NRAO does not calibrate the 2021 Venus data. I calibrated one night by hand, and the calibration failed its check, even after I removed the band that satellite TV signals disturb. So I stopped. My radio model does match the published VLA values, but that is a check of the model, not a new measurement.

The questions that remain need measurements inside the clouds and lab work in concentrated sulfuric acid, not more telescope time.

## Start here

| If you want to... | Go to |
|---|---|
| Read the results in 10 minutes | [`reports/Findings summary.md`](reports/Findings%20summary.md) |
| Read the full paper | [`reports/Venus clouds preprint.md`](reports/Venus%20clouds%20preprint.md) (draft, not peer reviewed) |
| Read a short review of the field | [`reports/Venus cloud biosignatures and life detection.md`](reports/Venus%20cloud%20biosignatures%20and%20life%20detection.md) |
| See what each test was meant to do before it ran | [`organics_lines/PREREGISTRATION.md`](organics_lines/PREREGISTRATION.md) (Amendments 1 to 23) |
| See every result, including failed checks | each folder's `NOTES.md`, mainly [`lnms_deconvolution/NOTES.md`](lnms_deconvolution/NOTES.md) |
| Find the data and the script for one analysis | [`DATA_AND_SCRIPTS.md`](DATA_AND_SCRIPTS.md) |
| Rerun or extend a test | [Quick start](#quick-start) below, then [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| Pick an unsolved problem | [the open questions](https://venus-cloud-evidence.netlify.app/#open) and section 9 of the findings summary |

## Quick start

```
git clone https://github.com/ThatMrE/venus-upper-atmo
cd venus-upper-atmo
python3 -m venv .venv && . .venv/bin/activate
python3 -m pip install -r requirements.txt        # core: numpy, scipy, astropy, matplotlib, pillow
python3 -I scripts/check_repo.py                  # all scripts compile, links resolve
python3 -I scripts/reproduce_check.py             # rerun two models and compare with the committed results
```

Some analyses need more: `requirements-extras.txt` (quantum chemistry, molecule drawing, simulation-based inference, Mie scattering, HITRAN), and CASA for the ALMA and VLA work. Conda users can use `environment.yml`. Versions are pinned to the ones that produced the committed results (Python 3.13).

To rerun an analysis on archive data:

1. Find it in [`DATA_AND_SCRIPTS.md`](DATA_AND_SCRIPTS.md). It lists the archive, the dataset identifiers and the scripts in order.
2. Download the data into a new, empty folder **outside** the repository. Raw data are never committed.
3. Run each script with that folder as an argument, as its `Usage:` line shows. Use `python3 -I` for anything that reads downloaded files.
4. Compare your output with the committed result file and the numbers in that folder's `NOTES.md`.

## How the work is organised

- **Registered vs post hoc.** A test is *registered* when its method and pass rule were committed (as an amendment in `organics_lines/PREREGISTRATION.md`) before its data were read. The commit hash is the timestamp. Anything noticed after looking is labelled *post hoc*: a lead for a new test, not a result.
- **Failures are kept.** Tests that failed their own validation, or could not be run, stay in the record with the reason (for example the iSHELL, VIRTIS-H and VLA SO2 attempts).
- **One folder per analysis.** Each has numbered scripts, a `NOTES.md` with sources, usage and results, and small committed result files (JSON, CSV, figures).

| Folder | What it covers |
|---|---|
| `lnms_deconvolution/` | Pioneer Venus 1978 mass spectrometer: phosphine vs hydrogen sulfide, the phosphorus ion, mass 47 and 78, the hot inlet |
| `jcmt_phosphine/`, `alma_*` | Phosphine and glycine in JCMT (2017 to 2025) and ALMA (2019) data, injection and recovery tests |
| `organics_lines/` | Formaldehyde and other small molecules in millimetre spectra; also holds the registration file |
| `venus_uv_osso/`, `akatsuki_uvi/` | The ultraviolet absorber: MESSENGER fits, OSSO, iron chloride, acid-made dyes, Akatsuki UVI |
| `venus_express_soir/`, `virtis/` | Venus Express infrared: organic C-H bands, benzene, VIRTIS-H SO2 |
| `venus_express_occultation/`, `venus_occultation/`, `akatsuki_rs/` | Radio and UV occultations: water vapour, SO2, cloud particles |
| `so2_budget/`, `vla/` | Where the SO2 goes; the VLA 22 GHz attempt |
| `ishell/` | IRTF iSHELL infrared SO2 below the clouds |
| `formaldehyde/`, `oxygen_aband/` | Carbon supply for dyes and the 762 nm oxygen search |
| `norh_transit/` | Nobeyama radio data |
| `interactive/` | The walkthrough site (`index.html`) and its deploy script |
| `reports/`, `research_notes/` | Papers, the findings summary, figures and working notes |
| `scripts/` | Repository checks and the reproduction check |

## Cite

Use the "Cite this repository" button on GitHub, or [`CITATION.cff`](CITATION.cff). Please also cite the data archives and instrument papers the reports list.

## License

Code: MIT ([`LICENSE`](LICENSE)). Text, figures and result files: CC BY 4.0 ([`LICENSE-CONTENT.md`](LICENSE-CONTENT.md)). Raw data belong to their archives and keep the archives' terms.

## Status

Not peer reviewed. Questions, reruns and corrections are welcome as GitHub issues; see [`CONTRIBUTING.md`](CONTRIBUTING.md).
