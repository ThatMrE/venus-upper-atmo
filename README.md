# Venus upper atmosphere and cloud-life analyses

Independent reanalyses of public Venus datasets that bear on the question of life in the Venus clouds: the Pioneer Venus large-probe mass spectrometer, ALMA phosphine and glycine data, SPICAV ultraviolet and SOIR infrared solar occultations from Venus Express, Venus Express radio occultations, and MESSENGER ultraviolet spectra.

## Summary in plain language

I reran the main claimed signs of life in the Venus clouds on public data. None of them holds up.

- **Phosphine and glycine.** The telescope signals do not pass checks that I wrote down before I looked. Ammonia rests on a tentative, unpublished radio report and a tight upper limit at the cloud tops, so it stays unconfirmed. The phosphorus seen by the Pioneer Venus probe in 1978 is real, but it behaves more like phosphorus in cloud particles than like phosphine gas.
- **Four puzzles stay open:** where the SO2 goes inside the clouds, what absorbs the ultraviolet light, what the large cloud particles are, and that phosphorus. None of them needs life.
- **The ultraviolet absorber.** Iron chloride, the usual answer, fails on supply: the clouds need at least 100 times more iron than any known source can keep there. Dyes made from small organic molecules in the acid are now the strongest candidate, but not yet a likely one. Whether there is enough carbon for them depends on how much oxygen is at the cloud tops. I tried to measure that oxygen in archive telescope spectra, and the data were not good enough.
- **SO2 below the clouds after 2019 is not measured.** I tried three routes: infrared spectra from iSHELL, Venus Express spectra from VIRTIS-H, and radio data from the Very Large Array (VLA). Each had to pass a check first, and each failed. For the VLA, NRAO does not calibrate the 2021 Venus data. I calibrated one night by hand, and the calibration failed its check, even after I removed the band that satellite TV signals disturb. So I stopped. My radio model does match the published VLA values, but that is a check of the model, not a new measurement.

The questions that remain need measurements inside the clouds and lab work in concentrated sulfuric acid, not more telescope time.

Full write-ups: the review (`reports/venus_life_signals_review.md`), the preprint (`reports/Venus clouds preprint.md`) and the findings summary (`reports/Findings summary.md`). Test rules registered before the data were read: `organics_lines/PREREGISTRATION.md`. Results, including failed checks: `lnms_deconvolution/NOTES.md`.

The interactive walkthrough is live at https://venus-cloud-evidence.netlify.app. Its source is `interactive/index.html`. To redeploy, run `interactive/deploy/prepare_site.sh <empty folder>` and upload that folder to Netlify.

The main write-up is in `reports/`. Each analysis folder has its own `NOTES.md` with data sources, script usage and results.
