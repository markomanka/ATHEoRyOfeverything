# Milestone 0.3 on the repaired code: results

2 January 2027, Marco Manca (drafted with Claude). Step 3 of `docs/repair-plan-0.3.md`. Python reference, maturity level 2
(`docs/roadmap.md`): reference estimates, not model results. Code: `model/endothelium/test_refit.py`. Fits: `refit_old.json`,
`refit_new.json`, `refit_scans.json`, `refit_explore.json`.

## In short

- **No set of rules passes all five tests** (0 of 96 fits).
- **16 of 96 reproduce the composition measured by Ding 2010 at days 14 and 28.** They are all the fits with both the early matrix
  (M13e) and recruitment by macrophages (M7f), and only those. With eight free parameters for eight values this shows that
  the two are needed here. It does not show that they are right.
- **The course in time holds.** All 16 pass T1 and 15 pass T2, both from the laboratory kept out of the fits. The day on which the
  vessel is three quarters full is 31 to 36 in them, and was not fitted.
- **T28 fails in all 96.** After a collar of one day the model grows a full lesion; the mice had none.
- **T28 measures something else than we thought** (section 5, exploratory): when the lesion is seeded, not whether it can stop. If lipid starts to
  accumulate only after some days, T28 passes, and seven fits are calibrated and pass all five tests. In every one of them
  a collar of two weeks still fills most of the vessel.
- **The intima still ignores cholesterol.** On chow (731 mg/dl) the calibrated fits fill 76 to 99% of the vessel by week 6; about a quarter was observed (40,000 ± 53,000 µm², von der Thüsen 2001).
- **Two of five predictions held. Three failed, one of them in part.**

## 1. Fixed before any fit ran

Written on 2 January 2027, before the first fit. The plan, its tests and its predictions were committed on 1 January 2027
(`a961dbd`, `96d6404`); the code on 2 January (`f2e99ac`). What follows only settles what the plan left open.

1. **Old fits.** The 60 recorded fits of the sixth part are read twice on the repaired code: as recorded, and fitted again to
   the old twelve values. P-03-57 is scored on the first reading, because it speaks of what the repairs alone change.
2. **Rule sets of the new fits.** Supply: none, M1p, M1h, both. Filler: none, M13e, M12e. With and without M13r. All with M1b.
   M1s is gone, because M1b replaces it. Every set runs with and without M7f, because P-03-59 needs the comparison. Two
   growth rates of smooth muscle, 0.14 and 0.217 per day, as in the sixth part: 96 fits.
3. **Free parameters.** Without a filler: entry of monocytes, volume of lipid, recruitment (M7f), founders, limit of smooth
   muscle, loss of actin, matrix, time to fill. Eight for eight values. A filler adds one, so the time to fill is then held at
   10 days. Division of macrophages is held at 0.09 per day, as in the sixth part. **With as many parameters as values a good
   fit proves nothing: only the tests speak.**
4. **Calibrated** means that each of the eight values lies within two of its own errors.
5. **P-03-59:** the macrophage share of day 28 is "reached" between 14 and 18% (the reading error).
6. **P-03-58** is read on the calibrated new fits, by putting the old lag back without a new fit.
7. **Best fit:** the lowest misfit among those that pass most of the five scored tests.
8. **Scans on the best fit.** Fitted again: M14 at 1.4 and 2; s at 0, 0.3, 0.5 and 1; the time to fill at 3, 10 and 24.5
   days; the share that binds at 0.25 and 0.75; the stay of free LDL at 1.3 and 9 hours; the threshold at 300 and 700 mg/dl.
   Read only: the old lag; the curves of the endothelium; M6 and M6b.
9. **T28 is expected to fail in most fits**, as `docs/repairs-0.3.md`, section 4, explains. That was seen before these fits, on
   other parameter values, so it is not counted as a prediction.

## 2. The old fits on the repaired code

| Change from the repairs alone, 60 fits not refitted | Median | Range |
| --- | --- | --- |
| Intima, day 14 | −10% | −13 to −2% |
| Intima, day 28 | −9% | −15 to −4% |
| Macrophages, day 28 | −13% | −16 to −10% |
| Lipid in cells, day 28 | −12% | −18 to −2% |
| Lipid outside cells, day 28 | +86% | +3 to +2,832% |

Fitted again to the old values, the misfit hardly moves (0.19 to 1.00; it was 0.20 to 1.02) and the best set is the same: M1p with M13e.
**So the conclusions of the sixth part about which rule fits better survive the repairs.** What they said about lipid outside cells
does not.

Of these 60, six pass all five new tests. All six use M1s, and none is calibrated on the new values. See section 5.

## 3. The new fits

Misfit: squares of the distance over the error, summed over eight values. Both growth rates of smooth muscle are counted.

