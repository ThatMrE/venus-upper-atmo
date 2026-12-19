# Venus cloud reanalysis: summary of findings

{Author name}. December 2026. Not peer reviewed. Full detail: `reports/Venus clouds preprint.md`, `lnms_deconvolution/NOTES.md`, and the registered test rules in `organics_lines/PREREGISTRATION.md`. Numbers in brackets such as (Amendment 15) point to those files.

## Summary in plain language

I reran the main claimed signs of life in the Venus clouds on public data. None of them holds up.

- **Phosphine and glycine.** The telescope signals do not pass checks that I wrote down before I looked. Ammonia rests on a tentative, unpublished radio report and a tight upper limit at the cloud tops, so it stays unconfirmed. The phosphorus seen by the Pioneer Venus probe in 1978 is real, but it behaves more like phosphorus in cloud particles than like phosphine gas.
- **Four puzzles stay open:** where the SO2 goes inside the clouds, what absorbs the ultraviolet light, what the large cloud particles are, and that phosphorus. None of them needs life. Section 9 lists ten open questions in all.
- **The ultraviolet absorber.** Iron chloride, the usual answer, fails on supply: the clouds need at least 100 times more iron than any known source can keep there. Dyes made from small organic molecules in the acid are now the strongest candidate, but not yet a likely one. Whether there is enough carbon for them depends on how much oxygen is at the cloud tops. I tried to measure that oxygen in archive telescope spectra, and the data were not good enough.
- **SO2 below the clouds after 2019 is not measured.** I tried three routes: infrared spectra from iSHELL, Venus Express spectra from VIRTIS-H, and radio data from the Very Large Array (VLA). Each had to pass a check first, and each failed. For the VLA, NRAO does not calibrate the 2021 Venus data. I calibrated one night by hand, and the calibration failed its check, even after I removed the band that satellite TV signals disturb. So I stopped. My radio model does match the published VLA values, but that is a check of the model, not a new measurement.

The questions that remain need measurements inside the clouds and lab work in concentrated sulfuric acid, not more telescope time (section 8).

## Bottom line

None of the claimed signs of life in or above Venus's clouds holds up when you rerun it on its own public data. Three real puzzles remain: sulfur dioxide (SO2) disappears inside the clouds, something unknown absorbs ultraviolet light, and the clouds hold large particles of unknown makeup. A fourth puzzle comes from the 1978 Pioneer Venus probe: a real phosphorus ion. Chemistry without life could explain all four, but none is solved. The most useful new result is about water: the clouds at 60 to 65 km are too wet for any SO2 removal that uses water up, including a sunlight-driven sulfur cycle that life might run. My attempts to measure SO2 and water below the clouds after 2010 with infrared spectra failed their own checks, so radio data are now the only open route.

Two labels appear below. **Registered** means I committed the test and its pass rule to the public repository before I looked at the data. **Post hoc** means I found the result after looking, so it is a lead for a new test, not a result.

## Chemistry that might be new

The reruns turned up five patterns worth a closer look. None is a detection, none needs biology, and each has a cheap lab test. The preprint (Section 5) has the figures.

| Lead | Status | What the data show | Cheapest test |
|---|---|---|---|
| A phosphorus ion in the 1978 mass spectra (section 4) | Post hoc | It rises and falls with the air entering the instrument. In the cloud it behaves like free phosphorus atoms, not phosphine. Phosphorus in cloud particles, broken up by the instrument's hot filament, fits best | Lab scans of phosphorus compounds on a hot-filament instrument |
| An ion at mass 47 below the clouds | Post hoc | An excess that follows water and hydrogen sulfide. If it comes from sulfur organics, about two thirds is methanethiol and one third ethanethiol. A mix with none also fits | One lab ratio for pure SO2: ions at mass 48 per SO2 ion (the methanethiol reading needs less than 0.62) |
| Material made in the probe's hot inlet (section 5) | Registered: not benzene. The reading is post hoc | A signal at mass 78 appears only once the inlet passes about 253 °C, and matches benzene in only 2 of 5 checks. The signal once read as iron oxide follows it | Heat acid droplets with candidate organics in a copy of the inlet |
| Acid-made organic dyes as the ultraviolet absorber (section 2) | Registered: fits, not preferred | Band positions measured in the lab fit as well as iron chloride plus SO2; carbon supply depends on unmeasured oxygen | Lab band strengths in 75 to 96% acid at cloud temperatures, and oxygen at 60 to 70 km |
| Elemental sulfur as a store for SO2 that needs no water (section 3) | Registered: open | Every other named solid fails the four criteria | A lab rate for carbon monoxide turning SO2 into sulfur in acid |

