# Milestone 0.3: why lesions accelerate. Calibration, tests and predictions, decided before building

> **Note of 30 December 2026.** T1 and T2 return as shares of the vessel, T3 changes, and T9 is withdrawn for the collar
> (`docs/corrections-2026-12-30.md`, section 3; `docs/translation-ledger.md`, I1 to I8). No test is scored differently
> until its amendment is written. The text below is left as written.
>
> **Amended on 1 January 2027.** How each test of this page is scored from now on, and which are withdrawn:
> `docs/repair-plan-0.3.md`, section 4. Results will be reported against the old tests and the new.

Dated 26 December 2026, Marco Manca (drafted with Claude). Written and
committed before any code for these switches exists and before any of the
comparisons below has been run. Changes after the first run are added at the
end with their date and reason; the text above them stays as it is.

## Why this milestone

B2 to B4 grow linearly where the animals' lesions accelerate
(`docs/results-b2-b4.md`): fitting the middle of the time course makes the
model too large at week 1 and half the observed size at week 6. Four
candidate explanations were listed there; a fifth comes from the literature
read for this plan. Each becomes a switch, built so that it can be turned on
alone or with the others in the same runs, and tested on data that played no
part in choosing it.

## The switches

Names provisional until confirmed (`docs/naming.md`).

| Switch | Rule | Free parameters | Source of the rule |
| --- | --- | --- | --- |
| **M6 Flow feedback** | The intima narrows the lumen; flow follows from a fixed pressure drop over the resistance of the whole circuit (downstream bed, collar, plaque segments in series, Poiseuille); shear at each ring follows from flow and lumen and feeds M0 and M1 | None. Pressure drop 80 mmHg (mean of Ding 2010, row 167); circuit resistance from baseline flow 38.4 mm³/s; collar resistance from the flow factor 0.38 | Physics; milestone 0.3 of the roadmap |
| M6b Imposed flow decline (variant, not a mechanism) | Flow after placement falls as measured in the cast model: 1.0, 0.71, 0.59, 0.35 at weeks 0, 5, 7, 9 (Xing 2018, row 151), interpolated | None | Input: asks whether a flow decline of that size, whatever its cause, would accelerate growth |
| **M7 Lesional recruitment** | Macrophages in a column add to its monocyte entry, as chemokine made by lesional cells and not only by the endothelium: entry ∝ adhesion + c₇ · macrophages per 640 µm² | c₇ | Results B2–B4, candidate 2 |
| **M8 Local proliferation** | Macrophages divide in the lesion at a net rate g₈, with no loss term yet (death and egress come with F1 to F3); g₈ is therefore a net rate, not the division rate | g₈ | Robbins 2013; Lindau 2016 |
| **M9 Hypercholesterolaemic monocytosis** | Monocyte supply in blood doubles every 30 days from the start of the diet (Ly-6C^hi monocytes, Swirski 2007); diet start as stated in each study (von der Thüsen 2001: 2 weeks before surgery), otherwise at surgery, as assumption | None | Swirski 2007 (abstract) |
| **M2c** (exists, off by default) | Lipid above a threshold activates the endothelium without low shear (second drive of M0) and raises permeability | Its threshold | Baumer 2017 |

All runs keep B2 to B4, with uptake at both ends of its unidentified range
(0 and 0.1 per hour, as in the B2–B4 results), and refit the entry rate and
the extracellular lipid volume. The internal elastic lamina keeps its radius
(no outward remodelling, see known failures).

## Runs

- Each switch alone, with M6 off and with M6 on (M6 is the physics the
  milestone adds, so every mechanism is also judged with it).
- M6b alone and with M8.
- All on. With five or more free parameters against four calibration values
  this run is not identifiable; it is reported as a consistency check, not as
  a result.

## Calibration

The same four values as B2 to B4, so the switches are compared on equal
terms: ApoE−/− Western intima upstream at weeks 1, 3 and 6 (von der Thüsen
2001, rows 171–172) and the macrophage to lipid stain ratio at day 28 (Ding
2010, row 164). At most three free parameters in any single-switch run.

