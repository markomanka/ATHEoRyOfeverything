# Milestone 0.3, fourth part: results against the test plan

> **Note of 30 December 2026.** Late in a run the split of lipid between macrophages, smooth muscle and the space
> outside cells depends on the step, and with it T17, T20 and the lipid stain (`docs/corrections-2026-12-30.md`,
> sections 2 and 4; `docs/translation-ledger.md`, H6 and H7). The text below is left as written.

26 December 2026. Python reference, maturity level 2 (`docs/roadmap.md`):
reference estimates, not model results. Plan: `docs/test-plan-0.3-lipid.md`,
committed in `25a6004` before any of this code. Code:
`model/endothelium/growth.py`; tests: `test_lipid.py`; fits: `lipid_fits.json`,
`lipid_variants.json`. Run in CI; scientific failures are reported, not enforced.

## In short

- **No run explains the acceleration**, but the obstacle of the third part has
  mostly gone. The misfit falls from 2.0 to 0.41, and 5 of 48 fits meet the whole
  calibration, the first to do so with smooth muscle and matrix.
- **Division at the measured rate is enough for the shift from blood to
  division.** With 0.09 per day, 16 of 16 fits pass T5 and 8 pass T14. This went
  against the prediction. With 0.04 none does.
- **What still fails is late.** At day 56 actin is a fifth to a half of what Ding
  2010 finds, in all 48 fits, and macrophages are too few in 46.
- **The gain rests on lipid nobody has seen.** In every fit, unstained lipid
  outside cells fills 35 to 53% of the intima at day 14. The plan called
  anything above 20% hard to believe. The less of it the stain shows, the better
  the fit, down to none.
- Matrix breakdown (M13d) changes nothing that is tested.

## Best run of each combination

Lowest misfit of four (uptake ratio 1 or 3; growth 0.14 or 0.22 per day; it is
always 1 and 0.22), stained share 0.15. Out of 17 criteria.

| Run | Misfit | Passed | Failed |
| --- | --- | --- | --- |
| M7, M11a | 0.46 | 8 | cal, T5, T6, T10, T11, T13, T14, T16, T19 |
| M7, M11a, M13r | 0.42 | 9 | cal, T5, T6, T10, T11, T13, T14, T16 |
| M7, M11c | 0.46 | 8 | cal, T5, T6, T10, T11, T13, T14, T16, T19 |
| M7, M11c, M13r | 0.41 | 9 | cal, T5, T6, T10, T11, T13, T14, T16 |
| M7+M8 0.04, M11a | 0.46 | 9 | cal, T5, T6, T10, T13, T14, T16, T19 |
| M7+M8 0.04, M11a, M13r | 0.42 | 10 | cal, T5, T6, T11, T13, T14, T16 |
| M7+M8 0.04, M11c | 0.46 | 9 | cal, T5, T6, T11, T13, T14, T16, T19 |
| M7+M8 0.04, M11c, M13r | 0.42 | 10 | cal, T5, T6, T11, T13, T14, T16 |
| M7+M8 0.09, M11a | 0.47 | 12 | cal, T9, T10, T13, T16 |
| M7+M8 0.09, M11a, M13r | 0.43 | 13 | cal, T11, T13, T16 |
| M7+M8 0.09, M11c | 0.47 | 12 | cal, T9, T10, T13, T16 |
| M7+M8 0.09, M11c, M13r | 0.43 | 13 | cal, T10, T13, T16 |

The misfit does not tell the sources apart (0.41 to 0.43 with M13r); the tests
do. The highest score, 14, is M7+M8 at 0.09 with uptake ratio 3 (misfit 0.44).
The five calibrated fits have growth 0.14, uptake ratio 3 and M13r, and pass 7 to
9. All 48 fits pass T7, T12, T15, T17, T18 and T20; none passes T16.

Not every pass means something:

- **T12 is decided by the plan**, as its amendment says. The amendment also says
  that every run fails T10. That was wrong: 27 pass, because the lumen closes
  before day 56 and division stops there, or by differences in the third digit.
  T10 still tests nothing here.
- **T6 (area), T11 and T15** are read at day 56 in vessels that have often closed.
  T15 passes because the vessel is full.

## Against the predictions

| Prediction | Outcome |
| --- | --- |
| P-03-22, misfit below 1, day-14 lipid still above a factor of 1.5 | **First half held** (0.41 to 0.74). Second half at the edge: 1.42 to 1.57, 25 of 48 above 1.5 |
| P-03-23, the fit improves steadily as s falls, s = 0 is best | **Held.** Misfit 2.12, 0.85, 0.41, 0.16 at s = 1, 0.30, 0.15, 0. As written then, a warning |
| P-03-24, all pass T7, all fail T5 | **Failed.** All pass T7. At 0.09 per day all 16 pass T5 (late share from blood 0.21 to 0.31); at 0.04 none (0.57 to 0.65) |
| P-03-25, M13d too weak to matter | **Held.** Switching it off changes T21 in no fit, and the intima at week 6 by −0.5 to +7% |
| P-03-26, T20 passes at s = 0.15 with uptake ratio 3, fails at s = 1 | **Held.** It passes with ratio 1 too |
| P-03-27, three times the starting lipid changes no verdict | **Held** |
| P-03-28, M12a changes the misfit by at most 10%, T17 easier, T18 harder | **Failed.** Misfit 0.41 to 0.58; T17 and T18 pass either way |

## Why it fits now

