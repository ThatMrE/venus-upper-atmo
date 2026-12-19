# arXiv submission package

Everything needed to post the preprint `reports/Venus clouds preprint.md` to arXiv. Nothing here has been submitted.
Posting is public and permanent, so only the author submits it, from their own arXiv account.

## Steps

1. **Fill in the author line and rebuild the PDF** (the committed PDF still shows the placeholders):

   ```
   python3 -m pip install -r requirements.txt playwright   # pandoc must be installed too
   python3 -I reports/arxiv/build_pdf.py --author "Your Name" --affiliation "Independent researcher" --email "you@example.org"
   ```

   Also replace `{Author name}` in `CITATION.cff` and in the preprint Markdown if you want them to match.
2. **Read the PDF once end to end.** Check the author line, the figures and the tables.
3. **Log in to https://arxiv.org/submit.** A first submission to astro-ph usually needs an endorsement from an
   established arXiv author in that area. arXiv tells you at submission time if you need one and gives you a code
   to send to an endorser.
4. **Upload** `reports/arxiv/venus_clouds_preprint.pdf` as a single PDF (arXiv accepts PDFs that were not made with TeX).
5. **Fill in the form** with the metadata below, preview, and submit. It appears after the next daily announcement.
6. After it is live, add the arXiv identifier to the README, the findings summary and the site.

## Metadata

**Title:** Venus's clouds show anomalies, not life: a reanalysis of public data

**Authors:** {Author name} ({affiliation})

**Primary category:** astro-ph.EP (Earth and Planetary Astrophysics)

**Cross-list (optional):** physics.ao-ph (Atmospheric and Oceanic Physics)

**License:** CC BY 4.0 (matches `LICENSE-CONTENT.md`)

**Comments:** 78 pages, 30 figures. Not peer reviewed. Code, data identifiers and test registrations: https://github.com/ThatMrE/venus-upper-atmo ; interactive walkthrough: https://venus-cloud-evidence.netlify.app

**Abstract** (1474 characters; arXiv allows 1,920):

Three reports raised the idea of life in Venus's clouds: phosphine gas seen by radio telescopes, phosphine in the 1978 Pioneer Venus mass spectra, and the amino acid glycine. I reran each claim on its own public data. I also ran a test on all 692 public phosphine spectra from the JCMT telescope (2017 to 2025), with every choice fixed in public before I downloaded the data. None of the claims survives. The mass-spectrometer counts fit hydrogen sulfide as well as phosphine. The phosphine feature in the ALMA telescope data is no larger than the false features that the same method makes where no gas can be. No JCMT campaign shows a line. The glycine line is not in the data. The claims share one error: they measured significance against ideal noise, but the real noise is larger and has structure. Three puzzles remain: sulfur dioxide (SO2) disappears inside the clouds, something unknown absorbs ultraviolet light, and the clouds hold large particles of unknown makeup. Ordinary chemistry can plausibly explain all three. The reruns also turned up five chemical patterns that may be new: a phosphorus ion that behaves like free phosphorus atoms, a possible sulfur-organic signal below the clouds, material that the probe's hot inlet made from cloud droplets, acid-made organic dyes that match the ultraviolet absorber, and elemental sulfur as the only open way to store SO2 without water. My attempts to measure SO2 below the clouds after 2010 failed their own checks.

## Backups if arXiv moderation declines it

- **ESS Open Archive (ESSOAr)**, https://essopenarchive.org : AGU's preprint server; the preprint already follows the AGU layout (Key Points, Plain Language Summary, Open Research).
- **EarthArXiv**, https://eartharxiv.org : community preprint server for Earth and planetary science.

## Files

| File | What it is |
|---|---|
| `build_pdf.py` | Builds the PDF from the Markdown preprint (pandoc, then Chromium) |
| `paper.css` | Print layout: US Letter, serif text, numbered pages |
| `venus_clouds_preprint.pdf` | Current build, with the author placeholders |
