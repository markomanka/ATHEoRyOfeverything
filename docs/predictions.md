# Predictions written before the data

Each entry is dated and written before the data that test it were looked at.
An entry is never edited after the comparison; the outcome is added below it,
including when the prediction fails.

## M4, lymphatic drainage

Status: 14 December 2026, Marco Manca. Amendments suggested by others are
added below with their date and author, never written over. Written from
published sources only (main source: Wagner et al. 2026,
cardiac lymphatics in aging mice, https://doi.org/10.1038/s44161-026-00870-y;
myocardium, not artery wall), before any data on vessel-wall lymphatics
were seen.

Planned form of M4: lymphatic export becomes a fraction *f* of the clearance
term of M1, with two separate knobs, vessel density and uptake per vessel
(open "button" against closed "zipper" junctions); immune cells leave by the
same route once B2 to B4 exist.

- **P-M4-1 (sufficiency).** Lowering lymphatic drainage alone, without a
  collar and at wild-type cholesterol, gives retention of plasma proteins and
  more macrophages, but no lesion. M4 alone is not sufficient.
- **P-M4-2 (threshold).** With M1 calibrated, M4 at fraction *f* lowers the
  plasma cholesterol at which a lesion starts upstream of a constrictive
  collar; the size of the shift follows from *f* and is to be computed when
  M4 is written.
- **P-M4-3 (composition).** Once macrophages exist in the model, losing
  drainage raises the macrophage share of the lesion without raising LDL
  entry.
- **P-M4-4 (separating M1 from M4).** A plasma protein that does not bind
  the matrix (albumin, fibrinogen) separates retention from failed export:
  if M1 retention dominates, the ratio of LDL to that protein in the intima
  rises; if lost drainage dominates, both rise together and the ratio stays
  flat.

Outcomes: none yet.

## M1 and M0, from the identifiability audit

Status: 14 December 2026, model predictions over the admissible parameter
sets (`docs/identifiability.md`), made before any of these data were looked
at.

- **P-M1-1.** Lipid accumulating inside a constrictive collar in LDLr−/−
  mice on Western diet: the admissible sets split evenly (49% yes). Either
  outcome removes about half of them and separates the permeability factor
  from the residence exponent.
- **P-M1-2.** At a plasma cholesterol of 400 to 500 mg/dl under a
  constrictive collar, the admissible sets split about evenly on a lesion
  upstream; the outcome narrows the lesion threshold, now 262 to 731 mg/dl.
- **P-M0-1.** MCP-1 upstream of a constrictive collar at 36 hours lies
  between 0 and 29%, depending on the lag; a value above 20% requires a lag
  of at most about 30 hours and a time constant of at least about 18 hours.
- **P-M2c-1** (from `docs/behaviour-catalogue.md`, B1b, 10 December 2026).
  Collar removed at 3 weeks: with M2c off, lipid clears and the endothelium
  rests by week 8; with M2c on, lipid entry and adhesion persist.

Outcomes: none yet.

## B2 to B4, monocyte entry and foam cells

Status: 14 December 2026, Marco Manca. Calibration and test data were split
before building, in `docs/test-plan-b2-b4.md`; that file is the record.

Outcome, 15 December 2026 (`docs/results-b2-b4.md`): growth in the model is
linear, in the animals accelerating; two of four calibration values and four
of nine tests fail, robustly to the unidentified uptake. Expected failures
(late shortfall, no core, no Xing pattern) occurred; the early overshoot and
early composition were not expected.

## Milestone 0.3, why lesions accelerate

Status: 26 December 2026, Marco Manca. P-03-1 to P-03-6 are written in
`docs/test-plan-0.3.md` before any code for M6 to M9; that file is the
record. In short: M6 alone brakes in one dimension (shear at the
narrowing rises faster than flow falls); M9 helps but not enough; M7 and
M8 agree on size and differ on the source of macrophages; no single
switch explains both early recruitment and late proliferation; M2c is
led by lipid; the early lipid excess stays. P-03-7 (amendment of the same
day, before code): acceleration of area may come from volume per cell, not
cell number; M7 and M8 are expected to overshoot the macrophage count.

Outcomes, 26 December 2026 (`docs/results-0.3.md`): P-03-1 held except the
front, which one dimension cannot give; P-03-2, P-03-3, P-03-4 and P-03-6
held; P-03-5 half wrong (M2c passes the day-14 composition without uptake and
fails day 56 instead); P-03-7 held for the overshoot, with no support for
growth by lipid loading. No switch explains the acceleration.

## Milestone 0.3, second part: what stops the feedback

Status: 26 December 2026, Marco Manca. P-03-8 to P-03-13 are written in
`docs/test-plan-0.3-brake.md` before any code; that file is the record. In
short: a constant loss changes nothing in the shape; a loss rising with the
lesion is not enough; a depth limit makes late growth near-linear; only
recruitment and division together, with depth limit and loss, can explain
the acceleration, and may still fail early; the early lipid excess stays.

