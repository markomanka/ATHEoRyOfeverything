# Milestone 0.3, third part: smooth muscle and matrix. Decided before building

> **Note of 30 December 2026.** T15 and T16 are to be tested as shares, T17 and T18 are transfers from other arteries,
> and triggers a and c of M11 are refuted upstream of the collar (`docs/corrections-2026-12-30.md`, section 3;
> `docs/translation-ledger.md`, D1, H1, H7 and H9). The text below is left as written.
>
> **Amended on 1 January 2027.** How each test of this page is scored from now on, and which are withdrawn:
> `docs/repair-plan-0.3.md`, section 4. Results will be reported against the old tests and the new.

Dated 26 December 2026, Marco Manca (drafted with Claude). Written and
committed before any code for these rules exists and before any of the
comparisons below has been run. Changes follow `docs/roadmap.md`, "When a
test may change".

## Why

The second part (`docs/results-0.3-brake.md`) found that the calibration asked
macrophages and lipid to fill the whole intima. It proposed to carry the rest
as a measured share. Marco's decision of 26 December 2026 is to model it:
smooth muscle cells, which also take up lipid, and matrix.

## What the data say

**Ding 2010 checked again** (https://doi.org/10.1152/ajpheart.00308.2009, full
text and figures). The axes of Fig. 4 read "Intimal lipids (%)", "Intimal
macrophages (%)" and "Intimal alpha-SM actin (%)", and the methods divide the
stained area by the intimal area. The reading used in the second part holds.

| Day | Intima (×10³ µm²) | Macrophage or lipid stain | Actin stain | Neither |
| --- | --- | --- | --- | --- |
| 14 | 21 | 6 to 12% | 7% | 81 to 87% |
| 28 | 75 | 29 to 45% | 14% | 41 to 57% |
| 56 | 171 | 42 to 76% | 16% | 8 to 42% |

(Shares read from bars, ±2 points; ranges because the overlap of the macrophage
and lipid stains is unknown; actin is assumed not to overlap.) Three cautions:

- The photographs in Fig. 2C, day 14 above all, look more heavily stained than
  the bars. Colour gating may count too little. Runs include a variant for this.
- The mice had been on the diet for 2 weeks at surgery. The code and
  `docs/results-0.3.md` have it start at surgery; the register had it right.
  This affects M9 only, and is corrected with the next code.
- By electron microscopy the first lesion (day 7) holds mostly synthetic smooth
  muscle cells, before macrophages are numerous.

