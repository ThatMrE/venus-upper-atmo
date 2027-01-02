# Pre-registered test: Enceladus plume gas in Cassini INMS, with Titan as the control

Written 2027-01-02, before any INMS science data file was downloaded or viewed. Only these had been looked at: the
archive directory listings, the L1A label and format files (column names, row counts), the flight calibration table
`CALIB/2004001_CAL_01.CSV` (cracking patterns and sensitivities), and NIST WebBook electron-impact spectra. This file
is committed and pushed before the download starts; the commit hash and time are the timestamp.

## 1. Questions

- S0 (control): does the pipeline recover Titan's published upper-atmosphere composition?
- S1: what are the H2, CO2 and CH4 abundances relative to H2O in the E21 open-source plume spectra, and do they
  agree with Waite et al. 2017 (H2 0.4 to 1.4%, CO2 0.3 to 0.8%, CH4 0.1 to 0.3%)?
- S2 (instrument nuisance): is H2/H2O higher in closed-source plume passes (E14, E17, E18) than in the open-source
  E21 pass, as expected if ice grains make H2 on the titanium walls?
- S3: which other species (Section 4 list) are needed to fit the plume spectrum?
- S4: what methanogenesis affinity follows from the S1 ratios?

## 2. Data (PDS PPI, CO-S-INMS-3-L1A-U-V1.0)

For each flyby, the one-hour L1A file containing closest approach, identified by the TIME_CA column, plus the hour
before and after if closest approach is within 15 minutes of a file edge.

| ID | Flyby | Date | Mode used |
|---|---|---|---|
| T | Titan T5 | 2005-04-16 (DOY 106) | closed source neutral (CSN) |
| E21 | Enceladus E21 | 2015-10-28 (DOY 301) | open source neutral beam (OSNB) |
| E14, E17, E18 | Enceladus | 2011-10-01, 2012-03-27, 2012-04-14 | CSN |

## 3. Processing (fixed)

1. Keep rows with DATA_RELIABILITY = 0 and the SOURCE value for the mode above. Counts: C1COUNTS; where C1 > 5e5 in
   an integration, use C2COUNTS times k, with k the median C1/C2 over rows with 1e3 < C1 < 5e4 in the same file.
2. Time windows. Plume (or Titan) window: |TIME_CA| <= 60 s for Enceladus; altitude below 1100 km for Titan.
   Background: 600 <= |TIME_CA| <= 1800 s, same mode. Signal per mass = mean count rate in window minus background.
3. Mass spectrum: masses 1 to 99 (unit resolution) from every complete mass scan in the window.
4. Species and cracking patterns: the flight calibration table (OS rows for E21, CS rows for the others, 70 eV) where
   a species is present; otherwise the NIST WebBook 70 eV spectra fetched on 2027-01-02 and saved in this folder.
   Sensitivity for a species not in the table = table N2 sensitivity for that source times the ratio of total
   electron-impact ionisation cross sections at 70 eV (species over N2), with a stated 30% systematic.
5. Fit: non-negative least squares of the signal spectrum (masses 1 to 60) against the species patterns.
   Base set: H2O, CO2, CH4, NH3, H2, CO, N2, HCN, C2H2, C2H4, C2H6. Titan set: N2, CH4, H2, Ar, HCN, C2H2, C2H4, C2H6.
6. Uncertainty: bootstrap over complete mass scans (1,000 resamples).
7. Extra species (S3): add each of CH3OH, H2CO, C3H6, H2S, O2, PH3, CH3SH, DMS, CH3COOH one at a time to the base set.
   A species is "needed" if (a) the fit improves by delta BIC > 10 and (b) its abundance is above 3 bootstrap sigma.
   Nine species are tested, so a species that passes (a) and (b) is also reported with the look-elsewhere caveat.
8. Mixing ratios: abundance divided by sensitivity, normalised to H2O (Enceladus) or N2 (Titan).

## 4. Pass and fail rules

