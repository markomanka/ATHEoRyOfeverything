# Corrections of 30 December 2026

Dated 30 December 2026, Marco Manca (drafted with Claude). **No rule, no test line and no result changes here, and no code
runs differently.** This page says what in the repository is known to be wrong. The repair comes after, from a plan written
before any code.

## Why

An outside audit of 28 December 2026 found errors in the documents and in the code of milestone 0.3. We checked its claims,
and then went back to the sources of every rule and test: `docs/translation-ledger.md`. The sources hold up; several
translations into functions and tests do not. This page lists:

1. statements in the repository that are wrong, and what holds instead;
2. defects in the code that are known and not yet repaired;
3. what the ledger concludes for each test;
4. which results of milestone 0.3 are touched;
5. what comes next.

Each page concerned now opens with a dated note that points here. Its text is left as written.

## 1. Statements that are wrong

| # | Where | It says | What holds | Ledger |
| --- | --- | --- | --- | --- |
| 1 | `docs/results-0.3-supply.md`; register row 380; T27 in `docs/test-plan-0.3-muscle.md` | In Ding 2010 about an eighth of the vessel is still open at day 56 (171,000 of about 196,000 µm²) | 196,000 µm² is the lumen by ultrasound before any lesion. On Ding's sections of day 56 the space inside the lamina is 175,000 µm² and the intima fills 98% of it; the paper reports near-total occlusion. The measured shares are 85% at day 42 (von der Thüsen 2001) and 98% at day 56: a model that closes at day 52 is not early, one that closes at day 34 is | E1, I4 |
| 2 | `docs/behaviour-catalogue.md` (two rows); `docs/identifiability.md`; register row 190; comment in `model/endothelium/endothelium.py` | No MCP-1 one day after placement of the collar (Ding 2010), so the endothelium answers after a lag of 24 hours | Ding's "1-day group" had its collar removed after one day and was examined 56 days after surgery. Nothing was measured one day after placement. The two measured points (46% at day 2, 72% at day 7) fit a rise without lag, with a time constant of 2.1 days and a plateau near 75%. What that group does show: no MCP-1 and no lesion 55 days after shear returned | G1 |
| 3 | `docs/test-plan-0.3-retention.md`; `docs/results-0.3-retention.md`; `docs/naming.md`; `model/endothelium/growth.py` | M1r: low shear raises the retention of LDL, not its entry. "Retention beats entry in all 32 pairs" | As coded, M1r multiplies the entry term and leaves removal untouched. The 32 pairs compared entry raised at once with entry raised over two weeks. The sources measured a capacity to bind LDL, which can fill. M13r has the same form | A2, H4 |
| 4 | `docs/test-plan-0.3-supply.md`; comment in `model/endothelium/growth.py` | M1s: half of the sites are taken at 440 mg/dl (Lewis 2023) | 440 mg/dl is our computation from two values of Figure 6 of that paper (register row 348). The paper gives no such number | A8 |
| 5 | `docs/test-plan-0.3-brake.md`; `docs/naming.md` | M10, depth limit: only macrophages near the surface recruit or divide (Zhu 2009) | Zhu 2009 places dividing cells at the edge of young lesions seen from the side of the lumen, not in a layer under the surface | G6 |
| 6 | `docs/test-plan-0.3-brake.md` | T11: entry per unit of supply rises with the lesion (Swirski 2006) | Swirski 2006 counted labelled cells per aorta. Per area of lesion, entry stayed constant; the total rose because lesions covered more surface | G4, G11 |
| 7 | `docs/test-plan-0.3-muscle.md` | M11p: growth of smooth muscle times (C − 449) / (1,005 − 449) | Below 449 mg/dl the factor is negative: at C = 0 it would remove cells at 0.18 per day. The formula is withdrawn | D2 |
| 8 | `docs/test-plan-0.3-muscle.md` | T26 tests the signal from macrophages to smooth muscle (van der Heijden 2017) | In that study the main effect is on recruitment, through the endothelium. The test cannot tell whether M11i holds | C2 |
| 9 | `docs/results-0.3.md` | T4 cannot be passed in one dimension | The failure is not one of dimension. In the cast the segment further upstream had lower shear than the plaque at every time and stayed healthy. A rule in which low shear alone starts a lesion fails T4 in any number of dimensions | I6 |
| 10 | `docs/model-notes.md` | The collar narrows the healthy lumen area by 31% | The label volume narrows it by 71% (`model/volume/generate_volume.py`; `docs/flow-and-mechanics.md`). 31% is what a collar of 0.30 mm does to the vessel of 0.36 mm of von der Thüsen 2001 | E3 |
| 11 | `docs/heartbeat-and-growth.md`; `docs/pulsation-and-concentrations.md`; `model/volume/heartbeat_numbers.py`; `model/volume/pulsation_numbers.py` | The fastest growth to reproduce is 1,800 µm² of section per day | 1,800 is the growth of the lipid stain (Ding 2010, days 28 to 56). The intima grows by 3,400 (Ding, days 28 to 56) and 5,300 µm² per day (von der Thüsen 2001, weeks 3 to 6) on sections, and areas on sections overstate life by 1.3 to 2 times: in life about 1,700 to 4,100. Three computed numbers scale with it: the surface moves 3.5 µm in three days, the lumen area changes with it, and what is held is diluted by 3% a day. They may be too low by up to 2.3 times. R2 and R3 are limits (3% of lumen area, 5 µm per step) and stand as written; they bind more often than the page says | E1 |
| 12 | Register row 162 | Pressure-fixed sections keep the size of life | Inside the collar Ding's sections are 1.3 to 1.5 times larger than the collar's bore. Compare ratios within a section | E1 |
| 13 | `docs/results-0.3-supply.md` | After closure nothing enters | In the code the closure does not hold (section 2) | |

