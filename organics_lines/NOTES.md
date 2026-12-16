# Small-molecule search in public millimetre spectra of Venus: notes

Pre-registration: `PREREGISTRATION.md`, commit 6f81fe0 (before the search), Amendment 1 commit b51df3f (before the
new spectra were extracted).

Scripts
- `01_build_spectra.py`: Venus-frame l:c stacks for JCMT 2022, 2023, 2025 (J22, J23, J25), ALMA 12 m 2019 (A12), ACA 2019 (ACA).
- `03_build_extra.py`: Amendment 1 sets: ALMA total power 2022 (TP21), ACA 7 m 2022 (ACA21), ALMA total power 2016 (TP16).
- `02_search.py spectra.npz[,extra.npz] catdir catdir.cat results.json`: the matched filter, null and injection.
- `04_figure.py results.json organics_mm_search.png`.
Outputs: `results.json`, `search.log`, `organics_mm_search.png`. Spectra and archive downloads are in the session
scratchpad and are not preserved. The JCMT index and files are the phosphine-test ones (see ../jcmt_phosphine/NOTES.md).

## Changes to the plan

1. JCMT stacking: the first version kept only grid points covered by every observation, which cut J23 to 0.74 GHz
   because the LO tuning differs between nights. Changed before the search was run to: remove each observation's
   linear trend, then keep grid points covered by at least 90% of the total weight. The pre-registration only said
   "stacked with weights 1/rms^2", so this fills in a detail.
2. Lines closer than one FWHM share a box (the box model sums them), so blended lines are not counted twice.
3. Added CO, 13CO and C18O to the control masks for the Amendment 1 sets (CO lines are in TP16).

## Results

Positive controls (z >= 4 needed for a set to count as sensitive):
- J23: SO2 z +5.3 (FWHM 2) and +4.6 (FWHM 5); HDO +3.9 and +3.3. Sensitive.
- A12: HDO +5.9 and +4.7. Sensitive (archive-cube scale: the cube shows about 15% of a disc-wide line).
- J22 (HDO +3.0, SO2 -1.6), J25 (HDO +2.4, SO2 +0.9), ACA (SO +0.6): controls fail. Reported, not used for limits.
- TP21 (HDO +2.1), ACA21 (HDO -0.9), TP16 (SO2 -0.1, C18O +3.0 at FWHM 5): controls fail. In TP21 the HDO 225.9 GHz
  line is barely visible; the total-power pipeline removes baselines and probably most of the broad Venus lines.

Search result: no tested species shows absorption with z >= 3 in any set. Every |z| >= 3 result is either a control
or emission-signed (ACA HO2 at 262.004 GHz sits on the last channels of a window, an edge effect; ACA21 H2CS -3.2,
KCl -3.4; J22 C2H5OH -3.1 at FWHM 5).

Formaldehyde: not tested in a sensitive set. JCMT and the ALMA 12 m windows hold no H2CO line. The ACA 2019 windows
hold one weak line. The three archive sets that hold strong H2CO lines (225.698, 218.476, 218.760 GHz) fail their
positive controls. H2CO z values there: TP21 -0.7, TP16 -1.5, ACA21 +0.9, so no narrow line is seen, but no calibrated
limit can be set.

3-sigma limits in the sensitive sets (FWHM 2 km/s; column N for continuum Tb 300 to 250 K and Tex 200 K; the ppb
column divides by a rough air column of 4.6e23 cm^-2 above 70 km and is only an order of magnitude):

