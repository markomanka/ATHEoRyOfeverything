# Milestone 0.3, second part: results against the test plan

> **Note of 30 December 2026.** Values read on day 56 in runs that close earlier come from a lumen that opens and
> closes; T9 is contradicted by the collar's own data and T11 misreads its source (`docs/corrections-2026-12-30.md`,
> sections 2 to 4; `docs/translation-ledger.md`, G4 to G12). The text below is left as written.

26 December 2026. Python reference, maturity level 2 (`docs/roadmap.md`):
reference estimates, not model results. Plan: `docs/test-plan-0.3-brake.md`,
committed in `238f0a5` before any of this code. Code:
`model/endothelium/growth.py`; tests: `test_brake.py`; fits: `brake_fits.json`;
map: `brake_map.json`. Run in CI; scientific failures are reported, not
enforced.

## In short

- **No run explains the acceleration.** 84 fits pass 3 to 5 of 9 criteria. A
  map of 968 combinations of division rate and depth limit has none that
  passes all.
- **The brake exists but the calibration refuses it.** A depth limit (M10) of
  2 to 13 macrophages per 640 µm² brings the late macrophage area into range,
  but the best fits avoid it, because they need more volume by week 6.
- **The reason is in the data.** The model fills the whole intima with
  macrophages and lipid. In Ding 2010 they stain at most 12% of it at day 14,
  45% at day 28 and 76% at day 56. We were asking macrophages and lipid to
  account for tissue that is neither.
- This also bears on B2 to B4 and on the first part, which were calibrated in
  the same way.

## The calibration asks the wrong thing

| Day | Intima (×10³ µm²) | Macrophage stain | Lipid stain | Either, at least | Either, at most | In the model |
| --- | --- | --- | --- | --- | --- | --- |
| 14 | 21 | 6% | 6% | 6% | 12% | 100% |
| 28 | 75 | 16% | 29% | 29% | 45% | 100% |
| 56 | 171 | 34% | 42% | 42% | 76% | 100% |

(Ding 2010, https://doi.org/10.1152/ajpheart.00308.2009, Fig. 4, read from
bars, ±2 points. The two stains overlap by an unknown amount.) Smooth muscle
actin adds 7, 14 and 16%. The rest, more than 80% of the first lesion, is
unstained: matrix, water, or cells these stains miss.

The B2 to B4 plan chose the ratio of the two stains rather than their shares
because the model lacks smooth muscle and matrix, and then calibrated on total
intimal area, which contains them. That was inconsistent, and it was Claude's
error. Three results follow from it:

- **The early lipid excess** (P-03-6, P-03-13): 10,000 to 14,000 µm² of lipid
  stain at day 14 in every fit, against about 1,300. With no cells yet, only
  lipid can fill a first lesion of the size required.
- **The runaway.** To reach 146,000 µm² at week 6 the fits need more
  macrophages than the animals have, and pick the mechanisms that supply them.
- **The brake is rejected.** With it on, macrophage area at day 56 is right and
  total area at week 6 is short, by tissue the model does not have.

Counted as the stains count it, what the model contains must grow from about
1,300–2,500 to 22,000–34,000 to 72,000–130,000 µm² (days 14, 28, 56): 9- to
26-fold, then 2- to 6-fold. The acceleration of macrophages and lipid is early
and strong, and it does slow down.

## Against the predictions

| Prediction | Outcome |
| --- | --- |
| P-03-8, constant loss changes nothing | **Held.** With loss 0.09 and division raised by 0.09 the macrophage curve is identical to 14 decimal places. The fitted division rises by exactly the loss (0.146, 0.191, 0.236 per day) |
| P-03-9, death rising with the lesion is not enough | **Held** for each source on its own best fit (fails T13) |
| P-03-10, M10 makes late growth near-linear and passes T9 | **Failed.** No calibrated point passes T9: the lowest ratio is 3.5, the line 3.15. Points that pass T9 exist, all with a calibration that fails |
| P-03-11, M8+M10 fails T11; M7+M10 fails T5 and T6 | **Held for T11 and T5.** M7+M10 without loss passes T6, but only because the vessel is nearly closed in both arms by day 56 |
| P-03-12, if any run works it is M7+M8+M10+F1 | **None works.** M7+M8+M10, with or without loss, comes closest (7 of 9 on the map); the doubt about T7 was justified |
| P-03-13, the early lipid excess stays | **Held**, now with a reason |

## Recruitment early, division late: not obtained

Robbins 2013 (https://doi.org/10.1038/nm.3258) has the share of new
macrophages that come from blood falling from 70% to 13%. In 594 calibrated
points the largest fall is from 20% to 13%. Fifteen points pass T5 and T7
together, but by standing on the line (for example 0.509 early, 0.496 late),
not by showing the change; they should not be read as successes. The cause is
structural: recruitment and division both follow the same number of counted
macrophages, so their proportion stays nearly constant. They need different
limits, for instance recruitment by the surface and division deeper.

## Sources not separated by the calibration

With recruitment and division both allowed, the best fit switches one of them
off, and which one depends on lipid uptake. The six calibration values do not
identify the source. The depth limit is not identified either: calibrated
points span the whole grid from 2 upward.

## Weak points of the tests, seen now

Reported, not changed.

- **T9 disagrees with the collar's own data.** Macrophage-stained area in Ding
  2010 grows 4.8-fold between days 28 and 56; T9 asks for 2.1 (at most 3.15),
  from the aortic arch without a collar. Points that pass calibration and T13
  give 3.5 to 4.9. The two measure different things (area, number), but if
  lipid per cell does not rise much they cannot both hold.
- **T6, T10 and T11 mean nothing once the lumen is closed.** Most best fits
  are closed or nearly so by day 56; passes there are artefacts.
- **T5 and T7** should ask for the size of the change, not only for the side
  of 50% on which each falls.

## Limits

- The map has no flow feedback (M6). With M6 the 42 fits pass 3 to 5 of 9,
  like those without.
- The shares of Ding 2010 are read from one figure. The conclusion rests on
  them; they should be checked again against the paper. **Checked, 26 December
  2026:** the axes and methods confirm shares of the intima
  (`docs/test-plan-0.3-wall.md`).

## Proposed next step

Not another mechanism. A recalibration on what the model contains:

1. Calibrate on stained areas (macrophages and lipid, Ding 2010), not on total
   intima.
2. Carry the rest of the intima (smooth muscle, matrix, unstained) as a
   measured share, clearly labelled as input, so that lumen and shear stay
   right, until milestone 0.6 models it.
3. Then rerun B2 to B4 and all the switches of 0.3 on the same terms, with
   separate limits for recruitment and division.

By the rule in `docs/roadmap.md` this is a mistake in the calibration, and the
reason stands on the published shares alone. It needs a dated plan and Marco's
approval before any run.