**These data are no longer independent tests.** The candidates were chosen
because the B2–B4 model failed on them. Passing them again after refitting
shows that a mechanism can produce the shape, not that it is right. The
B2–B4 test table is rerun and reported for every run, but the verdict of this
milestone rests on the held-out tests below.

## Held-out tests

| Test | Data (register) | Read-out | Pass |
| --- | --- | --- | --- |
| T1 Stenosis | ApoE−/− Western, area stenosis 36 ± 26% at week 3, 85 ± 5% at week 6 (von der Thüsen 2001, row 172) | Intima over area inside the internal elastic lamina, 0.5 mm upstream | Within reported SD. Weak: with the lamina fixed and the intima calibrated, stenosis largely follows; it checks the geometry |
| T2 Lumen loss, other laboratory | Section of maximal stenosis, lumen 24.6 ± 5.8 to 7.5 ± 2.2 ×10³ µm² from week 5 to 9 (Donners 2005, row 131) | Lumen at the ring of maximal stenosis, `immersion_paraffin` | Within reported spread at both times |
| T3 Shear over time | Shear in the diseased segment falls from week 5 to 9: 5.0, 3.4, 1.7 Pa; flow falls to 0.35 of post-placement at 62% stenosis (Xing 2018, rows 150–152; tapered cast, a different device) | Time course of shear and flow at the ring of maximal stenosis | Direction: shear falling. Magnitude reported |
| T4 Pattern along the vessel | Upstream, younger part richer in macrophages (28%) than the older part next to the device (13%) (Xing 2018, row 154) | Macrophage share in rings with the youngest and oldest lesion | Pattern only |
| T5 Where new macrophages come from | Established disease (Apoe−/−, 8 weeks Western, aorta): at most about 13% of macrophages added over 4 weeks came from blood, the rest from local division; 92 ± 1% of macrophages labelled within 4 weeks; early lesions draw more on recruitment (Robbins 2013, text values; figure values not read) | Share of the macrophage gain over days 28 to 56 that comes from entry rather than division | Minority (< 50%) late. Transfer from aorta to collar, so the line is set wide and stated now |
| T6 Fewer monocytes, established disease | Halving blood monocytes in established disease did not stop lesion or macrophage growth; lesions grew more than 50% further; Ki67⁺ share of macrophages unchanged (Lindau 2016, text) | Supply halved from day 28 to day 56 | Growth over that window at least 75% of the control run |
| T7 Early recruitment | In 4-week foam cell lesions (Ldlr−/−) monocyte recruitment progressively expands lesion macrophages (Althagafi 2026, abstract) | Share of the macrophage gain over days 0 to 28 that comes from entry | Majority (> 50%) early |
| T8 Stages within one run | Relative plaque area thresholds of the specification (S1 0.15; S2 0.40 with lumen kept; narrowing; core) | Day on which each threshold is crossed at the reading ring | Reported. Expected: S0, S1, then narrowing; S2 cannot emerge (lamina fixed), S3 and S4 cannot (no core) |
| Carried over | ApoE−/− chow week 6; LDLr−/− time course (known failure of M1) | As in B2–B4 | As in B2–B4 |

T5 to T7 come from the aorta and aortic root, not the collared carotid, and
from flow cytometry and parabiosis; they test the source of macrophages, not
the size of the lesion.

## Predictions, written before any run

- **P-03-1 (M6 brakes, in one dimension).** Worked out on paper before code:
  with Poiseuille resistances in series and the circuit fixed by baseline
  and collar flow, a plaque 1 to 2 mm long lowers flow by only 1% at 36%
  stenosis, 2–4% at 62% and 12–21% at 85%, while shear at its narrowest ring
  rises about 2-fold, 4-fold and 14-fold. M6 alone therefore switches M0 off
  where the plaque narrows: growth decelerates at the reading ring, stenosis
  self-limits below the observed 85%, and the lesion spreads upstream as a
  front. Expected: T1 fails at week 6, T3 fails (shear rises; Xing measured
  0.35 of the flow at 62% stenosis: a loss of 65%, against 2–4% in the
  series model), T4 may pass through the front. Acceleration from flow
  would then need either a flow decline the 1D model does not produce (M6b)
  or the recirculation at the upstream shoulder that only a 3D flow field
  gives.
