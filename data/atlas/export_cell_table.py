"""Exports the per-cell annotation table (a few MB) from the 3 GB atlas file.
Run from this folder after download_atlas.sh; writes atlas_cells.csv.gz."""
import anndata as ad

a = ad.read_h5ad("atlas.h5ad", backed="r")
cols = ["donor_id", "dataset", "cell_type_level1", "cell_type_level2",
        "origin", "sorting", "assay", "sex", "development_stage"]
a.obs[cols].to_csv("atlas_cells.csv.gz", index_label="cell")
print("rows written:", a.n_obs)
