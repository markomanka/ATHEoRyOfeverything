# ATHEoRyOfeverything

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25205181.svg)](https://doi.org/10.5281/zenodo.25205181)

The capitals read ATHERO, the common short name for atherosclerosis; the
whole name states the aim, an in silico simulation of the whole plaque.

Agent-based models of the atherosclerotic vessel wall, built on the
[BioDynaMo skunkworks](https://github.com/markomanka/biodynamo) fork, to test whether
mechanisms proposed in the literature are sufficient to reproduce
tissue-level findings in carotid plaques.

**Status:** 3D, mouse-first specification v1.0 (collared mouse carotid first); reference register under verification; simulation scaffold running in BioDynaMo (thin-slab test harness, to be moved to the 3D volume); 3D label volumes and virtual sections for the collared mouse carotid; endothelial switches M0 (shear sensing) and M1 (LDL residence) written as Python reference implementations, not yet in BioDynaMo. Milestone 0.3 (why lesions accelerate, Python reference) was re-read against its sources in December 2026 and was corrected: `docs/translation-ledger.md`, `docs/corrections-2026-12-30.md`. The repair plan, written before any code: `docs/repair-plan-0.3.md`. The code was repaired on 2 January 2027 (`docs/repairs-0.3.md`), then fitted and tested again: `docs/results-0.3-repair.md`.

Maturity of each component, versions and milestones: `docs/roadmap.md`. Results from
the Python reference implementations are reference estimates until the BioDynaMo
model reproduces them.

Names: M0 to M5 are mechanism switches, S0 to S4 plaque stages, F1 to F5 cell fates (`docs/naming.md`). Commits up to 6de0c61 called the switches S0 to S5.

## Aim

The question is whether the mechanisms proposed in the literature for
atherosclerosis are sufficient, taken together, to reproduce how a plaque
develops in the vessel wall. The aim is an agent-based simulation of that
developmental trajectory, from the healthy wall to the advanced plaque, in
which stages emerge from cell behaviour rather than being imposed, and in
which each proposed mechanism is a switch that can be turned off and tested.
Benchmark findings are outputs, never inputs; calibration and tests are kept
apart; predictions are dated before the data are seen and archived with each
release; failures are recorded with the passes.

The model runs on BioDynaMo through a fork maintained for this work
(https://github.com/markomanka/biodynamo). It starts with the collared mouse
carotid in 3D, compared with histology through virtual sections; a human
version follows once the mouse model holds. The project continues work on the
vessel wall begun at Maastricht University (2009–2013 circa).

## Contents

| Folder | What it holds |
|---|---|
| `docs/` | Plan, 3D specification (`vessel-segment-spec.md`), data format, model notes, literature; behaviour catalogue |
| `references/` | Reference register of parameter and benchmark values, with sources and verification status; extraction prompts and raw exports; curated ligand-receptor interactions |
| `data/atlas/` | Annotation table from the integrated human plaque atlas, and scripts to re-create it |
| `analysis/` | Scripts that compute values from the data (e.g. cell-type composition) |
| `scripts/geometry/` | Stage geometries and figures for the wall cross-section |
| `model/` | Geometry library, unit tests, synthetic sections, BioDynaMo simulation scaffold; 3D label volumes (`model/volume/`) |

## Reproducing the computed values

```bash
micromamba create -y -f environment.yml
micromamba run -n atheory python analysis/atlas_composition.py
```

Tables are written to `analysis/output/`. The stage geometries and figures are
re-created with:

```bash
micromamba run -n atheory python scripts/geometry/stages.py
```

(it needs numpy, which comes with pandas).

## Data policy

- Only published or public data are kept here.
- Unpublished data (e.g. from the Maastricht team) stay in private storage;
  this repository holds only pointers and agreed summaries.
- Large files (the 3 GB atlas) are downloaded by script, not committed.

## Collaboration and reuse

Collaboration is welcome: modellers, experimentalists with data from the
collar model or from plaques, and anyone who wants to test a mechanism of
their own as a switch. Reuse of any part is welcome too, within the licences
below, provided the work is cited as given in `CITATION.cff` (the Zenodo DOI
of the release used). To start, open an issue on GitHub.

## Licences

- Code: Apache License 2.0 (`LICENSE`); redistributions keep `NOTICE`.
- Reference register and documentation: CC BY 4.0 (`LICENSE-DATA`).
- Third-party data keep their own licences; see the README in each data folder.
  The atlas-derived table is CC BY 4.0, as distributed by CZ CELLxGENE
  (`data/atlas/README.md`).

## Citation

Cite all versions with the concept DOI https://doi.org/10.5281/zenodo.25205181, which always
resolves to the latest release; cite a specific version with its own DOI
(v0.1.0: https://doi.org/10.5281/zenodo.25205182). Details in `CITATION.cff`.

Code and documentation were written with the assistance of Claude (Anthropic);
the author is responsible for the content.
