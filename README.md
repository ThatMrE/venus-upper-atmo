# Venus cloud evidence

In 2020 astronomers reported phosphine above the clouds of Venus, a gas linked to life on Earth. More claims followed. I wanted to know if any of them survive a rerun on the public data, so I reran them. This repository holds every script, every result and every test rule, including the tests that failed.

[![check](https://github.com/ThatMrE/venus-upper-atmo/actions/workflows/check.yml/badge.svg)](https://github.com/ThatMrE/venus-upper-atmo/actions/workflows/check.yml)

**See it first:** https://venus-cloud-evidence.netlify.app. You fall through the cloud layers, test the five claims, and end at ten open questions with a bounty for each.

## What I found

I reran the main claimed signs of life in the Venus clouds on public data. None of them holds up.

- **Phosphine and glycine.** The telescope signals do not pass checks that I wrote down before I looked. Ammonia rests on a tentative, unpublished radio report and a tight upper limit at the cloud tops, so it stays unconfirmed. The phosphorus seen by the Pioneer Venus probe in 1978 is real, but it behaves more like phosphorus in cloud particles than like phosphine gas.
- **Four puzzles stay open:** where the SO2 goes inside the clouds, what absorbs the ultraviolet light, what the large cloud particles are, and that phosphorus. None of them needs life. Section 9 of the findings summary lists ten open questions in all.
- **The ultraviolet absorber.** Iron chloride, the usual answer, fails on supply: the clouds need at least 100 times more iron than any known source can keep there. Dyes made from small organic molecules in the acid are now the strongest candidate, but not yet a likely one. Whether there is enough carbon for them depends on how much oxygen is at the cloud tops. I tried to measure that oxygen in archive telescope spectra, and the data were not good enough.
- **SO2 below the clouds after 2019 is not measured.** I tried three routes: infrared spectra from iSHELL, Venus Express spectra from VIRTIS-H, and radio data from the Very Large Array (VLA). Each had to pass a check first, and each failed. For the VLA, NRAO does not calibrate the 2021 Venus data. I calibrated one night by hand, and the calibration failed its check, even after I removed the band that satellite TV signals disturb. So I stopped. My radio model does match the published VLA values, but that is a check of the model, not a new measurement.

The questions that remain need measurements inside the clouds and lab work in concentrated sulfuric acid, not more telescope time.

## Start here

| I want to... | Go to |
|---|---|
| Read the results in 10 minutes | [`reports/Findings summary.md`](reports/Findings%20summary.md) |
| Read the full paper | [`reports/Venus clouds preprint.md`](reports/Venus%20clouds%20preprint.md) (a draft, not peer reviewed) |
| Read a short review of the field | [`reports/Venus cloud biosignatures and life detection.md`](reports/Venus%20cloud%20biosignatures%20and%20life%20detection.md) |
| See each test as I wrote it before I ran it | [`organics_lines/PREREGISTRATION.md`](organics_lines/PREREGISTRATION.md) (Amendments 1 to 23) |
| See every result, failed checks too | the `NOTES.md` in each folder, mostly [`lnms_deconvolution/NOTES.md`](lnms_deconvolution/NOTES.md) |
| Find the data and the script for one analysis | [`DATA_AND_SCRIPTS.md`](DATA_AND_SCRIPTS.md) |
| Rerun a test or add a new one | [Quick start](#quick-start) below, then [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| Pick an unsolved problem | [the open questions](https://venus-cloud-evidence.netlify.app/#open), or section 9 of the findings summary |
| See the next target: moons of Jupiter and Saturn | [`moons/`](moons/README.md) (first Enceladus and Europa tests run) |

## Quick start

You need Python 3.13 and about five minutes.

```
git clone https://github.com/ThatMrE/venus-upper-atmo
cd venus-upper-atmo
python3 -m venv .venv && . .venv/bin/activate
python3 -m pip install -r requirements.txt        # numpy, scipy, astropy, matplotlib, pillow
python3 -I scripts/check_repo.py                  # every script compiles, every link works
python3 -I scripts/reproduce_check.py             # reruns two models and compares them with my results
```

If the last line prints `OK` twice, your machine gets my numbers.

Some analyses need more packages. `requirements-extras.txt` lists them, with the scripts that use each one. The ALMA and VLA work also needs CASA. If you use conda, start from `environment.yml`. I pinned every version to the one that made the committed results.

To rerun an analysis on archive data:

1. Find it in [`DATA_AND_SCRIPTS.md`](DATA_AND_SCRIPTS.md). It gives the archive, the dataset IDs and the scripts in order.
2. Download the data into a new, empty folder **outside** this repository. I never commit raw data.
3. Run each script with that folder as an argument. The `Usage:` line at the top of each script shows how.
4. Run Python that reads downloaded files with `python3 -I`. Then a stray file in the data folder cannot run as code.
5. Compare your output with my result file and with the numbers in that folder's `NOTES.md`.

## How I keep myself honest

- **Registered or post hoc.** I call a test *registered* when I committed its method and pass rule before I read its data. The commit hash is the timestamp. I call anything I noticed after looking *post hoc*. A post hoc result is a lead for a new test, not a finding.
- **I keep the failures.** Some tests failed their own checks or could not run. They stay in the record with the reason. The iSHELL, VIRTIS-H and VLA SO2 attempts are examples.
- **One folder per analysis.** Each folder has numbered scripts, a `NOTES.md` and small result files (JSON, CSV, figures). The `NOTES.md` gives the sources, the usage and the results.

| Folder | What is in it |
|---|---|
| `lnms_deconvolution/` | The 1978 Pioneer Venus mass spectrometer: phosphine or hydrogen sulfide, the phosphorus ion, masses 47 and 78, the hot inlet |
| `jcmt_phosphine/`, `alma_*` | Phosphine and glycine in JCMT (2017 to 2025) and ALMA (2019) data, with fake-line injection tests |
| `organics_lines/` | Formaldehyde and other small molecules in radio spectra. It also holds the test rules |
| `venus_uv_osso/`, `akatsuki_uvi/` | The ultraviolet absorber: MESSENGER fits, OSSO, iron chloride, acid-made dyes, Akatsuki UVI |
| `venus_express_soir/`, `virtis/` | Venus Express infrared: organic C-H bands, benzene, VIRTIS-H SO2 |
| `venus_express_occultation/`, `venus_occultation/`, `akatsuki_rs/` | Radio and UV occultations: water vapour, SO2, cloud particles |
| `so2_budget/`, `vla/` | Where the SO2 goes, and the VLA 22 GHz attempt |
| `ishell/` | IRTF iSHELL infrared SO2 below the clouds |
| `formaldehyde/`, `oxygen_aband/` | Carbon supply for the dyes, and the 762 nm oxygen search |
| `norh_transit/` | Venus's 17 GHz silhouette in Nobeyama Radioheliograph transit images |
| `interactive/` | The walkthrough site (`index.html`) and its deploy script |
| `reports/`, `research_notes/` | The papers, the findings summary, figures and working notes |
| `scripts/` | The repository checks and the reproduction check |

## Cite it

Use the "Cite this repository" button on GitHub, or [`CITATION.cff`](CITATION.cff). Please cite the data archives and instrument papers too. The reports list them.

## License

The code is MIT ([`LICENSE`](LICENSE)). The text, figures and result files are CC BY 4.0 ([`LICENSE-CONTENT.md`](LICENSE-CONTENT.md)). The raw data belong to their archives, and each archive's terms apply.

## Status

Nothing here is peer reviewed yet. If you think I got something wrong, open an issue. If you can show it with a registered test, even better. [`CONTRIBUTING.md`](CONTRIBUTING.md) shows how.