- S0 passes if Titan CH4/N2 at the lowest altitudes is between 1% and 4%, and H2/N2 is between 0.1% and 1%. If S0
  fails, S1 to S4 are still run but reported as uncalibrated.
- S1 reports the three ratios with bootstrap ranges. Agreement with Waite 2017 means each range overlaps theirs.
- S2: H2/H2O (CSN) divided by H2/H2O (E21 OSNB), with bootstrap range. A ratio above 2 confirms a wall-made H2 term.
- S4: affinity A = -dG for CO2 + 4 H2 -> CH4 + 2 H2O, computed with the Waite 2017 ocean assumptions (273 to 363 K,
  pH 9 to 11), reported as a range. This is a habitability number. It is not evidence for or against life.

## 5. What this test cannot do

It cannot separate biological from abiotic CH4: the abiotic-versus-biotic model comparison needs the Affholder et al.
2021 model. If that code is public and runs, the S1 ratios go into it unchanged and the result is reported;
otherwise that step is reported as not done. INMS cannot measure isotopes at the precision needed.

## 6. Changes

Any change after this commit is added as a dated amendment below, with the reason, before the affected step runs.

### Amendment 1 (2027-01-02, before any fit was run; the downloads were in progress and no data file had been opened)

1. The NIST database has no orbital constants for HCN, CH3OH, H2CO, PH3, CH3SH, DMS or CH3COOH. For these species the
   sensitivity is set equal to the H2O sensitivity, with a factor-2 systematic on their mixing ratios. This does not
   change whether a species is "needed" (Section 3 step 7), only its ratio.
2. HCN is in the calibration table for the closed source only. For the open source (E21) its sensitivity is the
   closed-source value times the open/closed N2 sensitivity ratio at 70 eV (3.09e-4 / 6.29e-4).
3. The computed cross sections are saved in `xs70.json`.

### Amendment 2 (2027-01-02, before any fit was run)

What was seen first: while checking the E21 file format, I printed which masses each ion-source mode sampled in each
minute around closest approach, and the mean C1 count rates of the four open-source masses within +/- 60 s
(masses 2, 18, 28, 44). No fit had been run and no other spectrum had been viewed.

Why the change: in the E21 file, TIME_CA is in milliseconds, and within +/- 60 s of closest approach the open-source
neutral beam (OSNB) mode sampled only masses 2, 18, 28 and 44. Full scans of masses 1 to 60 come only from the
closed source (CSN), which ran all through the pass. Section 3 step 3 (a full OSNB mass scan) cannot be done.

Changes:
1. E21 OSNB gives only H2/H2O (mass 2 over mass 18) and CO2/H2O (mass 44 over mass 18), after subtracting the
   fragment contributions of H2O at mass 2 and 18 from the NIST pattern. Sensitivities from the OS rows at 70 eV.
   Background for the OSNB masses: 600 to 1800 s before closest approach; a mass with no background samples there
   uses zero background, and this is reported.
2. The full species fit (Section 3 steps 5 to 7: CH4, NH3, extra species) runs on the E21 CSN spectra in the same
   +/- 60 s window, with the CS calibration rows, and on the E14, E17 and E18 CSN spectra.
3. S2 (wall-made H2) gains a same-flyby comparison: H2/H2O from E21 CSN divided by H2/H2O from E21 OSNB.
4. TIME_CA windows are applied after converting milliseconds to seconds.

### Amendment 3 (2027-01-02, after the E21 fits, before any other flyby was fitted)

1. Version-05 L1A files (T5, E14, E17, E18) have no rate columns. Rate = counts / 0.0311 s, the integration time
   given by every row of the version-06 E21 file (counts divided by rate is 0.0311 s in all 2,045 rows checked).
2. Scans are ordered by TIME_CA, not SCLK (SCLK is a text field in version 06). The E21 fits were rerun with this
   fix; the rerun replaces the first run.

### Amendment 4 (2027-01-02, after the first Titan fit failed, before any other change)

