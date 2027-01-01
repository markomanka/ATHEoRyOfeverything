# Milestone 0.3, fifth part: what holds lipid, and what fills the early intima. Decided before building

> **Note of 30 December 2026.** As written here, M1r raises the entry of LDL and leaves removal untouched: it is not
> retention (`docs/corrections-2026-12-30.md`, row 3; `docs/translation-ledger.md`, A2). M13e stands in for a filler of
> the early intima that is not identified (`docs/translation-ledger.md`, H3). The text below is left as written.
>
> **Amended on 1 January 2027.** How each test of this page is scored from now on, and which are withdrawn:
> `docs/repair-plan-0.3.md`, section 4. Results will be reported against the old tests and the new.

Dated 26 December 2026, Marco Manca (drafted with Claude). Written and
committed before any code for these rules exists. Changes follow
`docs/roadmap.md`, "When a test may change".

## Why

The fourth part (`docs/results-0.3-lipid.md`) met the calibration for the first
time, at a price: lipid that no stain shows fills 35 to 53% of the intima at day
14. This part asks what fills it instead. Twelve papers supplied by Marco were
read for it. None gives the water content of a plaque; several give something
more useful.

## Water is not a separate unknown

Water is most of the volume of cells and of hydrated proteoglycan and
hyaluronan. The areas measured on sections already hold whatever water is left
after processing, so the model needs the **volume of matrix with its water**, not
the water itself. Matrix here always means that. Three cautions:

- drying and fixation shrink proteoglycan and hyaluronan by an amount we do not
  know; shares are safer than areas;
