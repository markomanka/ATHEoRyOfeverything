# Milestone 0.3, sixth part: results against the test plan

> **Note of 30 December 2026.** "About an eighth is still open at day 56" is wrong: on Ding's sections the intima fills
> 98% of the vessel. In the code the closure does not hold, and T25 no longer counts as a scored test
> (`docs/corrections-2026-12-30.md`, rows 1 and 13, section 3). The text below is left as written.

27 December 2026. Python reference, maturity level 2 (`docs/roadmap.md`):
reference estimates, not model results. Plan: `docs/test-plan-0.3-supply.md`,
committed in `dc14495` before any of this code. Code: `model/endothelium/growth.py`;
tests: `test_supply.py`; fits: `supply_fits.json`, `supply_variants.json`.
Run in CI; scientific failures are reported, not enforced.

## In short

- **No fit explains the acceleration** (none of 60).
- **The supply of lipid is no longer what is short.** If LDL entry rises with the lesion (M1p), the
  stain grows by 1,200 to 3,600 µm² of section per day after week 4, against 1,800 in Ding 2010 and 500 to
  1,200 without a supply rule. The best misfit so far: 0.20.
- **The vessel now closes too early, in all 60 fits**: between day 34 and day 52. In Ding 2010 about an eighth is still open at
  day 56. After closure nothing enters, so lipid on day 56 measures the closure as much as the supply.
- **Once a lesion has started, the model hardly notices cholesterol.** This is the main finding. From 731 to
  1,127 mg/dl the observed intima at week 6 grows 3.6 times (40,000 to 146,000 µm²); in the model 1.0 to 1.4 times. T25,
  added to catch a runaway supply, fails in all 60, *also without any supply rule*. The 64 fits of the fifth part fail it too.
- **The likely cause is smooth muscle.** It needs lipid to enter (M11d), but then multiplies at a fixed rate. This is
  an inference from the composition, not yet a test.

## Best fit of each combination

Lower misfit of the two growth rates. Twelve calibration values; 19 criteria, T10 and T12 reported only.

| Supply | Filler | Growth | Misfit | Passed | With M13r: growth, misfit, passed |
| --- | --- | --- | --- | --- | --- |
| None | none | 0.14 | 0.73 | 9 | 0.14, 0.72, 9 |
| None | M13e | 0.22 | 0.40 | 10 | 0.22, 0.40, 11 |
| None | M12e | 0.14 | 0.73 | 9 | 0.14, 0.67, 9 |
| M1p | none | 0.14 | 0.63 | 9 | 0.14, 0.80, 9 |
| **M1p** | **M13e** | **0.22** | **0.20** | **11** | 0.22, 0.37, 9 |
| M1p | M12e | 0.14 | 0.61 | 9 | 0.14, 0.64, 10 |
| M1h | none | 0.14 | 0.66 | 9 | 0.14, 0.71, 10 |
| M1h | M13e | 0.22 | 0.31 | 11 | 0.22, 0.38, 12 |
| M1h | M12e | 0.14 | 0.66 | 9 | 0.14, 0.66, 10 |
| M1p and M1h | none | 0.14 | 0.63 | 9 | 0.14, 0.80, 9 |
| M1p and M1h | M13e | 0.22 | 0.20 | 12 | 0.22, 0.38, 9 |
| M1p and M1h | M12e | 0.14 | 0.62 | 9 | 0.14, 0.64, 10 |
| M1s | none | 0.14 | 0.69 | 9 | 0.14, 0.80, 9 |
| M1s | M13e | 0.22 | 0.24 | 12 | 0.22, 0.35, 12 |
| M1s | M12e | 0.14 | 0.69 | 9 | 0.14, 0.77, 9 |

The highest score, 13 of 19, is M1p with M1h, M12e and M13r at growth 0.22 (misfit 0.75, calibration just missed).

- **All 60 pass** T7, T15, T17, T18, T20, T22 and T24. **None passes** T14, T16 and T25.
- **T24 is no longer close to its limit.** LDLr−/− on chow reaches 1,900 to 3,800 µm² (limit 5,000; it was 4,800 to 5,400).
  Recruitment and division that need lipid (M7f, M8f) did this.
- **T14 is lost**, and all 64 fits of the fifth part passed it. With M7f new macrophages keep coming from blood: early over late 1.2 to 1.8, at least
  2 needed. T11 asks for the opposite, entry per monocyte that rises, and passes in 6. No fit passes both.
- **T16 fails on actin** in 58 of 60 (0.11 to 0.66 of the observed), and on lipid in 53.

## Calibration

24 of 60 have all values within a factor of 1.5; in the fifth part 4 of 64. **Six keep lipid outside cells within 20% of the
intima at day 14**, for the first time; all six have M1p. The best fit meets both.

## Against the predictions