Rerun check (December 2026): I reran every registered test that failed, gave a negative answer or could not be run, with unchanged code. All reproduced (`research_notes/failed_tests_rerun.md`).

## 1. The claimed signs of life do not survive

| Claim | Data | Result |
|---|---|---|
| Phosphine inside the clouds (mass 34) | Pioneer Venus mass spectrometer, 1978 | Hydrogen sulfide fits the 19 counts as well as phosphine. The two weigh almost the same, and telling them apart needs about 4 to 7 times the instrument's resolution. Phosphine is not needed. |
| Phosphine above the clouds | ALMA radio telescope, 2019 | At places in the data where no line can be, the original method makes false "three-sigma" features in 30 to 80% of spectra. The processed data also show only about 15% of a real planet-wide line. Not detected. |
| Phosphine in all JCMT telescope data, 2017 to 2025 | 692 spectra, **registered** | No campaign passes the rule. Chance probabilities run from 9% to 100%, against a 1% threshold. The 2023 data rule out a planet-wide line deeper than 0.008% of the signal. Side finding: the velocity stored in the JCMT files is wrong by up to 47 km/s. |
| Glycine | ALMA, 2019 | Signal 0.2 to 3.4 times the noise, in the wrong direction, against a claimed 16.7. Not supported. |

**Why the claims failed:** each one depended on a choice made after seeing the data, such as how to remove the baseline or whether the line points up or down. When the noise has structure, choices like these create false "three-sigma" features. The ALMA processing and the wrong JCMT velocity hid two more scale errors.

## 2. The ultraviolet absorber

I fitted spectra from the MESSENGER flyby (310 to 690 nm) with a layered cloud model and compared fit errors. Iron chloride alone scores 0.0501 and iron chloride plus SO2 scores 0.0305 (lower is better).

