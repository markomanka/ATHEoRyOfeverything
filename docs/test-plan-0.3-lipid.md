# Milestone 0.3, fourth part: what the lipid stain shows, and what slows the lesion. Decided before building

> **Note of 30 December 2026.** T20 is a transfer from the rabbit, the read-out of the stain is a declared unknown, and
> 0.023 per day is our computation (`docs/translation-ledger.md`, H3, H6 and H7). No test is scored differently until
> its amendment is written. The text below is left as written.
>
> **Amended on 1 January 2027.** How each test of this page is scored from now on, and which are withdrawn:
> `docs/repair-plan-0.3.md`, section 4. Results will be reported against the old tests and the new.

Dated 26 December 2026, Marco Manca (drafted with Claude). Written and
committed before any code for these rules exists and before any of the
comparisons below has been run. Changes follow `docs/roadmap.md`, "When a
test may change".

## Why

The third part (`docs/results-0.3-wall.md`) found one obstacle left: stained
lipid is 2.5 to 3.4 times too high at day 14 and too low at day 28. The model
counted all lipid as stained. Oil Red O does not show all of it. This part
corrects the read-out, holds macrophage division to what was measured, and
tests a brake on matrix.

## What the data say

**Guyton 1992** (https://pubmed.ncbi.nlm.nih.gov/1415485/, no DOI listed; full
text and figures, supplied by Marco). Rabbits, 0.5% cholesterol, aortic arch,
electron microscopy that keeps both kinds of lipid.

- After 1 to 4 weeks the lipid outside cells is mostly membranous (phospholipid
  and free cholesterol, which Oil Red O does not stain), with less neutral lipid
  (which it does). The authors confirm this against Kruth and Simionescu.
- It is "difficult to visualize by light microscopy", yet widespread by electron
  microscopy. This is direct support for a read-out that misses most of it.
- How much is neutral is not measured. In the one large deposit of their Fig. 10
  (week 4) droplets cover about 10 to 20%, counted here on a grid by eye. The
  authors call it a less common pattern, with large deposits of neutral lipid.
- **At 4 weeks foam cells hold the bulk of the lipid.** Early on, cells and
  matrix are about even: at 2 weeks, of 72 random fields, 13 show lipid outside
  cells, 15 in smooth muscle cells and 4 in cells that may be macrophages. The
  authors warn that these counts are not amounts.
- **The smooth muscle cells that hold lipid at 2 weeks still have their
  myofilaments.** In M12 only cells that have lost actin take up lipid.
- The deposits do not come from dying cells: no transitional forms were seen.

**The kind of lipid does not visibly change between weeks 1 and 4.** The third
part proposed a stained share that rises as particles fuse. Guyton gives no
support for a rise within 4 weeks, so a constant share is the main case here
and a rising one a variant.

