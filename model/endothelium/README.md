# Endothelium

Endothelial cells as surface agents, with two switches of
`docs/behaviour-catalogue.md`: M0, shear sensing (B1), and M1, LDL entry and
retention in the intima under each cell (B1b). Reference implementation in
Python; the BioDynaMo behaviours will be checked against it.

    python model/endothelium/test_endothelium.py
    python model/endothelium/test_ldl.py
    python model/endothelium/endothelium.py --experiment constrictive_collar --days 42 --out s0.csv
    python model/endothelium/ldl.py --group apoe_western --experiment constrictive_collar --days 42
    python model/endothelium/ldl.py --group apoe_western --experiment sham --m2c

Experiments: `constrictive_collar`, `non_constrictive_collar`, `sham`,
`collar_one_day`. Groups (plasma cholesterol from von der Thüsen 2001):
`apoe_western`, `apoe_chow`, `ldlr_western`, `ldlr_chow`,
`apoe3_leiden_western`, `wild_type_western`. `--m2c` turns on endothelial
crystals (`--s2c` still works). `ldl.py` prints, for the segments upstream of, inside and downstream
of the collar: lipid content, whether it is accumulating, adhesion, CCL2, and
whether a lesion is predicted. Each run records its switches.

Both tests together take under half a minute. They need numpy and scipy
(scipy through `model/volume/generate_volume.py`); CI installs both.

    python model/endothelium/identifiability.py

audits what the calibration data pin down in M0 and M1
(`docs/identifiability.md`); about a minute.

    python model/endothelium/test_foam.py

runs B2 to B4 (`foam.py`: monocyte entry, macrophages, foam cells) against
the test plan `docs/test-plan-b2-b4.md` and prints every result, passed or
failed (`docs/results-b2-b4.md`); a few seconds. Only code checks fail the build.

    python model/endothelium/test_growth.py

runs milestone 0.3 (`growth.py`: flow feedback M6, lesional recruitment M7,
local division M8, monocytosis M9 and crystals M2c on top of B2 to B4) against
`docs/test-plan-0.3.md`, from the recorded fits (`growth_fits.json`); about half
a minute. `--fit` refits every run (about eight minutes). Results:
`docs/results-0.3.md`. `growth.py` with all switches off replaces `foam.py`,
whose section area has a known error.

    python model/endothelium/test_brake.py

runs the second part of milestone 0.3 (macrophage loss F1, depth limit M10)
against `docs/test-plan-0.3-brake.md`; about a minute. `--fit` refits (about 15
minutes), `--map` recomputes the map (about 8). Results:
`docs/results-0.3-brake.md`.

    python model/endothelium/test_wall.py

runs the third part of milestone 0.3 (smooth muscle M11 and M12, matrix M13)
against `docs/test-plan-0.3-wall.md`; about two minutes. `--fit all` refits
(about 16 minutes), `--variants` refits the variants of the best run (about 9).
Results: `docs/results-0.3-wall.md`.

    python model/endothelium/test_lipid.py

runs the fourth part of milestone 0.3 (read-out of the lipid stain, M12a, M13d,
division at measured rates) against `docs/test-plan-0.3-lipid.md`; about four
minutes. `--checks` runs only the code checks (seconds), `--fit all` refits (about
9 minutes), `--variants` and `--explore` refit the variants (about 9). Results:
`docs/results-0.3-lipid.md`.

    python model/endothelium/test_retention.py

runs the fifth part of milestone 0.3 (retention M1r, lipid-dependent entry of smooth
muscle M11d, early matrix M13e, recruitment as a switch M7s) against
`docs/test-plan-0.3-retention.md`; a few minutes. `--checks`, `--fit all` (about 20
minutes on one core) and `--variants` (about 8) as above. Results:
`docs/results-0.3-retention.md`.

    python model/endothelium/test_supply.py

runs the sixth part of milestone 0.3 (supply of lipid that rises with the lesion M1p, M1h, M1s; recruitment
and division that need lipid M7f, M8f; early cells without actin M12e) against
`docs/test-plan-0.3-supply.md`; about four minutes. `--checks`, `--fit all` (about 25 minutes on
one core) and `--variants` (about 14) as above. Results: `docs/results-0.3-supply.md`.

    python model/endothelium/test_repair.py

guards every repair of 2 January 2027 (`docs/repairs-0.3.md`) and reads the tests as they are scored from now on
(`docs/repair-plan-0.3.md`, section 4) on two examples; under a minute. The recorded fits of parts one to six belong to
commit `ecc1d88`; the files above read them with the repaired code and say how many no longer give their recorded misfit.

    python model/endothelium/test_refit.py --check

reads the fits made on the repaired code (`docs/results-0.3-repair.md`) and checks that they give their recorded misfit; ten seconds. Without
`--check`, all of them against the old and the new tests (about 11 minutes). `--explore read`: what makes T28 pass. `--fit old`, `--fit new`,
`--variants` and `--explore fit` make the fits again (20, 6, 5 and 6 minutes on one or two cores).

Limits: shear is a steady Poiseuille estimate, the same all around the lumen
and blind to the jet and recirculation downstream of the collar, so downstream
equals upstream. A "predicted lesion" means lipid accumulating under an
activated endothelium; the cells that build the lesion are not written yet.