The first Titan T5 fit returned no N2. The reason: at mass 28 the C1 counter reads 0 in every scan below 1100 km
while C2 reads about 456 counts; the instrument hands the brightest masses to C2. Step 1 used C2 only when C1 was
above 5e5, which misses this case. New rule: also use C2 x k when C1 = 0 and C2 >= 3 (C1 = 0 cannot coexist with
real C2 counts of 3 or more, since k is about 2,400 to 3,900). In the Enceladus closed-source windows C1 is never
zero at mass 18 (checked for E21 and E14), so those fits are unchanged; all fits are rerun with the new rule.

### Amendment 5 (2027-01-02, after the rerun with Amendment 4)

The Amendment 4 threshold (C2 >= 3) was wrong: C2 records stray counts of 1 to 4 even when C1 works normally
(in E18, 279 rows with 1e3 < C1 < 5e4 have C2 of 1 to 6). With C1 = 0 at empty masses (for example 84 and 92 in the
E18 background window), those stray counts times k (about 2,600) became false signals and gave E18 a reduced
chi-square near 3,900. New threshold: C1 = 0 and C2 >= 50. Titan's mass-28 rows (C2 about 456) still switch.
All fits are rerun.

### Amendment 6 (2027-01-02): S5, the life versus non-life model comparison. Written before any S5 number was computed.

Section 5 said the Affholder et al. 2021 comparison runs only if the code is public. It is:
gitlab.com/antonin.affholder/enceladus_bayesian_methanogenesis, commit 337953ce (27 Jun 2022), MIT licence.
What I had looked at before writing this: the README, the licence, the start of `likelihoods.py`, the prior
bounds files, the header rows of the tables, the observation box file, and the count of each model label in the
tables. No fit or classification has been run.

**Inputs.** Only the plain-text simulation tables are used: `data/hydrothermal_methane/total_table.csv`
(their standard scenario, 40,000 simulations) and `data/higher_methane/total_table.csv` (their scenario with more
hydrothermal CH4). Each row has log10 R1 (H2:CH4), log10 FH2 and log10 FCH4 (escape fluxes, mol/yr) and one label:
uninhabitable (abiotic, conditions not habitable), habitable (abiotic, habitable but empty) or inhabited
(methanogens present). Their code is not run and their pickled `.npy` files are not loaded.

**Observation boxes.**
- Theirs (control): `data/observations/observations.csv`, R1 1.33 to 14, FH2 2.52e9 to 8.83e9, FCH4 6.31e8 to 1.89e9.
- Ours: R1 from H2/H2O (E21 open source, 16th to 84th percentile) and CH4/H2O (E21 closed source): lower bound =
  H2 p16 / CH4 p84, upper bound = H2 p84 / CH4 p16. Fluxes = mixing ratio x 6.3072e11 mol/yr, the water flux that
  their box implies (every bound of their box divided by the matching Waite 2017 ratio gives this number).

**Methods.**
1. ABC rejection: count the simulations of each label inside the box in all three variables.
   P(label | data) = n_in(label) / n_in(all). The priors are already built into the simulations
   (P(inhabited | habitable) = 0.5).
2. ABC random forest: `RandomForestClassifier(n_estimators=500, random_state=20270102, oob_score=True)` on the three
   log variables of all rows; report the class probabilities at the box centre (mean of the log bounds) and the
   out-of-bag accuracy.
If a box holds fewer than 20 simulations, method 1 is reported as "box outside the simulated range" and only
method 2 is used.

