# Milestone 0.3, seventh part: what makes smooth muscle grow. Decided before building

> **Note of 2 January 2027.** This part moves to milestone 0.4.0 and will be planned again before any code
> (`docs/roadmap.md`; why: `docs/results-0.3-repair.md`, sections 5 and 7). The text below is left as written.

> **Note of 30 December 2026.** This plan is suspended and has not been built. T26, T27 and the formula of M11p are
> withdrawn, and predictions P-03-45 to P-03-55 stay without outcome until the part is planned again
> (`docs/corrections-2026-12-30.md`, rows 1, 7 and 8, section 4). The text below is left as written.
>
> **Amended on 1 January 2027.** How each test of this page is scored from now on, and which are withdrawn:
> `docs/repair-plan-0.3.md`, section 4. Results will be reported against the old tests and the new.

Dated 28 December 2026, Marco Manca (drafted with Claude). Written and
committed before any code for these rules exists. Changes follow
`docs/roadmap.md`, "When a test may change".

## Why

In the sixth part (`docs/results-0.3-supply.md`) the vessel closed too early in all 60 fits, and the intima hardly followed cholesterol.
The suspicion was smooth muscle. **The present best fit confirms it** (computed, no new code):

| Day 28 | 731 mg/dl | 1,127 mg/dl |
| --- | --- | --- |
| Macrophages per endothelial cell | 0.9 | 2.5 |
| Smooth muscle cells per endothelial cell | 5.8 | 6.6 |

Smooth muscle waits for lipid to enter, then multiplies by the clock. This part asks what it should listen to.

## What the sources say

**Cholesterol controls how many smooth muscle cells a plaque keeps, but not those of the cap** (Carramolino 2024). Mice had plaques in the aortic root after 16 weeks of high-fat diet; then
lipoproteins were brought almost to zero. Cells per section, means read from the graphs:

| | High-fat diet | Lowered, 4 weeks | High-fat diet | Lowered, 12 weeks |
| --- | --- | --- | --- | --- |
| Macrophages | 270 | 110 | 300 | 15 |
| All cells from smooth muscle | 650 | 510 (not significant) | 690 | 320 |
| of these, with actin (cap) | 20 | 30 | 45 | 55 |

- Cells without actin stopped dividing: Ki67 fell from 0.4% to none at 12 weeks. An inflammatory signal inside them (NF-κB) was nearly gone. Cap cells had little of that signal before and after.
- **Two things switch the signal on, and either is enough in culture:** a cytokine of macrophages (TNF), and cholesterol inside the cell itself. So this paper does not decide between lipid and inflammation. It says both.
- Division was rare in these old plaques, and cells were lost at about 0.01 per day (derived). In our model smooth muscle never dies.

**Inflammation is one of the two ways.**

- Mice whose smooth muscle cannot hear IL-1 had plaques over 60% smaller, almost without smooth muscle, after 18 weeks. The same deletion in macrophages did
  nothing (Gomez 2018).
- An antibody against IL-1β, given late, cut the division of smooth muscle in the cap and not its death. Macrophages took its place, and the plaque did not shrink (Gomez 2018).
- In our own model, the collared carotid, blocking the inflammasome (NLRP3) for 4 weeks made the plaque 24 to 27% smaller, with 42% less macrophage area (van der Heijden 2017).
- **One report says the opposite.** ApoE−/− mice without NLRP3 or caspase-1 had plaques of the same size as controls after 11 weeks of diet, with the same share of macrophages and of
  actin-positive smooth muscle; there was no collar. Mice without ASC had more plaque in the aorta (Menu 2011).
- **IL-1 comes in two kinds, and only one needs the inflammasome.** IL-1α acts on the same receptor as IL-1β. ApoE−/− mice on chow, given marrow without IL-1α, had lesions 52% smaller; without
  IL-1β, 32% smaller, at the same cholesterol (Kamari 2011; 6 or 7 mice per group; smooth muscle not measured). Macrophages without IL-1α also released half as much IL-1β, but not the reverse:
  IL-1α comes first. This can reconcile Menu 2011 with Gomez 2018, who removed the receptor and so silenced both. It leaves one question open: why losing IL-1β matters and losing the inflammasome does not.
