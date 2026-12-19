# Signs of life in the Venus clouds: what survives, what is new, and what to test next

Author: [name]

December 2026. Short review. Not peer reviewed.

A few terms, defined once. SO2 is sulfur dioxide. "ppm" and "ppb" mean parts per million and parts per billion of the air. A "registered" test is one whose method and pass rule I wrote into the repository before I looked at the data. A "post hoc" result came after I saw the data, so it counts only as a lead. Amendment numbers point to entries in the repository files; you can skip them.

## Summary in plain language

I reran the main claimed signs of life in the Venus clouds on public data. None of them holds up.

- **Phosphine and glycine.** The telescope signals do not pass checks that I wrote down before I looked. Ammonia rests on a tentative, unpublished radio report and a tight upper limit at the cloud tops, so it stays unconfirmed. The phosphorus seen by the Pioneer Venus probe in 1978 is real, but it behaves more like phosphorus in cloud particles than like phosphine gas.
- **Four puzzles stay open:** where the SO2 goes inside the clouds, what absorbs the ultraviolet light, what the large cloud particles are, and that phosphorus. None of them needs life.
- **The ultraviolet absorber.** Iron chloride, the usual answer, fails on supply: the clouds need at least 100 times more iron than any known source can keep there. Dyes made from small organic molecules in the acid are now the strongest candidate, but not yet a likely one. Whether there is enough carbon for them depends on how much oxygen is at the cloud tops. I tried to measure that oxygen in archive telescope spectra, and the data were not good enough.
- **SO2 below the clouds after 2019 is not measured.** I tried three routes: infrared spectra from iSHELL, Venus Express spectra from VIRTIS-H, and radio data from the Very Large Array (VLA). Each had to pass a check first, and each failed. For the VLA, NRAO does not calibrate the 2021 Venus data. I calibrated one night by hand, and the calibration failed its check, even after I removed the band that satellite TV signals disturb. So I stopped. My radio model does match the published VLA values, but that is a check of the model, not a new measurement.

The questions that remain need measurements inside the clouds and lab work in concentrated sulfuric acid, not more telescope time (Section 5).

## 1. Why the clouds

The Venus surface is about 450 C, so nobody looks for life there [14]. The clouds are a different place. Near 50 km the temperature is about 30 to 70 C, and the air pressure is close to that at sea level on Earth [14]. The lower cloud layer (47.5 to 50.5 km) is at about 60 C and the same pressure as sea level [1]. In this review, "the clouds" means the layer from 48 to 70 km.

Two numbers work against life. The droplets are concentrated sulfuric acid, as acid as car battery acid or far more (an estimated pH of -1.5 to 0.5 between 48 and 65 km) [1]. The droplets also hold almost no water that a cell could use. On a scale where pure water is 1, they score 0.004 or less [2]. The driest place where Earth life is known to grow scores 0.585, about 100 times more [2]. So any life in the clouds needs a chemistry that we do not know, or a wetter pocket that nobody has measured.

That is the frame for this review. I list each claimed sign of life, give it a verdict, and then say what could settle the question.

## 2. Claimed signs of life and how each fares

### 2.1 Phosphine

Phosphine is a gas of phosphorus and hydrogen. On Earth, living things and industry make it.

- **Claim.** In 2020, a team reported a dip in the radio spectrum of Venus at 266.94 GHz in data from two telescopes, JCMT in Hawaii and ALMA in Chile. They assigned it to phosphine at about 20 ppb [4].
- **ALMA reprocessing.** ALMA staff found a false ripple in the Venus data and replaced the archive files with corrected ones [5]. The original team then gave a planet-wide average of about 1 to 4 ppb [6]. The journal added an editor's note that warns readers about the first ALMA numbers [4].
- **Other teams.** Snellen et al. found the feature only at a level that noise alone makes about 1 time in 20 [7]. Villanueva et al. found no sign of it and set limits above 75 km that disagree with the claim [8]. Akins et al. could not find the ALMA line after the correction [9].
- **SO2 high up.** Lincowski et al. showed that SO2 above 80 km can make the JCMT dip, with no phosphine in the clouds [10].
- **Infrared telescopes.** The TEXES instrument set an upper limit of 5 ppb, and later 3 ppb [11, 12]. The SOFIA airborne telescope set a limit of 0.8 ppb at 75 to 110 km [13]. The original team reprocessed the SOFIA data and reported a possible signal of about 3 ppb [15].
- **JCMT-Venus.** This monitoring program took data in 2022 and 2023 [16]. The team reports that the signal changes with time and place and follows day and night [14]. As far as I can find, no peer-reviewed paper gives these results yet.
- **The Pioneer Venus mass spectrometer.** This instrument sorted gas molecules by mass as a probe fell through the atmosphere in 1978. A 2021 reanalysis assigned phosphine at 51.3 km [17]. The same paper says phosphine and hydrogen sulfide may both be present, and it lists many limits on its method [17].

**Verdict: not established.** Every reported detection depends on how the data were processed, and every independent check finds only a limit or another explanation. My own registered test of the JCMT archive agrees (Section 4).

### 2.2 Ammonia