- **P-03-2 (M9 helps, not enough).** Monocytosis alone accelerates growth
  but falls short of the observed 4.3-fold increase from week 3 to 6.
- **P-03-3 (M7 and M8 alike on size, apart on source).** Both make growth
  follow macrophage number, so the calibration data do not separate them;
  T5 and T6 do: M8 passes both, M7 fails both.
- **P-03-4 (early and late differ).** No single switch passes T5 and T7
  together: a source that dominates early (entry, M7 or M9) and one that
  dominates late (M8) are both needed. If one switch passes both, this
  prediction fails.
- **P-03-5 (M2c leads with lipid).** M2c accelerates only after lipid
  crosses its threshold, makes the early lesion even more lipid-rich and
  fails the day-14 composition again.
- **P-03-6 (open point stays open).** None of the switches removes the early
  excess of extracellular lipid seen in B2–B4.

## Choices made in advance

- Pass criteria as in `docs/test-plan-b2-b4.md` where the data are the same;
  the new lines above are not widened after the first run.
- A switch "explains the acceleration" if, after refitting, it passes the
  calibration values within their spread and the held-out tests on size and
  source (T1, T2, T5, T6, T7). Two switches that both qualify are reported as
  not separated by these data, with the experiment that would separate them.
- The identifiability of each new parameter is profiled (objective against
  the parameter, the others refitted), as for the uptake in B2–B4.
- M8 without a loss term is a net rate. Robbins 2013 implies gross division
  of about 0.08 per day with near-balanced loss in established disease
  (−ln 0.08 over 28 days, 87% of it local); the fitted net rate is compared
  with that only after loss exists (milestone 0.5).
- Not in this milestone: outward remodelling, smooth muscle, cell death,
  egress, 3D flow. Each is a known reason for failure below.

## Known failures, stated now

- Upstream lumen widening in Ding 2010 (diameter 0.50 to 0.58 mm by day 28,
  row 159): the lamina is fixed, so the model cannot widen.
- Composition at day 56 and week 6 (no smooth muscle, no core), as in B2–B4.
- LDLr−/− genotype difference (M1, structural).

## Sources read for this plan

PubMed search, 26 December 2026; full texts from PubMed Central read as text,
figures not seen.

- Robbins CS, et al. Local proliferation dominates lesional macrophage
  accumulation in atherosclerosis. Nat Med 2013;19:1166-72.
  https://doi.org/10.1038/nm.3258 (full text)
- Lindau A, et al. Atheroprotection through SYK inhibition fails in
  established disease when local macrophage proliferation dominates lesion
  progression. Basic Res Cardiol 2016;111:20.
  https://doi.org/10.1007/s00395-016-0535-8 (full text)
- Swirski FK, et al. Ly-6Chi monocytes dominate hypercholesterolemia-associated
  monocytosis and give rise to macrophages in atheromata. J Clin Invest
  2007;117:195-205. https://doi.org/10.1172/JCI29950 (abstract)
- Tacke F, et al. Monocyte subsets differentially employ CCR2, CCR5, and
  CX3CR1 to accumulate within atherosclerotic plaques. J Clin Invest
  2007;117:185-94. https://doi.org/10.1172/JCI28549 (abstract; background for M7)
- Althagafi MG, et al. Arterial resident but not monocyte-derived macrophages
  require endothelial CSF1. Circ Res 2026;139:e328541.
  https://doi.org/10.1161/CIRCRESAHA.126.328541 (abstract)

## Amendment, 26 December 2026, after reading the figures, before any code

Marco supplied the full texts with figures of the six sources below. No code
for M6 to M9 exists and nothing has been run. Values read from plots are
approximate and marked as such; they are now in the register. The text above
stays as written; where this amendment differs, this amendment holds.

**Values now read (figures included).**

