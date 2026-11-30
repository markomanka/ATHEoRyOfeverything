# Plan

Status: 27 November 2026. The model is 3D and starts in the mouse. The
specification is `docs/vessel-segment-spec.md` (v1.0); its master copy is a
shared Claude Doc, exported here at each milestone.

## Direction

- **3D model, 2D measurement.** The simulation is a 3D vessel segment; it is
  compared with data by cutting virtual sections where pathologists cut and
  measuring each with the same code as real slides (`analysis/`).
- **Mouse first, human later.** First geometry: the mouse common carotid with a
  semi-constrictive collar (Daissormont 2011, pDC study; model from
  von der Thüsen 2001). Second: the aortic root (Bot 2014, CXCR4 study). The
  human carotid follows once the mouse model holds.
- **Benchmarks are outputs**, never initial conditions; **development is a
  test**; **predictions come before new data.**

## Modules

1. **Vessel segment** (wall and plaque in 3D, regions incl. upstream and
   downstream shoulders).
2. **Intraplaque microvessels.**
3. **Lymphoid compartment** (pDC and T cells), feeding T cells to module 1.

## Geometry

One 3D volume of region labels, distance to the cap and local coordinates,
from either a parametric generator (centreline, non-circular wall contours,
plaque by axial extent, maximum stenosis, skewness and eccentricity after
Hossain 2024) or imaged geometries voxelised outside the simulation.

## Tests (mouse)

Growth over weeks of diet; lesions upstream of the collar; carotid plaque
volume with and without pDC depletion; haemorrhage and neutrophils with CXCR4
blockade; immune content saturating as plaque grows; plaque shape scaling with
size; section-to-section variability.

## Scale

Collared mouse carotid: 10^4 to 10^5 cells, laptop-sized for development.
Human carotid at cell resolution: 10^7 to 10^8 cells, large server.

## Next

1. Simulation scaffold moved from the thin slab to the 3D label volume
   (generator, reader and virtual sections exist: `model/volume/`).
2. Behaviour catalogue (shear-dependent endothelium, monocyte entry from
   lumen and microvessels).

## Out of scope

The gut ischaemia-reperfusion paper and the liver-mesh direction are
suspended, possibly as independent activities.