- The 2021 mass spectrometer reanalysis lists ammonia as possibly present [17].
- A model paper argues that ammonia made by life could make the droplets less acid and explain several cloud puzzles [18]. That paper is a model, not a detection.
- At a 2024 astronomy meeting, a team reported a tentative ammonia signal from the Green Bank radio telescope [14]. I could not find a peer-reviewed paper.
- At the cloud top, TEXES sets an upper limit of 0.3 ppb [12].

**Verdict: unconfirmed.** The limit at the cloud top is tight. Ammonia could still come from deeper down and be used up before it reaches the top, but nobody has measured that.

### 2.3 The unknown ultraviolet absorber

Something near the cloud top absorbs much of the ultraviolet and blue sunlight. Nobody agrees on what it is [24]. Spectra from the MESSENGER spacecraft favour two sulfur oxides (S2O and S2O2) among the older candidates [19]. Iron chloride is also a common choice in models [1], but my tests find that no known source can keep enough iron in the clouds (Section 4.2). A 2026 global model finds that chains of sulfur atoms cannot be the absorber at the cloud top [20]. Another study calculates that the droplet liquid itself must absorb very strongly. That suits organic molecules with long chains of alternating single and double bonds, at high amounts [21].

**Verdict: open, and not a sign of life.** A strong absorber must be there. Nothing in the data says it must be biological.

### 2.4 Where the SO2 goes

SO2 falls to about one thousandth through the clouds [20]. Known gas chemistry does not explain this drop [22]. Proposed answers include slow mixing in the clouds [23], salts in the droplets that bind acid [22], and ammonia made by life [18]. Chains of sulfur atoms store a few ppm of sulfur, which is not enough to explain the drop [20].

**Verdict: open.** This is a real chemical puzzle. Several explanations without life are not yet ruled out.

### 2.5 Oxygen and chemistry out of balance

Life on Earth keeps gases out of chemical balance, so an unbalanced mix can be a clue. The 2021 mass spectrometer reanalysis argues that the cloud gases show such an imbalance [17]. A 2024 review lists tens of ppm of oxygen in the clouds as a puzzle [24]. The team that built the instrument put the oxygen signal down to carbon dioxide breaking apart inside the instrument [17]. A 2025 reanalysis by the same group reads the gases that the hot inlet released as products of heated cloud particles [25].

**Verdict: weak.** Chemistry in the hot inlet and inside the instrument can make an apparent imbalance. The signal needs a modern instrument.

### 2.6 Large cloud particles

The Pioneer Venus particle counter found a third group of large particles in the middle and lower cloud, called "mode 3" [26]. Toon et al. questioned whether these large solid particles exist [27]. What they are made of is still unknown [24].

**Verdict: open, not a sign of life.** The particles may be real. They may also be an artifact of the instrument, or just the largest acid droplets.

### 2.7 Glycine

A 2020 preprint claimed the amino acid glycine at 261.87 GHz in archived ALMA data, at a very high confidence level [28]. The preprint was not peer reviewed, and the line sits close to an SO2 line [28].

**Verdict: not supported.** My rerun of the same ALMA data finds no line (Section 4).

## 3. Newer work, 2023 to 2026

Most new work is lab chemistry and modelling, not new detections. That is a healthy sign. It also means that remote data bring the life question no closer to an answer.

- **Biological molecules in acid.** All five bases of DNA and RNA stay intact in 81 to 98% sulfuric acid [29]. Short protein chains fold into stable loops in 98% acid [30]. Outside researchers caution that stable is not the same as working [30].
- **An organic absorber.** The required absorption is very strong (about 2,900 per cm at 375 nm). That favours an efficient organic absorber at high amounts [21].
- **Sulfur chains.** They store a few ppm of sulfur, but they are not the ultraviolet absorber [20].
- **Pioneer Venus particles.** A 2025 reanalysis fits the gases from the mass spectrometer inlet with particles that are about 60% water by weight [25]. Iron sulfate and sulfuric acid make up about 20% each [25]. If this is correct, the droplets hold more water than the standard model says. That reading is new and needs an independent check.
- **Phosphine and ammonia.** JCMT-Venus reports changes with day and night, and a tentative ammonia line [14]. Both are still conference or press results.
- **Speculative biology.** One paper proposes acid-loving fungi, because their spores absorb light at 243 to 323 nm [31]. Another estimates that impacts deliver about 100 Earth cells per year to the clouds [32]. Both are ideas with no detection.
- **Below the clouds.** Spectra from iSHELL, an infrared instrument on a telescope in Hawaii, show that SO2 below the clouds changes with latitude [33]. A study with VIRTIS-H, an instrument on the Venus Express orbiter, found no such change in its data [34]. This conflict matters for working out where the SO2 goes.

**Open questions for 2026:**

1. Does phosphine change with time (JCMT-Venus)?
2. Is the tentative ammonia real (Green Bank)?
3. What is the ultraviolet absorber?
4. Where does the SO2 go?
5. How much water do the droplets hold?
6. What are the large particles?

## 4. This project's own results

I reran several claims on public data. The main files are `lnms_deconvolution/NOTES.md` and `organics_lines/PREREGISTRATION.md`.

