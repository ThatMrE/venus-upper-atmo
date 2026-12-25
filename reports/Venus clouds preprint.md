# Venus's clouds show anomalies, not life: a reanalysis of public data

Elliot Roth (Independent researcher; Biopunk Lab; General Partner, Haus Fund). Contact: elliot@haus.fund

Version 1, December 2026. Not peer reviewed.

## Key Points

- I reran the claimed signs of phosphine and glycine at Venus on their own public data. None holds up as a detection
- A test that I published before I downloaded any data finds no phosphine in 692 telescope spectra from 2017 to 2025
- Five chemical patterns are worth a closer look. None is a sign of life, and each has a cheap laboratory test

## Abstract

Three reports raised the idea of life in Venus's clouds: phosphine gas seen by radio telescopes, phosphine in the 1978 Pioneer Venus mass spectra, and the amino acid glycine. I reran each claim on its own public data. I also ran a test on all 692 processed public phosphine spectra from the JCMT telescope (2017 to 2025), with every choice fixed in public before I downloaded the data. None of the claims survives. The mass-spectrometer counts at mass 34 fit hydrogen sulfide as well as phosphine. The phosphine feature in the ALMA telescope data is no larger than the false features that the same method makes where no gas can be. No JCMT campaign shows a line. The glycine line is not in the data. Each claim leaned on a choice that can be made after seeing the data, such as the baseline or the fragment pattern. With noise that is larger than ideal and has structure, such choices make false features. Three puzzles remain: sulfur dioxide (SO2) disappears inside the clouds, something unknown absorbs ultraviolet light, and the clouds hold large particles of unknown makeup. Ordinary chemistry can plausibly explain all three. The reruns also turned up five chemical patterns that may be new: a phosphorus ion at mass 31, separate from the mass-34 counts, that behaves like free phosphorus atoms, a possible sulfur-organic signal below the clouds, material that the probe's hot inlet made from cloud droplets, acid-made organic dyes that match the ultraviolet absorber, and elemental sulfur as the only open way to store SO2 without water. My attempts to measure SO2 below the clouds after 2010 failed their own checks.

## Plain Language Summary

In 2020 astronomers reported phosphine above the clouds of Venus, a gas linked to life on Earth. Others reported phosphine inside the clouds and the amino acid glycine above them. I repeated each analysis on the public data, with pass rules written down first. None of the claimed molecules holds up. The phosphorus seen by the Pioneer Venus probe in 1978, a separate signal from the phosphine claim, is real, but it behaves more like phosphorus in cloud particles than like phosphine gas. Four puzzles stay open: where sulfur dioxide (SO2) goes inside the clouds, what absorbs ultraviolet light, what the large cloud particles are, and that phosphorus. None of them needs life. Iron chloride, the usual ultraviolet absorber, needs at least 100 times more iron than any known source supplies. Dyes made from small organic molecules in the acid fit as well, but their carbon supply depends on cloud-top oxygen, which archive spectra could not measure. Three routes to SO2 below the clouds after 2019, including the Very Large Array radio telescope, each had to recover a known value first. All three failed, so I report none. The open questions need a probe in the clouds and laboratory tests in concentrated sulfuric acid.

## Keywords

Venus, clouds, phosphine, biosignatures, reanalysis, pre-registration

## 1. Introduction

In 2020 a team reported phosphine in Venus's atmosphere and suggested that life in the clouds might make it ([Greaves et al. 2020](https://arxiv.org/pdf/2009.06593)). A reanalysis of the 1978 Pioneer Venus mass spectra then reported phosphine inside the clouds ([Mogul et al. 2021a](https://pmc.ncbi.nlm.nih.gov/articles/PMC8244101)). A preprint reported glycine above the clouds ([Manna, Pal and Hazra 2020](https://arxiv.org/abs/2010.06211)). Independent teams found no phosphine ([Snellen et al. 2020](https://arxiv.org/abs/2010.09761), [Villanueva et al. 2021](https://arxiv.org/pdf/2010.14305), [Cordiner et al. 2022](https://web3.arxiv.org/pdf/2210.13519)). The discovery team answered each objection, and the dispute is now six years old ([Petkowski et al. 2024a](https://arxiv.org/pdf/2401.04708)).

Most of the raw data behind these claims are public, but the debate has mostly added new observations instead of rerunning the old ones. I asked a narrow question: if I rerun each claim on its own data, and measure significance against the real noise, does it survive?

The layer that matters is 48 to 60 km. There, pressure and temperature are close to those at Earth's surface. Almost no public dataset measures what the air contains inside that layer. Telescopes and orbiters see the cloud tops and above, or the gas below the clouds. The only direct sample is the mass spectrometer on the 1978 Pioneer Venus probe (Appendix A). Figure 1 shows the whole column: what each layer holds, what has been measured, and which claims remain unconfirmed.

![Figure 1. The atmosphere of Venus from the surface to 90 km, on one height axis. (a) The six layers, with droplet families drawn to show size order only, not scale, and ticks where the 1978 Pioneer Venus probe measured pressure and temperature. (b) Temperature: filled points are the 1978 probe values, open points are rounded reference-atmosphere values. (c) SO2 and (d) water vapour: solid bars are measured ranges. (e) Claims and limits: striped bars are claimed or fitted values that are not confirmed, and hollow bars are upper limits, so the true value lies anywhere up to the solid edge. Each bar spans a whole layer, so it shows a range for that layer, not a measured profile. The values and their sources per layer are in the repository (interactive/atmo_figure) and the interactive walkthrough. Drawn with matplotlib and pypubfigs (Steenwyk and Rokas 2021), following the Iris figure workflow.](fig01_column.png)

## 2. Data

I analysed 12 public datasets. Appendix A gives access details for each.

- the Pioneer Venus probe mass-spectrometer counts, 1978
- 692 JCMT radio spectra near the phosphine line, 2017 to 2025
- the 2019 ALMA phosphine data, both the processed image cube and the raw data
- the ALMA data used for the glycine claim
- 960 ultraviolet and visible spectra from the MESSENGER flyby, 2007
- 46 ultraviolet files and 72 sunlight-through-the-atmosphere scans from Venus Express
- Venus Express radio signals that passed through the atmosphere (246 passes)
- 14 pairs of ultraviolet images and 99 radio profiles from the Akatsuki orbiter
- infrared spectra of Venus's night side from the iSHELL instrument on the NASA Infrared Telescope Facility, 2019
- infrared spectra of Venus's night side from the VIRTIS-H instrument on Venus Express, 2006, 2007 and 2011

## 3. Methods

Two rules apply to every test.

1. **Measure significance against the data, not against a formula.** For each claimed line, I applied the same method at places in the same spectrum where no line can be. The share of those places that look as strong as the claim is the false-alarm rate.
2. **Check that the method can find a real line.** I added fake lines of known depth to the data and measured how much of each one the method recovered.

Where I could, I also "registered" the test: I committed the method and the rule for pass or fail to a public repository before I ran it. For the JCMT test I did this before I downloaded any spectra. Results found after looking at the data are labelled "post hoc". They are leads for a new test, not results. Appendix B gives each method in full, with its limits and scripts.

## 4. Results

Table 1 lists each test and its result. An interactive version lets readers step through each claim beside its no-line control (Open Research).

**Table 1. Tests on public data.**

| Question | Data | Result | Verdict |
|---|---|---|---|
| Phosphine inside the clouds? | Pioneer Venus mass spectrometer, 1978 | Hydrogen sulfide fits as well. The phosphine share could be anything from 1% to 85% | Phosphine not needed |
| Phosphine above the clouds? | ALMA, 2019 | The method makes false "three-sigma" features in 30% to 80% of spectra with no line | Not detected |
| Phosphine in JCMT data? | 692 spectra, 2017 to 2025, registered | No campaign passes the rule | Not detected. Broad line wings not tested |
| Glycine? | ALMA, 2019 | Signal 0.2 to 3.4 times the noise, in the wrong direction, against a claimed 16.7 | Not supported |
| A sulfur-oxygen molecule (OSSO) as the ultraviolet absorber? | ALMA, MESSENGER | Fits only if its band sits near 316 nm, and then needs about 250 times the amount that chemistry predicts | Unlikely |
| Iron chloride as the ultraviolet absorber? | MESSENGER with lab spectra | Fits well, but needs far more chloride and iron than the clouds can supply | Chemically doubtful |
| Acid-made organic dyes as the ultraviolet absorber? | MESSENGER with lab band positions, registered | Fit as well as iron chloride plus SO2. The published carbon supply is 1,000 to 4,600 times too low, but my formaldehyde model says the gap might close, but only with almost no oxygen and untested carbon build-up in the droplets | Open, needs lab band strengths |
| Organics in the upper haze? | Venus Express sunlight scans | No carbon-hydrogen band. Organics below about 1% of droplet volume | None found |
| Acid vapour below the clouds? | Venus Express radio | 0 to 5 parts per million (ppm) in 2007, about three times more at the north pole by 2009 to 2012 | Ordinary chemistry, changing background |
| SO2 and water below the clouds after 2010? | iSHELL 2019, VIRTIS-H 2006 to 2011, registered | Both infrared methods failed their own checks | No new value |

### 4.1 Phosphine in the Pioneer Venus mass spectra

The in-cloud claim rests on 19 counts at mass 34, at 51.3 km. Phosphine and hydrogen sulfide both weigh about 34 mass units. They differ by 0.01, and the instrument could not tell them apart: that needs 4 to 7 times the resolution it had. I fitted the 14 neighbouring mass channels together, with peak shapes measured from the instrument's own calibration gases. Hydrogen sulfide alone fits as well as any mixture (Figure 2). The small excess at mass 34 is real, not an instrument effect.

The channel at mass 31, where a phosphorus ion lands, is more interesting. It holds a real phosphorus ion that rises and falls with the air entering the instrument. In the clouds it is too strong to be a piece of phosphine: 0.74 phosphorus ions per mass-34 count, against at most 0.49. Section 5.1 gives my reading of it.

![Figure 2. Pioneer Venus mass spectrometer at 51.3 km: the counts against single-gas fits, the likely phosphine share, and fitted counts against altitude.](lnms_deconvolution.png)

### 4.2 Phosphine above the clouds: ALMA and JCMT

The ALMA claim removed a wavy baseline from the spectrum with a high-order curve. I used the same method at places with no line. The apparent signal-to-noise varied 3 to 12 times more than it should, and false "three-sigma" features appeared in 30% to 80% of spectra (Figure 3). The processed image cube also shows only about 15% of a real planet-wide line, so any amount read from it is about 6.6 times too low. The phosphine position stands out only if you choose in advance whether the line points up or down.

![Figure 3. ALMA test: the whole-planet spectrum with two baselines, the spread of apparent signal-to-noise where there is no line, and how much of an added fake line the method recovers.](alma_injection_recovery.png)

The JCMT test covered all 5 public campaigns (Figure 4). The registered rule needed a chance probability of 1% or less. No campaign came close: 100% (2017), 9% (2020), 45% (2022), 55% (2023) and 24% (2025). The 2022 and 2025 spectra show dips at the phosphine position, but places with no line show dips just as large. The 2023 campaign would have detected a planet-wide line deeper than 0.008% of the signal. A side finding: the velocity recorded in the JCMT files is wrong by up to 47 km/s, enough to move a line out of any search window.

![Figure 4. Registered JCMT phosphine test: the signal at the phosphine position, and the same measure at places with no line, for each campaign.](jcmt_preregistered_test.png)

### 4.3 Glycine

The glycine claim reported a line with a signal 16.7 times the noise. In the same data I measured 0.2 to 3.4 times the noise, in the wrong direction. The claimed line sits next to a sulfur oxide line that the observation targeted. At places with no line, the same method gives false "three-sigma" features 11% to 31% of the time.

### 4.4 The ultraviolet absorber

Something at the cloud tops absorbs ultraviolet light, and no one knows what it is. I fitted MESSENGER spectra with a layered cloud model. It places the absorber at or just below the cloud tops.

- **Iron sulfate alone** does not fit. It absorbs too far into the ultraviolet.
- **Iron chloride** fits well with SO2 (Figure 5). But it needs about 10 moles of chloride per litre of droplet, and chloride leaves acid droplets as hydrogen chloride gas within weeks to months ([Egan, James and Plane 2025a](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376184/)). It also needs about 100 times more iron than any supply route I found.
- **OSSO** fits only if its band sits near 316 nm, and even then it needs about 250 times the predicted amount. Cloud temperatures barely change its spectrum.
- **Organic dyes made in acid** fit as well as iron chloride plus SO2. They may have a supply gap of their own: the one published model of organic carbon in the droplets gives about 1,000 to 4,600 times too little. My own formaldehyde model says that gap might close, but only if the cloud layer holds almost no oxygen and carbon builds up in the droplets, which is untested (Section 5.4, Appendix B.13).

![Figure 5. The ultraviolet absorber against MESSENGER: iron chloride, iron sulfate, OSSO and the absorber shape the data ask for, under two cloud models.](fecl3_uv_test.png)

So what limits us is laboratory data under cloud conditions, not more spectra of Venus.

### 4.5 Background chemistry

Two results set the non-living background. Sunlight scans of the upper haze show no carbon-hydrogen band, which limits organics to below about 1% of droplet volume. Radio signals show that acid vapour below the clouds changes 2 to 3 times between places and years, and that the polar cloud base is 20 to 30 degrees colder than the standard model. A single probe descent therefore cannot tell an anomaly from normal variation.

### 4.6 SO2 and water below the clouds

To test explanations for the SO2 loss (Appendix B.12), I tried to measure SO2 and water at 30 to 45 km for years after 2010 (Appendix B.11). Each attempt had a registered pass rule. My iSHELL models could not recover the published 160 ppm of SO2 from the same night's data. Two of the three put SO2 at zero (Figure 6). The VIRTIS-H method failed its first check: 2006 and 2007 had to agree, and they did not. A radio model does fit published disc temperatures from the Very Large Array (85 to 140 ppm of SO2), but the one 2021 VLA epoch I obtained failed its calibration check, and I stopped there. So this work adds no new value below the clouds.

![Figure 6. iSHELL test night, 2019-01-03, for the three models. Left: stray light against its registered limit. Middle and right: fitted SO2 and carbon monoxide against the published values and their pass bands. Triangles show carbon monoxide when the assumed CO2 absorption changes within its error. The first model failed the stray-light test, so its SO2 fit was not used.](fig05_ishell_validation.png)

## 5. Chemistry that might be new

None of the five patterns below is a detection, and none needs biology. Each is something that no published explanation fits well, or that points to a substance not yet reported at Venus. Table 2 gives the status of each and the cheapest test that would settle it.

**Table 2. Chemistry leads.**

| Lead | Data | Status | What would settle it |
|---|---|---|---|
| A phosphorus ion that behaves like free atoms | Pioneer Venus mass spectrometer | Post hoc | Lab scans of phosphorus compounds on a hot-filament ion source |
| A mass-47 ion below the clouds, possibly sulfur organics | Pioneer Venus mass spectrometer | Post hoc | One lab ratio for pure SO2 on a copy of the ion source |
| Material made in the hot inlet | Pioneer Venus mass spectrometer | Registered (not benzene). The reading is post hoc | Heat acid droplets with candidate organics in a copy of the inlet |
| Acid-made organic dyes as the ultraviolet absorber | MESSENGER, lab band positions | Registered (fits, not preferred) | Lab band strengths in 75 to 96% acid at cloud temperatures |
| Elemental sulfur as a water-free SO2 store | Published chemistry | Registered (open) | A lab rate for carbon monoxide turning SO2 into sulfur in acid |

### 5.1 A phosphorus ion that behaves like free atoms (post hoc)

In the cloud, the phosphorus ion rises with the air entering the instrument, not with a constant background (Figure 7a). While the inlet was blocked in 1978, it read almost zero, so it was not stored inside the instrument. The instrument also ran at lower electron energies, and that separates whole molecules from pieces of them. In the cloud, the ion's yield at low energy is 1.08 to 1.47 times its normal yield (wide error bars). That matches free phosphorus atoms or P4 better than the 0.56 to 0.73 expected from phosphine (Figure 7b). Below the clouds the same ion behaves like a piece of a larger molecule.

The amount is the second clue. Phosphine would need about 20 ppm, which is 1,000 to 20,000 times the limits from telescopes. Phosphorus in cloud particles, at the level the Vega landers reported (1 to 5 mg per cubic metre), would give about 1 to 5 ppm of atoms if the hot filament broke it up. That is the only candidate I found that fits the amount, the atom-like behaviour and the blocked-inlet test. One problem: Vega saw no phosphorus above 52 km, and the ion is present from 59.9 km. If this holds, the clouds carry solid phosphorus that no telescope has seen.

![Figure 7. The phosphorus ion. (a) Counts in the cloud against the air entering the instrument, with a flow model and a constant background. (b) Yield at low electron energy relative to normal, in and below the clouds, against the ranges expected for free phosphorus atoms, P4, P2 and phosphine. The downward triangle is an upper limit from zero counts.](fig06_pplus_ion.png)

### 5.2 A mass-47 ion below the clouds (post hoc)

Below the clouds, the mass-47 channel holds more counts than carbon dioxide explains. The excess follows water and hydrogen sulfide, not SO2. Chloromethane, nitrous acid and formic acid are ruled out by the other ions they would make. If the excess comes from sulfur organics, the best mix is about two thirds methanethiol and one third ethanethiol (Figure 8a). Dimethyl disulfide is ruled out.

One lab number decides this. Methanethiol also makes an ion at mass 48, and so does SO2. The methanethiol reading works only if pure SO2 makes fewer than 0.62 mass-48 ions per SO2 ion on this kind of instrument (Figure 8b). Published values run from 0.49 to 0.82. A mix with no sulfur organics at all also fits.

![Figure 8. The mass-47 excess below the clouds. (a) Share of each sulfur organic in the best mix, with 95% ranges. (b) The mass-48 signal that methanethiol needs, against the assumed ratio for pure SO2. The grey band is the range seen while the inlet was blocked.](fig07_mass47.png)

### 5.3 Material made in the hot inlet (registered test, post hoc reading)

The 1978 spectra hold a large signal at mass 78, the mass of benzene. The registered test found it is not benzene gas from the atmosphere. Above the clouds there is almost none. It appears while cloud material blocks the inlet and grows after the inlet clears, below 25.9 km, once the inlet passed about 253 °C (Figure 9a). Its pattern of fragments matches benzene in only 2 of 5 checks (Figure 9b). Telescopes allow no more than about 1.5 to 3 parts per billion of benzene at 60 to 80 km.

My reading, which is post hoc: heated cloud material made it, either by baking trapped organics or by releasing a ring compound bound to sulfuric acid. The mass-72 signal once read as iron oxide follows this signal closely, not iron. So the inlet acted as a small chemical reactor, and what it made tells us something about the droplets.

![Figure 9. Mass-78 material in the Pioneer Venus mass spectra. (a) Mass-78 counts per carbon dioxide count above the clouds, while the inlet was blocked, and after it cleared. (b) Fragment ratios observed, relative to benzene. Orange bars fail the registered check.](fig08_mass78.png)

### 5.4 Acid-made organic dyes as the ultraviolet absorber (registered)

Small aldehydes in strong sulfuric acid join into coloured chains, the "red oil" known from industrial acid. I fitted MESSENGER spectra with bands at positions measured in the lab (270, 365 and 458 nm). These fit as well as iron chloride plus SO2, but not better (Figure 10a). Two other band sets did not fit. The 458 nm band comes out at about 2.5% of the 365 nm band, inside the limit from droplet measurements. That points to a young mixture (Figure 10b).

