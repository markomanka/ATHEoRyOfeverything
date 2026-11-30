#!/usr/bin/env bash
# Downloads the integrated human plaque atlas (about 3 GB) into this folder.
# Only needed to re-create atlas_cells.csv.gz or to work with gene expression.
set -euo pipefail
cd "$(dirname "$0")"
URL="https://datasets.cellxgene.cziscience.com/ad9f52c0-054b-4dc5-944c-46c376a544cf.h5ad"
echo "Download size in bytes:"
curl -sIL "$URL" | grep -i '^content-length' || echo "(size not reported)"
read -r -p "Download into $(pwd)/atlas.h5ad? [y/N] " ok
[ "$ok" = "y" ] || { echo "Cancelled."; exit 0; }
curl -L -C - -o atlas.h5ad "$URL"