**S5a control.** With their box and the standard scenario, method 1 must give P(inhabited) larger than both abiotic
labels (the paper's result: abiotic-only hydrothermal activity is rejected). If it does not, the reuse is not
validated and S5b is not interpreted.

**S5b test.** Our box, both scenarios, both methods. Wording fixed in advance: if P(inhabited) > 0.5 in the
standard scenario, "the reanalysed ratios favour the methanogen model, as the paper found"; if it is below 0.5,
"the reanalysed ratios no longer favour methanogens". In both cases the note states that this is a model
comparison under the authors' assumptions, not a detection of life.

### Amendment 7 (2027-01-02): S6, per-flyby Bayesian posteriors and the E14 propene hint. Written before any S6 fit was run.

**Why.** S3 found propene (C3H6) "needed" on E14 only (delta BIC 16.0, 4.2 sigma). The same fits give delta BIC
9.7 (E17), 13.4 (E18) and 11.1 (E21 closed source) with mixing ratios of 5.7e-5 to 3.5e-4, just under the rules.
But the base fits are poor (chi-square 636 to 2,074 for 57 masses), so the per-mass errors used by delta BIC are
too small, and a misfit from imperfect cracking patterns could look like an extra species. S6 asks whether propene,
or any other S3 species, survives a posterior that includes a model-error term and is calibrated against simulated
spectra made with deliberately wrong patterns.
What I had seen before writing this: every number in `results/*_csn.json` (including the delta BIC values above) and
a timing run of the sampler on made-up data. No S6 fit, simulation or injection has been run.

**Data.** The window-minus-background spectra and per-mass errors of Section 3 (with Amendments 1 to 5), built by
the same code as `01_fit.py`, for E14, E17, E18, E21 (closed source) and Titan T5. The script first checks that it
reproduces `chi2_base` in `results/*_csn.json` to 0.1%; if not, S6 stops.

**Model.** y(m) = sum over species j of A_j P_j(m), with the Section 3 patterns P_j. Likelihood: Gaussian,
variance sigma_stat(m)^2 + (f mu(m))^2, where mu is the model and f is a free fractional model error (pattern and
calibration mismatch). Parameters: log10 A_ref (uniform over the NNLS value +/- 1 dex; ref = H2O, or N2 for Titan),
mixing ratios r_j = (A_j / s_j) / (A_ref / s_ref), each uniform on [0, R_j], and log10 f uniform on [-3, 0].
R_j: H2 0.2; CO2, CO 0.05; CH4, NH3, N2 0.02; HCN, C2H2, C2H4, C2H6 0.01. Titan: CH4 0.1, H2 0.05, Ar and the
hydrocarbons and HCN 0.01. Extra species (CH3OH, H2CO, C3H6, H2S, O2, PH3, CH3SH, DMS, CH3COOH): 0.01 (primary);
0.001 (sensitivity run only, since the Bayes factor depends on this width).
**Evidence.** Nested sampling (dynesty 3.2.0, static, 400 live points, dlogz 0.1, seed 20270102 plus run index)
for the base model and for base plus each extra species, one at a time. Bayes factor BF = Z(base + X) / Z(base).
P(present) is reported for prior odds 1 (one species alone) and 1/9 (look-elsewhere over nine species).

**Null simulations (false-alarm rate).** For each Enceladus flyby, 40 simulated spectra: truth = the base-model
posterior median of that flyby; every base pattern entry multiplied by exp(N(0, 0.2^2)) and renormalised (a new
draw per simulation), plus Gaussian noise sigma_stat; no extra species. Each is fitted with the nominal patterns,
base and base + C3H6. False-alarm probability at the observed BF = (1 + number of nulls with BF >= observed) / 41.
If the real-data f exceeds twice the median f of the nulls, the nulls are rerun once with 0.2 replaced by
0.2 x (real f / null median f), and both sets are reported. Any other extra species with BF > 20 on real data
gets 40 nulls of its own on that flyby.

**Injection.** For each Enceladus flyby, 20 further simulations as above, plus C3H6 at the E14 posterior median
mixing ratio (base + C3H6 model), with its pattern perturbed the same way. Recovered if BF > 20.

**Controls (must pass before the verdict is read).**
- C1 Titan: posterior median CH4/N2 in 1 to 4% and H2/N2 in 0.1 to 1% (the S0 rule).
- C2 Coverage: across all null simulations, the base-model 68% interval for CH4/H2O contains the truth in at
  least 60% of cases. If not, the posteriors are overconfident and the verdict is reported as not calibrated.
- C3 Sensitivity: a flyby where injected propene is recovered in fewer than 10 of 20 simulations is "blind at the
  E14 level"; its non-detection is not evidence against propene.

**Verdict rules for propene.**
- Per flyby: "supported" if BF > 20 and false-alarm probability < 0.05.
- Joint: sum of ln BF over the four Enceladus spectra, compared with the 40 sums of the null simulations (null i
  of each flyby summed). "Jointly supported" if the observed sum exceeds all 40 (p < 0.025).
- Wording fixed in advance: supported on any flyby and jointly: "propene is supported in the INMS plume spectra";
  jointly only: "a weak shared propene-like signal, not detected on any single flyby"; neither: "the E14 propene
  hint does not survive a posterior with a pattern-error term". Even if supported, the note says INMS at unit mass
  resolution cannot tell propene from other C3 species with the same main fragments (masses 39 to 42).

### Amendment 8 (2027-01-02, S6 run stopped before any result was written)

The first S6 run used dynesty's default sampler choice (random walk for 12 to 14 parameters). After 70 minutes
76 of the 77 real-data fits had finished and one (Titan) was still running at 1.7% sampling efficiency, with a
projected 4 hours left. No S6 output had been written or printed. Change: `sample='rslice'` and a vectorised
likelihood (same model). Nothing else changes. Timing runs of the new settings printed only the run time, log
evidence and f for Titan and E14 base: Titan log10 f = -0.06 (f about 0.9, at the top of the prior) and E14
log10 f = -0.39 (f about 0.4). Those numbers are now known; they change no rule.

### Amendment 9 (2027-01-02): S6b, isotopologues added. Written after the S6 Titan control (C1) failed, before any S6b fit.

**What had been seen.** The S6 real-data fits: Titan C1 failed (CH4/N2 0.99%, H2/N2 1.4%, f about 0.9), and
propene ln BF of 3.5 (E14), 1.4 (E17), 4.1 (E18) and 3.0 (E21). A diagnostic of the Titan least-squares fit showed
that masses 17 and 29 give most of its chi-square (mass 29: data 9.7e5, model 3.6e3 counts/s). `01_fit.py` skips
every isotopologue row of the calibration table, so 14N15N (mass 29) and 13CH4 (mass 17) cannot be fitted.
The S6 null and injection simulations were still running and had not been looked at. S6 is reported as registered;
S6b is a second attempt, written after a failure, and is labelled that way everywhere.

**Change.** For each base species that has an isotopologue row in the flight calibration table (closed source,
70 eV, primary filament), add that row as a free species, with pattern and sensitivity built exactly as for the
parent rows: N2(ISO) and CH4(ISO) and Ar(iso) for Titan; N2(ISO), CH4(ISO) and CO(iso) for Enceladus. Prior
mixing ratio uniform on [0, 0.05] for N2(ISO) and [0, 0.01] for the others. Nothing else changes (same model-error
term, sampler and priors). No per-mass error floor is added.

**Order and rules.** Titan runs first, with the unchanged C1 rule. The implied 14N/15N = 2 x N2 / N2(ISO) is
reported as a diagnostic (no pass rule). If C1 fails, S6b stops and no Enceladus fit is rerun. If C1 passes, the
Enceladus real-data fits, null simulations and injections of Amendment 7 are rerun with the isotopologues, and
every Amendment 7 rule applies unchanged.

### Amendment 10 (2027-01-02): K-test, a direct check of the C2 scale factor k. Written before any k check was run.

**Why.** After Amendment 9 the Titan gate still failed, and the fit gave 14N/15N = 76 (49 to 127), against about
168 for Titan's N2. One explanation: mass 28 at Titan is read only by the C2 counter (C1 reads 0) and scaled by
k = median C1/C2 over rows with 1e3 < C1 < 5e4 (k = 3,164 for E14; the Titan value is in the fit output), while mass
29 is read by C1. If k is wrong at the brightest peaks, N2 is wrong. The Titan isotope ratio is NOT used to set k.

**Data.** The Titan T5 files used in S0 (200510618, 200510619), closed source, DATA_RELIABILITY = 0.

**Checks.**
- K1 (count-level dependence): C1/C2 in rows where both counters read (C1 > 0, C2 >= 50), binned by C1 counts
  (decades from 1e3 upward), all masses pooled. Reports the median ratio per bin and the number of rows.
- K2 (same mass, two counters): at mass 28 only, rows where C1 > 0 and C2 >= 50 (expected at higher altitudes on
  the way in and out). Median C1/C2 and its bootstrap 68% range.
- K3 (fragment ratio, independent of C1/C2 overlap): in the S0 window (altitude < 1100 km), k_frag = k x
  [(R14 - CH4 part) / R28] / (P14 / P28), where R is the mean rate, P the flight-calibration N2 pattern (closed
  source, 70 eV), and the CH4 part of mass 14 is R16 x (P14/P16 for CH4). 68% range by bootstrap over scans.

**Rule.** k is "confirmed" if K2 (or, if K2 has fewer than 20 rows, the highest K1 bin with at least 20 rows) and
K3 each lie within 20% of the k that the fits used. k is "off" if K3 and either K2 or the top K1 bin both differ
from it by more than 30% in the same direction. Otherwise "inconclusive".
If k is "off", the Titan S6b gate (Amendment 9 model) is rerun once with mass 28 rescaled by K3 / k, labelled as a
third attempt written after two failures; the C1 rule is unchanged. The Enceladus spectra are not changed (no mass
switches to C2 there, Amendments 4 and 5).

### Amendment 11 (2027-01-02): S7, propene against a base model with a catch-all heavy component

Written after seeing all S6 results (Amendments 7 to 10): propene ln BF 3.53, 1.40, 4.08, 2.96 (E14, E17, E18,
E21); CH3SH ln BF 111 to 311 and DMS 37 to 308 on every flyby; no null ln BF above 0; Titan C1 and coverage C2 failed.
No S7 number has been computed.

**Why.** The S6 nulls came from the base model, which misses structure at the heavy masses. So the S6 false-alarm
p compared propene with a perfect base model. S7 asks whether propene still helps when the base model is allowed to
fit that heavy structure.

**Catch-all (HEAVY), primary.** For each spectrum (real or simulated): fit the Amendment 7 base species by
non-negative least squares, weighted by 1/sigma. Take the residual at masses 43 to 60, set negative values to 0, and
normalise it to sum 1. This is the HEAVY pattern, with the sensitivity of the reference species (H2O). Its prior is
uniform on [0, R_H], where R_H = 10 x (residual sum / the NNLS water amplitude). HEAVY has no peaks below mass 43, so
it cannot take up propene's main fragments (masses 39 to 42). The same procedure runs on every simulated spectrum.

**Fits.** The same as Amendment 7 (dynesty rslice, nlive 400, dlogz 0.1, pattern-error term f), with base + HEAVY
as the new base. Propene ln BF = ln Z(base + HEAVY + C3H6, R 0.01) - ln Z(base + HEAVY).

**Simulations.** Per Enceladus flyby: 40 nulls and 20 injections (C3H6 at the S6 E14 median, 5.86e-5 of water),
drawn from the base + HEAVY median fit with patterns perturbed by lognormal sd s. To save about 3 hours, only one
simulation set runs: s = 0.2 x max(1, f_real / f_null,S6), with f_real from the S7 real fit and f_null,S6 the S6
null median f at sd 0.2. This stands in for the Amendment 7 conditional rerun.

**Sensitivity (real data only).** Base + CH3SH + DMS (each R 0.01) in place of HEAVY, with and without C3H6.

**Rules.** Unchanged from Amendment 7: a flyby is supported at ln BF > 3.0 and p < 0.05. Joint: observed ln BF sum
above all 40 null sums. C2 is reported again. C1 (Titan) is not rerun: it failed, so the S7 verdict is also reported
as not calibrated. The result that S7 can still give: whether the propene preference survives a heavy catch-all (at
least one flyby with ln BF > 3.0), or is taken up by it (no flyby above 3.0).
