# Release notes, version 0.3.0

Milestone 0.3: why lesions accelerate. January 2027, Marco Manca (drafted with Claude).

**The model reproduces how fast the vessel fills. It does not explain why.** No set of rules passes all five tests.

All results come from the Python reference (maturity level 2, `docs/roadmap.md`). They are reference estimates, not results of the BioDynaMo
model, into which no cell behaviour has been ported yet. One species, one artery, one experiment: the carotid of
hypercholesterolaemic mice with a constrictive collar.

## What was found

On the repaired code, 96 fits were made to the composition of the lesion at days 14 and 28 (Ding 2010, https://doi.org/10.1152/ajpheart.00308.2009).
Full account: `docs/results-0.3-repair.md`.

- **16 of 96 fits reproduce that composition.** All have recruitment of monocytes by macrophages (M7f) and an early matrix (M13e), and only
  those do. With up to eight free parameters for eight values, the fit alone proves little.
- **The early matrix stands in for something not identified.** At day 14 it is 44 to 60% of the lesion; about 12% was measured.
- **Smooth muscle that grows at a fixed rate is the main suspect.** It makes the lesion almost blind to cholesterol, and it goes on growing when its cause is gone.

| Scored test | The 16 fits that reproduce the composition | All 96 |
| --- | --- | --- |
| T1, course of the filling (von der Thüsen 2001, https://doi.org/10.1161/01.CIR.103.8.1164) | 16 pass | 84 |
| T2, filling at day 35 (Donners 2005, https://doi.org/10.1111/j.1600-6143.2005.00821.x) | 15 | 70 |
| T22, no lipid inside the collar | 16 | 96 |
| T24, no lesion without high cholesterol | 3, by a hair | 3 |
| **T28, no lesion after a collar of one day** | **0** | **0** |

T1 and T2 come from a laboratory whose data were kept out of these fits. Those of von der Thüsen 2001 had been used to calibrate the earlier parts.

Of the five predictions written before these fits, two held and three failed, one of them in part. All predictions and outcomes: `docs/predictions.md`.

## How the milestone went

Each part of 0.3 had its test plan committed before its code.

| Part | Question | Outcome |
| --- | --- | --- |
| B2 to B4 (milestone 0.2, never released on its own) | Monocytes, macrophages, foam cells | Growth is linear where observed accelerating (`docs/results-b2-b4.md`) |
| First | Flow feedback and four ways to accelerate | None explains it; flow feedback slows growth (`docs/results-0.3.md`) |
| Second | What stops the feedback | No run explains it; the calibration asked macrophages and lipid to fill the whole lesion (`docs/results-0.3-brake.md`) |
| Third | Smooth muscle and matrix | Smooth muscle is needed; lipid rises too slowly (`docs/results-0.3-wall.md`) |
| Fourth | What the lipid stain shows | The gain rests on lipid that no stain has shown (`docs/results-0.3-lipid.md`) |
| Fifth | What holds lipid | The supply of lipid must grow (`docs/results-0.3-retention.md`) |
| Sixth | Why the supply grows | Entry that rises with the lesion is enough; the lesion hardly follows cholesterol (`docs/results-0.3-supply.md`) |
| Re-reading | Every rule and test against its source | Errors of translation and defects in the code (`docs/translation-ledger.md`, `docs/corrections-2026-12-30.md`) |
| Repair | Code, tests and fits | This release (`docs/repair-plan-0.3.md`, `docs/repairs-0.3.md`, `docs/results-0.3-repair.md`) |

**The results pages of B2 to B4 and of the first to sixth part were made with code that had defects.** They are kept as written, each with a note. Cite the
results of the repair, not those.

## Also in this release

- What beat-by-beat flow, stretch and moving substances ask of the BioDynaMo model, with pass marks set beforehand: `docs/flow-and-mechanics.md`,
  `docs/heartbeat-and-growth.md`, `docs/pulsation-and-concentrations.md`.
- A closed endothelial sheet in the 3D sample of cells (Python and C++).
- The reference register: 422 rows, each with source and status.

## Known limits

- One ring of the vessel, upstream of the collar; flow is an input.
- The five tests are few, and all from the collar itself.
- The calibration assumes that the lipid stain misses most lipid outside cells at day 14. Nobody has measured it.
- The 3D label volume loses wall tissue inside the collar (`docs/repairs-0.3.md`, section 6). No result above uses it.
- 25 rows of the register are still to be verified, extracted or resolved, and 32 were extracted by a tool and not yet checked in the paper.

## Maturity of the components

See "Components now" in `docs/roadmap.md`, archived with this release. In short: geometry, and B2 to B4 with M6 to M14, at level 2; shear, M0, M1
and M2c at level 1; the BioDynaMo scaffold at level 3 for geometry only.

## Next, 0.4.0

What makes smooth muscle grow, planned again before any code; the wall inside the collar; flow and stretch in the healthy vessel; then the port to BioDynaMo.

## Citation

As in `CITATION.cff`. All versions: https://doi.org/10.5281/zenodo.25205181.
