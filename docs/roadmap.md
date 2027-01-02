# Roadmap, versions and maturity

Agreed 15 December 2026, Marco Manca. Amended 2 January 2027 for the release of 0.3.0: 0.2.0 is not released on its own; the
seventh part of 0.3 moves to 0.4.0, before the port, so that no growth rule already in doubt is ported.

Python reference implementations come first because they are quick to write
and test: they give rough estimates that serve as references. The reusable
experiment is the BioDynaMo model, and the two must converge. Until they do,
every result says which kind it is and how mature each component behind it
is.

## Maturity levels

| Level | Meaning |
| --- | --- |
| **0 Catalogue** | Described in `docs/behaviour-catalogue.md`; no code |
| **1 Python, calibrated** | Python reference written; parameters set on the calibration data of its test plan; tests in CI |
| **2 Python, tested** | Held-out tests of its test plan run and reported, failures included |
| **3 BioDynaMo, written** | Ported to BioDynaMo and running in CI |
| **4 Converged** | The BioDynaMo version reproduces the Python reference within a stated tolerance, checked in CI |
| **5 Tested in 3D** | Held-out tests pass (or fail, reported) in the BioDynaMo model, with what only 3D can show |

Rules:

- Every reported result (README, release notes, talks, papers) names the
  level of the components it rests on. Results at levels 1 and 2 are called
  **reference estimates**, not model results.
- A component cannot pass level 2 without a dated test plan written before
  it was built (as `docs/test-plan-b2-b4.md`).
- From 0.4.0 on, the BioDynaMo version may lag the Python reference by at
  most one milestone: a component written in Python for milestone 0.n is at
  level 4 by milestone 0.n+1.
- 1.0.0 requires every component it uses at level 4 or 5.

## When a test may change

Rule set by Marco Manca, 26 December 2026. It applies to every test plan.

- A test is never relaxed because the model fails it.
- A test is changed when we find a substantial mistake in it, or when new
  biological knowledge (experiments in animals or organoids, data from
  patients) shows that it asks the wrong question or expects the wrong value.
- The reason must stand without reference to the model's result, and the
  change is made whether it helps the model or hurts it.
- Each change is a dated amendment with its reason and source. The old test
  stays readable, and results already obtained are reported against both.

## Components now

| Component | Level | Note |
| --- | --- | --- |
| Geometry, 3D label volume, deformation to the slide, virtual sections | 2 in Python; C++ reader in CI | Staged geometries are built from histology and do not grow |
| Shear | 1 | Poiseuille from lumen area; axisymmetric, no jet or recirculation. Open: whether mean flow falls as much as its peak (`docs/flow-and-mechanics.md`) |
| M0 Shear sensing | 1 | Two parameter combinations fixed by data (`docs/identifiability.md`) |
| M1 LDL residence | 1 | Two quantities fixed, as intervals; one test fragile; genotype failure structural |
| M2c Endothelial crystals | 1, off by default | No in vivo calibration |
| B2 to B4 Monocyte entry, macrophages, foam cells | 2 | Tested 15 December 2026: growth linear where observed accelerating; uptake not identified (`docs/results-b2-b4.md`); section area corrected 26 December (`docs/results-0.3.md`) |
| M6 to M9 Flow feedback, lesional recruitment, proliferation, monocytosis; M2c with B2 to B4 | 2 | Tested 26 December 2026: none explains the acceleration; M6 slows growth, M7 and M8 run away for lack of a brake (`docs/results-0.3.md`) |
| M10 Depth limit; F1 in a first form (loss only) | 2 | Tested 26 December 2026: no run explains the acceleration; the calibration on total intima is wrong for a model without matrix and smooth muscle (`docs/results-0.3-brake.md`) |
| M11 to M13 Smooth muscle, its lipid uptake, matrix (first form of B9) | 2 | Tested 26 December 2026: smooth muscle is needed; no run explains the acceleration, because lipid rises too slowly; no brake yet on smooth muscle and matrix (`docs/results-0.3-wall.md`) |
| Read-out of the lipid stain; M12a, M13d; division at measured rates | 2 | Tested 26 December 2026: 5 of 48 fits calibrated, none explains the acceleration; late actin too low; rests on unstained early lipid (`docs/results-0.3-lipid.md`) |
| M1r, M11d, M13e, M7s: retention, smooth muscle that needs lipid, early matrix, recruitment as a switch | 2 | Tested 27 December 2026: none of 64 fits explains the acceleration; retention beats entry in every pair; M13e has the wrong timing; the supply of lipid must grow (`docs/results-0.3-retention.md`) |
| M1p, M1h, M1s, M7f, M8f, M12e: supply of lipid that grows with the lesion, recruitment and division that need lipid, early cells without actin | 2 | Tested 27 December 2026: none of 60 fits explains the acceleration; entry that rises with the lesion (M1p) supplies enough lipid; the vessel now closes too early and the intima hardly follows cholesterol, most likely because smooth muscle grows at a fixed rate (`docs/results-0.3-supply.md`) |
| M1b, M14 and the rules above on the repaired code | 2 | Tested 2 January 2027: 16 of 96 fits reproduce Ding 2010 at days 14 and 28, all with M13e and M7f; none passes all five scored tests, because all fail T28 (collar for one day); smooth muscle that grows by the clock stays the main suspect (`docs/results-0.3-repair.md`) |
| M2a, M2b, M3, M4, M5; F1 to F5; B5 to B9 | 0 | M4 predictions on record |
| BioDynaMo simulation scaffold | 3 for geometry only | Thin-slab harness; no cell behaviour ported yet |

