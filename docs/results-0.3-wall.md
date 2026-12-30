# Milestone 0.3, third part: results against the test plan

> **Note of 30 December 2026.** The areas compared here carry a factor of 1.3 to 2 against life, and late in a run the
> split of lipid depends on the step (`docs/corrections-2026-12-30.md`, sections 2 and 4; `docs/translation-ledger.md`,
> E1, H7 and H9). The text below is left as written.

26 December 2026. Python reference, maturity level 2 (`docs/roadmap.md`):
reference estimates, not model results. Plan: `docs/test-plan-0.3-wall.md`,
committed in `aa1b3de` before any of this code. Code:
`model/endothelium/growth.py`; tests: `test_wall.py`; fits: `wall_fits.json`,
`wall_variants.json`. Run in CI; scientific failures are reported, not enforced.

## In short

- **No run explains the acceleration.** None of the 108 fits (36 runs, each at
  three growth rates) meets the calibration; the best passes 9 of 15 criteria.
- **The obstacle is now one thing: lipid.** Every fit has 2.5 to 3.4 times too
  much stained lipid at day 14 and 0.35 to 0.55 of it at day 28. In the best
  run the other nine calibration values are within a factor of 1.5, and these
  two make up 84% of the misfit. The choice of mechanism for macrophages hardly
  matters.
- **Smooth muscle is needed.** Without it and matrix the misfit on the values
  that do not involve actin rises from 2.0 to 5.4.
- **Smooth muscle and matrix need a brake too.** In 93 of 108 fits the lumen has
  closed by day 56, so tests read after day 28 mean little in those.
- **Part of the misfit is probably in the read-out.** Oil Red O does not show all
  lipid outside cells, and early lipid is the kind it shows least (below). This
  is for the next plan, not a result.

**Corrected on 26 December 2026**, after Guyton 1992 was read in full: the point
on the brake above, the starting lipid and the rising share below. See
"Corrections" at the end.

## Best run of each combination

Best of six (uptake ratio 1 or 3; growth 0.14, 0.22, 0.32 per day). `+` pass.

| Run | Misfit | Passed | Which |
| --- | --- | --- | --- |
| M7, M11a | 2.51 | 5 | T7, T12, T15, T17, T18 |
| M7, M11a, M13r | 2.04 | 3 | T7, T12, T15 |
| M7, M11b | 2.74 | 6 | T7, T12, T15, T17, T18, T19 |
| M7, M11b, M13r | 2.20 | 3 | T7, T12, T15 |
| M7, M11c | 2.52 | 5 | T7, T12, T15, T17, T18 |
| M7, M11c, M13r | 2.03 | 3 | T7, T12, T15 |
| M8, M11a | 2.49 | 7 | T5, T10, T12, T14, T15, T17, T18 |
| M8, M11a, M13r | 2.03 | 5 | T5, T10, T12, T14, T15 |
| M8, M11b | 2.72 | 7 | T5, T10, T12, T14, T15, T17, T18 |
| M8, M11b, M13r | 2.18 | 7 | T5, T6, T9, T10, T12, T14, T15 |
| M8, M11c | 2.50 | 7 | T5, T10, T12, T14, T15, T17, T18 |
| M8, M11c, M13r | 2.02 | 6 | T5, T6, T10, T12, T14, T15 |
| M7+M8, M11a | 2.50 | 7 | T5, T10, T12, T14, T15, T17, T18 |
| M7+M8, M11a, M13r | 2.03 | 6 | T5, T6, T10, T12, T14, T15 |
| M7+M8, M11b | 2.75 | 8 | T5, T6, T10, T12, T14, T15, T17, T18 |
| M7+M8, M11b, M13r | 2.18 | 6 | T5, T6, T10, T12, T14, T15 |
| M7+M8, M11c | 2.50 | 7 | T5, T10, T12, T14, T15, T17, T18 |
| M7+M8, M11c, M13r | 2.03 | 5 | T5, T10, T12, T14, T15 |

