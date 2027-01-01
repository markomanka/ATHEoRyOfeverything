# Milestone 0.3, sixth part: why the supply of lipid grows. Decided before building

> **Note of 30 December 2026.** The 440 mg/dl of M1s is our computation, not a number of Lewis 2023, and T25 is
> withdrawn as a scored test (`docs/corrections-2026-12-30.md`, row 4 and section 3). The text below is left as written.
>
> **Amended on 1 January 2027.** How each test of this page is scored from now on, and which are withdrawn:
> `docs/repair-plan-0.3.md`, section 4. Results will be reported against the old tests and the new.

Dated 27 December 2026, Marco Manca (drafted with Claude). Written and
committed before any code for these rules exists. Changes follow
`docs/roadmap.md`, "When a test may change".

## Why

The fifth part (`docs/results-0.3-retention.md`) ended with a number. From week 4 to
week 8 the stain of Ding 2010 grows by 1,800 µm² of section per day; the best fit
supplies 900. In the model the supply is constant once the endothelium is activated.
This part asks what makes it grow.

## What the sources say

**Before a lesion forms, how long LDL is held matters more than how fast it enters.** In rabbits fed
cholesterol for 16 days, permeability to LDL stayed the same at every site of the
aorta. LDL still built up where lesions would form, because it stayed longer: 8.0 h
after 16 days against 2.7 h before, at the branches of the abdominal aorta (Schwenke and Carew 1989,
https://doi.org/10.1161/01.atv.9.6.908). This is the rule M1r, in another animal.

**In the mouse arch entry does rise early, but the wall does not keep the excess**
(Lewis 2023, https://doi.org/10.1161/ATVBAHA.122.318573; values read from the graphs).
After 3.5 weeks of high LDL, labelled LDL entering in 1 h was 4 to 5 times higher, and
labelled LDL still there at 18 h about a third. Entry rose only in the border zones of
the inner curve, by about 2 times at the peak, where the first macrophages were. The
authors conclude that LDL enters in excess and that holding sets how much stays.

**The limit on holding is lost once a lesion forms** (same paper, Fig. 6). At 12 weeks LDL was
lowered from 31 to about 2 mmol/l for a week. Beside the plaque, labelled LDL held rose from
about 200 to 650 µm²: at high LDL the sites were taken. In the plaque it did not
change (2,300 and 2,500 µm²): nothing was full, even above 20 mmol/l.

**The same arch accelerates too.** The intima grew from about 12,000 µm² at week 6 to
54,000 at week 12 (Fig. 1F): 300 µm² per day before, 1,000 after. LDL was 17 mmol/l at
week 6 and 28 at week 12, so plasma may explain a part.

**Once a lesion forms, both rise.**

| What | Normal or pre-lesion wall | Lesion | Source |
| --- | --- | --- | --- |
| Entry in 1 h, pigeon | 35 to 90 nl per cm² per h | 5 times the wall beside it (4 to 26); 175 and 823 nl | Schwenke and St Clair 1993, https://doi.org/10.1161/01.atv.13.9.1368 (abstract) |
| Entry, rabbit, 9 weeks | | "Several times" the wall beside it | Schwenke and Carew 1989, their unpublished data |
| Time LDL stays, rabbit arch | 4 h | 45 h after 16 days of diet; over 25 times normal after 21 | Tozer and Carew 1997, https://doi.org/10.1161/01.res.80.2.208 (abstract) |
| LDL held in a day, pigeon | 0.66 µg per cm² | 21 ± 10 µg per cm² | Schwenke and St Clair 1992, https://doi.org/10.1161/01.atv.12.4.446 (abstract) |
| Labelled LDL held at 18 h, plasma LDL high against low, mouse arch | About a third | The same | Lewis 2023, Fig. 6 |

Tozer and Carew find no longer stay *before* the lesion, against the 1989 paper of the
same laboratory, whose method assumed an even wall. In the mouse carotid Steffensen
2015 measured it directly. M1r stays, with this doubt on record.

**In an established mouse plaque the usual door matters less.** Removing caveolin-1 from
the endothelium late cut entry by about a quarter to a third (Fig. 1G, read from bars)
and did not change held LDL, lipid or lesion size over 8 weeks (Muñiz-Anquela 2026,
https://doi.org/10.1161/ATVBAHA.125.323323). The authors suggest leaks between cells.

**Smooth muscle intima holds LDL at modest cholesterol** (193 mg/dl; Kijani 2017,
https://doi.org/10.14814/phy2.13334, abstract). This supports M13r.

## What each could supply

Arithmetic on the model as it is, before any code.

- **Longer holding alone gives at most 1.8 times** at Ding's cholesterol. Lipid gained is
  what enters less what leaves (2.24 − 1 in the units of the model); if nothing leaves,
  2.24. What is missing is a factor of 2.0. It falls just short.
- **Entry five times higher gives up to 8 times.** It is enough, and could be too much.
  This counts all that enters as available to be held, which Lewis 2023 doubts before the lesion.
- **A limit on holding that the lesion removes gives 3.3 times**, with no rise in entry: 1.38 − 1
  before the lesion, 2.24 − 1 in it. It is enough as well.
- **A check from outside the model.** If the stained area were pure lipid, Ding would need
  108 µg per cm² per day. At 1,005 mg/dl of cholesterol, what enters a normal wall is about
  1 to 22 µg (3 to 90 nl per cm² per h, rabbit and pigeon); what enters a lesion, 42 to 198.
  **A normal wall could not deliver it, even keeping everything.** Orders of
  magnitude only: other species, and stained cells are not pure lipid.
- In cholesterol-fed rabbits what entered the arch over 96 days, at the permeability of the
  normal wall, equals what was found there: 2.9 against 2.7 µmol per cm² (derived from
  Nielsen 1992, https://doi.org/10.1161/01.atv.12.12.1402, abstract). Since much leaves
  early, entry or holding must have risen.

## The rules

Names provisional until confirmed (`docs/naming.md`). f is how far the wall has become a
lesion: f = 1 − exp(−X), with X macrophages per 640 µm², the footprint of one endothelial
cell. One macrophage per endothelial cell gives 0.63. The pre-lesion rabbit aorta, with
foam cells under 1.4% of the surface, gives about 0.01.

| Rule | Content | Free parameters | Basis |
| --- | --- | --- | --- |
| **M1p** Entry rises with the lesion | φ × (1 + 4 f), so five times in a full lesion | None | Schwenke and St Clair 1993 |
| **M1h** Holding rises with the lesion | The removal of LDL, L/(1+L), × (1 − 0.96 f), so 25 times slower in a full lesion | None | Tozer and Carew 1997 |
| **M1s** Limit on holding, lost with the lesion | Before the lesion, cholesterol C counts as C × (1 + 449/440) / (1 + C/440), in mg/dl; in the lesion, as C. In between, weighted by f. The rival of M1p: supply rises because a limit goes, not because entry grows | None | Lewis 2023 |
| **M7f** Lesional recruitment, needs lipid | M7 with its depth limit fixed at 5 macrophages, only while lipid accumulates (φ above 1). Replaces M7s | c₇ | Fifth part: M7s could not pass T11. The limit is an assumption |
| **M8f** Division needs lipid | M8 at 0.09 per day, only while lipid accumulates | None | Härdtner 2020: less cholesterol, half the division |
| **M12e** Early cells without actin | A share w of the smooth muscle founders arrives already without actin; the rest as before. A rival to M13e for the early filler | w | Li 2021; Dobnikar 2018. That they reach the intima by day 14 is an assumption |

On M1s. 440 mg/dl (11 mmol/l) is the level at which half of the sites are taken, from the two
means beside the plaque (Fig. 6F). It rests on two points, on stained area rather than
amount, and on LDL where the model uses total cholesterol. 449 mg/dl is the level above which
lipid accumulates in our collar; the rule is anchored there, so the threshold does not
move. Two findings of the same paper speak against M1s: after 3 days of high LDL no site was full,
and the zones where lesions start first kept holding well. If our collar behaves as they do,
M1s is wrong for it.

"φ above 1" in M7f, M8f, M11d and M13e is read after the supply rule has acted.

M1r, M11d, M12, M13, M13d and F1 stay. s = 0.15; uptake ratio 3, better in 32 of 32 pairs
of the fifth part.

## Runs

Supply: none, M1p, M1h, M1p with M1h, or M1s. Early filler: none, M13e or M12e. M13r off or on. Growth
0.22 or 0.14. **60 fits**, seven or eight free parameters.

On the best fit, refitted: entry 2.5 and 10 times instead of 5; f reached with a third or
three times the macrophages; depth limit 1 and 20; M1p together with M1s;
half of the sites taken at 200 and 900 mg/dl; s = 0 and 0.30; each rule removed.

## Calibration and tests

The twelve values of the fifth part. The limit on lipid outside cells is reported both as
within 20% and within the tolerance of 1.5.

T5 to T7, T9, T11 and T13 to T24 as before. T10 and T12 are reported. New:

| Test | Data | Read-out | Pass |
| --- | --- | --- | --- |
| **T25** | ApoE−/− on chow, collar: 40,000 ± 53,000 µm² at week 6 (von der Thüsen 2001) | Intima upstream, 731 mg/dl, day 42 | 20,000 to 80,000 µm² |

T25 is a wide test, because the data are. It is there to catch a supply that runs away.

Reported, not scored:

- LDLr−/− on Western diet at week 6 (59,000 µm²), a known failure of M1.
- Lipid gained per day at day 56 over day 1. In pigeons the susceptible site rose about 6
  times more than plasma did (30 against 5; Schwenke and St Clair 1992).
- Entry cut by 30% from day 28: change of the intima at day 56. Muñiz-Anquela 2026 saw
  none, in another artery and later.

**A run explains the acceleration** if its calibration values are within a factor of 1.5
and it passes all scored tests.

## Predictions

- **P-03-37.** M1p or M1h lowers the misfit in every pair, against no supply rule.
- **P-03-38.** M1h alone leaves lipid at day 56 too low: it fails the lipid half of T16 in
  every fit.
- **P-03-39.** M1p passes the lipid half of T16 in at least half of its fits.
- **P-03-40.** With M1p and M1h together, at least half of the fits overshoot: lipid at day 56 more than 1.5
  times the observed, or T21 or T25 failed.
- **P-03-41.** T24 passes in every fit, by a clear margin (LDLr−/− on chow below 3,000 µm²).
- **P-03-42.** M12e passes T23 more often than M13e, and its best misfit is within 20% of
  that of M13e.
- **P-03-43.** Actin at day 56 stays too low in most fits, so no run explains the
  acceleration.
- **P-03-44.** M1s lowers the misfit against no supply rule in at least 9 of its 12 pairs, and
  passes the lipid half of T16 in at least half of its fits. If it does as well as M1p, the
  model cannot tell the two apart, and only the experiment below can.

## What would change our mind

If M1p fails T25 or T21 wherever it passes T16, entry must depend on something that stops,
such as the state of the endothelium rather than the number of macrophages. If neither rule
is needed once M12e is on, the shortage was of cells to hold lipid, not of lipid. If a
measurement in mouse lesions shows entry unchanged, M1p falls.

**Data that would decide it.** Labelled LDL at 1 h and 18 h in the collared carotid at weeks
4 and 8, lesion against the wall beside it: the experiment of Steffensen 2015, repeated once
the lesion is there. Lowering LDL for a week in half of the mice, as Lewis 2023 did, would
separate M1p from M1s.

## Reading

Full text: Lewis 2023 (Figs 1 to 3 and 6 seen; no supplement); Schwenke and Carew 1989, parts I and II (results, discussion, tables; Tables 3 to 5 of
part II as images) and 1988 (abstract and discussion); Muñiz-Anquela 2026 (Fig. 1; no
supplement). In part: Bratzler 1977
(https://doi.org/10.1016/0021-9150(77)90177-0), LDL across the normal rabbit wall, permeability about
2 × 10⁻⁸ cm/s, or 70 nl per cm² per h; Williams and Tabas 1995
(https://doi.org/10.1161/01.atv.15.5.551), retention speeds up as lesions make more of
what binds LDL; Borén 2020 (https://doi.org/10.1093/eurheartj/ehz962), consensus. Read and not
used: Boada 2021 (https://doi.org/10.3389/fbioe.2021.794676), particles made with LDL
protein gather in plaque through macrophages, no rates for LDL. Abstracts only, from PubMed:
Tozer and Carew 1997, Schwenke and St Clair 1992 and 1993, Nielsen 1992,
Kijani 2017.
