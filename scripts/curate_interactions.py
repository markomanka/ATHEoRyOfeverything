"""Curated ligand-receptor table for the behaviour catalogue.

Checks each interaction the model uses against the ligand-receptor resources
bundled with LIANA (consensus from OmniPath, plus CellPhoneDB, CellChatDB and
the other source databases), in human and in mouse. Only the selected pairs
are written out; the databases themselves are not copied into this repository.

    pip download --no-deps liana -d /tmp/liana && unzip -o /tmp/liana/liana-*.whl -d /tmp/liana
    python scripts/curate_interactions.py --resource /tmp/liana/liana/resource/omni_resource.csv \
        --out references/interactions/interactions.csv

Checked against liana 2.1.2. Edit SELECTED to add interactions; each needs a
behaviour (docs/behaviour-catalogue.md) that uses it.
"""
import argparse
import re

import pandas as pd

# id, behaviour, ligand (human), receptor genes (human), mouse ligand, sender, receiver, note
SELECTED = [
    ("I01", "B2 monocyte entry", "CCL2", ["CCR2"], "Ccl2", "endothelium, SMC, macrophage", "monocyte", ""),
    ("I02", "B2 monocyte entry", "CCL5", ["CCR5"], "Ccl5", "platelet, T cell, endothelium", "monocyte, T cell", "CCL5 also binds CCR1 and CCR3"),
    ("I03", "B2 monocyte entry", "CX3CL1", ["CX3CR1"], "Cx3cl1", "endothelium, SMC", "monocyte", ""),
    ("I04", "B2 monocyte entry", "VCAM1", ["ITGA4", "ITGB1"], "Vcam1", "endothelium", "monocyte, T cell", "adhesion, not soluble"),
    ("I05", "B2 monocyte entry", "ICAM1", ["ITGAL", "ITGB2"], "Icam1", "endothelium", "monocyte, neutrophil, T cell", "adhesion, not soluble"),
    ("I06", "B2 monocyte entry", "SELE", ["SELPLG"], "Sele", "endothelium", "monocyte, neutrophil", "rolling; listed with SELPLG or CD44 depending on source"),
    ("I07", "B3 differentiation", "CSF1", ["CSF1R"], "Csf1", "endothelium, SMC", "monocyte, macrophage", "filed as CSF1_IL34 in the consensus"),
    ("I08", "B8 CXCR4 axis", "CXCL12", ["CXCR4"], "Cxcl12", "SMC, endothelium, stromal", "neutrophil, T cell, monocyte", "Bot 2014"),
    ("I09", "B7 neutrophil entry", "CXCL1", ["CXCR2"], "Cxcl1", "macrophage, endothelium", "neutrophil", "mouse KC; Bound 2026 (R848 state)"),
    ("I10", "B7 neutrophil entry", "CXCL2", ["CXCR2"], "Cxcl2", "macrophage", "neutrophil", "Bound 2026 (R848 state)"),
    ("I11", "B7 neutrophil entry", "CXCL8", ["CXCR1"], None, "macrophage, endothelium", "neutrophil", "no mouse orthologue: human version only"),
    ("I12", "B5 macrophage states", "TGFB1", ["TGFBR1", "TGFBR2"], "Tgfb1", "macrophage, SMC, endothelium (high shear)", "macrophage, SMC", "Bound 2026: towards scar-associated state; Slager 2005b"),
    ("I13", "B5 macrophage states", "SPP1", ["CD44"], "Spp1", "scar-associated macrophage", "SMC, fibroblast", "Bound 2026"),
    ("I14", "B5 macrophage states", "SPP1", ["ITGAV", "ITGB3"], "Spp1", "scar-associated macrophage", "SMC, endothelium", "Bound 2026"),
    ("I15", "B5 macrophage states", "IL1B", ["IL1R1", "IL1RAP"], "Il1b", "macrophage (inflammatory state)", "endothelium, SMC, macrophage", "Bound 2026 (R848 state)"),
    ("I16", "B5 macrophage states", "IFNG", ["IFNGR1", "IFNGR2"], "Ifng", "T cell", "macrophage", "lymphoid module input"),
    ("I17", "B5 macrophage states", "IL10", ["IL10RA", "IL10RB"], "Il10", "macrophage, T cell", "macrophage", ""),
    ("I18", "B6 efferocytosis", "GAS6", ["MERTK"], "Gas6", "SMC, macrophage", "macrophage", "bridges apoptotic cells to MERTK"),
    ("I19", "B9 smooth muscle", "PDGFB", ["PDGFRB"], "Pdgfb", "endothelium, macrophage", "SMC", "migration and proliferation"),
]


def split(name):
    return set(re.split(r"_", str(name).upper()))


def find(res, ligand, receptors):
    """Rows where the ligand (alone or in a merged name) meets a receptor complex
    containing all requested receptor genes, in either column order."""
    want = {g.upper() for g in receptors}
    lig = ligand.upper()
    a = res.source_genesymbol.map(lambda s: lig in split(s)) & res.target_genesymbol.map(lambda t: want <= split(t))
    b = res.target_genesymbol.map(lambda s: lig in split(s)) & res.source_genesymbol.map(lambda t: want <= split(t))
    return res[a | b]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--resource", required=True, help="liana/resource/omni_resource.csv")
    ap.add_argument("--out", default="references/interactions/interactions.csv")
    a = ap.parse_args()
    res = pd.read_csv(a.resource)
    human_sources = sorted(set(res.resource) - {"consensus", "mouseconsensus"})
    rows = []
    for iid, beh, lig, recs, mlig, sender, receiver, note in SELECTED:
        h = find(res, lig, recs)
        m = find(res[res.resource == "mouseconsensus"], mlig, [r.capitalize() for r in recs]) if mlig else h.iloc[0:0]
        srcs = sorted(set(h.resource) & set(human_sources))
        cons = h[h.resource == "consensus"]
        rows.append({
            "id": iid, "behaviour": beh, "ligand": lig, "receptor": "+".join(recs),
            "mouse_ligand": mlig or "",
            "as_listed_human": "; ".join(sorted(set(cons.source_genesymbol + " -> " + cons.target_genesymbol))),
            "in_consensus": len(cons) > 0, "in_cellphonedb": "cellphonedb" in srcs,
            "in_cellchatdb": "cellchatdb" in srcs, "n_source_databases": len(srcs),
            "in_mouse_consensus": len(m) > 0,
            "sender": sender, "receiver": receiver, "note": note,
        })
    out = pd.DataFrame(rows)
    out.to_csv(a.out, index=False)
    print(out[["id", "ligand", "receptor", "in_consensus", "in_cellphonedb", "in_cellchatdb",
               "n_source_databases", "in_mouse_consensus"]].to_string(index=False))


if __name__ == "__main__":
    main()
