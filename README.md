# ATHEoRy of everything

Agent-based models of the atherosclerotic vessel wall, built on the
[BioDynaMo skunkworks](https://github.com/markomanka/biodynamo) fork, to test whether
mechanisms proposed in the literature are sufficient to reproduce
tissue-level findings in carotid plaques.

**Status:** 3D, mouse-first specification v1.0 (collared mouse carotid first); reference register under verification; simulation scaffold running in BioDynaMo (thin-slab test harness, to be moved to the 3D volume); 3D label volumes and virtual sections for the collared mouse carotid; endothelial switches M0 (shear sensing) and M1 (LDL residence) written as Python reference implementations, not yet in BioDynaMo.

Names: M0 to M5 are mechanism switches, S0 to S4 plaque stages, F1 to F5 cell fates (`docs/naming.md`). Commits up to 6de0c61 called the switches S0 to S5.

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

## Licences

- Code: Apache License 2.0 (`LICENSE`).
- Reference register and documentation: CC BY 4.0 (`LICENSE-DATA`).
- Third-party data keep their own licences; see the README in each data folder.
  The atlas-derived table is CC BY 4.0, as distributed by CZ CELLxGENE
  (`data/atlas/README.md`).

## Citation

See `CITATION.cff`. A Zenodo DOI is added with each release, starting
with v0.1.0 (work in progress).

Code and documentation were written with the assistance of Claude (Anthropic);
the author is responsible for the content.
