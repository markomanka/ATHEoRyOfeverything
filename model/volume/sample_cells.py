"""Places cells in a label volume without any biology, as a per-cell table
(docs/data-format.md) with 3D positions. Used to test virtual sectioning and
profiles before the simulation runs in 3D; densities and mix are ASSUMPTIONS.

    python model/volume/sample_cells.py --volume volume/collar_5w --out cells3d.csv
"""
import argparse
import numpy as np
import pandas as pd
import generate_volume as gv

PLAQUE_MIX = {"smooth_muscle": 0.50, "macrophage": 0.205, "t_cell": 0.295}  # atlas ratio + assumption
MIX = {r: PLAQUE_MIX for r in ["cap", "shoulder_left", "shoulder_right", "shoulder_upstream",
                               "shoulder_downstream", "plaque_base", "plaque_fibrous"]}
MIX.update({"plaque_free_wall": {"endothelial": 1.0}, "media": {"smooth_muscle": 1.0},
            "adventitia": {"fibroblast": 0.9, "macrophage": 0.1}})


def sample(path, density_per_mm3=90000, seed=1):
    labels, dist, depth, meta = gv.read(path)
    v = meta["voxel_um"]
    z0, x0, y0 = meta["origin_um"]
    nz, nx, ny = labels.shape
    rng = np.random.default_rng(seed)
    box_mm3 = nz * nx * ny * v ** 3 * 1e-9
    n = rng.poisson(density_per_mm3 * box_mm3)
    z = z0 + rng.random(n) * nz * v
    x = x0 + rng.random(n) * nx * v
    y = y0 + rng.random(n) * ny * v
    reg = gv.lookup(labels, meta, x, y, z)
    names = np.array(gv.REGIONS)[reg]
    types = np.full(n, "", dtype=object)
    u = rng.random(n)
    for region, mix in MIX.items():
        sel = names == region
        acc = 0.0
        for t, share in mix.items():
            pick = sel & (u >= acc) & (u < acc + share)
            types[pick] = t
            acc += share
    keep = types != ""
    return pd.DataFrame({"cell_id": np.arange(keep.sum()), "cell_type": types[keep],
                         "x_um": x[keep].round(2), "y_um": y[keep].round(2), "z_um": z[keep].round(2),
                         "region": names[keep]})


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--volume", required=True)
    ap.add_argument("--density", type=float, default=90000)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--out", default="cells3d.csv")
    a = ap.parse_args()
    cells = sample(a.volume, a.density, a.seed)
    cells.to_csv(a.out, index=False)
    print(f"{len(cells)} cells -> {a.out}:", cells.cell_type.value_counts().to_dict())


if __name__ == "__main__":
    main()