### 4.1 Phosphine and glycine

- **JCMT archive, 2017 to 2025 (registered).** No observing campaign passes the rule. The 2023 data rule out a planet-wide line deeper than about 0.008% of the background signal (`jcmt_phosphine/NOTES.md`).
- **ALMA glycine.** At 261.879 GHz the whole-planet signal is between 0.2 and 3.4 times the noise in the wrong direction, against the claimed 16.7 times in the right one (`alma_glycine/NOTES.md`).
- **Mass 34 at 51.3 km in the Pioneer Venus mass spectrometer.** The extra signal is real but small. A fit prefers hydrogen sulfide over phosphine, but the single measurement cannot tell the two apart once the uncertainty in how each breaks apart is included. The signal is also larger than models give for hydrogen sulfide. So it is probably a sulfur gas made in the inlet (`lnms_deconvolution/NOTES.md`, scripts 12, 13 and 17).
- **The phosphorus ion.** The mass spectrometer channel at 30.973 holds a real phosphorus ion that follows the air flowing in. When the instrument ran at lower electron energy, phosphine fits the ion poorly in the clouds (a 2 to 7% chance that it fits) and badly below them (about 0.1%). Phosphorus trichloride and P4 are ruled out. The best match, found post hoc, is phosphorus in cloud particles that the hot filament splits into atoms. Telescope limits allow 1,000 to 20,000 times too little phosphine gas to make the ion. This is a high-end estimate (`lnms_deconvolution/NOTES.md`, scripts 18 to 23 and 37 to 39).

### 4.2 Organics, formaldehyde and benzene

- **Small molecules in the radio data (registered).** No molecule shows absorption at 3 or more times the noise. Formaldehyde has no line in any data set that passed its checks on known lines, so I could not set a trusted limit. Rough limits above 70 km are 1 to 3 ppb for methanol and acetone, good only to a factor of ten (`organics_lines/NOTES.md`).
- **Benzene (Amendment 8).** The mass spectrometer signal at mass 78 appears only after the inlet heats past about 250 C. It matches the way benzene breaks apart only in part. The SOIR instrument on Venus Express allows no more than about 1.5 to 3 ppb of benzene at 60 to 80 km. My reading: something made from trapped cloud material in the hot inlet, not benzene in the air (`lnms_deconvolution/NOTES.md`).
- **The "iron oxide" signal (Amendments 6A and 7).** The counts at mass 72 rise and fall with the mass-78 signal (rank correlation 0.95), not with the iron channel. This weakens the reading as iron oxide.
- **Ultraviolet absorber.** Dyes that form from small aldehydes in sulfuric acid, with bands where lab spectra put them, fit the MESSENGER spectra as well as iron chloride plus SO2. They do not fit better (registered, Amendment 14).
- **Iron chloride fails on supply (Amendments 4A and 5, registered).** The spectrum cannot separate iron chloride from the dyes, but the amount of iron can. To absorb as much as the fits need, the clouds must hold at least about 10^16 iron atoms over each square centimetre of the planet. That holds for every iron compound with a measured absorption strength. No known source can keep more than about 10^14 there, at least 100 times too little. I simulated 10,000 histories of 1,000 years each, with meteor dust, volcanic ash and iron vapour from surface rocks. No source kept enough iron in the clouds through the 46 years that the absorber has been watched, except in 1 history out of 10,000 in the most extreme volcanic case. Iron that falls out and comes back does not help: it spends too little time in the clouds. The chemistry also works against it. The chloride escapes from the droplets as hydrogen chloride gas, and iron in acid without chloride absorbs 30 to 50 nm too far toward the blue. So I treat iron chloride as ruled out on supply and chemistry, not on the spectrum. One measurement points the other way: a 2025 reanalysis of the Pioneer Venus mass spectrometer reports much more iron [25]. But that iron sits in the lower cloud, below most of the absorbing layer, and my Amendment 7 test found that the mass spectrometer's "iron" signal follows a known artifact from the inlet seal.

### 4.3 SO2 and water

