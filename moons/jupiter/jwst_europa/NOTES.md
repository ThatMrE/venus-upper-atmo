# Europa surface organics and plume water in JWST NIRSpec: results

Rules: [`PREREGISTRATION.md`](PREREGISTRATION.md), committed 2027-01-02 before any spectrum was downloaded, with
two dated amendments. Code: `01_tests.py`, `02_figure.py`. Numbers: `results/jwst_tests.json`. PSG configs and
models: `psg_*.txt`. Data: MAST programmes 1250, 1373 and 2060 (level-3 cubes).

![JWST plume test](jwst_plume.png)

## Summary

| Test | Result | Verdict |
|---|---|---|
| J2a Enceladus plume H2O (control) | template SNR 19.2, p = 0.002 (the floor for 425 positions) | Pass |
| J2b Europa plume H2O | SNR -0.9, p = 0.62 | No water. 3-sigma limit Q < 131 kg/s on 23 Nov 2022 |
| J0a Io SO 1.707 micron emission (control) | p = 0.76 | Fail |
| J0b Io SO2 4.07 micron absorption (control) | p = 0.18 | Fail |
| J0c Europa CO2 4.27 micron absorption (control) | p = 0.26 | Fail |
| J1 Europa organics (6 bands, CO2-rich over CO2-poor) | no band passes; 3.38 micron gives p = 0.005 on Europa, Ganymede, Callisto and Io alike; 3.42 micron has no fit points | Uninformative: controls failed |

## What this means

1. The plume branch works. The same code that finds Enceladus's water at SNR 19 finds nothing off Europa's disk.
   The limit, about 130 kg/s, sits below the roughly 300 kg/s level of the published JWST result and far below
   the roughly 7,000 kg/s reported from Hubble in 2014 (Roth et al. 2014). It is one epoch (23 Nov 2022): a plume that switches on
   and off can still hide between epochs.
2. The band branch does not work yet, and the controls caught it. It missed Europa's CO2, which is known and
   mapped, and Io's SO2 frost. Injected bands 10% deep were recovered only 10% of the time. The reason: the spectra
   were not divided by the solar spectrum, so solar lines and water-ice structure produce features as strong as
   CO2 at the comparison positions (a post-hoc check with comparison positions limited to 3.7 to 5.2 micron still
   gives p = 0.20 for CO2). No organic limit can be claimed from J1.
3. The false-positive check did its job. The 3.38 micron "signal" fires on all four moons, including Io, which
   has no organic surface. It is a numerical artifact: the pre-registered masks leave 15 fit points over 0.009
   micron, the polynomial fits the noise exactly, and the statistic divides by almost zero. Without the control
   moons this would have looked like an aliphatic C-H detection on Europa at p = 0.005.

## Second try at the band test (Amendment 3, registered and pushed before the rerun)

Changes: spectra divided by a PSG model of reflected sunlight at each moon's geometry (`psg_sun/`), a quadratic
plus fixed-width Gaussian statistic, masks cut to +/-0.03 micron, and a 30-point minimum. Code: `03_band_v2.py`.
Numbers: `results/band_v2.json`.

| Check | Result | Verdict |
|---|---|---|
| J0a Io SO 1.707 micron | p = 0.81 | Fail |
| J0b Io SO2 4.07 micron | p = 0.94 | Fail |
| J0c Europa CO2 4.27 micron | p = 0.16 | Fail |
| J0d 5%-deep injected bands on the Europa ratio spectrum | 98% recovered | Pass |
| 3.38 micron artifact | gone (p = 0.47 to 0.84 on all four moons) | Fixed |

The controls failed again, so J1 is not validated and, as registered, the band work stops here. For the record, no
Europa band reached p < 0.00167 (lowest: 3.29 micron, p = 0.019, with Ganymede at p = 0.035 at the same place).

Why, from one after-the-fact look (not a test): Europa's CO2 band is real and about 14% deep in the disk spectrum,
but it is about 0.05 micron wide on a sloping continuum, so a +/-0.06 micron quadratic absorbs most of it. And 15% of
all comparison positions score as high as CO2, led by 3.0 to 3.2 micron, where the real structure of water ice looks
like narrow bands. The test finds narrow injected bands well; it cannot tell a broad known band from ice structure.
A third version would need lab band shapes as templates and would leave the 2.9 to 3.7 micron ice band out of the
comparison positions. That would be a new registration, and it is not done here.

## Limits and next step

- J2b assumes the same outflow speed as Enceladus and radial expansion, and uses Q_Enc = 300 kg/s
  (Villanueva et al. 2023) as the reference.
- Europa's off-disk spectrum is dominated by scattered disk light with solar absorption lines (see the figure).
  The cubic continuum removes its slope but not its lines, so the limit depends on how well that light is
  modelled. The surrogate scatter (standard deviation 2.0, not 1.0) is folded into the 3-sigma limit
  (Amendment 1.3), which partly covers this.
- Next for J1: divide by a solar model (or a PSG surface model) before the band statistic, shrink the masks so
  every test band keeps at least 30 fit points, and re-register the test before rerunning.
