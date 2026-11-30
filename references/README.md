# Reference register

`reference_register.csv` lists every parameter and benchmark value the model
relies on, one row per value, with its source and how far it has been checked.

**The master copy is the shared sheet** "Vessel wall model: reference register"
(https://claude.ai/artifact/S1fCTr9gq5PD8FQSdoJJCi), where rows are verified.
The CSV here is a snapshot, exported at each milestone so that the repository
records what the model actually used. Current snapshot: 2026-11-27, about 145 rows, downloaded from the sheet as CSV.

## Columns

| Column | Content |
|---|---|
| Parameter | What the value is |
| Value, Unit | As reported; text where the source gives a range or comparison |
| Context | Species, vessel, region, condition |
| Source | First author and year |
| Status | See below |
| Verified in paper (who, date) | Filled in when someone has checked the value in the full text |
| Module | Which part of the model uses it |
| Statistic and n | Mean or median, dispersion type, number of specimens |
| Link | DOI, or PubMed when there is no DOI |
| Evidence or quote | The sentence the value came from, where available |
| Notes | What to check, caveats |

## Status

| Status | Meaning |
|---|---|
| Verified in paper | Checked in the full text (table, figure or results) |
| Abstract checked | Matches the PubMed abstract; full text not yet checked |
| Tool-extracted | From the extraction tool, with quote; not yet checked |
| Computed | Calculated by a script in this repository (see `analysis/`) |
| Values to extract | Source identified, numbers not yet pulled |
| Suspect | Likely extraction or unit error; kept so it is not re-added |
| Gap | No citeable source yet |

Only "Verified in paper" and "Computed" values should be cited as model inputs.