- The registered Amendment 15 tests count against any process that uses up water to remove SO2. That includes a light-driven sulfur cycle, which could be biological. Measured water at 60 to 65 km is 1 to 20 ppm, and those processes leave under 0.01 ppm in my model. This result depends on the model.
- **Amendment 16.** No candidate dry solid passes all four registered tests. Two routes to elemental sulfur stay open. A test with the 22 GHz water line cannot work by design, because water changes the planet's radio brightness by only about 0.1%.
- **Amendment 16F (registered).** From published radio brightness measured with the Very Large Array (VLA) radio telescope, my model gives 85 to 140 ppm of SO2 deep below the clouds. These are the best fits across all the unknowns. The result passes its registered check. The pass is near the top of the allowed range and disagrees with one older paper. The archive data after 2019 could not be used (Amendments 18A to 18C, below).
- **iSHELL, 3 January 2019 (Amendments 17, 19 and 20).** I tried three ways to model one night of spectra, for which a published paper gives 160 ppm of SO2. Each model had to recover that value, and the carbon monoxide (CO) value, before I used it on other nights. None passed.
  1. Amendment 17 (registered): a model that ignores light scattered by the clouds. It needed too much scattered light (0.66 against a limit of 0.5), and the fit was poor.
  2. Amendment 19 (registered): my own code for light scattered in the clouds, built like the one Marcq et al. used [33]. It passes its own checks and the scattered-light limit (0.31). But the fit sends SO2 to 0 ppm and puts CO 21% too high, and the fit is even worse.
  3. Amendment 20 (post hoc): the published shape for the far edges of the carbon dioxide absorption lines [42, 43] in place of mine. SO2 again goes to 0 ppm in every fit, and CO comes out 18% low. CO moves from 7 to 34 ppm when I change the edge strength within its uncertainty. The two halves of the spectrum disagree. The fit wants 3 to 12 times more smooth background absorption than the published shape gives.

  **No iSHELL SO2 or CO value is reported.** As registered, the iSHELL work in this project stops here. My best guess is that the smooth absorption near 2.5 microns is still wrong, but I have not shown that. Carbon dioxide may not even be the cause. Well, three clear results, none of them the one I wanted.
- **Amendment 18: VIRTIS-H, January to June 2011 (registered).** The test compared the brightness in pairs of colour bands in 2011 night-side spectra with the same pairs in 2006 and 2007. First, 2006 and 2007 had to agree with each other, since nothing should have changed between them. The 2011 data are good enough: their noise is 0.6 times that of the earlier years.
  1. That first check has no answer, so it does not pass. The signal in these bands is very weak, and about 5% of single spectra are below zero. In one group of spectra the average SO2 band is below zero, so the registered ratio cannot be computed.
  2. As registered, the test stops there. **No 2011 SO2 or water value is reported.**
  3. Post hoc check: I dropped the groups with an average below zero. 2006 and 2007 still disagree far beyond the noise. Even the CO band pair, which should not change, moves by up to 0.3 between 2006 and 2007. For water, a shift of 0.2 would mean a factor of 13.

  So calibration errors and changing observing conditions swamp the band pairs. A usable result needs those errors removed and a full fit of each spectrum, as in published VIRTIS-H work [34].
- **Amendments 18A to 18C (stopped, not measured).** NRAO delivered one VLA epoch (2021-09-10) as raw data. The archive marks all four 2021 Venus blocks "Do Not Calibrate", so no calibrated copy exists. I calibrated the epoch by hand. Its calibrator source failed the registered smoothness check (four windows more than 10% off; three still fail with the satellite TV band removed, post hoc). The epoch counts as not calibrated. I stopped here: deep SO2 after 2019 is not measured from public VLA data.

### 4.4 Chemistry that might be new

Five patterns in my reruns point to chemistry that no published explanation fits well. None is a detection, and none needs life. Three are post hoc, so they count only as leads. The preprint gives the figures (Section 5 of `Venus clouds preprint.md`).

| Lead | Status | Key numbers | What would settle it |
|---|---|---|---|
| A phosphorus ion that behaves like free atoms | Post hoc | At low electron energy, 1.08 to 1.47 of its normal count in the cloud. Phosphine predicts 0.56 to 0.73 | Lab tests of phosphorus compounds on a hot-filament ion source |
| A mass-47 ion below the clouds | Post hoc | Best mix: about 2/3 methanethiol, 1/3 ethanethiol | One lab number for pure SO2 (see item 2) |
| Material made in the hot inlet (mass 78) | Registered (not benzene). The reading is post hoc | Appears after the inlet passes about 253 C. Matches benzene in 2 of 5 checks | Heat acid droplets with candidate organics in a copy of the inlet |
| Acid-made dyes as the ultraviolet absorber | Registered | Fit error 0.034, against 0.031 for iron chloride plus SO2, which fails on iron supply by at least 100 times. Ratio of the two main bands 0.023 to 0.027, under the 0.042 limit | Lab band strengths in 75 to 96% acid at cloud temperatures, which also test the carbon gap |
| Elemental sulfur as a dry store for SO2 | Registered, open | The only candidate store not ruled out | A lab rate for CO turning SO2 into sulfur in acid |

