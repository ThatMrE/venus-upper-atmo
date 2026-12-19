# How could the acid-made dyes form in the Venus clouds?

Written 2026-12-19. This is a planning note, not a registered test. Tags: [V] read in a source, [C] my calculation, [I] my inference, [NV] not verified.

## 1. What has to be made

The dye reading needs protonated dienals and dienones: chains made when small aldehydes with a carbon next to the C=O (acetaldehyde, propanal, acetone) join three at a time in strong acid. Formaldehyde cannot do this on its own, because it has no such carbon. [V: `aldehyde_acid_bands.md`, `acid_stable_dyes.md`]

The amount needed, from the modelled droplet absorption at 375 nm of 1278 per cm (Spacek et al. 2026) [V]:

| Absorption per dye molecule (per M per cm) | Carbons per dye | Share of carbon that ends up as dye | Carbon needed (M) | Times the modelled supply (0.14 mM) |
|---|---|---|---|---|
| 100,000 | 6 | all | 0.077 | 550 |
| 30,000 (central guess) | 6 to 9 | all | 0.26 to 0.38 | 1,800 to 2,700 |
| 10,000 | 9 | all | 1.15 | 8,200 |
| 30,000 | 6 to 9 | 5% | 5 to 8 | 37,000 to 55,000 |

[C] The absorption strength of the protonated dienal is not measured [NV]. That is why the lab band strength comes first. Per carbon atom, these small dyes absorb about 2 times more than the 50-carbon absorber Spacek assumed (3,300 to 5,000 against 2,000), so they ease the gap slightly but do not close it. [C]

The 0.14 mM is the modelled steady amount of formaldehyde and its first products in the droplets. It already counts uptake and loss with falling droplets. The authors call it a reasonable lower limit. [V, Spacek et al. 2024]

## 2. Candidate pathways

### A. Carbon monoxide plus formaldehyde (the only route shown to work in acid)

1. Sunlight splits hydrogen sulfide. The free hydrogen atoms turn CO into HCO and formaldehyde, at 1 to 50 parts per trillion near 60 to 70 km. [V, Spacek 2024]
2. In the droplets, CO is held as [HCO]+. It joins formaldehyde to make glycolic acid. This is the first carbon to carbon bond, and it is proven with carbon-13 labels. [V, Spacek 2024]
3. Glycolic acid is stable for weeks, then slowly forms coloured, glowing products (days at 100 C). [V]

Weak points:
- The products seen so far look like brown tar, with too much red absorption. They are not the sharp 365 nm band with a steep red edge. [V, Spacek 2026]
- All the lab runs were hot (100 to 120 C). Nobody has looked at 250 to 300 K, where the upper cloud is.
- Supply: the gap above is for this route.

Levers that could shrink the gap [I]:
- Nitric oxide: if lightning is absent and NO is near zero, formaldehyde rises about 50 times. [V, Spacek 2024]
- Hydrogen sulfide: the model uses H2S at surface equilibrium. Probes reported much more (Pioneer Venus about 3 ppm below 20 km; Venera 13 and 14 about 80 ppm, "commonly considered incorrect"). If the hydrogen source scales up, formaldehyde may scale with it. That scaling is my assumption and must be modelled. [V for probe values via `sulfur_h2_nh3_cloud_level.md`; I for scaling]
- Carbonyl sulfide hydrolysis gives H2S. So carbonyl sulfide mixed up from below is a possible hidden hydrogen source. [I]

Together, the NO lever and more H2S could plausibly bring a 1,000-times gap into the range of 10 to 100. That is not shown. [I]

**Update, Amendment 21 (registered model run, `lnms_deconvolution/NOTES.md`):** my reduced model reproduces the paper's NO effect only when oxygen at 60 to 70 km is at or below about 1 ppb. Oxygen, not NO, controls the formaldehyde supply: above a few ppb of O2, HCO reacts with O2 before NO matters. With no NO and little O2, the carbon flux into droplets is 5.6e9 to 9e11 atoms per cm2 per s, against 4e8 to 7e9 needed, if the formaldehyde is locked into glycolic acid. That lock-in is an untested assumption (lab evidence is for hot, concentrated mixtures). The 1,000-times gap could fail only if dissolved formaldehyde does build up as a stable product. Oxygen at cloud level is unmeasured (observed limit 300 ppb above 58 km; models predict more).

