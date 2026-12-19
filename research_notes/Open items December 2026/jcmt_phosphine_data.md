# JCMT Venus phosphine data: what exists and how to get it from CADC

Compiled 2026-12-15. Archive facts below come from live anonymous queries of the CADC TAP service run on that date (raw result saved next to this file as `jcmt_venus_cadc_tap_2026-12-15.csv`, 14,233 plane rows for target VENUS in collection JCMT, all epochs). Literature facts are linked to sources.

## 1. The 2017 discovery data (Greaves et al. 2020)

| Item | Value |
|---|---|
| Paper | Greaves et al. 2020, [Nature Astronomy 5, 655](https://www.nature.com/articles/s41550-020-1174-4) ([arXiv:2009.06593](https://arxiv.org/abs/2009.06593)) |
| Project ID | **S16BP007**, a Service Programme from semester 2016B, PI Jane S. Greaves, title "A biomarker in the cloud decks of Venus" (title and PI from the CADC metadata) |
| Instrument | **RxA3 (CADC name `RXA3M-ACSIS`)** with the ACSIS correlator. Not 'Ū'ū, which replaced RxA3 in 2020 ([Clements 2024](https://arxiv.org/abs/2409.13438)) |
| Setup | PH3 1-0 at 266.945 GHz, 250 MHz band, 8192 channels (0.034 km/s); product IDs `raw-266945MHz-250MHzx8192-1` and `reduced-266945MHz-250MHzx8192-1` |
| Dates in archive | 10 nights: 2017-04-19, 04-20, 04-21, 05-20, 06-09, 06-10, 06-11, 06-12, 06-14, 06-16 (37 observations, 36 raw planes, 28 reduced planes) |
| Dates used in the paper | Mornings of June 2017: 9th (obs #49), 11th (#96, #97), 12th (#97, #100), 14th (#76, #78), 16th (#49, #52, #55, #59). #79 on 10 June was rejected as too noisy; April and May data were tuning and calibration tests ([arXiv:2009.06593](https://arxiv.org/abs/2009.06593), Methods) |
| Matching CADC observation IDs | `acsis_00049_20170609T201310`, `acsis_00096_20170611T185223`, `acsis_00097_20170611T192947`, `acsis_00097_20170612T182309`, `acsis_00100_20170612T185758`, `acsis_00076_20170614T151605`, `acsis_00078_20170614T155542`, `acsis_00049_20170616T165204`, `acsis_00052_20170616T173632`, `acsis_00055_20170616T182131`, `acsis_00059_20170616T190940` |
| Release date | **2018-08-01**: public, anonymous download works (tested HTTP 200) |
| Files per observation | Raw ACSIS NDF `aYYYYMMDD_000NN_01_0001.sdf` (e.g. `a20170419_00027_01_0001.sdf`, 650 kB), reduced cube `jcmthYYYYMMDD_000NN_01_reduced001_obs_000.fits`, auxiliary `..._rsp_obs_000.fits`, PNG previews |

The paper's Methods state that "All JCMT observations are available in the public archive at CADC, under project id S16BP007" and that the reduction scripts are Supplementary Software 1 ([arXiv:2009.06593](https://arxiv.org/abs/2009.06593)).

Interactive search: [CADC JCMT search](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/search/?collection=JCMT&noexec=true) with Target = `Venus`, Proposal ID = `S16BP007`, Observation date `2017-06-09 .. 2017-06-17`, Instrument `RXA3M-ACSIS`. Tick "raw" (calibration level 0) for the `.sdf` files and "product" (level 2) for the reduced FITS.

## 2. Later JCMT Venus programmes (all public as of 2026-12-15)

| Project | PI (CADC) | Title (CADC) | Instrument | Nights in archive | Planes | Release date(s) | Status Dec 2026 |
|---|---|---|---|---|---|---|---|
| S16BP007 | Jane S. Greaves | A biomarker in the cloud decks of Venus | RXA3M-ACSIS | 2017-04-19 to 2017-06-16 (10) | 64 | 2018-08-01 | Public |
| M20AD002 | Jessica Dempsey | Venus follow up | UU-ACSIS ('Ū'ū; 254.92 and 266.92 GHz tunings) | 2020-07-28, 2020-07-30 | 80 | 2021-08-01 | Public |
| **M22AL006** (JCMT-Venus large programme) | David Clements | Phosphine on Venus - a long term molecular monitoring programme | UU-ACSIS | 60 nights: 2022-01-25 to 2022-02-20; 2023-05-16 to 2023-07-27; 2023-08-27 to 2023-09-24 | 2362 (661 obs) | 2022 data 2023-02-01 / 2023-08-01; May to Jul 2023 data 2024-08-01; Aug to Sep 2023 data 2025-02-01 | Public |
| **R25AP008** | Wei Tang | JCMT Venus April 2025 | UU-ACSIS | 2025-04-21 to 2025-05-01 (9) | 454 (127 obs) | 2026-08-01 | Public since Aug 2026 |

M22AL006 also contains 39 Mars observations (May 2023). Other Venus projects in the archive (not phosphine, PI Hideo Sagawa, HARP and RxA3m/'Ū'ū, SO2/HDO mesosphere monitoring): M16AP084, M16BP079, M17AP081, M18BP064, M20BP058, M21BF010, R25AP006. Plus JCMTCAL calibration scans.

Campaigns per the team: February 2022, July 2023, August to September 2023, a fourth campaign (undated in the abstract; the April 2025 R25AP008 run with PI Wei Tang, a JCMT-Venus author, is very likely it, but that is my inference), and a fifth approved for July 2026 ([EPSC 2026 abstract, Tang, Clements, Greaves, Richards, Peel](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-1119.html)). 200 h were awarded, about 100 h used by Sept 2024 ([Clements 2024](https://arxiv.org/abs/2409.13438)).

**Still proprietary:** nothing with target Venus is visible as proprietary in an anonymous query today (no row has a release date after 2026-12-15; the latest Venus row is a JCMTCAL calibration on 2026-11-30). The July 2026 campaign does not appear at all. Either it has not been ingested, was not observed, used another project code or target name, or its metadata is hidden from anonymous users. If it was observed in July 2026, the observed pattern (release on the first 1 Feb or 1 Aug at least 12 months after observing) puts its release around **2027-08-01**. Check again with the query in section 3.

Release-date note: CADC data show JCMT releases land on 1 February or 1 August roughly 12 to 18 months after observation (e.g. June 2017 to 2018-08-01, April 2025 to 2026-08-01). CADC states only that products stay proprietary as long as the raw data do ([CADC JCMT page](https://www3.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/jcmt/)); I found no current EAO page stating the exact period.

Reported results from the monitoring campaign:
- Preliminary PH3 of about **0.3 ppm near 55 km**, "broadly consistent" with Pioneer Venus mass spectrometer levels; data volume of the first campaign about 140 times the discovery data; analysis still ongoing ([Clements 2024, arXiv:2409.13438](https://arxiv.org/abs/2409.13438)).
- RAS NAM 2024 (Hull, 17 July 2024): re-detection of phosphine, apparently varying with the Venus day-night cycle (detections as atmosphere moves night to day), no paper yet ([EarthSky](https://earthsky.org/space/phosphine-on-venus-ammonia-biosignatures-astrobiology/), [Space.com](https://space.com/venus-atmosphere-phosphine-ammonia-possibility-of-life)).
- NAM 2025 (Durham, 8 July 2025) talk "Phosphine in Venus' Clouds" by Clements and Greaves; no abundance figure in the listing ([NAM 2025 contribution](https://conference.astro.dur.ac.uk/event/7/contributions/238/), [RAS press release](https://ras.ac.uk/news-and-press/research-highlights/life-venus-uk-probe-could-reveal-answer)).
- EPSC 2026: PH3 "re-detected" (no abundance); SO2 long-term variability and local-time dependence, H2O anti-correlated with SO2 ([EPSC2026-1119](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-1119.html)).
- I found no refereed JCMT-Venus phosphine paper as of this date.

## 3. Programmatic access (anonymous, tested)

- TAP endpoint: **`https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus`** (sync at `/argus/sync`, async at `/argus/async`). The older `https://ws-cadc.canfar.net/argus` URL now returns HTTP 404. Endpoint found via the [CADC registry](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/reg/resource-caps) and [argus capabilities](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/capabilities), which list an empty securityMethod (anonymous allowed). The sync endpoint answers with an HTTP 303 redirect, so use `curl -L`.
- Tables: `caom2.Observation`, `caom2.Plane`, `caom2.Artifact`, and `ivoa.ObsCore` (ObsCore 1.1; columns include `obs_id`, `obs_publisher_did`, `instrument_name`, `target_name`, `t_min`, `obs_release_date`, `calib_level`, `access_url`, `access_format`. No `proposal_id` column in ObsCore, so use caom2 for that).
- File download (public data, no login): `https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/JCMT/<filename>` where `<filename>` is the part after `cadc:JCMT/` in `caom2.Artifact.uri`. Tested HTTP 200 for `a20170419_00027_01_0001.sdf`, `jcmth20170419_00027_01_reduced001_obs_000.fits`, `a20250421_00017_03_0001.sdf` and `jcmth20250421_00017_01_reduced001_nit_000.fits`.
- ObsCore `access_url` is a DataLink identifier (`ivo://cadc.nrc.ca/JCMT?<obs_id>/<productID>`, format `application/x-votable+xml;content=datalink`).

List all JCMT Venus planes with instrument, date, proposal and release date:

```bash
curl -sSL "https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync" \
  --data-urlencode "LANG=ADQL" --data-urlencode "FORMAT=csv" \
  --data-urlencode "QUERY=SELECT o.proposal_id, o.proposal_pi, o.proposal_title, o.instrument_name, o.observationID, p.productID, p.calibrationLevel, p.time_bounds_lower, p.dataRelease FROM caom2.Observation o JOIN caom2.Plane p ON o.obsID = p.obsID WHERE o.collection = 'JCMT' AND lower(o.target_name) = 'venus' ORDER BY p.time_bounds_lower" \
  -o jcmt_venus.csv
```

(`time_bounds_lower` is MJD. Target name appears both as `VENUS` and `venus`, hence `lower()`.)

Get file names for the 2017 discovery data:

```sql
SELECT o.observationID, p.calibrationLevel, a.uri, a.contentLength
FROM caom2.Observation o
JOIN caom2.Plane p ON o.obsID = p.obsID
JOIN caom2.Artifact a ON a.planeID = p.planeID
WHERE o.collection = 'JCMT' AND o.proposal_id = 'S16BP007'
  AND a.productType = 'science'
```

Swap `S16BP007` for `M22AL006`, `M20AD002` or `R25AP008`. Joins on the large M22AL006 project can exceed two minutes; use `/argus/async` or add `TOP` / date limits. The 2017 raw set is small (about 36 files of about 0.65 MB); M22AL006 is thousands of files.

Real query result (2026-12-15), PH3-relevant rows only:

| Proposal | Instrument | Nights | First | Last | Planes | Release |
|---|---|---|---|---|---|---|
| S16BP007 | RXA3M-ACSIS | 10 | 2017-04-19 | 2017-06-16 | 64 | 2018-08-01 |
| M20AD002 | UU-ACSIS | 2 | 2020-07-28 | 2020-07-30 | 80 | 2021-08-01 |
| M22AL006 | UU-ACSIS | 60 | 2022-01-25 | 2023-09-24 | 2362 | 2023-02-01 to 2025-02-01 |
| R25AP008 | UU-ACSIS | 9 | 2025-04-21 | 2025-05-01 | 454 | 2026-08-01 |

## 4. Published reanalyses and responses

| Paper | Data | Finding |
|---|---|---|
| Snellen et al. 2020, A&A 644, L2 ([arXiv:2010.09761](https://arxiv.org/abs/2010.09761)) | ALMA (not JCMT) | 12th-order polynomial baseline gives spurious features; feature only about 2 sigma |
| Thompson 2021, MNRAS 501, L18 ([ADS](https://ui.adsabs.harvard.edu/abs/2021MNRAS.501L..18T/abstract), [arXiv:2010.15188](https://arxiv.org/abs/2010.15188)) | JCMT 2017 | Bootstrap over polynomial fits: no statistically significant PH3 absorption; polynomial fitting yields false positives |
| Villanueva et al. 2021, Nature Astronomy, Matters Arising ([arXiv:2010.14305](https://arxiv.org/abs/2010.14305)) | JCMT + ALMA | No evidence for PH3; JCMT feature consistent with SO2 266.943 GHz line given realistic SO2 profile |
| Lincowski et al. 2021, ApJL 908, L44 ([arXiv:2101.09837](https://arxiv.org/abs/2101.09837)) | JCMT + ALMA modelling | Mesospheric SO2 (above 80 km) explains JCMT 266.94 GHz feature better than PH3 |
| Akins et al. 2021, ApJL 907, L27 ([arXiv:2101.09831](https://arxiv.org/abs/2101.09831)) | ALMA | Feature not recovered after ALMA calibration revision |
| Greaves et al. 2021, "Re-analysis of Phosphine in Venus' Clouds" ([arXiv:2011.08176](https://arxiv.org/abs/2011.08176)) | ALMA reprocessed, JCMT | ALMA planet-average 1 to 4 ppb; JCMT about 20 ppb kept, reconcilable if PH3 varies in time; JCMT feature too broad for SO2 |
| Greaves et al. 2021, "On the Robustness of Phosphine Signatures", Nature Astronomy 5, 726 ([arXiv:2012.05844](https://arxiv.org/abs/2012.05844)) | JCMT 2017 | Reply to Thompson: correct polynomial fitting of ripples gives fake lines with under about 1% probability; 20 ppb line about 5 sigma vs baseline uncertainty |
| Greaves et al. 2021/22, "Recovery of Spectra of Phosphine in Venus' Clouds" ([arXiv:2104.09285](https://arxiv.org/abs/2104.09285)) | ALMA, JCMT | ALMA line recovered at 5.4 sigma with bandpass self-calibration |
| Greaves et al. 2022, MNRAS 514, 2994, "Low levels of sulphur dioxide contamination" ([arXiv:2108.08393](https://arxiv.org/abs/2108.08393)) | ALMA 2019 + archival JCMT SO2 | SO2 contamination about 2%; JCMT 2017 and ALMA 2019 absorption depths similar |
| Cordiner et al. 2022, GRL (SOFIA) ([arXiv:2211.09852](https://arxiv.org/abs/2211.09852)) | SOFIA, not JCMT | Upper limit on PH3 in the mesosphere |

I found no dedicated publication of the 2020 'Ū'ū follow-up (M20AD002); its data have been public since 2021-08-01.