- Robbins 2013 (https://doi.org/10.1038/nm.3258). Fig. 3j: share of
  macrophage accumulation from recruitment against local proliferation, 70%
  against 30% in early disease (2–3 months old, 0–4 weeks of diet), 13%
  against 87% in established disease (4–5 months old, 8–12 weeks). Fig. 1c:
  28 ± 3% of aortic macrophages BrdU-labelled after 1 week, 92 ± 1% after 4.
  Fig. 1g–h (read from plot): root lesion area about 0.35, 0.48, 0.60,
  0.62 mm² over weeks 1–4 of labelling while the Mac3-stained area stayed
  near 0.2 mm². Fig. 3c–e: 2.3 ± 0.4% of aortic macrophages labelled by a
  2-hour BrdU pulse; 7.0% in S/G2/M (Apoe−/− high-cholesterol diet) against
  3.0% in wild type; monocytes 1.0%.
- Lindau 2016 (https://doi.org/10.1007/s00395-016-0535-8). Fig. 6 (read from
  plot): blood Ly-6C^hi monocytes about 0.15, 0.55 ×10⁶/ml at weeks 0 and 8;
  at week 20 about 1.25 (control) against 0.65 (treated). Root lesion
  0.71 against 0.65 mm² and Ki67⁺ share of macrophages about 7% in both, not
  significant.
- Swirski 2007 (https://doi.org/10.1172/JCI29950). Fig. 2: blood Ly-6C^hi
  monocytes double in 33–38 days (95% interval) on Western diet from 10
  weeks of age, over 250 days; 63–86 days in Apoe−/− mice on chow; spleen
  54–61 days.
- Tacke 2007 (https://doi.org/10.1172/JCI28549). Fig. 4c: per labelled blood
  monocyte, entry into plaques about 3 times higher on high-fat diet than on
  chow, after correcting for the number of labelled cells in blood.
- Althagafi 2026 (https://doi.org/10.1161/CIRCRESAHA.126.328541). Fig. 6R
  (Ldlr−/−, cholesterol-rich diet, lesser curvature of the aortic arch, en
  face counts; read from plot): all intimal macrophages about 0.9, 1.5, 2.4,
  3.2, 6.6 ×10³ at days 0, 6, 22, 28, 56; monocyte-derived about 0.05, 0.25,
  1.2, 2.2, 6.0 ×10³; resident share 94, 84, 46, 31, 10%. Resident intimal
  macrophages divide at 6–7% per day in the healthy intima (Fig. 4J).
- Cybulsky 2016 (https://doi.org/10.1161/CIRCRESAHA.115.306542), review:
  the first foam cells are resident intimal myeloid cells loading lipid
  within days; monocyte recruitment above baseline needs about 2 weeks of
  hypercholesterolaemia and changes about 2 weeks after cholesterol is
  raised or lowered.

**What changes.**

1. **T5 and T7 become quantitative**, from Robbins Fig. 3j: entry share of
   the macrophage gain 13% late, 70% early. The pass lines set above (below
   50% late, above 50% early) stay as they are.
2. **New test T9, macrophage number over time** (Althagafi Fig. 6R). From
   day 22 on, the number of intimal macrophages grows about linearly
   (about 0.12 to 0.17 ×10³ per day); total count day 56 over day 28 is
   about 2.1. Read-out: macrophages per section at the reading ring, days 28
   and 56; passes if the model ratio lies within a factor of 1.5 of 2.1.
   Different site, genotype and no collar: a test of shape, not size.
3. **New prediction P-03-7.** Robbins Fig. 1g–h and Althagafi Fig. 6R
   together suggest that lesion area can accelerate while macrophage number
   grows linearly or stays flat. M7 and M8 make macrophage number grow in
   proportion to itself; fitted to the accelerating area, they are expected
   to overshoot T9 (ratio above 3.2). If acceleration of area does not come
   from cell number, it must come from volume per cell (B4 lipid loading,
   whose rate the B2–B4 calibration did not fix) or from content outside
   macrophages. The uptake rate is therefore profiled again against T9 in
   every run, and a pass of T9 with uptake well above zero is reported as
   evidence for loading-driven growth.
4. **M9 sensitivity.** Run at both ends of the doubling-time interval
   (33 and 38 days). Tacke's threefold diet effect on entry per monocyte is
   not added: the calibrated entry rate already holds it at the calibration
   diet.
5. **Comparison values for M8** (not tests until loss exists): S/G2/M share
   about 7%, 2-hour pulse 2.3%, Ki67⁺ about 7%; resident intimal
   macrophages 6–7% per day.
6. **Open point P-03-6, a candidate for later.** The early lesion in the
   model is extracellular lipid before cells arrive; the literature places
   resident intimal macrophages loading lipid first (Cybulsky 2016;
   Althagafi 2026, about 0.9 ×10³ resident cells in the arch region at day
   0). A resident population present from day 0 is a candidate switch for a
   later plan, not part of this milestone.

**Correction to the sources above.** All six were read in full, figures
included: Swirski 2007, Tacke 2007 and Althagafi 2026 are no longer
"abstract only", and Robbins figure values are no longer "not read".

## Amendment, 26 December 2026, after the first run: T6 also counts macrophages

Approved by Marco Manca. Rule: `docs/roadmap.md`, "When a test may change".

**Mistake in the test.** T6 asked only about lesion area. About half of the
modelled lesion is extracellular lipid, which needs no monocytes, so area
barely responds to halving them: the model with no switch passes with every
new macrophage coming from blood. The question of T6 is about macrophages, and
Lindau 2016 (https://doi.org/10.1007/s00395-016-0535-8) measured them.

**Data** (Fig. 1d and 6g, read from plot, approximate). Mac3-stained area:
0.126 mm² at week 8; at week 20, 0.185 (control) and 0.169 (treated). Growth
kept: 0.73. Lesion area: 0.406; 0.671 and 0.606; growth kept 0.75, which is
the line already in use. Blood monocytes were about 0.52 of control.

**New line.** Macrophage number: growth kept at least 0.62, that is, nearer to
the observed 0.73 than to the 0.50 expected if every new macrophage came from
blood. The line on area stays. Both are needed to pass. The uncertainty of the
observed value is large (about ±0.4, from the standard errors), so T6 is weak
evidence either way.

**Correction.** The amendment above gives root lesion areas of 0.71 and
0.65 mm² at week 20. Read again at higher resolution they are 0.67 and 0.61.

**Results already obtained, against both** (`docs/results-0.3.md`; uptake 0 /
0.1):

| Run | Growth kept, area | Growth kept, number | Old T6 | New T6 |
| --- | --- | --- | --- | --- |
| None | 0.82 / 0.91 | 0.50 / 0.50 | + | − |
| M6 | 0.83 / 0.91 | 0.52 / 0.51 | + | − |
| M6b | 0.85 / 0.92 | 0.51 / 0.51 | + | − |
| M7 | 0.21 / 0.16 | 0.16 / 0.12 | − | − |
| M6+M7 | 0.16 / 0.12 | 0.15 / 0.10 | − | − |
| M8 | 0.99 / 0.99 | 0.99 / 0.99 | + | + |
| M6+M8 | 0.99 / 1.00 | 0.99 / 1.00 | + | + |
| M6b+M8 | 0.99 / 1.00 | 0.99 / 1.00 | + | + |
| M9, 33 days | 0.71 / 0.82 | 0.50 / 0.50 | − / + | − |
| M9, 38 days | 0.72 / 0.83 | 0.50 / 0.50 | − / + | − |
| M6+M9, 33 days | 0.75 / 0.83 | 0.56 / 0.53 | + | − |
| M6+M9, 38 days | 0.76 / 0.84 | 0.55 / 0.52 | + | − |
| M2c | 0.89 / 0.95 | 0.50 / 0.50 | + | − |
| M6+M2c | 0.88 / 0.88 | 0.51 / 0.49 | + | − |
| All | 0.23 / 0.27 | 0.20 / 0.24 | − | − |

Only runs with local division pass now. No conclusion of the first part
changes; P-03-3 is supported more clearly.
