# Per-cell table format

One format for model output and for histology, so that the same code
(`analysis/distance_profiles.py`) measures both.

## Cells: one row per cell

| Column | Required | Meaning |
|---|---|---|
| `cell_id` | yes | Any unique identifier |
| `cell_type` | yes | Cell type or subset label (e.g. `macrophage`, or a subset name from the cyclic immunofluorescence panel) |
| `x_um`, `y_um` | yes | Position in the section, micrometres |
| `distance_to_cap_um` | yes | Shortest distance from the cell centre to the fibrous cap; 0 inside the cap |
| `region` | no | `cap`, `necrotic_core`, `shoulder_left`, `shoulder_right`, `plaque_base`, `plaque_free_wall`, `media`, `adventitia`, `lumen` |
| `z_um` | no | Model output only; used to keep cells near the mid-plane, like a section |
| `section_id`, `plaque_id` | no | For histology with several sections or plaques per file |

Extra columns (marker intensities, niche labels) are kept and ignored.

## Bands: plaque area per distance band (optional)

| Column | Meaning |
|---|---|
| `band_start_um`, `band_end_um` | Band of distance to the cap |
| `plaque_area_um2` | Plaque tissue area in that band (inside the IEL, outside the lumen) |

With this file the profile gives densities (cells per mm² of section);
without it, counts and shares per band.

## Open points on shared data

- Their definition of distance to the cap (cell centre or nucleus; to the cap
  surface or its luminal border; how the cap itself was segmented).
- Whether per-cell tables can be shared, or only summaries by band.
- Section thickness and whether counts are nuclei or whole-cell profiles.