| Set | Species | Lines | z (FWHM 2 / 5) | N limit (cm^-2) | Rough ppb above 70 km |
|---|---|---|---|---|---|
| J23 | CH3OH | 6 | -0.1 / -0.1 | 8.8e14 to 1.5e15 | 1.9 to 3.2 |
| J23 | NH2CHO (formamide) | 1 | +0.4 / +0.3 | 2.0e13 to 3.3e13 | 0.04 to 0.07 |
| J23 | CH2NH | 5 | -1.7 / -1.5 | 8.0e13 to 1.3e14 | 0.2 to 0.3 |
| J23 | CH3COCH3 (acetone) | 60 | +0.3 / +0.3 | 5.9e14 to 9.9e14 | 1.3 to 2.2 |
| J23 | H2O2 | 1 | +0.8 / +1.0 | 1.6e15 to 2.7e15 | 4 to 6 |
| J23 | HNO3 | 111 | +0.1 / +0.2 | 1.8e15 to 2.9e15 | 4 to 6 |
| J23 | CH3OCH3 | 15 | -0.5 / -0.6 | 2.2e15 to 3.6e15 | 5 to 8 |
| J23 | CH3NH2 | 43 | -0.4 / -0.2 | 4.3e15 to 7.2e15 | 9 to 16 |
| A12 | CH3CHO (acetaldehyde) | 7 | +0.1 / +0.1 | 3.5e15 to 5.9e15 (cube scale) | 8 to 13 (x about 6.6 for the cube response) |

HCOOH, HO2 and NO have only weak lines in these bands, so their limits are not useful. HCN, HNC, CS, H2S and ClO have no
catalogued line in any set (HCN 265.886 GHz sits just below the JCMT coverage).

Limits of this test
- Narrow lines only (FWHM 2 and 5 km/s), so it probes the mesosphere above about 70 km. Broad, pressure-broadened
  absorption from the upper cloud is removed by the cubic baseline and is not tested.
- Line strengths at a single temperature (200 K) and a single contrast factor. The ppb column is rough.
- Archive products, not my own calibration. The total-power products look baseline-subtracted.

## SOIR gas-phase infrared search (Amendment 2)

Run: `python3 -I 05_soir_gas.py <soir npz dir> <calib dir> <hitran par dir> soir_gas_results.json` (log in
soir_gas.log, figure from 06_soir_figure.py in soir_gas_search.png). HITRAN line lists 2450 to 3350 cm-1 from the
HITRAN API on 2026-12-16.

692 of the 1,019 order files have spectra at 70 to 100 km and line-list coverage. 639 of them gave a shift fit with
z >= 5. The positive control passes: HCl z = +8.8 (p = 0.009, the smallest p the 104 null shifts allow).

| Species | Files | Spectra | z | 3-sigma limit, model scale | Limit scaled by the HCl control |
|---|---|---|---|---|---|
| HCl (control) | 508 | 3,619 | +8.8 | detected, x = 8.4 ppb on the model scale | |
| H2CO (formaldehyde) | 507 | 3,397 | -0.5 | 0.41 ppb | 5 to 20 ppb |
| CH4 | 507 | 3,397 | -0.7 | 0.22 ppb | 3 to 11 ppb |
| C2H6 | 379 | 2,919 | -1.2 | 0.63 ppb | 8 to 30 ppb |
| OCS | 507 | 3,397 | +0.1 | 1.7 ppb | 20 to 80 ppb |
| C2H4 | 380 | 3,244 | -0.8 | 3.8 ppb | 45 to 180 ppb |
| CH3Cl | 387 | 2,953 | -1.3 | 6.0 ppb | 70 to 290 ppb |
| HCN | 507 | 3,397 | -0.8 | 9.9 ppb | 0.1 to 0.5 ppm |
| C2H2 | 465 | 3,111 | -0.6 | 23 ppb | 0.3 to 1.1 ppm |
| NH3 | 507 | 3,397 | +0.6 | 0.15 ppm | 2 to 7 ppm |
| PH3 | 507 | 3,397 | +1.0 | 0.47 ppm | 6 to 22 ppm |
| H2S | 507 | 3,397 | +1.1 | 8 ppm | 0.1 to 0.4 per mil |

No species reaches z >= 3. Injection at 5 null sd was recovered at z >= 3 in 95 to 100% of trials, at 3 null sd in
20 to 75% (about half is expected).

