"""Virtual histology: cuts sections across a 3D per-cell table, at positions
along the vessel axis, and measures each like a slide.

The model lives at in vivo size. With --protocol the section is deformed to
what the slide shows after excision and processing (model/volume/deformation.py):
positions, section spacing and distance to the cap are then in slide
micrometres. Distance to the cap is measured within the section plane, as on
a slide.

    python analysis/virtual_section.py --volume volume/collar_5w --cells cells3d.csv \\
        --from 1000 --to 3000 --every 100 --protocol immersion_paraffin --out sections.csv

--from and --to are in vivo positions along the vessel; --every is the spacing
between sections on the block, in slide micrometres (100 as in Daissormont 2011).

Output: the per-cell format of docs/data-format.md plus section columns,
ready for analysis/distance_profiles.py (one section at a time, or pooled).
"""
import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import ndimage
from scipy.spatial import cKDTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "model" / "volume"))
import generate_volume as gv  # noqa: E402
import deformation as df  # noqa: E402

INTIMA = [gv.R[n] for n in gv.REGIONS[1:10]]   # cap ... plaque_free_wall


def section_positions(start, stop, every, protocol="in_vivo"):
    """In vivo z of sections spaced `every` slide micrometres apart."""
    step = every / df.PROTOCOLS[protocol].axial_factor
    return np.arange(start, stop + 1e-9, step)


def cut(cells, labels, meta, z_positions, thickness=10.0, protocol="in_vivo"):
    """thickness: of the cut, in slide micrometres (repaired 2 January 2027: it
    was read as in vivo). Tissue that has shortened along the vessel puts more
    of it into the same cut: thickness / axial_factor in vivo micrometres."""
    pr = df.PROTOCOLS[protocol]
    slab = thickness / pr.axial_factor
    v = meta["voxel_um"]
    z0, x0, y0 = meta["origin_um"]
    nz, nx, ny = labels.shape
    out = []
    for k, zc in enumerate(z_positions):
        sec = cells[(cells.z_um - zc).abs() <= slab / 2].copy()
        iz = int(np.floor((zc - z0) / v))
        if sec.empty or not 0 <= iz < nz:
            continue
        L = labels[iz]
        sec["region"] = np.array(gv.REGIONS)[gv.lookup(labels, meta, sec.x_um, sec.y_um, np.full(len(sec), zc))]
        lumen = L == gv.R["lumen"]
        centre = df.lumen_centre(lumen, x0, y0, v)
        if centre is None:                      # occluded: use the wall centroid
            centre = df.lumen_centre(L != gv.R["outside"], x0, y0, v)
        a_theta = df.boundary_radius(lumen, x0, y0, v, centre)
        iel_theta = df.boundary_radius(lumen | np.isin(L, INTIMA), x0, y0, v, centre)
        frac = df.area_depth_fraction(sec.x_um.values, sec.y_um.values, a_theta, iel_theta, centre)
        in_intima = sec.region.isin([gv.REGIONS[i] for i in INTIMA]).values
        sec["intima_depth_fraction"] = np.where(in_intima, frac.round(3), np.nan)

        # Positions on the slide, and distance to the cap measured there.
        xs, ys = df.to_section(sec.x_um.values, sec.y_um.values, a_theta, centre, pr)
        cap = L == gv.R["cap"]
        if cap.any():
            ix, iy = np.nonzero(cap)
            # Four points per cap voxel, so that the deformed cap stays dense.
            q = np.array([-0.25, 0.25]) * v
            cx = (x0 + (ix + 0.5) * v)[:, None] + np.repeat(q, 2)[None, :]
            cy = (y0 + (iy + 0.5) * v)[:, None] + np.tile(q, 2)[None, :]
            hx, hy = df.to_section(cx.ravel(), cy.ravel(), a_theta, centre, pr)
            d, _ = cKDTree(np.column_stack([hx, hy])).query(np.column_stack([xs, ys]))
            d[(sec.region == "cap").values] = 0.0
            sec["distance_to_cap_um"] = d.round(2)
        else:
            sec["distance_to_cap_um"] = -1.0
        # The cell's own position in the living vessel is kept; x_um and y_um
        # become slide positions, so distance_profiles.py treats each section
        # as a slide (no further slicing).
        sec = sec.rename(columns={"z_um": "z_cell_um", "x_um": "x_invivo_um", "y_um": "y_invivo_um"})
        sec["x_um"], sec["y_um"] = xs.round(2), ys.round(2)
        sec.insert(0, "protocol", protocol)
        sec.insert(0, "section_block_um", round(float(zc * pr.axial_factor), 2))
        sec.insert(0, "section_z_um", round(float(zc), 2))
        sec.insert(0, "section_id", k)
        out.append(sec)
    return pd.concat(out, ignore_index=True) if out else pd.DataFrame()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--volume", required=True)
    ap.add_argument("--cells", required=True)
    ap.add_argument("--from", dest="start", type=float, required=True, help="in vivo um along the vessel")
    ap.add_argument("--to", dest="stop", type=float, required=True, help="in vivo um along the vessel")
    ap.add_argument("--every", type=float, default=100.0, help="slide um between sections (100 as in Daissormont 2011)")
    ap.add_argument("--thickness", type=float, default=10.0, help="slide um: thickness of the cut")
    ap.add_argument("--protocol", choices=sorted(df.PROTOCOLS), default="in_vivo")
    ap.add_argument("--out", default="sections.csv")
    a = ap.parse_args()
    labels, _, _, meta = gv.read(a.volume)
    cells = pd.read_csv(a.cells)
    zs = section_positions(a.start, a.stop, a.every, a.protocol)
    sec = cut(cells, labels, meta, zs, a.thickness, a.protocol)
    sec.to_csv(a.out, index=False)
    print(f"{sec.section_id.nunique() if len(sec) else 0} sections ({a.protocol}), {len(sec)} cells -> {a.out}")


if __name__ == "__main__":
    main()
