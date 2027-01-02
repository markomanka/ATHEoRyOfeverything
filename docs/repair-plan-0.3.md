# Repair plan of milestone 0.3

Dated 1 January 2027, Marco Manca (drafted with Claude). **Written before any code.** It follows from
`docs/translation-ledger.md` and `docs/corrections-2026-12-30.md`, and it is the amendment of the tests that
`docs/roadmap.md` asks for ("When a test may change"). Names, lines and limits below are provisional until committed.

**Corrected on 1 January 2027, after Donners 2005 was read in full and before any fit.** T2 was written with a limit of
75%, from a ± taken for a standard deviation. The paper gives standard errors, so the limit is 83%. The paper was not on
file; it is now, and T2 is scored. Decision 3 names both studies kept out of the fits.

**Step 2 done on 2 January 2027, before any fit:** `docs/repairs-0.3.md`. It records what was repaired, the choices this
plan had left open for M1b, and one defect this plan left out (wall tissue inside the collar).

**Step 3 done on 2 January 2027:** `docs/results-0.3-repair.md`. Of 96 new fits 16 are calibrated and none passes all five tests. P-03-57 and
P-03-58 held; P-03-56, P-03-59 and P-03-60 failed, the last in part.

## 1. Decisions taken here

Each can be changed before this page is committed. After that, the lines are fixed before any fit is run.

1. **The model is compared with shares, not with areas.** The share of the space inside the lamina that the intima fills,
   and the shares of the intima that each stain covers (ledger, E1, I4, I8).
2. **A value counts only while the vessel is less than three quarters closed**, in the data and in the run. Beyond that,
   turbulence, clotting and collapse decide, and none is in the model (`docs/heartbeat-and-growth.md`, section 11; ledger,
   I1). Later values are reported, not scored.
3. **One laboratory calibrates, another tests.** The fits aim at Ding 2010, days 14 and 28. The two studies of
   the other laboratory, von der Thüsen 2001 and Donners 2005, are kept out of every fit on purpose: they are tests T1
   and T2.
4. **Transfer tests are reported, not scored.** A test taken from another artery, species, device or genotype says what
   holds elsewhere. It does not decide between rules for the collar.
5. **No fit frees more parameters than it has values.** Every fit reports both numbers.
6. **The old behaviour is the code at commit `ecc1d88`.** A defect is not kept as a switch. A rule that is wrong as a
   translation but is a hypothesis in its own right stays as a switch, off by default.

## 2. Repairs to the code

