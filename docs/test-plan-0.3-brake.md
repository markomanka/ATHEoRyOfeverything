# Milestone 0.3, second part: what stops the feedback. Decided before building

> **Note of 30 December 2026.** The stated basis of M10 and the reading behind T11 are wrong, T9 is withdrawn for the
> collar, and T13 is to be tested as a share (`docs/corrections-2026-12-30.md`, rows 5 and 6, section 3). No test is
> scored differently until its amendment is written. The text below is left as written.
>
> **Amended on 1 January 2027.** How each test of this page is scored from now on, and which are withdrawn:
> `docs/repair-plan-0.3.md`, section 4. Results will be reported against the old tests and the new.

Dated 26 December 2026, Marco Manca (drafted with Claude). Written and
committed before any code for these rules exists and before any of the
comparisons below has been run. Changes follow `docs/roadmap.md`, "When a
test may change".

## Why

In the first part (`docs/results-0.3.md`), recruitment by macrophages (M7)
and local division (M8) reproduced the early acceleration and then ran away:
macrophage-stained area in Ding 2010 was matched at days 14 and 28 and
exceeded 5 to 18 times at day 56. Neither has anything that stops it.

## A constant loss cannot be the brake

Worked out on paper before choosing the rules. With entry *e*, division *g*
and loss *d* per macrophage, dX/dt = e + (g − d) X. The curve depends on g − d
only: after refitting, a model with loss gives the same curve as one without,
and needs an even faster division to do it. The same holds for M7. A brake must
grow stronger as the lesion grows.

## The rules

Names provisional until confirmed (`docs/naming.md`).

| Rule | Content | Free parameters | Basis |
| --- | --- | --- | --- |
| **F1 (first form)** Silent death | Macrophages are lost at a constant rate *d*; their volume is cleared, the lipid they held returns to the extracellular pool. No corpses or core yet (milestone 0.5). Egress is not added: two studies found none that mattered | None: run at *d* = 0.045 and 0.09 per day | Low: macrophages fell 72% in 4 weeks once recruitment stopped (Potteaux 2011). High: labelling of 92% of aortic macrophages in 4 weeks at constant number (Robbins 2013). In the intima alone the same study gives about 0.05 (Fig. 1f, read from plot) |
| **F1s** Death rising with the lesion | As F1, with *d* rising in proportion to relative plaque area, reaching 0.09 per day at 0.40 | None | No apoptosis seen in fatty streaks, present in later lesions (Lhoták 2016; Cybulsky 2016). It depends on the state of the lesion, not on a clock |
| **M10** Depth limit | Only macrophages near the surface recruit or divide. The number that counts in M7 and M8 is X K / (K + X) per 640 µm² instead of X | K | Monocyte accumulation follows lesion surface area (Swirski 2006); 88% of dividing cells lie at lesion borders (Zhu 2009); dividing cells per section fall as lesions grow (Lhoták 2016) |
| **Occlusion** (always on) | Entry, division and LDL entry stop where the lumen is closed (99%) | None | Geometry; without it areas exceed the vessel |

M7 and M8 are also run together: recruitment early and division late was the
outcome of P-03-4. M2c and M9 are left out of this part, to keep it readable.

## Runs

Three sources (M7; M8; M7+M8), each with seven brakes (none; F1 low; F1 high;
F1s; M10; M10 + F1 low; M10 + F1 high), with M6 off and on, and lipid uptake 0
and 0.1 per hour: 84 fits.

## Calibration

Six values, fitted together on log residuals; at most five free parameters
(entry, lipid volume, c₇, g₈, K):

- von der Thüsen 2001: intima at weeks 1, 3 and 6 (as before);
- Ding 2010: macrophage to lipid stain ratio at day 28 (as before);
- **new:** Ding 2010, macrophage-stained area at days 14 and 28 (1.3 and
  12 ×10³ µm²; shares × intimal area, approximate).

The two new values were looked at in the first part and are therefore used for
calibration, not as tests. The day-56 value was looked at too; it is used as a
test (T13) with that said, because it is what the brake must explain. With six
values and five parameters the full run is barely constrained: every parameter
is profiled, and one that is not identified is reported as such.

## Tests

| Test | Data | Read-out | Pass |
| --- | --- | --- | --- |
| T5 | Late macrophages mostly from division: 13% from blood (Robbins 2013) | Entry share of new macrophages, days 28–56 | Below 0.50 |
| T6 (amended) | Half the monocytes, established disease (Lindau 2016) | Growth kept, days 28–56: lesion area, and macrophage number | Area at least 0.75; number at least 0.62 |
| T7 | Early macrophages mostly from blood: 70% (Robbins 2013) | Entry share, days 0–28 | Above 0.50 |
| T9 | Macrophage number day 56 over day 28: 2.1 (Althagafi 2026) | The same ratio | Within a factor of 1.5 |
| **T10** | Dividing cells per section fall from 3.6 to 1.3 between fatty streak and intermediate lesion, although the lesion is larger (Lhoták 2016) | Divisions per macrophage per day, day 56 against day 14 | Lower at day 56 |
| **T11** | Monocytes entering, per labelled monocyte in blood, rise with the lesion: 395 to 648 per aorta from 20 to 50 weeks of age on high-cholesterol diet (Swirski 2006) | Entry per unit of supply, day 56 against day 14 | At least 1.1 times |
| **T12** | Renewal of macrophages from all sources, 0.04 to 0.09 per day (Robbins 2013) | Divisions per macrophage per day, days 28–56 | At most 0.10 |
| **T13** | Macrophage-stained area at day 56: 58 ×10³ µm² (Ding 2010) | The same area | Within a factor of 1.5 |

