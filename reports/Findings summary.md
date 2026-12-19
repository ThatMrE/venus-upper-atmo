# Venus cloud reanalysis: summary of findings

{Author name}. December 2026. Not peer reviewed. Full detail: `reports/Venus clouds preprint.md`, `lnms_deconvolution/NOTES.md`, and the pre-registered rules in `organics_lines/PREREGISTRATION.md`.

## Bottom line

None of the claimed signs of life in or above Venus's clouds holds up when you rerun it on its own public data. Three real puzzles remain: SO2 vanishing inside the clouds, an unidentified ultraviolet absorber, and large "mode 3" particles of unknown composition. A fourth puzzle comes from the 1978 Pioneer Venus probe: a real phosphorus ion. The data allow non-biological explanations for all four, but none of them is fully solved. The most useful new result is about water. The cloud layer at 60 to 65 km holds too much water for any SO2 sink that uses water up, and that includes a light-driven (possibly biological) sulfur cycle. My attempts to measure deep SO2 and water from 2011 on with infrared spectra failed their own validation checks, so radio data are now the only open route for that.

Labels used below: **registered** means the test and its decision rule were committed to the repository before I looked at the data. **Post hoc** means the analysis came after seeing the data; treat those results as leads, not tests.

## Chemistry that might be new

The reruns turned up five patterns worth a closer look. None is a detection and none needs biology. Each has a cheap lab test. Full write-up with figures: preprint Section 5.

| Lead | Status | What the data show | Cheapest test |
|---|---|---|---|
| Phosphorus ion in the 1978 mass spectra (section 4) | Post hoc | Follows the incoming air. In the cloud it behaves like free phosphorus atoms, not phosphine. Fits phosphorus in cloud particles broken up on the hot filament | Lab scans of phosphorus compounds on a hot-filament ion source |
| Mass-47 ion below the clouds | Post hoc | An excess that follows water and hydrogen sulfide. If it is sulfur organics, about two thirds methanethiol and one third ethanethiol. A mix with none also fits | One lab ratio: mass-48 ions per SO2 ion for pure SO2 (the methanethiol reading needs under 0.62) |
| Material made in the hot inlet (section 5) | Registered: not benzene. Reading post hoc | Mass 78 appears only once the inlet passes about 253 °C and matches benzene in 2 of 5 checks. The "FeO" signal follows it | Heat acid droplets with candidate organics in a copy of the inlet |
| Acid-made organic dyes as the UV absorber (section 2) | Registered: fits, not preferred | Lab band positions fit as well as iron chloride plus SO2, as a young mixture | Lab band strengths in 75 to 96% acid at cloud temperatures |
| Elemental sulfur as a water-free SO2 store (section 3) | Registered: open | Every other named solid fails the four criteria | A lab rate for carbon monoxide turning SO2 into sulfur in acid |

Rerun check (December 2026): every failed, negative or untestable registered test was rerun with unchanged code and reproduced (`research_notes/failed_tests_rerun.md`).

## 1. The claimed biosignatures do not survive

| Claim | Data | Result |
|---|---|---|
| Phosphine inside the clouds (mass 34) | Pioneer Venus mass spectrometer, 1978 | Hydrogen sulfide fits the 19 counts as well as phosphine. The instrument could not separate the two (resolving power about 500, against about 3,500 needed). Phosphine is not required. |
| Phosphine above the clouds | ALMA 2019 | At positions with no line, the original baseline method makes "3 sigma" features in 30 to 80% of spectra. The archive cube also shows only about 15% of a real disc-wide line. Not detected. |
| Phosphine, all JCMT data 2017 to 2025 | 692 spectra, **registered** | No campaign passes the rule (p values 0.09 to 1.00). The 2023 campaign excludes a disc-wide line deeper than about 8e-5 of the continuum. Side finding: the JCMT velocity keyword is wrong by up to 47 km/s. |
| Glycine | ALMA compact array, 2019 | Signal-to-noise of -0.2 to -3.4, against the claimed 16.7. Not supported. |