- The inflammasome fires when macrophages meet cholesterol crystals. **Autophagy holds it back**: without it in macrophages, IL-1β rose in the aorta on Western diet and not on chow, and plaques
  grew (Razani 2012; the general mechanism in Sun 2017).

**Smooth muscle divides near the surface.** Cells of the cap, the outer 15 µm at 6 weeks and 30 µm later, divided about five times more often than those deeper; 94 to 99% of
dividing cells in the cap came from smooth muscle (Misra 2018).

**Growth slows with time.** In the aortic root the smooth muscle cells of a plaque went from 80 to 458 to 936 per section at 6, 12 and 16 weeks (Misra 2018): 0.04, then 0.03 per day.
The intima of Ding 2010 grows by 0.09, then 0.03 per day. In the 60 fits of the sixth part smooth muscle also ends at 0.03 per day after day 28 (median; computed), but only because the
vessel has closed or a fitted limit is reached.

**On chow, smooth muscle takes over later.** It made 37% of foam cells at 27 weeks of age and 75% at 57 weeks; on Western diet about 70% after 6 weeks already (Wang 2019).

**A warning on T25.** Western diet changes more than cholesterol. It also raises glucose (6.9 to 11.6 mmol/l, Ma 2012), and smooth muscle
without a sugar-sensing enzyme gave lesions three times smaller at the same cholesterol (Khanal 2023). In mice without a lipid defect, 16
weeks of Western diet did not change the number of smooth muscle cells in the wall of small gut arteries (Foote 2016).

## The rules

Names provisional until confirmed (`docs/naming.md`). Each rule multiplies the growth rate of smooth muscle.

| Rule | Factor on growth | Free parameters | Basis |
| --- | --- | --- | --- |
| **M11p** Listens to plasma lipid | How far plasma cholesterol exceeds the threshold, 1 at Ding's: (C − 449) / (1,005 − 449). At 731 mg/dl 0.51, at 1,127 1.22 | None | Carramolino 2024; plasma stands for the lipid inside the cell; the straight line is an assumption |
| **M11i** Listens to inflammation | f = 1 − exp(−X), the measure of the sixth part, with X macrophages per endothelial cell | None | Gomez 2018; Razani 2012 |
| **M11p and M11i** together | The mean of the two factors | None | Carramolino 2024: both feed the same signal; the mean is an assumption |
| **M11s** Divides near the surface | 1 for cells within 15 µm of the lumen, 0.2 for the rest. Replaces the limit on the number of cells | None, and one less | Misra 2018 |

- **M11p and M11i are rivals.** M11p says that lipid acts directly; M11i that it acts through macrophages. A third possibility is both, and after Carramolino 2024 it is the best supported.
- **On which cells?** The rules act on all smooth muscle, with and without actin: without IL-1 the cap too lost its cells (Gomez 2018). Carramolino 2024 found the cap untouched. A variant lets the signal
  act on cells without actin only.
- **M11i is the first form of inflammation in the model.** One signal, called IL-1, stands for both IL-1α and IL-1β, and for whatever else macrophages tell smooth muscle. Crystals
  and autophagy are inside it as constants. They become rules of their own later (below).
- **M11s is a brake that grows by itself:** as the lumen narrows its surface shrinks. The mean factor is 1 at 21,000 µm² of intima, 0.41 at 75,000, 0.27 at
  146,000 and 0.24 at 171,000 (computed, outer wall fixed).

**Is it enough?** Arithmetic on the present best fit, days 14 to 42 at 0.22 per day: M11p alone separates 731 from 1,127 mg/dl by up to 80 times in cell number, M11i by about 3.4
times, both together by about 16. Observed: 3.6 times in area. M11p could overshoot; M11i is just at the edge: cell number is not area.

M1r, M1p, M7f, M8f, M11d, M12, M13, M13d and F1 stay. s = 0.15; uptake ratio 3.

## Runs

What growth listens to: the clock (as now), M11p, M11i or both. M11s off or on. Early filler: none or M13e. Entry in the lesion (M1p): 2.5 or 5 times. Growth 0.14, 0.22 or
0.32 per day; 0.32 is the largest measured clone (Chappell 2016), added because the rules mostly slow growth down. **96 fits**, six to eight free parameters.

