# Where could the oxygen go? O2 and O sinks, hidden oxidant carriers, and the CO counterpart

Compiled 2026-12-16. Question: our 1D slow-mixing model (lnms_deconvolution/NOTES.md, "Slow O2 mixing model";
so2_budget/02_slow_mixing_model.py) removes SO2 in the cloud with photochemical O2 (5.8e12 O2 cm-2 s-1 above 47 km,
Krasnopolsky 2012), but O2 then builds up to 54 ppm at 70 km (K_cloud = 1e4) and 5 ppm to 3.5e4 ppm across the K scan,
against observed limits of about 0.3 to 3 ppm (column under 8e17 cm-2). This note looks for sinks and for carriers
that could move the same oxidizing power down without appearing as O2. It does not repeat research_notes/so2_depletion.md
(SO2 data, Kzz, Fe/Mn catalysis, NO2 uptake of Ubukata 2025, PV/Venera O2 numbers, Bains NH3); it cites it as [notes].

Tags:
- [V] = I read the source text (full PDF, or the abstract where stated).
- [S] = search snippet, secondary citation or standard textbook value not re-checked here.
- [C] = my own calculation or inference.

Downloads (never executed; text extracted with pdftotext only) are in
/tmp/claude-0/s/021007630995/scratchpad/dl_oxygen/: Krasnopolsky 2012 (k12.pdf), Mills & Allen 2007, Zhang et al. 2012,
Krasnopolsky 2006 (PSS), Jordan et al. 2021 (arXiv 2108.05778), Gillmann et al. 2024 review (arXiv 2404.07669),
Mogul et al. 2025 (JGR Planets reprint via NTRS), Dai et al. 2025 (SSR review). Yung & DeMore 1982 (Yung_82.pdf) and a
US patent (5593652) are image scans with no text layer, so they were not read. aanda.org, Elsevier and Springer article
pages returned 403 or login redirects.

---

## 0. Short answer

1. The known above-cloud O2 sinks (ClCO/ClCO3 cycle, S + O2, SOx and NOx cycles) are already inside the published
   models, and those models still give 2 to 250 times the O2 limit. Every proposed fix since 2007 either breaks another
   observation (CO), lacks lab support, or is unquantified. The "Venus O2 problem" is open in every 2021 to 2026 paper I
   found. Our case (54 ppm at 70 km) is about 100 times worse than the standard models, because we also ask the O2 to
   reach the lower cloud. [V, Section 1]