- **Iron chloride:** fits, but the chemistry rules it out. It needs about 10 moles of chloride per litre of droplet, and chloride escapes acid droplets as hydrogen chloride gas. It also needs about 100 times more iron than any supply route gives. The probe's "iron" signal at mass 72 follows an instrument effect (section 5). An earlier analysis in this project also found that this form of iron cannot last in the upper cloud.
- **OSSO, a sulfur-oxygen molecule:** fits only if its band sits near 316 nm, and even then needs about 250 times the amount chemistry predicts. Unlikely.
- **Broad organic absorbers** (such as soil-like humic material and smog-like haze): all fit worse once SO2 is included.
- **Organic dyes made in acid** (small aldehydes that join into coloured chains in strong sulfuric acid): the strongest candidate still standing, but not yet the likely answer.
  - Bands measured in the lab (270, 365 and 458 nm) fit as well as iron chloride plus SO2, at 0.0335 to 0.0337 (**registered**).
  - The 458 nm band comes out at about 2.5% of the 365 nm band, inside the limit from droplet measurements. That points to a young mixture.
  - **Possible supply gap:** the one published model of organic carbon in the droplets (Spacek and co-authors) gives about 1,000 to 4,600 times too little to make enough dye. Carbon itself is plentiful as carbon monoxide; turning it into dye is the bottleneck.
  - **My formaldehyde model (registered, Amendment 21):** oxygen in the cloud layer, not nitric oxide, controls how much formaldehyde the clouds make. With almost no oxygen (1 ppb or less) and no nitric oxide, formaldehyde could in principle bring enough carbon into the droplets. That rests on an untested assumption: that the carbon builds up there as glycolic acid for the droplet's whole life. No one has shown this happens at cloud temperatures and the tiny formaldehyde levels involved. With 10 ppb oxygen or more, the gap stays. Oxygen at 60 to 70 km has never been measured: the limit is 300 ppb, and models predict more.
  - **Oxygen search (registered, Amendment 22):** I searched 17 archive spectra of Venus (ESPRESSO at the VLT, 2018) for oxygen's 762 nm band. The test failed its own validation: leftover errors from Earth's oxygen lines gave noise of about 35 ppm, so no value is reported. Even perfect modelling of these data would only reach about 6 ppm, and the dye route needs oxygen below 0.001 to 0.08 ppm. Telescopes on the ground cannot reach that level; it needs a probe in the cloud.
  - **Two cautions:** the model is mine, checked only against the published effect of nitric oxide. And it says nothing about colour: so far the lab gets brown tar from this route, and colour may form too slowly at cloud-top temperatures.
  - Band positions from computer chemistry failed their registered test. Shifting them 15 nm bluer gives the best fit of any absorber (0.0273), but that is **post hoc**.
- **What would settle it:** lab spectra of these dyes in 75 to 96% sulfuric acid at 250 to 300 K. The first number needed is the strength of the 365 and 458 nm bands. The protocol is written (`venus_uv_osso/enal_tddft/LAB_PROTOCOL.md`).

## 3. Where does the SO2 go?

SO2 falls from about 130 ppm (parts per million) below the clouds to under 1 ppm above them. Gas chemistry alone leaves about 100 ppm at 70 km, so something inside the clouds removes it.

- **Things that fall or blow in are far too scarce.** Iron from meteors, salts in dust and sulfur particles fall short by a factor of 10,000 to 1,000,000. SO2 also dissolves too poorly in the droplets.
- **Oxygen made by sunlight is not enough.**
  - Sunlight splits carbon dioxide into oxygen and carbon monoxide. Every oxygen atom made this way leaves a carbon monoxide molecule behind. Carbon monoxide rises only 10 to 20 ppm through the cloud, so this route explains at most 10 to 15% of the loss.
  - If slow mixing let oxygen do the job, 10 to 10,000 times more oxygen would sit above the clouds than is observed.
- **So the oxygen never existed in the amount needed.** SO2 must be stored without being burnt, or changed by something made in the cloud that leaves no carbon monoxide.
- **Water sets a limit.** A route can remove only as much SO2 as there is water to spend. Turning SO2 into sulfuric acid uses one water molecule per SO2, so it removes at most 21 to 54%.
- **Venus's past cannot supply it.** Every past source is 200 to 100,000,000 times too small, so the removal must be a fast loop inside the atmosphere today.

**Tests of an SO2 model against published data (registered, Amendment 15):**

| Test | Verdict |
|---|---|
| Water in the cloud at 60 to 65 km | **A sunlight-driven sulfur cycle and storage as ammonium salt are disfavoured.** Measured water is 1 to 20 ppm, and these routes leave less than 0.01 ppm in my model. |
| SO2 against water over time | Not testable: only 3 years of water data below the clouds |
| Changes driven from below | SO2 below the clouds stays flat (126 to 140 ppm) while SO2 at the cloud tops swings 5 to 9 times. The swings do not come from below. (This depends on how the swing is read.) |
| Latitude | Fits the sunlight-driven cycle, but rests on one 1983 data set, and the pattern reverses at 70 km |
| Solar cycle | No evidence |
| Height of the removal | Supported by the Vega 2 probe (drop at 52 km), contradicted by Vega 1 |
| Falling solids | Consistent: large cloud particles carry 0.6 to 3.2 kg per square metre per year, against 0.7 to 2.1 needed |
| Supply of a reagent, and mixing | Consistent, but weak tests |