1. **The phosphorus ion.** The ion follows the air entering the instrument and reads almost zero while the inlet was blocked. At low electron energy it acts like free atoms in the cloud, and like a piece of a larger molecule below it. Phosphorus in cloud particles, at the level the Vega landers reported (1 to 5 mg per cubic metre), would give about 1 to 5 ppm of atoms if the hot filament broke it up. That fits the amount. One problem: Vega saw no phosphorus above 52 km, and the ion is present from 59.9 km.
2. **Mass 47 below the clouds.** The extra signal beyond what carbon dioxide makes follows water and hydrogen sulfide, not SO2. Chloromethane, nitrous acid, formic acid and dimethyl disulfide are ruled out. The sulfur organic reading works only if pure SO2, on this kind of instrument, makes fewer than 0.62 ions at mass 48 for each SO2 ion. Published values run from 0.49 to 0.82, so a mix with no sulfur organics also fits.
3. **The hot inlet as a small reactor.** The mass-78 signal and the old "iron oxide" signal at mass 72 rise together after cloud material blocked the inlet. My reading is that heated droplets made them, either from trapped organics or from a ring-shaped molecule bound to the acid. What the inlet made may tell us what the droplets hold.
4. **Acid-made dyes.** Small aldehydes in strong acid join into coloured chains, the "red oil" known from industrial acid. Bands at lab positions fit MESSENGER as well as iron chloride plus SO2, but not better. Iron chloride, the one candidate that fits equally well, fails on supply: the clouds need at least 100 times more iron than any known source can keep there (Section 4.2). That leaves the dyes as the strongest candidate that my tests have not ruled out. They are not yet the likely answer, for two reasons. First, they may have a supply gap of their own: the one published model of organic carbon in the droplets gives about 1,000 to 4,600 times too little to make enough dye [21, 44]. Second, they need aldehydes in the upper cloud, which nobody has measured.

   I tested the carbon supply with my own small model of how sunlight makes formaldehyde from carbon monoxide (Amendment 21, registered). The published model's code is not public. Mine reproduces its published result that 5.5 ppb of nitric oxide cuts formaldehyde about 50 times [44]. It does so only when the cloud layer holds almost no oxygen (1 ppb or less). Three results follow:
   - **Oxygen, not nitric oxide, controls the supply.** Above a few ppb of oxygen, the step between carbon monoxide and formaldehyde reacts with oxygen first. At 100 to 300 ppb of oxygen, removing nitric oxide changes almost nothing.
   - **With no nitric oxide and almost no oxygen, the supply might be enough.** Formaldehyde would bring 5.6e9 to 9e11 carbon atoms per square centimetre per second into the droplets, against 4e8 to 7e9 needed. That holds only if the carbon builds up in the droplets as glycolic acid. Lab work shows glycolic acid forms and lasts weeks in hot, concentrated mixtures [44]. No one has shown it forms at cloud temperatures from the tiny formaldehyde amounts involved.
   - **So the 1,000-times gap may not be settled.** It assumes that dissolved formaldehyde does not build up. If it did build up as glycolic acid, which is untested, the gap could close, as long as oxygen at 60 to 70 km is below roughly 1 to 80 ppb (the limit depends on the unknown amount of hydrogen sulfide). Oxygen at that height has never been measured. The observed limit just above it is 300 ppb [45], and models predict more.
   - **I tried to measure the oxygen, and the data were not good enough (Amendment 22, registered).** Sunlight reflected from the cloud tops carries oxygen's band at 762 nm. I searched 17 archive spectra of Venus from the ESPRESSO spectrograph on the Very Large Telescope (2018). The test failed its own validation: leftover errors from Earth's oxygen lines gave noise of about 35 ppm, so I report no value. Even perfect modelling of these spectra would reach only about 6 ppm. The dye route needs oxygen below about 0.001 to 0.08 ppm, which no telescope on the ground can reach. Only a probe in the cloud can measure it.

   Two cautions. This is my model, checked only against the published effect of nitric oxide. And it says nothing about the spectrum: so far, heated formaldehyde and glycolic acid in acid give brown tar, not the sharp bands that fit. A rough timing estimate from the published lab times also suggests that colour may form too slowly at cloud-top temperatures (weeks to years, against droplet lifetimes of 1 month to 1 year).
5. **Elemental sulfur.** Every named dry store failed the four registered tests except two routes to elemental sulfur (Amendment 16D). The route in which CO turns SO2 into sulfur has no measured rate in acid. The route through hydrogen sulfide lacks hydrogen sulfide in the cloud. If the SO2 is stored and not destroyed, sulfur in falling particles is the most likely store.

**Net for this section.** None of the claimed signs of life survives my reruns. Four real puzzles stay open: where the SO2 goes, the ultraviolet absorber, the large particles, and the phosphorus ion. Section 4.4 lists five chemistry leads that may bear on them. I do not claim more than that.

## 5. Next steps that could confirm or rule out life

I think data from telescopes and orbiters have reached their limit for this question. The deciding steps are measurements inside the clouds, plus lab work on chemistry in concentrated acid.

### 5.1 Missions

1. **Rocket Lab and MIT Venus Life Finder.** A small probe will carry an instrument that shines light on cloud particles as it falls [35]. It measures their size and shape and how they bend light, and it detects the glow that some organic molecules give off [35, 36]. The mission has no confirmed launch date and waits for the Neutron rocket [37].
2. **DAVINCI.** A probe with instruments will sample the atmosphere through the clouds down to the surface [38]. Its mass spectrometer could measure oxygen in the upper cloud, the number that decides the dye supply (Section 4.4), if it can tell oxygen from a sulfur ion of almost the same mass. NASA's budget request for 2027 proposes to cancel it [39].
3. **VERITAS and EnVision.** Both orbiters carry two-frequency radio links. Radio signals that pass through the atmosphere at two frequencies can measure sulfuric acid vapour, SO2 and acid droplets together, down to about 10 mg of droplets per cubic metre [40]. The European Space Agency approved EnVision in January 2024 [41]. The same budget request also proposes to end VERITAS and the US part of EnVision [39].

### 5.2 Work with telescopes and archives

