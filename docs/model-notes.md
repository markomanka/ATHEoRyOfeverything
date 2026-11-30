# Model notes

Status: 27 November 2026.

## Where the code stands

The scaffold in `model/` runs in a thin slab, a test harness until the 3D
volume exists. It runs inside BioDynaMo (placement, labelling, per-cell exports, geometry
measured back from cells) and stays useful:

- `model/geometry/wall_geometry.h`: one cross-section of the geometry; it
  remains the reference for a virtual section and for tests.
- `model/geometry/section_sample.cc` and `analysis/distance_profiles.py`: the
  per-cell table format and distance-to-cap profiles, now applied to each
  virtual section.
- `model/sim/`: placement, labelling and exports carry over; positions will be
  looked up in a 3D label volume instead of slab formulas.

## Building the simulation (sealed shell)

Find the built BioDynaMo (not the source tree), source its environment, and
configure with NUMA off when BioDynaMo was built without libnuma:

```bash
cmake .. -DBioDynaMo_DIR="$BDMSYS/share/cmake" -Dnuma=OFF
```

Run from `model/sim`, where `wall.cfg` is. The cling message about
`wall_cell.h` comes from ROOT autoloading and is harmless.

## What the BioDynaMo fork allows (checked 23 Nov 2026)

- Fixed values inside the domain: yes, by resetting voxels after each
  diffusion step (`OpType::kPostSchedule`, `ChangeConcentrationBy`).
- The diffusion grid fills the whole cubic space: fine for a mouse segment
  (a 3 mm cube at 20 µm is about 3.4 million voxels per substance); for the
  human carotid a grid confined to the wall will be needed.
- Periodic boundaries apply to the whole cube.
- Neighbour search follows the cells when the space is open.
- Fork issue to report: the settings handed to projects can require libnuma
  even when the library was built without it.

## Next

1. 3D label volume generator for the collared mouse carotid (centreline,
   wall layers from Baetta 2007 and von der Thüsen 2001, plaque after
   Hossain 2024), with tests.
2. Virtual sectioning of simulation output.
3. Behaviour catalogue.

## BioDynaMo version

Since 28 November 2026 the simulation is built against the fork's tag `v1.07`
(commit `d5ee3337`); the earlier sealed build came from `step1/community-deps`
(`0e00d2ec`, 30 October), before v1.06. The rebuilt model gave identical
measured geometry. `-Dnuma=OFF` is no longer needed: v1.07 hands projects the
NUMA setting the library was actually built with. The cling message about
`wall_cell.h` persists on v1.07 (harmless).