**Why the claims failed:** each one depended on a choice made after seeing the data (baseline order, line sign, fragment ratios, velocity frame). With correlated noise, those choices produce false "3 sigma" features. The ALMA response factor and the JCMT velocity keyword were two more hidden scale factors.

## 2. The ultraviolet absorber

I fitted MESSENGER spectra (310 to 690 nm) with a layered cloud model. Reference fits: ferric chloride rms 0.0501; ferric chloride plus SO2 0.0305.

- **Ferric chloride:** ruled out on chemistry and supply, not on spectrum. It needs about 10 M chloride, which leaves the droplets as HCl. It also needs at least about 1e16 Fe per cm2, while no supply route gives more than about 1e14. The Pioneer Venus "iron" signal at mass 72 follows an instrument artifact (section 5). The user's own earlier analysis also concluded that ferric ions cannot persist in the upper cloud.
- **OSSO:** fits only if its band sits near 316 nm, and even then it needs about 250 times the photochemical column. Unlikely.
- **Broad organics** (fulvic acid, tholin, power-law and exponential shapes): all disfavoured once SO2 is included.
- **Acid aldol products (aldehyde oligomers in concentrated sulfuric acid):** the leading candidate.
  - Bands measured in the lab (Van Wyngarden 2015: 270, 365, 458 nm) fit as well as ferric chloride plus SO2 (rms 0.0335 to 0.0337, **registered**, Amendment 14).
  - The fitted 458/365 ratio (0.023 to 0.027) meets the published droplet limit (under 0.042). That means a young mixture dominated by the 365 nm product.
  - The quantum-chemistry (TD-DFT) band positions failed their registered test. A ladder shifted 15 nm bluer gives the best fit of any absorber (rms 0.0273), but that is **post hoc**.
- **What would settle it:** lab spectra of crotonaldehyde, sorbaldehyde and octatrienal products in 75 to 96% sulfuric acid at 250 to 300 K. The first measurement needed is the band strength of the 365 and 458 nm products. The protocol is written (`venus_uv_osso/enal_tddft/LAB_PROTOCOL.md`).

## 3. The SO2 sink and the missing oxygen

SO2 falls from about 130 ppm below the clouds to under 1 ppm above them. Gas chemistry alone leaves about 100 ppm at 70 km, so something inside the clouds removes it.

- **Delivered reagents fall short by 4 to 6 orders of magnitude:** meteoric iron, dust salts, polysulfur, and dissolution in the droplets.
- **Oxidation by photochemical O2 cannot be the main route:**
  - Slow mixing that removes SO2 would leave 1 to 4 orders more O2 above the clouds than observed.
  - Each O atom from CO2 photolysis leaves a CO molecule behind. CO rises only 10 to 20 ppm through the cloud, so at most 10 to 15% of the SO2 loss can be this kind of oxidation.
- **Conclusion:** the oxygen never existed in the needed amount. SO2 must be stored without oxidation, or oxidized by something made in the cloud whose leftover is not CO.
- **Water sets a hard cap.** Any route that uses w water molecules per SO2 can remove at most 27/(w × 50 to 130 ppm) of the SO2. Plain oxidation to sulfuric acid is capped at 21 to 54%.
- **Venus's history** does not supply the fluxes: every historical source is 200 to 1e8 times too small. The sink must be a fast internal loop.

**SO2 shift model (post hoc), tested against published data by registered rules (Amendment 15):**

| Test | Verdict |
|---|---|
| 15A Cloud water at 60 to 65 km | **Light-driven sulfur disproportionation and ammonium storage are disfavoured.** Measured water is 1 to 20 ppm; these sinks leave under 0.01 ppm. |
| 15B SO2 against water over time | Not testable (only 3 dated years of below-cloud water) |
| 15C Below-cloud forcing | Deep SO2 is flat (126 to 140 ppm) while cloud-top SO2 swings 5 to 9 times. The swings are not driven from below. (This verdict relies on reading the swing across the whole window.) |
| 15D Latitude | Consistent with the light-driven sink, but it rests on one 1983 data set, and the pattern reverses at 70 km |
| 15D Solar cycle | No evidence |
| 15E Sink height | Supported by Vega 2 (drop at 52 km), contradicted by Vega 1 |
| 15F Falling solids | Consistent (0.6 to 3.2 kg/m2/yr from mode 3 particles, against 0.7 to 2.1 needed) |
| 15G, 15H Reagent and mixing | Consistent, but weak tests |