| Group | Fits | Calibrated | T1 | T2 | T22 | T24 | T28 | Misfit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M13e and M7f | 16 | 16 | 16 | 15 | 16 | 3 | 0 | 1.3 to 5.5 |
| M7f, no M13e | 32 | 0 | 32 | 8 | 32 | 0 | 0 | 9.5 to 12.3 |
| M13e, no M7f | 16 | 0 | 16 | 15 | 16 | 0 | 0 | 11.5 to 13.8 |
| Neither | 32 | 0 | 20 | 32 | 32 | 0 | 0 | 17.4 to 22.4 |

The 16 calibrated, by misfit:

| Supply | With M13r | Growth 0.217: misfit, day three quarters full, T24 | Growth 0.14 |
| --- | --- | --- | --- |
| M1p and M1h | no | 1.3, 31.5, fails by a hair | 4.4, 31.6, fails by a hair |
| M1p and M1h | **yes** | **2.0, 32.1, passes: the best fit** | 4.7, 31.8, passes |
| M1p | no | 1.9, 31.6, fails | 4.3, 31.7, fails; T2 fails (0.85) |
| M1p | yes | 2.3, 32.4, passes | 4.7, 32.0, fails by a hair |
| M1h | no | 3.5, 34.0, fails | 4.8, 32.7, fails |
| M1h | yes | 4.4, 35.2, fails | 5.3, 33.0, fails |
| None | no | 4.4, 34.3, fails | 5.4, 32.8, fails |
| None | yes | 4.7, 35.6, fails | 5.5, 33.1, fails |

- **Why the early matrix is needed.** Ding's intima at day 14 is 13% of the vessel and only 6% of it stains for each of
  macrophages, actin and lipid. Without M13e the fits fill it with lipid outside cells: 63 to 77% of the intima where M7f is on,
  three errors above the stain.
- **M13e still has the wrong size.** In the calibrated fits matrix is 44 to 60% of the intima at day 14 and 20 to 24% at day 56. What was
  measured (T23, reported only) is about 12% at day 14, and rising. So M13e marks a missing filler, as in the fifth and
  sixth part. What fills the early intima stays open.
- **The supply rules cannot be told apart.** All four variants are calibrated. M1p lowers the misfit, from 4.4 to 1.9. Of the scored tests only T24 favours it, by a hair.
- **T24 is decided at the third decimal.** The healthy intima alone is 0.8% of the vessel and the limit is 1%. The fits that pass are at 0.98 to
  1.00%, those that fail at 1.00 to 1.57%. It should not be used to choose between rules.

**The best fit** (rule of section 1, point 7): M1p, M1h, M13e, M13r, growth 0.217, misfit 2.0. The intima fills 29% at day 21
(observed 36%) and 71% at day 35 (70%, Donners 2005). Stained lipid inside the collar is 0.1% of upstream.

Against the **old tests**, no fit of the 16 passes the old calibration, T11, T14, T19, T23 or T25; all pass T7, T15, T17, T18, T20 and T22.
Of the others: T5 13, T6 4, T9 4, T13 3, T16 4, T21 11, T24 4.

Beside the tests: macrophages are 10 to 13% of the intima at day 35 (36% in Donners 2005), and 8 to 27% at day 56 (34% in Ding 2010).

## 4. Scans of the best fit

| Fitted again | Misfit | T1 T2 T22 T24 T28 |
| --- | --- | --- |
| Space inside the lamina 1.4 times; 2 times (M14) | 2.1; 2.4 | + + + + −; + + + − − |
| Stained share of the lipid outside cells s = 0; 0.3; 0.5; 1 (0.15 in the fits) | 0.0; 5.0; 9.3; 17.8 | + + + − −; the others + + + + − |
| Time to fill 3; 10; 24.5 days | 1.8; 2.0; 2.0 | + + + + − |
| Share of LDL that binds 0.25; 0.75 (0.5) | 1.9; 2.0 | + + + + −; + + + − − |
| Free LDL stays 1.3; 9 hours (4) | 2.0; 2.0 | + + + + − |
| Lipid accumulates above 300; 700 mg/dl (449) | 2.0; 2.0 | + + + + − |

- **The assumptions made for M1b hardly matter**: time to fill, share that binds, stay of free LDL, threshold. That also means these data say nothing about them.
- **What the stain shows does matter.** From s = 0.3 on the best fit is no longer calibrated. The calibration rests on lipid outside cells
  being almost invisible to the stain at day 14, which nobody has measured.

| Read, not fitted again | Misfit | Three quarters full on day | Filled at day 35 (Donners) |
| --- | --- | --- | --- |
| Best fit | 2.0 | 32 | 0.71 |
| Old lag of 24 hours | 2.0 | 32 | 0.71 |
| M6, flow from a fixed pressure drop | 5.4 | 35 | 0.60 |
| M6 with M14 at 2 | 13.1 | 46 | 0.47 |
| M6b, flow as measured by Xing 2018 | 3.0 | 35 | 0.64 |

