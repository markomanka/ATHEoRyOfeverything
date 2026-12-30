# Model notes

> **Note of 30 December 2026.** "The collar narrows the healthy lumen area by 31%" is out of date: the label volume
> narrows it by 71% (`docs/corrections-2026-12-30.md`, row 10). The text below is left as written.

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

1. Implement behaviours B1-B3 from `docs/behaviour-catalogue.md`.

## BioDynaMo version

Since 28 November 2026 the simulation is built against the fork's tag `v1.07`
(commit `d5ee3337`); the earlier sealed build came from `step1/community-deps`
(`0e00d2ec`, 30 October), before v1.06. The rebuilt model gave identical
measured geometry. `-Dnuma=OFF` is no longer needed: v1.07 hands projects the
NUMA setting the library was actually built with. The cling message about
`wall_cell.h` persists on v1.07 (harmless).

## 3D label volume (30 November 2026)

`model/volume/generate_volume.py` builds the collared mouse carotid as a label
volume (5 mm at 5 µm voxels): region, 3D distance to the cap and depth below
the lumen per voxel. Presets: `healthy`, `collar_5w`, `collar_9w`. The section
of maximal stenosis upstream of the collar reproduces Donners 2005 (5 weeks:
lumen 24,675 vs 24,600 µm², plaque 58,225 vs 58,500; 9 weeks: lumen 7,475 vs
7,500, plaque 76,975 vs 76,700); the collar narrows the healthy lumen area by
31%. Assumptions, flagged in the code: plaque length 1 mm with its peak near
the collar; eccentricity 0.5 (0.3 at 9 weeks, needed to reach the lumen area);
cap 15 µm, base 10 µm, shoulder widths; collar 3 mm; core share fitted to 27%
(Lee and Vázquez 2015, aortic root at 14 weeks: a different site and time).

    python model/volume/generate_volume.py --preset collar_5w --out volume/collar_5w
    python model/volume/sample_cells.py --volume volume/collar_5w --out cells3d.csv
    python analysis/virtual_section.py --volume volume/collar_5w --cells cells3d.csv --from 500 --to 1600 --every 100 --out sections.csv
    python analysis/distance_profiles.py --cells sections.csv --out profile.csv

The simulation reads volumes with `model/volume/label_volume.h`.

## Simulation in the 3D volume (30 November 2026)

With `volume = <folder>` in its configuration (`model/sim/wall3d.cfg`), the
simulation places cells throughout the label volume, labels them from it
(region and 3D distance to the cap) and keeps them within its ends; without
it, the thin-slab harness runs as before. Each export also writes
`region_counts.csv` (cells per region and type over time). The CI runs both
and checks that cell regions match the volume, cap cells sit at distance 0,
and plaque regions are populated, then cuts virtual sections from the output.