No run passes calibration or T16. T12 and T15 are passed by all 108; T15 only
because the intima cannot exceed the vessel.

## Against the predictions

| Prediction | Outcome |
| --- | --- |
| P-03-14, the early lipid excess goes (within a factor of 2) | **Failed.** 2.5 to 3.4 times |
| P-03-15, M8 alone fails, M7 is needed early | **Held.** M8 fits the stained area only by dividing at 0.16 to 0.6 per day, against 0.04 to 0.09 measured. T7 passes in all M7 fits and in no other |
| P-03-16, measured clones are too few | **Held, by more than expected.** The fits with triggers a and c ask for 26 to 374 founders per mm, against 2.7: 10 to 140 times. Trigger b asks for over 1,000 |
| P-03-17, only trigger c gives an intima inside the collar | **Held in kind, wrong in amount.** Triggers a and b give none. Trigger c gives 11, 56 and 56 ×10³ µm² at days 14, 28 and 56, against 0, 5 and 14 |
| P-03-18, T17 passes with equal uptake | **Partly.** Without M13r, 16 of 27 fits pass at equal uptake and 27 of 27 at three times. With M13r none: those fits keep all smooth muscle cells actin-positive |
| P-03-19, M13r steepens early growth, not enough for T14 | **Held.** It lowers the misfit from about 2.5 to 2.0, and loses T17 and T18 |
| P-03-20, T14 only with M7+M8 and separate limits | **Failed as a test of the idea.** M8 fits and most M7+M8 fits pass T14, but with a blood share that is low from the start (at most 28% early, mostly under 10%; observed 70%). No fit passes T7 and T14 together |
| P-03-21, T9 and T13 hard to pass together | **Partly.** 9 of 108 pass both |

M7+M8 does not behave as two sources: in 31 of its 36 fits recruitment by
macrophages all but vanishes and the run becomes M8. The calibration still does not
identify the source.

## Why lipid

In Ding 2010 the lipid-stained area grows from 1.3 to 22 ×10³ µm² between days
14 and 28, 17-fold. In M1, LDL enters at a constant excess once shear has
fallen, so lipid outside cells grows in a straight line and at most doubles or
trebles in that time. No calibration can bend it.

The variants of the plan do not help: stains times 1.5, smooth muscle counted in
the macrophage stain, cell volume from 1,000 to 4,000 µm³, no loss, no depth
limit. Flow feedback (M6) brings the misfit from 2.0 to 1.7, with the same two
values wrong.

### Exploratory, decided after seeing this

As a first attempt, only lipid held **inside** cells was counted as stained, with
everything else as planned:

| | Best run | Only lipid in cells | Observed |
| --- | --- | --- | --- |
| Misfit | 2.02 | 0.32 | |
| Calibration | fails | all 11 within 1.5 | |
| Foam cells from smooth muscle, day 28 (T17) | 0.01 | 0.71 | 0.63 to 0.73 |
| Smooth muscle without actin, day 56 (T18) | 0.01 | 0.84 | 0.82 |
| Matrix share, day 70 (T19) | 0.80 | 0.34 | 0.23 to 0.42 |

T17 to T19 were not fitted, and their data were known when this was tried.

### What Oil Red O shows

Checked the same day, partly with papers supplied by Marco. **The attempt above
is wrong as it stands**, and a weaker form of it has support.

