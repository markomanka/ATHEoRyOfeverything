# Milestone 0.3, fifth part: results against the test plan

> **Note of 30 December 2026.** "Retention beats entry" compared two forms of entry: as coded, M1r raises entry and
> leaves removal untouched (`docs/corrections-2026-12-30.md`, row 3; `docs/translation-ledger.md`, A2). The text below
> is left as written.

27 December 2026. Python reference, maturity level 2 (`docs/roadmap.md`):
reference estimates, not model results. Plan: `docs/test-plan-0.3-retention.md`,
committed in `dbd68ce` before any of this code. Code: `model/endothelium/growth.py`;
tests: `test_retention.py`; fits: `retention_fits.json`, `retention_variants.json`.
Run in CI; scientific failures are reported, not enforced.

## In short

- **No fit explains the acceleration** (none of 64).
- **Retention beats entry in all 32 pairs.** Letting low shear raise the *holding* of
  LDL (M1r), as Steffensen 2015 measured, instead of its *entry* (M1), lowers the misfit
  every time, with no extra parameter. The median falls from 0.84 to 0.71.
- **An early matrix fits the areas but not the matrix.** M13e gives the lowest misfit
  of this part (0.35). It does so by filling 46% of the intima with matrix at day 14 and
  then losing it, while the measured share starts near 12% and grows (Maiwald 2014). It
  is most likely standing in for something else.
- **What is missing now has a size: lipid.** In all 64 fits stained lipid is too low at
  day 28 (0.54 to 0.78 of Ding 2010) and lower still at day 56 (0.23 to 0.55). In the best
  fit lipid reaches the wall at a steady 900 µm² of section per day from week 4 to week 8.
  Ding's stain asks for 1,800, against at most 780 before. **The supply itself must grow.**
- **Smooth muscle needs lipid, not only low shear.** M11a grows a lesion in normal mice in
  all 32 fits; M11d never does.

## Best fit of each combination

Lowest misfit of four (uptake ratio 1 or 3; growth 0.14 or 0.22 per day; the ratio is
always 3). Twelve calibration values; 18 criteria, T10 and T12 left out as planned.

| Run | Growth | Misfit | Passed | Failed |
| --- | --- | --- | --- | --- |
| M1, M11a | 0.14 | 0.84 | 8 | cal, T6, T7, T9, T11, T13, T16, T19, T21, T24 |
| M1, M11a, M13r | 0.14 | 0.77 | 8 | cal, T6, T7, T9, T11, T13, T16, T19, T21, T24 |
| M1, M11a, M13e | 0.22 | 0.51 | 11 | cal, T9, T11, T16, T19, T23, T24 |
| M1, M11a, M13e, M13r | 0.22 | 0.50 | 11 | cal, T9, T11, T16, T19, T23, T24 |
| M1, M11d | 0.14 | 0.85 | 8 | cal, T6, T7, T9, T11, T13, T16, T19, T21, T24 |
| M1, M11d, M13r | 0.14 | 0.77 | 10 | cal, T6, T9, T11, T13, T16, T19, T21 |
| M1, M11d, M13e | 0.22 | 0.51 | 11 | cal, T9, T11, T16, T19, T23, T24 |
| M1, M11d, M13e, M13r | 0.22 | 0.50 | 12 | cal, T9, T11, T16, T19, T23 |
| M1r, M11a | 0.14 | 0.70 | 8 | cal, T6, T7, T9, T11, T13, T16, T19, T21, T24 |
| M1r, M11a, M13r | 0.14 | 0.71 | 10 | T6, T9, T11, T13, T16, T19, T21, T24 |
| M1r, M11a, M13e | 0.22 | 0.35 | 11 | cal, T9, T11, T16, T19, T23, T24 |
| M1r, M11a, M13e, M13r | 0.22 | 0.39 | 11 | cal, T9, T11, T16, T19, T23, T24 |
| M1r, M11d | 0.14 | 0.70 | 8 | cal, T6, T7, T9, T11, T13, T16, T19, T21, T24 |
| M1r, M11d, M13r | 0.14 | 0.71 | 11 | T6, T9, T11, T13, T16, T19, T21 |
| M1r, M11d, M13e | 0.22 | 0.35 | 11 | cal, T9, T11, T16, T19, T23, T24 |
| M1r, M11d, M13e, M13r | 0.22 | 0.39 | 12 | cal, T9, T11, T16, T19, T23 |

M11a and M11d give the same misfit because every calibration group has high
cholesterol; only T24 tells them apart. The best fit is therefore a tie, which goes to
M11d. The highest score, 12 of 18, is M11d with M13e and M13r, with M1 or M1r.

- **All 64 pass** T5, T14, T15, T17, T18, T20 and T22. **None passes** T11 and T16.
- **T11 could not be passed**, and the plan should have said so. M7s makes recruitment a
  constant once it is on, so entry per monocyte cannot rise. In the variant without M7s it
  fails too, because the vessel has closed by day 56.