### B. Two- and three-carbon aldehydes joining in acid (matches the spectrum, no known source)

This is the route the band positions point to, but it needs acetaldehyde, propanal or acetone in the droplets. No Venus model makes them. Possible sources:

1. **Glyoxal from HCO.** Two HCO radicals can join into glyoxal. A calculation gives a rate of about 4e-13 cm3/s, about 200 times slower than the main HCO + HCO channel (7e-11), and no measured branching ratio was found ([a 2015 theory paper, J. Phys. Chem. A](https://digital.library.unt.edu/ark:/67531/metadc699769/m2/1/high_res_d/jp512432q.pdf)). [V for the computed rates] Glyoxal also cannot join in the aldol way, so it would need further steps. Weak. [I]
2. **Breakdown of larger hydroxy acids.** Strong acid is believed to split hydroxy acids into an aldehyde plus CO (lactic acid to acetaldehyde). [NV: a search found only indirect patent evidence ([US 4663479](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4663479), [US 3948986](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3948986))] For glycolic acid, this runs back to formaldehyde plus CO, so it makes no new two-carbon aldehyde. A three-carbon acid would be needed first. [I]
3. **Meteors.** Intact meteoric carbon is about 14 kg per day [V, Carrillo-Sanchez et al. 2020 via `organic_uv_absorber.md`]. That is about 2e3 carbon atoms per square cm per second [C], far too little, and most of it arrives below the clouds.
4. **The surface and volcanoes.** At 740 K and 92 bar in carbon dioxide, methane and other small organics sit at negligible levels. [I, not computed]
5. **Life.** Organisms could make small aldehydes. That is a guess with no evidence. If the dyes need a source that no chemistry supplies, the question becomes sharper, not answered. [I]

### C. Mixed routes

- Formaldehyde added to a small amount of acetaldehyde gives crossed products (acrolein-type) that extend chains faster. This would stretch any small two-carbon supply. [I, NV]
- Glycolic acid products and aldehydes may share steps. The lab mix in `venus_uv_osso/enal_tddft/LAB_PROTOCOL.md` step 5 already tests formaldehyde and acetaldehyde separately.

### D. Dyes made from carbon monoxide alone

Croconic acid and related ring acids absorb from about 200 to 450 nm and are named as candidates (Spacek 2026) [V]. Making them from CO needs a strong reducing metal, which the clouds do not have. [I]

## 3. Ranking and tests

| Route | Chemistry shown in acid? | Gives the right bands? | Supply | Next test |
|---|---|---|---|---|
| A. CO + formaldehyde, through glycolic acid | Yes | Not so far (tar) | About 1,000 times short; levers could narrow it | Glycolic acid in 75 to 96% acid at 250 to 300 K for weeks; record the spectrum and the share of carbon that becomes dye |
| B. Two- and three-carbon aldehydes | Yes | Yes (band positions) | No source known | Photochemical model with a C2 network (HCO + HCO, HCO + formaldehyde); probe search for acetaldehyde |
| C. Mixed | Partly | Unknown | Small boost to A or B | Formaldehyde plus 1% acetaldehyde in cold acid |
| D. CO alone | No | Possibly | No reducing agent | None until a route appears |
| Life | Unknown | Unknown | Unknown | Not testable remotely |

Three things would move this most:
1. **Lab, cheapest first:** the absorption strength of the protonated dienal. It sets the size of the gap.
2. **Lab:** cold glycolic acid. Does route A ever give a discrete 365 nm band instead of tar?
3. **Model:** rerun the formaldehyde photochemistry with zero NO and H2S at the probe-reported values. Does the gap fall below about 10?

A probe mass spectrometer that measures H2S, formaldehyde, glycolic acid and acetaldehyde in the upper cloud would test all four routes at once.