- **It does stain lipid outside cells.** Stained deposits lie both inside and
  outside cells in human lesions (Kruth 1984,
  https://pubmed.ncbi.nlm.nih.gov/6198918/, abstract) and in swine (Kruth 1984,
  https://doi.org/10.1016/0014-4800(84)90046-7, abstract). In ApoE−/− mice the
  lipid core stains as well as the foam cells (Lin 2015,
  https://doi.org/10.3892/mmr.2015.4084).
- **It does not stain unesterified cholesterol.** It stains triglycerides and
  cholesteryl esters (Xu 2010, https://doi.org/10.1007/s10616-010-9290-0; Lin
  2015). Lesions of cholesterol-fed rats, rabbits and monkeys hold particles
  outside cells that a stain for free cholesterol shows and Oil Red O does not
  (Kruth 1984, https://pubmed.ncbi.nlm.nih.gov/6694353/, abstract).
- **Early lipid outside cells is largely of the unstained kind.** In rabbits,
  after 1 to 2 weeks of cholesterol feeding, the deposits are mostly membranous,
  with variable amounts of neutral lipid; droplets appear in smooth muscle cells
  at the same time (Guyton 1992, https://pubmed.ncbi.nlm.nih.gov/1415485/,
  abstract).
- **In ApoE−/− mice** on chow the first retained lipid is particles of 33 to
  68 nm, lying along collagen and gathered into pools (Tamminen 1999,
  https://doi.org/10.1161/01.atv.19.4.847, full text and figures). Single
  particles are below what a light microscope resolves, but the pools are not:
  measured here on the figures, about 1 µm across at 3 weeks of age and 1.7 µm
  or more at 9 weeks, with fused particles up to about 0.3 µm. **So small size
  alone does not hide this lipid**; if it stays unstained, the reason must be
  its composition, which that paper did not measure. When LDL aggregates,
  neutral droplets of up to 600 nm form (Guyton 1991,
  https://pubmed.ncbi.nlm.nih.gov/1940627/, abstract).
- **The two kinds lie apart.** In human lesions the particles of free
  cholesterol and those stained by Oil Red O are found in separate places
  (Kruth 1984, https://pubmed.ncbi.nlm.nih.gov/6198918/, abstract), which fits
  a stained share better than a uniform faint stain.

The core of LDL is mostly cholesteryl ester, so fresh LDL should take the stain;
what matters is what becomes of it once retained.

**So the read-out should be:** lipid in cells, plus a share of the lipid outside
them that is small early and rises as particles fuse. No source found gives that
share for a mouse. The attempt above needs it to be under about 7% at day 14
(9,000 µm² outside cells, 1,250 inside, at most 1,890 to be within a factor of
1.5 of Ding). That is lower than "mostly membranous" proves.

Other reasons not to count the attempt as a success:

- it fills half the intima at day 14 with unstained lipid, which is hard to
  believe; most of that volume is more likely matrix and water. For scale, lipid
  covers about 13% of the widest field shown by Tamminen at 5 weeks of age
  (their Fig. 9; 23 of 176 grid points, counted by eye), and that field was
  chosen to show lipid. Pools at 9 weeks are packed much more densely, so this is
  an indication for early intima only;
- the vessel closes at day 38, so nothing after that is a test;
- its macrophages come from division at rates far above those measured.

**What the staining protocol adds.** Isopropanol, the solvent of the dye, can
dissolve lipid, and in cultured cells 15 minutes or more of staining showed less
than one minute did (Xu 2010). Ding gives no staining time. Areas are therefore
less certain than ratios between days, which share one protocol; and a fixed
colour threshold misses faint early lipid, which would exaggerate the 17-fold
rise.

**A second composition to compare with.** Aortic root of ApoE−/− mice after 12
weeks of high-fat diet (Lin 2015, read from plots): lipid about 41% of the
intima, macrophages 37%, actin 6%; on chow 24, 36 and 4%. Ding at day 56 has 42,
34 and 16%.

## Amendment to the plan, and what new papers add

Six papers from Marco (26 December, after the plan was committed) were searched
for the volume of a smooth muscle cell.

- **None gives it in µm³.** McKilligin 2001
  (https://doi.org/10.1046/j.0960-7722.2001.00212.x) measures relative size, in
  rat cells in culture: fast-dividing clones scatter less light than medial
  cells (about 0.75 to 0.87), which by their formula is 0.65 to 0.8 of the
  volume.
- **An estimate from two other papers:** about 5,000 smooth muscle cells per
  mm² of mouse carotid (used by Chappell 2016,
  https://doi.org/10.1161/CIRCRESAHA.116.309799) and 45% of the media made of
  smooth muscle cells (rat carotid, electron microscopy; Kristek 2004,
  https://doi.org/10.1590/s0100-879x2004000400018, abstract) give **1,000 to
  2,200 µm³**, depending on which medial area is used; about 1,300 for the
  vessel of this model. An electron micrograph in Tran 2004
  (https://doi.org/10.1161/01.RES.0000117772.86853.34, Fig. 5C, mutant mouse)
  shows a cell about 8 by 5 µm across at the nucleus, which fits if it is 60 to
  100 µm long.
- The plan assumed 2,000. **1,300 was added as a variant.** It changes nothing:
  volume and number trade against each other, and only their product shows.

**Ferri 2016** (https://doi.org/10.1016/j.atherosclerosis.2016.07.910) adds
composition inside a collar at 9 weeks in wild-type mice: intima 24 ×10³ µm²,
actin 21%, collagen 18%, macrophages about 5.5% (read from a bar chart). More
than half is stained by none of the three, in a lesion without a lipid core.
Actin is 21% here and 67% inside the collar in Ding at 8 weeks: the actin share
depends on the method by up to threefold. Not used in this part.

**Diet start corrected.** Ding's mice began the diet 2 weeks before surgery. The
M9 runs of the first part were refitted: misfit 0.64 to 1.19 (before: 0.59 to
1.15), growth unchanged. One verdict changes, T6 for M9 at 38 days without
uptake, from fail to pass. No conclusion changes.

## Limits

- One ring of the vessel for all fits except M6. No depth within the plaque.
- Founders are the same along the whole collared vessel under trigger c.
- Up to ten free parameters on eleven values. No run qualified, so no profiles
  were made; the parameters above should not be quoted as estimates.
- Smooth muscle cells do not die, and matrix is never broken down.

## Proposed next step

1. **Amend the read-out of the lipid stain**, for all parts, with old and new
   verdicts side by side: lipid in cells, plus a share of the lipid outside them
   that rises as particles aggregate. The share is unknown and must be reported
   over its whole range, not fitted to a convenient value. Separate the volume
   of lipid outside cells from the matrix and water around it. Also try a start
   that is not empty: ApoE−/− mice on chow already hold retained lipid at 3
   weeks of age, before monocytes attach at 5 (Tamminen 1999, aorta; carotid not
   examined), while the model starts with none.
2. **Give smooth muscle and matrix a brake**, by the same test as before: it must
   grow with the lesion. Death of smooth muscle and breakdown of matrix by
   macrophages are the candidates in the catalogue (B9).
3. **Limit the division rate to what was measured**, as an input and not as a
   test read afterwards; it is what lets M8 stand in for recruitment.

## Corrections, 26 December 2026

No number above changes. Three readings of them do. The text above is left as
it was.

- **"Smooth muscle and matrix need a brake" is not shown by closure at day 56.**
  In Ding 2010 the intima fills 98% of the space inside the media by then (171
  of 175 ×10³ µm²), so a closed lumen is what was observed. The fault is closing
  too early: 67 of 108 fits are more than 95% occluded at week 6, where von der
  Thüsen 2001 finds 85 ± 5%.
- **"The model starts with none" is wrong.** It starts with the lipid of a
  healthy wall in equilibrium, 3% of what the best run holds at day 14.
- **A stained share that rises as particles fuse is not supported within 4
  weeks.** Guyton 1992 (https://pubmed.ncbi.nlm.nih.gov/1415485/), now read in
  full with its figures, finds the lipid outside cells mostly membranous from
  week 1 to week 4. It does support a small share: that lipid is hard to see by
  light microscopy. It also finds that foam cells hold the bulk of the lipid at
  4 weeks. In the best run here they hold 15% at day 28; in the exploratory run,
  73%.

Next plan: `docs/test-plan-0.3-lipid.md`; its results: `docs/results-0.3-lipid.md`.
