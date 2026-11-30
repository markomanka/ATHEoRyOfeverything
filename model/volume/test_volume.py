"""Tests of the 3D label volume, the cell sampler and virtual sectioning.
    python model/volume/test_volume.py [workdir]
Writes volumes to workdir (default: model/volume/build) for the C++ test."""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "analysis"))
import generate_volume as gv  # noqa: E402
import sample_cells  # noqa: E402
import virtual_section  # noqa: E402

work = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "build"
fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)
        print("FAIL:", msg)


def peak_section(labels, p):
    lum = (labels == gv.R["lumen"]).sum(axis=(1, 2)) * p.voxel ** 2
    zs = (np.arange(labels.shape[0]) + 0.5) * p.voxel
    iz = int(np.argmin(np.where(zs < p.collar_start, lum, np.inf)))
    inside = np.isin(labels[iz], [gv.R[n] for n in gv.REGIONS[:10]]).sum() * p.voxel ** 2
    return iz, zs[iz], lum[iz], inside - lum[iz]


# Healthy segment
p = gv.preset_params("healthy")
L, D, Dp, m = gv.build(p)
gv.write(work / "healthy", L, D, Dp, m)
lum_far = (L[100] == gv.R["lumen"]).sum() * p.voxel ** 2
lum_collar = (L[600] == gv.R["lumen"]).sum() * p.voxel ** 2
check(abs(lum_far - np.pi * 125 ** 2) / (np.pi * 125 ** 2) < 0.03, f"healthy lumen area {lum_far}")
check(abs(1 - lum_collar / lum_far - 0.31) < 0.03, f"collar narrows lumen area by ~31% ({1 - lum_collar / lum_far:.3f})")
check(not (L == gv.R["cap"]).any(), "healthy segment has no cap")

# Plaques: peak section reproduces Donners 2005, upstream of the collar.
for preset, lumen_t, plaque_t in [("collar_5w", 24600, 58500), ("collar_9w", 7500, 76700)]:
    p = gv.preset_params(preset)
    L, D, Dp, m = gv.build(p)
    iz, zpk, lum, plq = peak_section(L, p)
    check(abs(lum - lumen_t) / lumen_t < 0.05, f"{preset} peak lumen {lum} vs {lumen_t}")
    check(abs(plq - plaque_t) / plaque_t < 0.03, f"{preset} peak plaque {plq} vs {plaque_t}")
    check(zpk < p.collar_start, f"{preset} peak upstream of the collar ({zpk})")
    check(abs(m["core_share_of_plaque"] - 0.27) < 0.02, f"{preset} core share {m['core_share_of_plaque']:.3f}")
    for r in ["cap", "necrotic_core", "shoulder_left", "shoulder_right", "shoulder_upstream",
              "shoulder_downstream", "plaque_base", "plaque_fibrous"]:
        check((L == gv.R[r]).any(), f"{preset} has region {r}")
    check(m["shoulder_z_um"]["upstream"] < zpk < m["shoulder_z_um"]["downstream"],
          f"{preset} shoulders bracket the peak")
    cap = L == gv.R["cap"]
    check(np.all(D[cap] == 0) and D[~cap].min() > 0, f"{preset} distance zero exactly in the cap")
    left = (L == gv.R["shoulder_left"]).sum(); right = (L == gv.R["shoulder_right"]).sum()
    check(abs(left - right) <= 0.05 * max(left, right), f"{preset} lateral shoulders symmetric")
    if preset == "collar_5w":
        gv.write(work / "collar_5w", L, D, Dp, m)
        L5, D5 = L, D

# Round trip
L2, D2, Dp2, m2 = gv.read(work / "collar_5w")
check(np.array_equal(L2, L5) and np.array_equal(D2, D5), "volume files read back identically")

# Cells and virtual sections
cells = sample_cells.sample(work / "collar_5w", density_per_mm3=90000, seed=1)
check(10_000 < len(cells) < 100_000, f"cell count {len(cells)} in the expected order of magnitude")
labels, _, _, meta = gv.read(work / "collar_5w")
sec = virtual_section.cut(cells, labels, meta, np.arange(700, 1501, 100), thickness=10)
check(sec.section_id.nunique() == 9, "nine sections every 100 um")
with_cap = sec.groupby("section_z_um").distance_to_cap_um.max()
check((with_cap > 0).sum() >= 3, "several sections cross the capped plaque")
check(((sec.z_cell_um - sec.section_z_um).abs() <= 5.0001).all(), "sections keep cells within half a cell diameter")

print(f"{len(fails)} FAILED" if fails else "all volume tests passed")
sys.exit(1 if fails else 0)
