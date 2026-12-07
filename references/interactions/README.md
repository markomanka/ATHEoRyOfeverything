# Ligand-receptor interactions

`interactions.csv` lists the interactions the behaviour catalogue
(`docs/behaviour-catalogue.md`) uses, one row each (ids I01-I19), with:

- the human ligand and receptor genes, and the mouse ligand;
- how the interaction is listed in the OmniPath consensus;
- whether the OmniPath consensus, CellPhoneDB, CellChatDB and the mouse
  consensus contain it, and in how many source databases it appears;
- sender and receiver cell types and a short note.

It is rebuilt from the resources bundled with LIANA by
`scripts/curate_interactions.py` (instructions in the script). The databases
themselves are not copied here: they combine sources under different terms.