This table is updated with each release.

## Versions

- **0.x** until the mouse model is complete. A minor version is a milestone:
  a new scientific capability with its calibration and test results. A patch
  (0.n.1) only corrects an error in a released version. Documentation-only
  changes get no release.
- **1.0.0**: one run of the collared mouse carotid from the healthy wall to
  the advanced plaque, every pre-registered test reported. **2.x**: human
  carotid.
- Each release: CI green; version bumped in `CITATION.cff` before tagging;
  release notes list the outcomes against the test plan, failures included,
  and the maturity table; `docs/predictions.md` archived with it. Each
  release gets a Zenodo DOI; the concept DOI 10.5281/zenodo.25205181 covers
  all.

## Milestones

| Version | Milestone | Main tests |
| --- | --- | --- |
| 0.1.0 (released 14 December 2026) | Specification; M0 and M1 in Python; identifiability audit | Control groups of the collar model |
| 0.2.0 (not released on its own; part of 0.3.0) | B2 to B4 in Python: lesions with size and composition | `docs/test-plan-b2-b4.md` |
| 0.3.0 (released 2 January 2027, https://doi.org/10.5281/zenodo.25895846: `docs/release-notes-0.3.0.md`) | Why lesions accelerate: flow feedback (M6) and candidate mechanisms M7 to M9 and M2c as switches; early stages emerge in one run | `docs/test-plan-0.3.md` (26 December 2026): stenosis and lumen loss, shear over time, source of new macrophages early and late. Second part, what stops the feedback: `docs/test-plan-0.3-brake.md`. Third part, smooth muscle and matrix, moved forward from 0.6.0: `docs/test-plan-0.3-wall.md`. Fourth part, what the lipid stain shows: `docs/test-plan-0.3-lipid.md`. Fifth part, what holds lipid and fills the early intima: `docs/test-plan-0.3-retention.md`. Sixth part, why the supply of lipid grows: `docs/test-plan-0.3-supply.md`. Seventh part, what makes smooth muscle grow: `docs/test-plan-0.3-muscle.md`. Re-read against its sources on 30 December 2026: `docs/translation-ledger.md`; what is wrong and not yet repaired: `docs/corrections-2026-12-30.md`. The seventh part was suspended (moved to 0.4.0 on 2 January 2027), and a repair plan comes before any further code. Repair plan, with the amended tests, written on 1 January 2027 before any code: `docs/repair-plan-0.3.md`. Code repaired on 2 January 2027: `docs/repairs-0.3.md`; fitted again and tested the same day: `docs/results-0.3-repair.md` |
| 0.4.0 | First, in Python: what makes smooth muscle grow (the seventh part of 0.3), with a new test plan before any code. The wall inside the collar keeps its tissue (`docs/repairs-0.3.md`, section 6). Then flow and cyclic stretch in the healthy collared vessel, without cells (`docs/flow-and-mechanics.md`; its test plan is to be written; pass marks already set in `docs/heartbeat-and-growth.md`). Substances move with the tissue (R9 to R11, `docs/pulsation-and-concentrations.md`). Then the BioDynaMo port of M0 to B4 and the growth feedback, converged with the Python reference | Python results reproduced within tolerance; placement of cells in 3D |
| 0.5.0 | Cell fates F1 to F3 and crystals (M2a, M2c): necrotic core | Knock-outs: van der Heijden 2017, Duewell 2010, Lin 2013 |
| 0.6.0 | The cap (rest of B9), with matrix also as a fibre network; stretch sensing (M3) | Composition at day 56 and week 6; cap formation |
| 0.7.0 | Lymphatic drainage (M4); lipid phase (M5) | M4 predictions on record |
| 1.0.0 | Mouse model complete | All of the above in one run |
