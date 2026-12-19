# Contributing

New tests, reruns, corrections and lab or observing results are all welcome. The one firm rule: **write the test
down before you look at the data.** That rule is the reason anyone can trust the results here, so it applies to
every contribution, including ones that find nothing.

## Ways to help

- **Rerun something.** Pick an analysis in `DATA_AND_SCRIPTS.md`, rerun it on your machine, and open an issue
  saying whether you got the same numbers. A failed rerun is as useful as a passing one.
- **Claim a bounty.** The open questions and the tests that would answer them are on the site
  (https://venus-cloud-evidence.netlify.app/#open) and in section 9 of `reports/Findings summary.md`.
- **Find an error.** Open an issue with the file, the line or number, and what you think is wrong.
- **Add a new test.** Follow the steps below.

## Registering a new test

1. **Open an issue first** describing the question, so nobody duplicates it.
2. **Write the amendment.** Add a new section at the end of `organics_lines/PREREGISTRATION.md`:

   ```
   ## Amendment N (YYYY-MM-DD): <the question in one line>

   Question: what the test asks, and who asked it.
   Data: which files, from which archive, with their identifiers.
   What I have already seen: every number from these data you have looked at before writing this.
   Method: the script name, what it computes, and every choice that could change the answer
   (baselines, windows, cuts, priors, number of toys).
   Decision rule: the exact pass, fail and "not testable" conditions, with thresholds (for example
   "detected if one-sided p < 0.01").
   Validation: the check that must pass before the result is read, and what happens if it fails.
   ```

   Use the next free number. Numbers are permanent; never renumber or edit an amendment after its result exists.
3. **Commit and push the amendment on its own,** before you run the script on the data. The commit hash is the
   timestamp that makes it a registered test. Put that hash in your results.
4. **Run the test.** Put the script in the analysis folder it belongs to, numbered after the existing ones, with
   a docstring that gives its purpose, the amendment number and a `Usage:` line.
5. **Record the result** in that folder's `NOTES.md` under `## Amendment N`, whatever it is: pass, fail, failed
   validation, or not testable. Quote the numbers the decision rule uses. If you changed anything from the
   registered plan, say so under "Deviation" and say why.
6. **Label anything else post hoc.** A pattern you notice after looking is a lead for a new amendment, not a
   result. Write it under a "Post hoc" heading.
7. Add your analysis to `DATA_AND_SCRIPTS.md` and, if it is quick and needs no download, to
   `scripts/reproduce_check.py`.

## Code and data conventions

- **Scripts take paths as arguments.** No hard-coded paths, no network calls hidden inside an analysis script.
  Download steps are their own numbered scripts or are written out in `NOTES.md`.
- **Raw data stay out of the repository.** Keep each download in its own new, empty folder outside the repo,
  and pass its path to the script. Run Python that reads downloaded files with `python3 -I`, so a stray file in
  the data folder cannot be imported as code. `.gitignore` already excludes FITS, PDS tables and archives.
- **Commit small result files** (JSON, CSV, logs named `run_*.log`) and figures, so others can compare without
  rerunning.
- **Fix random seeds** and write them into the result file.
- **Pin new dependencies** in `requirements.txt` or `requirements-extras.txt` with the version you used.
- **Writing:** short, plain sentences. Say what was not measured as clearly as what was.

## Before you open a pull request

```
python3 -I scripts/check_repo.py              # every script compiles, local links resolve
python3 -I scripts/reproduce_check.py --quick # quick reruns match the committed results
```

Both also run on every pull request. Then open a pull request that links the amendment commit, the issue, and
the `NOTES.md` section with the result.

## Conduct

Argue with the data, not the person. Credit others' work. If you disagree with a result, the best reply is a
registered test.
