"""Cell-type composition of human carotid plaques from the integrated plaque atlas.

Input:  data/atlas/atlas_cells.csv.gz  (per-cell annotations, exported by
        data/atlas/export_cell_table.py)
Output: tables in analysis/output/, and a summary printed on screen.

All shares are computed per donor, then summarised across donors
(median, interquartile range, full range), so that large donors do not dominate.
"""
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
CELLS = HERE.parent / "data" / "atlas" / "atlas_cells.csv.gz"
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)

IMMUNE = ["T cell", "Macrophage", "Monocyte", "NK cell", "B cell",
          "Dendritic cell", "Neutrophil", "Mast cell", "Plasma cell"]


def summarise(shares):
    d = shares.describe().T
    s = pd.DataFrame({
        "median": d["50%"], "q25": d["25%"], "q75": d["75%"],
        "min": d["min"], "max": d["max"], "donors": d["count"].astype(int),
    })
    return s.round(2).sort_values("median", ascending=False)


def per_donor_shares(cells, column, min_cells):
    n = cells.groupby("donor_id").size()
    keep = n[n >= min_cells].index
    c = cells[cells.donor_id.isin(keep)]
    return pd.crosstab(c.donor_id, c[column], normalize="index") * 100


def main():
    df = pd.read_csv(CELLS)
    carotid = df[df.origin == "carotid"]
    unsorted = carotid[carotid.sorting == "unsorted"]

    print(f"Unsorted carotid: {len(unsorted)} cells, "
          f"{unsorted.donor_id.nunique()} donors, "
          f"{unsorted.dataset.nunique()} datasets")

    tables = {
        # Whole-tissue composition: unsorted samples only.
        "composition_unsorted_carotid":
            per_donor_shares(unsorted, "cell_type_level1", 1),
        # The same without the three donors of fewer than 100 cells, whose shares are the least certain. The register keeps
        # the table above; this one shows how much the choice matters (T cells 27.4 instead of 29.0%).
        "composition_unsorted_carotid_100_cells":
            per_donor_shares(unsorted, "cell_type_level1", 100),
        # Macrophage subsets: all carotid samples (immune sorting does not
        # change proportions within the lineage); donors with >= 100 macrophages.
        "macrophage_subsets_carotid":
            per_donor_shares(carotid[carotid.cell_type_level1 == "Macrophage"],
                             "cell_type_level2", 100),
        # Endothelial subsets: unsorted carotid; donors with >= 100 ECs.
        "endothelial_subsets_unsorted_carotid":
            per_donor_shares(unsorted[unsorted.cell_type_level1 == "EC"],
                             "cell_type_level2", 100),
    }
    for name, shares in tables.items():
        s = summarise(shares)
        s.to_csv(OUT / f"{name}.csv")
        print(f"\n== {name} (% per donor) ==\n{s.to_string()}")

    # Rare populations as share of immune cells; donors with >= 500 immune cells.
    imm = carotid[carotid.cell_type_level1.isin(IMMUNE)]
    n = imm.groupby("donor_id").size()
    imm = imm[imm.donor_id.isin(n[n >= 500].index)]
    rows = []
    for label in ["Plasmacytoid dendritic cell", "Neutrophil"]:
        f = (imm.cell_type_level2 == label).groupby(imm.donor_id).mean() * 100
        rows.append({"population": label, "median": f.median(),
                     "q25": f.quantile(.25), "q75": f.quantile(.75),
                     "max": f.max(), "donors": len(f),
                     "donors_with_zero": int((f == 0).sum())})
    rare = pd.DataFrame(rows).round(2)
    rare.to_csv(OUT / "rare_populations_share_of_immune.csv", index=False)
    print(f"\n== rare populations, % of immune cells ==\n{rare.to_string(index=False)}")


if __name__ == "__main__":
    main()