2. No hidden carrier can do the job [C, Section 2 and table]. Chlorine and nitrogen carriers fail on element budget:
   total chlorine is about 0.4 ppm (HCl) and total NOx about 5.5 ppb, but a 1 O-equivalent carrier would need about
   110 ppm. HOx carriers (H2O2) fail on source: HO2 production is about 3.5e11 cm-2 s-1, so H2O2 production is at most
   about 1.8e11 (1.5% of what is needed). O3 is observed at 10 to 20 ppb, 2000 times below the about 37 ppm needed.
   Droplet-borne carriers (Caro's acid, peroxydisulfate, NOHSO4, Fe(III)) cannot be moved fast enough: the sedimenting
   acid flux of the upper cloud is only about 2e11 to 2e12 H2SO4 cm-2 s-1, so each H2SO4 would have to carry 8 to 80
   O-equivalents, while pure H2SO5 carries 1.
3. Independent of the carrier, the redox counterpart fails [C, Section 4]: each O atom taken from CO2 photolysis leaves a
   CO behind. Oxidizing 130 ppm of SO2 in the cloud with photochemical oxidant should therefore leave about 130 ppm more
   CO above the cloud than below. Observed: about 24 to 30 ppm at 36 to 42 km and about 40 ppm at the cloud top, a rise
   of only 10 to 20 ppm. Because SO2 and CO mix with the same Kzz, this is a Kzz-independent shortfall of about 7 to 20
   times. So photochemistry cannot be the oxidant source, whatever form the oxidant takes.
4. What remains open: an in-cloud, non-photochemical oxidant or O2 source (for example Bains' NH3 chemistry, or real
   O2 in the middle cloud as both PV instruments report, 44 to 49 ppm at 51 to 52 km; Mogul 2025), or a non-redox
   (storage) SO2 sink. Below the cloud, any O2 that leaks down is removed (CO, meteoric smoke, surface Fe(II)), but those
   sinks do not help the cloud-top limit.

---

## 1. Known O2 and O sinks and the standing "O2 problem"

### 1a. Size of each sink in the reference models

- **Krasnopolsky 2012**, Icarus 218, 230 to 246, doi:10.1016/j.icarus.2011.11.012,
  https://www.issibern.ch/teams/venusso2/multimedia/pdf/Krasnopolsky_12.pdf [V, full text]:
  - O2 production 5.8e12 cm-2 s-1: O + ClO (R61) 60%, O + NO2 (R81) 23%, O + O + M 12%, O + OH 5%. "80% of oxygen atoms
    released in these photolyses form O2." CO2 photolysis column 4.03e12 + 6.65e10 (two branches); SO2 photolysis 1.02e13.
  - O2 loss: "The ClCO cycle and (R100) S + O2 are the basic processes of the O2 loss (57% and 43%, respectively)",
    i.e. about 3.3e12 and 2.5e12 cm-2 s-1 [C from the percentages]. ClCO cycle = R70 ClCO + O2 + M to ClCO3 (3.49e12)
    minus R72 ClCO3 + O to CO2 + O2 + Cl (2.68e11). R71 ClCO3 + Cl 3.10e12. R100 S + O2 to SO + O 2.45e12.
  - Other O-atom and O2 channels (column rates, cm-2 s-1): O + CO + M 4.77e10; SO2 + O + M 5.10e11 (H2SO4 route);
    SO + O + M 2.70e12; SO + ClO 2.86e12; NO + O + M 1.17e12 and NO2 + O 1.36e12 (net O + O to O2, so NOx is an O2
    SOURCE above the clouds, not a sink); HSO3 + O2 4.84e10; SO + O2 3.95e10.
  - Chlorine: Cl + Cl + M to Cl2 1.64e13, ClNO + Cl to Cl2 1.0e13, Cl2 photolysis 3.18e13. "The Cl2 mixing ratio peaks
    at 70 km where it is equal to 22 ppb." HCl loss 9.94e10, almost balanced by production. SO2Cl2 8 ppb at 47 km and
    30 ppb at 68 km; SO2Cl2 flux to the lower atmosphere 3.8e9 (text) or 1.9e9 (abstract) [notes].
  - O2 column 7.6e18 cm-2, "exceeds an upper limit of 8e17 cm-2 (Trauger and Lunine, 1983; Krasnopolsky, 2006b) by a
    factor of 10". Raising the ClCO equilibrium constant up to 100 times gives 2e18, "still above the limit", is "not
    supported by the laboratory measurements" and drops cloud-top CO to 1.5 ppm against 40 ppm observed. "Therefore we do
    not have good ideas how to agree the model O2 with the observed upper limit."
  - Lower boundary for O2 at 47 km: deposition velocity 2V = K/H (constant number density), with V = 0.006 cm s-1; for CO
    0.1 V. The CO velocity had to be cut by 10 to keep 40 ppm CO at the cloud top (relevant to Section 4).
  - Ozone: 4e7 cm-3 at 70 to 95 km. O + O2 + M to O3 8.53e12, O3 photolysis 1.52e12, Cl + O3 6.89e12.
- **Mills & Allen 2007**, PSS 55, 1729 to 1740, doi:10.1016/j.pss.2007.01.012,
  https://www.issibern.ch/teams/venusso2/multimedia/pdf/Mills_07.pdf [V, full text]:
  - Limits: "uniform mixing ratios above 60 km of 0.3 to 2 ppm (Traub and Carleton, 1974; Trauger and Lunine, 1983;
    Mills, 1999a). (A mixing ratio of 0.3 ppm corresponds to a column abundance of 1.5e18 cm-2 above 58 km.)" and the
    stricter 8e17 above 62 km (Krasnopolsky 2006).
  - Table 1 O2 columns: nominal 8.6e18; +0.5 sigma ClCO stability 3.1e18; +1 sigma 2.4e18; +2 sigma 2.0e18 cm-2. Each
    step lowers CO too ("reductions in the modeled O2 abundance ... are accompanied by corresponding decreases in the
    modeled CO mixing ratio").
  - Mechanisms listed: (A to C) ClC(O)OO route (Yung & DeMore 1982; verified in the lab by Pernice et al. 2004, but no
    intermediate observed); (D) photocatalytic CO oxidation on or in sulfuric acid aerosol (Mills et al. 2006; Sundaram
    et al. 2007), "requires detailed laboratory confirmation"; (E) O2(c) + CO (Slanger et al. 2006). The PV LGC 44 ppm
    at 52 km is called "marginal and has not been confirmed".
- **Zhang et al. 2012**, Icarus 217, 714, https://www.issibern.ch/teams/venusso2/multimedia/pdf/Zhang_12.pdf [V, full
  text]: takes the ClCO equilibrium constant from the Mills & Allen 1 sigma model "so that we can constrain the total O2
  column abundances to 2e18 cm-2"; result 2.2e18 cm-2; needs 0.4 ppm HCl "to constrain the total column abundances of O2";
  NO 30 ppb, 6 times the observed 5.5 ppb. Includes H2O2, HOCl, Cl2, ClC(O)OO, and ClC(O)OO + SO2 to Cl + SO3 + CO2
  (k = 1e-15).