Outcomes, 26 December 2026 (`docs/results-0.3-brake.md`): P-03-8, P-03-9 and
P-03-13 held; P-03-10 failed (no calibrated point passes T9); P-03-11 held for
T11 and T5, not for T6; P-03-12: no run works. The calibration itself was found
wrong: it asks macrophages and lipid to fill an intima of which they stain at
most 12, 45 and 76% at days 14, 28 and 56 (Ding 2010).

## Milestone 0.3, third part: smooth muscle and matrix

Status: 26 December 2026, Marco Manca. P-03-14 to P-03-21 are written in
`docs/test-plan-0.3-wall.md` before any code; that file is the record. In
short: the early lipid excess goes; macrophages still need recruitment early;
the smooth muscle clones measured after ligation are too few; the collar
itself, not shear, starts smooth muscle growth; the shift of macrophages from
blood to division needs separate limits.

Outcomes, 26 December 2026 (`docs/results-0.3-wall.md`): P-03-15, 16 and 19
held; P-03-17, 18 and 21 in part; P-03-14 and 20 failed. No run explains the
acceleration: the LDL rule cannot make stained lipid rise 17-fold in two weeks.

## Milestone 0.3, fourth part: read-out of the lipid stain, matrix breakdown

Status: 26 December 2026, Marco Manca. P-03-22 to P-03-28 are written in
`docs/test-plan-0.3-lipid.md` before any code; that file is the record. In
short: the new read-out helps and is not enough; hiding more lipid always fits
better, which is a warning; at measured division rates the late shift from blood
to division is lost; matrix breakdown is too slow to matter.

Outcomes, 26 December 2026 (`docs/results-0.3-lipid.md`): P-03-23, 25, 26 and 27
held; P-03-22 in part; P-03-24 and 28 failed. No run explains the acceleration.
Five of 48 fits meet the calibration, and division at 0.09 per day is enough for
the shift from blood to division. The fits need much unstained lipid at day 14.

**P-03-29, on record for an experiment.** Collared carotid, ApoE-/- on Western
diet: all lipid in the wall at day 14, stained or not, is 35 to 50% of that at
day 28, where Oil Red O shows 6% (Ding 2010).

## Milestone 0.3, fifth part: retention of LDL, early matrix

Status: 26 December 2026, Marco Manca. P-03-30 to P-03-36 are written in
`docs/test-plan-0.3-retention.md` before any code; that file is the record. In
short: smooth muscle needs lipid as well as low shear; retention does better than
entry; with lipid outside cells limited, an early matrix is needed, and the early
lesion is poor in cells.

Outcomes, 27 December 2026 (`docs/results-0.3-retention.md`): P-03-31, 34 and 36 held;
P-03-30 in part; P-03-32, 33 and 35 failed. No fit explains the acceleration. Retention
beats entry in all 32 pairs. The early matrix fits the areas with the wrong timing.
Lipid is short from day 28 on in all 64 fits.

## Milestone 0.3, sixth part: the supply of lipid

Status: 27 December 2026, Marco Manca. P-03-37 to P-03-44 are written in
`docs/test-plan-0.3-supply.md` before any code; that file is the record. In short:
longer holding alone falls just short, entry that rises with the lesion is enough, both
together overshoot; a limit on holding that the lesion removes is enough as well; late actin
stays too low.

Outcomes, 27 December 2026 (`docs/results-0.3-supply.md`): P-03-38 and 43 held; P-03-40 by its wording
only; P-03-37, 41 and 42 in part; P-03-39 and 44 failed. No fit explains the acceleration. Entry that rises
with the lesion supplies enough lipid, but the vessel closes between days 34 and 52 in all 60 fits, and the
intima hardly follows cholesterol.

## Milestone 0.3, seventh part: what makes smooth muscle grow

Status: 28 December 2026, Marco Manca. P-03-45 to P-03-55 are written in
`docs/test-plan-0.3-muscle.md` before any code; that file is the record. In short:
growth by the clock never follows cholesterol; growth that listens to plasma lipid does in
half of the fits, growth that listens to inflammation in fewer, both together in between; division near the surface
keeps the vessel open; no fit explains the acceleration.

Outcomes: none yet.

Suspended on 30 December 2026, before any code: T26, T27 and the formula of M11p are withdrawn
(`docs/corrections-2026-12-30.md`). These predictions stay without outcome until the part is planned again.

## Milestone 0.3, repair plan

Status: 1 January 2027, Marco Manca. P-03-56 to P-03-60 are written in
`docs/repair-plan-0.3.md` before any code; that file is the record. In short:
sites that fill do not close the vessel in time unless lesions add sites or entry rises; the repairs alone
change the intima little and the lipid outside cells much; the lag hardly matters; bounded division needs
recruitment by macrophages; fewer than half of the new fits pass T1.

Outcomes, 2 January 2027 (`docs/results-0.3-repair.md`): P-03-57 and 58 held; P-03-56 and 59 failed; P-03-60 failed in its
main part (84 of 96 pass T1) and held in the rest (those that fail close too late). 16 of 96 fits reproduce the composition of Ding 2010; none
passes all five tests, because all fail T28.