Reported, not scored: T1, T2 (see below), T3, T4, T8; the B2 to B4 table;
macrophage loss over 4 weeks when entry is stopped from day 28 (Potteaux
2011: −72%, an input to F1 and therefore not a test).

**A run explains the acceleration** if it passes the calibration values within
their spread (stained areas within a factor of 1.5) and T5, T6, T7, T9, T10,
T11, T12 and T13, at one uptake at least. Runs that qualify together are
reported as not separated, with the experiment that would separate them.

**Sources that disagree.** Robbins 2013 has division dominating late; Lhoták
2016 has it highest early (43% of new cells) and falling. They differ in diet
and method (continuous against pulse labelling). T5 asks what share of new
cells is born in the lesion, T10 how fast each cell divides: both can hold if
entry falls faster than division. If no run passes both, that is reported as a
conflict between the sources, not settled by dropping one.

## T1 and T2 leave the criterion

They cannot be passed by a model that is right, whatever our model does:

- **T1.** In von der Thüsen 2001 an intima of 146,000 µm² goes with 85%
  stenosis, so their vessel measures 172,000 µm² inside the lamina. The
  model's measures 198,000 (Ding 2010). A model that reproduces their intima
  exactly has 74% stenosis and fails.
- **T2.** In Donners 2005 plaque and lumen, brought back to in vivo size with
  the factors of this repository, add up to 155,000 µm² at week 5 and 104,000
  at week 9. The model's lamina is fixed at 198,000.

Both are still computed and reported. They return to the criterion when vessel
size is set per study.

## Predictions, written before any run

- **P-03-8.** F1 alone leaves the curve unchanged: M7 and M8 with F1 run away
  as before, and fail T9, T12 or T13. Certain for the shape (paper argument
  above), up to the lipid returned by dead cells.
- **P-03-9.** F1s slows the late growth but does not stop it: fails T13.
- **P-03-10.** M10 turns late growth from exponential to near-linear: every
  source with M10 passes T9.
- **P-03-11.** M8 with M10 fails T11, since nothing makes entry rise; M7 with
  M10 fails T5 and T6, since nothing is born in the lesion.
- **P-03-12.** If any run explains the acceleration, it is M7+M8 with M10 and
  F1. It may still fail T7: division strong enough late may dominate too
  early. This is the prediction we are least sure of.
- **P-03-13.** The early excess of extracellular lipid stays (day-14 lipid
  stain above 1.5 times the observed 1.3 ×10³ µm²): nothing here acts on it.

## Known limits, stated now

- F1 has no corpses, clearance or core; T10 and T12 test division, not death.
- K is one number for recruitment and division; in reality they may differ.
- The sources for T5, T6, T7, T9, T10 and T11 are aorta, not collared carotid.
- No outward remodelling, smooth muscle or 3D flow, as before.

## Sources for this part

PubMed search, 26 December 2026.

- Potteaux S, et al. Suppressed monocyte recruitment drives macrophage removal
  from atherosclerotic plaques of Apoe−/− mice during disease regression. J
  Clin Invest 2011;121:2025-36. https://doi.org/10.1172/JCI43802 (abstract
  only)
- Swirski FK, et al. Monocyte accumulation in mouse atherogenesis is
  progressive and proportional to extent of disease. Proc Natl Acad Sci USA
  2006;103:10340-5. https://doi.org/10.1073/pnas.0604260103 (abstract only)
- Lhoták Š, et al. Characterization of proliferating lesion-resident cells
  during all stages of atherosclerotic growth. J Am Heart Assoc 2016;5:e003945.
  https://doi.org/10.1161/JAHA.116.003945 (passages with numbers, from full
  text; figures not seen)
- Zhu SN, et al. GM-CSF regulates intimal cell proliferation in nascent
  atherosclerotic lesions. J Exp Med 2009;206:2141-9.
  https://doi.org/10.1084/jem.20090866 (as above)
- Härdtner C, et al. Inhibition of macrophage proliferation dominates plaque
  regression in response to cholesterol lowering. Basic Res Cardiol
  2020;115:78. https://doi.org/10.1007/s00395-020-00838-4 (as above; no
  egress; background)
- Williams JW, et al. Limited proliferation capacity of aortic intima resident
  macrophages requires monocyte recruitment for atherosclerotic plaque
  progression. Nat Immunol 2020;21:1194-204.
  https://doi.org/10.1038/s41590-020-0768-4 (as above; background)
- Robbins 2013, Lindau 2016, Althagafi 2026, Cybulsky 2016: as in
  `docs/test-plan-0.3.md`.
