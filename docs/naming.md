# Names used in this repository

> **Note of 30 December 2026.** As coded, M1r and M13r raise the entry of LDL, not its retention, and "depth limit"
> misnames what the source of M10 shows (`docs/corrections-2026-12-30.md`, rows 3 and 5). The names stay until the
> repair plan. The text below is left as written.

Three series of names, each for one kind of thing. Decided 14 December 2026.

| Series | What it names | Where it is defined |
| --- | --- | --- |
| **M0 to M5** | Mechanism switches: rules that run together for a whole simulation and can each be turned off (off = knock-out of that mechanism) | `docs/behaviour-catalogue.md`, section "Mechanism switches" |
| **S0 to S4** | Stages of the plaque: geometries of the wall, from healthy (S0) to advanced (S4) | `docs/vessel-segment-spec.md`; `scripts/geometry/stages.py`; `model/geometry/wall_geometry.h` |
| **F1 to F5** | Cell fates under stress, tracked by what they release and leave behind | `docs/behaviour-catalogue.md`, section "Cell fates under stress" |

Sub-switches carry a letter (M2a, M2b, M2c) or a suffix (F3r, a switchable
condition inside F3). B1 to B9 remain the behaviours of the catalogue and
I01 to I19 the curated interactions. H1 is a hypothesis on record without a
rule.

## Mechanism switches

| Switch | Content | State |
| --- | --- | --- |
| M0 | Shear sensing by the endothelium | Python reference written and tested |
| M1 | LDL residence: entry, retention and saturable clearance | Python reference written and tested with M0 |
| M2a | Crystals, immune: inflammasome in macrophages | Catalogue only |
| M2b | Crystals, mechanical: tissue damage | Catalogue only |
| M2c | Crystals, endothelial: permeability and adhesion without low shear | Option in `model/endothelium/ldl.py`, off by default |
| M3 | Stretch sensing | Catalogue only |
| M4 | Lymphatic drainage | Not started; draft predictions in `docs/predictions.md` |
| M5 | Lipid phase state of the ester pool | Catalogue only |
| M6 | Flow feedback: the plaque narrows the lumen, flow and shear follow | Python reference written and tested (`docs/results-0.3.md`) |
| M7 | Lesional recruitment: macrophages add to monocyte entry | Python reference written and tested (`docs/results-0.3.md`) |
| M8 | Local proliferation of lesional macrophages | Python reference written and tested (`docs/results-0.3.md`) |
| M9 | Hypercholesterolaemic monocytosis: monocyte supply rises with time on diet | Python reference written and tested (`docs/results-0.3.md`) |
| M10 | Depth limit: only macrophages near the surface recruit or divide | Python reference written and tested (`docs/results-0.3-brake.md`) |
| M11 (a, b, c) | Smooth muscle entry and expansion, triggered by low shear (a), macrophages (b) or the collar itself (c) | Python reference written and tested (`docs/results-0.3-wall.md`) |
| M12 | Smooth muscle cells lose actin and take up lipid | As M11 |
| M13, M13r | Matrix laid down by smooth muscle cells, as a field; M13r: matrix retains LDL | As M11 |
| M12a, M13d | M12a: smooth muscle cells with actin take up lipid too; M13d: macrophages break matrix down | Python reference written and tested (`docs/results-0.3-lipid.md`); M12a off by default |
| M1r, M11d, M13e, M7s | M1r: low shear raises retention of LDL, not entry; M11d: smooth muscle enters only where lipid accumulates; M13e: early matrix from the media; M7s: recruitment as a switch | Python reference written and tested (`docs/results-0.3-retention.md`). M1r and M11d adopted as working rules, M1 and M11a kept as switches; M13e not adopted |
| M1p, M1h, M1s, M7f, M8f, M12e | M1p: entry of LDL rises with the lesion; M1h: holding of LDL rises with the lesion; M1s: a limit on holding, lost with the lesion; M7f, M8f: lesional recruitment and division only where lipid accumulates; M12e: a share of smooth muscle arrives without actin | Python reference written and tested (`docs/results-0.3-supply.md`). M1p, M7f and M8f adopted as working rules; M1h, M1s and M12e kept as switches, off |
| M11p, M11i, M11s | M11p: smooth muscle grows with plasma lipid; M11i: with inflammation, measured by the macrophages of the lesion; M11s: it divides near the surface | Provisional; test plan dated 28 December 2026 (`docs/test-plan-0.3-muscle.md`) |
| M1b, M14 | M1b: LDL binds to sites that fill, in place of M1r as coded; M14: the space inside the lamina widens with the lesion. Test T28: no lesion after a collar removed at one day | Provisional; repair plan dated 1 January 2027 (`docs/repair-plan-0.3.md`); in `growth.py` since 2 January 2027, off by default |

## Why the switches were renamed

The specification uses S0 to S4 for the stages of the plaque. The mechanism
switches were first also called S0 to S5, so "S1" could mean either the
thickened wall or LDL residence. The switches became M0 to M5; the stages
kept S, since the specification and the geometry code use it.

Stages are comparison targets, not inputs: in a run the stage must emerge from
states reached inside the run (thresholds), not from a clock.

## Old names in the history

Commits up to `6de0c61` (10 December 2026, delivery `athero-s1`) call the
switches S0 to S5. In those commits and in the delivery names:

| Old | New |
| --- | --- |
| S0 | M0 |
| S1 | M1 |
| S2, S2a, S2b, S2c | M2, M2a, M2b, M2c |
| S3, S4, S5 | M3, M4, M5 |

The stage names S0 to S4 in the specification and the geometry code were
never switches and are unchanged. In code, `S0Params` and `S1Params` became
`M0Params` and `M1Params`; the command-line option `--s2c` of
`model/endothelium/ldl.py` became `--m2c` (the old spelling still works), and
its JSON output lists the switches as `M0`, `M1`, `M2c`. In the reference
register, the module names and parameter names follow the new series; one
note about the stage transition S1 to S2 keeps its stage names.