**Reading:** the only sink class that survives every test I could run is water-free storage: a base or polymer that binds SO2 and rains out as solid. That links the SO2 puzzle to the mode 3 puzzle, since the stored solid would be a large part of the lower-cloud particle mass. Plain photochemistry also survives if cloud mixing is about 4e3 to 6e3 cm2/s.

**Update (Amendment 16D, registered criteria):** I then checked named water-free solids one by one. None is viable. Polysulfones, calcium and magnesium sulfite, ammonium sulfite and nitrosyl sulfate all fail. Two candidates stay open, and both are elemental sulfur: sulfur made when CO reduces SO2 (no measured rate) and Claus sulfur (but there is no H2S supply in the acid cloud). No candidate matches the mode 3 refractive index (1.32; all candidates are above 1.45). So "water-free storage" survives as a class, but only elemental sulfur is left inside it.

**Measuring deep SO2 and water from 2011 on (Amendments 16E to 20):** tests 15B and 15C need below-cloud values for more years.

| Test | Verdict |
|---|---|
| 16E Water from the VLA 22 GHz line | **Cannot work by design.** Water changes the disc temperature by about 0.1%, 12 to 50 times below the registered threshold. |
| 16F Deep SO2 from published VLA disc temperatures | **Passes** its registered validation. Deep SO2 85 to 140 ppm (best fits over all nuisances), on the high side. |
| 17, 19, 20 iSHELL, validation night 2019-01-03 | **Failed, iSHELL closed.** Three forward models (no scattering, my scattering code, published CO2 far wings) could not recover the published 160 ppm SO2. The last two sent SO2 to 0 ppm. Amendment 20 was post hoc. No iSHELL value is reported. |
| 18 VIRTIS-H band ratios, January to June 2011 | **Failed, closed.** The 2006 against 2007 null test was undefined (weak signal, some negative averages). A post hoc check showed even the CO control ratio moves by up to 0.3 between years. No 2011 value is reported. |
| 18A VLA archive data from 2011 on | Pending. The NRAO archive needs a login, so the data request waits on a manual submission. |

The Pioneer Venus mass spectrometer cannot test sulfur, ammonia or hydrogen at cloud level. Its listed masses are blends of partly resolved peaks, and the apparent "excess sulfur" turned out to be O2+.

## 4. The phosphorus ion

The 30.973 amu channel holds a real phosphorus ion that follows the incoming gas. A gas-flow test beats a constant background (delta logL 12.6), and a stored reservoir is excluded.

- **Ruled out as the carrier:** 15NO+, CF+, SiH+, PCl3 and P4.
- **Phosphine:** remote limits (about 1 to 20 ppb) are 1,000 to 20,000 times too low for the needed amount, about 20 ppm.
- **Best match (post hoc):** phosphorus in the aerosol at the level Vega reported (1 to 5 mg/m3), captured and broken into atoms on the hot filament. It fits the quantity, the atom-like behaviour at low ionizing energy, and the clog test.
- **Tension:** Vega saw no phosphorus above 52 km, while the ion appears from 59.9 km. The ppm values are upper-end estimates because neighbouring channels co-vary.

## 5. Iron, "FeO" and benzene in the mass spectra

- The mass-72 signal taken as FeO appears only after the clogged inlet cleared, at about 25 km.
- It tracks a large benzene-like transient at mass 78 (Spearman 0.95), not the iron-54 channel.
- The mass-78 material comes out of the heated inlet once it passes about 250 C, and only partly matches benzene's fragment pattern. That fits pyrolysis of trapped cloud material, or desulfonation of an aromatic sulfonic acid, better than ambient benzene.
- Remote limits on benzene gas: about 1.5 to 3 ppb at 60 to 80 km (SOIR) and a few ppm in the UV-sounded layer (SPICAV).