**Reading:** the only kind of removal that survives every test is storage without water: a solid that binds SO2 and falls out. That links the SO2 puzzle to the large-particle puzzle, because the stored solid would be a large part of the lower cloud's particle mass. Gas chemistry alone also survives if the cloud mixes slowly enough.

**Which solid? (registered, Amendment 16D):** I checked named solids against four criteria: no water used, stable in acid, a supply exists, and SO2 released again below 45 km. Sulfur polymers with organic chains, calcium and magnesium sulfites, ammonium sulfite and a nitrogen-sulfur acid all fail. Two candidates remain, and both are elemental sulfur. One forms when carbon monoxide reduces SO2, at a rate no one has measured. The other forms from SO2 and hydrogen sulfide, which the acid cloud lacks. No candidate matches how the large particles bend light. So storage without water survives, but only elemental sulfur is left.

**Measuring SO2 and water below the clouds after 2010:** two of the tests above need more years of data.

| Attempt | Verdict |
|---|---|
| Water from the 22 GHz line with the Very Large Array radio telescope | **Cannot work.** Water changes the radio brightness by about 0.1%, 12 to 50 times too little. |
| SO2 from published Very Large Array brightness | **Passes** its registered check: 85 to 140 ppm, on the high side. |
| SO2 from iSHELL infrared spectra, test night 2019-01-03 | **Failed, closed.** Three models could not recover the published 160 ppm from the same data. Two put SO2 at zero. The third model was post hoc. No value is reported. |
| SO2 and water from VIRTIS-H infrared spectra, January to June 2011 | **Failed, closed.** The first check needed 2006 and 2007 to agree, and the result was undefined: the signal was weak and some averages were negative. Even a control that should not change moved between years. No value is reported. |
| Very Large Array archive data from 2011 on | Waiting. The archive needs a login, so the data request must be sent by hand. |

The probe's mass spectrometer cannot test sulfur, ammonia or hydrogen at cloud level. Its listed masses are blends of overlapping peaks, and the apparent "extra sulfur" turned out to be oxygen.

## 4. The phosphorus ion

The mass-31 channel holds a real phosphorus ion that rises and falls with the air entering the instrument. It fits that flow far better than a constant background, and it was not stored inside the instrument.

- **Ruled out as the source:** nitrogen and carbon ions of the same mass, a silicon ion, phosphorus trichloride and P4.
- **Phosphine:** telescope limits (about 1 to 20 parts per billion) are 1,000 to 20,000 times below the roughly 20 ppm needed.
- **Best match (post hoc):** phosphorus in cloud particles at the level the Vega probes reported (1 to 5 mg per cubic metre), captured and broken into atoms by the hot filament. It fits the amount, the atom-like behaviour at low electron energy, and the blocked-inlet test.
- **Problem:** Vega saw no phosphorus above 52 km, and the ion appears from 59.9 km. The amounts are upper estimates, because neighbouring channels move together.
- **Phosphoric acid (Amendment 23, registered).** Intact phosphoric acid or its oxides cannot be the source: a fragment of them would fade at low electron energy, and the cloud ion does not (p 0.004 at 22 eV). No reference fragment pattern exists for these compounds, so that part was not testable. The same data put phosphorus above 52 km at about the same level per CO2 as at 51.3 km (p 6e-7), unlike the Vega profile. Particle phosphorus broken into atoms on the hot inlet, most likely phosphate, still fits, but it cannot name the compound.

## 5. Iron, "iron oxide" and benzene in the mass spectra

