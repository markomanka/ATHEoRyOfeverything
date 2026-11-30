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
| `region` | no | `cap`, `necrotic_core`, `shoulder_left`, `shoulder_right`, `shoulder_upstream`, `shoulder_downstream`, `plaque_base`, `plaque_fibrous`, `plaque_free_wall`, `media`, `adventitia`, `lumen` |
| `z_um` | no | Model output only; used to keep cells near the mid-plane, like a section |
| `section_id`, `plaque_id` | no | For histology with several sections or plaques per file; virtual sections also carry `section_z_um` and the cell's own `z_cell_um` |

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

## Label volumes (model geometry)

A folder per geometry, written by `model/volume/generate_volume.py` or by a
converter from imaged geometries, read by `model/volume/label_volume.h`:

| File | Content |
|---|---|
| `volume.json` | Full description: shape, voxel size, origin, region names, generator parameters |
| `volume.txt` | The essentials as plain lines, for the C++ reader |
| `labels.u8` | Region index per voxel, unsigned 8-bit, array order [z][x][y] |
| `distance_to_cap.f32` | 3D distance to the cap in µm, 32-bit float, little-endian; -1 without a cap |
| `depth.f32` | Distance below the lumen surface in µm |

The vessel axis is z, with flow towards +z (smaller z is upstream); the
plaque points towards +y; "right" is towards +x.
