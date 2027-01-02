"""Cell composition by distance to the fibrous cap.

The same function reads a per-cell table from the model or from histology
(format in docs/data-format.md), so model and data are measured alike.

    python analysis/distance_profiles.py --cells cells.csv [--bands bands.csv]
        [--bin 50] [--slice-um 10] [--out profile.csv]

Columns needed: cell_type, distance_to_cap_um. Optional: z_um (model output;
then only cells within --slice-um of the mid-plane are kept, like a section),
region (then only plaque regions are kept, matching the band areas).
With --bands (plaque area per distance band), densities per mm^2 of section
are added; without it, counts and shares only.
"""
import argparse
import sys
import pandas as pd

PLAQUE_REGIONS = {"cap", "necrotic_core", "shoulder_left", "shoulder_right",
                  "shoulder_upstream", "shoulder_downstream", "plaque_base",
                  "plaque_fibrous", "plaque_free_wall"}


def load_cells(path, slice_um):
    cells = pd.read_csv(path)
    missing = {"cell_type", "distance_to_cap_um"} - set(cells.columns)
    if missing:
        sys.exit(f"{path}: missing columns {sorted(missing)}")
    if "region" in cells.columns:
        cells = cells[cells.region.isin(PLAQUE_REGIONS)]
    if "z_um" in cells.columns and slice_um:
        mid = (cells.z_um.min() + cells.z_um.max()) / 2
        cells = cells[(cells.z_um - mid).abs() <= slice_um / 2]
    return cells[cells.distance_to_cap_um >= 0]


def profile(cells, bin_um, bands=None):
    """Sections may be pooled (column section_id in cells): counts are summed, and so is the area they are divided by.
    bands: one table for every section, or one per section with its own section_id."""
    sections = cells["section_id"].nunique() if "section_id" in cells.columns else 1
    edges = list(range(0, int(cells.distance_to_cap_um.max() + bin_um) + 1, int(bin_um)))
    cells = cells.assign(band_start_um=pd.cut(cells.distance_to_cap_um, edges, right=False,
                                              labels=edges[:-1]).astype(int))
    counts = cells.groupby(["band_start_um", "cell_type"]).size().rename("count").reset_index()
    totals = counts.groupby("band_start_um")["count"].transform("sum")
    counts["share_in_band"] = (counts["count"] / totals).round(4)
    counts.insert(1, "band_end_um", counts.band_start_um + int(bin_um))
    if bands is not None:
        if "section_id" in bands.columns:
            if "section_id" in cells.columns:
                bands = bands[bands.section_id.isin(cells.section_id.unique())]
            area = bands.groupby("band_start_um")["plaque_area_um2"].sum()
        else:
            area = bands.set_index("band_start_um")["plaque_area_um2"] * sections
        counts["plaque_area_mm2"] = counts.band_start_um.map(area) / 1e6
        counts["density_per_mm2"] = (counts["count"] / counts.plaque_area_mm2).round(1)
    return counts


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cells", required=True)
    ap.add_argument("--bands")
    ap.add_argument("--bin", type=float, default=50)
    ap.add_argument("--slice-um", type=float, default=10)
    ap.add_argument("--out", default="distance_profile.csv")
    a = ap.parse_args()
    cells = load_cells(a.cells, a.slice_um)
    if cells.empty:
        sys.exit("no plaque cells with a distance to the cap (stages S0 and S1 have no cap)")
    bands = pd.read_csv(a.bands) if a.bands else None
    if bands is not None and int(bands.band_end_um.iloc[0] - bands.band_start_um.iloc[0]) != int(a.bin):
        sys.exit("--bin must match the band width in the bands file")
    prof = profile(cells, a.bin, bands)
    prof.to_csv(a.out, index=False)
    print(f"{len(cells)} cells in {prof.band_start_um.nunique()} bands -> {a.out}")
    first = prof[prof.band_start_um <= 3 * a.bin]
    print(first.to_string(index=False))


if __name__ == "__main__":
    main()