- **T16 fails on lipid** in every fit. Actin at day 56 comes within a factor of 1.5 in 4.
- **T24 is close to its limit for LDLr−/− on chow.** With M11d the intima at day 42 is
  4,800 to 5,400 µm², against a limit of 5,000 and about 1,000 observed. About 1,600 is
  the healthy lining; most of the rest is macrophages. The 16 passes are those with M13r,
  by a small margin, and should not be read as success. The cause: monocytes enter through
  the activated endothelium and divide (M0, M8) at any cholesterol.

## Calibration

Four fits have all values within a factor of 1.5: M1r with M13r, uptake ratio 3, both
growth rates, with M11a or M11d. **None of 64 keeps lipid outside cells within 20% of the
intima at day 14.** The four calibrated ones hold 25 to 29%, inside the tolerance but not
the limit. The best fit misses calibration by one value, lipid at day 28 (0.65; the limit is
0.67).

## Against the predictions

| Prediction | Outcome |
| --- | --- |
| P-03-30, M11a fails T24 always, M11d always passes | **In part.** M11a fails in 32 of 32. M11d passes the normal mouse in 32 of 32, but LDLr−/− on chow in 16 |
| P-03-31, M1r lowers misfit and day-14 stained lipid in at least three quarters of pairs | **Held.** Misfit in 32 of 32, lipid in 25, both in 25 (78%) |
| P-03-32, M1r passes T22, M1 fails | **Failed.** Both pass: stained lipid inside the collar is at most 1% of upstream with M1r and 4% with M1. T22 does not tell them apart |
| P-03-33, no run without M13e meets the calibration, some with it do | **Failed, the other way round.** Four without it do, none with it |
| P-03-34, T16 fails everywhere | **Held** |
| P-03-35, all lipid at day 14 below 35% of day 28 | **Failed.** 29 to 50%; below 35% in 12 of 64. P-03-29 stays as it is, though its range now looks slightly high |
| P-03-36, fits with M13e above 4,200 µm³ per cell at day 14 | **Held**, but without meaning: 4,800 to 10,600 with it, 4,800 to 9,100 without |

Three of seven held, one in part, three failed.

## What the early filler is

The question of the plan stays open, but the matrix is now the weaker answer.

| | Without M13e | With M13e | Observed |
| --- | --- | --- | --- |
| Misfit, median (best) | 0.87 (0.70) | 0.62 (0.35) | |
| Intima at day 14, over observed | 0.67 to 0.84 | 0.76 to 0.97 | 1 |
| Matrix share, day 14 | 0.15 to 0.38 | 0.18 to 0.47 | 0.12 ± 0.07 |
| Matrix share, day 70 over day 14 | 1.7 to 3.2 | 0.3 to 1.8 | 2.7 |
| T23 | 32 of 32 | 5 of 32 | |

With M13e, 20 of 32 fits switch off the other source of matrix, the smooth muscle of
the intima (its rate sits on the lower bound). Something does fill the intima by day 14,
since adding it halves the lowest misfit. Matrix has the wrong timing, and lipid outside cells is
already above its limit. **Cells that no stain of Ding shows are the candidate left**, as
in Li 2021. That is an inference by exclusion, not evidence: counting nuclei at week 2
would test it.

## Variants of the best fit, refitted

| Variant | Misfit | Passed |
| --- | --- | --- |
| Best fit (M1r, M11d, M13e; 3, 0.22) | 0.35 | 11 |
| Stained share s = 0; 0.30; 1 | 0.24; 0.59; 1.68 | 12; 11; 11 |
| Limit on lipid outside cells lifted | 0.26 | 13 |
| Without M12 (loss of actin, lipid uptake) | 1.23 | 9 |
| Without M7s (recruitment by lesion) | 0.96 | 9 |
| Without M13e | 0.85 | 8 |
| Without M1r (M1 instead) | 0.51 | 11 |
| With M13r | 0.39 | 12 |
| Without M8; F1; M13; M13d | 0.34; 0.35; 0.35; 0.35 | 10; 10; 12; 12 |

Four rules carry the fit: M12, M7s, M13e and M1r. M8 does not matter for the misfit but
decides T5 and T6. The matrix rules of the third and fourth parts (M13, M13d) can go
without loss *in this fit*, because M13e has taken their place.

## What this changes

- **M1r replaces M1 as the working rule.** M1 stays as a switch.
- **M11d replaces M11a and M11c**, upstream of the collar.
- **M13e is not adopted.** It stays as a marker of the missing filler.
- **M7s** stays, with one parameter less than M7 and M10. The two were not compared on the
  same calibration.

Next, to be planned before any code: (1) a supply of lipid that grows with the lesion;
(2) entry and division of macrophages that need lipid; (3) an early population of cells without stain, as a
switch against M13e.

## Limits

- One ring, 0.5 mm upstream, flow feedback off. Shear upstream is taken at 0.38 of normal,
  which may be too low (`docs/flow-and-mechanics.md`).
- Seven or eight parameters on twelve values: tests, not misfit, carry the weight.
- Combinations with M13r and M13e can fit worse than with M13e alone: M13r has a fixed
  strength, so it is not an option the fit can turn down.
- The factor of 1.5 also applies to the limit on lipid outside cells. The plan did not
  spell this out; both readings are given above.
- The twelve targets are group means from two studies; their errors are not weighted.
