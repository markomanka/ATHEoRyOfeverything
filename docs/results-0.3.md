# Milestone 0.3: results against the test plan

> **Note of 30 December 2026.** The failure of T4 is not one of dimension (`docs/corrections-2026-12-30.md`, row 9), T1
> and T2 return as shares of the vessel, and the fits aim at areas with equal weights (`docs/corrections-2026-12-30.md`,
> sections 3 and 4; `docs/translation-ledger.md`, I1 to I8). The text below is left as written.

26 December 2026. Python reference, maturity level 2 (`docs/roadmap.md`):
reference estimates, not model results. Plan: `docs/test-plan-0.3.md`,
committed in `bb99034` before any of this code was written. Code:
`model/endothelium/growth.py`; fits: `growth_fits.json`; checks and the full
tables: `test_growth.py` (run in CI; scientific failures are reported, not
enforced).

## In short

- **No switch explains the acceleration** by the criterion of the plan.
- **Flow feedback (M6) slows growth**, as predicted: the plaque raises its own
  shear and switches its endothelium off.
- **Recruitment by macrophages (M7) and local division (M8) reproduce the
  accelerating area, then run away**: the vessel is full by about day 45 and
  macrophage number grows 36- to 134-fold where about 2-fold was observed.
- **Only division (M8) passes both tests on established disease** (T5, T6),
  and it fails the early one (T7). The two sources are needed at different
  times, as predicted.
- **Endothelial crystals (M2c) did better than predicted**: with M6 off, they
  are the only switch that fits the calibration data and keeps macrophage
  number right. But they do it with lipid outside cells, and the late
  composition is wrong.

## Correction to B2 to B4, found while writing this code

`foam.py` set the intimal thickness as volume over wall area, as on a flat
wall, and then drew that thickness on a curved one. A plaque growing inward
loses volume in that read-out: 5% at 38,000 µm², 11% at 72,000, 32% at
146,000. The error makes late growth look slower, the very result under study,
so it was corrected before any switch was run (section area = volume over ring
length). With the correction and a refit:

| | 15 December | Corrected |
| --- | --- | --- |
| Entry; lipid volume (no uptake) | 0.00741; 262 | 0.00716; 253 |
| Objective, no uptake / uptake 0.1 | 0.891 / 0.966 | 0.781 / 0.855 |
| Intima, weeks 1, 3, 6 (×10³ µm²) | 12.8, 37.8, 71.5 | 12.6, 38.3, 76.6 |
| Growth, week 6 over week 3 (observed 4.3) | 1.9 | 2.0 |

Every verdict of `docs/results-b2-b4.md` is unchanged. Growth is still
near-linear, so the reason for this milestone stands. `foam.py` is kept as it was, as the
record of that result; `growth.py` with all switches off replaces it.

**Calibration found wrong, 26 December 2026.** This calibration uses total intimal
area, but the model holds only macrophages and lipid, which stain at most 12, 45
and 76% of the intima at days 14, 28 and 56 (Ding 2010). The results below stand
as records of what was run; a recalibration is proposed in
`docs/results-0.3-brake.md`.

## Main table

Uptake 0 / uptake 0.1 where they differ. `+` pass, `−` fail. Growth is week 6
over week 3 (observed 4.3); number is T9 (observed 2.1).

| Run | Objective | Growth | Number | Cal. | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| None | 0.78 / 0.86 | 2.0 | 2.1 | − | − | − | − | − | − | + | + | + |
| M6 | 1.17 / 1.26 | 1.7 | 1.8 | − | − | − | − | − | − | + | + | + |
| M6b | 0.91 / 0.99 | 1.9 | 2.0 | − | − | − | − | − | − | + | + | + |
| M7 | 0.09 / 0.13 | 5.2 / 5.4 | 36 / 86 | + | − | − | − | − | − | − | + | − |
| M6+M7 | 0.12 / 0.16 | 5.4 / 5.7 | 48 / 116 | + | − | − | − | − | − | − | + | − |
| M8 | 0.10 / 0.14 | 5.2 / 5.5 | 47 / 134 | + | − | − | − | − | + | + | − | − |
| M6+M8 | 0.14 / 0.18 | 5.5 / 5.7 | 68 / 192 | + | − | − | − | − | + | + | − | − |
| M6b+M8 | 0.10 / 0.14 | 5.3 / 5.5 | 54 / 149 | + | − | − | − | − | + | + | − | − |
| M9, 33 days | 0.59 / 0.74 | 2.2 / 2.1 | 2.9 | − | − | − | − | − | − | − / + | + | + |
| M9, 38 days | 0.62 / 0.76 | 2.2 / 2.1 | 2.8 | − | − | − | − | − | − | − / + | + | + |
| M6+M9, 33 days | 0.95 / 1.13 | 1.9 / 1.8 | 2.2 / 2.4 | − | − | − | − | − | − | + | + | + |
| M6+M9, 38 days | 0.99 / 1.15 | 1.8 / 1.7 | 2.1 / 2.3 | − | − | − | − | − | − | + | + | + |
| M2c | 0.22 / 0.17 | 2.8 / 2.9 | 2.1 | + | − | + / − | − | − | − | + | + | + |
| M6+M2c | 0.48 / 0.42 | 2.1 / 1.9 | 1.8 / 2.0 | − | − | − | − / + | − | − | + | + | + |
| All (not identifiable) | 0.00 | 4.3 | 23 / 43 | + | − | − | − | − | − | − | + | − |

T1 and T2 need both time points. T8 (reported): relative plaque area 0.15 is
reached at days 15 to 25; 0.40 at days 34 to 61, and never within 9 weeks with
M6 alone. S2 (40% plaque with the lumen kept) cannot appear, as stated in the
plan.

