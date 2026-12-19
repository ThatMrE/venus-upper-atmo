# Contributing

Reruns, corrections, new tests, lab results: all welcome. One rule is firm. **Write the test down before you look
at the data.** That rule is why anyone can trust what is here, so it holds for every test, including the ones that
find nothing.

## Four ways to help

1. **Rerun something.** Pick an analysis in `DATA_AND_SCRIPTS.md` and run it on your machine. Then open an issue
   and tell me if you got the same numbers. A rerun that fails helps as much as one that passes.
2. **Claim a bounty.** The open questions, and the test that would answer each one, are on the site
   (https://venus-cloud-evidence.netlify.app/#open) and in section 9 of `reports/Findings summary.md`.
3. **Find a mistake.** Open an issue. Give the file, the line or number, and what you think is wrong.
4. **Add a new test.** Follow the steps below.

## How to register a new test

1. **Open an issue first.** Describe the question, so two people do not do the same work.
2. **Write the amendment.** Add a section at the end of `organics_lines/PREREGISTRATION.md`. Use the next free
   number. A number is permanent. Never renumber an amendment, and never change one after its result exists.

   ```
   ## Amendment N (YYYY-MM-DD): <the question in one line>

   Question: what the test asks, and who asked it.
   Data: which files, from which archive, with their IDs.
   What I have already seen: every number from these data that you looked at before you wrote this.
   Method: the script, what it computes, and every choice that could change the answer
   (baselines, windows, cuts, priors, number of toys).
   Decision rule: the exact conditions for pass, fail and "not testable", with thresholds
   (for example "detected if one-sided p < 0.01").
   Validation: the check that must pass before you read the result, and what happens if it fails.
   ```

3. **Commit and push the amendment on its own, before you run anything on the data.** The commit hash is your
   timestamp. Put it in your results.
4. **Run the test.** Put the script in the folder it belongs to and number it after the scripts already there.
   Start it with a docstring that gives its purpose, the amendment number and a `Usage:` line.
5. **Write down the result, whatever it is.** Add it to that folder's `NOTES.md` under `## Amendment N`: pass,
   fail, failed validation or not testable. Quote the numbers that the decision rule uses. If you changed the plan,
   say so under "Deviation" and say why.
6. **Label everything else post hoc.** A pattern you notice after you look is a lead for a new amendment, not a
   result. Put it under a "Post hoc" heading.
7. **Add your analysis to `DATA_AND_SCRIPTS.md`.** If it is quick and needs no download, also add it to
   `scripts/reproduce_check.py`.

## House rules for code and data

- **Scripts take paths as arguments.** No fixed paths. No network calls hidden in an analysis script. A download
  is its own numbered script, or a step written out in `NOTES.md`.
- **Raw data stay out of the repository.** Put each download in its own new, empty folder outside the repo, and
  give its path to the script. Run Python that reads downloaded files with `python3 -I`. Then a stray file in the
  data folder cannot run as code. `.gitignore` already blocks FITS files, PDS tables and archives.
- **Commit small result files.** JSON, CSV, logs named `run_*.log` and figures let others compare without a rerun.
- **Fix random seeds,** and write each seed into the result file.
- **Pin new packages** in `requirements.txt` or `requirements-extras.txt`, at the version you used.
- **Write plainly.** Use short sentences. Say what you did not measure as clearly as what you did.

## Before you open a pull request

```
python3 -I scripts/check_repo.py              # every script compiles, every local link works
python3 -I scripts/reproduce_check.py --quick # the quick reruns still match the committed results
```

GitHub runs both on every pull request. In the pull request, link the amendment commit, the issue and the
`NOTES.md` section that holds your result.

## Be decent

Argue with the data, not the person. Credit other people's work. If you think a result is wrong, the best answer
is a registered test.
