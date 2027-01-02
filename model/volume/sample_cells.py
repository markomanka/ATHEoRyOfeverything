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
MIX.update({"media": {"smooth_muscle": 1.0},
            "adventitia": {"fibroblast": 0.9, "macrophage": 0.1}})


def surface(labels, meta, ring_um=40.0, around=98):
    """Endothelium: one point per cell on the lumen surface, just inside the tissue; the same number of cells in every
    ring, as in model/endothelium/endothelium.py. Same rule as LumenSurface in label_volume.h."""
    v = meta["voxel_um"]
    z0, x0, y0 = meta["origin_um"]
    nz, nx, ny = labels.shape
    lumen = gv.R["lumen"]
    t = (np.arange(around) + 0.5) * 2 * np.pi / around
    r = np.arange(0, (nx + ny) * v / 2, v / 10)
    out = []
    for z in np.arange(z0 + ring_um / 2, z0 + nz * v, ring_um):
        ix, iy = np.nonzero(labels[int((z - z0) // v)] == lumen)
        if not ix.size:
            continue
        cx, cy = x0 + (ix.mean() + 0.5) * v, y0 + (iy.mean() + 0.5) * v
        X, Y = cx + np.outer(np.cos(t), r), cy + np.outer(np.sin(t), r)
        lab = gv.lookup(labels, meta, X.ravel(), Y.ravel(), np.full(X.size, z)).reshape(X.shape)
        j = (lab != lumen).argmax(axis=1)
        k = np.arange(around)
        keep = lab[k, j] != gv.R["outside"]
        out.append(np.column_stack([X[k, j], Y[k, j], np.full(around, z)])[keep])
    return np.concatenate(out)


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
    e = surface(labels, meta)
    on = np.array(gv.REGIONS)[gv.lookup(labels, meta, e[:, 0], e[:, 1], e[:, 2])]
    types = np.concatenate([np.full(len(e), "endothelial", dtype=object), types[keep]])
    xyz = np.vstack([e, np.column_stack([x[keep], y[keep], z[keep]])])
    return pd.DataFrame({"cell_id": np.arange(len(types)), "cell_type": types, "x_um": xyz[:, 0].round(3),
                         "y_um": xyz[:, 1].round(3), "z_um": xyz[:, 2].round(2), "region": np.concatenate([on, names[keep]])})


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