## Against the predictions

| Prediction | Outcome |
| --- | --- |
| P-03-1, M6 brakes | **Held, except the front.** Shear at the narrowest ring rises (6.1, 6.8, 7.5 Pa at weeks 5, 7, 9; observed falling 5.0, 3.4, 1.7), stenosis reaches only 39% by week 9, T1 and T3 fail. No front spreads upstream: in one dimension the whole segment upstream of the collar sees the same low shear, so it all thickens together, and T4 fails in every run |
| P-03-2, M9 helps, not enough | **Held.** 2.1 to 2.2-fold against 4.3 |
| P-03-3, M7 and M8 alike on size, apart on source | **Held.** Objectives 0.09 and 0.10; M8 passes T5 and T6, M7 fails both |
| P-03-4, early and late sources differ | **Held.** No run passes T5 and T7 together |
| P-03-5, M2c leads with lipid | **Half wrong.** It does accelerate after lipid crosses its threshold (days 16 to 17). But without uptake it passes the day-14 composition (0.81 against 1.00), which it was predicted to fail; it fails at day 56 instead (0.37 against 0.81) |
| P-03-6, early lipid excess stays | **Held.** Lipid-stained area at day 14: 8 to 17 ×10³ µm² in every single-switch run, about 1.3 in Ding 2010 |
| P-03-7, M7 and M8 overshoot macrophage number | **Held**, by far more than expected. The second half (growth by lipid loading) found no support: T9 does not depend on uptake, and in all but the crystal runs the fit is best at zero uptake |

## What it means

**M8 alone is not plausible, on its own numbers.** The fit needs a net
division rate of 0.14 to 0.17 per day. Labelling in Robbins 2013
(https://doi.org/10.1038/nm.3258; 28% after 1 week, 92% after 4) corresponds
to about 0.05 to 0.09 per day of renewal from all sources together, and resident intimal
macrophages divide at 0.06 to 0.07 per day (Althagafi 2026,
https://doi.org/10.1161/CIRCRESAHA.126.328541). A net rate cannot exceed the
gross one. Held at 0.05 to 0.09, M8 gives growth of 2.5 to 3.5-fold.

**Something accelerates early and brakes late.** Macrophage-stained area in
Ding 2010 (shares × area, approximate) is 1.3, 12 and 58 ×10³ µm² at days 14,
28 and 56: 9-fold, then 5-fold. M7 and M8 match the first two values well (1.0
to 1.9, then 12 to 14) and miss the third by a factor of 5 to 18. The feedback
looks right at first; what is missing is what stops it. Cell death, egress and
crowding are candidates, and none is in the model.

**M2c grows by lipid outside cells.** It multiplies LDL entry, not cell
number; that is why it passes T9 (as the model with no switch does) and why the
late lesion is too poor in macrophages. Its threshold is identified only as a
range (about 14 to 40 without uptake), and two of its constants are
assumptions.

**Flow.** The measured fall in flow (Xing 2018,
https://doi.org/10.1098/rsos.171447) does not accelerate growth even when
imposed (M6b): the endothelium is already almost fully activated by the
collar, so less shear adds little. The one pass of T3 (M6+M2c, uptake 0.1)
comes from an artefact: that parameter set grows a lesion inside the collar,
which the animals do not have.

## Weak points of the tests, seen only now

Reported, not changed (`docs/roadmap.md`, "When a test may change"):

- **T6 on area barely discriminates.** The model with no switch passes it
  (0.82), because half of its lesion is lipid that needs no monocytes. On
  macrophage number the runs separate: 0.50 with no switch, 0.16 with M7, 0.99
  with M8. Lindau 2016 (https://doi.org/10.1007/s00395-016-0535-8) also
  measured macrophage area, so a line on macrophages would be justified by the
  data. To be decided in the next plan.
- **T9 comes from another site.** In the collar itself, macrophage-stained
  area grows about 5-fold between days 28 and 56 (Ding 2010), not 2-fold. The
  two measure different things (area with lipid; number), but the arch may
  understate the collar. M7 and M8 fail against either.
- **T4 cannot pass in one dimension** (see P-03-1).

**Amended the same day.** T6 now also counts macrophages, and only runs with
local division pass it: table of old and new verdicts in
`docs/test-plan-0.3.md`, last amendment. T1 and T2 were found to be
impossible to pass for a correct model, because vessel size differs between
studies; they leave the criterion of the next part
(`docs/test-plan-0.3-brake.md`). The table above is unchanged.

## Limits

- Lesions are not stopped when the vessel is full: areas beyond the lamina
  (198,000 µm²) mean "occluded", not a size.
- Diet start is set at surgery except for von der Thüsen 2001 (affects M9).
  **Correction, 26 December 2026:** for Ding 2010 this is wrong; the diet began 2
  weeks before surgery, as the register says. Corrected in `growth.py` and the M9
  runs refitted: objectives 0.64 / 0.78 (33 days), 0.66 / 0.79 (38 days), with M6
  1.02 / 1.18 and 1.04 / 1.19; growth unchanged. T6 for M9, 38 days, uptake 0,
  goes from fail to pass. The table above is as first run.
- M9 on chow uses the middle of the measured range, 74 days.
- Ranges of the new parameters (objective below 0.2, no uptake): M7 strength
  (`c7`) about 2 to 20; M8 0.10 to 0.17 per day. Wider profiles are in
  `growth_fits.json`.

## Proposed next step

A dated plan for what stops the feedback: M7 and M8 with a loss term and a
limit on crowding, recruitment early and division late, tested on the
macrophage-stained areas of Ding 2010 and on T5, T6 and T7. Before the port to
BioDynaMo, since porting a mechanism that is known to run away would be work
to redo.
