# Venus chemical history and what it can (and cannot) explain about today's clouds

Compiled 2026-12-17. Question from the project lead: what is the historical chemistry of Venus, and could that history
explain three present-day puzzles: (1) SO2 falls from about 130 ppm below the clouds to under 1 ppm above them, and the
oxygen for that oxidation cannot come from CO2 photolysis (CO too low; see research_notes/oxygen_sinks.md Section 4);
(2) the unknown UV absorber; (3) iron and phosphorus in cloud particles.

Tags:
- [read] = I read the source text (full PDF text, or the abstract/page where stated).
- [snippet only] = search-engine snippet or press summary; numbers not checked against the paper.
- [calc] = my own arithmetic or inference from tagged inputs. Not a literature result.
- [notes] = from earlier project notes in research_notes/, which give their own tags.

Downloads (text extracted with pdftotext only, never executed) are in
/tmp/claude-0/s/021007630995/scratchpad/dl_history/ (Rimmer 2021, Bullock & Grinspoon 2001, Marcq 2013, Filiberto et al.
2025 review) and /tmp/claude-0/s/021007630995/scratchpad/dl_oxygen/review2404.txt (Gillmann et al. 2024 review).

---

## 0. Short answer

1. History sets the size of the reservoirs (how much water, oxygen, sulfur and iron there is) but almost none of the
   fluxes the present cloud puzzles need. The in-cloud SO2 sink in our model is about 1.2e13 cm-2 s-1 [notes]. Every
   historical or geological flux I could find is orders of magnitude smaller: net oxidation from today's H and O escape
   is about 2e5 O cm-2 s-1; volcanic S supply at about 1 km3 yr-1 is about 4e8 to 1e9 SO2 cm-2 s-1; exogenous dust is about
   6e6 cm-2 s-1 [calc, Section 7]. So the cloud SO2 gradient must be an internal atmospheric cycle (H2SO4 rains out, is
   thermally decomposed below the clouds, SO2 returns). History cannot supply the "missing oxygen" directly.
2. A "non-steady state after a recent eruption" explains the total SO2 inventory and the decadal cloud-top swings
   (Esposito 1984/1988; Marcq 2013) but not the 130 ppm to under 1 ppm drop through the clouds. The whole-atmosphere SO2
   inventory would be cycled through a 1.2e13 cm-2 s-1 cloud sink in only about 300 to 500 years [calc], and the
   cloud-top photochemical lifetime is about 5e4 s (Marcq 2013 [read]). A gradient that is renewed on years cannot be a
   relic of an eruption thousands of years old. The one way a transient helps is if the sink uses a consumable reagent
   delivered episodically (salts, NH3, iron): Rimmer et al. 2021 [read] note an airburst could give a transient in-cloud
   source lasting about 1000 years, and volcanic delivery of salts would need at least 10 times the Fegley & Prinn rate.
3. The literature agrees that the bulk "where did the ocean's oxygen go" problem is solved, if at all, early (magma ocean,
   oxidized impact ejecta, ash) and not by present-day processes. Today's surface oxidation (fresh lava to
   hematite/magnetite) is fast but shallow (30 um per 500,000 years) and is a sink, not a source of oxygen (Gillmann et
   al. 2024 review [read]). No source proposes an oxidized crustal reservoir that releases O2 to the atmosphere today.
