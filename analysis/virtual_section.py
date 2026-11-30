"""Virtual histology: cuts sections across a 3D per-cell table, at positions
along the vessel axis, and measures each like a slide. Distance to the cap is
measured within the section plane, from the cap of the label volume at that
position, as it would be on a slide.

    python analysis/virtual_section.py --volume volume/collar_5w --cells cells3d.csv \\
        --from 500 --to 1600 --every 100 --out sections.csv

Output: the per-cell format of docs/data-format.md plus section_id and section_z_um,
ready for analysis/distance_profiles.py (one section at a time, or pooled).
"""
import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "model" / "volume"))
import generate_volume as gv  # noqa: E402


def cut(cells, labels, meta, z_positions, thickness=10.0):
    v = meta["voxel_um"]
    z0, x0, y0 = meta["origin_um"]
    nz, nx, ny = labels.shape
    out = []
    for k, zc in enumerate(z_positions):
        sec = cells[(cells.z_um - zc).abs() <= thickness / 2].copy()
        iz = int(np.floor((zc - z0) / v))
        if sec.empty or not 0 <= iz < nz:
            continue
        cap = labels[iz] == gv.R["cap"]
        if cap.any():
            dmap = ndimage.distance_transform_edt(~cap, sampling=v)
            ix = np.clip(np.floor((sec.x_um - x0) / v).astype(int), 0, nx - 1)
            iy = np.clip(np.floor((sec.y_um - y0) / v).astype(int), 0, ny - 1)
            sec["distance_to_cap_um"] = dmap[ix, iy].round(2)
        else:
            sec["distance_to_cap_um"] = -1.0
        sec["region"] = np.array(gv.REGIONS)[gv.lookup(labels, meta, sec.x_um, sec.y_um, np.full(len(sec), zc))]
        # The cell's own z is kept as z_cell_um; distance_profiles.py then
        # treats each section as a slide (no further slicing).
        sec = sec.rename(columns={"z_um": "z_cell_um"})
        sec.insert(0, "section_z_um", round(float(zc), 2))
        sec.insert(0, "section_id", k)
        out.append(sec)
    return pd.concat(out, ignore_index=True) if out else pd.DataFrame()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--volume", required=True)
    ap.add_argument("--cells", required=True)
    ap.add_argument("--from", dest="start", type=float, required=True)
    ap.add_argument("--to", dest="stop", type=float, required=True)
    ap.add_argument("--every", type=float, default=100.0, help="um between sections (100 as in Daissormont 2011)")
    ap.add_argument("--thickness", type=float, default=10.0, help="keep cells within half of this of the plane")
    ap.add_argument("--out", default="sections.csv")
    a = ap.parse_args()
    labels, _, _, meta = gv.read(a.volume)
    cells = pd.read_csv(a.cells)
    zs = np.arange(a.start, a.stop + 1e-9, a.every)
    sec = cut(cells, labels, meta, zs, a.thickness)
    sec.to_csv(a.out, index=False)
    print(f"{sec.section_id.nunique() if len(sec) else 0} sections, {len(sec)} cells -> {a.out}")


if __name__ == "__main__":
    main()