- **Krasnopolsky 2006**, PSS 54, 1352 to 1359, doi:10.1016/j.pss.2006.04.019 [V, full text, ISSI copy
  https://www.issibern.ch/teams/venusso2/multimedia/pdf/Krasnopolsky_06.pdf]: rederives the Trauger & Lunine (1983)
  762 nm P9 line limit (2 sigma equivalent width 3.5e-5 cm-1, airmass 3 pi/2) as "8e17 cm-2" above a reflecting layer
  at 62 km; Mills 1999a gives 3 ppm above 58 km. Table 1 model columns and ratios to the limit: Krasnopolsky & Parshev
  1981 4e18 (5x); Yung & DeMore 1982 model C 1.5e19 (19x); Mills 1998 nominal 8e18 (10x); Pernice 2004 1 sigma 2e18
  (2.5x). "O2 cannot exist in the hot reducing lower atmosphere of Venus." High eddy diffusion "facilitates transport of
  O2 to a region near 70 km where O2 is effectively destroyed."
- **Yung & DeMore 1982**, Icarus 51, 199 to 247: ClCO3 catalysis, CO + O2 + X to CO2 + XO [S, via K12, Mills, Jordan;
  scan not readable].
- **Bierson & Zhang 2020**, JGR Planets 125, e2019JE006159: O2 column 5e18 to 2e20 cm-2 across cases versus observed
  0.8e18 to 10e18 [notes]; they suggest 2D or 3D transport may be needed [S].
- **Jordan, Rimmer, Shorttle, Constantinou 2021**, ApJ, arXiv 2108.05778 [V, full text]: "no 1D photochemical models to
  date are able to destroy O2 efficiently enough to be consistent with its inferred upper limit, including the model in
  this study"; their Venus O2 is "a factor of about 2 above the inferred upper limit"; "the formation rate of ClCO3 is
  two to three orders of magnitude below any other destruction pathway for O2"; main destruction 70 to 95 km is
  S + O2 to SO + O with SO + hv to S + O (net O2 to 2O); HOx cycles, not Cl, dominate in their model.
- **Dai, Shao, Sheng 2024**, A&A 689, A55, doi:10.1051/0004-6361/202450552 [S, abstract and snippets; full text 403]:
  "superior regulation of the sulfur cycle on O2 at 70 km", a "novel mechanism to eliminate O2 at 70 km that is driven by
  sulfur cycle" (SO near 70 km about 10 times higher than earlier models); quotes a chlorine (Yung & DeMore) column loss
  of about 1.96e11 cm-2 s-1 in 60 to 70 km; model O2 still "significantly exceed[s] the upper limit". Dai et al. 2025
  (SSR 221, 51, "Venus Cloud Research: Progress and Perspectives", doi:10.1007/s11214-025-01176-4) [V, full text]:
  "The stored SO2 in the liquid droplets is proposed to buffer the gases and further contribute to the depletion of O2 in
  the clouds (Dai et al. 2024)"; calls the O2 sources and sinks "issues worth further study".
- **Calder, Shorttle, Jordan, Rimmer, Constantinou 2025**, MNRAS 540, 2432, doi:10.1093/mnras/staf851, arXiv 2505.16543
  [V, first 100k characters of the HTML via fetch summary]: O3 fluxes needed to match observed ozone "raise the O2
  mixing ratio to 10^-3, which violates the upper limit"; a 1 ppm O3 at 100 km needs O2 under 6 ppm there; all known O2
  destruction pathways are in their model, so "an as-of-yet undiscovered chemical pathway is required", which "could
  include salt chemistry in the clouds".
- **Frandsen, Skog, Chao, ..., Mills, Okumura, ..., Winiberg**, EPSC-DPS2025-603, doi:10.5194/epsc-dps2025-603 [V,
  abstract]: Cl + CO to ClCO, then ClC(O)OO to ClO + CO2 "could consume O2 efficiently"; the Cl + CO equilibrium is the
  bottleneck; proposes CO isotope fingerprints. No numbers. A 2025 UV-Vis spectrum of ClCO (PMC12103620) is meant to
  enable kinetic measurements [S].
- **Frankland, James, Carrillo-Sanchez, Nesvorny, Pokorny, Plane 2017**, Icarus 296, 150 to 162,
  doi:10.1016/j.icarus.2017.06.005, https://eprints.whiterose.ac.uk/117499/ [S, abstract via search]: Fe-bearing meteoric
  smoke and dust (about 32 t per day, 34% ablated) oxidize CO with adsorbed O2 (Eley-Rideal, 450 to 680 K); removes
  "nearly all O2 below about 40 km". A lower-atmosphere sink, not a cloud-top one.

### 1b. Proposed fixes since 2007 and status (summary)

| Fix | Effect on O2 | Problem | Source |
|---|---|---|---|
| Raise ClCO stability 1 to 2 sigma (up to 100x K_eq) | 8.6e18 to 2.0e18 | still 2.5x the limit; CO drops to 1.5 ppm vs 40 observed; not supported by lab K_eq | Mills & Allen 2007; K12 [V] |
| Colder 84 to 90 km (minus 6 K) | small | used in all Mills cases | Mills & Allen 2007 [V] |
| Aerosol photocatalytic CO oxidation (Scheme D) | could lower O2 | qualitative lab only; also lowers CO | Mills 2006; Sundaram 2007 via Mills 2007 [V] |
| O2(c) + CO (Scheme E) | proposed | unquantified | Slanger 2006 via Mills 2007 [V] |
| High eddy diffusion | moves O2 to 70 km sink | still above limit | K06 [V] |
| HOx catalysis (updated kinetics) | factor about 2 above limit | needs confirmation | Jordan 2021 [V] |
| Sulfur cycle and SO at 70 km, SO2 stored in droplets | lowers O2 near 70 km | still above limit; full text not read | Dai 2024 [S]; Dai 2025 [V] |
| Meteoric smoke Fe surfaces | removes O2 below 40 km | does not affect cloud-top column | Frankland 2017 [S] |
| ClCO isotope chemistry, new ClCO kinetics | target bottleneck | no numbers yet | Frandsen EPSC-DPS2025-603 [V abstract] |
| "Salt chemistry in the clouds" | speculative | unquantified | Calder 2025 [V] |

3D modelling: the Venus PCM (Stolzenbach, Lefevre, Lebonnois, Maattanen 2023, Icarus, doi:10.1016/j.icarus.2023.115447)
makes the polar cloud-top ozone layer by downward transport of O2 "about 50 ppmv" over the poles in the mean meridional
circulation [V via Gillmann et al. 2024 review, arXiv 2404.07669; Stolzenbach full text not read]. So even the 3D model
carries tens of ppm O2 near 70 km in places, far above the 0.3 to 3 ppm spectroscopic limits (which are disk averages
weighted to low and middle latitudes, OWN caution [C]).

---

## 2. Alternative oxidant carriers

Common framework [C]: our model needs 1.2e13 O-equivalents cm-2 s-1 (1 O-equivalent = 2 electrons, i.e. one S(IV) to
S(VI)) delivered to 48 to 62 km. In the K = 1e4 run, O2 (2 O-eq per molecule) reached 54.1 ppm at 70 km while carrying
1.16e13 O-eq (5.8e12 O2). A carrier with n O-eq per molecule mixed with the same Kzz and the same source and sink
shape needs 54.1 x (2/n) x (1.2e13/1.16e13) ppm at 70 km, i.e. 112/n ppm. Catalysts (NOx, Fe, Cl cycling) do not reduce
the requirement: their oxidizing power is borrowed from O2 or O atoms and must be refilled at the same rate.

### 2a. O3
- Observed: SPICAV-UV nadir, permanent layer near 70 km above 50 deg latitude, peak about 20 ppbv near 80 N (cold
  collar), about 10 ppbv near 60 S; abstract: VMR peaks 10 to 20 ppbv, column 0.1 to 0.5 DU (Marcq et al. 2019, Icarus
  319, 491) [V via Gillmann 2024 review text; S for the abstract]. Nightside 0.1 to 1 ppm at about 100 km (Montmessin et
  al. 2011, SPICAV stellar occultation) [V via Calder 2025]. Jordan 2021 quotes 550 ppb at 105 km and 10.8 ppb at 65 km
  [V]. SOIR upper limits at about 80 km in Mahieux et al. 2024, Icarus 409, 115862 (abstract units garbled in indexes) [S].
- Modelled: about 4e7 cm-3 at 70 to 95 km (K12) [V]; 1D models fall well below observed O3 (Jordan 2021) [V].
- Reaction with S(IV): aqueous O3 + SO2.H2O k about 2.4e4 M-1 s-1 (Hoffmann 1986, standard value) [S]; no data in
  75 to 98 wt% H2SO4 found.
- Needed [C]: about 37 ppm (if the O2 product is reused) to 112 ppm. Observed 10 to 20 ppb. Excluded by about 2000x.

### 2b. H2O2, and Caro's acid (H2SO5) and peroxydisulfuric acid (H2S2O8) formed from it in the acid
- Observed on Venus: no published H2O2 limit found (searches returned only Mars: TEXES 10 ppbv 2 sigma, Herschel 2 ppb)
  [S]. SOIR HO2 upper limit 99.5 +/- 62.2 ppb at about 80 km (Mahieux 2024) [S].
- Source bound [C]: H + O2 + M to HO2 is 3.54e11 cm-2 s-1 in K12 [V]; even if every HO2 made H2O2 (2HO2 to H2O2 + O2),
  H2O2 production is under 1.8e11 cm-2 s-1, 1.5% of 1.2e13. H2O above the clouds is only about 1 to 3 ppm, so this
  cannot be scaled up without a large H source.
- Chemistry in acid: H2O2 + H2SO4 equilibrates to H2SO5 in strong acid (Russ. J. Phys. Chem. 2006 on H2O2 forms in
  concentrated H2SO4, https://link.springer.com/article/10.1134/S0036024406120041) [S]. SO2 or sulfurous acid with H2O2
  or Caro's acid in strong sulfuric acid reacts near stoichiometrically within about 10 s at room temperature (US patent
  5593652, process data, no rate law; scan not readable) [S]. Aqueous kinetics: H2O2 + S(IV) at pH 0 to 4.5 (McArdle &
  Hoffmann 1983, J. Phys. Chem. 87, 5425) [S]; HSO5- + S(IV) k1 = 1.21e6 M-1 s-1 at 5 C (Betterton & Hoffmann 1988)
  [S]. So the reaction itself is fast; supply is the limit.
- Needed [C]: 112 ppm as gas, or, as a droplet-borne peroxide, 8 to 80 O-eq per sedimenting H2SO4 (Section 3b).
  Verdict: excluded by source (HOx) and by transport.

### 2c. Chlorine species (Cl2, ClO, HOCl, ClOO, ClCO3, SO2Cl2)
- Observed: HCl about 0.4 ppm (K12 lower boundary 400 ppb; Zhang 2012 needs 0.4 ppm) [V]; ClO 2.3 +/- 0.5 ppb at 85 to
  100 km or 2.6 ppb in a layer at 90 km (Sandor & Clancy 2018, Icarus, doi:10.1016/j.icarus.2018.04.022, JCMT) [S]; Cl2,
  HOCl, ClOO, ClCO, ClCO3, COCl2 not observed; Mills 1998 predicted Cl, Cl2, S2O2, ClSO2 at about 1e16 cm-2 above 58 km,
  K06 asked for searches [V].
- Modelled: Cl2 22 ppb at 70 km; SO2Cl2 30 ppb at 68 km (K12) [V].
- Element budget [C]: total chlorine is about 0.4 ppm. A Cl carrier would need 112 ppm (Cl2, HOCl), 75 ppm (ClO),
  45 ppm (ClOO). Even all chlorine as ClOO gives about 1% of the requirement. Net oxidizing power that chlorine itself
  adds is set by net HCl destruction, under 1e11 cm-2 s-1 (K12 total HCl loss 9.94e10, almost balanced by
  production) [V], i.e. under 1%.
- Reaction with S(IV): Cl2 + SO2 + 2H2O to H2SO4 + 2HCl is fast in water (standard) [S]; no 75 to 98 wt% data found.
  ClC(O)OO + SO2 included at 1e-15 cm3 s-1 in Zhang 2012 [V].
- Verdict: excluded as a stoichiometric carrier; as a catalyst it only redistributes the same O2.

### 2d. Nitrogen species (NO2, NOHSO4)
- Observed: NO 5.5 +/- 1.5 ppb below 60 km (Krasnopolsky 2006, Icarus 182, 80, IRTF) [V via K12 boundary condition];
  SOIR upper limits at about 80 km: NO2 0.47 +/- 0.32 ppm, NO 6.15 ppm, N2O 0.14 ppm (Mahieux 2024) [S]; HCN under
  0.5 ppbv and NH3 under 0.3 ppbv at the cloud top (Encrenaz et al. 2024, A&A, doi:10.1051/0004-6361/202451495) [V,
  Crossref abstract].
- NOHSO4: proposed for large cloud particles by Watson et al. 1979 (GRL 6, 743), who noted this needs at least ppm odd
  nitrogen [S]; lead chamber chemistry (Sill 1983) [notes]. NO2-driven SO2 uptake needs about 5 ppm NO2 (Ubukata 2025)
  [notes].
- Element budget [C]: needed 112 ppm NO2 or 224 ppm NOHSO4 (0.5 O-eq each, N(III) to N(II)) against about 5.5 ppb NO.
  In the lead chamber cycle NO must be reoxidized by O2 (2NO + O2), so the O2 requirement is unchanged. Above the
  clouds NOx is a net O2 producer (23% of O2 production in K12) [V].
- Verdict: excluded as carrier; a catalyst at best.

### 2e. SO3
- SO3 is already S(VI): it makes H2SO4 but does not oxidize S(IV). Its oxidizing equivalents are counted in the cloud-top
  H2SO4 production, 5.7e11 cm-2 s-1 (K12) [notes]. Zhang 2012 model B: SO3 0.1 ppb at 96 km [V]. Not a carrier.

### 2f. Fe(III)
- PV aerosol reanalysis: about 16 to 20 wt% ferric sulfate in middle and lower cloud aerosol (Mogul et al. 2025, JGR
  Planets, doi:10.1029/2024JE008582) [V]. Fe(III) to Fe(II) is 0.5 O-eq per Fe and must be reoxidized (by O2 or by an
  unknown photo-oxidation) to act more than once. Rate laws in concentrated acid unverified [notes].
- Budget [C]: as a one-shot oxidant moved by settling droplets, it would need 16 or more Fe per sedimenting H2SO4 (see 3b),
  impossible. Exogenous Fe input (meteoric, 32 t per day, Frankland 2017) is about 2e5 Fe atoms cm-2 s-1 [C], negligible.
  As a catalyst it needs O2 at the full 6e12 rate.

---

## 3. O2 consumption in and below the clouds

### 3a. In-cloud reductants (oxidant consumers) and their supply
- Upward fluxes at 47 km in K12 [V via notes]: OCS 2e10, H2O 1.2e12, HCl 3.9e9 cm-2 s-1; CO downward 6.4e11. OCS 2.5 to
  4 ppm at 33 km (VIRTIS-H, anticorrelated with CO) [S]; H2S near ppmv below cloud base in Venus PCM (M. Lefevre 2026),
  under 23 ppb at cloud top (Krasnopolsky 2008) [S]; polysulfur reservoir a few ppmv (M. Lefevre 2026) [notes].
- [C]: OCS, H2S, Sx and Fe(II) supplies are each 1e10 to 1e11 cm-2 s-1 or less, 2 to 3 orders below 6e12 O2. They cannot
  hide the O2 inside the cloud. CO is abundant (about 30 to 45 ppm), but CO + O2 needs a catalyst; in-droplet CO oxidation
  (Mills "Scheme D") would remove O2 by recombining it with CO, which removes exactly the oxidizing power that was to
  oxidize SO2.
- In-cloud O2 measurements: PV LGC 43.6 +/- 2.9 ppm at 51.6 km and 16 +/- 1 ppm at 41.7 km; PV LNMS reanalysis 49 +/- 6
  ppm at 51.3 km and 19 +/- 2 ppm at 42.2 km (Mogul et al. 2025) [V]. Mogul: at 52 km both were taken "before aerosol
  capture" and "suggest that the middle clouds possess atmospheric O2 and/or unidentified and non-clog inducing atmospheric
  compounds that released O2 immediately after collection"; at about 42 km both instruments "collected aerosols and
  measured the ensuing evolution of O2 during the thermal decomposition of H2SO4" (artefact) [V]. During H2SO4
  decomposition in the inlet more than 95% of the expected O2 was lost (reaction with aerosol components, CH4 calibrant
  or the tantalum inlet) [V]. Venera 14 GC 18 +/- 4 ppm (35 to 58 km) [notes]. Mills & Allen 2007 call the PV value
  marginal and implausible [V].
- [C] If 44 to 49 ppm O2 at 52 km is real, it cannot come from above: our K = 1e4 model gives 0.1 ppm at 52 km while
  already violating the cloud-top limit by 20x. It would require an in-cloud O2 source (e.g. Bains et al. 2021 NH3
  chemistry, reaction 3 makes O2) [notes].

### 3b. Droplet transport capacity [C]
- Upper cloud acid loading assumed 1 to 3 mg m-3 of 85 wt% acid (order of magnitude for modes 1 and 2; Knollenberg &
  Hunten 1980 values not re-checked) gives 5e12 to 1.6e13 H2SO4 cm-3, a "mixing ratio" of only 0.8 to 2.4 ppm at 60 km.
  With settling speeds 0.03 to 0.1 cm s-1 (r about 1 um, slip-corrected Stokes), the sedimenting acid flux is 1.6e11 to
  1.6e12 H2SO4 cm-2 s-1, consistent with the 5.7e11 photochemical production. Carrying 1.2e13 O-eq needs 8 to 80 O-eq per
  H2SO4. Pure H2SO5 has 1, H2S2O8 has 0.5 per S. Eddy mixing of particles does not help: the particle-phase carrier would
  need about 112 ppm O-eq, 50 to 140 times the acid's own mixing ratio.

### 3c. Below the clouds and at the surface
- Thermochemistry: surface fO2 10^-21.7 to 10^-20.0 bar, near the magnetite to hematite boundary; equilibrium only below
  about 0.7 km; hematite forms in a more oxidizing disequilibrium zone above (Fegley, Zolotov, Lodders 1997, Icarus 125,
  416) [S, abstract]. Free O2 is not stable in the lower atmosphere (K06 [V]; Dai 2025 [V]).
- Meteoric smoke Fe sites remove O2 below about 40 km (Frankland 2017) [S]. CO (20 to 30 ppm) is the bulk reductant.
- Surface capacity [C]: 6e12 O2 cm-2 s-1 = 3.1e-4 mol O2 cm-2 yr-1, enough to oxidize 0.09 g FeO cm-2 yr-1, i.e. about
  0.3 cm yr-1 of basalt with 10 wt% FeO. Volcanic resurfacing of order 1 km3 yr-1 is about 2e-4 cm yr-1 globally, about
  1400 times less. The surface could be a sink only for a much smaller flux, and the O2 would be met by CO first anyway.
- No published flux estimate for O2 deposition at the surface was found. K12 imposes 2V = 0.012 cm s-1 at 47 km [V].

---

## 4. The CO counterpart: a carrier-independent test [C]

- Every O atom from CO2 photolysis leaves one CO (net CO2 + SO2 to CO + SO3 if the O ends in sulfate). O from SO2
  photolysis leaves SO, which must end as reduced S (Sx aerosol flux only 5.5e8 cm-2 s-1, K12 [notes]) or recombine.
  In K12 the export of oxidizing power is the H2SO4 flux (5.7e11) and it is balanced by the CO flux down (6.4e11) [V].
- So oxidizing 1.2e13 S(IV) cm-2 s-1 in the cloud with photochemical oxidant, in any form, needs a downward CO flux of
  about 1.2e13 through the cloud. At K = 1e4 and n about 9e18 cm-3 that is a CO gradient of about 13 ppm per km, about
  230 ppm across 48 to 65 km. Since both SO2 and CO mix with the same K, the CO excess at the cloud top over the cloud
  base should equal the SO2 deficit, about 130 ppm, for any K.
- Observed CO: 23 +/- 2 ppm (equator) to 32 ppm (60 S) at about 35 km (Tsang et al. 2008, VIRTIS-M); 24 +/- 3 to
  31 +/- 2 ppm at 36 km (Marcq et al. 2008, VIRTIS-H); 23 +/- 5 ppm at 36 km (Pollack 1993) [S]; about 40 ppm at the
  cloud top (Irwin 2008 VIRTIS; Krasnopolsky 2010b), twice the 19 ppm of K12's free-deposition case [V via K12].
  Rise through the cloud: about 10 to 20 ppm.
- Shortfall: 130 / (10 to 20) = 7 to 13 times, or 11 to 23 times using the flux numbers (capacity 5e11 to 1e12 at
  K = 1e4). This holds for any oxidant carrier and does not depend on Kzz. Caveats: horizontal (Hadley) transport,
  OCS to CO conversion in the lower cloud (adds CO below, which makes the test stricter), and CO oxidation below the
  cloud by the returning oxidant (that recycles the same O, it does not create oxidant).
- Implication: photochemistry can supply at most about 1e12 O-eq cm-2 s-1 to the cloud at K = 1e4, about 5 to 10% of the
  SO2 sink. The SO2 sink needs either a non-photochemical oxidant whose reduced partner is not CO, or no oxidant at all
  (storage: salts, NH3, dissolution-release, as in so2_depletion.md Section 4).

---

## 5. 2023 to 2026 papers on hidden oxidants, droplet chlorine chemistry and O2 limits

- Aoki, Sagawa, Karyu, ..., Robert, Vandaele, Marcq, "A Search for Molecular Oxygen at the Cloud Top of Venus with
  Subaru/HDS", EPSC2026-294, https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-294.html [V, abstract]: R about
  160,000, 17 June 2025, several minutes integration, favourable Doppler shift, multiple O2 lines combined. Prior limits
  "3 ppm for 1974 and 1995, and 0.3 ppm for 1982". No new number in the abstract.
- No 2023 to 2026 SOFIA, TEXES or JCMT search for ground-state O2 was found. SOFIA/GREAT detected atomic O at 90 to
  120 km (Hubers et al. 2023, cited by Dai 2025) [S]. The O2 1.27 um airglow (about 1 to 1.5 MR) shows O2 is produced
  but gives no ground-state column (Mills & Allen 2007) [V].
- Calder et al. 2025 MNRAS (ozone requires unknown O2 sink, maybe cloud salt chemistry) [V].
- Mahieux et al. 2024 Icarus 409 (SOIR limits on O3, NO2, HO2, H2CO, NH3, HCN, N2O, NO) [S].
- Encrenaz et al. 2024 A&A (PH3 3 ppbv, HCN 0.5 ppbv, NH3 0.3 ppbv cloud-top limits) [V, abstract].
- Mogul et al. 2025 JGR Planets (PV O2 in clouds partly real, partly pyrolysis) [V].
- Dai et al. 2024 A&A and Dai et al. 2025 SSR (sulfur cycle and droplet-stored SO2 deplete O2) [S, V].
- Frandsen et al. EPSC-DPS2025-603 (ClCO kinetics and isotopes) [V, abstract].
- Ubukata et al. 2025, Egan et al. EPSC2026-491, Mendi-Martos et al. EPSC2026-821 (droplet NOx and salt chemistry)
  [notes].
- No 2023 to 2026 paper modelling chlorine oxidants (Cl2, HOCl) dissolved in Venus cloud droplets was found.
- Not found: any Venus observation or upper limit for H2O2, Cl2, HOCl, ClOO, ClCO3, Caro's acid or peroxydisulfate.

---

## 6. Carrier table

Required abundance at 70 km to carry 1.2e13 O-eq cm-2 s-1 at Kzz 1e4, if the carrier followed our O2 profile shape
(O2 54.1 ppm at 70 km for 1.16e13 O-eq): 112 / n ppm, where n = O-equivalents per molecule [C].

| Carrier | O-eq per molecule | Required at 70 km | Observed or element limit | Verdict |
|---|---|---|---|---|
| O2 | 2 | 56 ppm | under 0.3 to 3 ppm; column under 8e17 above 62 to 65 km (Trauger & Lunine 1983; K06; Mills 1999) | Excluded, 20 to 200x |
| O3 | 3 (1 if O2 product not reused) | 37 to 112 ppm | 10 to 20 ppb at 70 km, high latitudes (SPICAV, Marcq 2019); 0.1 to 1 ppm at 100 km night | Excluded, about 2000x |
| H2O2 | 1 | 112 ppm | no Venus limit found; source under 1.8e11 cm-2 s-1 from HO2 production (K12) | Excluded by source, 70x |
| Cl2 | 1 | 112 ppm | not observed; model 22 ppb; total Cl (HCl) about 0.4 ppm | Excluded by Cl budget, 280x |
| ClO | 1.5 | 75 ppm | 2.3 to 2.6 ppb at 85 to 100 km (JCMT, Sandor & Clancy 2018); total Cl 0.4 ppm | Excluded |
| HOCl | 1 | 112 ppm | not observed; total Cl 0.4 ppm | Excluded |
| ClOO, ClCO3 | 2.5, 1 | 45, 112 ppm | not observed; ppt-level intermediates; total Cl 0.4 ppm | Excluded |
| SO2Cl2 | 1 (Cl2 equivalent) | 112 ppm | model 8 to 30 ppb; flux down 2e9 to 4e9 (K12) | Excluded |
| SO3 | 0 (already S(VI)) | not applicable | 0.1 ppb model at 96 km; counted in 5.7e11 H2SO4 production | Not a carrier |
| H2SO5 (Caro's acid), H2S2O8 | 1 per S (droplet-borne) | 8 to 80 per sedimenting H2SO4 | no observation; fast reaction with S(IV) in strong acid (patent, aqueous kinetics) | Excluded by transport, about 10 to 80x |
| NO2 | 1 (catalytic) | 112 ppm | NO 5.5 ppb (K06 IRTF); NO2 under 0.47 ppm at 80 km (SOIR) | Excluded as carrier |
| NOHSO4 | 0.5 (catalytic, droplet) | 224 ppm | total NOx about 5.5 ppb | Excluded |
| Fe(III) | 0.5 (catalytic, droplet) | 224 ppm or 16+ Fe per sedimenting H2SO4 | 16 to 20 wt% ferric sulfate in PV aerosol (Mogul 2025); exogenous Fe 2e5 cm-2 s-1 | Excluded as carrier; catalyst only |
| Any photochemical carrier (CO test) | any | needs about 130 ppm more CO at cloud top than base | CO rises only 10 to 20 ppm (24 to 30 ppm at 36 km to about 40 ppm at cloud top) | Excluded, 7 to 20x, Kzz independent |

URLs used: https://www.issibern.ch/teams/venusso2/multimedia/pdf/Krasnopolsky_12.pdf ;
https://www.issibern.ch/teams/venusso2/multimedia/pdf/Mills_07.pdf ;
https://www.issibern.ch/teams/venusso2/multimedia/pdf/Zhang_12.pdf ;
https://www.issibern.ch/teams/venusso2/multimedia/pdf/Krasnopolsky_06.pdf ; https://arxiv.org/pdf/2108.05778 ;
https://arxiv.org/pdf/2404.07669 ; https://academic.oup.com/mnras/article/540/3/2432/8142531 ;
https://ntrs.nasa.gov/citations/20250009634 ; https://link.springer.com/content/pdf/10.1007/s11214-025-01176-4.pdf ;
https://meetingorganizer.copernicus.org/EPSC2026/EPSC2026-294.html ;
https://meetingorganizer.copernicus.org/EPSC-DPS2025/EPSC-DPS2025-603.html ; https://eprints.whiterose.ac.uk/117499/ ;
https://api.crossref.org/works/10.1051/0004-6361/202451495 ; https://ui.adsabs.harvard.edu/abs/1997Icar..125..416F/abstract ;
https://resolver.caltech.edu/CaltechAUTHORS:20150820-073728512 ; https://authors.library.caltech.edu/records/kh8q2-t0392/latest ;
https://www.issibern.ch/teams/venusso2/multimedia/pdf/Marcq_08.pdf ; https://resolver.caltech.edu/CaltechAUTHORS:TSAjgre08
