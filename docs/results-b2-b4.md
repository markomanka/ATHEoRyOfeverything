# B2 to B4: results against the test plan

> **Note of 30 December 2026.** The calibration of this part uses the lag of M0 and areas on sections; both are
> corrected (`docs/corrections-2026-12-30.md`, rows 2 and 12, section 4). The text below is left as written.

15 December 2026. Python reference, maturity level 2 (`docs/roadmap.md`):
these are reference estimates, not model results. Plan:
`docs/test-plan-b2-b4.md`. Code: `model/endothelium/foam.py`; checks and the
full table: `model/endothelium/test_foam.py` (run in CI; scientific failures
are reported, not enforced).

**Order of work, for the record.** The split was committed on 14 December
(`06e2ed1`). The amendment of 15 December was written before any B2 to B4
code ran, but it is committed together with these results, so its date
cannot be checked independently.

**Correction, 26 December 2026.** The section area used here treats the wall
as flat and understates late growth (11% at the model's week 6). Corrected and
refitted, growth from week 3 to 6 is 2.0-fold instead of 1.9 and every verdict
below is unchanged: `docs/results-0.3.md`. The numbers below are the original ones.

**Calibration found wrong, 26 December 2026.** This calibration uses total intimal
area, but the model holds only macrophages and lipid, which stain at most 12, 45
and 76% of the intima at days 14, 28 and 56 (Ding 2010). The results below stand
as records of what was run; a recalibration is proposed in
`docs/results-0.3-brake.md`.

## Calibration

Three free parameters, four calibration values, least squares on log ratios,
three starting points converging to the same optimum.

| Parameter | Value | Identified? |
| --- | --- | --- |
| Monocyte entry at full adhesion | 0.0074 per 640 µm² per hour (about one monocyte per endothelial cell every 5.6 days) | Yes, by the area time course |
| Extracellular lipid volume per unit of LDL content | 262 µm³ per 640 µm² | Yes, by the composition ratio |
| Lipid uptake by macrophages | Best fit 0, but the objective is nearly flat: 0.891 at 0, 0.921 at 0.01, 0.966 at 0.1 per hour | **No.** The calibration data cannot tell whether foam cells form |

Because uptake is not identified, every test was run with two parameter
sets: the best fit (no uptake) and uptake 0.1 per hour with the other two
refitted. All verdicts below are the same for both: they are robust to
uptake.

The fit itself is poor: the model is 1.8 times too large at week 1 and half
the observed size at week 6. Two of the four calibration values fall outside
the reported spread.

## Tests

| Kind | Item | Model | Observed | Verdict |
| --- | --- | --- | --- | --- |
| Calibration | ApoE−/− Western intima, weeks 1, 3, 6 (×10³ µm²) | 12.8, 37.8, 71.5 | 7 ± 4, 34 ± 25, 146 ± 46 | Fail, pass, fail |
| Calibration | Macrophage to lipid stain, day 28 | 0.58 | 0.55 | Pass |
| Test | Same ratio, day 14 | 0.52 | 1.00 | **Fail** |
| Test | Same ratio, day 56 | 0.62 | 0.81 | Pass |
| Test | Ding intima, days 14, 28, 56 (×10³ µm²) | 22, 43, 80 | 21 ± 8, 75 ± 6, 171 ± 12 (SE) | Pass, **fail**, **fail** |
| Test | ApoE−/− chow intima, week 6 | 40 | 40 ± 53 | Pass (weak: the spread admits almost anything) |
| Test | Donners growth, week 9 over week 5 | 1.67 | 1.31 | Pass (within 1.5×) |
| Reported | Donners intima on the slide, weeks 5 and 9 | 63, 106 | 58.5, 76.7 | — |
| Test | Xing: more macrophages further upstream | No difference | Yes | **Fail**, as expected (no growth front) |
| Known failure | LDLr−/− Western, weeks 1, 3, 6 | 15.8, 45.0, 83.7 | 3, 10, 59 | Carried over from M1 |
| Outside the plan | ApoE−/− sham intima, week 6 | 3.3 | 3 ± 1 | Agrees |

## What the failures say

**Growth is linear in the model and accelerating in the animals.** With
entry set by an endothelium that is fully activated within a week, cells
arrive at a constant rate. Observed intima grows 4.3-fold between weeks 3 and
6 (von der Thüsen) and 2.3-fold between days 28 and 56 (Ding); the model
grows 1.9-fold in both intervals. Fitting the middle forces the model too
large early and too small late.

**The missing volume is not only smooth muscle and matrix.** Converting
Ding's shares into stained areas (shares × intimal area; stains overlap, so
these are approximate): macrophage-stained area 1.3, 12 and 58 ×10³ µm² at
days 14, 28 and 56, lipid-stained 1.3, 22 and 72. The model gives 7.5, 16
and 30 for macrophages and 15, 27 and 49 for lipid. Early, the model has far
more of both than the animals; late, far less. Smooth muscle and matrix
(expected missing, stated in the plan) cannot explain a shortfall in
macrophages and lipid themselves.

**Early composition is wrong in the other direction.** At day 14 the
animals' first lesion holds as much macrophage as lipid stain (and von der
Thüsen 2001 describes the first cells as foam cells); the model's early
lesion is mostly extracellular lipid. Lipid accumulates in the model from
the first week, before cells arrive in number.

**Expected and met:** the shortfall at day 56 and week 6, the missing core,
the absent Xing pattern. **Not expected:** the overshoot at week 1 and the
early composition.

## Candidate explanations (hypotheses, not yet switches)

Each would make accumulation accelerate. None is tuned in here; each is to
become a switch with its own dated test plan, and the tests below are the
ones that would separate them.

1. **Lumen narrowing** lowers shear further as the plaque grows (milestone
   0.3). Predicts acceleration that follows stenosis in time; von der Thüsen
   reports 36% stenosis at week 3 and 85% at week 6.
2. **Macrophages recruit macrophages** (chemokines made by lesional cells, not
   only by the endothelium). Predicts acceleration that follows macrophage
   number, independent of stenosis.
3. **Local proliferation of macrophages.** Predicts acceleration with
   proliferating macrophages in the lesion; testable with Ki67-type data.
4. **Lipid-driven endothelial activation** (M2c, already an option). Predicts
   acceleration that follows lipid content and persists after collar
   removal (P-M2c-1).

The early overshoot of extracellular lipid argues against simply adding
entry: something must keep early LDL retention low until cells arrive, or
make cells arrive before lipid accumulates. That is a separate open point.

## Limits of this step

- Shear stays that of the healthy collared vessel (no lumen feedback).
- No egress, death, smooth muscle or matrix.
- The full identifiability audit of B2 to B4 (as for M0 and M1) is not run;
  calibration from three starts and the uptake profile are reported above.
- Ding's shares were read from figures; Donners has no spread in the
  register.