Iron chloride, the one candidate that fits equally well, needs at least 100 times more iron than any source can keep in the clouds (Section 4.4). That makes the dyes the strongest candidate still standing, but not yet the likely answer. They have a supply gap of their own: the one published model of organic carbon in the droplets gives about 1,000 to 4,600 times too little to make enough dye ([Spacek et al. 2025, published 2026](https://arxiv.org/abs/2505.00880)). They also need aldehydes in the upper cloud, which no one has measured.

I rebuilt the formaldehyde step as a small open model (Appendix B.13). It matches the published effect of nitric oxide only when the cloud layer holds almost no oxygen. In that case, with no nitric oxide, formaldehyde could in principle bring enough carbon into the droplets for the dyes (Figure B19). That also assumes the carbon builds up there as glycolic acid, which has not been shown at cloud conditions. Above a few ppb of oxygen, the supply falls far short whatever the nitric oxide. So the carbon gap turns on two unmeasured things: oxygen at 60 to 70 km, and whether formaldehyde carbon builds up in the droplets at all. The next steps are lab work and an oxygen measurement, not more remote data. I tried the oxygen measurement on archive telescope spectra, and they could not reach the levels that matter (Appendix B.13, Figure B20). It needs a probe in the cloud.

![Figure 10. Acid-made dye bands against MESSENGER. (a) Fit error for iron chloride, iron chloride plus SO2, and four band sets from lab spectra in strong acid. The dashed line is the registered limit. (b) The 458 nm to 365 nm band ratio for the two sets that fit, against the droplet limit.](fig09_aldol_uv.png)

### 5.5 Elemental sulfur as a water-free SO2 store (registered)

SO2 falls from about 130 ppm below the clouds to under 1 ppm above them. The cloud is too dry for any process that uses up water to remove it (Appendix B.12). So I asked which solids could store SO2 without water. Each candidate had to use no water, survive in acid, have a supply, and release SO2 again below 45 km. All failed except two, and both are elemental sulfur (Figure 11). One forms when carbon monoxide reduces SO2, but no one has measured how fast that happens in acid. The other forms from SO2 and hydrogen sulfide, but the acid cloud has almost no hydrogen sulfide. So if the SO2 is stored rather than destroyed, elemental sulfur is the most likely store. It would fall in particles and turn back into SO2 near 10 km.

![Figure 11. Possible water-free stores for SO2 against the four registered criteria. Grey means partly met or unknown.](fig10_so2_storage.png)

## 6. Discussion

### 6.1 What remains unexplained

The tests remove the claimed signs of life, but real puzzles remain.

- **The phosphorus ion.** It is real and follows the incoming air, and it is too strong to be a piece of phosphine (Section 5.1).
- **The mass-34 excess at 51.3 km.** It fits hydrogen sulfide, but it is about 20 times too large to come from the known inlet blockage.
- **A small infrared shortfall in the upper haze.** The carbon-hydrogen region sits 2% to 3% below every acid model at all heights. Either the instrument or the haze causes it.
- **The ultraviolet absorber.** No candidate both fits and is confirmed in the lab. Acid-made dyes are the best open candidate, but they face a carbon supply gap (Section 5.4).
- **SO2 disappearing in the clouds.** Gas chemistry alone cannot explain it ([Petkowski et al. 2024a](https://arxiv.org/pdf/2401.04708)). Appendix B.12 narrows the options, and elemental sulfur is the only water-free store left (Section 5.5).

### 6.2 Why the claims failed

Each claim depended on a choice that someone could make after seeing the data: the baseline curve, whether the line points up or down, the fragment pattern, the velocity. With noise that has structure, such choices can make a "three-sigma" feature where there is no line. Archive products add hidden factors, such as the ALMA cube's 15% response and the wrong JCMT velocity. Any amount read from an archive product needs a fake-line test like the ones here.

### 6.3 Experiments that could settle the open questions

From cheapest to most expensive (Appendix C.6 gives the full list):

1. **Run the frozen JCMT test on each new data release**, and extend it to the broad line wings behind the in-cloud claim of about 0.3 ppm ([Clements 2024](https://arxiv.org/abs/2409.13438)).
2. **Measure three lab numbers:** the band strengths of acid-made dyes, the SO2 ion ratio that decides the mass-47 reading, and how phosphorus compounds behave on a hot filament.
3. **Ask the instrument teams for their calibrations**, such as the mass-spectrometer team's hydrogen sulfide profile.
4. **Map the ultraviolet band shape across latitude and time.** One compound should give one fixed shape, but the Akatsuki two-colour ratio already changes from 0.56 at the equator to 0.66 at 55°.
5. **Run a droplet test on a copy of the 1978 inlet**, to see what heated cloud droplets release at masses 31 to 34 and 72 to 78.
6. **Download the Very Large Array data from 2011 on** and run the registered radio test for SO2 below the clouds.
7. **Observe two phosphine lines at once.** One line next to an SO2 line cannot settle the question.
8. **Fly the right instruments:** a mass spectrometer with at least four times the 1978 resolution, an acidity sensor on the particle inlet, and a balloon that stays near 52 to 55 km for days.

### 6.4 Limits of this work

The analyses are mine and not peer reviewed. I worked from public products. For JCMT these are processed files, not raw data, and 3 of 11 observations from 2017 have no processed file. For the mass spectrometer, the fragment patterns come from general reference spectra, which widens the phosphine range. My infrared model, including a scattering code I wrote, could not reproduce a published result from the same data (Appendix B.11). Appendix B gives the limits of each test.

## 7. Conclusions

No signal from Venus's clouds is evidence of life. Every life-related claim that I could rerun on its own public data fails. What remains is unexplained chemistry in droplets far more acidic and far drier than anything Earth life grows in. Five patterns in that chemistry may be new (Section 5), and each has a cheap lab test. Fixing analysis choices in public before looking at the data costs almost nothing, and it would have narrowed this debate much sooner.

## Acknowledgments

I thank the instrument teams and archives that made these data public (Appendix A).

AI use statement. {Draft for the author to check and edit.} I used an AI assistant (Claude, made by Anthropic) throughout this work. It wrote most of the analysis code, ran the analyses, searched the literature, and drafted and edited the text under my direction. I chose the questions, reviewed the results, and edited the paper. I take full responsibility for every claim, number and citation in it. The AI tool is not an author. The pre-registration, code and notes for each test are public, so anyone can check the work.

## Open Research

All data used are public. Appendix A gives the archive, identifiers and access details for each dataset.

Software, notes, results files and the JCMT pre-registration are at https://github.com/ThatMrE/venus-upper-atmo {archive a tagged release on Zenodo and cite its DOI here}. The JCMT pre-registration was committed on 15 December 2026, before any spectra were downloaded.

An interactive walkthrough of the evidence is in the same repository, at interactive/index.html {add the public URL once hosted, for example on GitHub Pages}. It shows, for each claim, the claimed signal next to what the same method finds at line-free positions. The script interactive/build_evidence.py reads every number on that page from the results files, so the page and this paper use the same values.

## References

One list of every source cited in the main text and the appendices. Entries with a DOI were checked against Crossref, arXiv or NCBI records on 19 December 2026; titles are as the publisher gives them. Entries marked "not checked" could not be matched to a record and give what the citing text says. Where two works share a first author and year, a and b follow the year here and in the text.

### Papers and preprints

- Abiusi, F., et al. (2022). Acid Tolerant and Acidophilic Microalgae: An Underexplored World of Biotechnological Opportunities. Frontiers in Microbiology, 13, 820907. https://doi.org/10.3389/fmicb.2022.820907
- Amato, P., et al. (2017). Active microorganisms thrive among extremely diverse communities in cloud water. PLOS ONE, 12(8), e0182869. https://doi.org/10.1371/journal.pone.0182869
- Andreichikov, B. M., et al. (1987). [Vega X-ray radiometer measurements of elements in Venus cloud particles.] Cited as reported in Mogul et al. (2025a); original not checked.
- Bains, W., Petkowski, J. J., & Seager, S. (2024). Venus' Atmospheric Chemistry and Cloud Characteristics Are Compatible with Venusian Life. Astrobiology, 24(4), 371-385. https://doi.org/10.1089/ast.2022.0113 (arXiv:2306.07358)
- Bains, W., et al. (2021a). Phosphine on Venus Cannot Be Explained by Conventional Processes. Astrobiology, 21(10), 1277-1304. https://doi.org/10.1089/ast.2020.2352 (arXiv:2009.06499)
- Bains, W., et al. (2021b). Production of ammonia makes Venusian clouds habitable and explains observed cloud-level chemical anomalies. Proceedings of the National Academy of Sciences, 118(52), e2110889118. https://doi.org/10.1073/pnas.2110889118 (arXiv:2112.10850)
- Bains, W., et al. (2022). Only extraordinary volcanism can explain the presence of parts per billion phosphine on Venus. Proceedings of the National Academy of Sciences, 119(7), e2121702119. https://doi.org/10.1073/pnas.2121702119
- Bains, W., et al. (2023). Large Uncertainties in the Thermodynamics of Phosphorus (III) Oxide (P4O6) Have Significant Implications for Phosphorus Species in Planetary Atmospheres. ACS Earth and Space Chemistry, 7(6), 1219-1226. https://doi.org/10.1021/acsearthspacechem.3c00016 (arXiv:2305.17405)
- Basner, R., et al. (1995). Electron impact ionization of the SO2 molecule. The Journal of Chemical Physics, 103(1), 211-218. https://doi.org/10.1063/1.469634
- Baumgardner, D., et al. (2022). Deducing the Composition of Venus Cloud Particles with the Autofluorescence Nephelometer (AFN). Aerospace, 9(9), 492. https://doi.org/10.3390/aerospace9090492
- Beatty, J. T., et al. (2005). An obligately photosynthetic bacterial anaerobe from a deep-sea hydrothermal vent. Proceedings of the National Academy of Sciences, 102(26), 9306-9310. https://doi.org/10.1073/pnas.0503674102
- Belilla, J., et al. (2019). Hyperdiverse archaea near life limits at the polyextreme geothermal Dallol area. Nature Ecology & Evolution, 3(11), 1552-1561. https://doi.org/10.1038/s41559-019-1005-0
- Butler, B. J., et al. (2001). Accurate and Consistent Microwave Observations of Venus and Their Implications. Icarus, 154(2), 226-238. https://doi.org/10.1006/icar.2001.6710
- Clements, D. L. (2024). Venus Phosphine: Updates and lessons learned. Proceedings of the International Astronomical Union, 20(S387), 43-48. https://doi.org/10.1017/s1743921324001509
- Coppadoro, A. (1909). [HCl solubility in sulfuric acid.] Cited via the E-AIM data compilation; original not checked.
- Cordiner, M. A., et al. (2022). Phosphine in the Venusian Atmosphere: A Strict Upper Limit From SOFIA GREAT Observations. Geophysical Research Letters, 49(22), e2022GL101055. https://doi.org/10.1029/2022gl101055 (arXiv:2210.13519)
- Cotton, D. V., et al. (2012). The distribution of carbon monoxide in the lower atmosphere of Venus. Icarus, 217(2), 570-584. https://doi.org/10.1016/j.icarus.2011.05.020 (arXiv:1105.4406)
- Cupr, V. (1928). [HCl solubility in sulfuric acid.] Cited via the E-AIM data compilation; original not checked.
- Dahal, S., et al. (2023). Microwave observations of Venus with CLASS. The Planetary Science Journal, 4, 154. https://doi.org/10.3847/PSJ/acee76
- Duzdevich, D., et al. (2025). Simple Lipids Form Stable Higher-Order Structures in Concentrated Sulfuric Acid. Astrobiology, 25(4), 270-283. https://doi.org/10.1089/ast.2024.0124 (arXiv:2409.12982)
- Egan, J. V., James, A. D., & Plane, J. M. C. (2025a). Laboratory Measurements of Ferric Chloride (FeCl3) under Venusian Conditions. ACS Earth and Space Chemistry, 9(8), 2127-2136. https://doi.org/10.1021/acsearthspacechem.5c00132
- Egan, J. V., et al. (2025b). Is OSSO a Significant Contributor to the Unknown UV Absorber in Venus' Atmosphere? Geophysical Research Letters, 52(4), e2024GL113090. https://doi.org/10.1029/2024gl113090
- Frandsen, B. N., Wennberg, P. O., & Kjaergaard, H. G. (2016). Identification of OSSO as a near-UV absorber in the Venusian atmosphere. Geophysical Research Letters, 43(21). https://doi.org/10.1002/2016gl070916
- Frandsen, B. N., et al. (2020). Spectroscopy of OSSO and Other Sulfur Compounds Thought to be Present in the Venus Atmosphere. The Journal of Physical Chemistry A, 124(35), 7047-7059. https://doi.org/10.1021/acs.jpca.0c04388
- Garvin, J. B., et al. (2022). Revealing the Mysteries of Venus: The DAVINCI Mission. The Planetary Science Journal, 3(5), 117. https://doi.org/10.3847/psj/ac63c2 (arXiv:2206.07211)
- Gordon, I. E., et al. (2022). The HITRAN2020 molecular spectroscopic database. Journal of Quantitative Spectroscopy and Radiative Transfer, 277, 107949. https://doi.org/10.1016/j.jqsrt.2021.107949
- Greaves, J. S., et al. (2020). Phosphine gas in the cloud decks of Venus. Nature Astronomy, 5(7), 655-664. https://doi.org/10.1038/s41550-020-1174-4 (arXiv:2009.06593)
- Greaves, J. S., et al. (2021). Reply to: No evidence of phosphine in the atmosphere of Venus from independent analyses. Nature Astronomy, 5(7), 636-639. https://doi.org/10.1038/s41550-021-01424-x (arXiv:2104.09285; earlier version arXiv:2011.08176)
- Greaves, J. S., et al. (2022). Low levels of sulphur dioxide contamination of Venusian phosphine spectra. Monthly Notices of the Royal Astronomical Society, 514(2), 2994-3001. https://doi.org/10.1093/mnras/stac1438 (arXiv:2108.08393)
- Greaves, J. S., et al. (2023). Comment on “Phosphine in the Venusian Atmosphere: A Strict Upper Limit From SOFIA GREAT Observations” by Cordiner et al. Geophysical Research Letters, 50(23), e2023GL103539. https://doi.org/10.1029/2023gl103539 (arXiv:2211.09852)
- Hallsworth, J. E., et al. (2021). Water activity in Venus’s uninhabitable clouds and other planetary atmospheres. Nature Astronomy, 5(7), 665-675. https://doi.org/10.1038/s41550-021-01391-3
- Jiang, C. Z., et al. (2024). Iron-sulfur chemistry can explain the ultraviolet absorber in the clouds of Venus. Science Advances, 10(1), eadg8826. https://doi.org/10.1126/sciadv.adg8826
- Jordan, S., Shorttle, O., & Rimmer, P. B. (2022). Proposed energy-metabolisms cannot explain the atmospheric chemistry of Venus. Nature Communications, 13(1), 3274. https://doi.org/10.1038/s41467-022-30804-8 (arXiv:2206.06414)
- Kawaguchi, Y., et al. (2020). DNA Damage and Survival Time Course of Deinococcal Cell Pellets During 3 Years of Exposure to Outer Space. Frontiers in Microbiology, 11, 2050. https://doi.org/10.3389/fmicb.2020.02050
- Kurucz, R. L. (2005). New atlases for solar flux, irradiance, central intensity, and limb intensity. Memorie della Societa Astronomica Italiana Supplementi, 8, 189. Not checked against a DOI.
- Lefèvre, M., et al. (2026). The Impact of the Sulfur Allotropes and Sulfur Hydrides on the Venus Cloud Chemistry. Journal of Geophysical Research: Planets, 131(5), e2025JE009523. https://doi.org/10.1029/2025je009523 (arXiv:2610.36979)
- Limaye, S. S., et al. (2018). Venus' Spectral Signatures and the Potential for Life in the Clouds. Astrobiology, 18(9), 1181-1198. https://doi.org/10.1089/ast.2017.1783
- Lincowski, A. P., et al. (2021). Claimed Detection of PH3 in the Clouds of Venus Is Consistent with Mesospheric SO2. The Astrophysical Journal Letters, 908(2), L44. https://doi.org/10.3847/2041-8213/abde47 (arXiv:2101.09837)
- Lindsay, B. G., et al. (1996). Absolute partial cross sections for electron impact ionization of SO2 from threshold to 1000 eV. Journal of Geophysical Research: Planets, 101(E9), 21151-21156. https://doi.org/10.1029/96je02264
- Lingam, M., & Loeb, A. (2020). On the biomass required to produce phosphine detected in the cloud decks of Venus. arXiv:2009.07835.
- Lund Myhre, C. E., et al. (2003). Spectroscopic Study of Aqueous H2SO4 at Different Temperatures and Compositions: Variations in Dissociation and Optical Properties. The Journal of Physical Chemistry A, 107(12), 1979-1991. https://doi.org/10.1021/jp026576n
- Manna, A., Pal, S., & Hazra, M. (2020). Detection of simplest amino acid glycine in the atmosphere of Venus. arXiv:2010.06211. Not peer reviewed.
- Marcq, E., et al. (2011). An investigation of the SO2 content of the venusian mesosphere using SPICAV-UV in nadir mode. Icarus, 211(1), 58-69. https://doi.org/10.1016/j.icarus.2010.08.021
- Marcq, E., et al. (2013). Variations of sulphur dioxide at the cloud top of Venus’s dynamic atmosphere. Nature Geoscience, 6(1), 25-28. https://doi.org/10.1038/ngeo1650
- Marcq, E., et al. (2018). Composition and Chemistry of the Neutral Atmosphere of Venus. Space Science Reviews, 214(1), 10. https://doi.org/10.1007/s11214-017-0438-5
- Marcq, E., et al. (2020). Climatology of SO2 and UV absorber at Venus' cloud top from SPICAV-UV nadir dataset. Icarus, 335, 113368. https://doi.org/10.1016/j.icarus.2019.07.002
- Marcq, E., et al. (2021). Evidence for SO2 latitudinal variations below the clouds of Venus. Astronomy & Astrophysics, 648, L8. https://doi.org/10.1051/0004-6361/202140837
- Marcq, E., et al. (2023). Minor species in Venus’ night side troposphere as observed by VIRTIS-H/Venus Express. Icarus, 405, 115714. https://doi.org/10.1016/j.icarus.2023.115714
- Märk, T. D., & Egger, F. (1977). Ionization of phosphine and deuterated phosphine by electron impact from threshold up to 180 eV. The Journal of Chemical Physics, 67(6), 2629-2635. https://doi.org/10.1063/1.435174
- Meadows, V., Graham, H., Abrahamsson, V., et al. (2022). Community report from the Biosignatures Standards of Evidence Workshop. arXiv:2210.14293.
- Mogul, R., et al. (2021a). Venus' Mass Spectra Show Signs of Disequilibria in the Middle Clouds. Geophysical Research Letters, 48(7), e2020GL091327. https://doi.org/10.1029/2020gl091327
- Mogul, R., et al. (2021b). Potential for Phototrophy in Venus' Clouds. Astrobiology, 21(10), 1237-1249. https://doi.org/10.1089/ast.2021.0032
- Mogul, R., et al. (2023). Deriving new mixing ratios for Venus atmospheric gases using data from the Pioneer Venus Large Probe Neutral Mass Spectrometer. MethodsX, 11, 102305. https://doi.org/10.1016/j.mex.2023.102305
- Mogul, R., et al. (2025a). Re-Analysis of Pioneer Venus Data: Water, Iron Sulfate, and Sulfuric Acid are Major Components in Venus' Aerosols. Journal of Geophysical Research: Planets, 130(9), e2024JE008582. https://doi.org/10.1029/2024je008582
- Muenow, D. W., Uy, O. M., & Margrave, J. L. (1970). Mass spectrometric studies of the vaporization of phosphorus oxides. Journal of Inorganic and Nuclear Chemistry, 32(11), 3459-3467. https://doi.org/10.1016/0022-1902(70)80154-3
- Niedziela, R. F., et al. (1999). A Temperature- and Composition-Dependent Study of H2SO4 Aerosol Optical Constants Using Fourier Transform and Tunable Diode Laser Infrared Spectroscopy. The Journal of Physical Chemistry A, 103(40), 8030-8040. https://doi.org/10.1021/jp991323o
- Orient, O. J., & Srivastava, S. K. (1984). Mass spectrometric determination of partial and total electron impact ionization cross sections of SO2 from threshold up to 200 eV. The Journal of Chemical Physics, 80(1), 140-143. https://doi.org/10.1063/1.446414
- Palmer, K. F., & Williams, D. (1975). Optical Constants of Sulfuric Acid; Application to the Clouds of Venus? Applied Optics, 14(1), 208. https://doi.org/10.1364/ao.14.000208
- Pasek, M. A., Sampson, J. M., & Atlas, Z. (2014). Redox chemistry in the phosphorus biogeochemical cycle. Proceedings of the National Academy of Sciences, 111(43), 15468-15473. https://doi.org/10.1073/pnas.1408134111
- Perley, R. A., & Butler, B. J. (2017). An Accurate Flux Density Scale from 50 MHz to 50 GHz. The Astrophysical Journal Supplement Series, 230(1), 7. https://doi.org/10.3847/1538-4365/aa6df9
- Perrin, M. Y., & Hartmann, J. M. (1989). Temperature-dependent measurements and modeling of absorption by CO2-N2 mixtures in the far line-wings of the 4.3μm CO2 band. Journal of Quantitative Spectroscopy and Radiative Transfer, 42(4), 311-317. https://doi.org/10.1016/0022-4073(89)90077-0
- Petkowski, J. J., et al. (2024a). Astrobiological Potential of Venus Atmosphere Chemical Anomalies and Other Unexplained Cloud Properties. Astrobiology, 24(4), 343-370. https://doi.org/10.1089/ast.2022.0060 (arXiv:2401.04708)
- Petkowski, J. J., et al. (2024b). General instability of dipeptides in concentrated sulfuric acid as relevant for the Venus cloud habitability. Scientific Reports, 14(1), 17083. https://doi.org/10.1038/s41598-024-67342-w
- Pickett, H. M., et al. (1998). Submillimeter, millimeter, and microwave spectral line catalog. Journal of Quantitative Spectroscopy and Radiative Transfer, 60(5), 883-890. https://doi.org/10.1016/s0022-4073(98)00091-0
- Poehlein, A., et al. (2013). Life based on phosphite: a genome-guided analysis of Desulfotignum phosphitoxidans. BMC Genomics, 14(1), 753. https://doi.org/10.1186/1471-2164-14-753
- Rimmer, P. B., et al. (2021). Hydroxide Salts in the Clouds of Venus: Their Effect on the Sulfur Cycle and Cloud Droplet pH. The Planetary Science Journal, 2(4), 133. https://doi.org/10.3847/psj/ac0156
- Sandor, B. J., et al. (2010). Sulfur chemistry in the Venus mesosphere from SO2 and SO microwave spectra. Icarus, 208(1), 49-60. https://doi.org/10.1016/j.icarus.2010.02.013
- Schleper, C., et al. (1995). Picrophilus gen. nov., fam. nov.: a novel aerobic, heterotrophic, thermoacidophilic genus and family comprising archaea capable of growth around pH 0. Journal of Bacteriology, 177(24), 7050-7059. https://doi.org/10.1128/jb.177.24.7050-7059.1995
- Scott, D. R., et al. (2000). Expression of the Helicobacter pylori ureI Gene Is Required for Acidic pH Activation of Cytoplasmic Urease. Infection and Immunity, 68(2), 470-477. https://doi.org/10.1128/iai.68.2.470-477.2000
- Seager, S., et al. (2021a). The Venusian Lower Atmosphere Haze as a Depot for Desiccated Microbial Life: A Proposed Life Cycle for Persistence of the Venusian Aerial Biosphere. Astrobiology, 21(10), 1206-1223. https://doi.org/10.1089/ast.2020.2244 (arXiv:2009.06474)
- Seager, S., et al. (2021b). Venus Life Finder mission study. arXiv:2112.05153.
- Seager, S., et al. (2023). Stability of nucleic acid bases in concentrated sulfuric acid: Implications for the habitability of Venus’ clouds. Proceedings of the National Academy of Sciences, 120(25), e2220007120. https://doi.org/10.1073/pnas.2220007120
- Seager, M. D., et al. (2024). Stability of 20 Biogenic Amino Acids in Concentrated Sulfuric Acid: Implications for the Habitability of Venus' Clouds. Astrobiology, 24(4), 386-396. https://doi.org/10.1089/ast.2023.0082 (arXiv:2401.01441)
- Sim, M. S., Bosak, T., & Ono, S. (2011). Large Sulfur Isotope Fractionation Does Not Require Disproportionation. Science, 333(6038), 74-77. https://doi.org/10.1126/science.1205103
- Smeulders, M. J., et al. (2011). Evolution of a new enzyme for carbon disulphide conversion by an acidothermophilic archaeon. Nature, 478(7369), 412-416. https://doi.org/10.1038/nature10464
- Smoes, S., & Drowart, J. (1973). Atomization energies of phosphorus oxides. Faraday Symposia of the Chemical Society, 8, 139. https://doi.org/10.1039/fs9730800139
- Snellen, I. A. G., et al. (2020). Re-analysis of the 267 GHz ALMA observations of Venus. Astronomy & Astrophysics, 644, L2. https://doi.org/10.1051/0004-6361/202039717 (arXiv:2010.09761)
- Sousa-Silva, C., et al. (2020). Phosphine as a Biosignature Gas in Exoplanet Atmospheres. Astrobiology, 20(2), 235-268. https://doi.org/10.1089/ast.2018.1954 (arXiv:1910.05224)
- Spacek, J. (2021). Organic carbon cycle in the atmosphere of Venus. arXiv:2108.02286.
- Spacek, J., et al. (2024). Production and Reactions of Organic Molecules in Clouds of Venus. ACS Earth and Space Chemistry, 8(1), 89-98. https://doi.org/10.1021/acsearthspacechem.3c00261
- Spacek, J., et al. (2026). A Model of UV-Blue Absorbance in Bulk Liquid of Venusian Cloud Aerosols Is Consistent with Efficient Organic Absorbers at High Concentrations. Astrobiology, 26(9), 727-739. https://doi.org/10.1177/15311074261477502 (arXiv:2505.00880)
- Stevenson, A., et al. (2017). Aspergillus penicillioides differentiation and cell division at 0.585 water activity. Environmental Microbiology, 19(2), 687-697. https://doi.org/10.1111/1462-2920.13597
- Tang, W., et al. (2026). JCMT-Venus: daily monitoring of HDO and SO2 absorption in Venus' mesosphere. arXiv:2611.18271.
- Tellmann, S., et al. (2009). Structure of the Venus neutral atmosphere as observed by the Radio Science experiment VeRa on Venus Express. Journal of Geophysical Research: Planets, 114(E9), 2008JE003204. https://doi.org/10.1029/2008je003204
- The CASA Team (2022). CASA, the Common Astronomy Software Applications for Radio Astronomy. Publications of the Astronomical Society of the Pacific, 134(1041), 114501. https://doi.org/10.1088/1538-3873/ac9642
- Tisdale, R. T., et al. (1998). Infrared optical constants of low-temperature H2SO4 solutions representative of stratospheric sulfate aerosols. Journal of Geophysical Research: Atmospheres, 103(D19), 25353-25370. https://doi.org/10.1029/98jd02457
- Trauger, J. T., & Lunine, J. I. (1983). Spectroscopy of molecular oxygen in the Atmospheres of Venus and Mars. Icarus, 55(2), 272-281. https://doi.org/10.1016/0019-1035(83)90082-9
- Truong, N., & Lunine, J. I. (2021). Volcanically extruded phosphides as an abiotic source of Venusian phosphine. Proceedings of the National Academy of Sciences, 118(29), e2021689118. https://doi.org/10.1073/pnas.2021689118
- Villanueva, G. L., et al. (2021). No evidence of phosphine in the atmosphere of Venus from independent analyses. Nature Astronomy, 5(7), 631-635. https://doi.org/10.1038/s41550-021-01422-z (arXiv:2010.14305)
- Wilquet, V., et al. (2009). Preliminary characterization of the upper haze by SPICAV/SOIR solar occultation in UV to mid-IR onboard Venus Express. Journal of Geophysical Research: Planets, 114(E9), 2008JE003186. https://doi.org/10.1029/2008je003186
- Wilquet, V., et al. (2012). Optical extinction due to aerosols in the upper haze of Venus: Four years of SOIR/VEX observations from 2006 to 2010. Icarus, 217(2), 875-881. https://doi.org/10.1016/j.icarus.2011.11.002
- Wu, Z., et al. (2018). The near-UV absorber OSSO and its isomers. Chemical Communications, 54(36), 4517-4520. https://doi.org/10.1039/c8cc00999f
- Zorzano, M. P., et al. (2023). The COSPAR planetary protection requirements for space missions to Venus. Life Sciences in Space Research, 37, 18-24. https://doi.org/10.1016/j.lssr.2023.02.001

### Conference abstracts, theses and reports

- [EPSC 2026 abstract.] JCMT-Venus: long-term monitoring of chemical variability in Venus' upper mesosphere. EPSC Abstracts, EPSC2026-1119. https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-1119.html (authors not checked)
- [EPSC 2009 abstract on VIRTIS night-side spectra.] EPSC Abstracts, EPSC2009-249. https://meetingorganizer.copernicus.org/EPSC2009/EPSC2009-249.pdf (authors and title not checked)
- [EPSC 2017 abstract on the cis and trans forms of OSSO.] EPSC Abstracts, EPSC2017-17. https://meetingorganizer.copernicus.org/EPSC2017/EPSC2017-17.pdf (authors and title not checked)
- [EPSC-DPS 2019 abstract on reprocessed SPICAV-UV products.] EPSC Abstracts, EPSC-DPS2019-253-1. https://meetingorganizer.copernicus.org/EPSC-DPS2019/EPSC-DPS2019-253-1.pdf (authors and title not checked)
- [EPSC 2026 abstract.] Cloud top sulphur dioxide measurements from the morning to the evening terminator on Venus. EPSC Abstracts, EPSC2026-549. https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-549.html (authors not checked)
- [EPSC 2026 abstract.] Towards probabilistic modelling of Venus Express/SOIR's acousto-optic tunable filter. EPSC Abstracts, EPSC2026-1019. https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-1019.html (authors not checked)
- Krasnopolsky, V. A. (2013). [Hydrogen sulfide in the lower atmosphere of Venus.] EPSC Abstracts, EPSC2013-226. https://meetingorganizer.copernicus.org/EPSC2013/EPSC2013-226.pdf (title not checked)
- Mogul, R., et al. (2025b). Iron sulfate, sulfuric acid, and water are major components in Venus' aerosols. EPSC-DPS Joint Meeting 2025, EPSC-DPS2025-1089. https://doi.org/10.5194/epsc-dps2025-1089
- Oschlisniok, J. [Doctoral thesis on Venus Express VeRa radio occultations and sulfuric acid vapour.] University of Cologne. https://kups.ub.uni-koeln.de/20750/1/Dissertation_Oschlisniok.pdf (title and year not checked)
- [SPICAV/SOIR compendium.] HAL insu-01297495. https://hal-insu.archives-ouvertes.fr/insu-01297495v1 (authors and title not checked)

### Data archives, databases and software

- ALMA Science Archive: data portal and TAP service. https://almascience.eso.org/tap/sync ; README for member.uid___A001_X13b3_X1f: https://almascience.eso.org/dataPortal/member.uid___A001_X13b3_X1f.README.txt
- Canadian Astronomy Data Centre (CADC), JCMT archive TAP service. https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync
- E-AIM: Extended Aerosol Inorganics Model, H2SO4-HCl data page. https://www.aim.env.uea.ac.uk/aim/accent/h-so4-cl.htm
- Egan, J. V., James, A. D., & Plane, J. M. C. (2025). Ferric chloride spectra dataset (CC BY 4.0), data for Egan et al. (2025a). https://doi.org/10.5281/zenodo.15364165
- ESA Planetary Science Archive, Venus Express (SPICAV, SPICAV-SOIR and other instruments). https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/
- ESA. VIRTIS instrument description. https://sci.esa.int/documents/34571/36233/1567256521119-VIRTISweb.pdf ; VIRTIS night-side spectra of Venus' deep atmosphere. https://sci.esa.int/web/venus-express/-/40000-virtis-nightside-spectra-of-venus-deep-atmosphere ; summary of Tellmann et al. (2009). https://sci.esa.int/web/venus-express/-/47293-tellmann-s-et-al
- ESO Science Archive: ESPRESSO Phase 3 spectra of Venus, 2018-09-02 and 03.
- Hunter, J. D. (2007). Matplotlib: a 2D graphics environment. Computing in Science and Engineering, 9(3), 90-95. https://doi.org/10.1109/MCSE.2007.55
- HITRAN aerosol refractive index archive (HITRAN2012). https://lweb.cfa.harvard.edu/hitran/HITRAN2012/Aerosols/ascii/
- Jiang, C. Z., et al. (2024). Ferric sulfate spectra dataset, Harvard Dataverse, data for Jiang et al. (2024). https://doi.org/10.7910/DVN/LQX7FT
- Iris: scientific visualization skills (J. L. Steenwyk, MIT License). https://github.com/JLSteenwyk/iris
- JAXA DARTS: Akatsuki mission archive. https://darts.isas.jaxa.jp/missions/akatsuki/index_en.html ; UVI data: https://data.darts.isas.jaxa.jp/pub/pds3/vco-v-uvi-3-cdr-v1.0/ ; radio occultation data: https://data.darts.isas.jaxa.jp/pub/pds3/vco-v-rs-5-occ-v1.0/
- LASP LISIRD solar irradiance data. https://lasp.colorado.edu/lisird/
- MPI-Mainz UV/VIS Spectral Atlas of Gaseous Molecules. https://www.uv-vis-spectral-atlas-mainz.org/
- NASA Infrared Telescope Facility, iSHELL spectra of Venus, 2019-01-03.
- NRAO Science Data Archive: VLA projects 21A-260 and TPLA0001. https://data.nrao.edu/portal/
- PDS Atmospheres Node: Pioneer Venus Large Probe Neutral Mass Spectrometer. https://atmos.nmsu.edu/data_and_services/atmospheres_data/PIONEER_Venus/lnms.html ; PDS4 gas samples bundle: https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/data/ ; bundle user guide: https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/document/
- PDS Geosciences Node: MESSENGER MASCS. https://pds-geosciences.wustl.edu/missions/messenger/mascs.htm
- Rice University atomic and molecular data page (electron-impact cross sections). https://www.ruf.rice.edu/~atmol/electron_data.html
- Scilit record of an electron-impact study of PH3 and PD3. https://scilit.net/publications/9e926cc9da63843a97f2ea75682dd812
- WebQC, P4O6 compound page (predicted spectrum). https://www.webqc.org/compound-P4O6-P4O6.html
- YMDB, predicted mass spectrum. https://www.ymdb.ca/spectra/c_ms/2599
- Zenodo record 25159245: third-party blind reanalysis of the ALMA data, 13 December 2026, not peer reviewed and not read for this work. https://zenodo.org/records/25159245
- Steenwyk, J. L., & Rokas, A. (2021). ggpubfigs: colorblind-friendly color palettes and ggplot2 graphic system extensions for publication-quality scientific figures. Microbiology Resource Announcements, 10(44), e00871-21. https://doi.org/10.1128/MRA.00871-21
- This work: code, registered rules and notes. https://github.com/ThatMrE/venus-upper-atmo

### News, mission pages, legislation and other web sources

- Azmth. DAVINCI mission tracker. https://azmth.space/venus/missions/davinci
- Cal Poly Pomona (2025, September). Venus' cloud aerosols contain reservoirs of water and iron. https://www.cpp.edu/news/content/2025/09/venus-cloud-aerosols-contain-reservoirs-of-water-and-iron/
- CNES. EnVision. https://cnes.fr/en/projects/envision
- EarthSky. Venus' clouds could soon be brought to Earth. https://earthsky.org/space/venus-clouds-sample-return-mission-china-astrobiology/
- European Space Agency. EnVision factsheet. https://www.esa.int/Science_Exploration/Space_Science/Envision/Envision_factsheet
- MIT News (2026, August 31). Study: peptides can form well-defined structures in harsh Venus conditions. https://news.mit.edu/2026/study-peptides-can-form-well-defined-structures-harsh-venus-conditions-0831
- Public Law 119-74 (United States). https://www.govinfo.gov/content/pkg/PLAW-119publ74/html/PLAW-119publ74.htm
- RocketLaunch.Live. Venus Life Finder launch listing. https://www.rocketlaunch.live/launch/nzsa-venus-mission
- Royal Astronomical Society (2025). Life on Venus? UK probe could reveal the answer. https://ras.ac.uk/news-and-press/research-highlights/life-venus-uk-probe-could-reveal-answer
- Space.com. Russia aims to reclaim Soviet space glory with 2036 launch of ambitious Venus mission (Venera-D). https://www.space.com/astronomy/venus/russia-aims-to-reclaim-soviet-space-glory-with-2036-launch-of-ambitious-venus-mission
- SpacePolicyOnline. Senate appropriations CJS subcommittee proposes $24.9 billion for NASA in FY2027. https://spacepolicyonline.com/news/senate-appropriations-cjs-subcommittee-proposes-24-9-billion-for-nasa-in-fy2027/
- Wikipedia. Venus Life Finder. https://en.wikipedia.org/wiki/Venus_Life_Finder
- Wikipedia. Venus Orbiter Mission. https://en.wikipedia.org/wiki/Venus_Orbiter_Mission


---

# Appendices

These appendices hold the full analysis. Appendix A describes the data. Appendix B gives each test in detail, with its figures, limits and scripts. Appendix C reviews the published claims and lists the gaps and next experiments.

## Appendix A. The data: almost nothing reaches inside the clouds

The probe data itself defines the altitude range of interest. The Pioneer Venus Large Probe atmospheric-structure values sit in the archived mass-spectrometer table ([PDS4 LNMS bundle](https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/data/)). They give:

- 0.22 bar and 269 K at 59.9 km
- 0.47 bar and 295 K at 55.4 km
- 0.84 bar and 336 K at 51.3 km
- 1.23 bar and 361 K at 48.4 km

Pressure and temperature are therefore Earth-like. The question is what open data say about the chemistry there. The honest answer: very little, directly.

**No open remote-sensing dataset measures trace-gas composition inside 48 to 60 km.** Exactly one true hyperspectral imager has a Venus archive: VIRTIS-M on Venus Express (0.25 to 5.2 micron) ([ESA VIRTIS description](https://sci.esa.int/documents/34571/36233/1567256521119-VIRTISweb.pdf)). Its nightside windows at 1.74 and 2.3 micron see thermal emission from below the clouds. So its gas information refers to roughly 30 to 40 km. The cloud layer appears only as an opacity screen ([ESA VIRTIS note](https://sci.esa.int/web/venus-express/-/40000-virtis-nightside-spectra-of-venus-deep-atmosphere), [EPSC 2009 abstract](https://meetingorganizer.copernicus.org/EPSC2009/EPSC2009-249.pdf)). The other instruments miss the layer too:

- Akatsuki's IR2 camera senses 35 to 50 km emission ([JAXA DARTS](https://darts.isas.jaxa.jp/missions/akatsuki/index_en.html)).
- Solar occultation with SOIR probes 65 to 150 km ([SPICAV/SOIR compendium](https://hal-insu.archives-ouvertes.fr/insu-01297495v1)).
- The SOFIA far-infrared phosphine limit applies to 75 to 110 km ([Cordiner et al. 2022](https://web3.arxiv.org/pdf/2210.13519)).
- The claimants place the millimetre-wave line at 267 GHz "above about 55 km", and the critics place it "above 75 km" ([Greaves et al. 2021](https://arxiv.org/pdf/2104.09285), [Villanueva et al. 2021](https://arxiv.org/pdf/2010.14305)).

Remote data therefore bracket the temperate layer from above and below. Any cloud-level abundance derived from them is an extrapolation.

| Dataset | Type | What it actually senses | Access on 2026-12-15 |
|---|---|---|---|
| Pioneer Venus LNMS | In-situ mass spectrometer, 232 channels, 1 to 208 amu | 64 to 0 km, compromised from about 50 to 26 km | Open, PDS4 CSV (first-hand download) |
| VeGa balloons | In-situ meteorology at about 50 km | Pressure, temperature, backscatter, no composition | Open, PDS3 |
| Venus Express VIRTIS, SOIR, SPICAV | Hyperspectral imager, occultation and point spectrometers | Cloud tops and above, plus sub-cloud windows | Open again 15 Dec 2026, PSA FTP (46 SPICAV UV files and 72 SOIR occultations processed) |
| Venus Express VeRa radio occultation | Two-frequency (S 2.3 GHz, X 8.4 GHz) open-loop radio links through the limb | Temperature and microwave absorption from about 40 to 90 km | Open, PSA FTP (5 open-loop and 241 closed-loop passes processed) |
| Akatsuki UVI, IR2, LIR, radio science | Filter imagers and X-band radio occultation | Cloud top (283, 365 nm), 35 to 50 km (IR2), temperature and absorption about 40 to 90 km (radio) | Open, DARTS (14 UVI 283/365 nm image pairs and 99 radio occultation profiles processed) |
| MESSENGER MASCS VIRS | UV to near-IR point spectrometer, 2007 flyby | Cloud-top reflectance, 214 to 1053 nm | Open, PDS Geosciences (960 spectra processed) |
| ALMA | Millimetre interferometer | Mesosphere. Cloud-level sensitivity disputed | Open (2019 phosphine cube, raw visibilities and compact-array cubes processed) |
| JCMT | Sub-mm heterodyne | Mesosphere | Open (692 reduced spectra, 2017 to 2025, processed) |
| SOFIA | Far-IR heterodyne | Mesosphere | Open, metadata queried only |

### What was obtained first-hand

I downloaded and analysed these datasets directly:

- the Pioneer Venus mass-spectrometer count table
- 692 JCMT phosphine spectra from 2017 to 2025
- ALMA's 2019 phosphine cubes and raw visibilities
- ALMA's 2019 compact-array cubes
- MESSENGER's 2007 flyby spectra
- 46 Venus Express SPICAV ultraviolet files
- 72 SOIR solar occultations
- Venus Express radio-occultation recordings (5 open-loop and 241 closed-loop passes)
- 14 Akatsuki 283/365 nm image pairs
- 99 Akatsuki radio occultation profiles
- IRTF iSHELL frames of Venus and a standard star from 2019-01-03
- Venus Express VIRTIS-H night-side cubes: 23 from January to June 2011 and 1,093 from 2006 to 2007 (219,057 spectra used)

I obtained no SOFIA data (archive metadata only) and no VIRTIS-M spectra. NRAO delivered one VLA epoch (2021-09-10) as raw data; it failed the registered calibration check (Appendix B.11).

Archive access changed during this work. At first the ESA Planetary Science Archive returned HTTP 401, with a notice that access "is now restricted to authenticated users". By 15 December 2026 the Venus Express VIRTIS, SPICAV, VMC and radio-science directories were open again without login ([PSA file tree](https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/)). I used no credentials. The newest Akatsuki releases carry data only to March and April 2024 ([DARTS](https://darts.isas.jaxa.jp/missions/akatsuki/index_en.html)), so that archive appears to be closing.

For the phosphine dispute the raw data are public: ALMA project 2018.A.00023.S, JCMT projects S16BP007, M22AL006 and R25AP008, and SOFIA GREAT plan 75_0059. But reduction scripts exist only as journal supplements. The main protagonists keep no maintained repository ([ALMA TAP](https://almascience.eso.org/tap/sync), [CADC TAP](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync), [Greaves et al. 2020](https://arxiv.org/pdf/2009.06593)). A third-party "blind reanalysis" of the ALMA data appeared on Zenodo on 13 December 2026. It is not peer reviewed, and I did not read it for this report ([Zenodo 25159245](https://zenodo.org/records/25159245)).

## Appendix B. First-hand tests

Everything in this section is original analysis for this report. Nobody else reviewed any of it, and each subsection ends with its limits.
### B.1. Pioneer Venus mass spectrometer: phosphine or hydrogen sulfide?

**The record.** The whole in-situ mass-spectrometric record of the temperate cloud layer is a handful of 64-second scans. They come from one probe, at one place, on one day in 1978. Between 60 and 48 km the table holds ten scans. One is blank and two ran at reduced electron energy. That leaves seven normal scans, and only four of them came before the inlet clogged. The table exists in machine-readable form only since 2025: optical character recognition of 29 pages of scanned printout produced it ([PDS Atmospheres LNMS page](https://atmos.nmsu.edu/data_and_services/atmospheres_data/PIONEER_Venus/lnms.html)).

**Raw counts.** The raw counts give four plain results.

- **The inlet blockage is unambiguous.** The CO2 channel (43.991 amu) rises with pressure to 1,769,472 counts at 51.3 km. It then falls to 442,368 at 50.3 km, 65,536 at 48.4 km and 264 at 45.2 km while ambient pressure doubles. That is a collapse by a factor of about 6,700, before recovery at 25.9 km. The internal xenon calibrant channel stays within roughly 7,000 to 16,000 counts throughout. So this is an inlet effect, not a detector failure.
- **Water and SO2 climb while CO2 is near zero.** They reach their maxima (8,192 counts at 36.8 km and about 1,088 counts near 32 to 34 km). This is consistent with gases evolving from trapped cloud material.
- **The phosphine datum is tiny.** The in-cloud phosphine claim rests on **19 counts at 33.992 amu at 51.3 km** (neighbouring channels 15 and 21), against 1.77 million at CO2. The same channel reads 0 to 7 counts in the scans above and immediately below.
- **One cross-check matches.** The CSV value for CO2 at 51.3 km matches the count quoted in the 2021 reanalysis paper ([gas_samples.csv](https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/data/gas_samples.csv), [Mogul et al. 2021a](https://pmc.ncbi.nlm.nih.gov/articles/PMC8244101)). At this stage I did not compare the OCR table against the scanned original. That matters for anyone who works with single-digit counts.

These raw numbers cannot separate phosphine from hydrogen sulfide. The two differ by 0.00966 amu, which needs a resolving power of roughly 3,400 to 3,500. The instrument's fitted resolving power was 471 at 16 amu. The published assignment is a fitted composite of about 82% PH3 and 18% H2S, and its authors call it suggestive, not confirmed ([Mogul et al. 2021a](https://pmc.ncbi.nlm.nih.gov/articles/PMC8244101)).

**Deconvolution.** Reading one channel is a weak test. So I fitted the 14 mass channels between 30.973 and 37.968 amu jointly for every full-energy scan. Scripts, result tables and the figure are in `lnms_deconvolution/`.

**Method.** First I measured the instrument's peak width and mass-scale drift, scan by scan. The source was its multi-channel calibration clusters: methane fragment CH3+ at 15 amu, argon at 40 and xenon at 136. Gaussian fits give a resolving power of about 870 at 15 amu, 630 at 40 and 530 at 136. The mass-scale offset at mass 40 averages +117 parts per million, with a scan-to-scan scatter of 88. (The 870 figure is higher than the 471 at 16 amu from the 2021 reanalysis. The two came from different methods, and I did not resolve the difference.) The model then predicts the counts in each channel from eight components:

- phosphine and hydrogen sulfide, each with its sulfur isotopologues and its fragment ions at masses 31 to 33 (in the proportions of the NIST 70 eV reference spectra, free to vary by about 25%)
- other sulfur ions
- molecular oxygen
- hydrogen chloride
- argon-36 and argon-38
- two free nuisance peaks near 31.006 and 35.005 amu

Peak width and mass offset are free within the calibration priors. I sampled the posteriors by Markov chain Monte Carlo with flat, non-negative priors on every amplitude, so upper limits carry no bias toward zero.

![Figure B1. LNMS deconvolution: data against single-gas fits at 51.3 km, the posterior phosphine share, and fitted counts against altitude](lnms_deconvolution.png)

**Result at 51.3 km, the scan behind the claim.** The data need a parent ion at mass 34: without both gases the best fit gets worse by 57 log-units. The fit does not determine which ion it is.

| Quantity (51.3 km scan) | Value |
|---|---|
| Phosphine parent counts | median 6.9, 68% interval 1.8 to 15.9, 95% upper limit 22 |
| Hydrogen sulfide parent counts | median 18.5, 68% interval 11.6 to 23.7 |
| Phosphine share of the mass-34 parent | median 0.27, 95% interval 0.01 to 0.85 |
| Probability that phosphine exceeds hydrogen sulfide | 0.22 |
| Best fit with hydrogen sulfide only | as good as the two-gas fit (the two-gas optimum sets phosphine to zero) |
| Best fit with phosphine only | worse by 5.8 log-units |

The phosphine-only model predicts too little at the 33.966 channel (6 counts predicted, 15 measured) and too much at 34.005 (29 against 21). The hydrogen-sulfide-only model predicts 10 and 22. So the lean toward hydrogen sulfide is mild and rests on a few counts. The published composite of about 82% phosphine lies inside this fit's 95% interval, near its upper edge. This analysis does not refute it. It shows that the same counts do not require any phosphine.

**Sensitivity to assumptions.** The answer barely moves under four changes:

- a mass-scale prior widened to 250 ppm
- a mass-scale prior centred on zero offset
- fragment ratios loosened to a factor of about two
- hydrogen peroxide (34.005 amu) added as a ninth component

Across these, the median phosphine share stays between 0.27 and 0.37. The probability that phosphine dominates stays between 0.21 and 0.30.

**Other altitudes.** In every other in-cloud scan (64 to 48 km) the mass-34 channels hold six counts or fewer. There the fit returns only upper limits of roughly 2 to 8 counts for each gas. Below 22 km the inlet was open again. There the fit assigns the growing mass-34 signal overwhelmingly to hydrogen sulfide. It grows from about 70 parent counts at 21.6 km to about 1,900 at 0.9 km. This is consistent with the original investigators' reading of hydrogen sulfide in the deep atmosphere.

A phosphine-like component of 5% to 20% remains there. But the model fits several scans between 11 and 20 km poorly (chi-square of 70 to 240 on 14 channels). So that residual is as likely to be model error as a real gas, and it is not a detection.

**Limits of this analysis.**

- Fragment patterns come from laboratory reference spectra, not from this instrument's own calibration.
- The model assumes Gaussian peaks and terrestrial sulfur isotope ratios.
- The count table is an OCR product. I later checked it against the scanned printout for every in-cloud scan on six pages (see below).
- I did not convert counts to mixing ratios.
- The all-scan chains are short (a few hundred independent samples each). Only the 51.3 km scan ran to convergence.

Three channels span 0.039 amu and peaks are about 0.05 amu wide. So two ions 0.0095 amu apart are close to degenerate. That is why the conclusion is an interval, not a detection or an exclusion.

**Aerosol-pyrolysis test.** In 2025 the lead author of the phosphine reanalysis read the 51 to 48 km data again. The new reading: gases released from cloud aerosol, trapped and heated in the inlet, dominate those scans (Appendix C.2.2). I tested that reading (scripts 06 to 08 in the same folder). While the inlet was blocked (about 50 to 26 km), almost no outside gas entered. So what the instrument saw then came from trapped material, and that fixes each channel's "released gas" signature. I then fitted every channel over all full-energy scans from 64.2 to 32.3 km with these terms:

- a background
- an outside-gas term scaled by the CO2 count, which tracks the flow through the inlet
- released-gas terms scaled by the excess water and SO2

All terms are non-negative, with Poisson statistics. The oxygen ion from CO2 (O+) and the SO+ ion from SO2 served as controls, and the fit put each in its expected term.

![Figure B2. Aerosol-pyrolysis test: released gas against altitude, P+ and mass 34 against the outside-gas prediction, and the released water to SO2 ratio against aerosol compositions](lnms_aerosol_pyrolysis.png)

- **Aerosol release is real, and starts just below the phosphine scan.** Water per CO2 count jumps 4, 13 and 29 times at 50.3, 49.4 and 48.4 km, and SO2 follows. At 51.3 km water per CO2 count is only slightly higher than in the scans above it. It is 5.8 against 5.1 to 5.3 parts in 10,000. SO2 is not raised. So the 2025 reading fits 50.3 km and below. The 51.3 km scan came before any large release.
- **P+ ions come with the outside gas, not the aerosol.** The mass-31 channel (P+) holds a steady 6 to 14 counts per million CO2 counts at every in-cloud altitude. Below the clouds it holds 2 to 17. It reads zero in all six blocked-inlet scans from 45 to 32 km, while released water and SO2 peak. An outside-gas model fits it 68 log-units better than a released-gas model. At 51.3 km it is not raised (11 counts against 18 expected). So the P+ counts are not phosphorus from heated aerosol, as the 2025 reading suggested.

  Per CO2 count the raw channel looks alike in and below the clouds. The overlap check at the end of this section shows a real ion at the P+ position, both in and below the clouds. It is not the tail of a neighbouring ion. (The neighbour is most likely the organic fragment CH3O+ below the clouds, and mostly the oxygen-isotope ion 13C18O+ in them.) The ion follows the outside gas at every altitude.

  The 22 eV test later in this section finds that it is not the same ion throughout. Below the clouds it behaves as a fragment. In the clouds it keeps more of its yield.
- **The gas released in the clog carries mass 34 but no P+, so it is hydrogen sulfide, not phosphine.** From 45.2 to 32.3 km the 33.992 channel totals 35 counts while P+ totals zero. Phosphine would give about 11 P+ counts (8 if its fragment ratio were 25% lower). The chance of seeing none is 1e-5 (2e-4).
- **Neither term explains the 51.3 km mass-34 excess.** Scaled from the other in-cloud scans, the outside gas predicts 10 counts at 33.992, and 33 for the three mass-34 channels together. The scan shows 19 and 55 (chance 0.008 and 0.0002). The released-gas term adds under 1%, because no gas was released yet at that height. The data do not exclude one case. The first droplets to reach the inlet may have released a mass-34 gas at low temperature, with no water or SO2. If it happened, the clog data suggest that gas would be hydrogen sulfide.
- **The released water to SO2 ratio fits a wet aerosol, with a large caveat.** Over the clog the released water to SO2 ratio is about 13 by moles. With a factor of two in instrument sensitivity, it is 7 to 27. It drops to 5.5 to 9 if SO2 kept coming out through the two reduced-energy scans that follow. 

  Standard droplets of 75% to 98% acid predict 1.1 to 2.8. The 2025 composition (22% acid, 16% ferric sulfate, 62% water) predicts 11 to 16. Taken at face value, the aerosol was about 30% acid (17% to 49%). 

  But the SO3 channel at mass 80 reads zero. So the count would miss sulfur that left as acid or SO3 and stuck to the inlet walls. The aerosol would then look wetter than it was. The released O2 to SO2 ratio is 0.18, against 0.5 for full acid breakdown, which suggests that breakdown was indeed incomplete. So the ratio supports the 2025 composition only if most released sulfur reached the detector as SO2.

**Limits of the pyrolysis test.**

- The data are one probe, about 15 usable scans, and channels with single-digit counts.
- The archive stores counts in a compressed format. Counts below 64 are exact. Larger counts are rounded to the form m times a power of two, with m from 32 to 63. That is a step of about 2% to 3% (plus or minus 0.9% for CO2 at 51.3 km).
- Sensitivities are textbook ionization cross-sections, not this instrument's own.
- The released-gas signature comes from 383 to 490 K ambient, warmer than the 336 K at 51.3 km. So the test does not cover a release that happens only at lower temperature.

**What this means.** The aerosol-pyrolysis reading explains the scans below 51 km. It also shows that P+ does not come from heated aerosol. The overlap check below finds a real phosphorus ion at the P+ position at every altitude, and it follows the outside gas. Below the clouds it is a fragment. Inside them it is too strong for a phosphine fragment. The reading does not explain the 19-count mass-34 datum at 51.3 km. That scan comes before the release. Its excess over the flow-scaled level remained after this test, with phosphine and hydrogen sulfide still indistinguishable in it. The printout check below takes that last step.

**Printout check of the 51.3 km scan.** I compared the archived table, value by value, with the 29-page scanned printout of the original count listing (J. H. Hoffman, archived with the [PDS4 LNMS bundle](https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/document/)). Five results:

- **The transcription is exact.** About 576 values match the table: all eight channels on six pages for every in-cloud scan (60 to 45 km). The blank entries at 55.4 and 48.4 km on the low-mass pages are blank on the printout too.
- **The compression is as described above.** All 3,471 values of 64 or more have the form m times a power of two (m from 32 to 63). All 6,729 smaller values are whole numbers. Rounding cannot make a 19-count reading out of 10.
- **The excess holds for every flow tracer.** I scaled from CO2, its two isotopic partners, O+, mass 28, and each argon isotope. With every one, mass 34 at 51.3 km is above prediction (chance 0.003 to 0.00003 for 33.992).
- **Many weak channels are raised at 51.3 km.** At 1,769,472 CO2 counts, 51.3 km carries about twice the gas load of any other full-energy scan in or just below the clouds. Several weak channels are raised there, not only mass 34: 32.985 (5 times), 20.993 (4.6 times) and 18.034 (2.3 times). So are the off-peak positions near 9 to 11 amu, where no ion peak sits. They read 70 to 78 counts, against 16 or fewer in every other in-cloud scan.

**Background model over the whole descent.** A first version of this check took the off-peak rise at 9 to 11 amu (1.38 times a linear scaling) as a general instrument floor. It applied that floor to mass 34, which made the excess look like chance. That step was wrong. The instrument read two detector channels at the same time. One covered 1 to 16 amu and one covered 15 to 208 amu ([PDS4 bundle user guide](https://atmos.nmsu.edu/PDS/data/PDS4/pv_lnms_gas_samples/document/)). The 9 to 11 amu positions are on the low-mass detector. Mass 34 is on the other.

I built a separate model for each detector over every 70 eV scan of the descent (script 11). It gives four results:

- **The low-mass detector has a pressure-scattering tail.** Its off-peak counts are a fixed fraction of the nearby C+ peak at 12 amu. That fraction rises in a straight line with gas load. Above the clog it is 2.0e-4 plus 3.7e-10 per CO2 count. After the clog the slope is steeper (1.8e-3 near the surface). The 51.3 km value (8.5e-4) sits on the line. This is the tail of strong peaks, which spreads as gas pressure in the analyzer rises.
- **The high-mass detector shows no floor rise.** Summed over 113 empty high-mass channels, the 51.3 km scan has 39 counts. The scans above it have 14 to 34, and the scan before the inlet opened has 36.
- **The 51.3 km scan is not unusually noisy.** I predicted each weak channel (3 to 300 expected counts) of each scan, scaled by CO2. The prediction came from its two nearest scans before or after the clog. Across 1,421 such predictions in other scans, the spread of the residuals is 1.31 times pure counting noise. At 51.3 km it is 1.40, which is typical.
- **Mass 34 stays raised, at modest significance.** Against that calibrated spread, the three mass-34 channels together (55 observed, 29.7 expected) give a chance of 0.005. Against the actual distribution of three-channel sums in all other gas-rich scans, the chance is 0.03. The few sums that rank as high are real gas changes. Examples are hydrogen sulfide rising near the surface at 7 km, and the first scan after the clog cleared. That makes 0.03 a conservative figure.

**Which gas.** Two other channels support a real gas. The 32.985 amu channel holds both HS+ from hydrogen sulfide and PH2+ from phosphine, and it is raised (18 observed, 5.2 expected). So is 18.034, in the water region (66 against 33). The P+ channel separates the two candidates. If phosphine made the 25 extra mass-34 counts, it would add about 8 P+ counts. That gives 26.5 expected against 11 observed (chance 0.0006). Hydrogen sulfide adds none (chance 0.05, because P+ was already low in this scan).

**Release-term refit.** Next I fitted the 51.3 km scan directly (script 12). Each channel's expected count from the outside gas is its gas-attributable count in the scans above (64.2 to 55.4 km). The fit treats that count as a joint unknown and scales it by CO2. The weak channels share a gas-load factor that can vary by about 20%. On top of that sit release terms with laboratory fragment patterns and the instrument's fitted peak shape: hydrogen sulfide, phosphine, or both. Results:

| Model for the 51.3 km scan | Fit improvement over outside gas alone (2 dlnL) | Chance of that improvement by luck | Release parent counts |
|---|---|---|---|
| Hydrogen sulfide release | 8.8 | 0.0015 | 13.9 (95%: 6 to 22) |
| Phosphine release | 5.4 | 0.01 | 12.0 |
| Both | 8.8 (adding phosphine to hydrogen sulfide gains nothing) | 0.5 for the phosphine part | phosphine below 11 (95%) |
| Hydrogen sulfide tied to the water release at the clog ratio | 0.7 | not significant | 0.6 |

The fit prefers hydrogen sulfide. It fits mass 34 and leaves P+ where it was. Phosphine pushes P+ further above the 11 counts observed. The last row is the key test:

- The 51.3 km scan has a released-water signal of 435 plus or minus 140 counts, in the water channels at 18 amu.
- During the clog, released gas carried 3.2e-3 mass-34 counts per released water count.
- At that ratio the water at 51.3 km would bring under 1 count of hydrogen sulfide.
- The fit needs about 22 times more: a molar hydrogen sulfide to water ratio of about 0.02 (uncertain by a factor of two).

So whatever happened at 51.3 km was not a small version of the clog release. There are two options. One is a release far richer in hydrogen sulfide. That is what to expect if gas dissolved in or stuck to the droplets came off before the acid itself broke down. The other is a real rise of hydrogen sulfide in the outside air at that height.

One limit: the outside-gas term carries the mass-34 gas that the scans above already held. That is 5 to 18 ppm of CO2 counts, unresolved between the two gases. The phosphine limit applies to the excess at 51.3 km, not to that baseline. So the 1% to 85% interval from the single-scan fit still describes the total.

**Comparison with the 2025 mixing-ratio profile.** The 2025 reanalysis gives no point-by-point hydrogen sulfide profile. It quotes preliminary hydrogen sulfide abundances that rise toward the surface, from about 14 to 600 ppm (about 17 to 2,000 counts). It reads that gas as released and oxidised from aerosol that decomposes in the hot inlet ([Mogul et al. 2025a, JGR Planets](https://ntrs.nasa.gov/api/citations/20250009634/downloads/MWayJGRReanalysesReprint.pdf)). I converted every mass-34 count (channels 33.992 and 34.005) to a hydrogen sulfide equivalent with standard ionization cross sections (script 13). Those carry a factor-of-two uncertainty.

![Figure B3. Mass 34 read as hydrogen sulfide against altitude, with the 51.3 km release refit](lnms_h2s_profile.png)

- **The conversions agree at the high end.** The 2025 pair of 2,000 counts and 600 ppm implies 0.53 to 0.65 ppm per count per million CO2 counts. This report uses 0.58. Their low-end pair (17 counts, 14 ppm) implies a factor about 2.5 higher, probably from a different channel set.
- **The profile.**
  - 4 to 6 ppm at 59.9 to 55.4 km
  - 13 ppm (11 to 15) at 51.3 km
  - 15, 10 and 4 ppm (wide errors) at 50.3, 49.4 and 48.4 km as the inlet clogged
  - 38 to 50 ppm at 26 to 23 km after the inlet opened again, rising to about 1,000 ppm near the surface

  The 51.3 km total sits at the low end of the 2025 range. The refit excess is 8.4 ppm (95%: 3.6 to 13.3) on a baseline of 5.2 ppm from the scans above.
- **For a real rise in the outside air.** Mass 34 per CO2 count stays at 10 to 15 ppm through 50.3 and 49.4 km. Over the same scans, released water rose 4 and 13 times and CO2 throughput fell 4 and 21 times. Mass 34 followed the outside-gas flow, not the released water, which is what an outside gas does. A smooth curve from 5 ppm at 55 km to the 40 to 50 ppm after the clog passes about 7 ppm at 51 km. So 51.3 km is about twice that curve: a step near the cloud base, not a wild outlier.
- **Against.** Chemical models put hydrogen sulfide at tens of ppb: about 32 ppb at 47 km and 150 ppb at the surface ([Krasnopolsky, EPSC 2013](https://meetingorganizer.copernicus.org/EPSC2013/EPSC2013-226.pdf)). The cloud-top upper limit is 23 ppb ([summary in arXiv 2610.36979](https://arxiv.org/pdf/2610.36979)). Even the 5 ppm baseline above 55 km is about 150 times the model value at 47 km. The 2025 authors attribute the rise below the clouds to release inside the inlet. So the 40 to 50 ppm used above overstates the outside gas.

**What the comparison means.** In shape, a real rise in the outside air is plausible. The 51.3 km value continues smoothly into the clog scans and follows the gas flow rather than the water. It also matches the low end of the 2025 range. In size, it is not plausible: every in-cloud mass-34 value is two to three orders of magnitude above what chemistry predicts. The simplest reading is that the instrument's in-cloud mass 34 is not mostly ambient hydrogen sulfide. More likely it is sulfur gas made inside the inlet. That would include the step at 51.3 km, where sulfur in the first droplets could react on the warm metal without releasing much water. A droplet test on a tantalum inlet (Appendix C.6.3) would show whether hydrogen sulfide forms that way.

**P+ overlap check.** The P+ channel (30.973 amu) could collect the tail of a neighbouring ion at mass 31. The usual suspects are 15NO+ (30.995) and CF+ (30.998). The channel next door (31.006) carries 1.6 to 4.6 times more counts. Script 15 tested this four ways:

- **15NO+ is ruled out.** Its parent 14NO+ cannot exceed the 29.997 channel, and the C18O+ isotope ion of carbon monoxide alone accounts for that channel. Even if all of it is NO+, 15NO+ supplies at most 1.4 of the 11 P+ counts at 51.3 km. In the other in-cloud scans it supplies under 1 count.
- **CF+ is unlikely.** If all of 31.006 were CF+, its tail would supply about half of the in-cloud P+ counts. But a fluorocarbon source would also show its heavier ions, and they are missing. Upper limits relative to CF+ (95%) are 0.35 for CF2+, 0.20 for C2F3+ and 0.12 for C2F4+. Standard reference spectra put these ions at tens of percent of CF+ or more. There is no channel at CF3+ (69.00), so this test cannot exclude every fluorine compound.
- **What the neighbour is decides how much it leaks into P+.** HNO+ would leave 24% of the in-cloud P+ counts as its tail, and CH3O+ would leave 6%. The altitude test below favours CH3O+.
- **A model-free bound gives the same answer.** Below the clouds, the ratio of 30.973 to 31.006 counts is 0.22. That is the most the neighbour's tail can contribute if the neighbour is the same ion. The in-cloud scans hold 27 counts at 30.973 and 44 at 31.006, so the tail gives at most 9.6 counts. At least 17 counts, about two-thirds, are a real ion near 30.974 (chance of the tail alone giving 27 is 3e-6). At 51.3 km alone: 11 counts against a tail of at most 5.7 (chance 0.03).

**What the 31.006 ion is.** Below the clouds, its altitude behaviour (script 16) points to an organic fragment. The most likely one is CH3O+ (CH2OH+, 31.018), which comes from alcohols and similar compounds. In the clouds most of it is something simpler: the oxygen-isotope ion 13C18O+ (31.003), from CO2 (see the oxygen check below). The points for CH3O+:

- **Its mass is at least 31.003.** Below the clouds the two channels have large counts (509 and 2,321). A neighbour lighter than about 31.003 would leak more into the P+ channel than the observed ratio allows. Allowed fractions across the mass-scale uncertainty: 15NO+ 7%, CF+ 20%, SiH3+ 32%, HNO+ 72%, CH3O+ 99%.
- **It follows the hydrocarbon background, not the air.** Its best tracer is the C2H5+ hydrocarbon channel (29.039). Their ratio stays within a factor of 2.3 across the cloud, clog and sub-cloud scans, with a scatter of 0.21 in log units below the clouds. Against CO2 the ratio changes fivefold. Against water, SO2 or HF+ it changes 10 to 50 times.
- **It starts with inlet heating.** Below the clouds it jumps from 17 to 46 counts between 20.3 and 19.1 km while CO2 barely changes. It then holds at 110 to 160 counts. It also rises fourfold per CO2 count at 50.3 km, where the warm inlet began to clog. Gas released by contamination inside a heated inlet behaves this way.

HNO+ is not excluded by mass, but it has no tracer and no source that would produce this pattern.

**What this means for P+.** A CH3O+ neighbour leaks only about 3% of its counts into the P+ channel. The 30.973 counts below the clouds are then also mostly a real ion at the P+ position, not neighbour tail. That ion follows CO2 better than any other tracer below the clouds (scatter 0.22, against 0.34 for the hydrocarbons). It sits at about 8 counts per million CO2 counts in the clouds and 13 below them. It reads zero during the clog, when almost no outside gas entered. So the ion at the P+ position is real at every altitude where outside gas reached the instrument, and it is not the neighbour's tail.

The 22 eV test below shows it is not one ion throughout. The 2025 authors' own fits agree in outline. They find up to 8 P+ counts per scan in the clouds, none during the clog, and up to 30 below 25 km ([Mogul et al. 2025a](https://ntrs.nasa.gov/api/citations/20250009634/downloads/MWayJGRReanalysesReprint.pdf), Section 4.3.2). It is not gas released from aerosol, because it reads zero through the clog and follows the outside gas. It is also too strong to be a phosphine fragment alone. The same scans hold at least 17.8 P+ counts against 30.8 mass-34 parent counts. That gives a ratio of at least 0.58, against 0.32 for phosphine, even if every mass-34 count were phosphine.

(The oxygen check below removes 13C18O+ from both channels and raises this to 0.74.) That last comparison is modest: the chance that phosphine could still account for it is about 0.07. The joint fit below repeats it with this instrument's own fragment ratios. If the ion is phosphorus, the likelier source is a different phosphorus compound in the gas. Vega 1 and 2 X-ray instruments tentatively detected phosphorus in cloud particles at 52 to 47 km (Andreichikov et al. 1987, as cited in the 2025 paper).

**Joint fit of P+ and mass 34 with the instrument's own fragment ratios.** The comparisons above used NIST fragment ratios from other instruments. This fit measures how this instrument's ratios differ from NIST, using gases it saw in bulk. It then carries that difference into phosphine (script 17).

- **The instrument's own ratios are close to NIST.** At 70 eV it read OH+/H2O+ at 1.08 times the NIST value, SO+/SO2+ at 1.17, S+/SO2+ at 0.86 and O+/CO2+ at 1.70. The O+/CO2+ value includes a 14% correction for low CO2+ counts, found from 13CO2+. The hydrogen sulfide released in the clog gives HS+/H2S+ at 0.37 (68% range 0.25 to 0.55), against 0.42 in NIST. A mass-discrimination law fits these with a weak power, 0.24 plus or minus 0.28, and a 19% scatter from molecule to molecule.
- **So the instrument's phosphine pattern is NIST's, with wider error bars.** Predicted P+ per phosphine parent ion: 0.33 (90% range 0.22 to 0.49). PH2+ 0.33, PH+ 0.13.
- **In the clouds, phosphine still falls short of the P+ counts.** It would need 0.61 P+ per parent, even if every mass-34 parent count were phosphine. With the instrument's ratios, the chance that phosphine alone gives this many P+ counts is 0.09.
- **At 22 eV the cloud ion does not behave like a phosphine fragment.** The next part tests this in detail.
- **The 51.3 km refit weakens.** With the instrument's central ratios, the release refit still prefers hydrogen sulfide over phosphine. Twice the log-likelihood difference is 3.0 (with NIST it was 3.5), and phosphine stays below about 12.5 parent counts. Now set the ratios at the phosphine-favourable end of their range (P+ 0.22, PH2+ and PH+ at their 95th percentile). The difference then drops to 0.6 and the phosphine limit rises to 20 counts. So the 51.3 km scan alone does not decide between the two gases once the instrument's own uncertainty is allowed. What argues against phosphine is the P+ behaviour across all the cloud scans and at 22 eV, not that one scan.

**What the 22 eV behaviour says the P+-position ion is.** The instrument ran some scans at 30 and 22 eV electron energy instead of 70 eV. Each kind of ion responds to this in its own way. Parent ions, made by removing one electron, keep most of their yield. Fragments, made by breaking bonds, need more energy and fade. Doubly charged ions vanish.

This test (script 18) compares the P+-position ion's yield at low energy with its yield at 70 eV, scaled to CO2. It uses the 30 and 22 eV scans in the clouds (54.0 and 52.7 km) and below them (9.1 and 8.2 km). It sets each against the instrument's own reference ions.

| Ion | Yield at 30 eV, against 70 eV | Yield at 22 eV, against 70 eV |
|---|---|---|
| Parent ions (H2O+, CH3O+, 40Ar+) | 0.41 to 1.01 | 0.70 to 1.10 |
| SO+ from SO2 (threshold 16.0 eV) | 0.96 | 0.67 |
| S+ from SO2 (16.3 eV) | 0.38 | 0.23 |
| OH+ from water (18.1 eV) | 0.56 to 0.68 | 0.00 to 0.15 |
| O+ from CO2 (19.1 eV) | 0.35 to 0.36 | 0.04 |
| Doubly charged (CO2++, Xe++) | 0.00 to 0.01 | 0.00 |
| **P+-position ion, in the clouds** | **1.12 (95% 0.41 to 2.68)** | **1.44 (95% 0.44 to 3.61)** |
| **P+-position ion, below the clouds** | **0.31 (95% 0.00 to 0.90)** | **0 (95% under 0.22)** |

The P+ rows include the 13C18O+ correction from the oxygen check below (script 21). Without it they were 1.02 and 1.18 in the clouds, and 0.32 and 0 below them.

- **It is singly charged, and it contains phosphorus.** It keeps far too much yield at 30 eV to be doubly charged. The only singly charged ions light enough for this channel are P+ (30.974) and 30SiH+ (30.982). A silicon source would put hundreds of counts of its 28Si ions into the 31.006 channel, many more than the channel shows.
- **Below the clouds it is a fragment.** The 8.2 km scan at 22 eV reads 0 counts where a parent ion would give about 14. Fragments with thresholds above about 17 eV behave this way in this instrument, so it is P+ split from a phosphorus-bearing molecule. Phosphine qualifies: its P+ appears at 17.2 eV ([electron-impact study of PH3 and PD3](https://scilit.net/publications/9e926cc9da63843a97f2ea75682dd812)). So do phosphorus-oxygen gases, which thermochemical models expect to carry the lower atmosphere's phosphorus ([Bains et al. 2023](https://arxiv.org/pdf/2305.17405)). This test cannot distinguish those carriers, and the amount is large. If it were phosphine, about 9 P+ counts per million CO2 counts would mean phosphine at tens of ppm, far beyond any proposal.
- **In the clouds it keeps more yield than a fragment, but not decisively.** Its yield does not fall at 30 or 22 eV, unlike every fragment of this instrument with a threshold of 16 eV or more. A first version of this test (script 18) set phosphine's fragment drop against a parent ion that barely changes with energy. It gave a chance of 0.006. That was wrong for a hydride. In this instrument, the H2S+ parent ion rises 1.3 times at 30 eV and 2.35 times at 22 eV (per CO2, below the clouds, script 19). PH3+ should do the same.
  - A phosphine P+ fragment then keeps about 0.5 of its 70 eV yield at 22 eV, not 0.25. Against that, the in-cloud yield is high at about 2 sigma. The chance is 0.05 at both 30 and 22 eV, and 0.017 for the two scans together. For the steepest fall it is 0.015 at 22 eV. For the gentlest (SO+-like) it is 0.42.
  - These figures remove 13C18O+ (script 21). 13C18O+ falls at low energy like other CO2 fragments. So it takes about 6 counts from the 70 eV scans but almost none from the low-energy ones, and the in-cloud ion keeps more yield than before. Across 13C18O+ scaled from 0 to 1.5 times and the CH3O+ tail from 0 to 1 times, the 22 eV chance ranges from 0.01 to 0.07. Below the clouds the corrected test still excludes phosphine (chance 0.0015, and 5e-7 for the gentlest fall).
- **The same low-energy scans lack the phosphine parent (script 22).** A phosphine P+ fragment needs its PH3+ parent at mass 34 in the same scan. At low energy each P+ comes with more parent, because the fragment falls while the parent rises. P+/PH3+ drops from 0.33 at 70 eV to about 0.12 to 0.32 at 30 eV and 0.05 to 0.22 at 22 eV. The exact drop depends on how steeply the fragment falls. The test lets every mass-34 count be PH3+ and allows anything else at mass 34, so it favours phosphine as far as it can.
  - Take the most favourable case: the instrument's ratio at its 90% high end and the gentlest fall. The 30 eV scan would then need 36 PH3+ counts and has 4 net. The 22 eV scan would need 44 and has 8. The chance is 0.002 at 30 eV and 0.006 at 22 eV in that case (toy experiments). For the two scans together it is under 0.001 in every case.
  - For a typical fall, phosphine can supply at most about 7% to 8% of the low-energy P+ counts. For the gentlest it can supply about 27% to 36% (95% upper limits).
  - At 70 eV the same test, with the mass-34 channels summed, gives 0.015 (0.07 at the high end of the ratio). Comparing the three mass-34 channels one by one makes all of these stronger. But that comparison leans on the exact peak shape, so I quote the summed figures.
- **The two are not the same ion.** The 22 eV yields in and below the clouds differ (chance 0.001 that they are the same, and 3e-5 to 0.001 across the background choices). Earlier parts of this section treated the P+-position ion as one ion that follows the outside gas everywhere. It does follow the gas everywhere. But it is a fragment below the clouds and keeps more of its yield inside them.
- **What a truly parent-like P+ would need.** Only free phosphorus atoms give P+ with a threshold this low (ionisation energy 10.5 eV). Breaking P2, PO, PN or PCl3 needs 15.5 to 17 eV or more. Free phosphorus atoms cannot last in cloud air. So the instrument itself would have to make them, for example by cracking a gas on the hot ion-source filament. The filament check below finds no sign of this. After the correction above, the cloud ion need not be parent-like at all.
- **Limits.** The cloud result rests on 16 counts in two low-energy scans. The 52.7 km scan also has the largest mass-scale offset of the descent (about -220 ppm). The P+ peak still falls inside its channel, though (response 0.95). The answers hold whether the neighbour's tail is set to the model value, half of it or zero.

**Filament-cracking check.** If a hot filament cracked gas before ionisation, the other ions next to P+ should show it (script 19):

- **Hydrogen sulfide is not cracked.** Below the clouds the HS+/H2S+ ratio at 70 eV is 0.372. That matches the clog value (0.37) and is close to the NIST value (0.42). If the filament cracked H2S into HS radicals, HS+ would gain a low-threshold source and keep its yield at low energy. Instead HS+/H2S+ falls to 0.89 at 30 eV and 0.61 at 22 eV, as a fragment ratio should.
- **The PH2+ position (32.985) is fragment-like.** In the clouds its 22 eV yield is 0.17 of the 70 eV value, far below the 2.35 a hydride parent or radical would show (chance 0.0004). Without the 51.3 km scan it has only 4 counts and says nothing.
- **The PH+ position (31.972) is mostly the tail of CO2-derived O2+,** and falls at low energy (0.63 at 30 eV, 0.25 at 22 eV).
- **The mass-34 group does not behave like a hydride parent at low energy.** In the clouds it keeps 0.17 of its yield at 30 eV and 0.53 at 22 eV. PH3+ or H2S+ should rise to 1.3 and 2.35 (chance 1e-9 and 3e-8, or 4e-5 and 0.0008 without 51.3 km). So most of the in-cloud mass-34 counts at low energy are not phosphine or H2S parent ions. P+ also gains on mass 34 at low energy. Its share is 0.26 at 70 eV and 0.56 at low energy (chance 0.0005, or 0.07 without 51.3 km).
- **Conclusion.** None of the channels shows a cracking sign. A phosphine cracked on the filament would leave PH2 and PH radicals with low-threshold ions, and neither position shows one. Phosphine is a weaker molecule than H2S, so the H2S control does not settle it alone. It is a laboratory question.

**Oxygen and phosphorus-oxygen check.** Two kinds of oxygen signature could matter for P+ (script 20):

- **Oxygen-isotope ions sit at the P+ position.** I predicted 13C18O+ (31.003) and 14N17O+ (30.998) from the CO and N2/NO ions that the instrument measures, times the 18O and 17O isotope ratios. The check on this method, 12C16O18O+ against 13CO2+, comes out at 0.95 of the prediction. In the clouds at 70 eV, 13C18O+ supplies about 25 of the 44 counts at 31.006 and about 6 of the 27 at 30.973. 14N17O+ supplies under 1. Earlier overlap checks missed this.
  - So the in-cloud neighbour is mostly 13C18O+, not CH3O+. Below the clouds 13C18O+ is only about 5% of 31.006, and CH3O+ stands. 13C18O+ falls at low energy like other CO2 fragments, so it leaves the 30 and 22 eV scans nearly untouched.
- **What is left of P+.** I removed 13C18O+ and the CH3O+ tail. The in-cloud P+ is then 20 net counts at 70 eV (27 observed, 6.6 background), 8 at 30 eV and 6 at 22 eV. Below the clouds it is 319 at 70 eV, 4 at 30 eV and none at 22 eV. Phosphine would now need 0.74 P+ per mass-34 parent count in the clouds, against 0.33 for this instrument (90% range up to 0.49).
- **In the clouds, phosphorus-oxygen carriers are disfavoured unless they make little PO+.** A P-O molecule (phosphorus oxides, phosphoric acid, phosphate esters) breaks into PO+ (46.969) more readily than into P+. PO+ falls in the 47.000 channel. That channel reads 185 counts against 169 predicted from CO2 isotopologues, so the 47.000 channel holds little room for PO+. Reference ratios: POCl3 4.0 (NIST), phosphate esters at least 0.8 to 4.4 (NIST, lower bounds), and SO+/S+ from SO2 on this instrument 6.4.
  - A first version of this test (script 20) held the P+ count fixed. It gave a limit of PO+/P+ at most 2.8, with chances of 0.004 for POCl3-like and 1.5e-6 for SO2-like. That overstated it. The same-scan test below lets the P+ count vary too and is calibrated with toy experiments. The 70 eV scans alone then allow PO+/P+ up to about 5 (chance 0.12 for 4.0, 0.013 for 6.4).
  - No heavier P-O ion shows. PO2+, PO3+, HPO3+, H2PO3+, H2PO4+, H3PO4+, H4PO4+, P2O+ to P2O5+, P3O3+ and P4O5+ are each at most 0.03 to 0.55 times P+ (95%). P4O6+ (220) is beyond the mass range.
  - NIST has no electron-impact spectra for H3PO4, P4O6 or P4O10, so their own ratios are unknown. Only predicted spectra exist ([YMDB](https://www.ymdb.ca/spectra/c_ms/2599), [webqc](https://www.webqc.org/compound-P4O6-P4O6.html)).
- **Same-scan PO+ test at 30 and 22 eV (script 23).** As with phosphine, a P-O carrier must show its PO+ in the very scans that show P+. P+ needs every P-O bond broken and PO+ needs one, so at low energy P+ falls at least as fast as PO+. PO+/P+ can then only stay level or rise. Two cases bracket it: level (the most favourable to a P-O carrier), and rising as SO+/S+ from SO2 does on this instrument. That rise is 2.6 times at 30 eV and 3.0 times at 22 eV. The 30 and 22 eV scans hold 1.0 and -0.2 counts of excess at 47.000.
  - **If the ratio stays level,** the low-energy scans add little: they allow a 70 eV PO+/P+ up to about 2.6. All six cloud scans together allow up to about 3.5 (chance 0.14 at 2.8, 0.026 at 4.0, 0.0005 at 6.4).
  - **If it rises as SO+/S+ does,** the 30 and 22 eV scans allow a 70 eV PO+/P+ only up to about 1. The chance is 0.076 at 1.0 and 0.002 at 2.0. With all six scans: 0.025 at 2.0, 0.0015 at 4.0.
  - **So** a POCl3-like carrier (4.0) is disfavoured at 0.026 to 0.0015 and an SO2-like one (6.4) at 0.0005. But a carrier that makes about as much PO+ as P+ is allowed in every case. No known reference compound has a ratio that low, and NIST has no spectra for the likeliest carriers. The low-energy test only bites if the carrier's PO+ falls less steeply than its P+. A laboratory spectrum would show that.
  - **Below the clouds** the 47.000 channel holds hundreds of excess counts. So it bounds a P-O carrier only loosely there (PO+/P+ up to about 9.5 at 70 eV over all 20 scans, script 24).
- **Below the clouds a P-O carrier is not ruled out.** The 47.000 excess follows P+ from scan to scan (correlation 0.65). The same-scan test (script 24) uses all 20 scans at 70 eV from 23.0 km to the surface, with anything else at 47.000 allowed. It caps PO+/P+ at about 9.5 (95%, chance 0.10 at 8, 0.025 at 10, toy experiments). The first scans below the clouds, 23.0 to 19.1 km, set the cap. There P+ already shows but the 47.000 excess is still small, and those three alone allow up to about 7.5. So a POCl3-like (4.0) or SO2-like (6.4) carrier fits below the clouds.
  - Whether PO+ is actually there depends on what else fills 47.000. Script 25 lets the rest of the channel follow CO2 plus water, as a stand-in for what the heated inlet releases. It runs this alone or with the 62.994 ion or SO+. Every choice prefers a term that follows P+ scan by scan: PO+/P+ about 8.4 (5.0 with 62.994). Forcing it to zero costs 6.7 to 15.5 in twice the log-likelihood. That is a chance of 0.007 to 0.037 in toy experiments without PO+. (A first version, script 24, reported 0 with water. That was a fitting failure from unscaled water counts.)
  - This is a hint, not a detection. Each scan's P+ amplitude is free. So the fit credits to PO+ anything at 47 that grows toward the surface the way P+ does. The 22 eV scan argues against it: there the 47.000 excess keeps its yield (1.44 of 70 eV) while P+ vanishes. Suppose about half the excess near 8 km were PO+ from the same carrier. It should then fall at 22 eV unless the rest rose about threefold, more than any parent ion on this instrument does.
  - A joint fit of the 70 eV scans and the 22 eV scan at 8.2 km (script 26) tests this directly. It interpolates the 70 eV P+ and the rest of 47.000 to 8.2 km. It then lets each fall or rise at 22 eV within set limits. Water vapour itself does not explain the 22 eV counts. Per CO2, water falls to about 0.81 of its 70 eV level in that scan, while the 47.000 excess rises to about 1.4. Results:
    - **With only the five scans around 8 km (12.2 to 6.2 km),** no case wants PO+ (best PO+/P+ 0 in all nine). Suppose the rest of 47.000 follows water vapour, or rises at most 1.1-fold, and PO+ falls like SO+ from SO2. Then the fit holds PO+/P+ to about 1. PO+/P+ up to about 8 is allowed only if the rest can rise as steeply as H2S+ does (up to 2.35-fold).
    - **With all 20 scans,** most cases prefer PO+/P+ of about 6 to 12 (forcing zero costs 8 to 23, chance 0.02 or less in toy experiments). The exception is the strictest case: rest following water vapour and PO+ falling like SO+. It gives 0 (at most about 0.5).
    - **So the hint for PO+ comes from the shape of the profile far from 8 km, not from the region the 22 eV scan can check.** Where the check is possible, it finds no PO+. With a water-like rest it excludes all but a small amount. Some profiles have two separate minima, so these figures are approximate. One of the 18 cases (all scans, parent-like PO+, hydride-like rest) did not finish within the run limit.
  - **What the rising mass-47 ion is (script 27).** Its yield per CO2 is 1.30 at 30 eV (95% 1.10 to 1.49) and 1.49 at 22 eV (1.26 to 1.78). That is a low-threshold ion, but hydrides are not the only ions that do this. Any ion whose threshold sits well below CO2's ionisation energy (13.8 eV) gains on CO2 at low energy. On this instrument H2S+ rises most (1.35 and 2.42). The C2H5+ hydrocarbon background (1.06, 1.39) and OCS+ (1.66, 1.78) also rise, and water falls (0.72, 0.89).
    - Over the 20 scans the excess tracks the inlet-release family best: CH3O+ at 31.006 (scatter 0.31 in log ratio), water (0.32), H2S (0.35) and C2H5+ (0.41). OCS, SO2 and CO2 give 0.62 to 0.66.
    - Candidates, checked against the companion ions their NIST spectra require:
      - Chloromethane (CCl+) needs four times more at m/z 50 than the channel holds.
      - Nitrous acid needs more NO+ than 29.997 has room for.
      - Formic acid has no m/z 47.
      - Dimethyl sulfide needs more H3S+ (m/z 35) than 35.005 holds.
      - Ethanethiol needs more parent ion at m/z 62 than six of the lowest scans hold. So it can supply at most about two-thirds of the excess there.
      - Methanethiol (CH3S+ at 46.996) is the closest fit but not a match. The 47.966 channel, fitted with SO+ from SO2, wants a companion at m/z 48 of about 0.48 per m/z 47 count (none: chance 0.021). Methanethiol needs 0.90 (chance 0.042).
    - Script 27 also read the 47.966 rest as vanishing at 22 eV. That used the 70 eV SO+/SO2+ ratio at 22 eV, and I withdraw it (see script 28 below).
    - A mixture of sulfur organics giving CH3S+ fits best but is not identified. Whatever it is, it is a low-threshold ion that follows the gases the warm inlet released. That is also why fits that credit part of 47.000 to PO+ are not evidence for phosphorus.
    - With water as tracer the data also set no useful ceiling below the clouds (chance about 0.15 to 0.22 even at 12). In the clouds every tracer gives PO+/P+ about 1.3, with no need for it (forcing zero costs 0.4). The ceiling there is near 5 (chance 0.04 at 5 with water).
    - Two more limits. CCl+ (46.969) sits on PO+, and mass alone cannot separate them. The 37Cl check that could separate them fails, because the 48.974 channel carries a large unrelated excess (2,800 counts, uncorrelated with 47.000). The heavy ions are less tightly bound here (H3PO4+ at most 0.26, P2O5+ 0.10, P4O5+ 0.04 times P+). PO2+ and P2O+ sit in busy channels.
    - But at 22 eV the 47.000 excess keeps its yield (1.44) while P+ vanishes. So most of that excess is not a fragment of the same carrier. Models place P4O6 below 35 km and H3PO4 above, though uncertainly ([Bains et al. 2023](https://arxiv.org/pdf/2305.17405)). A fragment-like P+ with a high threshold fits a P-O carrier there.
  - **Fit as a mix of sulfur organics (script 28).** I fitted all four candidates that give CH3S+ at m/z 47 together over the 20 scans at 70 eV: methanethiol, dimethyl sulfide, ethanethiol and dimethyl disulfide. Each came with its NIST companion ions. The m/z 48 companion sits in 47.966, fitted against SO+ from SO2 with the SO+/SO2+ ratio free. The companions at m/z 62, 61, 35, 79, 94, 29 and 34 act as ceilings, since other gases may add counts there.
    - With the shares forced to sum to one, the best mix is about two-thirds methanethiol and one-third ethanethiol (or dimethyl sulfide). It fits as well as a model with the m/z 48 companion left free (toy experiments: chance 0.92). The 95% ranges are methanethiol 0.30 to 1.00, dimethyl sulfide 0 to 0.50, ethanethiol 0 to 0.70.
    - **Dimethyl disulfide is excluded at any share:** it needs five times the m/z 47 counts at its parent (m/z 94). The 93.920 channel holds 83 counts in all. Dimethyl sulfide alone or ethanethiol alone fail by a wide margin (161 and 65 in 2ΔlnL). Methanethiol alone fails only by 1.7. But the mix is permitted, not required. Adding a share with no companions at all fits equally well, and that share can take up to 0.8 of the excess.
    - **The methanethiol case rests on one number.** It comes only from the m/z 48 companion, which depends on how much of 47.966 is SO+ from SO2. With the ratio fitted (0.576) the companion is 0.59 per m/z 47 count. Now hold the ratio at values inside the range the clog scans show (0.50 to 0.69). The companion then moves from 1.35 at 0.50 to 0.85 at 0.55, 0.35 at 0.60 and zero from 0.65 up. So the ion is CH3S+ from sulfur organics only if SO+/SO2+ for pure SO2 on this instrument is below about 0.62. That needs a laboratory calibration.
    - **The 22 eV check cannot decide it either.** At 8.2 km the 47.966 channel holds 296 counts. SO+ at the 70 eV ratio would give 376, so SO+/SO2+ must fall by at least a factor 0.79 at 22 eV, as a fragment should. Suppose it falls to 0.67 of its 70 eV value (the reference used in earlier scripts, itself taken from below-cloud scans). Then the mix fits (chance 0.48) and methanethiol alone with a rising parent does not (0.0002). If it falls to 0.5 or less, everything fits. Laboratory SO+/SO2+ ratios for SO2 at 70 and 22 eV on a replica ion source would settle both checks.
    - Published cross sections (script 29) help with the 22 eV check but not the 70 eV one. [Lindsay et al. 1996](https://doi.org/10.1029/96JE02264) measured SO+ and SO2+ from SO2 with full ion collection (table on the [Rice University data page](https://www.ruf.rice.edu/~atmol/electron_data.html)). Their SO+/SO2+ is 0.82 at 70 eV, 0.80 at 30 eV and 0.42 at 22 eV (interpolated). So SO+ falls to 0.97 and 0.50 of its 70 eV value. The NIST 70 eV spectrum gives 0.49 and this instrument about 0.58. The absolute ratio therefore depends on how each instrument collects energetic fragment ions. Only a replica calibration settles the 70 eV question.
    - The fall is steep near 22 eV (about 0.09 per eV), so a small offset between nominal and real electron energy matters. The 30 eV scan bounds that offset: SO+ there can be at most 0.91 of its 70 eV value. On the Lindsay curve, that means the real energy was at least 1.5 eV below nominal (or the instrument's curve differs). With any offset from 0 to 4 eV, the published fall leaves an m/z 48 companion at 22 eV of 1.4 to 2.9 per m/z 47 count. At 30 eV it is 0 to 0.8.
    - So the published values reverse the doubt about 22 eV. There is room for a CH4S+ parent that grows at low energy, more than methanethiol's 70 eV pattern alone gives. A fourfold jump between 30 and 22 eV is still larger than a parent-to-fragment change usually is. An electron energy spread in the source would also soften the published curve. So this is a hint, not a detection.
  - **Dimethyl sulfoxide (DMSO) is excluded as the main carrier (script 29).** Its NIST spectrum has m/z 47 at only a tenth of its base ion, CH3SO+ (62.990), which falls in the 62.994 channel with full response. To give the whole 47.000 excess it needs about 29,900 counts there. The channel holds 7,100 above background, and 19 of the 20 scans fall short (near the surface by a factor of eight). The 62.994 counts also do not follow the 47 excess (correlation 0.11). DMSO can supply at most about a quarter of the excess overall and about an eighth near the surface. It also needs more H3S+ (m/z 35) and C2H5S+ (m/z 61) than those channels hold.
    - I cannot check its parent at m/z 78, because the 78.053 channel carries a very large unrelated signal.
  - **DMSO as a cloud solvent is excluded at the ppm level (script 30).** The idea is that DMSO, not water, could be the liquid that carries organics in the droplets. Inside the clouds (six scans at 70 eV, 64.2 to 51.3 km) the CH3SO+ channel holds 1 count against a background of 2. The DMSO ion current puts 29% at m/z 63. With an assumed DMSO cross-section of 8 to 12 x 1e-16 cm2 (no measured value exists), that caps DMSO gas at 0.6 to 0.9 ppm (95%).
    - The clog scans test the droplets directly. From 50.3 to 32.3 km the acid that blocked the inlet boiled inside the instrument. Those scans give DMSO/SO2 below 0.003 to 0.005. Their m/z 63 to 78 count ratio is 0.025, where pure DMSO would give 1.6. A solvent has to be a large fraction of the liquid. DMSO here is at most a trace.
    - Chemistry argues the same way. DMSO freezes at 18.5 C. In concentrated acid it is protonated and acts as an oxidant, which consumes the organics it was meant to carry.
  - **Water: what the LNMS reports is inlet water, not gas (script 30).** H2O+ scaled by cross-sections to CO2+ gives about 370 to 880 ppm at 59.9 to 51.3 km. Below the clouds it gives 6,000 to 52,000 ppm (peak near 10 km). During the clog the ratio is not a mixing ratio, because the blocked inlet throttles CO2. Remote sensing and descent probes give about 30 ppm below the clouds, falling to a few ppm above them ([Marcq et al. 2018](https://doi.org/10.1007/s11214-017-0438-5)). The LNMS values are 15 to 1,700 times higher. That fits water released by acid and hydrates on the hot inlet (Appendix C.2.2), not wetter air.
    - For life, the relevant number is the droplets' water activity, 0.004 or lower ([Hallsworth et al. 2021](https://research.bangor.ac.uk/en/publications/water-activity-in-venuss-uninhabitable-clouds-and-other-planetary/)), and nothing in these counts raises it.
- **What this leaves in the clouds.** The P+-position ion is phosphorus that follows the gas. Three findings constrain it:
  - It is too strong for a phosphine fragment.
  - The mass-34 channel does not act like a hydride parent at low energy.
  - P-O carriers would need to give no more PO+ than P+, lower than any reference compound.

  No candidate fits all three. The remaining options are:
  - a P-O carrier with unusually little PO+,
  - an instrument effect not yet tested in the laboratory,
  - or a phosphine fraction that the low-energy mass-34 counts cannot support.

The result also leans on the reference scans. The 55.4 km scan has only 2 counts at 33.992. Without it the excess at that single channel disappears (17 predicted, 19 observed). The three-channel group is less sensitive to this.

**What the printout check and background model mean.** The 19 counts are real and correctly transcribed. The excess is not a background effect. The detector that measures mass 34 shows no floor rise, and the scan is no noisier than any other. What remains is a modest excess (chance 0.005 to 0.03 from the channel statistics, 0.0015 in the release refit). It comes with a raised HS+ channel and a slight rise in water, and lacks the P+ that phosphine would bring. The refit puts it at about 14 hydrogen sulfide parent counts, with phosphine below 11 (NIST ratios). With the instrument's own ratios at their phosphine-favourable end, the phosphine limit is up to 20 (see the joint fit above).

It is far too rich in hydrogen sulfide to be an early, small version of the clog release. Two readings remain. One is hydrogen sulfide released from the first droplets before their water and acid, the low-temperature release route that the pyrolysis test left open. The other is a real rise of hydrogen sulfide in the outside air near 51 km. The laboratory droplet test (Appendix C.6.3) separates them.


### B.2. ALMA phosphine, image plane: the baseline method manufactures lines

My second piece of original analysis tests the step at the centre of the phosphine dispute. That step fits a polynomial baseline around a "line window" and quotes the residual dip as a detection. This is an image-plane test only. The raw visibilities are about 98 GB, against 60 GB of free disk, so I could not rerun the full calibration pipeline. The input is the observatory's own re-released (QA3) product cube for project 2018.A.00023.S. It has 238 channels of 0.55 km/s covering ±65 km/s around 266.9445 GHz ([ALMA archive](https://almascience.eso.org/dataPortal/member.uid___A001_X13b3_X1f.README.txt)).

Scripts, results and the figure are in `alma_injection_recovery/`.

**Method.** I averaged spectra over the whole disc, over three bands by distance from the equator, and over 16 patches, then divided them by the continuum. I ran fifteen recipes. Each fits a polynomial of order 1, 3, 6, 8 or 12 over ±40 km/s. The fit leaves out the line window (±2.5, ±5 or ±8 km/s). Each recipe returns the mean residual in the window and a naive signal-to-noise (that depth against the scatter of the fit residuals). Three tests followed:

1. I counted false positives on 2,000 line-free surrogate spectra with the same ripple statistics as the real one (phase-randomised copies). I also counted them on the real data at frequencies where no line is expected, including the neighbouring HDO cube.
2. I injected synthetic absorption lines 2, 5 and 10 km/s wide and recovered them.
3. I ranked the value actually measured at the phosphine frequency against the surrogate distribution. That gives a calibrated probability.

![Figure B4. ALMA injection and recovery: the whole-disc spectrum with two baselines, the null distribution of the naive signal-to-noise, and the recovered fraction of injected lines](alma_injection_recovery.png)

| Test (whole disc unless stated) | Result across the 15 recipes |
|---|---|
| Line-free surrogates exceeding naive 3 sigma (either sign) | 30% to 82% |
| Real off-line frequencies exceeding naive 3 sigma, 16 patches | 11% to 89% |
| Same, HDO cube | 8% to 88% |
| Measured depth at the phosphine frequency | -4.2e-5 to +1.5e-5 of the continuum |
| Naive signal-to-noise of that depth | -16 to +11 |
| Calibrated one-sided probability of that depth arising with no line | 0.04 to 0.83 |
| Injected 2 and 5 km/s lines, fraction of depth recovered (±5 km/s window) | 0.95 to 1.07 |
| Injected 10 km/s line, fraction recovered (±5 km/s window) | 0.97 at order 1, falling to 0.41 at order 12 |

**What this shows.** The baseline ripple in this cube is about 1e-4 of the continuum peak to peak. That is the same size as the line originally claimed (a figure recalled from the 2020 paper and not rechecked here). The ripple is correlated from channel to channel, so the naive signal-to-noise is not a Gaussian "sigma". With no line present, its scatter is 3 to 12, not 1. Whether a dip appears at the phosphine frequency depends on the recipe:

- Third-order baselines give an apparent absorption of about 4e-5, with a naive significance of 7 to 16 sigma. But its calibrated probability is only 0.04 to 0.06, and with fifteen recipes tried that is unremarkable.
- Orders 8 and 12 return a depth consistent with zero.
- The equatorial band alone shows a dip of about 8e-5 at orders 1 and 3 (calibrated probability 0.02). It also vanishes at order 6 and above.

**In these archive cubes there is no statistically significant feature at the phosphine frequency.** With the twelfth-order, ±5 km/s recipe, the no-line scatter of the window depth is about 1e-5. So a narrow line with a window-averaged depth above roughly 2e-5 would have stood out.

The injection half gives the other side. A genuinely narrow line (2 to 5 km/s) passes through every recipe almost unattenuated. So high-order fitting does not by itself destroy a real mesospheric line. A broad line does not survive: a twelfth-order fit removes about 60% of a 10 km/s feature. By construction, this method cannot see pressure-broadened absorption from the cloud deck. That bears directly on the preliminary "0.3 ppm from broad line wings" claim discussed below.

**Limits.**

- This tests the method on real ALMA ripple, not the discovery team's final result.
- Their published recovery used their own reprocessing: different bandpass handling, exclusion of short antenna baselines, and chosen latitude bands. None of these can be reproduced from image products.
- The archive cubes are dirty images. The observatory itself says they carry large-scale calibration residuals.
- The surrogates assume the ripple is statistically stationary. The real-data off-line counts do not need that assumption, and they agree.
- The naive signal-to-noise used here is a simplified stand-in for the published procedure.

The result is consistent with the published independent reanalyses that found no significant line and warned about high-order baseline fitting. It also adds a measured false-positive rate for this particular cube.

### B.3. ALMA phosphine, visibility plane: the archive cube shows only about 15% of a disc-wide line

I then repeated the image-plane test from the raw data. I imported both ALMA execution blocks (about 98 GB) in scan batches. I calibrated them with the observatory's stored calibration tables, then self-calibrated and imaged them with CASA 6.7.6 (The CASA Team 2022). The rebuilt whole-disc spectrum matches the archive QA3 cube closely (correlation 0.997, slope 0.97). Next I wrote synthetic phosphine-like lines into the visibilities before calibration and carried them through the whole chain. All eight cases finished:

- an uninjected base
- lines 2, 5 and 10 km/s wide at depth 1e-4
- a 5 km/s line shifted to -20 and to +20 km/s
- 5 km/s lines at depths 5e-5 and 2e-5

Scripts, results and notes are in `alma_visibility_injection/`.

![Figure B5. Recovered fraction of an injected line, image-plane versus visibility-plane test](alma_visibility_injection.png)

Two results stand out.

- **The archive-style product shows about 15% of a disc-wide line.** I injected a line uniformly across the disc. It comes out at 0.15 of its true line-to-continuum depth (0.17 with baselines over 33 m, width and centre intact). This matches the ratio of the uncleaned to cleaned continuum (0.17). The interferometer and the light cleaning of the cube recover only a small share of disc-wide structure. Depths read off the archive cube therefore understate a disc-wide absorption by about 6.6 times. Signal-to-noise is unaffected, because the noise is in the same units. I did not check whether published abundance estimates already allow for this.
- **The 15% response is fixed.** It is the same at -20, 0 and +20 km/s, and at depths 2e-5, 5e-5 and 1e-4. So it is a property of the imaging, not of where the line is or how strong it is.
- **The baseline step behaves exactly as in the image-plane test.** Relative to that 15% response, the polynomial recipes remove the same share of the line as before. Recovery is 0.27 to 1.02, worst for 10 km/s lines at high polynomial order.

At the phosphine frequency the 15 recipes give naive signal-to-noise from -16 to +8. At line-free positions 20 km/s either side they give +1 to +18. Off-line positions show features as large as the on-line one.

Surrogate-calibrated probabilities make this exact. I ran the same 15 recipes at 63 line-free centres, 8 to 25 km/s from the phosphine position. Then I ranked the on-line result against them.

- **If you decide in advance to look only for absorption**, the phosphine position stands out: best signal-to-noise 16.3, global p below 0.02.
- **If any line-sized feature of either sign counts**, it does not: global p 0.17 (0.22 with baselines over 33 m). The spectrum carries a broad ripple, with humps at 8 to 25 km/s and a trough at the phosphine position. Off-line features reach -20.6 and +9.3.
- **Positive control:** with real disc-wide lines of depth 1e-4 injected, the two-sided global p is only 0.07 to 0.15. The ripple, not the noise, sets the limit. So this data set could not confirm a disc-wide line of that depth even if one were there.

The rerun therefore supports the image-plane conclusion. The 2019 data hold no statistically meaningful line, and this data set cannot settle the question either way. Limits: I tested only two baseline-length variants, and the surrogate centres overlap heavily (effective number about 2 to 7 per recipe).

### B.4. The glycine claim: the same test on the data behind it

A 2020 preprint reported the amino acid glycine in Venus's atmosphere from ALMA data. It gave the 261.879 GHz line at 16.7σ ([Manna, Pal and Hazra 2020](https://arxiv.org/abs/2010.06211)). It names its data: project 2018.1.00879.S, a 40-minute observation on 8 January 2019 with the 7 m Atacama Compact Array (ACA). The archive cubes are public, and I ran the same injection-and-recovery method on them (folder alma_glycine, scripts 00 to 03).

![Figure B6. Glycine test on the ACA archive cubes: the spectrum at 261.879 GHz, false "3σ" features at line-free positions, and injection recovery](alma_glycine_test.png)

- **The windows were tuned to a sulfur oxide, not to glycine.** The project title is "Detecting and Mapping cis-OSSO on Venus". Each of its 11 spectral windows is centred on a catalogued line of cis-OSSO (S2O2), or of SO in one case. The headline glycine line sits 0.8 MHz (1 km/s) from the cis-OSSO line at that window's centre. Per molecule, that OSSO line is about 45 times stronger. A second claimed line (261.845 GHz) sits 1.5 km/s from a strong SO line. One claimed line (245.203 GHz) is not inside any window in the Venus rest frame.
- **Nothing is seen at 261.879 GHz.** Nine baseline recipes give whole-disc signal-to-noise of -0.2 to -3.4 there, against the claimed 16.7. With a cubic baseline, the seven covered glycine lines give -1.9 to +4.5 (positive means emission, not absorption).
- **"3σ" is not a detection in these data.** At line-free positions in all 11 windows, 11% to 31% of tries give |SNR| above 3, and 1% to 12% exceed 5. The preprint's criterion was "≥3σ".
- **The published column could not have produced the line.** At 230 K, the claimed 5e14 per cm² gives an optical depth of about 1.4e-4. The first version claimed 7.8e12, which is 64 times smaller still. The per-channel noise is about 1e-3 of the disc continuum. A 16.7σ line would need about 2.6e16 per cm², 50 times more. The test finds injected lines at the published depth no more often than it finds noise alone.
- **The claimed line set is not self-consistent.** The preprint lists glycine I lines from levels 550 to 1,100 K up at about the same significance as the low-energy 261.879 GHz line. At 230 K they should be 4% to 15% as strong.
- **A caveat that cuts the same way.** The ACA's shortest baselines recover structure up to about 16", while Venus was 24.5" across. The continuum image is mostly a bright limb with negative bowls, so I quote depths here against a nominal 338 Jy/beam disc. Any line filtered like the disc would be weaker still.

In short, the glycine claim does not survive its own data. The feature lies on the frequency the observers chose for a sulfur oxide. And the noise produces "3σ" features at one position in five.

### B.5. OSSO in the same ALMA data

The compact-array data were built to find OSSO, so I searched them for it. cis-OSSO (S2O2) was proposed in 2016 as the near-ultraviolet absorber ([Frandsen et al. 2016](https://ui.adsabs.harvard.edu/abs/2016GeoRL..4311146F)). Explaining the absorption would take about 4e16 molecules per cm², roughly 190 times more than photochemistry predicts ([EPSC 2017](https://meetingorganizer.copernicus.org/EPSC2017/EPSC2017-17.pdf)). Only the cis form can be seen at radio wavelengths: trans-OSSO is symmetric and has no rotational spectrum.

I stacked all 37 catalogued cis-OSSO lines inside the 11 windows with a matched filter (script 04). I weighted each pixel by the continuum image, so a disc-wide line is measured the way the interferometer filters it. SO, known from JCMT to sit above 84 km at 0.7 to 31 ppb ([Sandor et al. 2010](https://www.issibern.ch/teams/venusso2/multimedia/pdf/sandor_etal_Venus_SOx_icarus2010.pdf)), served as the control.

![Figure B7. OSSO and SO search in the ACA data: stacked spectra, matched-filter scan, and column limits against expectations](alma_osso_test.png)

- **No OSSO.** The stacked signal-to-noise is +0.3 to +1.4 for assumed line widths of 0.5 to 2 km/s. The true line position is no different from shifted positions. The test recovers lines injected at 5σ 95% to 100% of the time.
- **The limit is about 1e15 to 5e15 per cm².** Line depth depends on column times contrast. Contrast is the gap between the gas temperature (taken as 230 K) and the continuum's brightness temperature (taken as 250 to 350 K). The 3σ limit on column times contrast is 3.8e14 per cm². If OSSO sat where these assumptions hold, the column needed for the ultraviolet absorber would have been seen 8 to 36 times over. The model-predicted column (about 2e14) is below the limit and is not tested.
- **The control is not detected either.** The SO limit, 1.9e14 to 3.5e14 per cm², corresponds to about 7 to 12 ppb above 84 km. These data could only have caught SO at the high end of what JCMT saw. So this is a shallow observation, and its OSSO result is a ceiling, not a test of the model.
- **The biggest caveat is contrast.** The ultraviolet absorber sits in the upper cloud near 60 to 70 km. There the gas is close to the temperature at which the 1 mm continuum itself forms. A molecule at the same temperature as the background it is seen against gives almost no line. So a deep millimetre limit says little about OSSO in the cloud tops, and an ultraviolet or infrared measurement is the better test.

### B.6. The ultraviolet absorber: OSSO and ferric chloride against MESSENGER

MESSENGER's VIRS spectrometer recorded 960 spectra (214 to 1053 nm) during its second Venus flyby on 5 June 2007. They are public at the [PDS Geosciences Node](https://pds-geosciences.wustl.edu/missions/messenger/mascs.htm). I converted the radiances to reflectance with the TSIS-1 solar spectrum ([LASP LISIRD](https://lasp.colorado.edu/lisird/)) and kept 256 dayside footprints. OSSO cross-sections are the calculated ones in the [MPI-Mainz atlas](https://www.uv-vis-spectral-atlas-mainz.org/) (cis peaks at 340 nm, trans at 380 nm). No laboratory spectrum exists.

The cleanest target is the contrast spectrum: the colour pattern that varies from place to place across the disc (94.7% of all colour variance). Its shape is the absorber's shape, free of the solar spectrum and most calibration error (scripts in venus_uv_osso).

![Figure B8. OSSO against MESSENGER VIRS: reflectance, contrast spectrum fits, residuals and the columns implied](osso_uv_test.png)

- **OSSO as calculated does not fit.** It misses the absorption at 400 to 440 nm and bends the continuum at 470 to 560 nm. Its residual (rms 0.0099) is 2.4 times that of a single broad band at 370 nm with 110 nm width (0.0041).
- **OSSO with broader bands fits as well as anything.** Suppose both bands are 1.5 times wider than the calculation, which is plausible for a gas-phase calculation applied at 230 K. Then cis plus trans in about equal amounts gives rms 0.0036. Allowing the calculated band positions to be off by up to 0.4 eV gives 0.0026. So the spectrum's shape cannot exclude OSSO, and it cannot confirm it either. Any broad absorber centred near 370 nm fits. That is why ferric chloride and ferric sulfate are still in play.
- **The abundance is what fails.** The fit needs effective columns of about 1.5e16 (cis) and 2.3e16 (trans) per cm² along the light path. If the absorber sat above the cloud, it would need 5e15 and 7e15 per cm². These figures are lower bounds, because the absorber is mixed into the cloud. That is 25 to 100 times the photochemical prediction (about 2e14).
- **The two measurements meet.** The cis column the ultraviolet asks for sits right at the top of the ALMA ceiling (1e15 to 5e15). The trans half is invisible to radio. A deeper millimetre observation, at a time when cloud-top contrast is larger, could therefore test OSSO's cis share directly.
- **Infrared was not testable.** VIRS's near-infrared channel (850 to 1450 nm) has no predicted OSSO bands. OSSO's S=O stretching bands, near 8 to 9 µm, overlap SO2 and sulfuric acid aerosol. The Venus Express VIRTIS, SPICAV and VMC archives were open again on 15 December 2026 (no login needed). Appendix C.6 gives the next steps.

**Ferric chloride against the same spectra.** I tested the leading alternative, ferric chloride in sulfuric acid, with measured spectra released by [Egan et al. 2025a](https://doi.org/10.1021/acsearthspacechem.5c00132) ([data, CC BY 4.0](https://doi.org/10.5281/zenodo.15364165)). These cover:

- FeCl3 in hydrochloric acid at 1.5 to 12 M
- ferric sulfate in 73 to 80 wt% sulfuric acid
- a mixed sample in sulfuric acid

A scattering cloud does not darken linearly with absorber. In a deep cloud, the log reflectance falls roughly as the square root of the absorption. So I fitted every candidate twice (script 05). I held amounts positive and ran the fit over 300 to 700 nm.

![Figure B9. Ferric chloride, ferric sulfate, OSSO and the retrieved absorber fitted to the MESSENGER contrast spectrum under two cloud approximations](fecl3_uv_test.png)

- **Ferric sulfate alone cannot be the absorber.** Its absorption peaks near 220 to 290 nm, below the contrast band, and every fit sets it to zero.
- **Ferric chloride fits only under the deep-cloud approximation.** The best chloride spectra are the chloride part of the sulfuric acid sample and FeCl3 at about 4 M HCl. They give misfits of 0.0085 to 0.0089. That is close to the absorber Pérez-Hoyos retrieved from these same data (0.0070). In the linear approximation they fit about twice as badly (0.017 to 0.018). The dilute-chloride form (1.5 M HCl) fits poorly either way. Its absorption peaks too far to the blue, near 335 nm against the observed 360 to 390 nm.
- **OSSO wins or loses depending on the same choice.** As calculated, OSSO scores 0.0052 under the deep-cloud approximation, and with broadened bands it scores 0.0036 under the linear one.
- **So these spectra cannot rank OSSO against ferric chloride.** Even the absorber retrieved from MESSENGER itself only scores 0.007 to 0.011 here. So differences smaller than about 0.005 reflect the approximations, not the chemistry. A proper radiative-transfer fit, with the absorber placed at its true height in the cloud, is the step that would separate them. Chemistry distinguishes the candidates more cleanly. Ferric chloride's iron columns (3e16 to 5e16 per cm² along the light path) need a supply of iron to the cloud tops. OSSO's needed columns are 25 to 100 times what photochemistry makes.
- **A layered radiative-transfer fit tips the balance toward ferric chloride, weakly (script 13).** The bullets above use single-layer approximations. A two-stream model with stacked layers does better. Its layers are CO2 Rayleigh scattering, a haze, an upper cloud of optical depth 10 and a bright lower cloud. I placed the absorber in one layer at a time. I fitted the model to the mean MESSENGER spectrum from 300 to 700 nm.
  - Every ferric chloride spectrum fits better than calculated OSSO: 0.064 to 0.080 against 0.129 in ln I/F, where no absorber gives 0.187.
  - Every candidate fits best in the upper cloud (57 to 70 km). Placing it in the lower cloud fails (0.15 or worse), which fits an absorber at or just below the cloud tops.
  - The model limits the verdict. Even the absorber retrieved from MESSENGER itself only reaches 0.081, so much of the remaining misfit is the model's own continuum. OSSO's bands are calculated, not measured.
  - So this shifts the balance toward ferric chloride but does not settle it.

**Both candidates under cloud conditions.** I cannot run a laboratory here. So this step does what calculation and the literature allow, and writes the laboratory protocol for the rest (`venus_uv_osso/cloud_conditions/`, including `LAB_PROTOCOL.md`).

![Figure B10. Calculated OSSO cross sections at 0, 230 and 300 K against the spectra used before](osso_cloud_conditions.png)

- **OSSO at cloud temperatures (calculated).** The method is a nuclear-ensemble spectrum. I sampled 140 geometries per isomer from the thermally populated vibrational distribution at 0, 230 and 300 K. I computed excitations with CAM-B3LYP/aug-cc-pVDZ in PySCF. I anchored them to the best published vertical energies (CC3: cis 316 nm, trans 364 nm) from [Frandsen et al. 2016](https://doi.org/10.1002/2016GL070916).
  - Temperature barely matters. From 0 to 230 K the bands shift by only 1 to 2 nm and broaden by 0% to 5%. The peaks drop by 6% to 7%. Most of the width comes from zero-point motion, which is present at any temperature.
  - The physical bands are about as wide as the 0.6 eV Lorentzians assumed in 2016, but 1.6 times taller, with almost no red wing. At 400 nm (cis) and 450 nm (trans), the calculated cross section is 1e-5 and 3e-3 of the peak. A Lorentzian gives 0.12 and 0.18.
- **Refitting with the new spectra (script 14).** The layered model now gives OSSO a misfit of 0.089 at 230 K, against 0.129 before.
  - The improvement comes from the cis band position (316 nm from CC3 rather than about 340 nm), not from temperature. Temperature worsens the fit slightly. Anchored instead to the 2020 coupled-cluster positions, the same spectra give 0.147.
  - So OSSO's standing depends on a 0.2 eV uncertainty in its band position, which only a measured spectrum can settle.
  - Even at its best, OSSO still needs about 5e16 molecules per cm² of each isomer, about 250 times the photochemical column of 2e14. Ferric chloride in hydrochloric acid still fits better (0.064).
- **Ferric chloride does not survive in cloud acid, by the published chemistry.**
  - The only measurement of FeCl3 in concentrated sulfuric acid is [Egan, James and Plane 2025a](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376184/), at room temperature in 77 to 78 wt% acid. In it, chloride escapes as HCl. The chloride-dominated absorption decays over about 20 to 160 days, leaving sulfato complexes that absorb near 290 to 300 nm.
  - HCl solubility was measured at 76 to 89 wt% (Cupr 1928 and Coppadoro 1909, via the [E-AIM data page](https://www.aim.env.uea.ac.uk/aim/accent/h-so4-cl.htm)). I extrapolated it to 230 K and the 0.4 ppm of HCl at the cloud tops. At equilibrium, that leaves about 1e-9 to 5e-8 M of dissolved HCl against about 0.1 M of iron. So chloride per iron is below about 1e-5. This agrees with earlier estimates ([Rimmer et al. 2021](https://arxiv.org/pdf/2101.08582)).
  - FeCl4- dominates the spectrum that fits best, FeCl3 in 12.2 M HCl. That complex needs about 10 M of chloride. Its good fit is therefore weak evidence. Chloro complexes could persist only if they are resupplied faster than they decay.
  - Ferric sulfate in strong acid absorbs too far into the ultraviolet. Its tabulated shapes at 51 to 98 wt% ([Jiang et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10776003), [data](https://doi.org/10.7910/DVN/LQX7FT)) are the natural next input to the layered model.
  - I found no measurement of iron(III) in 85 to 98 wt% acid below room temperature.
- **What this leaves.** Neither leading candidate is both chemically sound and a good spectral match. OSSO fits only if its cis band sits near 316 nm, and even then it needs about 250 times too much material. Ferric chloride fits, but the chemistry says it should not last in the droplets. The protocol specifies the two measurements that would decide:
  - iron(III) in 75, 85 and 96 wt% acid at 230, 260 and 295 K, with chloride set by HCl pressure
  - gas-phase OSSO in a cold multipass cell at 200 to 260 K, with output in the format the layered model reads directly

### B.7. SPICAV below 320 nm: not testable with the public data

**What the reopened archives offer.** The SPICAV ultraviolet spectra (118 to 320 nm) cover the region below 320 nm. There, Egan and co-authors argue, ferric chloride absorption is being misread as SO2. That makes the ultraviolet, not the infrared, the sharpest public test. The VIRTIS infrared channels (1 to 5 µm) see the deep atmosphere through the nightside windows at 1.74 and 2.3 µm. Those windows measure CO, OCS, H2O and SO2 at 30 to 40 km, plus particle size and cloud opacity. But neither OSSO nor iron chloride has a usable band there. OSSO's S=O stretches lie near 8 to 9 µm, outside VIRTIS, and their first overtone falls near 4.3 µm, inside the saturated CO2 band.

I downloaded 46 dayside nadir observations from 2006 and 2007 from the [PSA archive](https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/SPICAV/). The public product is level 1A: dark-corrected detector counts with no wavelength or brightness calibration. I derived a wavelength scale from solar absorption lines (2.5 nm resolution, consistent across orbits). With no brightness calibration, only changes within each orbit can be used, because dividing by the orbit mean cancels the Sun and the instrument. The plan had two steps (scripts 07 to 10):

1. Measure SO2 from its band structure at 285 to 312 nm.
2. Ask whether the smooth absorption there varies more than SO2 alone explains. Egan and co-authors' ferric chloride argument predicts that it does.

![Figure B11. SPICAV null tests: SO2 band fits with shifted and mirrored templates, and the smooth tilt against fitted SO2](spicav_below320_test.png)

- **The SO2 band signal is barely above structured noise.** The fitted SO2 varies within orbits by about 5e16 per cm², seven times the formal error. But deliberately wrong templates do nearly as well: shifted by 1.3 nm they give 70% to 100% of that, and mirrored 70%. There is a weak peak near the calibrated wavelength, so some real SO2 signal is probably present, but it cannot be cleanly separated.
- **The smooth tilt is an instrument effect.** The smooth darkening from 285 to 313 nm tracks the fitted SO2 tightly (r = −0.95) and in the opposite direction to SO2's own effect. The mirrored template gives the same correlation (r = −0.91), so this is a common mode in the detector data, not chemistry.
- **So the test needs calibrated spectra.** The decisive version needs two things. One is calibrated reflectance (the SPICAV team's higher-level products or their published SO2 maps). The other is a radiative-transfer fit that models SO2, ferric chloride and the cloud together. Without that, these public counts can neither support nor refute the claim that ferric chloride absorption below 320 nm is being read as SO2.

**Check against the SPICAV team's published SO2.** No derived SO2 maps or tables from SPICAV are public. [Marcq et al. 2020](https://www.sciencedirect.com/science/article/abs/pii/S0019103519302283) reprocessed 2006 to 2014 and [planned to deliver products to the PSA](https://meetingorganizer.copernicus.org/EPSC-DPS2019/EPSC-DPS2019-253-1.pdf). But the archive still holds only level 1A counts. A [new reanalysis was presented in 2026](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-549.html). The comparison therefore uses the values printed in [Marcq et al. 2011](https://www.issibern.ch/teams/venusso2/multimedia/pdf/Marcq_Icarus_11.pdf) and [Marcq et al. 2013](https://www.issibern.ch/teams/venusso2/multimedia/pdf/Marcq_13.pdf). These give about 10 µm-atm (5 to 50) at low latitudes, falling to below 5 poleward of about 25°. Fifteen of the 19 orbits in the 2011 paper are in this sample (scripts 11 and 12).

![Figure B12. Fitted SO2 against the published latitude trend, with null templates](spicav_marcq_compare.png)

- **The fit gets the latitude trend backwards.** Because I remove the orbit mean, I can compare only the change with latitude inside each orbit. Poleward of 25°, the published data imply a fall of about 0.1 to 0.3 µm-atm per degree. The fit gives a rise of 0.03 ± 0.006 per degree.
- **Wrong templates give the same answer.** Mirrored and shifted templates also show a poleward rise of 0.01 to 0.03. So the trend comes from the instrument or the viewing geometry, not from SO2.
- **What this settles.** The public level 1A counts cannot reproduce even the best-established SO2 pattern on Venus. That confirms that the below-320 nm question needs the team's calibrated products. The alternative is a request to the team for their SO2 and reflectance along these 15 shared orbits.

**Akatsuki 283 nm against 365 nm: the SO2 band darkens where the absorber does (folder akatsuki_uvi).** I compared 14 calibrated image pairs from December 2015 to June 2021, each taken 3 to 4 minutes apart, from JAXA's [DARTS archive](https://data.darts.isas.jaxa.jp/pub/pds3/vco-v-uvi-3-cdr-v1.0/).
- In 12 of the 14 pairs the cloud-top contrasts at the two wavelengths correlate strongly (r 0.64 to 0.94, median 0.80). The 283 nm contrast is about 1.2 times the 365 nm one.
- The ratio of 283 to 365 nm brightness is lowest at the equator (0.56). It rises to 0.63 to 0.66 at 45° to 55° in both hemispheres.
- If SO2 alone darkened 283 nm and were spread smoothly, the two bands would not track feature by feature. So either low-latitude upwelling lifts SO2 together with the absorber, or part of the 283 nm darkening is the absorber itself. The second is what the ferric chloride argument predicts.
- Two wavelengths cannot separate these. That needs SO2 measured on its own, which is the SPICAV request in Appendix C.6.2.

### B.8. Venus Express radio occultations: acid vapor below the clouds

Radio occultation is the one open dataset that reaches inside the cloud layer. As Venus Express passed behind the planet, its radio signal grazed the atmosphere on the way to Earth. The bending of the ray gives density, pressure and temperature. The loss of power gives absorption, mostly from CO2, SO2 and sulfuric acid vapor. I processed two sets of recordings from scratch (scripts and notes in `venus_express_occultation/`):

- five 2007 passes recorded open loop by NASA's Deep Space Network (0102, 0112, 0114, 0117 and 0123).
- 241 closed-loop passes from ESA's New Norcia station: 3 January 2007, plus every 2008 to 2012 pass whose ray crosses 60°N or higher.

**Method.**

- I tracked the X-band (8.4 GHz) carrier and checked it against each station's own Doppler record (agreement 0.02 Hz).
- All passes were one-way: the spacecraft's oscillator set the frequency.
- An Abel inversion turned bending angles into refractivity. Hydrostatic balance then gave pressure and temperature.
- I computed ray defocusing from the same geometry and divided it out of the received power. What remains is the absorption.
- I evaluated CO2 absorption on each profile's own temperature, because it scales roughly as temperature to the minus fifth power.
- I fixed SO2 for each profile at 51 to 54 km, where vapor should be near zero, and held it constant below. The VeRa team does the same.

The result is the vapor needed to explain the absorption that remains.

![Figure B13. Retrieved temperature, X-band absorption, and the two-band test for five Venus Express passes](vex_multipass_bending_v2.png)

**Results.**

- **The polar cloud base is 20 to 30 K colder than the standard model.** At 1.07 bar the polar profiles give 318 to 333 K, against 351 K in the VIRA reference atmosphere. This holds in 2007 and in 2008 to 2012 alike. It matches the VeRa team's equator-to-pole contrast of about 30 K at 1 bar ([Tellmann et al. 2009, ESA summary](https://sci.esa.int/web/venus-express/-/47293-tellmann-s-et-al)). On the polar passes the colder base raises modelled CO2 absorption by 1.3 to 1.6 times.
- **Below about 1.5 bar there is absorption beyond CO2 and SO2: sulfuric acid vapor at a few ppm.** Above 1.5 bar every profile agrees with CO2 plus SO2 within the ±1.5 dB defocusing uncertainty. In 2007 the vapor peak at 2 to 3 bar (roughly 45 to 40 km) was:

  | Pass | Latitude | Vapor peak (each about ±1 to 2 ppm) |
  |---|---|---|
  | 0112, 0114, 0117 ingress (open loop) | South polar | 0.5 to 1.6 ppm |
  | Same passes, egress | 87°N | About 0 (pointing correction overshoots) |
  | 0123 (open loop) | 49°S, 83°N | 2 to 5.5 ppm |
  | 0102 egress (open loop) | 77°N | 5 to 7 ppm |
  | 3 January 2007 ingress (closed loop) | 86°N | 0.2 to 1.3 ppm |
  | 3 January 2007 egress (closed loop) | 69°S | 3.0 ppm |

  Four of the open-loop passes fell in the 2007 quadrature period. Venus Express then used its small HGA2 antenna and did not slew to follow the bent ray. That costs 1.5 to 4 dB at 2 to 3 bar (Oschlisniok thesis, sections 3.1 and 6.3). I removed that loss with a simple beam model, which seems to overcorrect by 1 to 2 dB near the north pole. The 3 January pass used the main antenna with limb-tracking slews and needs no correction. It reproduces the thesis's worked example (defocusing 15.5 dB near 42 km).
- **North polar vapor rose about threefold from 2007 to 2009 to 2012.** Polar values (75°N and up), vapor peak at 2.6 to 3.0 bar:

  | Period | Vapor peak (median) | Profiles |
  |---|---|---|
  | 3 January 2007 | 1.2 ppm | 1 |
  | January to July 2008, main antenna | 4.3 ppm | 25 |
  | Late 2008 to 2012, main antenna | 6.4 ppm (middle half 5.1 to 8.0) | 54 |
  | All 2008 to 2012 polar | 5.3 ppm (middle half 4.1 to 7.5) | 86 |

  Season medians run from 2.4 ppm (February 2008) to 6.4 ppm (February 2011). The VeRa team reports the same rise: its north polar vapor column more than doubles from 2007 to late 2008 to 2012 ([Oschlisniok thesis](https://kups.ub.uni-koeln.de/20750/1/Dissertation_Oschlisniok.pdf)).

![Figure B14. North polar vapor below the clouds, 2008 to 2012, against the thesis means, and cloud-base temperature by latitude](vex_ifms_northpolar_2008_2012.png)

- **Same method, same altitude: within about 10% of the VeRa team.** As local values, late 2008 to 2012 gives medians of 1.1, 2.3, 4.1 and 5.9 ppm at 48, 47, 46 and 45 km. The thesis mean profile (its Figure 7.14b) gives about 1.0, 2.2, 4.0 and 6.3 ppm. My absorption formulas agree with the thesis's equations 4.20a, b and e to within a few percent.
- **The thesis's 10 ppm peak at 43 km cannot be tested with closed-loop data.** The closed loop loses lock at a median 45 km. Only 3 of 88 profiles reach 43 km. Wetter profiles also lose lock higher up (Spearman +0.53, n 69), so the deepest profiles are biased dry. That is why the peak values in the table above sit below the thesis peak.
- **SO2 at 51 to 54 km comes out lower than below the clouds.** The retrieval gives a median of 49 ppm (middle half 16 to 96) for late 2008 to 2012 and 30 ppm for early 2008. The thesis treats 150 to 180 ppm as upper limits. The known SO2 depletion through the clouds would predict a lower value at the cloud base. But the retrieval assumes zero vapor at that level, so this is a weak constraint. Fixing SO2 at 150 ppm instead lowers the vapor by 0.5 to 1 ppm.
- **Vapor and SO2 could not be separated with two frequencies.** Vapor absorbs S band (2.3 GHz) about 0.26 times as strongly as X. SO2 and CO2 absorb it only about 0.07 times as strongly. So in principle the ratio could split them. In practice three problems blocked it:
  - On the quadrature passes the S signal came through an antenna pointed away from Earth, so its strength follows an unknown off-axis pattern.
  - On 3 January the S carrier was only 8 dB above noise.
  - On the one usable pass (0112), a defocusing error δ enters the vapor estimate as about 4.8δ.

  The VeRa team's own 2006 two-frequency comparisons likewise found no measurable SO2 contribution below the clouds.

![Figure B15. Local vapor profiles from the closed-loop passes against the thesis open-loop means, and the censoring of wetter profiles](vex_offset_thesis.png)

**Limits.**

- This work is independent of the VeRa team. I compared it with their published summaries, not their individual profiles.
- Absolute absorption carries a ±1.5 dB defocusing systematic that grows with depth.
- The vapor laboratory coefficients come from the literature as coded.
- I modelled the HGA2 pointing loss with a Gaussian beam and the bending angle, not the spacecraft's actual attitude. Seven HGA2 polar profiles from 2011 and 2012 read low (0.2 to 3.8 ppm), consistent with overcorrection.
- The thesis's spacecraft distance for 3 January (8647 km) is the position when the signal arrived at Earth. When the signal left, 13.4 minutes earlier, the spacecraft was about 2000 km from the ray's closest point. That distance sets the defocusing and reproduces the thesis's 15 dB.

**What this means for the life question.** The chemistry here is sulfuric acid evaporating as droplets fall into hotter air. It sits at a few ppm and varies by a factor of 2 to 3 with place and year. Above it, the cloud base temperature varies by tens of kelvin with latitude. None of it is a biosignature, and none of it reaches the ppb levels at which phosphine or ammonia are discussed. Its value is as context. Any in-cloud chemical anomaly must be judged against an acid vapor and SO2 background that is patchy and changes from year to year.

**Akatsuki extends the radio record to 2024, at X band only.** JAXA's archive ([DARTS](https://data.darts.isas.jaxa.jp/pub/pds3/vco-v-rs-5-occ-v1.0/)) holds 137 Akatsuki occultation profiles from March 2016 to April 2024. All are public. They carry temperature and pressure. But the signal-level column is empty in every processed file, so the archive provides no absorption profile. I rebuilt absorption from the raw signal level and the bending geometry, using the same defocusing correction as for Venus Express (folder akatsuki_rs).
- 69 of 99 rebuilt profiles pass the check of near-zero absorption at 65 to 80 km.
- At 48 to 51 km, the limb absorption is 3.2 dB at low latitudes, 2.5 dB at mid latitudes and 1.3 dB near the poles. The polar value matches Venus Express 0112 (1.4 dB in the same bin).
- I ran the Venus Express absorption model on each profile's own temperatures. CO2 and SO2 explain only about 2 of the 3 to 4 dB. The rest needs a sub-cloud acid vapor peak of about 23 ppm at low latitudes (16 to 84%: 13 to 40). Mid latitudes need 16 ppm, and the poles need near zero (only 4 profiles).
- Akatsuki has no S band, so vapor cannot be separated from SO2 the way it was for Venus Express. The bins lie above the assumed vapor peak, so these figures depend on the assumed shape. Read them as "several times more vapor at low latitudes than at the poles", not as precise ppm.
- There is no clear trend from 2016 to 2022. The 2023 values are higher, but they rest on 2 to 5 profiles.

### B.9. SOIR solar occultations: no organic C-H band in the upper haze

**The question.** Suppose the haze droplets above the clouds carried organic matter. Its C-H stretch bands (2850 to 2960 cm⁻¹, near 3.4 µm) would add absorption on top of the sulfuric acid. SOIR, the infrared channel of SPICAV on Venus Express, measured the Sun through the limb at 65 to 110 km in narrow diffraction orders. Order 130 sits on the strongest band (CH2 at 2924 cm⁻¹). The level 3 transmittances are public at the [PSA archive](https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/SPICAV-SOIR/). I downloaded every occultation (255 of the 762) that recorded an order from 127 to 136: 1,019 order files (scripts and notes in `venus_express_soir/`).

**Method.**

- In each spectrum, I clipped gas lines and fitted a smooth continuum. The order mean of that continuum gives the aerosol extinction.
- The acid model uses Mie scattering by lognormal droplets of 75% acid. Optical constants are from [Palmer and Williams 1975](https://lweb.cfa.harvard.edu/hitran/HITRAN2012/Aerosols/ascii/single_files/). The model mixes in the neighbouring orders through the instrument's measured filter passband, about 24 cm⁻¹ wide.
- Organics enter the model as a volume fraction f of liquid alkane, with dispersion-consistent C-H bands. Their strengths are an estimate, about k 0.26 at 2924 cm⁻¹ for pure material.
- I then predicted each order from the other orders of the same occultation and altitude with acid alone, and compared the prediction with the measurement. A C-H band would make orders 128 to 132 sit above a smooth baseline drawn through the other orders.

![Figure B16. SOIR C-H test: held-out order residuals, wide-range failure of a one-mode acid model, fitted f by altitude, injection and recovery](soir_ch_test.png)

- **No C-H excess.** In 72 occultations with orders 124 to 137, the on-band orders sit 3.2 ± 1.9% *below* the baseline, not above. An organic fraction f = 0.10 would put them about 2.6% above it, and order 130 about 4.6% above.
- **Upper limit.** As an organic fraction, the result is f = −0.09 (bootstrap 95% range −0.21 to 0.00). Holding the droplet size at 0.15, 0.3 or 1 µm, or using 84.5% acid, gives f between −0.11 and −0.05. The most permissive variant (1 µm droplets) gives f below 0.015 at 95%.
- **The injection test validates the method.** Organics injected into the real data at f = 0.02 to 0.2 come back with a slope of 0.93 to 0.98.
- **The on-band deficit is not an acid-temperature or particle-size effect.** The first fit used room-temperature acid constants and one droplet size. So I refitted with laboratory constants for cold acid and with a two-size haze (scripts in the same folder: `run_cold.sh`):
  - Cold acid: [Myhre et al. 2003](https://www.cfa.harvard.edu/hitran/HITRAN2012/Aerosols/papers/myhre_h2so4_2003.pdf) 76% at 203, 213 and 233 K. [Tisdale et al. 1998](https://www.cfa.harvard.edu/hitran/HITRAN2012/Aerosols/papers/tisdale_h2so4_1998.pdf) 80% at 215 K. [Niedziela et al. 1999](https://www.cfa.harvard.edu/hitran/HITRAN2012/Aerosols/papers/niedziela_h2so4_1999.pdf) 72% at 220 K. Data are from the [HITRAN aerosol archive](https://lweb.cfa.harvard.edu/hitran/HITRAN2012/Aerosols/ascii/).
  - Two-size haze: modes of 0.2 and 0.8 µm (also 0.15 and 0.6, and 0.25 and 1.0). The larger mode supplies 30%, 60% or 90% of the extinction, or a free share.

  Cold acid absorbs about a third more strongly near 2900 cm⁻¹ than the room-temperature data (absorption index 0.21 against 0.16). Its band also falls off faster above 2900 cm⁻¹. The two-size model removes the smooth slope that one size leaves across orders 124 to 137.

  Yet in all 11 variants with 72 occultations, the on-band orders still sit 1.7% to 3.6% below the baseline, each ±1.4%. The deficit is the same at 65 to 80, 80 to 95 and 95 to 110 km. It is the same at high and low latitude, and on both detector halves. The organic share comes out at −0.13 to −0.05, and its 95% upper limit is at most 0.011 in every variant.

  ![Figure B17. SOIR C-H test refitted with cold acid (Myhre 76%, 213 K) and a two-size haze](soir_ch_test_cold.png)

- **What the deficit is remains open, and that sets the honest limit.** The deficit is uniform with altitude, latitude and detector half. That looks more like an order-dependent instrument effect than chemistry. The obvious suspect was the filter's leakage of neighbouring orders, which the model takes from the calibration file.
  - **A direct test rules out leakage as modelled.** Multiplying the side-order weights by 0.25, 0.5, 2 and 4 leaves the on-band excess at -2.9% every time (±1.3% to ±1.4%, 72 occultations). The C-H orders' neighbours carry much the same acid continuum. So moving light between orders barely changes the band contrast.
  - **A second check failed to give an answer.** Fitting gas-line "ghosts" from neighbouring orders gave leakage scales from 0.2 to 2.7 between occultations. The HCl line spacing (about 20 cm⁻¹) is nearly equal to the order spacing (22.4 cm⁻¹). So a pixel's own lines and its ghosts coincide and cannot be separated.
  - **The absolute calibration checks out where the team published numbers.** My extinction near 3.0 µm (orders 148 to 150) is 4.2e-3 per km at 80 km near the equator. It is about ten times lower at the poles, with slant opacity reaching 1 at 83 and 71 km. [Wilquet et al. 2012](https://www.issibern.ch/teams/venusso2/multimedia/pdf/Wilquet_12.pdf) give 1.3e-3 to 5.5e-3 per km, at least ten times lower at the poles, and 82 and 73 km. The team published no aerosol values at 3.4 µm.

  What remains is an order-dependent error outside the passband model. Candidates include the calibration of the order's own transmittance or the pixel-to-wavenumber scale at these orders. Formally, the organic volume fraction is below about 1% (95%). The remaining loophole is narrow but real. Suppose an unidentified 4% to 6% depression at exactly the C-H orders were cancelling a real band. Then f could still reach about 0.1 to 0.2. Neither cold-acid physics nor particle size can supply that depression.
- **Across the full range the two-size model helps but is not enough.** Over 2,400 to 4,400 cm⁻¹, a one-size room-temperature acid model misses orders by 20% to more than a factor of 2. With cold acid and two sizes, most orders fall within about 40%. But the pattern is still structured:
  - orders 121 to 133 run low.
  - orders 145 to 156 run high.
  - a few orders near 3,300 to 3,700 cm⁻¹ still miss by a factor of 1.6 to 9.

  The two-size haze follows the SOIR team's own finding of two particle modes in the upper haze ([Wilquet et al. 2009](https://www.issibern.ch/teams/venusso2/multimedia/pdf/Wilquet_SOIR_aerosols_JGR2008JE003186.pdf), [Wilquet et al. 2012](https://hal.archives-ouvertes.fr/hal-00640422)). The wide sets still cannot fit an organic share. It runs to the fit's bounds, and injected organics do not come back. So the test stays on nearby orders.

**What this means for the life question.** The haze at 65 to 110 km is not a reservoir of hydrocarbon-like organic matter at the percent level. It is not evidence about the temperate cloud layer at 48 to 60 km, which SOIR never sees. It also says nothing about polar or highly sulfonated organics, whose C-H bands are weaker. It does set a first number on organic carbon in the haze droplets. A mission nephelometer or aerosol mass spectrometer would need to beat that number inside the clouds.

### B.10. JCMT phosphine, 2017 to 2025: a pre-registered test finds no line

I tested every public JCMT spectrum taken for phosphine. I fixed and published all analysis choices before I downloaded any spectrum. The pre-registration ([`PREREGISTRATION.md`](https://github.com/ThatMrE/venus-upper-atmo/blob/claude/venus-analyses/jcmt_phosphine/PREREGISTRATION.md), commit f06a7ff) fixed:

- the data.
- the 15 baseline recipes (polynomial orders 1 to 12, line half-widths 2.5 to 8 km/s).
- the statistic (the largest absorption signal-to-noise over the recipes).
- the line-free comparison positions.
- the one-sided threshold (p ≤ 0.01).
- a blinding rule.

I wrote the code with the phosphine window masked, froze it in a second commit (cb7fba6), and then unblinded once. The notes list five deviations, all decided while blinded. The most important: the files' primary velocity keyword is wrong by up to 47 km/s. The alternate keyword reproduces the receiver tuning exactly, so I used it instead. Scripts, results and notes are in `jcmt_phosphine/`.

The data are 692 pipeline-reduced spectra from CADC:

- the 2017 discovery set (8 of the 11 observations the paper used, since the other 3 have no reduced product).
- the 2020 follow-up.
- the February 2022 and May to September 2023 large-programme campaigns.
- the April 2025 run.

![Figure B18. Pre-registered JCMT phosphine test: residual at the phosphine position and the same statistic at line-free positions](jcmt_preregistered_test.png)

| Campaign | Observations | One-sided p | Depth at the phosphine position | Sensitivity of the positive control (5 km/s line) |
|---|---|---|---|---|
| 2017 (discovery set) | 8 | 1.00 | −47 ± 9 mK (emission sign) | 0.34 K |
| 2020 | 20 | 0.09 | −45 ± 11 mK (emission sign) | 0.82 K |
| Feb 2022 | 227 | 0.45 | +92 ± 17 mK (line-to-continuum 5e-4) | 0.82 K |
| May to Sep 2023 | 257 | 0.55 | −1.4 ± 1.3 mK | 0.014 K (line-to-continuum 8e-5) |
| Apr 2025 | 109 | 0.24 | +93 ± 15 mK (line-to-continuum 5e-4) | 0.59 K |

- **No campaign meets the detection rule.** The 2017 discovery data show no absorption at all under the fixed recipes. Every recipe gives an emission-signed residual at the phosphine position. This is not an exact rerun of the paper, whose reduction differed and used three more observations.
- **The 2022 and 2025 dips are baseline ripple by the pre-registered measure.** Both show an absorption-signed dip of about 90 mK, repeated night after night. But it is one trough in a ±150 mK ripple with a period of 30 to 40 km/s. Line-free positions give statistics as large or larger. Repetition from night to night does not argue for a real line. The receiver did not track Venus, so ripple stays at a fixed sky frequency. Venus's velocity changed by only 4.5 and 1.8 km/s over these runs.
- **The 2023 campaign is the strongest test, and it is empty.** Its 257 spectra have the cleanest baselines. Over the campaign, Venus's velocity swings by 26 km/s, which smears instrument ripple relative to a line fixed on Venus. At the phosphine position the residual is −1.4 ± 1.3 mK. The test would have recovered a disc-wide line of 5 km/s width at 14 mK (line-to-continuum 8e-5). A line as deep as the 2022 and 2025 dips (5e-4) would have stood about six times above that. So either those dips are ripple, as the surrogate test says, or the absorber was absent through May to September 2023.
- **What it does not test.** The recipes look for lines up to 16 km/s wide. The team's in-cloud "0.3 ppm" rests on broad line wings. This test does not reach those wings, and polynomial baselines model them most easily. The pipeline products also arrive with baselines already removed. The July 2026 campaign is not yet public.

### B.11. Deep SO2 and water since 2011: the infrared and radio routes fail their own checks

**Why.** Tests of the SO2 sink need SO2 and water at 30 to 45 km for years after 2010. The only published value from that period is 160 ± 8 ppm SO2 from IRTF iSHELL on 2019-01-03 ([Marcq et al. 2021](https://doi.org/10.1051/0004-6361/202140837)). I registered each route below, with its decision rule, before I ran it (`organics_lines/PREREGISTRATION.md`, Amendments 16 to 20). Amendment 20 is the exception: I wrote it after Amendment 19 failed, so it is post hoc.

**iSHELL, 2019-01-03.** I reduced the public frames myself (27 orders, resolving power about 21,500, wavelength scale tied to 150 telluric lines within 0.03 cm⁻¹). Before any other night, the model had to recover SO2 within 25% of 160 ppm (and within 2σ) and CO within 15% of 27.7 ppm from this night. A scattered-light term also had to stay below 0.5.

| Model | Scattered light | SO2 | CO | Verdict |
|---|---|---|---|---|
| No cloud scattering (Amendment 17, registered) | 0.66 | not fitted | at its 200 ppm bound | Fails the scattered-light limit |
| My two-stream scattering code (Amendment 19, registered) | 0.31 | 0 ppm | 33.4 ppm (+21%) | Fails |
| Plus published CO2 far wings (Amendment 20, post hoc) | 0.21 to 0.23 | 0 ppm | 22.6 ppm (−18%) | Fails |

The scattering code passes its own internal checks to about 1e-15. The far-wing line shape is the Perrin and Hartmann (1989) form that [Cotton et al. (2012)](https://arxiv.org/abs/1105.4406) used for this window. With it, CO moves from 7 to 34 ppm across the wing-strength error range, and fits to orders 4 to 8 and to orders 9 to 12 disagree. The fit asks for 3 to 12 times more smooth absorption than the published wings give. As registered, the iSHELL work stops here, and no iSHELL value is reported. My best guess is that the smooth absorption near 4,000 cm⁻¹ is still wrong, but I have not shown that.

**VIRTIS-H, January to June 2011.** The test compared SO2 and water band ratios in 2011 with 2006 and 2007, after a null test that 2006 and 2007 agree. The 2011 data have low enough noise (noise ratio 0.60). But the window radiances are only about 0.01 W m⁻² sr⁻¹ µm⁻¹, about 5% of single spectra are negative, and one bin's mean SO2 window signal is below zero. The registered log ratio is then undefined, and an undefined null test is not a pass. No 2011 value is reported. A post hoc check that drops those bins still fails by tens of sigma. Even the CO control ratio moves by up to 0.3 between years, and for water a shift of 0.2 means a factor of 13. Calibration offsets and changing observing conditions swamp the band ratios. [Marcq et al. (2023)](https://doi.org/10.1016/j.icarus.2023.115714) use a full retrieval per spectrum instead.

**Radio.** Water cannot be measured at 22 GHz: it changes the disc temperature by about 0.1%, 12 to 50 times below the registered threshold. SO2 can be. My radio model fits published VLA disc temperatures at 11.6 to 20 mm (Perley and Butler values as compiled by Dahal et al. 2023; reference SO2 from Butler et al. 2001 and Dahal et al. 2023; line data from the JPL catalogue, Pickett et al. 1998) with deep SO2 of 85 to 140 ppm (best fits over all nuisance cases) and passes its registered validation. For 2021 VLA archive data, NRAO marks all four Venus blocks "Do Not Calibrate". I calibrated the 2021-09-10 block by hand in CASA (The CASA Team 2022) on the Perley and Butler (2017) flux scale (Amendment 18B). The phase calibrator J1337-1257 failed the registered check: four of 48 windows were more than 10% from a power law, with 5.6% rms scatter. A post hoc rerun without the 12.2 to 12.7 GHz satellite downlink windows (Amendment 18C) still left three windows over 10%. The epoch is not calibrated, no Venus brightness was computed from it, and I stopped the VLA test there. Deep SO2 after 2019 is not measured from public VLA data.

**Limits.** All three iSHELL models were judged on one night. The HITRAN line list (Gordon et al. 2022) lacks some CO2 hot bands. Code and outputs: `ishell/`, `virtis/`, `so2_budget/`. Notes: `lnms_deconvolution/NOTES.md`.

### B.12. Where does the SO2 go?

**The puzzle.** Below the clouds the air holds about 130 ppm of SO2. Above them it holds less than 1 ppm. Sunlight-driven gas chemistry alone leaves about 100 ppm at 70 km in my model, so something inside the clouds removes it. I tested the possible routes one at a time (registered Amendments 10A, 15 and 16D, plus post hoc budgets, in `so2_budget/` and `lnms_deconvolution/NOTES.md`).

**1. Things that fall in or blow in are far too scarce.** Iron from meteors, salts in dust, and sulfur particles can each remove at most 1/10,000 to 1/1,000,000 of the SO2 that disappears. SO2 also dissolves too poorly in the acid droplets.

**2. Oxygen made by sunlight is not enough.** Sunlight splits carbon dioxide into oxygen and carbon monoxide. That oxygen could turn SO2 into sulfuric acid. But every oxygen atom made this way leaves one carbon monoxide molecule behind. Carbon monoxide rises only 10 to 20 ppm through the clouds, so this route explains at most 10% to 15% of the loss. A slower-mixing model that lets oxygen do the job leaves 10 to 10,000 times more oxygen above the clouds than is observed.

**3. The clouds are too dry for routes that use water.** Any route that uses water can remove only as much SO2 as there is water to spend. Turning SO2 into sulfuric acid uses one water molecule per SO2, so it can remove at most 21% to 54% of it. In my one-column model, a sunlight-driven sulfur cycle (including one that life might run) and ammonium salts both dry the layer at 60 to 65 km to below 0.01 ppm of water. Measurements there give 1 to 20 ppm. So both are disfavoured, but this conclusion depends on the model.

**4. What is left: storing SO2 without water.** A solid that binds SO2, falls out of the clouds and releases it again lower down survives every test I could run. It would need to fall at about 0.7 to 2.1 kg per square metre per year, which is close to what the large cloud particles carry (0.6 to 3.2). I then checked named solids against four registered criteria (Section 5.5). Every named solid failed except elemental sulfur.

**5. What cannot be tested yet.** Two registered tests need SO2 and water below the clouds for more years than are published. My attempts to add those years failed their own checks (Appendix B.11). The radio route from the Very Large Array is closed for public data: the 2021 blocks are not calibrated by NRAO, and my own calibration failed its check.

**Bottom line.** SO2 is most likely stored as a solid, not burnt by oxygen or used up with water, and elemental sulfur is the only known candidate. A lab rate for carbon monoxide turning SO2 into sulfur in strong acid would test this directly.

### B.13. Can formaldehyde supply the dyes? (registered, Amendment 21)

**The question.** [Spacek et al. 2024](https://doi.org/10.1021/acsearthspacechem.3c00261) modelled formaldehyde made by sunlight near the cloud tops. They found that 5.5 ppb of nitric oxide cuts it about 50 times, and that the droplets then hold about 0.14 mM of organic carbon. That is 1,000 to 4,600 times too little for the dyes ([Spacek et al. 2025, published 2026](https://arxiv.org/abs/2505.00880)). I asked what happens with no nitric oxide. Their code is not public, so I built a small model of the same chemistry and registered how I would check it before running it.

**The model.** Sunlight splits hydrogen sulfide. The freed hydrogen atoms turn carbon monoxide into HCO, and two HCO make formaldehyde. Nitric oxide and oxygen both remove HCO and hydrogen. I solved this at 60, 65 and 70 km over a grid of the unknowns: hydrogen sulfide (1 to 100 ppb), how fast sunlight splits it, oxygen (0 to 300 ppb) and chlorine.

**The check passed.** 12 of 120 grid points reproduce the published numbers: formaldehyde 1 to 50 parts per trillion, cut 28 to 93 times by nitric oxide (published: 50). Every passing point has 1 ppb of oxygen or less.

**Results.**
1. Oxygen, not nitric oxide, controls the supply. With 10 ppb of oxygen, removing nitric oxide raises formaldehyde only about 4 times. At 100 to 300 ppb, almost not at all.
2. With no nitric oxide, at the passing points, formaldehyde brings 5.6e9 to 9e11 carbon atoms per square centimetre per second into the droplets (two carbons per formaldehyde, as glycolic acid). The dyes need 4e8 to 7e9 if all of it becomes dye. By the registered rule the model supply passes, but only under the build-up assumption below.
3. That needs oxygen below 0.05 to 230 ppb, depending on the hydrogen sulfide; 0.4 to 80 ppb for 10 ppb of hydrogen sulfide. Oxygen at this height has never been measured. The limit just above it is 300 ppb, and photochemical models predict more.

**Why this differs from the published gap.** The 0.14 mM figure treats dissolved formaldehyde as staying in balance with the gas. The same paper shows that formaldehyde and carbon monoxide make glycolic acid, which lasts weeks even at 120 C. If formaldehyde were locked in that way for a droplet's life, the formaldehyde levels the paper reports would imply far more carbon in the droplets. This is an assumption, not a result. The lab evidence is for heated, concentrated mixtures. No one has measured how fast glycolic acid forms at 250 to 300 K from the tiny formaldehyde amounts in cloud droplets, and weeks of stability is shorter than the longest droplet lifetimes (up to a year).

**Limits.** This is my model, checked only against the effect of nitric oxide. The rate values are standard ones that I have not checked line by line, and the column is coarse with no vertical mixing. The model says nothing about the spectrum: heated formaldehyde and glycolic acid in acid give brown tar so far. A rough timing estimate from the published lab times also suggests colour may form too slowly at cloud-top temperatures (weeks to years, against droplet lifetimes of 1 month to 1 year). Files: `formaldehyde/hcho_no.py`, `lnms_deconvolution/NOTES.md`.

**Oxygen search (registered, Amendment 22).** Sunlight reflected from the cloud tops carries oxygen's A band at 762 nm. Venus's motion shifts its lines off Earth's. This is how the 300 ppb limit was set (Trauger and Lunine 1983). I fitted 17 archive spectra from ESPRESSO on the Very Large Telescope (2018-09-02 and 03, resolving power 190,000, 2.5 minutes in all) with Earth's oxygen (HITRAN; Gordon et al. 2022), the solar spectrum (Kurucz 2005) and Venus's oxygen together.
- The noise, measured by fitting Venus's oxygen at wrong velocities, is about 35 ppm. That is 12 times the photon noise, because leftover errors from Earth's oxygen lines dominate (Figure B20).
- No injected test signal reached the registered 5-sigma level, so the test failed validation. I report no value. My registered prediction of a 0.3 to 3 ppm limit was wrong.
- I changed two inputs before the validation run: the solar spectrum (the registered one contains Earth's oxygen band) and the line list (I added oxygen molecules that carry 18O and 17O). While fixing a bug I also saw the value at Venus's velocity. It was negative, which is not physical, and I do not use it. Details are in `lnms_deconvolution/NOTES.md`.
- Post hoc: even with perfect modelling these spectra would reach only about 6 ppm. The dye route needs 0.001 to 0.08 ppm. Ground spectra cannot reach that at any realistic exposure, because the data needed rise as the square of the precision. The oxygen that decides the dye supply has to be measured in the cloud.

![Figure B19. Carbon brought into the droplets by the formaldehyde route, with and without nitric oxide, against oxygen at 60 to 70 km, for two rates of hydrogen sulfide splitting. The grey band is what the dyes need if all the carbon becomes dye. The dashed line is the observed oxygen limit above 58 km.](fig_hcho_o2_no.png)

![Figure B20. Venus oxygen fitted at wrong velocities in 17 ESPRESSO spectra. The scatter sets the noise: the grey band is 2 sigma (about 70 ppm). The windows at Earth's and Venus's velocities are left blank; the value at Venus's velocity is not reported because validation failed. The dashed line is the 1983 limit.](fig_o2_null_scan.png)

## Appendix C. Literature review, gaps and next experiments

This appendix holds the joint conclusions in full, the review of published claims, the biology those claims would imply, Earth analogues, missions, and the full list of gaps.

### C.1. What the data analysis concludes

Taken together, the ten tests support five conclusions, listed from most to least certain. The SOIR test (Appendix B.9) adds a null result above the clouds: no organic C-H band in the upper-haze droplets. The organic volume fraction is formally below about 1%. That limit holds with cold-acid optical constants and a two-size haze.

1. **No reanalysed signal requires biology.** I could rerun three life-relevant claims on the data behind them: in-cloud phosphine, above-cloud phosphine and glycine. None survives as a detection. The first is not unique (hydrogen sulfide fits as well), and the other two are not in the data. The aerosol-pyrolysis test sharpens the first:
   - the ion at the P+ position is a real phosphorus ion that follows the outside gas.
   - below the clouds it is a fragment. In the clouds it acts as a parent ion at 22 eV and is too strong to be a phosphine fragment (chance about 0.005).
   - the gas released from trapped aerosol is hydrogen sulfide.
   - a background model over the whole descent shows that the modest 51.3 km mass-34 excess is not instrumental. It fits hydrogen sulfide better than phosphine because P+ is missing (a preference that fades within the instrument's own fragment-ratio uncertainty).

   A joint fit with this instrument's own fragment ratios finds the P+-position ion acting as a parent ion at 22 eV, not a phosphine fragment. *Confidence: high for the datasets tested.* A pre-registered test of all public JCMT phosphine spectra, 2017 to 2025, finds no narrow line in any campaign either (Appendix B.10). The most sensitive campaign (2023) excludes a disc-wide line deeper than about 8e-5 of the continuum. Broad line wings and the unreleased July 2026 data remain untested.

2. **The claims fail in the same way: significance quoted against noise that is not Gaussian.**
   - In the ALMA phosphine cube, the baseline ripple is correlated from channel to channel. So the naive signal-to-noise scatters by 3 to 12 with no line present, not by 1.
   - In the compact-array data, "3σ" features appear at 11% to 31% of line-free positions.
   - In the JCMT spectra, line-free positions show dips as large as those at the phosphine position in 2022 and 2025.
   - The ALMA surrogate test shows the same thing in another way. The phosphine position stands out only if the sign of the line is chosen in advance.
   - In the mass spectrometer, the phosphine assignment rests on three channels in which the two candidate ions are almost indistinguishable.

   In each case the fix is the same. Calibrate significance against line-free positions or surrogate spectra, and fix the analysis choices before looking. *Confidence: high.*

3. **Archive products hide scale factors that change abundances.**
   - The ALMA archive cube shows only 15% of a disc-wide line, so depths read from it understate a real absorption about 6.6 times.
   - The compact array filters out structure larger than about 16″ on a 24.5″ disc.
   - The public SPICAV counts have no brightness calibration and cannot reproduce the known SO2 latitude trend.
   - The radio closed loop loses lock above the altitude of peak vapor, and loses the wettest profiles first.
   - The JCMT reduced files carry a primary velocity keyword that is wrong by up to 47 km/s. That is enough to move a line out of any search window.

   Any abundance taken from an archive product needs an end-to-end injection test like the ones I ran here. *Confidence: high.*

4. **The ultraviolet absorber is narrowed, but no candidate is both a good spectral match and chemically sound.** A layered cloud model puts the absorber in the upper cloud, at or just below the cloud tops. Ferric sulfate alone is excluded: it absorbs too far into the ultraviolet. Ferric chloride gives the best fit, but the form that fits needs about 10 M chloride. The published chemistry says chloride leaves cloud acid as HCl within weeks to months. OSSO fits moderately well only if its cis band sits near 316 nm, and even then needs about 250 times the photochemical column. Cloud temperature barely changes OSSO's bands. So what limits the identification is laboratory data under cloud conditions, not more spectra of Venus. *Confidence: moderate.*

5. **The abiotic background varies.** Acid vapor below the clouds changes by a factor of 2 to 3 between places and years. The polar cloud base is 20 to 30 K colder than the standard model. The radio data also hint that SO2 at 51 to 54 km (median 30 to 49 ppm) is already well below its sub-cloud value. That is consistent with depletion starting at the cloud base. Akatsuki's 2016 to 2024 occultations (Appendix B.8) extend the record. They give about 23 ppm of vapor at low latitudes and close to none at the poles. Their polar absorption matches Venus Express. *Confidence: high for vapor and temperature. Low for the SO2 hint, which depends on assuming zero vapor at that level.*

**The single conclusion.** The open data contain no biosignature. They contain unexplained chemistry that is better constrained than before. The obstacle to progress is not a lack of data. It is calibration and degeneracy:

- two ions 0.01 amu apart.
- two absorbers with similar broad bands.
- two gases with similar microwave absorption.

Each needs a measurement designed to break that particular tie. Appendix C.6 covers those measurements.

### C.2. Sorting the signals: three are robust, none is a biosignature

Every molecular claim below comes from the literature, except where a row cites this report's own tests (Appendix B). The main source is the 2024 review by Petkowski and colleagues and the papers it tabulates. The pattern since 2023 is consistent. The discovery team added claims (a day and night phosphine cycle, ammonia, ppm-level in-cloud phosphine) without adding refereed evidence. Over the same period, the abiotic and instrumental side gained two substantive peer-reviewed results.

| Signal | Reported value and location | Status, December 2026 | Best abiotic or instrumental reading |
|---|---|---|---|
| SO2 depletion through the clouds | About 150 ppm below to sub-ppm above | **Robust** observation, mechanism unknown | Hydroxide or iron-sulfate salt chemistry (partial fit) |
| Unknown UV absorber | 320 to 400+ nm at cloud tops | **Robust**, unidentified | Ferric chloride in acid fits as well as OSSO in this report's MESSENGER test. Ferric sulfate alone does not fit |
| Droplet water activity | 0.004 or lower | **Robust** (models), argues against Earth-like life | Not applicable |
| Phosphine above the clouds | Claims about 1 to 20 ppb. Independent limits below 0.2 to 5 ppb | **Contested**, unconfirmed. This report finds no significant feature in the 2019 ALMA data | Mesospheric SO2 line plus baseline artefacts |
| Phosphine in the clouds | About 2 ppm at 51 km (LNMS). About 0.3 ppm at 55 km (preliminary) | **Tentative**, weakened in 2025. This report's fit allows 1% to 85% phosphine at mass 34. A real phosphorus ion sits at the P+ position in and below the clouds (not 15NO+, CF+ or SiH+), following the outside gas. Below the clouds it is a fragment (a P-O carrier there is not ruled out). In the clouds it is too strong for a phosphine fragment, with no sign of filament cracking. P-O carriers are disfavoured there unless they make no more PO+ than P+. Released aerosol gas is H2S, but the 51.3 km scan predates it | Hydrogen sulfide, or ions from pyrolysed phosphorus-bearing aerosol |
| Ammonia | 100 to 1,000 ppm (Venera 8). Unpublished radio claim. Below 6 ppb and 28.4 ppt above cloud | **Tentative** | Instrument artefact for Venera 8. None known for real NH3 |
| Glycine | About 1.6 ppb above the clouds (one 2020 ALMA preprint, 261.879 GHz) | **Not supported**: this report's rerun of the same data finds no line (SNR -0.2 to -3.4) | cis-OSSO line the windows were tuned to, 1 km/s away. Noise gives "3σ" at 11% to 31% of line-free positions |
| Hydrogen sulfide | 80 ppm (Venera 14) against limits of 2 to 40 ppm (Pioneer Venus) | **Tentative**, inconsistent | Isobaric interference |
| Phosphorus, chlorine, iron in particles | P comparable to S at 47 to 52 km (VeGa) | **Tentative** to probable, probes disagree | Meteoritic or volcanic input |
| In-cloud O2 | 44, 16 and 18 ppm against below 3 ppm above 58 km | **Contested** | O2 evolved from sulfate in the instrument |
| In-cloud water excess | 200 to 5,000 ppm (probes) against about 30 ppm (remote) | **Contested** | Hydrate water from pyrolysed aerosol |
| Mode 3 solid particles | Larger than 7 micron, 10 to 50 per cubic cm | **Contested** | Large acid droplets or salts |
| OSSO as the UV absorber | Proposed 2016 | **Unlikely** as the main absorber | Shape fits MESSENGER spectra about as well as ferric chloride (ranking flips with the cloud model). Needs 25 to 100 times the modelled column. At modelled abundance explains under 1% |
| Methane and hydrocarbons | About 1,000 to 6,000 ppm (LNMS) | **Effectively refuted** as atmospheric | Instrument contamination |

#### C.2.1. Phosphine: alive as a claim, unconfirmed as a detection

No independent team reproduced a phosphine detection. The independent reanalysis of the ALMA data found none, with a 3-sigma upper limit below 1 ppb. It attributed the single-dish feature to mesospheric SO2, whose line lies inside the phosphine feature ([Villanueva et al. 2021](https://arxiv.org/pdf/2010.14305)). SOFIA observations set a limit of 0.8 ppb for 75 to 110 km ([Cordiner et al. 2022](https://web3.arxiv.org/pdf/2210.13519)). The infrared limits (below 5 ppb from the ground, below 0.2 ppb from Venus Express) are known here through Villanueva's citation. I did not check them against the primary papers. Any narrow 1.1 mm absorption must also arise in the mesosphere, where phosphine's lifetime is short. Cloud-level lines would be too pressure-broadened ([Lincowski et al. 2021](https://arxiv.org/pdf/2101.09837)).

The discovery team answers each point:

- a roughly 5-sigma recovery after ALMA recalibration ([Greaves et al.](https://arxiv.org/pdf/2011.08176)).
- SO2 contamination below 10% ([Greaves et al.](https://arxiv.org/pdf/2108.08393)).
- a 5.7-sigma candidate in the same SOFIA data ([Greaves et al.](https://arxiv.org/pdf/2211.09852)).
- an "emerging picture" in which sunlight destroys the gas, so that morning-side views detect it and evening-side views do not ([Clements proceedings](https://arxiv.org/html/2409.13438v1)).

The decisive fact is what is and is not published. The JCMT-Venus programme (200 hours awarded, campaigns in 2022, 2023 and April to May 2025, a fifth approved for July 2026) promised papers in 2025. As of December 2026 its phosphine "re-detection" exists only in proceedings, talks, a press release and a September 2026 poster abstract. That abstract gives no abundance, significance or false-positive statistics ([EPSC2026-1119](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-1119.html), [RAS release](https://ras.ac.uk/news-and-press/research-highlights/life-venus-uk-probe-could-reveal-answer)). The programme's only refereed paper, accepted in November 2026, covers HDO and SO2 and does not mention phosphine ([Tang et al.](https://arxiv.org/abs/2611.18271)).

The preliminary "about 0.3 ppm at roughly 55 km" comes from broad line wings. It sits about two orders of magnitude above the independent limits. It also sits above a photochemical ceiling of 2 ppb at 50 to 60 km ([Petkowski et al. 2024a](https://arxiv.org/pdf/2401.04708)). And line wings are exactly where standing-wave baseline systematics are worst. The same proceedings quote 10 to 20 ppb above the clouds, while the 2024 review tabulates about 7 ppb. So even the claimed abundance is not stable across the team's own documents. This report's pre-registered test of every public JCMT phosphine spectrum (Appendix B.10) finds no narrow line in 2017, 2020, 2022, 2023 or 2025. The features at the phosphine position in 2022 and 2025 are as large elsewhere in the same spectra. The cleanest campaign, 2023, shows nothing.

The in-situ support also weakened. In 2025 the lead author of the LNMS phosphine reanalysis reinterpreted that dataset between about 51 and 48 km. The new reading is that thermal decomposition products of captured aerosol dominate it, not ambient gas ([EPSC-DPS2025-1089](https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-1089.html), [Cal Poly Pomona release](https://www.cpp.edu/news/content/2025/09/venus-cloud-aerosols-contain-reservoirs-of-water-and-iron/)). I found no paper that explicitly retracts the phosphine assignment. I did not read the 2025 paper's full text for this point, so the weakening is an inference. Phosphorus-bearing aerosol could supply the P+ ions without any gaseous phosphine. (I later read its full text for the hydrogen sulfide and P+ comparisons in Appendix B.1.) This report's test (Appendix B.1) does not support that route: the gas released from trapped aerosol carried no P+. The P+-position ion is real in and below the clouds and follows the outside gas. In the clouds it is stronger than a phosphine fragment would be. It also keeps its yield at 22 eV like a parent ion.

#### C.2.2. The 2025 aerosol reinterpretation deflates several "gas anomalies" at once

That same reanalysis is the most consequential recent shift. It infers lower-cloud aerosol of roughly 22% sulfuric acid, 16% ferric sulfate and 62% water by mass. Most of the water is bound in hydrates ([EPSC-DPS2025-1089](https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-1089.html)). If it holds, two anomalies change meaning. The tens-of-ppm oxygen and the high "contact method" water readings become oxygen and hydrate water evolved inside hot instrument inlets. That resolves their conflict with remote sensing.

Two cautions apply:

- The result depends on assumed decomposition stoichiometry and collection geometry. I found no independent test or rebuttal. At face value it also conflicts with the VeGa X-ray fluorescence finding of "little iron".
- 60% water bound in hydrates does not mean high water activity. Hydrate water is not biologically available liquid, so habitability headlines from this result deserve a discount.

The SO2 depletion survives all of this because it rests on remote sensing above and below the clouds. Gas-phase chemistry cannot explain it ([Petkowski et al. 2024a](https://arxiv.org/pdf/2401.04708)). The ultraviolet absorber is equally real and moved toward iron:

- ferric sulfate minerals plus dissolved ferric iron fit the spectrum ([Jiang et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10776003)).
- ferric chloride in sulfuric acid is "in good agreement" with observations ([Egan et al. 2025a](https://eprints.whiterose.ac.uk/id/eprint/229310/8/egan-et-al-2025-laboratory-measurements-of-ferric-chloride-%28fecl3%29-under-venusian-conditions.pdf)).
- 3D modelling puts OSSO three orders of magnitude too low. I know that last figure only through a search summary ([White Rose record](https://eprints.whiterose.ac.uk/id/eprint/222858)).

The microbial-pigment idea for the absorber is a spectral-similarity argument, neither supported nor excluded by data. Ammonia is in a similar position to phosphine but weaker. The 2024 Green Bank "tentative detection" and the 2025 "more evidence" statement remain conference and press claims. No citable source gives an abundance, altitude or significance. Ammonia's main appeal is explanatory, since it would fix several other anomalies at once.

### C.3. Back-calculating biology: three candidate biospheres of very different size

The useful way to test the hypothesis is to treat each signal as biological. Then solve for the flux, energy and biomass it requires. The exercise shows that the candidate biologies disagree with each other in scale. It also shows that energy is never the binding limit. The middle and lower clouds receive Earth-like photon fluxes: about 2,700 micromol per square metre per second at 400 to 700 nm, against 2,610 at Earth's surface. They also get about 87% less ultraviolet ([Mogul et al. 2021b](https://www.cpp.edu/faculty/rmogul/astrobio.2021.phototrophy-copy.pdf)). What runs short is electron donors, hydrogen and water.

| Signal treated as biological | Proposed process | Implied flux | Implied biomass | Why it struggles |
|---|---|---|---|---|
| Phosphine at about 1 ppb | Phosphate reduction by NADH or Fe-S class reductants (net energy-consuming) | About 1e7 to 1e8 molecules per cm2 per s, about 26 kg/s | At most 4e7 kg, about 1e-4 mg/m3 | No known enzyme anywhere. Detection contested |
| SO2 depletion via sulfur metabolism | Anoxygenic photosynthesis on H2S, or CO and H2 chemotrophy (about 240 kJ per mol SO2) | SO2 flux into clouds 2.7e13 per cm2 per s | Capped at 1e-5 to 1e-3 mg/m3 | Needs H2S or CO at 15 to 100 times observed levels |
| SO2, water, O2, NH3 and Mode 3 together | N2 fixation with water as reductant, neutralising droplets | 1.1e11 tonnes NH3 per year, 3e9 g/s | 8e15 g, roughly 0.1 mg/m3 | Costs 262 to 343 kJ per NH3. NH3 and O2 data are the weakest |
| UV absorber | Pigments or Fe-S proteins | Not derivable | 1e-3 to 1 mg/m3 equivalent | Iron chemistry fits without biology |

**Phosphine implies a tiny biosphere.** Holding 1 ppb needs about 26 kg per second planet-wide ([Bains et al. 2021a](https://arxiv.org/pdf/2009.06499)). An independent network gives about ten times less ([Rimmer et al. 2021](https://arxiv.org/pdf/2101.08582)). The corresponding biomass is at most about 4e7 kg ([Lingam and Loeb 2020](https://arxiv.org/pdf/2009.07835)). I used Bains's own range for the thermodynamic deficit (100 to 400 kJ per mol). My arithmetic puts the planet-wide power cost at only 0.08 to 0.3 MW, about 1e-11 of the visible light at the cloud base. Phosphine is cheap in energy terms. So the argument is entirely about whether the gas is there and whether any biochemistry would make it.

On the abiotic side, the two camps are far apart:
- Bains and colleagues find conventional routes short by 2 to 15 orders of magnitude. Lightning and meteoritic delivery are each about five orders short.
- Truong and Lunine argue that mantle phosphides, lofted by explosive volcanism, suffice with 0.03 to 1.5 cubic km per year of fine dust ([Truong and Lunine 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8307446/)).
- The rebuttal puts the required eruption volume at 21,600 cubic km per year or more ([Bains et al. 2022](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8851506/)).

That gap of four to six orders comes down to three measurable quantities: the phosphide fraction of mantle phosphorus, the explosivity of Venusian volcanism, and phosphine's lifetime.

**Sulfur metabolisms cannot be the SO2 sink.** Each of the three classic schemes reproduces the in-cloud SO2 drop only if it gets about 300 ppm of H2S or 300 to 400 ppm of CO. The observational ceilings sit near 5 ppm and 60 ppm. Within those limits, sulfur-metabolising biomass is capped at 1e-5 to 1e-3 mg per cubic metre. That is at least four orders of magnitude below Earth's aerial biosphere ([Jordan et al. 2022](https://ar5iv.labs.arxiv.org/html/2206.06414)). This is a mass-balance objection, not a free-energy one. I corrected the CO plus SO2 reaction to real cloud abundances, and it still releases roughly 170 kJ per mol. That figure comes from textbook formation energies that I did not re-verify, so treat it as indicative. Do not read Jordan's result as ruling out cloud life in general. Its critics accept it for the three modelled metabolisms and contest it beyond them ([Bains et al. 2024](https://arxiv.org/pdf/2306.07358)).

**The ammonia hypothesis explains the most and demands the most.** The proposal is biological nitrogen fixation with water as the electron donor (2 N2 + 10 H2O giving 4 NH4OH + 3 O2). It would:
- raise droplet pH to about -1 to 1,
- trap SO2 as ammonium sulfite,
- consume water and release O2,
- produce semi-solid Mode 3 salt slurries of 9 to 18 molar ammonium salts ([Bains et al. 2021b, PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC8719887)).

It requires 1.1e11 tonnes of ammonia per year and about 8e15 g of biomass. Volcanic ammonia is about 5e4 times too low, and lightning is negligible ([Bains et al. 2021b](https://arxiv.org/pdf/2112.10850)). My arithmetic from those figures gives a power demand of 5e13 to 7e13 W. That is about 0.7 to 1.0% of the 7.3e15 W of visible light at the cloud base, so only a phototroph could do it. Chemotrophy is capped two orders of magnitude lower, so the ammonia-makers could not live on the sulfur cycle.

The model also predicts only about 1 ppm of O2, twenty times below the readings it set out to explain. Its authors flag the risk of a conjunction fallacy, since each anomaly could have a separate cause. The abiotic competitor is hydroxide or oxide mineral dust that buffers droplets to pH about 1. It needs about 1e-13 mol per square cm per second of salt (about 20 tonnes per second), and nobody has shown a way to deliver it ([Rimmer et al. 2021](https://arxiv.org/pdf/2101.08582)). The two base fluxes do not compare like for like. The ammonia flux is about 450 times larger on a molar basis, because the papers assume different SO2 removal fluxes. The 2025 hydrated iron sulfate result, if it holds, supplies the kind of non-biological base and water reservoir the mineral model needs.

Stack the published estimates and you get a ladder that spans about nine orders of magnitude in mg per cubic metre:
- Aerosol mass loading allows 0.1 to 100, with a geometric maximum of about 14 for cells in particles ([Limaye et al. 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6150942/)).
- The ammonia model needs about 0.1.
- Sulfur metabolisers are capped at 1e-5 to 1e-3.
- Phosphine-makers need 1e-4 or less.

**A phosphine-only biosphere would be about 100,000 times smaller than the ammonia biosphere and invisible in SO2 or water.** So "the anomalies point to life" is not one hypothesis. It is several incompatible ones.

Any such biology also needs a way to persist. The only worked-out life cycle goes like this ([Seager et al. 2021a](https://arxiv.org/abs/2009.06474)):
1. Cells in droplets grow over months and settle.
2. They dry into spores of 0.2 to 1 micron, parked in the stagnant lower haze at 33 to 48 km.
3. Eddy diffusion returns them within about a year.

No estimate exists of the fraction of spores that survive a cycle. The model does make testable predictions: organics concentrated in the largest particles, sub-micron involatile cores in the lower haze, and measurable NOx, perchlorate and Mode 3 pH.

### C.4. Earth has an organism for nearly every metabolite and none for the conditions

I cross-referenced the candidate metabolites against terrestrial biology, and the result is lopsided. The chemistry is familiar. The habitat is not. Every organism below is an analogue for a single variable. Nothing I found shows any Earth organism surviving, let alone growing, in Venus-strength sulfuric acid.

| Venus metabolite or stressor | Closest Earth organism | Pathway status and measured limit | Shortfall against the clouds |
|---|---|---|---|
| Phosphine production | Unidentified anaerobes (sludge, wetlands, guts, penguin guano) | **No enzyme or gene known**. Strictly anoxic, reduced niches | Venus clouds are oxidising, acidic and dry: the opposite redox setting |
| Reduced phosphorus energy metabolism | *Desulfotignum phosphitoxidans* | Established (ptx-ptd genes). Oxidises phosphite, neutral pH | Consumes reduced phosphorus instead of making it |
| Ammonia as acid shield | *Helicobacter pylori* | Established (urease plus UreI channel). Survives hours at pH 1, does not grow | About 11 to 12 orders of acidity short |
| Iron and sulfur oxidation, CO2 and N2 fixation | *Acidithiobacillus ferrooxidans* | Established. Grows at pH 1 to 2 | About 12 orders of acidity short |
| Lowest pH with growth | *Picrophilus oshimae* and *P. torridus* | Optimum pH 0.7, growth near pH 0 | About 11 orders against Hammett acidity near -11 |
| Most acid-tolerant phototrophs | Cyanidiales red algae | pH 0.05 to 5.0, 35 to 56 C | About 11 orders |
| Lowest water activity with activity | *Aspergillus penicillioides* | Germination at 0.585 | Factor of about 146 against 0.004 or lower |
| Phototrophy on reduced sulfur in dim light | Green sulfur bacterium GSB1 | Established. Lives on geothermal glow at a deep-sea vent | Says nothing about acid or dryness |
| OCS and CS2 turnover | *Thiobacillus thioparus*, *Acidianus* | Established hydrolases | Aqueous only |
| Aerosol lifestyle | Cloud-water Proteobacteria | Active at 1e3 to 1e4 cells per mL | Dilute water, near-neutral pH, all cells surface-derived |
| UV and desiccation | *Deinococcus radiodurans*, *Chroococcidiopsis* | Survive in dormancy. Single cell layers die under space UV | Survival only, never tested in acid |

Sources for the table: [Sousa-Silva et al. 2020](https://arxiv.org/pdf/1910.05224), [Poehlein et al. 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC4046663), [H. pylori acid resistance](https://pmc.ncbi.nlm.nih.gov/articles/PMC97165/), [Limaye et al. 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6150942), [Schleper et al. 1995](https://pmc.ncbi.nlm.nih.gov/articles/PMC177581), [Cyanidiales review](https://www.frontiersin.org/articles/10.3389/fmicb.2022.820907/full), [Stevenson et al. 2017](https://pubmed.ncbi.nlm.nih.gov/27871132/), [Beatty et al. 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1166624), [Smeulders et al. 2011](https://www.nature.com/articles/nature10464), [Amato et al. 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5549752), [Kawaguchi et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7479814).

**Phosphine is the weakest match of all.** Biogenic phosphine on Earth is well attested but circumstantial. It appears at parts-per-quadrillion to parts-per-billion levels over strictly anoxic niches and in mixed cultures. In the words of one review, "the metabolic pathway leading to PH3 production in anaerobic bacteria is unknown" ([Sousa-Silva et al. 2020](https://arxiv.org/pdf/1910.05224)). Some argue that phosphate-to-phosphine reduction is energetically unfeasible without phosphite or hypophosphite intermediates ([Pasek et al. 2014](https://www.pnas.org/doi/10.1073/pnas.1408134111)). The accurate statement: no named organism has a demonstrated phosphine-producing enzyme. The Venus argument rests on thermodynamic modelling, not on an organism match.

**The two binding gaps are acidity and water, and they are the same gap seen two ways.** Venus droplets have water activity at or below 0.004. That is two orders of magnitude below the 0.585 limit for known life ([Hallsworth et al. 2021](https://research.bangor.ac.uk/en/publications/water-activity-in-venuss-uninhabitable-clouds-and-other-planetary/)). The acid is "billions of times more acidic" than Earth's most acidic environment ([Venus Life Finder study](https://arxiv.org/pdf/2112.05153)). Acidophiles survive dilute acid by keeping protons out of a near-neutral cytoplasm. In 75 to 98% acid there is almost no free water to work with. Temperature, pressure, CO2 and ultraviolet all sit within tolerated ranges.

One source quotes a droplet "pH" of -1.5 to 0.5, which would put Venus within reach of *Picrophilus*. But pH is not meaningful at these concentrations, and the Hammett-based gap is the one I can defend. Multi-stressor sites on Earth add a warning. At Dallol in Ethiopia, life is absent from hyperacidic, hypersaline ponds far milder than Venus, and mineral nanoprecipitates there mimic tiny cells ([Belilla et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6837875)). Earth's aerial microbes are also all surface-derived visitors. A permanent closed life cycle aloft has no terrestrial precedent.

The optimists' responses fall into three kinds, and none is evidence:
- **The energetic rebuttal.** Pumping water against the gradient costs only about 15 to 28 kJ per mol, small beside roughly 220 kJ per mol for reducing carbon ([Bains et al. 2024](https://arxiv.org/pdf/2306.07358)). The thermodynamics is correct. It does not touch the kinetic problem (the leak rate through any membrane).
- **The compositional rebuttal.** Some droplets are partly neutralised, which could give water activity of 0.6 or more ([Mogul et al. 2021b](https://www.cpp.edu/faculty/rmogul/astrobio.2021.phototrophy-copy.pdf)). Nobody has measured such a droplet.
- **The radical rebuttal.** It proposes a biochemistry native to sulfuric acid, and here laboratory work moved. 19 of 20 biogenic amino acids keep their backbone for four weeks in 81% and 98% acid ([Seager et al. 2024](https://arxiv.org/abs/2401.01441)). Nucleic acid bases are stable ([PNAS 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10288544)). Some single-chain lipids form vesicle-like structures in 70% acid ([Duzdevich et al. 2025](https://arxiv.org/abs/2409.12982)). A report in August 2026 says short peptides fold in Venus-like acid ([MIT News](https://news.mit.edu/2026/study-peptides-can-form-well-defined-structures-harsh-venus-conditions-0831)).

Against that, the peptide bond is generally unstable in concentrated acid ([Petkowski et al. 2024b](https://orca.cardiff.ac.uk/170909/1/41598_2024_Article_67342.pdf)). So no protein enzyme in the table above could run unshielded in the droplets. **The experimental record through 2026 concerns molecules, not organisms.** The move from "Earth-like life tolerating acid" to "different biochemistry using acid as solvent" concedes a point. Earth taxa serve as metabolic and biosignature templates, not as habitability analogues.

The Earth comparison does give usable biosignature targets. Sulfate reducers deplete sulfur-34 in sulfide by up to 66 per mil ([Sim et al. 2011](https://ui.adsabs.harvard.edu/abs/2011Sci...333...74S)). That is the most quantitative Earth-calibrated signal in this group. But Venus photochemistry also fractionates sulfur, so isotopes alone would not decide the matter. The acid-stability data also tell an in-situ mission how to read an organics inventory. Amino acids and nucleobases would persist if present, and intact peptides would not. So absent peptides tell us nothing, while present ones would be striking.

#### C.4.1. If life used the acid itself: chemistry and what it would leave behind

This is a hypothesis. I set it out to show what would count as evidence, not to claim that such life exists.

**Solvent.** The only liquid with enough mass in the clouds is sulfuric acid with bound water. DMSO and other organic solvents are excluded at the ppm level (script 30). The water activity excludes free water. So a native biochemistry would have to use 80 to 98% sulfuric acid as its solvent. That is what the "acid biochemistry" programme proposes ([Seager et al. 2024](https://arxiv.org/abs/2401.01441), [Spacek 2021](https://arxiv.org/abs/2108.02286)).

**Backbone.** In this solvent the weak links of Earth biochemistry are the hydrolysable ones: peptide and ester bonds, and anything that dehydrates or sulfonates. Bonds that already sit at a high oxidation state, or that need water to break, fare better:
- **Disulfide bonds (S-S, about 250 kJ/mol)** are stable to acid and need no water. Oxidation makes them and reduction breaks them. Sulfuric acid is an oxidant, and SO2 and H2S are reductants. A backbone with disulfide cross-links for structure and redox for repair fits the chemistry on offer. It also fits the energy source: the redox gradient between the two would be its metabolism.
- **Thioesters** are high-energy bonds that Earth life uses to drive synthesis. At water activity 0.004, the lack of water slows hydrolysis. So a thioester could act as the "energy currency" in place of phosphate esters. Its weakness is acid-catalysed exchange: it would need a shield, or quick use.
- **Structural carbon** would most likely be saturated chains, or rings with electron-withdrawing groups. The lipid work shows some single-chain amphiphiles form vesicle-like structures in 70% acid ([Duzdevich et al. 2025](https://arxiv.org/abs/2409.12982)).

**What it would leave behind, and where I tested each sign.**

| Signature of acid-based life | Where it would show | First-hand test in this report |
|---|---|---|
| Organic C-H in the particles | 3.4 µm aerosol band | SOIR: organic share below about 1% in the upper haze (Appendix B.9) |
| Disulfides released from particles | CH3S2+ (m/z 79), C2H6S2+ (m/z 94) | LNMS: dimethyl disulfide excluded at any share (script 28) |
| Thiols and sulfides out of equilibrium | CH3S+ (m/z 47), H2S | LNMS: mass-47 ion allowed as thiols only if SO+/SO2+ < 0.62 (script 28). H2S excess 8 ppm at 51.3 km (Appendix B.1) |
| A reduced-gas redox gradient (H2S, NH3, PH3 with SO2) | Gas profiles | Phosphine unconfirmed. Ammonia untested in public data (Appendix C.2) |
| Organic solvent in the droplets | DMSO in the clog scans | Excluded: DMSO/SO2 below 0.005 (script 30) |
| Homochirality and fractionated 34S/32S | Particle analysis | No data. Needs a particle-sampling mission (Appendix C.5) |

None of the tests positively identifies any of these signatures. Two leave some room: the mass-47 ion and the H2S excess. For both, inlet chemistry is a simpler explanation.

### C.5. No funded mission can confirm or rule out cloud life

Published life-detection frameworks agree on one sequence ([Meadows et al. 2022](https://arxiv.org/abs/2210.14293)):
1. a real, contamination-free signal,
2. exclusion of all known abiotic sources,
3. independent, orthogonal confirmation.

On that scale the Venus phosphine and ammonia claims sit at the lowest rung, because the signal itself is disputed. I checked the mission status below on 14 December 2026.

| Mission | Status and dates | Cloud-layer measurement | What it can decide |
|---|---|---|---|
| Rocket Lab and MIT Venus Life Finder | **Not launched, no confirmed date** (manifest "TBC", trackers show 2027 or 2027 to 2028), waiting on the Neutron rocket | About five minutes of fluorescence nephelometry | Whether some particles fluoresce or are non-spherical. A scout only |
| ISRO Venus Orbiter Mission | Approved. Launch 29 March 2028, arrival 19 July 2028 | Orbital spectroscopy, polarimetry, occultation above the clouds | Above-cloud trace-gas limits, cloud-top properties |
| NASA DAVINCI | Phase B. Launch quoted late December 2030, descent 3 October 2032. **FY2027 funding not enacted** | Gas only: mass spectrometer every 200 m or better below 61 km, at least one laser-spectrometer sample in the upper cloud | Abiotic baseline: SO2, H2O, OCS, CO, first sulfur isotopes, D/H |
| ESA EnVision | In development. Launch November 2031, science from about December 2034 | None in situ. SO2, H2O, OCS, CO mapping and UV absorber | Volcanism and long-term variability |
| NASA VERITAS | Low-level funding. Launch no earlier than 2031 (sources conflict) | None | Whether Venus is volcanically active |
| China atmosphere sample return | Roadmap phase 2028 to 2035. 2033 quoted second-hand, no published design | Sample collection | Potentially confirmation-grade, if it flies |
| Venera-D | "No later than 2036", preliminary design | Balloon element | A decade away at best |

Sources: [Wikipedia, Venus Life Finder](https://en.wikipedia.org/wiki/Venus_Life_Finder), [RocketLaunch.Live](https://www.rocketlaunch.live/launch/nzsa-venus-mission), [Wikipedia, Venus Orbiter Mission](https://en.wikipedia.org/wiki/Venus_Orbiter_Mission), [DAVINCI tracker](https://azmth.space/venus/missions/davinci), [Garvin et al. 2022](https://arxiv.org/abs/2206.07211), [ESA EnVision factsheet](https://www.esa.int/Science_Exploration/Space_Science/Envision/Envision_factsheet), [CNES](https://cnes.fr/en/projects/envision), [EarthSky](https://earthsky.org/space/venus-clouds-sample-return-mission-china-astrobiology/), [Space.com on Venera-D](https://www.space.com/astronomy/venus/russia-aims-to-reclaim-soviet-space-glory-with-2036-launch-of-ambitious-venus-mission).

Several of these entries carry real uncertainty:
- **The private probe's delay.** The record is mainly secondary reports and search summaries, because I could not fetch the key news pages. I found no primary statement with a new launch date, and I could not determine whether Neutron has flown.
- **DAVINCI's funding.** DAVINCI survived two cancellation proposals. Congress enacted not less than $99.0M for FY2026. The Senate subcommittee's FY2027 bill proposes $263M, and the House bill funds nothing ([P.L. 119-74](https://www.govinfo.gov/content/pkg/PLAW-119publ74/html/PLAW-119publ74.htm), [SpacePolicyOnline](https://spacepolicyonline.com/news/senate-appropriations-cjs-subcommittee-proposes-24-9-billion-for-nasa-in-fy2027/)). The continuing resolution ran to 11 December 2026, and I did not find the outcome of that deadline.
- **DAVINCI's launch date.** The December 2030 date comes from the principal investigator, via press coverage relayed by a third-party tracker. I did not locate a formal NASA baseline that records it.

The private probe's instrument shines a polarised 440 nm laser on passing particles. It records backscatter plus fluorescence at 470 to 520 nm ([Baumgardner et al. 2022](https://dspace.mit.edu/handle/1721.1/145315)). A positive result would show that some particles hold fluorophores. Concentrated sulfuric acid makes those from simple carbon compounds without biology. A negative result would be an upper limit along one night-side chord at one excitation wavelength. I found no numerical organic detection limit for it.

DAVINCI is a geochemistry and atmospheric-evolution mission. Its inlets are heated and filtered to keep droplets out, the lesson of the 1978 clog. So it says nothing about particle composition, organics, morphology or droplet acidity. It also has three blind spots for this question:
- Its three baseline laser channels (2.64, 4.8 and 7.4 micron) do not target phosphine or ammonia.
- Its published accuracy table carries no figure for either gas.
- Its mass spectrometer faces the same 34 Da overlap of phosphine with hydrogen sulfide that limits the Pioneer Venus reanalysis.

The 2022 mission paper calls a fourth laser channel "the subject of an ongoing trade study" ([Garvin et al. 2022](https://arxiv.org/abs/2206.07211)). I could not confirm whether it was adopted, or for which species. That is the single most important open DAVINCI fact for this question. What DAVINCI will deliver is valuable context: the first sulfur isotope ratios to 1 per mil. Those become the reference for any later claim of biological fractionation. Planetary protection is no obstacle. COSPAR keeps all Venus missions at Category II, after judging the clouds orders of magnitude too dry and acidic for terrestrial life to replicate ([Zorzano et al. 2023](https://cab.inta-csic.es/publicaciones/the-cospar-planetary-protection-requirements-for-space-missions-to-venus/)). But that also means each mission must impose its own contamination control.

#### C.5.1. Instrument-level recommendations

The recommendations below are my synthesis of the general frameworks and the Venus Life Finder mission studies. They are not a community-endorsed plan. I did not find published Venus-specific sensitivity figures for most of these instrument classes. The order follows how directly each one closes a named ambiguity in the present evidence.

| Open question | Instrument recommended | Requirement that the current evidence dictates | Planned coverage |
|---|---|---|---|
| Is phosphine or ammonia there, and at what altitude? | Tunable laser spectrometer with dedicated PH3 and NH3 channels | Sub-ppb to ppb sensitivity, repeated sampling within 48 to 60 km and across local time to test the claimed day and night cycle | None confirmed (DAVINCI fourth channel undecided, balloon concept unfunded) |
| Phosphine or hydrogen sulfide at 34 Da? | High-resolution mass spectrometer, or the laser spectrometer above | Resolving power above about 3,500 at mass 34, against 471 on Pioneer Venus | None |
| Are there organics in particles, and how complex? | Aerosol collector feeding pyrolysis or laser-desorption MS, ideally GC-MS | Separate unheated particle inlet, sized by particle mode, with blanks | Fluorescence screening only |
| Is any organic inventory biological? | GC-MS with chiral columns, compound-specific isotopes | Enantiomeric excess across several chiral molecules, restricted monomer sets | None |
| Is any droplet habitable? | Single-droplet acidity sensor plus elemental analyser | pH or Hammett acidity and water activity per particle. P, Fe and metals to ppb | None funded |
| Are Mode 3 particles solid, salt or cell-like? | Microscopy with fluorescence or Raman on collected particles | Sub-micron resolution, mineral false-positive controls | Indirect shape from polarisation only |
| Is the sulfur, nitrogen or carbon cycling biological? | Isotope-capable laser spectrometer and MS on coexisting gas and particle pools | Sulfate against SO2 and H2S. Ammonium against N2. Reduced carbon against CO2 | Sulfur isotopes and D/H in gas only |
| Does the signal persist and vary? | Balloon dwelling near 52 to 55 km for days to weeks | Coverage across local time and latitude | Concepts only |

Three design rules follow from the evidence in this report:
1. **Gas and particle sampling need separate inlets.** The 1978 data show what happens when droplets enter a gas analyser. The measurement becomes accidental evolved-gas analysis of aerosol, as the first-hand count table shows plainly.
2. **Every organics measurement needs blanks, witness plates and isotopically labelled spikes.** Heat-shield ablation products and acid-catalysed chemistry inside the instrument are false-positive paths. Category II imposes no bioburden limit.
3. **The first particle mission should carry the acidity and elemental sensors alongside any organics detector.** The ammonia and mineral-dust models differ only in predictions that no instrument has ever tested: Mode 3 pH, ammonium, sulfite, NOx, perchlorate, iron.

Before any probe arrives, ground-based work is the only source of new data. Two changes would make it decisive. First, a single weak line beside an SO2 line cannot reach "identified" status. Observers need more than one phosphine transition at once, with uncontaminated SO2 lines in the same setup. Second, the dispute is almost entirely about downstream choices: polynomial baseline order, and which antenna baselines and disc regions to keep. Any reprocessing of the public ALMA data should pre-register those choices. It should calibrate its significance against line-free surrogates, as the test in this report does at the image level.

I also repeated that test in the visibility plane from the raw data (in part). It showed that depths in the archive cube understate a disc-wide line about 6.6 times. Any abundance estimate must account for that. For archive users, the practical route is the LNMS CSV first (minutes to a meaningful look), then the reopened Venus Express archive. Check that scripted downloads are not silently saving error pages in place of data.

### C.6. Gaps, and the experiments that would close them

The gaps below come from the first-hand tests (Appendix C.1) and from the literature review. Each experiment names the tie it would break. I grouped them by what they need: public data and computing only, data from instrument teams or new telescope time, laboratory work, or a mission.

#### C.6.1. With public data, now

| Gap | Experiment | What it would decide | Effort |
|---|---|---|---|
| The 51.3 km excess is hydrogen sulfide (release refit, Appendix B.1), but too rich in it to be a small clog-type release | Identify the P+-position ion. The joint fit with the instrument's own ratios (Appendix B.1) and the 22 eV test show it is a phosphorus fragment below the clouds, and too strong for a phosphine fragment in them. The flight data show no filament cracking and disfavour P-O carriers in the clouds unless they make no more PO+ than P+ (Appendix B.1). Next steps: (1) in the laboratory, with a hot-filament ion source of this design, measure the 70, 30 and 22 eV spectra of phosphine, P4O6 and H3PO4 vapour, which NIST lacks. Their P+/PO+ ratios and low-energy yields decide the remaining options (the 31.006 neighbour is CH3O+ below the clouds and mostly 13C18O+ in them). (2) Request the instrument team's point-by-point hydrogen sulfide profile and conversion factors (my comparison, Appendix B.1, matches their high-end conversion but not their low-end one). (3) Ask the instrument team for laboratory runs of the flight spare with acid aerosol | Whether the hydrogen sulfide came from the droplets or the air | Days to weeks |
| The ultraviolet absorber is only weakly ranked by shape. The layered fit (Appendix B.6) prefers ferric chloride, but the model's continuum limits it | Fit VIRTIS visible spectra and MESSENGER together with a full multiple-scattering model (real phase functions, cloud optical depth free), and a measured OSSO spectrum once one exists | Whether OSSO or ferric chloride fits at the true height | Weeks |
| A single compound should give a fixed band shape. The Akatsuki 283/365 nm ratio already varies with latitude (0.56 at the equator to 0.66 at 55°) | Map the full band shape in VIRTIS across latitude, local time and years | Whether the latitude change is SO2 or a change in the absorber itself. A shape that changes with place points to a mixture or to particles of varying size | Weeks |
| The below-320 nm test is blocked, and the Akatsuki two-band comparison (Appendix B.7) shows 283 nm darkening tied to the absorber but cannot split it | Add Akatsuki's 2021 to 2024 images and a third band. Fit SO2 and absorber jointly with the layered model of script 13 on each pair | How much of the "SO2" darkening at 283 nm is the absorber | Weeks |
| ALMA visibility-plane pipeline is not yet reusable | All injection cases and surrogate-calibrated probabilities are done (Appendix B.3). Remaining: more baseline-length variants, a ripple model fitted jointly with the line, and publishing the pipeline with its choices fixed in advance | A reusable, pre-registered test for any future 1 mm claim | Days |
| The JCMT broad line wings are untested | The narrow-line test is done (Appendix B.10): no line in any public campaign. Remaining: (1) rerun from raw data with the Starlink ACSIS chain, which restores the 3 missing 2017 observations and avoids the pipeline's own baselines. (2) Test the broad wings with the same surrogate method. (3) Apply the same frozen test to the July 2026 campaign when it is released, around August 2027 | Whether the in-cloud "0.3 ppm" ([Clements 2024](https://arxiv.org/abs/2409.13438)) survives. The injection tests predict that baseline choices most easily make broad wings | Weeks |
| The SOIR C-H orders sit 2% to 3% below every acid model (Appendix B.9), uniformly with altitude, so the formal 1% organic limit has an instrument loophole | Leakage scaling is ruled out (Appendix B.9). (1) Ask the SOIR team for their order-by-order transmittance calibration and AOTF corrections at orders 128 to 132. (2) Repeat the held-out test on orders measured in the same occultation on solar-only calibration scans, so any order-dependent bias appears without the atmosphere. (3) Fit wide sets with a temperature profile for the acid constants | Whether the deficit is instrumental (then the organic limit is about 1%) or atmospheric (then something in the haze absorbs less than acid at 2860 to 2975 cm⁻¹) | Weeks |
| Radio vapor ended in 2012. Akatsuki extends it to 2024 (Appendix B.8), but only as an X-band estimate | Fit the Akatsuki absorption with the vapor shape left free, and correct for antenna pointing as I did for Venus Express. Add the 2016 to 2024 temperature profiles to the latitude record | Whether low latitudes really carry about 20 ppm of sub-cloud vapor, and whether the 2023 rise is real | Weeks |
| No deep SO2 or water value after 2019 from this work (Appendix B.11) | VLA: public 2021 data are uncalibrated by NRAO and failed my hand calibration check (Amendments 18B, 18C); needs expert calibration or new observations. For iSHELL, first find a CO2 continuum model that recovers a published value on a different night. For VIRTIS-H, remove offsets and retrieve each spectrum | Whether deep SO2 changes with cloud-top SO2, which tests the sink models | Weeks |

#### C.6.2. With instrument-team data or new observations

| Gap | Experiment | What it would decide |
|---|---|---|
| No public calibrated SPICAV spectra or SO2 maps. The ESA archive holds only raw and dark-corrected counts, and I found no VESPA or Zenodo product | Ask the SPICAV team (LATMOS) for calibrated reflectance and SO2 on the 15 orbits shared with this analysis. The team presented a reanalysis in 2026 ([EPSC2026-549](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-549.html)) with no release plan | The below-320 nm test: is part of the "SO2" signal actually ferric chloride? |
| The 10 ppm vapor peak near 43 km is out of closed-loop reach, and nobody archived the 2008 to 2012 open-loop recordings. All 372 ESA volumes hold closed-loop data, and open-loop files exist only for 2006 to 2007 | Ask the VeRa team (Rheinisches Institut für Umweltforschung, Cologne) for the open-loop profiles behind the [Oschlisniok thesis](https://kups.ub.uni-koeln.de/20750/1/Dissertation_Oschlisniok.pdf) | Whether the peak is real, and how it varies |
| OSSO is limited only to a ceiling at the needed column | A deeper ALMA 12 m observation of cis-OSSO lines, timed for high temperature contrast at the cloud tops | Tests OSSO's cis share at the column the ultraviolet asks for |
| One phosphine line beside an SO2 line cannot be decisive | Observe two phosphine transitions at once (for example 266.9 and 533.8 GHz) with clean SO2 lines in the same setup | Removes the SO2 confusion that dominates the 267 GHz dispute |
| The SOIR C-H deficit needs the team's calibration | The filter transfer-function table is public, and I already used it. Ask BIRA-IASB for order-by-order transmittance corrections at orders 128 to 132. A Gaussian-process side-lobe model is in preparation ([EPSC2026-1019](https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-1019.html)) | Whether the 3% deficit is instrumental, which would make the organic limit about 1% |
| Nobody deposited the LNMS hydrogen sulfide profile and fragment factors | Ask the 2021 and 2025 authors for the H2S profile and their conversion table. The calibration used the instrument's flight spare (a University of Texas at Dallas unit, [MethodsX 2023](https://doi.org/10.1016/j.mex.2023.102305)). Its present location is unknown | A direct check of the 8 ppm H2S excess at 51.3 km, and a laboratory instrument for the SO+/SO2+ and phosphine tests |

#### C.6.3. In the laboratory

| Gap | Experiment | What it would decide |
|---|---|---|
| No gas-phase OSSO ultraviolet spectrum exists. The only measurement is of the molecule frozen in argon or nitrogen at 15 K, in relative units ([Wu et al. 2018](https://doi.org/10.1039/C8CC00999F)). The band positions used here are calculated ([Frandsen et al. 2016](https://doi.org/10.1002/2016GL070916), [Frandsen et al. 2020](https://doi.org/10.1021/acs.jpca.0c04388)). A 2025 model finds OSSO about 1000 times too scarce to explain the absorber ([Egan et al. 2025b](https://doi.org/10.1029/2024GL113090)) | Measure absolute cis and trans OSSO cross-sections in the gas phase at 200 to 260 K (protocol written: `venus_uv_osso/cloud_conditions/LAB_PROTOCOL.md`, part B). My calculation shows temperature hardly matters, so the measurement's job is the band position | Where the cis band really sits. At 316 nm OSSO fits the cloud spectrum moderately well (0.089). At 333 to 340 nm it does not (0.129 to 0.147) |
| Ferric chloride spectra exist in hydrochloric acid and, at room temperature only, in 77 to 78 wt% sulfuric acid. There, chloride escapes as HCl within weeks to months ([Egan, James and Plane 2025a](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376184/)). Nothing is measured below room temperature or above 80 wt% | Measure iron(III) in 75, 85 and 96 wt% sulfuric acid at 230, 260 and 295 K, with chloride set by HCl pressure from zero to 1 atm. Follow it for 30 days (protocol written, part A) | Whether any chloro complex lasts under cloud conditions. If none does, ferric chloride is out unless resupplied, and the absorber needs another carrier |
| Fragment patterns for the mass-34 fit come from generic reference spectra | Measure phosphine and hydrogen sulfide fragmentation on a magnetic-sector instrument like the 1978 one | Tightens the 1% to 85% phosphine interval |
| Do fresh acid droplets on a warm inlet release a mass-34 gas before any water or SO2? | Deposit sulfuric acid and ferric sulfate droplets, with and without dissolved H2S and phosphate, on a replica tantalum inlet at 330 to 360 K. Record masses 31 to 34, 18 and 64 | Tests the one release route the pyrolysis test left open for the 51.3 km scan. To match the 51.3 km scan, the release must give about 0.02 mol of hydrogen sulfide per mol of water, about 20 times the clog value |
| Is the mass-47 ion below the clouds CH3S+ from sulfur organics such as methanethiol? | Measure SO+/SO2+ for pure SO2 at 70, 30 and 22 eV on a replica ion source, and methanethiol and ethanethiol fragmentation at the same energies | The m/z 48 companion that points to methanethiol exists only if SO+/SO2+ is below about 0.62 at 70 eV (script 28). Published ratios vary from 0.49 to 0.82 with ion collection. The 22 eV value moves 0.09 per eV, so the energy scale needs calibrating too (script 29) |
| The low-energy reference data behind the 22 eV tests are thin. Published partial cross sections exist for SO2 ([Lindsay et al. 1996](https://doi.org/10.1029/96JE02264), used in script 29, [Basner et al. 1995](https://doi.org/10.1063/1.469634), thresholds in [Orient and Srivastava 1984](https://doi.org/10.1063/1.446414)) and for phosphine ([Märk and Egger 1977](https://doi.org/10.1063/1.435174)). Phosphorus oxides have only Knudsen-cell spectra ([Muenow et al. 1970](https://doi.org/10.1016/0022-1902(70)80154-3), [Smoes and Drowart 1973](https://doi.org/10.1039/FS9730800139)) and nothing at low energy. No ion-source study of P4O6 or H3PO4 exists. | Measure P+/PO+ for PH3, P4O6 and H3PO4 at 70, 30 and 22 eV on one instrument | Whether the P+-position ion and the PO+ hint can be assigned at all |

#### C.6.4. On a mission

Appendix C.5 sets out the instrument requirements. The first-hand results sharpen three of them:

- **A mass spectrometer must resolve mass 34.** It needs a resolving power above about 3,500, against about 500 to 900 on Pioneer Venus. DAVINCI's does not meet this. So a laser channel for phosphine is the only planned route, and it is undecided.
- **Particles need their own inlet and an acidity sensor.** The 1978 clog turned a gas measurement into accidental aerosol analysis. The ammonia and mineral-dust explanations differ only in particle properties (pH, ammonium, iron) that no instrument has measured.
- **Repeat sampling over days.** Vapor varies by a factor of 2 to 3 with place and year, so a single descent cannot tell an anomaly from the background. A balloon dwelling near 52 to 55 km can.

#### C.6.5. Where to start

Several items that were open earlier in this work are now done:
- the aerosol-pyrolysis fit, the printout check and the background model for the mass spectrometer (Appendix B.1),
- the ALMA visibility-plane injection with surrogate probabilities (Appendix B.3),
- the layered radiative-transfer fit of the ultraviolet absorber (Appendix B.6),
- a pre-registered test of every public JCMT phosphine spectrum (Appendix B.10).

Three experiments now give the most for the least.

1. **Laboratory spectra under cloud conditions.** These are iron(III) in 75 to 96 wt% sulfuric acid at 230 to 295 K with controlled chloride, and gas-phase OSSO at 200 to 260 K. The protocol is written, and its output feeds the layered model directly. Together they decide whether either leading absorber candidate survives.
2. **The droplet-release test (Appendix C.6.3).** It is the one route left open for the 51.3 km mass-34 excess.
3. **The same frozen phosphine test on new data.** Apply it to the July 2026 JCMT campaign when it is released. Extend it to broad line wings and a rerun from raw data. The pre-registration and code are public, so anyone can repeat it, including the discovery team.

