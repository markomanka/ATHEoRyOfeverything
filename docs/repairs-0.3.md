# Repairs of milestone 0.3: what was done

Dated 2 January 2027, Marco Manca (drafted with Claude). This is step 2 of `docs/repair-plan-0.3.md`: the code. **No fit was
made and nothing here is a scientific result.** The fits are step 3.

The old behaviour is the code at commit `ecc1d88`. All results pages of milestone 0.3 were made with it.

## 1. What was repaired

Guards: `model/endothelium/test_repair.py`, unless another file is named. They run on GitHub.

| Row of the plan | Repaired | On the old code |
| --- | --- | --- |
| 1 | M1b: LDL binds to sites that fill. Entry no longer depends on shear when M1b is on | Did not exist |
| 2 | Free LDL leaves in 4 hours, bound LDL stays for weeks. What enters = what leaves + what is held, to rounding | One pool |
| 3 | Macrophages, smooth muscle and removal draw on LDL in the same instant | In turn. In the best fit of the sixth part, lipid in macrophages at day 42 was 0.54 of its value at a step of 15 minutes, lipid outside cells 0.35 |
| 4 | Once closed, closed | The same fit: open again in 21% of the hours between day 42 and day 56, and 1.2 monocytes per endothelial cell entered |
| 5 | No lag; time constant 2.1 days; activation 0.75 at the collar's shear. Other curves with the same activation: `M0Params.curve` | Lag of 24 hours |
| 6 | The lag stays as an option, off; its clock stops at the lag (`test_endothelium.py`) | 504 hours on the clock after 21 days |
| 7 | Division of macrophages at most 0.09 per day in every fit | Up to 1 |
| 8 | M9 in ApoE−/− mice only | Entry in LDLr−/− raised 1.8 times in four weeks |
| 9 | Nothing to change: with M6 and M6b off, shear upstream is an input. Now guarded | The same |
| 10 | M14: the space inside the lamina widens with the lesion, outside the collar. Off by default | Did not exist |
| 11 | `residuals_shares`: eight shares of Ding 2010, weighted by their error. A fit with more parameters than values is refused | Areas, equal weights |
| 12 | Every calibrated and scored value at steps of 1 hour and 15 minutes: within 1.0% (old best fit) and 0.6% (M1b) | Row 3 |
| 13 | Done with the plan | |
| 14 | See section 2 | |
| 15 | The Donners group at 813 mg/dl, with its two weeks of diet before surgery | 1,127 mg/dl, no diet before |

**One defect more, found by the guard of row 12.** The lipid of dying macrophages went back to the wall after the cells had
eaten, so every reading held one step's worth of it. It now comes back with the LDL that enters, before anyone eats.

## 2. Row 14: what the audit reported, checked