| Prediction | Outcome |
| --- | --- |
| P-03-37, M1p or M1h lowers the misfit in every pair | **In part.** M1h in 12 of 12, by little (median 0.73 to 0.67). M1p in 8 of 12 (0.73 to 0.66); all four exceptions have M13r |
| P-03-38, M1h alone leaves lipid at day 56 too low in every fit | **Held**: 0.28 to 0.51 of the observed |
| P-03-39, M1p passes the lipid half of T16 in at least half | **Failed**: 3 of 12 (0.36 to 0.81), because the vessel has closed |
| P-03-40, M1p with M1h: at least half overshoot | **Held by its wording, not by its idea.** All 12 fail T21 and T25, but M1p alone does the same, and no fit has too much lipid at day 56. Adding M1h to M1p changes almost nothing |
| P-03-41, T24 passes everywhere, below 3,000 µm² | **In part.** Passes in 60 of 60; six fits with M1s are above 3,000 |
| P-03-42, M12e passes T23 more often than M13e, with a best misfit within 20% | **In part.** T23 in 16 of 20 against none; but its best misfit is 0.61 against 0.20 |
| P-03-43, actin at day 56 too low in most, no run explains the acceleration | **Held**: too low in 58 of 60 |
| P-03-44, M1s lowers the misfit in at least 9 of 12 and passes the lipid half in at least half | **Failed** on both: 6 of 12, and 1 of 12 |

Two of eight held in full, one by its wording only, three in part, two failed.

**What the plan said would change our mind.** "If M1p fails T25 or T21 wherever it passes T16, entry must depend on something that stops." M1p does fail both
wherever it passes the lipid half. But T25 fails without M1p as well, so the condition cannot be read as it was written: the
fault lies elsewhere, and hides the answer.

## Why the intima ignores cholesterol

| | 731 mg/dl | 1,127 mg/dl | Ratio |
| --- | --- | --- | --- |
| Observed, week 6 (von der Thüsen 2001) | 40,000 ± 53,000 µm² | 146,000 ± 46,000 | 3.6 |
| Best fit | 157,000 | 196,000 (closed) | 1.25 |
| Same, without a supply rule | 114,000 | 160,000 | 1.4 |
| All 60 fits | 110,000 to 197,000 | | 1.0 to 1.4 |

In the best fit at 731 mg/dl, week 6, smooth muscle with its lipid is 107,000 of the 157,000 µm². Its rules use
cholesterol only as a switch: enter if lipid accumulates, then grow at 0.14 or 0.22 per day up to a limit. Lipid,
macrophages and matrix follow in their wake. The observed value at 731 is very uncertain, but even 40,000 + 53,000
is below every fit.

## The early filler

- **M12e does not do its job.** Smooth muscle that arrives without actin is used by the fits (4 to 74% of founders), but
  lowers the misfit by 0.05 at most without M13r and by 0.03 to 0.17 with it, and the intima at day 14 stays at 0.6 to 0.8 of the observed.
- **M13e keeps the lowest misfits and the wrong timing**: matrix is 29 to 51% of the intima at day 14 and then falls. No fit with it passes T23.
- What fills the early intima is still open. Counting nuclei at week 2 would still decide it.

## Variants of the best fit, refitted

| Variant | Misfit | Passed |
| --- | --- | --- |
| Best fit (M1p, M13e; growth 0.22) | 0.20 | 11 |
| Entry 2.5 times in the lesion; 10 times | 0.18; 0.29 | 13; 10 |
| f reached with a third of the macrophages; three times | 0.25; 0.21 | 10; 11 |
| Depth limit 1; 20 | 0.17; 0.20 | 13; 10 |
| M1p with M1s | 0.28 | 11 |
| M1s instead, half of the sites at 200; 900 mg/dl | 0.56; 0.26 | 10; 11 |
| Stained share s = 0; 0.30 | 0.26; 0.26 | 12; 11 |
| Without M12 (loss of actin, lipid uptake) | 1.12 | 6 |
| Without M13e | 0.77 | 9 |
| Without M7f | 0.62 | 11 |
| Without M1p | 0.40 | 10 |
| Without M1r (M1 instead) | 0.21 | 11 |
| Without M13; M13d; F1 | 0.21; 0.21; 0.19 | 11; 11; 11 |
| Without division; division always | 0.19; 0.20 | 11; 10 |

- **None of the 21 variants passes T25** (112,000 to 196,000 µm²). It does not depend on any choice made here.
- **Entry 2.5 times, or a depth limit of 1, does better than what we fixed**: 13 of 19, and T21 passes. With the depth limit of 1, T14 passes too. Seen after the
  fact: candidates for the next plan, not results.
- **M1r no longer matters once M1p is on.** Its advantage in the fifth part was partly a stand-in for supply.

## What this changes

- **M1p becomes the working rule for supply**, with a doubt about its size (2.5 or 5 times). M1s fits less well but is not excluded: only the
  experiment in the plan can separate them.
- **M1h is not adopted**: it changes little alone and nothing beside M1p.
- **M7f and M8f replace M7s and M8**, because the threshold in cholesterol holds with them. T14 is the price.
- **M12e is not adopted.** M13e stays a marker of the missing filler.
- **T25 stays**, unchanged. It found a fault that earlier parts had missed.

Next, to be planned before any code: **growth of smooth muscle that depends on lipid, or is slowed by something**, tested first on T25 and on
the day the vessel closes. Then the size of M1p and the depth limit of M7f.

## Limits

- One ring, 0.5 mm upstream, flow feedback off, shear at 0.38 of normal, as before.
- Seven or eight parameters on twelve values: tests, not misfit, carry the weight.
- One fit with M12e ended 0.004 above the same fit without it, which it contains: the search is not perfect, by about that much.
- The step from 731 to 1,127 mg/dl compares chow with a Western diet, which differ in more than cholesterol.
- The rates of the stain are read from day 28 to the day of closure, a period that differs between fits.