- The mass-72 signal read as iron oxide appears only after the blocked inlet cleared, at about 25 km.
- It follows a large benzene-like signal at mass 78 very closely, not the iron channel.
- The mass-78 material comes out of the heated inlet once it passes about 250 °C, and only partly matches benzene's fragment pattern. That fits baked cloud material, or a ring compound released from sulfuric acid, better than benzene gas from the air.
- Telescope limits on benzene gas: about 1.5 to 3 parts per billion at 60 to 80 km, and a few ppm in the layer seen in ultraviolet.

## 6. Background chemistry

- **Upper haze, Venus Express sunlight scans:** no carbon-hydrogen band, so no detectable organics. The carbon-hydrogen region sits 2 to 3% below every acid model at all heights, which is unexplained.
- **Venus Express radio signals:** sulfuric acid vapour below the clouds is 0 to 5 ppm in 2007, about three times more at the north pole by 2009 to 2012. The polar cloud base is 20 to 30 degrees colder than the standard model. One probe descent cannot tell an anomaly from this normal variation.
- **Large cloud particles:** Venus Express radio data at one frequency cannot tell whether they are liquid. Radio signals at two frequencies, as planned for future orbiters, are the realistic next test.

## 7. Ideas tested and where they stand

| Idea | Status |
|---|---|
| Phosphine at mass 34 (1978) | Not needed; hydrogen sulfide fits as well |
| Phosphine at 267 GHz (ALMA, JCMT) | Not detected |
| Glycine at 261.9 GHz | Not supported |
| Iron chloride as the ultraviolet absorber | Ruled out on supply and chemistry |
| OSSO as the ultraviolet absorber | Unlikely |
| Broad organics as the ultraviolet absorber | Fit worse |
| Organic dyes made in acid as the ultraviolet absorber | Open, leading, but may be 1,000 to 4,600 times short of organic carbon; the gap might close, but only with almost no oxygen and untested carbon build-up; needs lab spectra |
| SO2 removed by iron, dust or salts that fall in | Ruled out (10,000 to 1,000,000 times short) |
| SO2 removed by oxygen made by sunlight | At most 10 to 15% (carbon monoxide budget) |
| SO2 removed by a sunlight-driven or living sulfur cycle | Disfavoured by cloud water |
| SO2 stored as ammonium salt | Disfavoured by cloud water; ammonia not measured |
| SO2 stored by any other named solid | Ruled out for every one (16D) |
| SO2 stored as elemental sulfur | Open; rate not measured |
| Water below the clouds from the 22 GHz line | Cannot work |
| SO2 below the clouds from iSHELL or VIRTIS-H | Not measured; checks failed |
| SO2 below the clouds from 2021 Very Large Array data | Not measured. NRAO does not calibrate these blocks, and my own calibration failed its check. Stopped. |
| Phosphine as the source of the phosphorus ion | Ruled out by the amount needed |
| Phosphorus in cloud particles as the source | Open, post hoc lead |
| Iron oxide at mass 72 | Follows an inlet effect |
| Sulfur organics (methanethiol) at mass 47 below the clouds | Open, post hoc lead; depends on one lab ratio |
| Mass-78 material made in the hot inlet | Open, post hoc reading of a registered test |

## 8. Next steps, cheapest first

1. **Lab ultraviolet spectra** of the acid-made dyes in 75 to 96% sulfuric acid at 250 to 300 K, with band strengths. This decides the absorber.
   Also run glycolic acid with formaldehyde in cold acid for weeks, to see whether this route ever gives a sharp 365 nm band instead of tar. An oxygen measurement at 60 to 70 km would decide the carbon supply. It needs a probe: a ground search of archive spectra cannot reach the levels that matter (Amendment 22).
