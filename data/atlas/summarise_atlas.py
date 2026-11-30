"""Prints a summary of the atlas annotations without loading expression data.
Run from this folder after download_atlas.sh; writes atlas_summary.txt."""
import anndata as ad
import pandas as pd

pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 1000)
pd.set_option("display.max_columns", 100)

a = ad.read_h5ad("atlas.h5ad", backed="r")
obs = a.obs
lines = [f"cells x genes: {a.shape}", f"title: {a.uns.get('title', 'n/a')}",
         f"obs columns: {list(obs.columns)}", f"embeddings: {list(a.obsm.keys())}"]
for c in obs.columns:
    n = obs[c].nunique()
    if n <= 80 and obs[c].dtype.name in ("category", "object", "bool"):
        lines.append(f"\n== {c} ({n} values) ==\n{obs[c].value_counts().to_string()}")
    else:
        lines.append(f"\n== {c}: {n} distinct values, type {obs[c].dtype.name} ==")
for x, y in [("cell_type", "tissue"), ("cell_type", "disease"), ("tissue", "disease")]:
    if x in obs.columns and y in obs.columns:
        lines.append(f"\n== {x} by {y} ==\n{pd.crosstab(obs[x], obs[y]).to_string()}")
if "donor_id" in obs.columns:
    lines.append(f"\ndonors: {obs['donor_id'].nunique()}")
    if "tissue" in obs.columns:
        lines.append("\n== donors per tissue ==\n"
                     + obs.groupby("tissue", observed=True)["donor_id"].nunique().to_string())
text = "\n".join(lines)
open("atlas_summary.txt", "w").write(text + "\n")
print(text)