Scale. The fitted HCl abundance (8.4 ppb) is 12 to 48 times below the published SOIR HCl of 0.1 to 0.4 ppm above
70 km (Mahieux et al. 2015). The simple air column and saturation of strong lines both push the model scale low. The
last column multiplies the limits by that factor, so it is the more honest number. Weak, unsaturated bands such as
H2CO should sit nearer the model scale, so the true limit is probably between the two columns.

Choices the amendment did not fix (made before looking at species fits):
- Control abundances for the shift fit and the line mask: CO2 0.965, H2O 1 ppm, HCl 0.2 ppm, HITRAN HDO times 150 for
  the Venus D/H.
- For the HCl control the mask uses CO2 and H2O lines only (masking HCl lines would remove the control).
- The 0.2 cm-1 mask margin: the control template evaluated at shifts of -0.2 to +0.2 cm-1, maximum taken.
- Line strengths scaled to 200 K with rotational partition ratios (296/T)^1 for linear and ^1.5 for other
  molecules. No vibrational partition term.
- The shift d is chosen with HCl inside the control template, so the HCl z is mildly favoured. The null curve
  (figure) shows the HCl peak at D = 0 is twice the largest shifted value, so this does not change the result.

Formaldehyde result in one line: not detected at 70 to 100 km, 3-sigma limit about 0.4 ppb on the model scale and
5 to 20 ppb after the HCl scale correction. CH3OH and HCOOH have no HITRAN lines here and stay untested in the IR.

## TP21 reprocessed from the raw data, no baseline subtraction (Amendment 3B)

Processing (07_tp21_raw.py, CASA 6.7.6). ASDM uid://A002/Xf8816f/X749f went through these steps:
- importasdm with autocorrelations only, plus the online flags.
- applycal with the observatory's stored Tsys, sky and Jy/K tables.
- sdatmcor with the pipeline parameters.
- No sdbaseline.
- tsdimaging per spw, all 4 antennas, source frame.

The spectrum (08_tp21_spectrum.py) is the mean of the 3 x 3 centre pixels, y = S / median - 1.

Deviations from the amendment:
- Applycal selects autocorrelations with antenna='*&&&', as the pipeline does.
- The total-power filter rolls off over about 100 channels at each band edge, where y falls to -1.5. Channels outside
  |y| < 0.05, plus 30 more on each side, are dropped.
- The pipeline's own flag templates and its Tsys flagging stages were not rerun. The stored Tsys table already
  carries their flags.

Result (02_search.py unchanged; search_tp21raw.log, results_tp21raw.json, figure tp21raw_search.png):
- Positive control HDO 225.897 GHz: z = +2.6 (FWHM 2) and +3.6 (FWHM 5), p = 0.008. A dip of about 1.5e-3 shows at
  line centre. That is better than the archive cube (+2.1) but below the z >= 4 bar, so under the pre-registered rule
  the set is reported as insensitive and gives no limits.
- SO2 control: no lines with useful strength in these windows (z -0.4 / -1.1).
- Formaldehyde 225.698 GHz: z = -0.59 / -0.48. Under the rule this does not count as a limit. The formal 3-sigma
  Neff would be 2.3e13 to 4.2e13 cm-2.
- No species reaches z >= 3. The largest values are CH3CN +1.2 and H2O2 +1.1.
- Spectral baseline: standing-wave ripple of about +/- 0.005 over 100 MHz in spw 19. The cubic in the +/- 40 km/s
  window removes most of it, but it limits sensitivity to lines of 1e-3.

Reading: removing the baseline subtraction brought the HDO line back from z 2.1 to 3.6, so the archive baseline fit
was part of the problem. Ripple and short integration (4 x 11 min) are the rest. A formaldehyde line of the depth
HDO shows would have been seen, but the pre-registered bar was not met, so this stays a non-result rather than
a limit.