2. **Run the frozen JCMT phosphine test** on each new campaign, and extend it to the broad edges of the line.
3. **Measure how fast carbon monoxide turns SO2 into elemental sulfur in strong acid** at 330 to 370 K. A probe that can tell elemental sulfur from sulfate in falling particles would test the storage idea directly.
4. **SO2 below the clouds after 2010, by radio.** Stopped. The 2021 Very Large Array data arrive uncalibrated, and my calibration failed its check. This needs radio astronomers who calibrate the VLA, or new observations. The infrared routes would each need a new model that first recovers a known value.
5. **One lab ratio for pure SO2** (ions at mass 48 per SO2 ion, at three electron energies) on a copy of the probe's ion source. It decides the mass-47 lead.
6. **Lab scans of phosphorus compounds** on a hot-filament instrument, or the probe's filament settings from the NASA Ames final report.
7. **A droplet test** on a copy of the 1978 inlet, recording masses 31 to 34 and 72 to 78.
8. **Mission level:** a mass spectrometer with at least four times the 1978 resolution, a sensor for ammonia and water in the middle cloud, and a balloon that stays near 52 to 55 km for days.

## 9. Open questions

Ruling out the claims is not the same as explaining the clouds. These ten questions stay open. The interactive walkthrough shows each one with the bounty that would answer it: https://venus-cloud-evidence.netlify.app/#open

**Chemistry nobody can explain yet**
1. **What absorbs ultraviolet light at the cloud tops?** Iron chloride fails on supply. The acid-made dye ladder failed its registered computed-spectrum test, each band 50 to 70 nm too blue. No candidate fits both the spectrum and the supply. Next: lab spectra in cloud-strength acid (section 8, step 1).
2. **Where does the SO2 go?** It falls from about 130 ppm below the clouds to under 1 ppm above them. Every supplied removal agent I tested falls short by 4 to 6 orders of magnitude. Only oxygen with slow mixing could work, so the answer is either that or an unknown base or oxidant. Next: the carbon monoxide to sulfur rate, and a probe that tells sulfur from sulfate (step 3).
3. **What carries the cloud phosphorus?** Phosphine, P4, PCl3 and intact phosphoric acid are ruled out (section 4). Particle phosphorus broken into atoms on the inlet fits but cannot name the compound, and the Pioneer Venus and Vega height profiles disagree. Next: spray phosphate-bearing acid and phosphate dust onto a hot copy of the 1978 inlet.

**Particles**

4. **What are the large "mode 3" particles?** Big acid drops, sulfur-coated drops, phosphoric acid drops or salt slurries. My radio test could not tell liquid from solid at 51 to 54 km (Amendment 10D). Next: two-band radio occultation, particle shape from a nephelometer, or particles under a microscope.
5. **What made the in-cloud mass-34 signal in 1978?** Not phosphine (at most 7 to 36% of it), and probably not hydrogen sulfide in the air. The best guess is sulfur gas made inside the hot inlet. Next: the droplet test on a copy of the inlet (step 7), and a mass spectrometer that splits mass 34.
6. **Does the mass-47 ion point to sulfur organics?** Methanethiol is disfavoured. Next: one lab ion ratio for pure SO2 (step 5).

**Measurements never made**

7. **How much oxygen is at 60 to 70 km?** Never measured; the limit is 300 ppb. It decides whether formaldehyde can bring enough carbon into the droplets. Next: an in situ sensor.
8. **How much SO2 and water sit at 30 to 45 km now?** No value after 2019. My three routes (iSHELL, VIRTIS-H, the VLA) each failed their own registered checks. Next: calibrated VLA data, new observations, or the DAVINCI descent profile.
9. **Is there ammonia in the middle cloud?** It rests on one tentative report and a tight limit at the cloud tops. Next: a balloon with ammonia and water sensors at 52 to 55 km.

**The life question**

10. **Could any droplet be habitable?** Nothing found requires biology, and nothing rules it out. The droplets score 0.004 or less for water activity; the driest place Earth life grows scores 0.585. A habitable niche would need something unknown: less acidic pockets, a different solvent, or chemistry nobody has imagined. Next: acidity and water activity measured particle by particle inside the clouds. No such mission is funded.