## 6. Background chemistry

- **SOIR upper haze:** no organic C-H band, so no detectable organics in the haze. The C-H orders sit 2 to 3% below every acid model at all altitudes, which is unexplained.
- **Venus Express radio occultations:** sulfuric acid vapour below the clouds is 0 to 5 ppm in 2007, rising about threefold at the north pole by 2009 to 2012. The polar cloud base is 20 to 30 K colder than the standard model. A single probe descent cannot separate an anomaly from this natural variation.
- **Mode 3 particles:** whether they are liquid cannot be tested with VeRa X-band data. Dual X/Ka-band occultation is the realistic next test.

## 7. Hypotheses tested and where they stand

| Hypothesis | Status |
|---|---|
| Phosphine at mass 34 (1978) | Not required; H2S fits as well |
| Phosphine at 267 GHz (ALMA, JCMT) | Not detected |
| Glycine at 261.9 GHz | Not supported |
| Ferric chloride as UV absorber | Ruled out on supply and chemistry |
| OSSO as UV absorber | Unlikely |
| Broad organics (humic, tholin) as UV absorber | Disfavoured |
| Aldol products in acid as UV absorber | Open, leading; needs lab spectra |
| SO2 removed by delivered iron, dust or salts | Ruled out (4 to 6 orders short) |
| SO2 removed by photochemical O2 | At most 10 to 15% (CO budget) |
| SO2 removed by light-driven or biological S disproportionation | Disfavoured by cloud water (15A) |
| SO2 stored as ammonium salt | Disfavoured by cloud water; ammonia unmeasured |
| SO2 stored by a water-free base or polymer | Excluded for every named solid (16D) |
| SO2 stored as elemental sulfur | Open; no measured rate for CO reduction of SO2 |
| Deep water from VLA 22 GHz | Not testable by design (16E) |
| Deep SO2 from iSHELL or VIRTIS-H band ratios | Not measured; validation failed (17 to 20) |
| Phosphine as the P+ carrier | Excluded by quantity |
| Aerosol phosphorus as the P+ carrier | Open, post hoc lead |
| FeO at mass 72 | Follows an inlet artifact |
| Sulfur organics (methanethiol) at mass 47 below the clouds | Open, post hoc lead; hinges on one lab ratio |
| Mass-78 material made from cloud material in the hot inlet | Open, post hoc reading of a registered test |

## 8. Next steps, cheapest first

1. **Lab UV spectra** of aldehyde products in 75 to 96% sulfuric acid at 250 to 300 K, with band strengths. This decides the absorber.
2. **Run the frozen JCMT phosphine test** on each new campaign, and extend it to the broad line wings.
3. **Measure how fast carbon monoxide turns SO2 into elemental sulfur in strong acid** at 330 to 370 K. Elemental sulfur is the only water-free store left (16D). A probe that can tell elemental sulfur from sulfate in falling particles would test the storage idea directly.
4. **Below-cloud SO2 from 2011 on, by radio.** Submit the NRAO request and run the VLA series (18A). The infrared routes failed validation: iSHELL needs a CO2 far-wing model that recovers a known SO2 value, and VIRTIS-H needs offset removal and a full retrieval per spectrum. These unlock tests 15B and 15C.
5. **One lab ratio for pure SO2** (mass-48 ions per SO2 ion at 70, 30 and 22 eV) on a copy of the ion source. It decides the mass-47 lead.
6. **Lab scans of phosphorus compounds** on a hot-filament ion source, or the probe's filament settings from the NASA Ames final report.
7. **A droplet-release test** on a copy of the 1978 inlet (masses 31 to 34 and 72 to 78).
8. **Mission level:** a mass spectrometer with resolving power above 3,500, an in situ ammonia and water sensor in the middle cloud, and a long-lived balloon near 52 to 55 km.