| # | Now | Repaired | Guarded by | Source |
| --- | --- | --- | --- | --- |
| 1 | M1r and M13r multiply the entry of LDL | **M1b, new: LDL binds to sites that fill.** Bound LDL tends to sites × C / (440 mg/dl + C), with C the plasma level. The time to fill is one free parameter, between 3 days and 3.5 weeks (Lewis 2023, https://doi.org/10.1161/ATVBAHA.122.318573: none full after 3 days, the central zone full after 3.5 weeks). Low shear adds sites over two weeks (the curve M1r used). Lesions (M1h) and matrix (M13r) add sites and no longer entry. Entry no longer depends on shear. M1 and M1r as coded stay as switches, off. The 440 mg/dl is our computation, and whether C is LDL or total cholesterol is settled in the register first | Bound LDL never exceeds the sites; with no free site nothing more is bound | Ledger A1, A2, A5, A8, H4 |
| 2 | Two residence times in one pool | Free LDL leaves in hours, bound LDL in weeks | Totals of LDL conserved to 0.1% over a run | Ledger A3 |
| 3 | Macrophages, then smooth muscle, take LDL in turn | Both take in the same instant, in proportion to their rates, from free and bound LDL | Step check (row 12) | Corrections, section 2 |
| 4 | At 99% the lumen closes and opens again | Once closed, closed. Scoring stops earlier, at three quarters (decision 2) | After closure nothing enters, in every later hour | Corrections, section 2 |
| 5 | The endothelium answers after a lag of 24 hours | No lag; time constant 2.1 days; activation 75% at the collar's shear. The curve between normal shear and the collar's stays an assumption and is scanned | MCP-1 46% at day 2 and 72% at day 7, within 2 points | Ledger G1, I3 |
| 6 | The lag clock has no upper bound | The clock goes with the lag | | Corrections, section 2 |
| 7 | Division of macrophages fitted up to 0.18 per day | Bounded by the highest measured rate, 0.09 per day | The bound is in the parameter range of every fit | Ledger G5 |
| 8 | Monocytosis (M9) in every genotype | Only in ApoE−/− mice | A run with another genotype has no M9 | Ledger C1 |
| 9 | Flow follows from a fixed pressure drop (M6) | For the collar, flow upstream is an input: level, as measured to day 28. M6 and M6b stay as sensitivity runs | Shear upstream stays at its input | Ledger I1, I2 |
| 10 | The outer wall does not move | **M14, new, off by default:** the space inside the lamina widens with the lesion, by 1.4 and by 2 times when the vessel is full | With M14 off, results equal those without it | Ledger E2 |
| 11 | Fits aim at areas, each with the same weight | Fits aim at shares (decision 1). A value weighs by the inverse square of its relative error: the standard error where the paper gives one, the reading error where it was read from a bar, and never less than 10% | The weights are printed with every fit | Ledger I8 |
| 12 | Nothing checks the step | One recorded fit is run at steps of 1 hour and 15 minutes on GitHub. Every scored value must agree within 2% | The check itself | Corrections, section 2 |
| 13 | The fastest growth in the numbers scripts is 1,800 µm² per day | 1,700 to 4,100 (done with this plan: `model/volume/growth_rate_numbers.py`) | | Corrections, row 11 |
| 14 | Reported by the audit, not yet checked | Checked first, then repaired: the step of the fit at a bound; lipid of smooth muscle with actin under M12a; what T17 counts; the 3D placement of endothelial cells; three scripts in `analysis/`; `pulsation_numbers.py` | Each gets a check that fails on the old code | Corrections, section 2 |
| 15 | The Donners group runs at von der Thüsen's cholesterol, 1,127 mg/dl | At its own, 813 mg/dl | The table of groups is printed with every run | Donners 2005, Table 1 |

Every value that enters the code is first a row of the register, with its source and status. That includes the values
first read for the ledger.

## 3. Calibration

Ding 2010 (https://doi.org/10.1152/ajpheart.00308.2009), 8 mice per time, upstream of the collar.

| Value | Day 14 | Day 28 | Relative error |
| --- | --- | --- | --- |
| Intima, share of the space inside the lamina | 13% | 51% | 38% and 10% (standard error of the intima: 8 of 21, 6 of 75; floor of 10%) |
| Macrophage stain, share of the intima | 6% | 16% | 33% and 13% (read from bars, ± 2 points) |
| Actin stain, share of the intima | 7% | 14% | 29% and 14% |
| Lipid stain, share of the intima | 6% | 29% | 33% and 10% |

Eight values. The cholesterol of each group is the one its paper reports. The read-out of the lipid stain keeps its
unknown share s, scanned from 0 to 1 and never fitted (ledger, H6).

The stain shares come from Ding alone. Donners 2005 gives another course for macrophages: 36% of the plaque at week 5
and 11% at week 9, with another antibody and at the section of maximal stenosis. The model's macrophage share at day 35
is reported against it, not scored.

## 4. The tests from now on

The old text of every test stays in its plan. Results will be reported against the old tests and against these.

**Scored (the criterion):**

| Test | From now on | Source |
| --- | --- | --- |
| **T1** | The intima fills 6 to 66% of the space inside the lamina at day 21 (36%, ± 2 standard errors of 3 mice). It reaches three quarters after day 28 and by day 42 (51% at day 28 in Ding 2010; 85 ± 5% at day 42, whose lower bound is 79%). T21 is merged into this test | von der Thüsen 2001 (https://doi.org/10.1161/01.CIR.103.8.1164); ledger I4 |
| **T2** | At day 35 the intima fills at most 83% of the space inside the lamina (70 ± 6% at the section of maximal stenosis, + 2 standard errors of 8 mice). One-sided: that section is at least as closed as the ring of the model | Donners 2005 (https://doi.org/10.1111/j.1600-6143.2005.00821.x); ledger I4 |
| **T22** | As written: stained lipid inside the collar at most 0.10 of upstream at day 28 | Ledger H9 |
| **T24** | As written, as shares of the space inside the lamina: without high lipid the intima stays below 1% in normal mice at day 14 and below 3% in LDLr−/− mice on chow at day 42 (2,000 and 5,000 of about 175,000 µm²) | Ledger B1, H9 |
| **T28**, new | In the group whose collar is removed after one day, no lesion 56 days after surgery: intima below 3% of the space inside the lamina. It tests the return of the endothelium | Ding 2010; ledger G1 |

**Reported, not scored:**

| Test | From now on | Why not scored |
| --- | --- | --- |
| T3 | Withdrawn for the collar, where flow upstream is now an input. Kept for a run with the cast | Transfer (ledger I5) |
| T4 | Kept. It asks why the lesion stays near the device although shear is low along the whole vessel | One ring cannot show it; it waits for the 3D model (ledger I6) |
| T5, T7, T14 | Stages mapped by the state of the lesion, not by the calendar | Transfer (ledger G8) |
| T6 | As written; its band is to come from the spread of its data | Transfer from the aortic root, and days 28 to 56 are after closure (ledger G9) |
| T8 | As written | A report from the start (ledger I7) |
| T10, T12 | As written | Weak, and day 56 is after closure (ledger G11) |
| T11 | Entry of monocytes per area of lesion stays level as the lesion ages | Transfer; its band needs the figure of Swirski 2006 (https://doi.org/10.1073/pnas.0604260103) (ledger G11) |
| T13, T15, T16 | As shares at day 56: the intima fills 98% of the vessel; macrophages 34%, actin 16% and lipid 42% of the intima | After closure (decision 2; ledger G12, H7, H9) |
| T17, T18, T20 | As written | Transfer (ledger H7) |
| T19, T23 | As written | Weak, and day 70 is after closure (ledger H8) |

**Withdrawn:** T9 for the collar (ledger G10), T25 (B2), T26 (C2), T27 (E1).

The criterion is smaller than before: five tests, all from the collar itself. That is what the collar's own data
support. The ledger lists what would add to it ("What stays open").

## 5. What is run, in this order

1. The checks of section 2, each shown to fail on the old code where it can.
2. The old fits of the sixth part, once, on the repaired code with the old targets: what the repairs alone change.
3. New fits on the values of section 3: the rule sets of the sixth part that still exist, with M1b in place of M1r.
   No fit with more than eight free parameters.
4. On the best fits: M14 on, the old lag, the curve of the endothelium scanned, s from 0 to 1, M6 and M6b.
5. Results against the old tests and the new, in one table, with the predictions below.

## 6. Predictions

Written before any code. Guesses, to be scored as they stand.

- **P-03-56.** With sites that fill and no shear on entry, no fit reaches three quarters by day 42 unless lesions add
  sites (M1h) or entry rises with time (M1p).
- **P-03-57.** The repairs alone (step 2) change the intima at day 28 by less than 10% in most old fits, and the lipid
  outside cells by more than 30% in most.
- **P-03-58.** Without the lag, the intima at day 14 changes by less than 10%.
- **P-03-59.** With division bounded at 0.09 per day, the macrophage share of day 28 (16%) is reached only in fits where
  macrophages bring in more monocytes (M7s or M7f).
- **P-03-60.** T1 is passed by fewer than half of the new fits; those that fail close too late.

## 7. Before the code

- The rows of the register for the values first read for the ledger: a first set was added on 1 January 2027; the
  rest follow as they enter the code.

## 8. What this plan does not repair

The ledger's open questions stay open: what fills the early intima, how much LDL enters and stays per area of wall, by
how much sections differ from life, how the endothelium answers shear between normal and low, what sets flow once a
lesion is there, and what ties the lesion to the device. The seventh part stays suspended. Where division sits in the
3D volume is decided with the 3D work of 0.4.0, not here.