1. Watch the phosphine and SO2 lines at the same time with JCMT and ALMA. Use pipelines that hide the answer until the end, and compare with sky positions where no line is expected.
2. Measure SO2 and water below the clouds with detailed infrared spectra from iSHELL and similar instruments. This needs a model of carbon dioxide absorption that recovers a known SO2 value. My three attempts did not (Section 4.3).
3. Use VLA radio brightness at several frequencies to track deep SO2 over time. Public 2021 VLA data are not calibrated by NRAO and my hand calibration failed its check, so this needs a team with VLA calibration experience or new observations.

### 5.3 Lab work in concentrated sulfuric acid

1. Measure how strongly the aldehyde dyes absorb at 365 and 458 nm in 75 to 96% acid at 250 to 300 K (about -20 to 25 C). Related molecules suggest 35,000 to 74,000 per M per cm, so this mainly tests the spectral fit, not the size of the carbon gap.
2. Keep glycolic acid and formaldehyde with carbon monoxide in cold acid (250 to 300 K) for months, in the dark and under ultraviolet light. Check whether they ever give a sharp band near 365 nm, not tar, and how fast. The protocol and predictions are in `venus_uv_osso/enal_tddft/LAB_PROTOCOL.md`.
3. Measure how fast CO turns SO2 into elemental sulfur in concentrated acid. This is the only dry store for SO2 still open (Section 4.4).
4. Test phosphorus compounds on a hot-filament ion source like the one on Pioneer Venus, to explain the phosphorus ion.
5. Measure, on a copy of that ion source, how many mass-48 ions pure SO2 makes for each SO2 ion. A value under 0.62 supports sulfur organics below the clouds (Section 4.4).
6. Heat sulfuric acid droplets with candidate organics in a copy of the Pioneer Venus inlet, past 253 C, and record what forms at masses 72 and 78.
7. Extend the stability tests for DNA bases and protein chains to cloud temperatures and longer times [29, 30].

### 5.4 This project's queue

1. Amendment 18: VIRTIS-H 2011 band pairs. Closed, because the first check did not pass (Section 4.3). A new attempt needs a full fit of each spectrum.
2. VLA deep SO2: stopped (Amendments 18B and 18C failed the calibration check). Reopen only with a calibrated product.
3. iSHELL: closed. The scattering code exists, but no model passed its check on 3 January 2019 (Section 4.3). A new attempt needs a carbon dioxide model that is checked on a different night first.
4. The lab plan for the dye bands (`venus_uv_osso/enal_tddft/LAB_PROTOCOL.md`).

## 6. Speculation

Everything in this section is a guess. None of it is evidence.

- **Guess 1: an organic pigment.** If the ultraviolet absorber is organic, a probe may find glowing particles near 60 to 65 km. That is what chemistry driven by the acid predicts [21]. A biological pigment would need a narrower, more specific signature.
- **Guess 2: a sulfur store in the large particles.** The large particles may hold a dry solid that takes up SO2 and then falls. That would join two puzzles in one answer, and it needs no life. Elemental sulfur is the only candidate my tests leave open.
- **Guess 3: phosphorus in the particles.** The phosphorus ion may come from phosphorus compounds in the droplets, not from a gas. If so, a probe will find phosphorus in particles and no phosphine gas at ppm levels. The ion's atom-like behaviour at low electron energy supports this (Section 4.4), but that reading is post hoc.
- **Guess 4: a wetter cloud.** If the 2025 water estimate holds [25], some droplets may be less hostile than the standard model says. How much usable water they hold would then be the first number to measure.
- **Guess 5: a haze refuge.** Dried-out spores may wait in the haze below the clouds, at 33 to 48 km [3]. Waves in the atmosphere may then lift them back into the clouds [3]. A probe would then find more cells below the clouds than in them.
- **Guess 6: a short visit.** Cells may arrive by impact and survive for a short time [32]. That would make Venus a test of survival, not of origin.

My bet is that the first probe finds interesting chemistry and no clear sign of life. I would be glad to lose that bet.

## References