- infrared maps of mouse plaques are made on air-dried sections, "without water"
  (Palombo 2009, https://doi.org/10.1039/b821425e), so they cannot supply it;
- oedema has been imaged by magnetic resonance, in pigs, 1 to 7 hours after
  balloon injury, as signal and not as water (Bloch 2014,
  https://doi.org/10.1186/1532-429X-16-22). It says nothing about week 2.

## What the data say

**Low shear raises retention of LDL, not its entry** (Steffensen 2015,
https://doi.org/10.1161/ATVBAHA.115.305874, full text and figures; supplement not
seen). Normal mice, the constrictive collar of our model, labelled LDL.

- One hour after infusion, the wall upstream holds the same LDL with a
  constrictive as with a loose collar. After 18 hours, when the blood is clear,
  it is held only with the constrictive one.
- Retention builds up: with 5 hours of disturbed flow before the infusion it is
  about a third of that at 2 weeks (medians 0.30 and 0.81).
- Genes for proteoglycan core proteins (versican, lumican, aggrecan) and for
  chondroitin sulfate rise in the smooth muscle of the *media*, and contractile
  genes fall.
- **After 2 weeks there is no intimal thickening.**

M1 has it the other way round: a raised permeability, complete within days, on
both sides of the collar. The one-hour groups are small (5 and 4) and close to
the background, and permeability to a much smaller protein did rise in Ding 2010.
So M1 stays as a switch and is tested against retention.

**Matrix takes a growing share of the collar lesion** (Maiwald 2014,
https://doi.org/10.1371/journal.pone.0098289, Fig. 6). The same collar and diet;
area positive for keratocan, one proteoglycan: 12, 22, 19, 29 and 32% of the
intima at weeks 2, 4, 6, 8 and 10 (n = 3 to 4 per time; at week 2, 12 ± 7).

**Cells in a new intima take 2,000 to 4,200 µm³ each, matrix included.** Derived
from nuclei per area: 5,500 per mm² (Kiene 2016,
https://doi.org/10.1161/ATVBAHA.115.306607), 3,600 (Ma 2014,
https://doi.org/10.1016/j.jvs.2013.03.047), 4,576 (Clarke 2008); sections of 5 µm
and nuclei 6 to 10 µm deep are assumed. These are lesions of 4 weeks or more.

**Two more sources agree that matrix comes late and grows.** Collagen is 12% of
collar plaques at 5 weeks and 27% at 9 (Bot 2003, as cited by Baetta 2007,
https://doi.org/10.1016/j.atherosclerosis.2007.03.035; original not read). In
normal mice, 7 days of partial ligation move nearly all the smooth muscle of the
carotid into a new state, with more matrix assembly, lipid storage and aggrecan
(Li 2021, https://doi.org/10.1038/s41420-021-00567-0, Fig. 3).

**In the collar model the lesion starts from lipid, not from smooth muscle.** Von
der Thüsen 2001 finds foam cells of monocytic origin and extracellular lipid
first, actin only in the media in early lesions and in the cap at 6 weeks, and no
lesion in LDLr−/− mice on chow. The authors draw the same conclusion. Ding 2010
differs on actin: about 7% of the intima at day 14. The calibration keeps Ding,
the only one with areas.

**But cells alone can fill an early intima, without high cholesterol.** Seven days
after partial ligation in normal mice, a layer of tightly packed nuclei without
actin, some 25 µm thick, lines the lumen (Li 2021, Fig. 3F; two images, read here
by eye; the authors do not comment on it). The same arteries hold many
macrophages, some dividing, and granulocytes. Partial ligation lowers shear more
than the collar (to about 0.27 of baseline against 0.38), and reverses it. In the
collar no such layer is reported at 2 weeks. So the early filler has **three
candidates**: unseen lipid, matrix, and cells that no stain of Ding shows. If those
cells were leukocytes in the mix found in established mouse aortas, macrophages
would be about half of them (about 55% by protein markers, 29 to 50% by sequencing
in LDLr−/−, less in ApoE−/−; review, Cetin 2025,
https://doi.org/10.3390/cells14110770), and Ding would stain them. With macrophages
at 6% of the intima, the others could then hardly fill it. A mix peculiar to the
first weeks, or smooth muscle without actin, is not excluded. In whole aortas some
small plaques are full of CD45, large ones only at the edge (Jurtz 2020,
https://doi.org/10.1038/s41598-020-78632-4).

**Where the founders may come from.** Of healthy medial cells, 0.5 to 1% carry Sca1,
a mark of smooth muscle that is changing state; 8 days after ligation it is 10 to
45% (Dobnikar 2018, https://doi.org/10.1038/s41467-018-06891-x). In a mouse carotid
that is roughly 40 to 280 cells per mm, the range the fits ask for (85 to 357),
while Chappell counts 2.7 clones per mm. Many may be ready and few grow. This is a
coincidence to follow up, not support: no rule uses it.

**Hyaluronan acts in two directions**, so it is not made a rule. Without its
synthase 3, the intima after ligation is 40% smaller at the same cell density
(Kiene 2016). Blocking all synthesis in ApoE−/− mice makes plaques larger, through
the lining of the endothelium (Nagy 2010, https://doi.org/10.1161/CIRCULATIONAHA.110.972653).

**A second growth curve.** Partial ligation, ApoE−/−, high-fat diet: lesion about
0.007, 0.07 and 0.20 mm² at weeks 1, 2 and 3 (Nam 2009,
https://doi.org/10.1152/ajpheart.00510.2009, Fig. 5B, read from bars). It
accelerates too, in another model of low shear.

## What the recorded fits do against these data

Checked on the 48 fits of the fourth part, without refitting, before writing this
plan. The tests below were therefore chosen knowing these results.

- **All 48 grow an intima in a normal mouse**: 5,200 to 9,200 µm² at day 14 and
  over 40,000 at day 28, upstream of the collar, at 100 mg/dl of cholesterol. The
  observed value is none. Smooth muscle enters in the model because shear is low,
  whatever the lipid. **This refutes triggers M11a and M11c as written, upstream of
  the collar.** Inside it an intima does form at any cholesterol (26,000 to 36,000
  µm² at 6 weeks in all groups of Baetta 2007), so the collar has a local effect of
  its own there, which this part does not model.
- **They hold too few cells at day 14**: 6,900 to 9,400 µm³ per cell. Either the
  real lesion has more cells than the model, or it is truly poor in cells and rich
  in matrix. Counting nuclei in collar sections of week 2 would decide it; we have
  found no count.
- Their matrix share rises 2 to 7-fold from day 14 to 70, from a median of 12%,
  close to Maiwald.
- They hold lipid inside the collar, where Ding finds none.

## The rules

Names provisional until confirmed (`docs/naming.md`).

| Rule | Content | Free parameters | Basis |
| --- | --- | --- | --- |
| **M1r** Retention instead of entry | φ = C/c* × [1 + (A − 1) R(t) u]. A = 3.45, the factor M1 reaches in full; u, how far shear has *fallen*, 0 to 1, so nothing inside the collar; R rises from 0 to 0.37 at day 1 and 1 at day 14 in straight lines, then stays | None | Steffensen 2015. Same total as M1, so the thresholds of von der Thüsen's groups are kept |
| **M11d** Lipid needed for smooth muscle | As M11a, but only while lipid is accumulating (φ above 1) | None beyond M11a | No intima in normal mice (Steffensen 2015) nor in LDLr−/− on chow (von der Thüsen 2001) |
| **M13e** Early matrix | Smooth muscle of the media lays hydrated matrix into the intima at a constant rate × R(t) u, only while lipid is accumulating | One rate | Steffensen 2015 for the source and the timing. That it reaches the intima is an assumption |
| **M7s** Recruitment as a switch | With any macrophage present (more than 0.05 per 640 µm²), entry gains a constant | One, instead of c₇ and K_rec | Fourth part: only their product was fixed |

M8 is held at 0.09 per day. F1, M12, M13, M13d and M13r stay. s = 0.15.

## Runs

M1 or M1r × M11a or M11d × M13e off or on × M13r off or on × uptake ratio 1 or 3 ×
growth 0.22 or 0.14: 64 fits. Left out: division at 0.04 (fails T5 in all fits);
M11c, refuted upstream like M11a, which is kept as the control.

On the best fit, refitted: s = 0, 0.30 and 1; each rule removed; the limit on lipid
outside cells lifted.

## Calibration

The eleven values as before, plus a **twelfth: lipid outside cells at most 20% of
the intima at day 14**. Below that it costs nothing; above, its excess counts like
any other misfit. The limit is the one the fourth plan set for "hard to believe",
now binding. Seven or eight free parameters.

## Tests

T5 to T7, T9, T11 and T13 to T21 as before. T10 and T12 are reported, not scored,
since the division rate is an input. New:

| Test | Data | Read-out | Pass |
| --- | --- | --- | --- |
| **T22** | No lipid inside the collar (Ding 2010) | Stained lipid inside the collar over upstream, day 28 | At most 0.10 |
| **T23** | Matrix share grows (Maiwald 2014) | Matrix share of the intima: at day 14; at day 70 over day 14 | At least 0.08; 1.5 to 4.5 |
| **T24** | No intima without high lipid: normal mice at 2 weeks (Steffensen 2015); LDLr−/− on chow, 1,000 µm² at 6 weeks (von der Thüsen 2001) | Intima upstream: 100 mg/dl, day 14; 262 mg/dl, day 42 | At most 2,000 and 5,000 µm² |

T22 holds for the short constrictive collar of Ding, day 28. With another collar,
longer and not occlusive, ApoE−/− mice do hold lipid inside it at 6 weeks (Baetta
2007). T24 holds for the collar, not for partial ligation (Li 2021, above).

Reported, not scored: the intima inside the collar, expected to be missing, beside
Ding (0, 5, 14) and Baetta; volume per cell at days 14 and 28; all lipid at day 14 over
day 28 (P-03-29); growth by week beside Nam 2009, whose vessel and diet differ.

**A run explains the acceleration** if its calibration values are within a factor
of 1.5 and it passes all scored tests.

## Predictions

- **P-03-30.** M11a fails T24 in every fit and M11d passes it in every fit.
- **P-03-31.** M1r lowers stained lipid at day 14 and the misfit, against M1 with
  everything else equal, in at least three quarters of the pairs.
- **P-03-32.** M1r passes T22 and M1 fails it.
- **P-03-33.** With the limit on lipid outside cells, no run without M13e meets the
  calibration, because the intima at day 14 is too small. With M13e some do.
- **P-03-34.** T16 still fails everywhere: nothing here gives actin back.
- **P-03-35.** All lipid at day 14 falls below 35% of that at day 28, below the
  range of P-03-29. Transfer then explains less of the rise in the stain.
- **P-03-36.** Fits with M13e stay above 4,200 µm³ per cell at day 14: they
  describe an early lesion poor in cells.

## What would change our mind

If M13e is needed and nuclei at week 2 turn out to be dense, the early filler is
cells, as in Li 2021. Leukocytes without lipid, or smooth muscle without actin,
must then enter earlier. The sections that decide it need a count of nuclei and,
if dense, stains for CD45 and for a macrophage marker **together with CD31**: CD45
alone may mislead, since endothelial cells turning mesenchymal are reported to
carry it (Peng 2024, preprint, not peer reviewed,
https://doi.org/10.1101/2024.09.03.610974). If M1r does worse
than M1, entry and retention both matter and the one-hour data were too few.

Left for later: smooth muscle regaining actin (the cap), which needs its own
sources for the rate.

## Reading

Full text and figures: Steffensen 2015 (not its supplement). Results and the
figures named: Maiwald 2014, Kiene 2016, Nam 2009, Li 2021. Read again for these
questions: von der Thüsen 2001, Baetta 2007. Relevant passages only: Dobnikar 2018,
Cetin 2025 (review), Peng 2024 (preprint), Jurtz 2020, Nagy 2010, Ma 2014, Palombo
2009, Bloch 2014. Read and not used: Kumar 2017 (matrix as stain intensity over the
other carotid), Fukai 2009 (syndecan-1), van Bochove 2010 (shear, already in the
register), Visscher 2022 (human plaques, no water).