On the best fit with a signal, refitted: the signal on cells without actin only; loss of cells without actin at 0.01 per day; the lipid inside the cells instead of plasma in M11p; the surface layer 7 and 30 µm; deep cells at 0 and 0.5; f reached with a third or three times
the macrophages; depth limit of M7f at 1; s = 0 and 0.30; each rule removed.

## Calibration and tests

The twelve values of the sixth part. T5 to T7, T9, T11 and T13 to T25 as before. New:

| Test | Data | Read-out | Pass |
| --- | --- | --- | --- |
| **T26** IL-1 signal silenced | At most the effect of a partial block: MCC950, collar, 4 weeks, plaque 0.76 of control at its widest (van der Heijden 2017). At least half of what is left without the receptor on smooth muscle: below 0.4 of control, 18 weeks, brachiocephalic artery (Gomez 2018) | Intima on day 28, signal f of M11i set to 0 from day 0, over the same run with it | 0.2 to 0.9 |
| **T27** Still open at week 8 | 171,000 ± 12,000 µm² of about 196,000 (Ding 2010) | Occlusion on day 56 | At most 0.95 |

T26 cannot be passed without M11i, alone or with M11p. That is meant: a rule that ignores inflammation contradicts these experiments.

**Why the band is wide.** A first draft (27 December, never committed) treated MCC950 as a full block and asked for 0.5 to 0.9. Menu 2011 shows that this is wrong: MCC950 stops the inflammasome,
hence most IL-1β, but not IL-1α. Setting f to 0 is the stronger intervention, so the drug gives only the upper limit. The lower limit is half of Gomez's 0.4, because artery and
duration differ. T26 leaves out what IL-1 does to the endothelium.

Reported, not scored:

- Intima at 1,127 over 731 mg/dl, week 6 (observed 3.6).
- The share of the signal that MCC950 would have to remove for the plaque to reach 0.76 of control. By Menu 2011 it could be small, by Kamari 2011 about a third to a half.
- Smooth muscle and macrophages on day 56 with cholesterol cut to zero from day 28, over the uncut run. Carramolino 2024 after 4 weeks: about 0.8 and 0.4, in plaques that had stopped growing.
- Smooth muscle left on day 56 with the signal at 0 (almost none in Gomez 2018, another artery, 18 weeks).
- Net growth of smooth muscle, days 28 to 56 (0.03 to 0.04 per day in Misra 2018, aortic root).
- Share of foam cells from smooth muscle at week 6, 731 against 1,127 mg/dl. It should be lower at 731 (Wang 2019).

**A run explains the acceleration** if its calibration values are within a factor of 1.5
and it passes all scored tests.

## Predictions

- **P-03-45.** No fit driven by the clock passes T25, with or without M11s.
- **P-03-46.** M11p passes T25 in at least half of its 24 fits; M11i in fewer; both together falls between them.
- **P-03-47.** With M11s, at least half of the fits pass T27; without it, at most a quarter.
- **P-03-48.** M11i passes T26 in at least half of its fits.
- **P-03-49.** M11i lowers smooth muscle early: without M13e its intima on day 14 is below 0.7 of the observed in most fits. The early filler is needed more, not less.
- **P-03-50.** Actin on day 56 rises above that of the sixth part (median 0.28 of the observed) in most fits with M11s, but stays below two thirds.
- **P-03-51.** T14 is passed by at least one fit with M11i, by none without.
- **P-03-52.** No fit explains the acceleration.
- **P-03-53.** In most fits that pass T26, MCC950 would have to remove between a quarter and three quarters of the signal.
- **P-03-54.** With cholesterol cut from day 28, smooth muscle on day 56 is below 0.6 of the uncut run in most fits with M11p or M11i: lower than Carramolino's 0.8, because our lesion is still growing when the cut comes.
- **P-03-55.** The signal on cells without actin only gives more actin on day 56 than the signal on all cells.

## What would change our mind

If M11p passes T25 and M11i does not, lipid acts on smooth muscle directly, or through a signal that macrophages do not carry. If neither passes, the fault is
elsewhere: in M11d, M12 or the matrix. If M11s alone passes T27 and T25, the brake matters and the signal does not. If T26 fails low (below 0.2), other signals share the
work of IL-1. If the share in P-03-53 is close to 1, IL-1α has no room in the model, against Kamari 2011.