**Smooth muscle cells hold much of the lipid.** In ApoE−/− mice on Western diet
for 6 weeks, 63 to 73% of the foam cells of the aortic arch come from smooth
muscle, by lineage tracing and by absence of leukocyte markers; about 68% at 12
weeks. They carry a similar share of the cholesterol and express less ABCA1
(Wang 2019, https://doi.org/10.1161/ATVBAHA.119.312434). In human coronaries,
50% (Allahverdian 2014, https://doi.org/10.1161/CIRCULATIONAHA.113.005015,
abstract).

**Actin misses most of them.** At 18 weeks of diet 82% of smooth
muscle-derived cells in brachiocephalic lesions lack actin, and 36% of the
cells positive for LGALS3, a macrophage marker, come from smooth muscle
(Shankman 2015, https://doi.org/10.1038/nm.3866). In plaque cores about 10% of
smooth muscle-derived cells have actin, 82% in the cap (Chappell 2016,
https://doi.org/10.1161/CIRCRESAHA.116.309799). So Ding's actin share is a
lower bound, and part of the macrophage stain may be smooth muscle. Neither
paper used MOMA-2, the stain of Ding, so the size of that part is unknown.

**Few cells divide a lot.** 28 days after carotid ligation, the new intima
grows from about 2.7 clones per mm of artery, median 435 cells each, range 48
to over 7,000 (Chappell 2016). If a clone starts from one cell on the day of
surgery and none die, that is growth of 0.22 per day (0.14 to 0.32). Mouse
plaques also arise from few medial cells (Jacobsen 2017,
https://doi.org/10.1172/jci.insight.95890, abstract). This fills the gap noted
under B9, for a different injury.

**Collagen** is 23% (Zhang 2018, https://doi.org/10.1371/journal.pone.0202797)
and 31% (Zhou 2015, https://doi.org/10.1371/journal.pone.0121823) of the intima
upstream of the same type of collar, by Masson stain, in untreated ApoE−/− mice
10 weeks after placement (collar removed at week 6). No earlier time point was
found. It fits inside the 8 to 42% left at day 56.

**Shear alone cannot start it.** Inside the collar, where shear is high, Ding
finds an intima of 0, 5 and 14 ×10³ µm² at days 14, 28 and 56, up to 67% actin,
almost without macrophages or lipid. Baetta 2007
(https://doi.org/10.1016/j.atherosclerosis.2007.03.035) finds it in wild-type
mice too. Smooth muscle grows on both sides of the shear divide; something
common to both must trigger it, or two triggers exist.

## The rules

Names provisional until confirmed (`docs/naming.md`).

| Rule | Content | Free parameters | Basis |
| --- | --- | --- | --- |
| **M11** Smooth muscle entry and expansion | A few medial cells per mm start dividing in the intima; growth 0.22 per day (also 0.14 and 0.32), slowing as their number nears a limit. Trigger as a sub-switch: **a** low shear (M0 activation); **b** macrophages; **c** the collar itself, wherever it changes the wall, from day 2 | Starting cells per mm; limit | Chappell 2016; Jacobsen 2017; Ding 2010 |
| **M12** Change of state and lipid uptake | Actin-positive cells lose actin at a constant rate. Changed cells take up LDL by the same saturable law as macrophages, at 1 or 3 times the rate per cell, and give none back | Rate of change | Wang 2019; Shankman 2015 |
| **M13** Matrix | Smooth muscle cells lay down matrix at a constant rate per cell. It takes volume, water included. No breakdown yet | Rate per cell | Zhang 2018; Zhou 2015 |
| **M13r** Matrix holds lipid | The capacity of the wall to retain LDL rises in proportion to matrix, doubling at 25% of the intima | None | Assumption: proteoglycans bind LDL. Off by default |
| **M10, split** | Recruitment (M7) and division (M8) get separate depth limits, K_rec and K_div | One more | Second part: a shared limit cannot move macrophages from blood to division |

Volume per smooth muscle cell: 2,000 µm³, an assumption without a source;
1,000 and 4,000 are also run on the best fit. The cap, where changed cells
regain actin (Martos-Rodríguez 2021, https://doi.org/10.1161/ATVBAHA.120.315627,
abstract), needs depth within the plaque and stays in milestone 0.6.

## Matrix here and in BioDynaMo

The matrix is kept as **a field, not as agents**: an amount per volume of wall,
on the grid that carries LDL. This is the design already decided for abm-io,
which the BioDynaMo port will use (`docs/STRUCTURES.md` and `RATIONALE.md`,
decisions 16 and 18, in https://github.com/markomanka/abm-io):

- matrix is environment that cells read and rewrite, never a set of agents;
- a field on a grid (form F) is enough for amount, volume, diffusion and
  retention, which is all that M13 and M13r use;
- a network of fibres (form N3) is needed when it matters whether fibres still
  hold together. abm-io measured that a field cannot tell. That is the question
  of cap rupture, so N3 enters with the cap, beside the field.

abm-io stores both forms (networks since 0.5.0). It does not compute deposition
or mechanics; those rules belong to the simulation.

## What the model reports, stain by stain

- **Lipid stain:** lipid outside cells, in macrophages and in smooth muscle.
- **Macrophage stain:** macrophages; variant with 30% of changed smooth muscle
  cells added (the share with LGALS3 in Shankman 2015).
- **Actin stain:** smooth muscle cells that still have actin.
- **Intima:** all cells, lipid and matrix.
- **Variant for colour gating:** Ding's macrophage and lipid areas times 1.5.

## Runs

Macrophage source (M7; M8; M7+M8) × trigger (M11a, b, c) × M13r off or on ×
smooth muscle uptake 1 or 3: 36 fits, with M10 split and F1 at 0.045 per day.
Then, on the best fit only: M6 on; each variant; and each new rule removed, to
see what it contributes.

## Calibration

Eleven values, on log residuals:

- Ding 2010, days 14 and 28: intima, macrophage, lipid and actin areas (8);
- von der Thüsen 2001 (https://doi.org/10.1161/01.CIR.103.8.1164): intima at
  weeks 1, 3 and 6 (3).

At most ten free parameters: monocyte entry, lipid volume, c₇, g₈, K_rec,
K_div, starting cells, their limit, rate of change, matrix per cell. **This is
barely constrained.** Macrophage uptake stays at 0.1 per hour. Every parameter
of a run that qualifies is profiled, and one that is not identified is reported
as such.

## Tests

T6, T7, T9 to T13 and T5 as in the second part, unchanged. New:

| Test | Data | Read-out | Pass |
| --- | --- | --- | --- |
| **T14** | Blood share of new macrophages falls from 70% to 13% (Robbins 2013, https://doi.org/10.1038/nm.3258) | Share on days 0–28 over share on days 28–56 | At least 2 |
| **T15** | Intima at day 56: 171 ×10³ µm² (Ding 2010) | The same | Within a factor of 1.5 |
| **T16** | Lipid and actin stains at day 56: 72 and 27 ×10³ µm² (Ding 2010) | The same | Both within a factor of 1.5 |
| **T17** | 63 to 73% of foam cells from smooth muscle at 6 weeks of diet (Wang 2019) | Smooth muscle share of lipid-laden cells at day 28 (6 weeks of diet) | Above 0.50 |
| **T18** | Most smooth muscle-derived cells lack actin: 82% at 18 weeks (Shankman 2015) | The same share at day 56 | Above 0.50 |
| **T19** | Collagen 23 to 31% at week 10 (Zhang 2018; Zhou 2015) | Matrix share of the intima at day 70, collar kept on | 0.23 to 0.42 |

T15 and T16 use values already seen. T17 and T18 come from other arteries,
without a collar, hence the loose thresholds. The upper bound of T19 is what
Ding leaves unstained at day 56, since matrix is more than collagen.

Reported, not scored: smooth muscle intima inside the collar (Ding 2010); the
B2 to B4 table; T1 to T4 and T8.

**A run explains the acceleration** if its calibration values are within a
factor of 1.5 and it passes T5 to T7 and T9 to T19. Runs that qualify together
are reported as not separated, with the experiment that would separate them.

## Predictions

- **P-03-14.** The early lipid excess goes: lipid stain at day 14 within a
  factor of 2 of Ding.
- **P-03-15.** The macrophages still need a fast start. Their stained area must
  grow by about 0.16 per day between days 14 and 28 and 0.06 after. Division at
  the measured 0.04 to 0.09 covers the second and not the first, so M8 alone
  fails and M7 is needed early.
- **P-03-16.** Measured clones are too few. 2.7 per mm at the median size give
  about 1.2 cells per µm of artery at day 28, or 2,400 µm² at 2,000 µm³ each,
  against 10,500 stained for actin. The fit will ask for several times more
  starting cells than Chappell found.
- **P-03-17.** Only trigger c gives an intima inside the collar. Trigger b comes
  too late for the smooth muscle cells seen at day 7.
- **P-03-18.** T17 passes with equal uptake per cell, because changed smooth
  muscle cells outnumber macrophages by day 28.
- **P-03-19.** M13r makes growth steeper early, and is not enough alone to pass
  T14.
- **P-03-20.** T14 is met only by M7+M8 with separate limits.
- **P-03-21.** T9 and T13 stay hard to pass together: macrophage area grows
  4.8-fold in the collar, T9 allows at most 3.15 for their number.

## Amendment, 26 December 2026, after the first fits

A smooth muscle cell volume of 1,300 µm³ is added to the variants of the best
run. Reason: an estimate now exists, 1,000 to 2,200 µm³, from cell density
(Chappell 2016) and the share of smooth muscle in the media (Kristek 2004,
https://doi.org/10.1590/s0100-879x2004000400018); the derivation is in
`docs/results-0.3-wall.md`. The planned values stay. No test changes.

## What would change our mind

If no run qualifies with macrophages, smooth muscle and matrix all present, the
missing piece is not in the list of tissues, and the next suspect is the
one-dimensional vessel: the position of cells within the plaque, which the
BioDynaMo model has and this one does not.

## Reading

Full text and figures: Ding 2010. Full text, figures not seen: Wang 2019,
Shankman 2015, Chappell 2016. Passages: Zhang 2018, Zhou 2015. Abstract only:
Allahverdian 2014, Jacobsen 2017, Martos-Rodríguez 2021. Found through PubMed.