1. Limaye, S. S., et al. 2018. Venus' spectral signatures and the potential for life in the clouds. Astrobiology 18(9), 1181-1198. https://doi.org/10.1089/ast.2017.1783
2. Hallsworth, J. E., et al. 2021. Water activity in Venus's uninhabitable clouds and other planetary atmospheres. Nature Astronomy 5, 665-675. https://doi.org/10.1038/s41550-021-01391-3
3. Seager, S., Petkowski, J. J., Gao, P., et al. 2021. The Venusian lower atmosphere haze as a depot for desiccated microbial life: a proposed life cycle for persistence of the Venusian aerial biosphere. Astrobiology 21(2). https://doi.org/10.1089/ast.2020.2244
4. Greaves, J. S., Richards, A. M. S., Bains, W., et al. 2021. Phosphine gas in the cloud decks of Venus. Nature Astronomy 5, 655-664. https://doi.org/10.1038/s41550-020-1174-4
5. ESO / ALMA. 2020 (17 November). Announcement ann20030: ALMA Venus data recalibration. https://www.eso.org/public/announcements/ann20030/
6. Greaves, J. S., Richards, A. M. S., Bains, W., et al. 2021. Reply to: No evidence of phosphine in the atmosphere of Venus from independent analyses. Nature Astronomy 5, 636-639. https://doi.org/10.1038/s41550-021-01424-x. Preprint: Re-analysis of phosphine in Venus' clouds, arXiv:2011.08176.
7. Snellen, I. A. G., Guzman-Ramirez, L., Hogerheijde, M. R., Hygate, A. P. S., van der Tak, F. F. S. 2020. Re-analysis of the 267 GHz ALMA observations of Venus: no statistically significant detection of phosphine. Astronomy and Astrophysics 644, L2. https://doi.org/10.1051/0004-6361/202039717
8. Villanueva, G. L., et al. 2021. No evidence of phosphine in the atmosphere of Venus from independent analyses. Nature Astronomy 5, 631-635. https://doi.org/10.1038/s41550-021-01422-z
9. Akins, A. B., Lincowski, A. P., Meadows, V. S., Steffes, P. G. 2021. Complications in the ALMA detection of phosphine at Venus. The Astrophysical Journal Letters 907(2), L27. https://doi.org/10.3847/2041-8213/abd56a
10. Lincowski, A. P., Meadows, V. S., et al. 2021. Claimed detection of PH3 in the clouds of Venus is consistent with mesospheric SO2. The Astrophysical Journal Letters 908(2). https://doi.org/10.3847/2041-8213/abde47
11. Encrenaz, T., et al. 2020. A stringent upper limit of the PH3 abundance at the cloud top of Venus. Astronomy and Astrophysics 643, L5. https://doi.org/10.1051/0004-6361/202039559
12. Encrenaz, T., et al. 2024. Stringent upper limits of minor species at the cloud top of Venus: PH3, HCN, and NH3. Astronomy and Astrophysics 690, A304. https://doi.org/10.1051/0004-6361/202451495
13. Cordiner, M. A., et al. 2022. Phosphine in the Venusian atmosphere: a strict upper limit from SOFIA GREAT observations. Geophysical Research Letters 49, e2022GL101055. https://doi.org/10.1029/2022GL101055
14. Royal Astronomical Society. 2025 (9 July). Life on Venus? UK probe could reveal the answer. https://ras.ac.uk/news-and-press/research-highlights/life-venus-uk-probe-could-reveal-answer
15. Greaves, J. S., Petkowski, J. J., Richards, A. M. S., Sousa-Silva, C., Seager, S., Clements, D. L. 2023. Recovering phosphine in Venus' atmosphere from SOFIA observations (comment on Cordiner et al.). Geophysical Research Letters 50, e2023GL103539. https://doi.org/10.1029/2023GL103539
16. Clements, D. L. 2024. Venus phosphine: updates and lessons learned. arXiv:2409.13438 (IAU Symposium 387). https://arxiv.org/abs/2409.13438
17. Mogul, R., Limaye, S. S., Way, M. J., et al. 2021. Venus' mass spectra show signs of disequilibria in the middle clouds. Geophysical Research Letters 48, e2020GL091327. https://doi.org/10.1029/2020GL091327
18. Bains, W., Petkowski, J. J., Rimmer, P. B., Seager, S. 2021. Production of ammonia makes Venusian clouds habitable and explains observed cloud-level chemical anomalies. PNAS 118(52), e2110889118. https://doi.org/10.1073/pnas.2110889118
19. Perez-Hoyos, S., et al. 2018. Venus upper clouds and the UV absorber from MESSENGER/MASCS observations. Journal of Geophysical Research: Planets 123, 145-162. https://doi.org/10.1002/2017JE005406
20. Lefevre, M., Lefevre, F., Maattanen, A., et al. 2026. The impact of the sulfur allotropes and sulfur hydrides on the Venus cloud chemistry. Journal of Geophysical Research: Planets 131, e2025JE009523. https://doi.org/10.1029/2025JE009523
21. Spacek, J., Lee, Y. J., Rimmer, P. B., Petkowski, J. J. 2025 (revised 2026). A model of UV-blue absorbance in bulk liquid of Venusian cloud aerosols is consistent with efficient organic absorbers at high concentrations. arXiv:2505.00880. https://arxiv.org/abs/2505.00880
22. Rimmer, P. B., Jordan, S., Constantinou, T., et al. 2021. Hydroxide salts in the clouds of Venus: their effect on the sulfur cycle and cloud droplet pH. The Planetary Science Journal 2(4), 133. https://doi.org/10.3847/PSJ/ac0156
23. Bierson, C. J., Zhang, X. 2020. Chemical cycling in the Venusian atmosphere: a full photochemical model from the surface to 110 km. Journal of Geophysical Research: Planets. https://doi.org/10.1029/2019JE006159
24. Petkowski, J. J., Seager, S., Grinspoon, D. H., et al. 2024. Astrobiological potential of Venus atmosphere chemical anomalies and other unexplained cloud properties. Astrobiology. https://doi.org/10.1089/ast.2022.0060. Preprint arXiv:2401.04708.
25. Mogul, R., Zolotov, M. Yu., Way, M. J., Limaye, S. S. 2025. Re-analysis of Pioneer Venus data: water, iron sulfate, and sulfuric acid are major components in Venus' aerosols. Journal of Geophysical Research: Planets 130(9). https://doi.org/10.1029/2024JE008582
26. Knollenberg, R. G., Hunten, D. M. 1980. The microphysics of the clouds of Venus: results of the Pioneer Venus particle size spectrometer experiment. Journal of Geophysical Research 85(A13), 8039-8058. https://doi.org/10.1029/JA085iA13p08039
27. Toon, O. B., et al. 1984. Large, solid particles in the clouds of Venus: do they exist? Icarus 57(2), 143-160. https://doi.org/10.1016/0019-1035(84)90063-0
28. Manna, A., Pal, S., Hazra, M. 2020. Detection of simplest amino acid glycine in the atmosphere of Venus. arXiv:2010.06211 (not peer reviewed). https://arxiv.org/abs/2010.06211
29. Seager, S., et al. 2023. Stability of nucleic acid bases in concentrated sulfuric acid: implications for the habitability of Venus' clouds. PNAS 120(25), e2220007120. https://doi.org/10.1073/pnas.2220007120
30. Zhang, J. Y., Dregni, A., Petkowski, J., Seager, S., Hong, M. 2026. Peptides adopt stable omega-loop structures in concentrated sulfuric acid. PNAS 123, e2618039123. https://doi.org/10.1073/pnas.2618039123. Summary: https://news.mit.edu/2026/study-peptides-can-form-well-defined-structures-harsh-venus-conditions-0831
31. Olewicz, A., Slowik, G. P., Kolarik, M. 2026. Acidophilic fungi as possible candidates for living forms in the Venus clouds. Scientific Reports 16, 26553. https://doi.org/10.1038/s41598-026-57245-3
32. Guinan, E., Austin, T., O'Rourke, J., Izenberg, N., Silber, E., Trembath-Reichert, E. 2026. A panspermia origin for Venus cloud life. Journal of Geophysical Research: Planets 131. https://doi.org/10.1029/2025JE009296
33. Marcq, E., Amine, I., Duquesnoy, M., Bezard, B. 2021. Evidence for SO2 latitudinal variations below the clouds of Venus. Astronomy and Astrophysics 648, L8. https://doi.org/10.1051/0004-6361/202140837
34. Marcq, E., et al. 2023. Minor species in Venus' night side troposphere as observed by VIRTIS-H/Venus Express. Icarus 405, 115714. https://doi.org/10.1016/j.icarus.2023.115714
35. Seager, S., et al. 2022. Venus Life Finder missions motivation and summary. Aerospace 9(7), 385. https://doi.org/10.3390/aerospace9070385
36. Baumgardner, D., Fisher, T., Newton, R., et al. 2022. Deducing the composition of Venus cloud particles with the autofluorescence nephelometer (AFN). Aerospace 9, 492. https://doi.org/10.3390/aerospace9090492
37. Next Spaceflight. Venus Life Finder, Neutron, status "Planned", no confirmed date (accessed December 2026). https://www.nextspaceflight.com/launches/details/5661
38. Garvin, J. B., Getty, S. A., Arney, G. N., et al. 2022. Revealing the mysteries of Venus: the DAVINCI mission. The Planetary Science Journal 3(5), 117. https://doi.org/10.3847/PSJ/ac63c2
39. Dreier, C. 2026 (23 April). The FY 2027 NASA budget request. The Planetary Society. https://www.planetary.org/articles/analyzing-the-fy-2027-nasa-budget-request
40. Akins, A. B., Bocanegra-Bahamon, T. M., Wang, K.-N., et al. 2023. Approaches for retrieving sulfur species abundances from dual X/Ka band radio occultations of Venus with EnVision and VERITAS. arXiv:2304.02006 (accepted to The Planetary Science Journal). https://arxiv.org/abs/2304.02006
41. European Space Agency. 2024 (25 January). We're heading for Venus: ESA approves EnVision. https://www.esa.int/Science_Exploration/Space_Science/We_re_heading_for_Venus_ESA_approves_EnVision
42. Perrin, M. Y., Hartmann, J. M. 1989. Temperature-dependent measurements and modeling of absorption by CO2-N2 mixtures in the far line-wings of the 4.3 um CO2 band. Journal of Quantitative Spectroscopy and Radiative Transfer 42, 311.
43. Cotton, D. V., Bailey, J., Crisp, D., Meadows, V. S. 2012. The distribution of carbon monoxide in the lower atmosphere of Venus. Icarus 217, 570. https://arxiv.org/abs/1105.4406
44. Spacek, J., Rimmer, P., Owens, G. E., Cady, S. R., Sharma, D., Benner, S. A. 2024. Production and reactions of organic molecules in clouds of Venus. ACS Earth and Space Chemistry 8, 89-98. https://doi.org/10.1021/acsearthspacechem.3c00261
45. Trauger, J. T., Lunine, J. I. 1983. Spectroscopy of molecular oxygen in the atmospheres of Venus and Mars. Icarus 55, 272-281.