**Data that would decide between M11p and M11i.** Dividing smooth muscle (Ki67 with lineage) in the collared carotid at weeks 2 and 4, on chow and on Western diet, with MCC950, with a block of the IL-1 receptor, and with neither. Lipid and actin inside each dividing cell would separate the two inputs of Carramolino 2024.

## What the model still leaves out about inflammation

Marco's remark of 27 December: the model has so far treated immunity too lightly. The sources agree. Apart from entry, division and death of macrophages there is
nothing. This is the order in which it should come in; only the first line belongs to this part.

| Step | What | Where it is described | When |
| --- | --- | --- | --- |
| 1 | One signal from macrophages to smooth muscle | M11i | This part |
| 2 | The signal splits: IL-1β depends on the inflammasome, IL-1α does not, and it raises IL-1β (Menu 2011, Kamari 2011). IL-1β depends on crystals and on **autophagy that wears out**: macrophages of plaques lose it (Razani 2012), and without it smooth muscle dies more (Osonoi 2018) | M2a and F2 in the catalogue; autophagy is new | 0.5.0 |
| 3 | IL-1 also raises adhesion on the endothelium and calls neutrophils | M0, B7 | 0.5.0 |
| 4 | Macrophage states, clearing of dead cells, T cells, IL-10 | B6, F1 to F5, I16, I17 | After 0.5.0 |

**Two cautions.** IL-1β is not simply harmful: blocking it late, or after cholesterol was lowered, thinned the cap and undid part of the benefit (Gomez 2018; Karnewar 2024). And the
inflammasome also needs a first signal, so lipid and inflammation never separate cleanly.

## Reading

Supplied by Marco: Wang 2019 (https://doi.org/10.1161/ATVBAHA.119.312434) and Ma 2012 (https://doi.org/10.1371/journal.pone.0035835), full text, figures not seen; Osonoi 2018
(https://doi.org/10.1080/15548627.2018.1501132), Khanal 2023 (https://doi.org/10.3390/ijms24097899), Meganathan 2025 (https://doi.org/10.1016/j.atherosclerosis.2025.120567), results,
figures not seen; Foote 2016 (https://doi.org/10.3389/fphys.2016.00285), passages; Sun 2017 (https://doi.org/10.2119/molmed.2017.00077), review, about two thirds.
Full text with figures: Menu 2011 (https://doi.org/10.1038/cddis.2011.18), the contrary report the catalogue was looking for; Kamari 2011 (https://doi.org/10.1016/j.bbrc.2011.01.008); Carramolino 2024
(https://doi.org/10.1038/s44161-023-00412-w), accepted version, figures 1, 3 and 4 seen.
Searched for passages and not used: Sfyri and Matsakas 2017 (https://doi.org/10.1186/s12929-017-0346-8), Ramirez-Perez 2022 (https://doi.org/10.1152/ajpheart.00431.2021),
Zhang 2025 (https://doi.org/10.1016/j.critrevonc.2025.104891, cancer).

Meganathan 2025 in one line: smooth muscle without ADAM17 took up more lipid, let less out and turned into macrophage-like cells, with larger plaques at the same
cholesterol. It supports M12 and is not used for growth.

From PubMed Central, results read, figures not seen: Gomez 2018 (https://doi.org/10.1038/s41591-018-0124-5), Misra 2018 (https://doi.org/10.1038/s41467-018-04447-7), Karnewar 2024
(https://doi.org/10.1161/ATVBAHA.124.320800), Razani 2012 (https://doi.org/10.1016/j.cmet.2012.02.011; passages). Abstract only: Jacobsen 2017 (https://doi.org/10.1172/jci.insight.95890), a few cells of the media give all smooth muscle
of a plaque; Newman 2021 (https://doi.org/10.1038/s42255-020-00338-8) and Kozaki 2002 (https://doi.org/10.1016/S0002-9440(10)64415-X), the growth factor PDGF: without its receptor almost no smooth muscle but plaques of the same size, or only a delay.
Already on file: van der Heijden 2017 (https://doi.org/10.1161/ATVBAHA.117.309575), Chappell 2016, Ding 2010, von der Thüsen 2001.