4. For Fe and P, history matters through the crust: surface basalts carry 7.7 to 9.3 wt% FeO(total) (Venera 13, 14,
   Vega 2 [read]), but no lander ever measured surface P (Rimmer 2021: "No information is available about phosphorous at
   the Venusian surface" [read]). A 2025 model predicts FeS2, Na2SO4 and K2SO4 haze particles under 0.3 um lofted from
   the surface to the cloud base (Woitke et al. 2025 [read abstract]). That is a geological iron and sulfur pathway into
   the clouds that is independent of past oceans.
5. Whether Venus was ever wet is still disputed (Way 2016/2020 yes, possibly until 715 Ma or later; Turbet 2021 and
   Constantinou 2024 no; Warren & Kite 2023 only narrowly; Constantinou 2026 says CO2 alone cannot tell). Hypotheses that
   the cloud chemistry is a relic of a habitable past (life retreating to the clouds; Limaye 2018, Schulze-Makuch 2004)
   are qualitative. None I found gives a quantitative link from a relic reservoir to today's SO2, UV absorber or Fe/P.

---

## 1. Early water and its loss

### 1a. D/H
- Pioneer Venus Large Probe mass spectrometer: D/H = (1.6 +/- 0.2) x 1e-2, about 100 times terrestrial (Donahue et al.
  1982, Science 216, 630, "Venus Was Wet: A Measurement of the Ratio of Deuterium to Hydrogen"),
  https://ui.adsabs.harvard.edu/abs/1982Sci...216..630D/abstract [snippet only]. A reanalysis gave 157 +/- 30 times
  terrestrial (Donahue et al. 1997) [snippet only].
- Ground-based nightside 2.3 um: D/H = 1.9 +/- 0.6 x 1e-2, 120 +/- 40 times terrestrial (de Bergh et al. 1991, Science),
  cited by Fedorova et al. 2008 (JGR, SOIR HDO/H2O),
  https://hal.archives-ouvertes.fr/hal-00349253/file/Fedorova_et_al-2008-Journal_of_Geophysical_Research__Solid_Earth_%281978-2012%29.pdf
  [snippet only].
- D/H rises with altitude above the clouds: an EPSC 2024 abstract reports D/H from 0.025 at about 70 km to 0.24 at about
  108 km, 162 to 1519 times terrestrial, https://meetingorganizer.copernicus.org/EPSC2024/EPSC2024-182.html
  [snippet only]. Gillmann et al. 2024 note that altitude variation limits D/H as a constraint [snippet only, via search
  summary of arXiv 2404.09420 / 2404.07669].
- Gillmann et al. 2024 review ("Venus", arXiv 2404.07669, https://arxiv.org/abs/2404.07669) [read]: delta D (VSMOW)
  "close to 120,000 permil"; because "both the starting D/H ratio and the regime of escape remain unknown", a precise
  water-loss history cannot be reconstructed. Zahnle & Kasting (2023) diffusion-limited hydrodynamic escape models "all
  ... point toward an enrichment of the D/H ratio on the order of 100", so D/H alone cannot fix the escape history;
  precise Ar/Kr (and Xe isotopes) could decide between extreme and minimal escape.

### 1b. Ocean or no ocean
- Way et al. 2016, GRL 43, 8376, "Was Venus the first habitable world of our solar system?", arXiv 1608.00706,
  https://arxiv.org/abs/1608.00706 [read abstract]: climate "could have remained habitable until at least 715 million
  years ago" with "a shallow primordial ocean"; moderate temperatures possible for rotation "slower than about 16 Earth
  days". Ocean volume in the paper 1.4e17 m3 (about 310 m global layer per NASA slides) [snippet only].
- Way & Del Genio 2020, JGR Planets 125, "Venusian Habitable Climate Scenarios", arXiv 2003.05704,
  https://arxiv.org/abs/2003.05704 [snippet only]: habitable conditions may have lasted up to about 3 Gyr, ended by
  simultaneous Large Igneous Province (LIP) outgassing of CO2 in the last few hundred Myr. Eos summary:
  https://eos.org/research-spotlights/how-long-was-venus-habitable [snippet only].
- Turbet et al. 2021, Nature 598, 276, "Day-night cloud asymmetry prevents early oceans on Venus but not on Earth",
  arXiv 2110.08801, https://arxiv.org/abs/2110.08801 [read abstract]: nightside water clouds "have a strong net warming
  effect that inhibits surface water condensation even at modest insolations (down to 325 W/m2" (0.95 S_Earth); "water
  never condensed and ... oceans never formed on the surface of Venus".
- Warren & Kite 2023, PNAS, "Narrow range of early habitable Venus scenarios permitted by modeling of oxygen loss and
  radiogenic argon degassing", https://pmc.ncbi.nlm.nih.gov/articles/PMC10089166 [read]: sinks can remove O "from up to
  500 m global equivalent layer (GEL) (30% of an Earth ocean)"; consistency with today's atmosphere "in less than 0.4% of
  runs"; "only models with habitable eras ending before 3.0 Ga are consistent"; Venus "uninhabitable for over 70% of its
  history". Baseline limit about 300 m GEL; reduced melts (FMQ-4) allow up to 1000 m GEL. Their modern-atmosphere targets:
  "< 70 ppm O2, < 50 ppm CO" and "< 100 ppm H2O"; modern diffusion-limited H loss "of order 10^25 s-1".
- Constantinou, Shorttle & Rimmer 2024, Nature Astronomy, "A dry Venusian interior constrained by atmospheric
  chemistry", doi:10.1038/s41550-024-02414-5, arXiv 2412.01879, https://arxiv.org/abs/2412.01879 [read abstract]:
  volcanic resupply needed to balance destruction of H2O, CO2 and OCS implies "Venusian volcanic gases have at most a 6%
  water mole fraction"; interior dry; Venus ended its magma ocean desiccated and was never habitable with surface water.
  Search summary adds: stagnant-lid outgassing at most about 0.4 Earth oceans of water [snippet only]. (The lead's
  "2024/2025" Constantinou paper is this one, published December 2024.)
- Constantinou, Shorttle & Nicholls 2026 (MNRAS, accepted), "Equifinality of Venus-like CO2 Atmospheres", arXiv
  2604.25810, https://arxiv.org/abs/2604.25810 [read abstract]: a habitable past could store about 20 bar CO2 as crustal
  carbonate, released over tens of Myr once the crust heats; stagnant-lid MORB-like degassing reaches only about 25 bar;
  magma-ocean outgassing can exceed 100 bar. Conclusion: the CO2 atmosphere alone does not reveal whether Venus was ever
  temperate.
- Selsis et al. 2023 (via Gillmann 2024 review [read]): for a Sun-like spectrum the surface could solidify before water is
  lost by hydrodynamic escape; a magma ocean could even be prevented, which "remove[s] a possible important sink for
  oxygen".

### 1c. Runaway greenhouse timing and hydrodynamic escape
- Gillmann, Chassefiere & Lognonne 2009, EPSL, "A consistent picture of early hydrodynamic escape of Venus atmosphere
  explaining present Ne and Ar isotopic ratios and low oxygen atmospheric content",
  https://hal-insu.archives-ouvertes.fr/insu-02613140 [snippet only]: EUV/solar-wind driven H escape with O drag dries
  Venus in about 70 Myr, triggering magma ocean crystallization; leftover O dissolved in the magma ocean. Reported O
  amounts differ between secondary sources (about 10 bar, about 15 bar, "about 500 bar" absorbed); not checked.
- Gillmann 2024 review [read]: hydrodynamic escape "is generally limited to the first few hundred million years" and
  "could extract multiple Earth-oceans worth of hydrogen ... in a few tens to hundreds of million years", leaving O behind
  because O escapes less efficiently.
- Late runaway (if an ocean existed): Way 2016/2020 (after 715 Ma, LIP-triggered) versus Warren & Kite 2023 (before
  3.0 Ga). Bullock & Grinspoon 2001 (Section 3c) model a separate, younger climate excursion 600 to 1100 Ma.

---

## 2. Where the oxygen from lost water went

- Early sinks (Gillmann 2024 review [read]): magma ocean dissolution (Kasting & Pollack 1983; Gillmann 2009; Schaefer
  2016; Wordsworth 2018; Warren & Kite 2023) is the classic answer; non-thermal escape was long thought dominant but
  "recent escape measurements however, suggest that only a small amount of oxygen can actually be lost to space";
  oxidation of fresh lava to hematite/magnetite "is likely very low" in efficiency (Gillmann 2020; Warren & Kite 2022),
  "30 um over 500,000 years" (Dyar 2021; Teffeteller 2022); hot volcanic ash more efficient but Venus "offers few examples
  of explosive volcanism".
- Kurosawa 2015, EPSL 429, 181, "Impact-driven planetary desiccation: the origin of the dry Venus", arXiv 1509.01357,
  https://arxiv.org/abs/1509.01357 [snippet only]: oxidation of Fe-bearing impact ejecta in a steam atmosphere could
  remove an ocean-mass steam atmosphere; cumulative ejecta about 1 wt% of the planet; an upper limit (assumes full
  oxidation to ferric iron).
- Gillmann et al. 2020, Nature Geoscience 13, 265, "Dry late accretion inferred from Venus's coupled atmosphere and
  internal evolution", https://www.nature.com/articles/s41561-020-0561-x, arXiv 2010.07132 [snippet only]: escape removes
  only a limited amount of water over Venus history; late impactors mostly dry (enstatite-chondrite-like, under 2.5 wt%
  carbonaceous chondrite); after the magma ocean, the O sink is limited to oxidizing newly delivered material.
- Warren & Kite 2023 [read]: see 1b. Sinks modelled: escape, oxidation of reduced gases (CO, CH4, H2), lava and ash
  oxidation (10 wt% FeO lava, 1% oxidized), runaway-era surface magma layer (+200 m GEL).

### 2a. Present escape
- Barabash et al. 2007, Nature (ASPERA-4): Q(H+)/Q(O+) = 1.9, Q(He+)/Q(O+) = 0.07; escape "near the stoichiometric ratio
  corresponding to water", https://link.springer.com/article/10.1038/nature06434 [snippet only].
- Persson et al. 2018, GRL: H+ escape 7.6e24 (solar minimum) to 2.1e24 s-1 (solar maximum); O+ 2.9e24 to 2.0e24 s-1;
  H+/O+ 2.6 to 1.1 [snippet only, via
  https://www.cosmos.esa.int/documents/1700208/1718761/09_Persson_Solar+cycle+dependence+on+H%2B+to+O%2B+ratio+in+Venus+magnetotail.pdf/c73394fb-46ba-058d-139d-52fdb0d5ef17].
- Gillmann 2024 review [read]: average O+ escape "(3-6) x 10^24 s-1" with H:O near 2:1 (Futaana 2017); Persson 2018
  consistent with the lower range; extrapolated over 3.7 Ga, "a few centimeters to a few tens of centimeters" of water
  GEL lost (Persson 2020).
- [calc] If H escapes at 7.6e24 s-1 and O at 2.9e24 s-1, the net O left behind is about 0.9e24 s-1, or about 2e5 O cm-2 s-1
  over Venus (area 4.6e18 cm2). At solar maximum the sign flips (net O loss). Even the diffusion-limited 1e25 H s-1 of
  Warren & Kite gives at most about 1e6 O cm-2 s-1. Both are 7 to 8 orders of magnitude below the about 1.2e13 cm-2 s-1
  in-cloud SO2 sink [notes]. Escape is irrelevant to the present cloud oxidant budget.

### 2b. Could an oxidized reservoir release or absorb oxygen today?
- Absorbing: yes, slowly. Fresh basalt oxidizes to hematite/magnetite "within days" (Filiberto 2020; Berger 2019, via
  Gillmann 2024 [read]), forming thin coatings. Surface oxidation is a sink for atmospheric oxidizing power (CO2, SO2,
  any O2) but is supply-limited by resurfacing. Project calc: at about 1 km3 yr-1 resurfacing the surface could absorb
  about 1400 times less than the 6e12 O2 cm-2 s-1 photochemical production [notes, oxygen_sinks.md 3c].
- Releasing: I found no paper proposing an oxidized crust or mantle reservoir that releases O2 or another oxidant to the
  atmosphere today. Surface fO2 sits near the magnetite-hematite boundary (Fegley, Zolotov & Lodders 1997, Icarus 125,
  416, https://ui.adsabs.harvard.edu/abs/1997Icar..125..416F/abstract [snippet only]), so any released O2 would have
  partial pressure of order 1e-21 bar [notes]. Volcanic gases at QFM to IW (from Fe/Mn of the landers) should be
  dominated by CO2, SO2, H2O over CO, OCS, H2S, S2, H2 (Filiberto et al. 2025, Section 3c [read]); that adds oxidized
  sulfur, not free oxidant.
- Hydrogen-poor magmas may degas S-Cl and S-Cl-O species (SCl, S2Cl, SCl2, SOCl2) instead of H2O, H2S, HCl (Zolotov &
  Matsui 2002, via Filiberto et al. 2025 [read]). Not a source of O, but a reminder that Venus volcanic gas may carry Cl
  bound to S, relevant to chlorine chemistry in the clouds.

---

## 3. Sulfur history

### 3a. Surface buffering and SO2 lifetime
- Fegley & Prinn 1989, Nature 337, 55, https://www.nature.com/articles/337055a0 [snippet only]: lab rate for
  CaCO3 + SO2 to CaSO4 + CO; without resupply SO2 would be depleted in about 1.9 Myr; volcanism of 0.4 to 11 km3 yr-1
  needed; about 1 km3 yr-1 from lander composition.
- Filiberto et al. 2025 (preprint/accepted review, "Assessing the evidence for active volcanism on Venus: current
  limitations and prospects for future investigations", Filiberto, Zolotov, Kohler, D'Incecco, et al.; NASA NTRS
  20250006679, https://ntrs.nasa.gov/citations/20250006679) [read, full text]:
  - Calcite sulfatization "1 um yr-1 CaSO4 formed"; depletion to CaSO4-CaCO3 equilibrium in "~ 1.9 Ma" (Fegley & Treiman
    1992); SO2 reaction with diopside (silicates) "much slower"; F&P rate range 0.4 to 11 km3 yr-1, nominal about 1.
  - Calcite-based models are "questionable considering the instability of calcite" and the basaltic, calcite-free surface.
  - "The inconsistency of abundant SO2 in the atmosphere with the instability of basalt in contact with Venus' SO2 ...
    indicates incomplete trapping of degassed S-bearing gases", supported by S/Ca under 1 in the lander data; "This
    inconsistency implies a faster volcanic supply of S-bearing gases than their sequestration into secondary minerals."
  - Degassing at 92 bar: Gaillard & Scaillet (2014) and Gaillard et al. (2021) model strong suppression of SO2 degassing
    (CO2/SO2 about 1e3); Zolotov (2025), using newer solubility models, argues SO2 and CO2 are released at comparable
    mixing ratios. Not settled.
- Bullock & Grinspoon 2001, Icarus 150, 19, "The Recent Evolution of Climate on Venus",
  https://funkyscience.net/wp-content/uploads/2012/03/Bullock-and-Grinspoon-2001.pdf [read, full text]: including SO2
  diffusion into the surface, "maintenance of sulfuric acid/water clouds on Venus today requires sources of outgassed
  sulfur active in the past 20-50 Myr, in contrast with the 1.9 Myr" of Fegley & Prinn. Clouds "disappear entirely when
  the deep H2O abundance drops below 0.3 ppm or the SO2 abundance drops below 1 ppm." A secondary review says they also
  found SO2 "in excess of equilibrated conditions by a factor of 100" [snippet only, not found in my text search].
- Gillmann 2024 review [read]: buffering of S "seems possible, but the buffering mineral is not obvious (Zolotov, 2018)";
  hematite-magnetite-pyrite equilibrium "could set the ratios" CO/CO2, SO2/(COS, H2S, S2), H2/H2O; but hematite/magnetite
  may be weathering products of fresh lava. Marcq 2013 [read] also notes SO2 "could also be in geochemical equilibrium on
  the surface if pyrite and magnetite dominate the surface composition".
- Gillmann 2024 [read]: atmospheric SO2 mass about 6e16 kg (Fegley 2014), with an unexplained factor of about 4 decrease
  of SO2 near the surface (Bertaux 1996; Krasnopolsky 2007). Filiberto 2025 gives 1e17 kg [read].
- Woitke et al. 2025, PSJ, "Prediction of sulphate hazes in the lower Venus atmosphere", arXiv 2508.20790,
  https://arxiv.org/abs/2508.20790 [read abstract]: K2SO4 condenses above about 15.5 km, Na2SO4 above about 9.5 km, FeS2
  above about 2.4 km, matching three possible haze layers in PV-LNMS data (Mogul 2023); particles under 0.3 um diffuse up
  to the H2SO4 cloud base; number density about 5000 cm-3 at the ground to about 100 cm-3 at 45 km; particles over about
  1 um stay below 10 km. This is a present-day geological route that stores S as solid sulfate/sulfide and carries Fe,
  Na, K toward the clouds.

### 3b. Cloud-top SO2 record
- Esposito 1984, Science 223, 1072, "Sulfur dioxide: episodic injection shows evidence for active Venus volcanism"
  [snippet only]: Krakatoa-scale eruption proposed; eruptions perhaps once a decade. Esposito et al. 1988, JGR 93, 5267:
  cloud-top SO2 from about 100 ppb to about 10 ppb, 1978 to 1986, explained "by episodic injection of SO2 into the cloud
  top regions, for example, by active volcanism",
  https://ui.adsabs.harvard.edu/abs/1988JGR....93.5267E/abstract [snippet only]. (Filiberto 2025 [read] instead quotes
  "~500 ppb to ~20 ppb" from 1978 to 1992. The two quoted ranges differ; check Esposito 1988 Fig. before using numbers.)
- Marcq, Bertaux, Montmessin & Belyaev 2013, Nature Geoscience 6, 25, doi:10.1038/ngeo1650,
  https://www.issibern.ch/teams/venusso2/multimedia/pdf/Marcq_13.pdf [read, full text]: SO2 column above the clouds
  "decreased by an order of magnitude between 2007 and 2012", similar to the 1980s; injections "may be caused either by
  periods of increased buoyancy of volcanic plumes, or, in the absence of active volcanism, by long-period oscillations of
  the general atmospheric circulation"; the 2006 to 2007 rise had a timescale of "at least a year", suggesting "the
  aggregate of multiple volcanic eruptions rather than a sudden single volcanic outburst"; no contemporaneous surface
  thermal anomaly seen. Minimal photochemical lifetime of SO2 at the equatorial cloud top "around 5 x 10^4 s"; a few km
  shift of the tropopause changes the above-cloud column by about two orders of magnitude (cited model).
- Marcq et al. 2020 (SPICAV-UV nadir), via Gillmann 2024 [read]: 5 to 100 ppbv at 70 km near the equator, 2 to 20 ppbv
  poleward of 60 deg; equatorial median 80 ppbv (2007) to about 10 ppbv (2014), not monotonic, peaks in 2009, 2012, late
  2013; possible Aphrodite Terra correlation in SO2 and UV brightness.
- Encrenaz et al. 2019, 2020 (IRTF/TEXES), via Gillmann 2024 [read]: since 2015 a long-term increase of cloud-top SO2 and
  decrease of H2O (anti-correlated); SO2 plumes with lifetimes of hours, mostly within +/-30 deg.
- Filiberto 2025 [read]: below-cloud SO2 has stayed at (1 to 2) x 1e-4 in all measurements and does not correlate with the
  cloud-top changes; plumes are unlikely to reach 65 to 70 km (Glaze 1999); the about 1e17 kg SO2 inventory "is unlikely
  to be significantly affected by even major volcanic events over years" (Earth volcanic SO2 flux about 2e10 kg yr-1);
  conclusion: "the long-term SO2 trends observed at the cloud tops since the 1960s likely reflect changes in the cloud
  circulation regime influenced by low-altitude plumes."

### 3c. Recent volcanism
- Herrick & Hensley 2023, Science 379, 1205: Maat Mons vent grew from about 2.2 km2 to about 4 km2 and changed shape
  between February and October 1991 (Magellan); modelled alternatives rejected except possibly an earthquake-triggered
  wall collapse; search covered about 1.5% of the surface,
  https://www.jpl.nasa.gov/news/nasas-magellan-data-reveals-volcanic-activity-on-venus [snippet only].
- Sulcanese, Mitri & Mastrogiuseppe 2024, Nature Astronomy 8, 973, https://ui.adsabs.harvard.edu/abs/2024NatAs...8..973S
  [snippet only]: radar backscatter changes, about 30 km2 at Sif Mons and about 45 km2 in western Niobe Planitia, 1990 to
  1992, read as new lava flows 3 to 20 m thick (JPL).
- Filiberto et al. 2025 review [read]: "the combination of all evidence strongly indicates that Venus is volcanically
  active today", best cases Idunn Mons, Maat Mons and Aramaiti Corona; observations favour ongoing regional events over
  catastrophic global resurfacing. Global rate estimates 0.1 to 10 km3 yr-1 (Wilson et al. 2024 via Gillmann 2024 [read]).
- 2026 challenge: an Imperial College London-led Nature Astronomy paper argues the Sif Mons/Niobe radar changes are
  "consistent with the different viewing geometries between Magellan's imaging cycles", so not definitive; it still
  accepts Venus is geologically active. Press release,
  https://www.imperial.ac.uk/news/articles/engineering/earth-science/2026/research-casts-doubt-on-claims-of-present-day-volcanism-on-venus/
  [snippet only; page returned 403 to direct fetch; paper itself not found]. Whether it addresses Maat Mons: unknown.
- 2025 to 2026: apart from the two items above I found no new eruption detection or SO2-plume detection tied to a vent.

### 3d. Could today's SO2 be a transient (non-steady state)?
- On geological timescales, possibly. Bullock & Grinspoon 2001 [read] need S sources within 20 to 50 Myr; Filiberto 2025
  [read] reads the SO2/basalt disequilibrium as volcanic supply outpacing sequestration. A non-steady total SO2
  inventory is plausible and widely discussed.
- For the cloud gradient, no [calc]. With 130 ppm in a 1.42e27 cm-2 column, the SO2 column is about 1.8e23 cm-2 (about
  1.2e23 from the 6e16 kg inventory). A 1.2e13 cm-2 s-1 in-cloud sink would process that in about 300 to 500 years. A
  volcanic S supply of about 4e8 to 8e8 cm-2 s-1 (1 km3 yr-1 of magma, 0.1 to 0.2 wt% S fully degassed; S content is my
  assumption) or about 1.3e9 cm-2 s-1 (Earth's 2e10 kg yr-1 spread over Venus) is 4 orders of magnitude smaller. So
  the in-cloud SO2 destruction must be balanced by internal return of the same sulfur (H2SO4 rain, thermal decomposition,
  reduction by CO) on years to centuries. An eruption raises the reservoir; it cannot hold a 130 ppm to 1 ppm drop
  across the clouds for decades unless the sink itself is a consumed reagent.
- The consumed-reagent version is the only transient that helps. Rimmer et al. 2021, PSJ, arXiv 2101.08582,
  https://arxiv.org/abs/2101.08582 [read, full text]: salts must arrive at about 1e-13 mol cm-2 s-1 (about 6e10 cm-2 s-1)
  with Kzz about 100 cm2 s-1 in the cloud (at our Kzz 1e4 the same formula gives about 100 times more [calc]); exogenous
  dust gives about 1e-17 mol cm-2 s-1, "four orders of magnitude too little"; a recent airburst could give a transient
  that lasts "on the order of the diffusion timescale or ~ 1000 years"; surface dust with 5 wt% salt needs about
  16 Gt yr-1; volcanism at the Fegley & Prinn rate supplies at most 4e-15 mol cm-2 s-1, so rates "need to be (at least) an
  order of magnitude larger", or magmas more volatile-rich; eruption columns reach the cloud base only with high vents and
  several wt% water.
- [calc, rough] Any oxidant or base stored inside the cloud droplets is small against the sink: taking an assumed cloud
  acid column of order 0.1 g cm-2 (about 6e20 H2SO4 cm-2; my assumption, not a measured value), a 1.2e13 cm-2 s-1 demand
  would consume a 1:1 reagent in a few years. A droplet-borne reagent must therefore be renewed every few years, which
  would make the decadal cloud-top SO2 swings (Esposito 1988; Marcq 2013) a possible tracer of supply variations of that
  reagent, not only of SO2 upwelling. This is speculation for the project, not a literature claim.

---

## 4. Carbon, redox state and the oxygen problem

- Lower atmosphere redox: Fegley, Zolotov & Lodders 1997 [snippet only]: CO at 0 km 3 to 20 ppmv; surface fO2 near
  magnetite-hematite; gas-phase equilibrium only below about 0.7 km. Zolotov 2018 review (via Gillmann 2024 [read]): if
  buffered by hematite-magnetite-pyrite, surface minerals could set CO/CO2, SO2/(COS, H2S, S2), H2/H2O. Carbonates appear
  unstable under present conditions with SO2 present (Zolotov 2018, via Gillmann 2024 [read]).
- Gradients: CO increases about 30% from equator to 60 N below the clouds, anti-correlated with OCS (Marcq 2023, via
  Gillmann 2024 [read]); below-cloud SO2 120 to 220 ppm with latitude, minimum at 15 S (Marcq 2021, iSHELL, via Gillmann
  2024 [read]). Project numbers for CO (24 to 31 ppm at 36 km, about 40 ppm at the cloud top) are in
  research_notes/oxygen_sinks.md Section 4 [notes].
- Equilibrium with the surface: Rimmer 2021 [read] found GGchem solutions where gas at the base is consistent with the
  Vega 2 rock composition at 735 K and 90 bar when total O is tuned to give 150 ppm SO2. A 2024 GGchem study reports the
  near-surface atmosphere is close to gas-phase and phase equilibrium with the surface [snippet only]. Above about 1 km
  the atmosphere is in disequilibrium.
- The "oxygen problem": standard photochemical models give O2 columns 2 to 250 times the observed limits (0.3 to 2 ppm;
  column under 8e17 cm-2), and no fix since 2007 works without breaking CO or lab data [notes, oxygen_sinks.md
  Section 1]. Warren & Kite 2023 use a looser modern constraint of under 70 ppm O2 [read]. Bains et al. 2021 PNAS claim
  their NH3 model reproduces SO2, O2 and H2O anomalies (Section 5). Historical note: the "missing oxygen" of Venus in the
  evolution literature (Gillmann 2009/2020; Warren & Kite 2023) is about hundreds of metres of ocean-equivalent water and
  is a different problem from the present-day cloud O2/SO2 budget, though both share the CO constraint.

---

## 5. Iron and phosphorus

### 5a. Surface composition (XRF)
- Table 1a of Filiberto et al. 2025 [read; values from Surkov 1984, 1986 and Barsukov 1986b, as summarized by Treiman
  2007]: FeO(total) 9.3 (Venera 13), 8.8 (Venera 14), 7.7 (Vega 2) wt%; MgO 11.4, 8.1, 11.5; CaO 7.1, 10.3, 7.5; K2O 4.0,
  0.2, 0.1; SO3 between about 0.4 and 1.9 wt% across the three sites (text layout of the SO3 and Cl rows was garbled in
  extraction; Vega 2 SO3 4.7 +/- 1.5 in Rimmer 2021 Table 2 [read], which differs, so check Treiman 2007); Cl under 0.3
  to 0.4 wt%. Venera 14 and Vega 2 are tholeiitic basalts; Venera 13 an alkalic high-K basalt.
- Phosphorus: no surface P value in either table. Rimmer 2021 [read]: "No information is available about phosphorous at
  the Venusian surface." So there is no measured crustal P/Fe ratio to compare with the cloud data.
- Fe/Mn of the three probes implies magmatic fO2 between QFM and IW (Schaefer & Fegley 2017, via Filiberto 2025 [read]).
- Cloud Fe and P measurements (Venera 12 Fe; Vega lower-cloud P of the same order as S between 52 and 47 km, none above
  52 km; Krasnopolsky 1989 model P2O5 + H2O 5 mg m-3) are in research_notes/venus_cloud_iron_insitu.md and
  phosphorus_carrier.md [notes].

### 5b. Delivery to the clouds
- Surface lofting: Woitke 2025 [read abstract] FeS2/Na2SO4/K2SO4 coated particles under 0.3 um reach the cloud base;
  gas-phase FeCl2, NaCl, KCl, SiF4 near the surface at under 2e-12. Rimmer 2021 [read] dust route needs about 16 Gt yr-1
  for SO2 buffering.
- Volcanic: Bains et al. 2022, PNAS, "Only extraordinary volcanism can explain the presence of parts per billion
  phosphine on Venus", https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8851506/ [snippet only]: delivering enough phosphide
  needs at least 21,600 km3 yr-1 of magma, against 0.03 km3 yr-1 in Truong & Lunine 2021; Venus volcanism is expected to
  be effusive. This argues that volcanic P (as phosphide or phosphate ash) is hard to deliver at the needed rate.
- Exogenous: about 20 to 70 kt yr-1 (Earth-like), about 1e-17 mol cm-2 s-1 (Rimmer 2021 [read]). Meteoric iron is a known
  Fe source above the clouds; meteoric smoke Fe removes O2 below about 40 km (Frankland 2017) [notes].
- Ammonia and salts: Rimmer et al. 2021 [read] (hydroxide salts, pH about 1 at 50 km, flux about 1e-13 mol cm-2 s-1);
  Bains, Petkowski, Rimmer & Seager 2021, PNAS 118, e2110889118, "Production of ammonia makes Venusian clouds habitable
  and explains observed cloud-level chemical anomalies", https://pmc.ncbi.nlm.nih.gov/articles/PMC8719887 [snippet only]:
  NH3 (tentatively seen by Venera 8 and PV) neutralizes droplets to ammonium salt slurries, explains SO2, O2 and H2O
  anomalies; abiotic sources (lightning, volcanism, meteorites) judged insufficient, so a biological source is
  favoured. Gillmann 2024 [read] treats both as needing confirmation.
- UV absorber link: Jiang et al. 2024, Science Advances 10, eadg8826, "Iron-sulfur chemistry can explain the ultraviolet
  absorber in the clouds of Venus", https://pmc.ncbi.nlm.nih.gov/articles/PMC10776003 [snippet only]: rhomboclase plus
  acid ferric sulfate plus dissolved Fe3+ match the absorbance; rhomboclase converts to acid ferric sulfate in about 14
  days at 79.2 wt% H2SO4 and about 5 minutes at 97.4 wt%. Gillmann 2024 [read] notes the absorber is "presumably
  sulfur-based" and that Fe-S chemistry is a candidate "even though" debated.

---

## 6. Is the present cloud chemistry a relic of a different past?

- Climate precedent: Bullock & Grinspoon 2001 [read]: after plains emplacement 600 to 1100 Ma, massive H2SO4/H2O clouds
  cooled the surface for 100 to 300 Myr, then gave way to "high, thin water clouds" as SO2 reacted with the surface;
  surface temperatures approached 900 K 200 to 500 Myr after onset; today's clouds "reappeared" with ongoing low-level
  volcanism. So the cloud deck itself is modelled as a geologically young, volcanism-dependent state, not a primordial
  one.
- Life in the clouds as a relic of habitable oceans: Schulze-Makuch et al. 2004 (sulfur-based UV adaptation for putative
  cloud phototrophs); Grinspoon & Bullock 2007; Limaye et al. 2018, Astrobiology (lower-cloud microorganisms could explain
  UV contrasts); Seager et al. 2021 (life cycle with a desiccated-spore depot in the lower haze), listed in
  https://arxiv.org/abs/2009.06474 and https://eos.org/articles/could-life-be-floating-in-venuss-clouds [snippet only].
  The common story is that life retreated to the clouds as the surface became uninhabitable. These rely on a wet past,
  which Turbet 2021 and Constantinou 2024 argue against.
- Bains 2021 (NH3, possibly biological) is the only proposal I found that ties a biological reservoir to the SO2 and O2
  anomalies quantitatively.
- Past oceans leaving salts or organics: I found no paper proposing that evaporites or organics from a past ocean are a
  present source of cloud salts, Fe, P or the UV absorber. Constantinou et al. 2026 [read abstract] note a habitable past
  would have stored about 20 bar CO2 as carbonate, later released; that is a carbon relic, not a cloud one. Fegley &
  Prinn style calcite buffers assume surface calcite, which Filiberto 2025 [read] calls questionable.

---

## 7. Flux comparison used above [calc]

| Process | Flux (cm-2 s-1, global mean) | Basis |
|---|---|---|
| In-cloud SO2 sink in our slow-mixing model | about 1.2e13 | research_notes/oxygen_sinks.md [notes] |
| Rimmer 2021 required salt flux (Kzz 100) | about 6e10 | 1e-13 mol cm-2 s-1 [read] |
| Volcanic SO2, Earth-like 2e10 kg yr-1 | about 1.3e9 | Filiberto 2025 Earth flux [read], spread over 4.6e18 cm2 |
| Volcanic S, 1 km3 yr-1, 0.1 to 0.2 wt% S fully degassed | about 4e8 to 8e8 | 3e12 kg yr-1 magma (Rimmer 2021 [read]); S content assumed |
| Exogenous dust | about 6e6 | 1e-17 mol cm-2 s-1 (Rimmer 2021 [read]) |
| Upper limit O left by H escape (1e25 H s-1) | about 1e6 | Warren & Kite 2023 [read] |
| Net O left by measured H+/O+ escape, solar minimum | about 2e5 (negative at solar max) | Persson 2018 [snippet only] |

Other numbers: Venus area 4.60e18 cm2; atmospheric column 1.42e27 cm-2 (92 bar, mean mass 44, g = 8.87 m s-2); SO2
column 1.2e23 to 1.8e23 cm-2; residence time against a 1.2e13 sink about 300 to 500 yr.

---

## 8. Tests that would discriminate historical explanations

- Cloud-level SO2 and pH/NH3 measurement (Rimmer 2021 [read] proposes measuring droplet pH and below-cloud SO2;
  DAVINCI and the Venus Life Finder concepts aim at this).
- Noble gases: precise Ar/Kr, Xe isotopes and Ne/Ar (Gillmann 2024 [read]) separate extreme from minimal escape, i.e. wet
  versus dry past. DAVINCI also carries an oxygen fugacity sensor (VfOx) for the near-surface redox state (Gillmann 2024
  [read]).
- Plume chemistry near a vent: CO/SO2, OCS/SO2 and SO2/CO2 above the 2e-4 background would identify volcanic SO2
  (Zolotov & Matsui 2002, via Filiberto 2025 [read]); EnVision/VERITAS repeat radar to settle the Magellan change claims.
- Time series: if the in-cloud sink uses a consumable reagent, cloud-level SO2 below 60 km should vary with that reagent;
  if it is pure atmospheric recycling, below-cloud SO2 stays at (1 to 2) x 1e-4 as observed so far (Filiberto 2025
  [read]).
