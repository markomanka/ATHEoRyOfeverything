# Integrated human plaque atlas

Source: integrated single-cell atlas of human atherosclerotic plaques,
Nature Communications 2025, https://doi.org/10.1038/s41467-025-63202-x

Data: CELLxGENE collection
https://cellxgene.cziscience.com/collections/db70986c-7d91-49fe-a399-a4730be394ac

| File | What it is |
|---|---|
| `atlas_cells.csv.gz` | Per-cell annotations: donor, dataset, cell type (two levels), artery, sorting, assay, sex, age. No expression data. |
| `atlas_summary.txt` | Overview of the annotations (259,116 cells, 73 donors; 50 carotid donors) |
| `download_atlas.sh` | Downloads the full file (about 3 GB, not kept in the repository) |
| `summarise_atlas.py` | Re-creates `atlas_summary.txt` from the full file |
| `export_cell_table.py` | Re-creates `atlas_cells.csv.gz` from the full file |

The analysis scripts need only `atlas_cells.csv.gz`. To re-create it and the
summary from scratch, the environment also needs `anndata`, which brings many
dependencies, so it is not installed by default:

```bash
micromamba create -y -f ../../environment.yml
micromamba install -y -n atheory -c conda-forge anndata
./download_atlas.sh
micromamba run -n atheory python summarise_atlas.py
micromamba run -n atheory python export_cell_table.py
rm atlas.h5ad
```

**Licence.** The data are distributed by CZ CELLxGENE under CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/), as stated for all datasets on
the platform; `atlas_cells.csv.gz` and `atlas_summary.txt` are redistributed
under the same licence. Attribution: the authors of the integrated
single-cell atlas of human atherosclerotic plaques, Nature Communications
2025, https://doi.org/10.1038/s41467-025-63202-x, via the CELLxGENE
collection above. Changes: only per-cell annotations are kept (donor,
dataset, cell type, artery, sorting, assay, sex, age); no expression data.
The authors' analysis code (https://github.com/heiniglab/reproducibility-plaque-atlas,
GNU GPL) is not used here; the scripts in this folder are our own.

**Limits as a benchmark.** Sorted samples (CD45+, T cells only) inflate immune
proportions, so whole-tissue composition uses unsorted samples only.
Dissociation under-counts foam cells, smooth muscle cells and neutrophils.
There is no information on plaque region or symptom status.