**Space in the vessel, Ding 2010** (https://doi.org/10.1152/ajpheart.00308.2009).
Vessel area less media is 166, 146 and 175 ×10³ µm² at days 14, 28 and 56. Two
consequences:

- the space barely changes, so outward remodelling is not what is missing in
  this model. Elsewhere it matters: in the brachiocephalic artery the space
  inside the lamina grows by about half in 12 weeks of diet, and only if smooth
  muscle survives (Clarke 2008, Fig. 5F, read from the plot);
- the intima, 171 at day 56, fills 98% of it. **Closing by day 56 is what
  happened**, and the third part was wrong to read it as a failure. Closing too
  early is the failure: at week 6 the lumen is 85 ± 5% occluded (von der Thüsen
  2001, https://doi.org/10.1161/01.CIR.103.8.1164), while 67 of the 108 fits of
  the third part have passed 95%.

**Matrix breakdown exists and is slow** (Quillard 2011,
https://doi.org/10.1161/ATVBAHA.111.231563, full text and figures, supplied by
Marco). An inhibitor of the collagenase MMP-13, given to ApoE−/− mice for 10
weeks, raises collagen from 8.1 to 13.9% of the intima in growing lesions and
from 22.2 to 30.7% in established ones. Plaque size, macrophages and smooth
muscle do not change significantly. MMP-13 activity lies where the macrophages
are. If collagen is laid down at a constant rate, the growing lesions imply a
loss of:

| Share of MMP-13 blocked | Loss per day |
| --- | --- |
| 100% | 0.017 |
| 80% (measured in vitro) | 0.023 |
| 50% | 0.051 |
| 36% (fall of the imaging signal in the aortic arch) | no solution |

The last line cannot be the true block under this rule; the signal probably
holds background as well. **0.023 is used**, at the macrophage share of those
plaques, 29% (their Fig. 5B). The established lesions imply less, about 0.005 if
the block is complete, and hold fewer macrophages (16%). That fits a loss that
follows macrophages, in direction if not in size. Mice without MMP-13 agree at
10 weeks (Deguchi 2005,
https://doi.org/10.1161/CIRCULATIONAHA.105.562041, abstract).

**Death of smooth muscle is not a brake here** (Clarke 2008,
https://doi.org/10.1161/CIRCRESAHA.108.175976, full text and figures, supplied by
Marco). Inducing it at a low level in ApoE−/− mice makes plaques 1.7 to 2.2 times
*larger*, in two arteries and at two stages. In the growing brachiocephalic
lesion:

| | Control | Smooth muscle death |
| --- | --- | --- |
| Plaque (×10³ µm²) | 39 | 85 |
| Actin | 18.7% | 3.8% |
| Macrophages | 29.6% | 12.9% |
| Necrotic core | 10.4% | 27.7% |
| Cells per mm² | 4,576 | 2,249 |

The macrophage area is the same (about 11 ×10³ µm² in both); the core accounts
for some 40% of the extra area. A rule that only removed cells would shrink the
plaque. Death is left out here and belongs with the cell fates of milestone 0.5,
where dead cells leave something behind. Three limits: the toxin also kills
smooth muscle of the media; the death induced there is about ten times that of
controls; and in other animal models such death reduces the new intima (the
authors, citing earlier work).

**The model does not start empty.** The third part said so, wrongly. It starts
with the lipid of a healthy wall in equilibrium at the plasma level of the
study, 3% of what it holds at day 14 in the best run.

## The rules

Names provisional until confirmed (`docs/naming.md`).

| Rule | Content | Free parameters | Basis |
| --- | --- | --- | --- |
| **Read-out of the lipid stain** | Lipid in cells, plus a share *s* of the lipid outside them. Main case s = 0.15. Also 0, 0.30 and 1 (the old read-out), and rising from 0.15 at day 14 to 1 at day 56 | None: s is never fitted | Guyton 1992; range because the share in mice is unknown |
| **M8, rate as input** | Macrophages divide at 0.04 or 0.09 per day, averaged over the lesion, with no depth limit of its own | None | Robbins 2013, https://doi.org/10.1038/nm.3258 |
| **M13d** Matrix breakdown | Matrix is lost at 0.023 per day × (macrophage share of the intima / 0.29) | None; 0 and 0.05 as variants | Quillard 2011. Proportionality to macrophages is an assumption; all matrix is treated as collagen |
| **M12a** Early uptake | Smooth muscle cells that still have actin take up lipid too, at the same rate per cell | None; off by default | Guyton 1992 |

M7, M10 (recruitment only), M11, M12, M13, M13r and F1 stay as they were.

## Runs

Macrophage source (M7; M7+M8 at 0.04; M7+M8 at 0.09) × trigger (M11a; M11c) ×
M13r off or on × smooth muscle uptake 1 or 3 × growth 0.22 or 0.14 per day: 48
fits, with M13d on and s = 0.15.

Left out, with the reason: M8 alone, since at measured rates it has no source of
first macrophages other than M0; trigger b, which asked for over 1,000 founders
per mm against 2.7 measured; growth 0.32, never the best.

Then, on the best fit only, each refitted: the other four read-outs; M12a on;
M13d at 0 and 0.05; M6 on; starting lipid times 3; each rule removed in turn.

**All earlier parts again.** The recorded fits of the first, second and third
parts are read with s = 0, 0.15 and 0.30 beside the old read-out, without
refitting. Verdicts are listed side by side; the old ones stay on record.

## Calibration

The eleven values of the third part, unchanged; the lipid areas are compared
with the new read-out. Eight free parameters or fewer: monocyte entry, lipid
volume, c₇, K_rec, founders, their limit, rate of change, matrix per cell (ten
at most before). A run that qualifies is profiled as planned then.

## Tests

T5 to T7 and T9 to T19 as before; T16 uses the new read-out and is reported with
the old one too. New:

| Test | Data | Read-out | Pass |
| --- | --- | --- | --- |
| **T20** | Foam cells hold the bulk of the lipid after 4 weeks of diet (Guyton 1992, rabbit) | Share of all lipid that is inside cells, Ding, day 28 (6 weeks of diet) | Above 0.50 |
| **T21** | Lumen 85 ± 5% occluded at week 6 (von der Thüsen 2001) | Occlusion at day 42 | At most 0.95 |

Both use data already seen, and the fits of the third part are known against
both: 43 of 108 pass T20; 41 of 108 pass T21. T20 crosses species, hence the loose
threshold.

Reported, not scored:

- share of the intima taken by lipid outside cells. Above 0.20 at day 14 is
  flagged as hard to believe (about 0.13 in the field of Tamminen 1999,
  https://doi.org/10.1161/01.atv.19.4.847, prelesional intima);
- smooth muscle share of the lipid-laden cells at day 7, beside 15 of 19 fields
  in Guyton at 2 weeks. The clocks of the two models cannot be matched;
- intima at day 42 with M13d off over on. In Quillard 2011 blocking breakdown
  changed plaque size by about +15 and −10%, neither significant;
- intima inside the collar; the B2 to B4 table; T1 to T4 and T8.

**A run explains the acceleration** if its calibration values are within a
factor of 1.5 and it passes T5 to T7 and T9 to T21, at s = 0.15. If it does so
at only some values of s, the result is reported as depending on an unmeasured
number, with the measurement that would settle it: neutral lipid by electron
microscopy in the collared carotid at day 14.

## Predictions

- **P-03-22.** With s = 0.15 the misfit falls from 2.0 to below 1, and lipid at
  day 14 stays above a factor of 1.5. The exploratory run needed s below 0.07.
- **P-03-23.** The fit improves steadily as s falls, and s = 0 is best. This would
  be a warning, not support: a read-out that hides lipid lets the model put
  anything there.
- **P-03-24.** With division at measured rates, all runs pass T7 and fail T5:
  recruitment has to supply what division no longer does, so the late shift to
  division is lost.
- **P-03-25.** M13d is too weak to matter. T21 changes in at most one run in ten.
- **P-03-26.** T20 passes at s = 0.15 with uptake ratio 3, and fails at s = 1.
- **P-03-27.** Three times the starting lipid changes no verdict.
- **P-03-28.** M12a makes T17 easier and T18 harder, and does not change the
  misfit by more than 10%.

## Amendment, 26 December 2026, while writing the code and before any fit

**T10 and T12 cannot test these runs.** The plan makes the division rate an
input, the same on every day. T10 asks that division per macrophage falls with
time, so every run fails it; T12 asks that it stays at or below 0.10 per day, so
every run passes it. Both follow from the rule, whatever the fit. This is a
mistake in the plan: as written, no run could ever explain the acceleration.

Both stay in the tables, and verdicts are given with and without them. The
question behind T10 stays open, since a rate that falls as lesions age is not in
these runs. No other test changes.

## What would change our mind

If lipid at day 14 stays too high at s = 0.15, the read-out is not the whole
answer, and the entry rule itself (M1: LDL enters at a constant excess once shear
has fallen) is next. If no run passes T5 with division at measured rates, either
those rates are too low for this lesion or recruitment must fall with time for a
reason not in the model.

## Reading

Full text and figures: Guyton 1992, Tamminen 1999, Ding 2010, Quillard 2011,
Clarke 2008. Abstract only: Deguchi 2005, found through PubMed.