- **With the old lag the best fit passes all five tests** (T28: 0.018). This is no way out. The lag came from a misreading of Ding 2010
  (`docs/corrections-2026-12-30.md`, row 2).
- **The curve of the endothelium could not be tested as section 1 says.** With flow as an input, shear upstream never changes, so only its
  value at the collar's shear counts. Read with M6 and M6b instead, at a steepness of 2, 8 and 12, the day moves by one at most.

## 5. What T28 measures (exploratory)

**Decided after the 96 fits had been read. Nothing here counts as a test passed.**

**Both loops of `docs/repairs-0.3.md`, section 4, are in the calibrated fits.** Collar for one day, filled at day 56: 50 to 99%. With smooth
muscle that does not divide, 1% in the four fits with neither M1h nor M13r, and 27 to 67% in the other twelve. Without M7f as well, 1 to 3%.
M13r feeds the second loop as M1h does, because matrix adds sites too.

**Then why do the fits with M1s pass?** With M1s lipid starts to accumulate between day 5 and day 7. On the first day no smooth muscle
enters, so there is nothing to grow. M1b opens the same gate at the first site, in the first hour. That was our choice
(`docs/repairs-0.3.md`, section 3, choice 5) and not a finding. So two things were fitted to the new values:

| | Fits | Calibrated | Pass T28 | Calibrated and pass all five | Shortest collar that leaves a lesion |
| --- | --- | --- | --- | --- | --- |
| M1b, any site opens the gate (section 3) | 16 | 16 | 0 | 0 | under 1 day |
| M1b, gate at 0.4 of the sites low shear adds in two weeks | 16 | 16 | 16 | 3 | 1 to 2 days |
| Gate at 0.5 | 16 | 16 | 16 | 2 | 3 to 4 days |
| Gate at 0.7 | 16 | 15 | 16 | 0 | 5 to 10 days |
| M1s with M1r, in place of M1b | 12 | 4 | 12 | 2 | 5 to 7 days |

Calibrated fits that pass T28 and not all five fail T24 or T2, mostly by little.

1. **A delay is enough to pass T28.** Smooth muscle can go on dividing by the clock.
2. **With a collar of two weeks, every calibrated fit of this table fills 54 to 99% of the vessel by day 56**, although shear has been
   normal for six weeks. So what `docs/repairs-0.3.md` said is wrong: T28 does not tell a growth that stops with its cause from one that
   does not. A collar taken off after one to two weeks would.
3. **The shortest collar that leaves a lesion is a number to measure.** It separates the gates above, which all fit Ding equally well.
   We know of no such experiment in this model.
4. **M1s is not rehabilitated.** It acts on entry through M1r, and its saturating removal has no support (ledger, A1, B1). It shows
   that a delay works, not why there is one.

The gate is in the code as `gate_sites`, 0 by default, so nothing above section 5 depends on it.

## 6. Predictions

| Prediction | Outcome |
| --- | --- |
| P-03-56, no fit reaches three quarters by day 42 without M1h or M1p | **Failed**: 20 of 24 do |
| P-03-57, the repairs alone change the intima at day 28 by less than 10% and the lipid outside cells by more than 30%, each in most fits | **Held**: 37 and 42 of 60 |
| P-03-58, the lag changes the intima at day 14 by less than 10% | **Held**: by 1% at most in the 16 calibrated fits. It decides T28 all the same |
| P-03-59, the macrophage share of day 28 is reached only where macrophages recruit | **Failed**: reached in all 48 fits without M7f. What those miss is day 14 |
| P-03-60, fewer than half of the new fits pass T1, and those that fail close too late | **Failed in its main part**: 84 of 96 pass. The 12 that fail all close too late |

## 7. What this changes

- **Milestone 0.3 asked why lesions accelerate.** On the repaired code the course in time is reproduced, by rules that need an early filler nobody has
  identified. So the answer is: possible, not explained.
- **M7f is kept**: the one rule on macrophages that these data ask for. **M13e stays a marker.** Between M1p and M1h nothing is decided.
- **Smooth muscle that grows by the clock stays the main suspect.** It makes the intima blind to cholesterol, and blind to the return of normal shear
  once it is seeded. That is the question of the seventh part, which needs a new plan: T28 alone cannot test it.
- **For the new plan**: when lipid starts to accumulate (the gate), and a test on the removal of a collar after a week or more, if data exist.

## 8. Limits

- One ring, 0.5 mm upstream, flow as an input, shear at 0.38 of normal.
- Up to eight free parameters for eight values. The tests, not the misfit, carry the weight, and two of five (T1, T2) come from the other laboratory.
- Ding's shares for macrophages, actin and lipid were read from bars.
- T28 assumes that the lumen and the flow return at once when the collar is removed. Its limit of 3% is ours.
- The fixed values of section 1 (uptake, division at 0.09 per day, breakdown of matrix, volume of a cell) were not scanned.