Stained lipid rises 17-fold in Ding between days 14 and 28. In these runs lipid
as a whole rises only about 2.5-fold. The rest of the rise is **transfer**: lipid
that the stain misses outside cells is taken up by smooth muscle cells and
macrophages, where the stain shows it. In the run below lipid outside cells falls
from 7.4 to 1.9 ×10³ µm² while lipid in cells rises from 0.7 to 17.7.

That is a mechanism, and it can be tested without the model: **all lipid in the
wall at day 14, stained or not, should be 35 to 50% of that at day 28**, where
Oil Red O shows 6%. Total cholesterol measured chemically, or filipin beside Oil
Red O, on collared carotids at the two times would settle it.

It also has a cost. The lipid volume per unit of LDL is a free parameter, and
the fit uses it to fill the early intima, where Ding stains almost nothing. The
real filler may be water and proteoglycan laid down early, which the model has no
rule for: matrix comes only from smooth muscle cells and is 4% of the intima at
day 14.

## The best run, changed one thing at a time

M7, M11c, M13r; ratio 1; growth 0.22. Misfit 0.41, 9 passed.

| Change | Misfit | Passed |
| --- | --- | --- |
| s = 0 | 0.16 | 10, calibrated |
| s = 0.30 | 0.85 | 7 |
| s = 1, the old read-out | 2.12 | 5 |
| s rising from 0.15 to 1 | 0.36 | 7, calibrated |
| M12a on | 0.58 | 9 |
| M13d off; at 0.05 | 0.42; 0.41 | 9; 9 |
| Starting lipid times 3 | 0.43 | 9 |
| M6 on | 0.43 | 8, calibrated |
| Without M7 | 1.75 | 7 |
| Without M10 | 0.46 | 8 |
| Without F1 | 0.42 | 10 |
| Without M12 (smooth muscle takes up no lipid) | 0.96 | 7 |
| Without matrix | 0.50 | 9 |
| Without M13r | 0.46 | 8 |

Recruitment by macrophages (M7) and lipid uptake by smooth muscle (M12) are the
rules the fit cannot do without.

### Exploratory, decided after seeing the fits

The best run by misfit has no division, so the read-outs were also tried on
M7+M8 at 0.09 (M11c, M13r, ratio 1, growth 0.22), which passes more tests:

| | Misfit | Passed | Failed |
| --- | --- | --- | --- |
| s = 0.15, as planned | 0.43 | 13 | cal, T10, T13, T16 |
| **c₇ without upper bound** | 0.39 | **14, calibrated** | T11, T13, T16 |
| s = 0 | 0.16 | 13, calibrated | T9, T11, T16, T19 |
| s = 0.30 | 0.85 | 9 | cal, T6, T9, T11, T13, T14, T16, T21 |
| s rising | 0.37 | 11, calibrated | T9, T10, T16, T17, T18, T20 |

**The strength of recruitment (c₇) sits on its upper bound, 100, in 43 of 48
fits.** The bound was set in the first part and is now too low. Freed, c₇ runs to
15,000 while the depth limit falls to its own bound: only their product is
fixed by the data. The meaning is simple. Entry is slow until the first
macrophages arrive, then constant. Recruitment behaves as a switch, not as a
strength.

## Earlier parts, read again

Recorded fits, not refitted. Number of fits whose lipid values are within a
factor of 1.5, and whose whole calibration is:

| Part | Fits | Old read-out: lipid, all | s = 0.15: lipid, all |
| --- | --- | --- | --- |
| First | 30 | 30, 14 | 0, 0 |
| Second | 84 | 84, 84 | 0, 0 |
| Third | 108 | 0, 0 | 0, 0 |

s = 0 and 0.30 give the same counts as 0.15. The calibrations of the first two
parts therefore depended on the old read-out, and their lipid parameters should
not be quoted. Their conclusions about the shape of growth do not use the stain
and stay.

## Limits

- One ring of the vessel for all fits except M6. No depth within the plaque.
- The stained share is unknown in mice; 0.15 rests on one deposit in one rabbit.
- Lipid set free by dead foam cells joins the unseen pool, although it is mostly
  the kind Oil Red O shows.
- Founders of smooth muscle remain 30 to 130 times those counted by Chappell 2016.
- With trigger c the intima inside the collar is still too thick: 6, 50 and 56
  against 0, 5 and 14 ×10³ µm².
- No run qualified, so nothing was profiled. Parameters are not estimates.

## Proposed next step

1. **Fill the early intima with something other than unseen lipid**: a rule for
   early water and proteoglycan, and a limit on lipid outside cells. If the fit
   survives, the transfer mechanism stands on firmer ground.
2. **Let smooth muscle cells regain actin near the surface.** This is the cap,
   planned for 0.6, and the likely reason why T16 fails in all runs.
3. **Write recruitment as a switch** with one parameter instead of c₇ and the
   depth limit.

## Added on 26 December 2026: the fits fail in a normal mouse

No number above changes. Read at 100 mg/dl of cholesterol, all 48 fits still grow
an intima upstream of the collar: 5,200 to 9,200 µm² at day 14, over 40,000 at day
28. In normal mice none is seen at 2 weeks (Steffensen 2015,
https://doi.org/10.1161/ATVBAHA.115.305874). Smooth muscle enters in the model
because shear is low, whatever the lipid, so **triggers M11a and M11c are refuted
as written, upstream of the collar**, and the five calibrated fits with them. At day 14 the fits also hold
6,900 to 9,400 µm³ per cell, against 2,000 to 4,200 derived from later lesions.

Next plan: `docs/test-plan-0.3-retention.md`.