Papers named in this table: Ding 2010 (https://doi.org/10.1152/ajpheart.00308.2009), von der Thüsen 2001
(https://doi.org/10.1161/01.CIR.103.8.1164), Lewis 2023 (https://doi.org/10.1161/ATVBAHA.122.318573), Zhu 2009
(https://doi.org/10.1084/jem.20090866), Swirski 2006 (https://doi.org/10.1073/pnas.0604260103), van der Heijden 2017
(https://doi.org/10.1161/ATVBAHA.117.309575). The cast is that of Xing 2018 (https://doi.org/10.1098/rsos.171447).

## 2. Defects in the code, known and not yet repaired

**2 January 2027: repaired, except the last of the list** (the label volume inside the collar). See `docs/repairs-0.3.md`.
The list below is left as written.

Confirmed by reading the code. The two marked (run) were also checked on recorded fits of the sixth part; those runs are
not kept as results.

- **M1r and M13r act on entry** (`growth.py`): row 3 above.
- **With M1r on, the crystal rule M2c loses its effect on permeability** (`growth.py`): M1r replaces the load that
  contained it.
- **Uptake is taken in turn, not together** (`growth.py`) (run). Macrophages take from the LDL of the hour before; smooth
  muscle then takes from what is left and may take all of it. With a step of 0.1 hour instead of 1 hour, intima, cell
  numbers and stenosis stay within 2% in four fits. Late in the run the split of lipid does not: at a step of 1 hour
  the lipid in macrophages is 0.37 to 1.00 of its value at 0.1 hour, the lipid outside cells 0.07 to 1.12, and the smooth
  muscle share of the lipid in cells (T17) up to 1.10 times. At day 28 all but the lipid outside cells are within 2%.
- **The closure of the lumen does not hold** (`growth.py`) (run). At 99% entry and growth stop while losses go on, so the
  lumen opens again. In three fits, after first reaching 99% between days 34 and 42, it was open in 5 to 21% of the hours
  until day 56, and 0.29 to 1.20 monocytes per endothelial cell entered, against 3.1 to 5.6 before. Values read at one
  hour of day 56 (T10, T11) depend on which hour it is.
- **The lag clock of the endothelium has no upper bound** (`endothelium.py`): after a long stimulus it stays above the lag
  for as long again, so a second stimulus would meet no lag.
- **The label volume loses wall tissue inside the collar** (`generate_volume.py`): every radius is scaled alike, so the
  wall's cross-section shrinks by 71% instead of being kept (ledger, E3).

Reported by the audit and not checked again for this page: a step of the fit that can cross the upper bound of one
parameter; lipid of smooth muscle with actin counted with the cells without actin when M12a is on; T17 compares a share of
lipid with a share of cells; the placement of endothelial cells in the 3D volume; three scripts in `analysis/`; two
details of `pulsation_numbers.py`. They go into the repair plan with the others.

## 3. What the ledger concludes for each test

No test is scored differently until its amendment is written, as `docs/roadmap.md` asks ("When a test may change"): dated,
with its reason and source, the old test readable, and results reported against both.

| Test | Conclusion | Ledger |
| --- | --- | --- |
| T1, T2 | Change: return as shares of the space inside the lamina | I4 |
| T3 | Change: test the collar against the collar's own velocities; the cast is a transfer | I5 |
| T4 | Keep as a transfer test; what it shows is restated (row 9 above) | I6 |
| T5, T7, T14 | Keep as transfer tests; stages mapped by the state of the lesion, not by the calendar | G8 |
| T6 | Keep; the band should come from the uncertainty of the data | G9 |
| T8 | Keep as a report | I7 |
| T9 | Withdraw for the collar: the collar's own data give 4.8 times, not 2.1 | G10 |
| T10, T12 | Keep as weak tests of direction | G11 |
| T11 | Change (row 6 above) | G11 |
| T13, T15, T16 | Change: test shares of the intima and of the vessel, not areas | G12, H7, H9 |
| T17, T18, T20 | Transfer tests from other arteries and from the rabbit; not to decide between rules for the collar yet | H7 |
| T19 | Keep as a weak test; to be run as measured, with the collar removed at week 6 | H8 |
| T21, T22, T24 | Keep | H9 |
| T23 | Keep as a weak test | H8 |
| T25 | Withdraw as a scored test: 40,000 ± 53,000 µm² in three mice cannot carry a band | B2 |
| T26 | Withdraw as a test of smooth muscle (row 8 above) | C2 |
| T27 | Withdraw (row 1 above) | E1 |

The conclusions for the rules are in the summary table of the ledger.

## 4. Which results of milestone 0.3 are touched

- **Fifth part.** "Retention beats entry" compared two forms of entry (row 3). It is not a result about retention.
- **Sixth part.** "The vessel closes too early in all 60 fits" does not hold as stated (row 1). T25 no longer counts.
- **Third to sixth part.** The split of lipid between macrophages, smooth muscle and the space outside cells late in a
  run depends on the step, and with it T17, T20 and the lipid stain after day 28.
- **Wherever a fit closes before day 56,** values read on day 56 come from a lumen that opens and closes (T10, T11, T13,
  T15, T16).
- **All parts.** The fits aim at areas on sections, with equal weights (ledger, I8). Areas carry a factor of 1.3 to 2
  against life and differ about twofold between laboratories. The fits are to be redone on shares.
- **All parts.** Every run starts the answer of the endothelium one day late (row 2). The effect on the fits has not
  been measured.
- **Seventh part.** Not built. Its plan is suspended: T26, T27 and the formula of M11p are withdrawn, and predictions
  P-03-45 to P-03-55 stay without outcome until the part is planned again.

What is not listed here has not been shown wrong. It has not been confirmed either: that waits for the fits on the repaired
model. The results pages stay as written.

## 5. What comes next

A repair plan, written and committed before any code: what holds LDL (a bound pool that fills), uptake taken together, a
closure that holds, a check of the step in the tests that run on GitHub, a vessel sized per study and compared through
shares, weights that follow the data, one laboratory's course kept out of the fits as a test, and the amendments of the
tests of section 3. Then the fits again, and the results against the old and the new tests.

**Written on 1 January 2027:** `docs/repair-plan-0.3.md`. The numbers of row 11 are recomputed in
`model/volume/growth_rate_numbers.py`, with dated amendments in `docs/heartbeat-and-growth.md` and
`docs/pulsation-and-concentrations.md`.

## 6. Corrected on 1 January 2027, after Donners 2005 was read in full

| # | Where | It says | What holds |
| --- | --- | --- | --- |
| 14 | `docs/test-plan-0.3.md` and `docs/results-0.3.md`, T2 | Donners' sections were fixed without pressure and embedded in paraffin; the lumen was compared through the protocol `immersion_paraffin` | They were fixed by perfusion in situ and cut frozen, as in von der Thüsen 2001. The old result of T2 used the wrong conversion |
| 15 | `docs/repair-plan-0.3.md`, T2 | At most 75% at day 35 | The ± of the paper is a standard error: 70 ± 6%, so at most 83% |
| 16 | `docs/translation-ledger.md`, I4 | Three laboratories agree on how fast the vessel closes | Three studies from two laboratories: Donners 2005 comes from the group of von der Thüsen 2001 |
| 17 | `model/endothelium/growth.py` | The Donners group runs at 1,127 mg/dl | Its paper reports 813 ± 56 mg/dl. To change with the repairs (repair plan, row 15) |
| 18 | `docs/pulsation-and-concentrations.md`, amendment of 1 January 2027; `model/volume/growth_rate_numbers.py` | The grid is made again 7 times; fewer than ten in a layer at least 30 µm deep | The stretch rule was left out: 8 times, and at least 40 µm. Found by the fork, confirmed by abm-io |

Donners 2005: https://doi.org/10.1111/j.1600-6143.2005.00821.x. Full text read; figures not seen.