| Reported | Found | Done |
| --- | --- | --- |
| The step of the fit can cross an upper bound | True: a share of founders of 1.01 was tried | The step goes inwards at the bound |
| Lipid of smooth muscle with actin under M12a counted with the cells without | True | Counted with the cells that hold it |
| T17 compares a share of lipid with a share of cells | True | `foam_cells` counts cells. A cell is a foam cell from 5% of its capacity, an assumption |
| No endothelium over the plaque in 3D, and far too few cells elsewhere | True | A closed sheet on the lumen, about 16,000 cells as in `endothelium.py`, in Python and in C++ (`test_volume.py`, `test_label_volume.cc`) |
| `virtual_section.py`: section thickness in micrometres of the living vessel | True | In micrometres of the slide. In paraffin a cut of 10 µm holds 20 µm of the living vessel |
| `distance_profiles.py`: pooled sections divided by the area of one | True; with one area table per section it stopped with an error | Counts and areas are both summed (`test_volume.py`) |
| `atlas_composition.py`: three donors of fewer than 100 cells count as much as the others | True. Without them T cells are 27.4% instead of 29.0%, macrophages 20.9% instead of 19.9% | The register keeps its values; a second table shows the difference |
| `pulsation_numbers.py`: two definitions of the hindrance factor; one column unused | True | One definition, D / D0 (Ateshian 2011, https://doi.org/10.1115/1.4004810). The table of section A moves by about 1%: 2.7, 3.5, 1.1 and 12.9. A grid four times finer gives 2.7, 3.5, 1.1 and 12.8 |

## 3. Choices made while coding

The plan left these open. Each is an assumption unless a source is given, and each can be changed by one number.

1. **Healthy wall: no sites.** In normal mice the carotid without constriction held nothing at 18 hours, in 5 of 5
   (Steffensen 2015, https://doi.org/10.1161/ATVBAHA.115.305874, Figure 5N). The factor 3.45 of M1 is gone.
2. **Number of sites.** The amount has never been measured. It is set by two statements: the time to fill (free, 3 to
   24.5 days), and that half of the LDL entering a wall with every site free is held (assumption; to be scanned).
3. **A lesion adds 2.5 times the sites that low shear adds** (M1h), so that it holds 3.5 times the wall beside it, as the
   stained area did in Lewis 2023, Figure 6 (https://doi.org/10.1161/ATVBAHA.122.318573). Stained area is not amount.
4. **440 mg/dl is compared with total cholesterol.** It was computed from LDL cholesterol. In ApoE−/− mice most of the
   cholesterol is in other particles, so this is an approximation.
5. **"Lipid accumulates" is a threshold again: above 449 mg/dl, where there are sites.** Smooth muscle entry (M11d), early
   matrix (M13e) and the lesional recruitment and division (M7f, M8f) need it. Before, it followed from removal that
   saturates, which the ledger found without support (B1). The data place it between 262 and 731 mg/dl.
6. **Free LDL stays 4 hours** on average; the rabbit aorta gives 1.3 to 9 (Schwenke and Carew 1989,
   https://doi.org/10.1161/01.atv.9.6.908).

M1 and M1r stay as coded, as hypotheses on entry. M1b refuses to run with M1r or M1s, which it replaces.

## 4. What is already visible, before any fit

Two parameter sets were read by the new tests: the best fit of the sixth part, not refitted (A), and example values for M1b
with M1h and M1p (B). Neither is a result.

### T28 in detail

`python model/endothelium/test_repair.py --t28` prints every number below.

**The observation.** Ding 2010: constrictive collar for one day, then removed; 8 mice examined 56 days after surgery. Upstream of
the collar no morphological abnormality, no MCP-1, no leak of HRP. The limit of 3% of the vessel is ours. The model assumes
that lumen and flow return at once.

**The course**, share of the vessel filled:

| Day | A, collar for one day | A, collar kept | B, collar for one day | B, collar kept |
| --- | --- | --- | --- | --- |
| 1 | 0.011 | 0.011 | 0.008 | 0.008 |
| 14 | 0.016 | 0.083 | 0.013 | 0.034 |
| 28 | 0.104 | 0.388 | 0.068 | 0.185 |
| 42 | 0.382 | 0.964 | 0.368 | 0.596 |
| 56 | 0.452 | closed | 0.745 | closed |

For two weeks nothing would be seen. The lesion appears in week 3 or 4, when nothing is left of its cause.

**What the lesion is made of.** In A, smooth muscle: 98% of the intima at day 56. Macrophages fall from 0.005 at day 7 to 0.0006
per endothelial cell. In B, at day 56: smooth muscle 34%, matrix 46%, macrophages 19%; macrophages rise from 0.05 at
day 7 to 6.3.

**Two loops keep it going, each without low shear.**

| Filled at day 56 | A | M1b | M1b, M1p | M1b, M1h | B: M1b, M1h, M1p |
| --- | --- | --- | --- | --- | --- |
| All rules on | 0.452 | 0.613 | 0.613 | 0.696 | 0.745 |
| Smooth muscle does not divide | 0.011 | 0.009 | 0.009 | 0.154 | 0.184 |
| Nor do macrophages recruit (M7f) | | 0.009 | 0.009 | 0.010 | 0.010 |

1. *Smooth muscle divides by the clock*, at 0.217 per day (Chappell 2016), whatever the state of the wall. This alone fails the
   test in every set tried. In A, 0.013 smooth muscle cells per endothelial cell on day 1 become 16.8. With a thousandth
   of the founders A still reaches 0.059: the number of founders delays the lesion and does not prevent it. A passes
   only with growth of about 0.06 per day or less; B with no growth rate, because of the second loop.
2. *With M1h, macrophages and the sites they bring keep each other.* A lesion adds sites, sites open the gate of "lipid
   accumulates" (section 3, choice 5), and the gate lets macrophages recruit more. Any trace of a lesion is enough, because
   the gate asks whether there are sites and not how many. This is a consequence of that choice, not of a source.

**How much collar is needed.** In A between 12 and 24 hours: smooth muscle enters only once lipid accumulates. In B one hour
is enough for 0.34. How fast the endothelium returns hardly matters (time constant from 1 hour to 4 days: A unchanged, B 0.68 to 0.77).

**Why it was not seen before.** With the old lag of 24 hours nothing enters on the first day, and all 60 recorded fits of the
sixth part pass. Without it 12 of 60 pass: all 12 with M1s, where lipid starts to accumulate only after several days, and none
of the other 48. The pass of M1s is a matter of
timing: with the collar on for 5 days all 12 still pass, with 7 days none does.

**Corrected on 2 January 2027, after the fits** (`docs/results-0.3-repair.md`, section 5). The paragraph below is wrong on one point. T28 does not
tell a growth that stops with its cause from one that does not: if the gate opens later than day 1, T28 passes and smooth muscle still grows by the clock.

**What it means for step 3.** With a collar that stays, a growth rate that stops when its cause goes away gives the same
lesion as one that does not. No calibrated value and no other scored test can tell them apart; T28 can. The rule is
not changed here: it would be fitted to a test just seen. Expected for the new fits: most fail T28, through loop 1. What makes
smooth muscle grow is the question of the seventh part, to be planned again after step 3 with its predictions first.

- **T24 leaves little room.** The healthy intima of the model (1 µm) is already 0.8% of the vessel; the limit for a normal
  mouse is 1%.

## 5. Recorded fits

The fits of parts one to six are read by the repaired code and no longer give their recorded misfit. The test files say how
many, and the build no longer fails for it. They still print the old tests. Those numbers are not results either: step 3
refits the sixth part once on the repaired code.

## 6. Not repaired

- **The label volume loses wall tissue inside the collar** (`docs/corrections-2026-12-30.md`, section 2). The repair plan
  left it out by mistake. Step 3 does not need it: with lumens of 162 and 247 µm inside the collar instead of 268, the intima
  upstream and T22 do not change by a digit. **Proposed for 0.4.0**, after an outside review of 2 January 2027: keep the area
  of intima and media, and let a fraction of the adventitia remain, because the artery is dissected free before the collar
  goes on (von der Thüsen 2001, Methods, https://doi.org/10.1161/01.CIR.103.8.1164). Tried on a copy:

  | Adventitia kept | Lumen inside | Shear inside, over the healthy vessel | Checks |
  | --- | --- | --- | --- |
  | 0 | 247 µm | 3.1 | one fails: `test_label_volume.cc` expects adventitia inside the collar |
  | 0.10 | 240 µm | 3.4 | all pass |
  | 0.25 | 229 µm | 3.9 | two limits would have to move |
  | 1 | 162 µm | 11 | three fail |

  Ding 2010 computed shear inside with the bore of the collar, 0.30 mm, as the lumen: 2.7 to 3.6 times. Its velocities give a
  lumen of 0.24 mm by continuity, and with that lumen 3.4 to 4.5 times. Both numbers of day 2 (0.24 mm, 3.4) are met at a
  fraction of 0.10. Against it: on Ding's sections the media inside the collar is 12,000 µm² at day 14 (36,000 and 43,000 at
  days 28 and 56), less than the 21,000 of our healthy wall. So that the media keeps its area is an assumption, to be
  bracketed with the fraction (0, 0.10, 0.25).
- **The BioDynaMo model** was changed in one place only, the placement of endothelium. It was not compiled here; the build on
  GitHub does that.
