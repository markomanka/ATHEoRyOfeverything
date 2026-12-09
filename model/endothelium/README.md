# Endothelium

Endothelial cells as surface agents and switch S0 (shear sensing): behaviour
B1 of `docs/behaviour-catalogue.md`. Reference implementation in Python; the
BioDynaMo behaviour will be checked against it.

    python model/endothelium/test_endothelium.py
    python model/endothelium/endothelium.py --experiment constrictive_collar --days 42 --out s0.csv

Experiments: `constrictive_collar`, `non_constrictive_collar`, `sham`,
`collar_one_day`. The output has one row per ring of cells and per day:
position along the vessel, activation (0 to 1) and the MCP-1 positive share of
the intima derived from it.

Runs in a few seconds; needs numpy only.

Limits: shear is a steady Poiseuille estimate, the same all around the lumen
and blind to the jet and recirculation downstream of the collar. S0 says
where and when the endothelium is activated; it does not make a lesion.
