# Translation ledger: what each rule and test of milestone 0.3 rests on

Dated 30 December 2026, Marco Manca (drafted with Claude). It reads the repository as it stood at commit `4c11d8c`. Rows I4 and I8 were corrected on
1 January 2027, after Donners 2005 was read in full.

**Why this page.** An outside audit of 28 December 2026 showed that several rules and tests of milestone 0.3 do not say what
their sources say. The sources were sound; the translation into functions and tests was not. This ledger goes back, claim by
claim, to what each source measured. Nothing is repaired or planned here: it is the ground for the repair plan.

**How to read a row.** *In the model*: what the code or the test plan does now. *Measured*: animal, model, number of animals and
the quantity itself. *Follows*: the function or test the measurement supports. *Extrapolated*: what we add (species, artery,
genotype, shape of a curve). *Verdict*: keep, change, withdraw or open.

**Sections.** A to E: LDL in the wall, cholesterol, monocytes and inflammation, smooth muscle, the vessel. G to I: endothelium
and macrophages; smooth muscle, matrix and the lipid stain; flow, geometry and calibration. The letter F is skipped, because
F1 to F5 name cell fates in the repository. The findings are gathered in "What the ledger shows", after section I.

**How far the sources were read.** Stated in each row. "Passages" means the abstract and the paragraphs on the question at
hand. Figures were looked at only where a row says so.

## Summary

| # | Rule or test | Verdict |
| --- | --- | --- |
| A1 | Low shear raises the entry of LDL (M1) | Change: low shear does not change entry in normal mice; high cholesterol does (A4) |
| A2 | Low shear raises the holding of LDL (M1r) | Change: it was coded as entry; the sources measured a binding capacity, which can fill |
| A3 | LDL turns over in 20 hours (assumed rate) | Change: measured in hours for most of it, in days for what is held |
| A4 | Entry rises with the lesion (M1p) | Keep; the mouse arch gives 4 to 5 times within 3.5 weeks, before plaques |
| A5 | Holding rises with the lesion (M1h) | Keep as switch, as added capacity; mouse plaques are not saturated |
| A6 | How much of the entering LDL feeds the lesion | Open: measured mouse entry is a tenth of what the lipid stain seems to need |
| A7 | Where LDL is held, and the part of smooth muscle | Open: the media holds LDL too, and smooth muscle changes how much |
| A8 | A limit on holding, lost with the lesion (M1s) | Keep as switch; its 440 mg/dl is our computation, not a number of the paper |
| B1 | Cholesterol threshold (449 mg/dl) | Open: a level between 262 and 731; its mechanism is not known |
| B2 | Lesion size follows cholesterol (T25) | Withdraw as a scored test |
| C1 | Blood monocytes double monthly (M9) | Change: ApoE−/− mice only |
| C2 | Inflammasome blocked (T26) | Withdraw as a test of smooth muscle; it tests recruitment |
| C3 | Inflammation drives smooth muscle (M11i) | Keep as hypothesis; the function is ours |
| D1 | Smooth muscle growth rate and number of clones | Change: both come from ligated arteries; the model holds ten times more cells than clones allow |
| D2 | Smooth muscle listens to plasma lipid (M11p) | Withdraw the formula; keep the idea as a loss of cells when lipid falls |
| D3 | Smooth muscle divides near the surface (M11s) | Keep as hypothesis; one mouse study, and a human study points elsewhere |
| D4 | How much of the collar lesion is smooth muscle | Open: the largest gap |
| E1 | Vessel size and histological areas (T1, T2, T27) | Change: compare ratios within a section; areas carry a factor of 1.3 to 2; T27 withdrawn |
| E2 | The outer wall is fixed | Change: the vessel widens as the lesion grows |
| E3 | Lumen inside the collar | Change (for 0.4.0): wall tissue is lost in the 3D volume |
| E4 | Ding's ultrasound diameter as the lumen | Keep as the vessel's width in life; not the open lumen once a lesion is there |
| G1 | Shear sensing by the endothelium (M0) | Change: the lag of one day rests on a misread group; the response to shear is an assumption |
| G2 | Monocyte supply follows plasma cholesterol (B2) | Keep as assumption: the direction is measured, the straight line is not |
| G3 | Sizes and times of the cells (B3, B4) | Keep, flagged: all assumptions, sources still needed |
| G4 | Macrophages bring in more monocytes (M7, M7s, M7f) | Keep the step and the capped form; the straight line (M7) is least supported |
| G5 | Macrophages divide in the lesion (M8, M8f) | Change: the fitted rate is above every measured one |
| G6 | Only some macrophages recruit or divide (M10) | Change the stated basis: the source says edge of the lesion, not depth |
| G7 | Macrophages are lost (F1, F1s) | Keep: 0.04 to 0.09 per day has two supports; the rise with plaque size is ours |
| G8 | Where new macrophages come from (T5, T7, T14) | Keep as transfer tests; the mapping of stages onto days is ours |
| G9 | Half the monocytes (T6) | Keep; the band should come from the uncertainty, not from the means |
| G10 | Macrophage number between days 28 and 56 (T9) | Withdraw for the collar: it contradicts the collar's own data |
| G11 | Division falls, entry rises with the lesion (T10, T11, T12) | T10, T12: keep as weak tests. T11: change, it reads a count per aorta as a rate per ring |
| G12 | Macrophage stain at day 56 (T13) | Change: test the share of the intima, not the area |
| H1 | How smooth muscle enters the intima (M11, triggers a to d) | Change: a and c are refuted upstream; b and d stay as hypotheses |
| H2 | Smooth muscle loses actin and takes up lipid (M12, M12a, M12e) | Keep as hypotheses: directions measured elsewhere, every rate fitted |
| H3 | Matrix made, broken down, made early (M13, M13d, M13e) | Keep M13 and M13d, with the derivation labelled; M13e stands in for a filler not identified |
| H4 | Matrix holds LDL (M13r) | Keep as switch; it belongs to the bound pool of A2 |
| H5 | Crystals at the endothelium (M2c) | Keep off: culture only, not re-read |
| H6 | Read-out of the lipid stain, and calibration on Ding's stains | Keep the read-out as a declared unknown; calibrate on shares, not areas |
| H7 | Composition tests (T16, T17, T18, T20) | T16: change to shares. The others: transfer tests from other arteries or species |
| H8 | Matrix tests (T19, T23) | Keep as weak tests; T19 should be run as measured, with the collar removed |
| H9 | Tests on size and place (T15, T21, T22, T24) | T15: change to the share of the vessel filled. T21, T22, T24: keep |
| I1 | The lesion narrows the lumen and flow follows (M6) | Change: the one measured course runs the other way; flow is not set by the plaque alone |
| I2 | Flow imposed as measured (M6b) | Keep as a sensitivity run: another device, and the collar's own velocities stay level |
| I3 | Shear upstream after placement (0.38 of normal) | Open: it is the fall of the peak velocity; the mean is not reported |
| I4 | Stenosis and lumen in other laboratories (T1, T2) | Change: both return as ratios, and three studies from two laboratories then lie on one course |
| I5 | Shear over time (T3) | Change: test the collar against the collar's own table; the cast is a transfer |
| I6 | Pattern along the vessel (T4) | Keep as a transfer test; record what it shows: lesions do not sit where shear is lowest |
| I7 | Stages within one run (T8) | Keep as a report; its thresholds are illustrative or human |
| I8 | What the fits aim at, and with what weight | Change: ratios in place of areas, and weights that follow the spread of the data |

## A. LDL in the wall

### A1. Low shear raises the entry of LDL (M1)
- **In the model.** Permeability rises 2.5 times in cells under low shear, one day after the collar, and entry is multiplied by
  shear to the power −1/3. Both are marked as assumptions in the code.
- **Measured.**
  - Ding 2010 (https://doi.org/10.1152/ajpheart.00308.2009): ApoE−/− mice on high-fat diet, 8 per group. A small protein
    (horseradish peroxidase), 10 minutes after injection, at days 2 and 7, judged by eye: it stained the wall upstream of and
    inside the collar and not in controls. The endothelium was damaged (broken vWF staining, platelets on electron microscopy).
  - von der Thüsen 2001 (https://doi.org/10.1161/01.CIR.103.8.1164): 3 mice per group; endothelium intact by vWF at all
    three sites.
  - Steffensen 2015 (https://doi.org/10.1161/ATVBAHA.115.305874): C57BL/6 mice with normal cholesterol, collar for 2 weeks.
    LDL in the wall 1 hour after infusion did not differ between constrictive and non-constrictive collars (5 and 4 mice).
  - Schwenke and Carew 1989, part II (https://doi.org/10.1161/01.atv.9.6.908): rabbits, 4 or 5 per group. Permeability to
    LDL did not change during 16 days of cholesterol feeding at any site.
  - Lewis 2023 (https://doi.org/10.1161/ATVBAHA.122.318573), wild-type mice made hypercholesterolaemic (described in A2): in the
    aortic arch, entry at 1 hour was 4 to 5 times that of normal mice after 3.5 weeks.
- **Follows.** No number for LDL entry upstream of the collar. Low shear by itself did not change the entry of LDL in normal
  mice. High cholesterol did, within weeks, in the mouse arch: that is the subject of A4.
- **Extrapolated.** From a small protein to LDL; from one laboratory's damaged endothelium to the model.
- **Verdict.** Change. M1 stays a switch, but the factor is unknown and its default for LDL should be 1. The power −1/3 has no
  source and can go.
- **Would decide it.** LDL in the wall 1 hour after infusion in ApoE−/− mice on Western diet, with and without a collar.
- **Read.** Ding: methods, tables and the passages on permeability. Von der Thüsen: methods and results. Steffensen: results,
  legends and methods, Figures 5 and 7 seen. Schwenke and Carew: abstract, tables 4 and 5 seen.

### A2. Low shear raises the holding of LDL (M1r)
- **In the model.** Entry × [1 + 2.45 R(t) u], with R = 0.37 on day 1 and 1 on day 14. Removal is not touched. So the rule
  called "retention" raises entry.
- **Measured.** Steffensen 2015, female C57BL/6 mice with normal cholesterol, 8 weeks old. Collars 1.5 mm long, 0.31 mm
  wide inside (constrictive) or 0.50 mm (non-constrictive). Each mouse received 500 µg of labelled human LDL protein.
  - 18 hours after infusion, when plasma was cleared, LDL was held upstream of constrictive collars and not of
    non-constrictive ones (7 and 5 mice in whole arteries; 5 and 5 in sections).
  - What was counted: in whole arteries, the signal above background summed over the 1 mm upstream of the collar; in
    sections, one every 100 µm from the collar edge to 500 µm upstream, after subtracting autofluorescence.
  - Read from Figure 5N, in relative units: at 1 hour about 0.03 and 0.05 (medians, both near zero); at 18 hours 0.2 to 2.5
    (median 0.8) with constriction and 0 in all five mice without.
  - After 5 hours of collar the wall held one third of what it held after 2 weeks: 0.1 to 0.5 (median 0.3, 4 mice)
    against 0.55 to 1.6 (median 0.8, 3 mice), read from Figure 7B. None in 4 mice without constriction.
  - The LDL lay in the media and in the intima. HDL was held too. Genes of synthetic smooth muscle, of proteoglycan cores and
    of their sugar chains were up.
- **Measured in mice with high cholesterol.** Lewis 2023 (https://doi.org/10.1161/ATVBAHA.122.318573), from the same group. Wild-type
  C57BL/6J males given a PCSK9 virus and a cholesterol diet: plasma LDL cholesterol 13 mmol/l after 1 week and 17 to
  28 mmol/l (about 650 to 1,100 mg/dl) from week 2 to week 12. Controls had the same and an antisense that kept LDL near
  1 mmol/l, so both cleared the labelled LDL alike. Aortic arch; labelled human LDL at 1 hour (entry) and 18 hours (held).
  - After 3 days of high LDL the arch held as much labelled LDL as in normal mice (5 and 5 mice).
  - After 3.5 weeks it held about a third as much (7 to 9 per group), although entry was 4 to 5 times higher. Over 1, 2 and
    4 weeks entry rose and the amount held did not.
  - The loss was in the central zone of the inner curvature, which was full of the mouse's own LDL (4 and 4 mice). It stayed
    when plasma LDL was lowered 3 days before the test (9 and 5). The border zones went on holding LDL, and macrophages
    gathered there first.
  - In plaques at 12 weeks the amount held did not rise when plasma LDL was lowered for a week. Beside the plaques it did
    (9 and 9 mice).
- **Follows.** Disturbed flow gives the wall a *capacity to bind*, absent in the healthy wall, about a third present within a
  day and growing over two weeks. Entry is the same. The healthy wall holds nothing measurable, so there is no ratio to the
  healthy wall, and the 3.45 of the model (a leftover of M1) has no source. With high cholesterol the capacity is finite:
  it fills within weeks where no cells clear it, and it is not exhausted in plaques. The amount held, not the amount
  entering, limits accumulation.
- **Extrapolated.** From the aortic arch to the collared carotid; to ApoE−/− mice on Western diet; to the intima alone; the
  straight line between two time points.
- **Verdict.** Change. Holding should be a bound pool with a capacity that follows R(t), not a factor on entry. The pool
  must count the sites already taken, and cells that take up LDL free them.
- **Tests it gives.** Steffensen's assay: equal content at 1 hour, more at 18 hours upstream only, a third of it after
  5 hours of collar. Lewis's assay: after 3.5 weeks of high LDL, a third as much labelled LDL held as in normal mice, with
  entry 4 to 5 times higher.
- **Read.** Results, legends and the Materials and Methods, which are pages 9 to 11 of the file on hand; Figures 5 and 7
  seen. The paper does not say how the "relative units" were scaled, and gives no amount of LDL per area of wall. Lewis:
  whole text; Figures 1, 2 and 6 seen; its supplement is not on file, and it gives no amount per area either.

### A3. How long LDL stays in the wall
- **In the model.** One pool, removed at 0.05 per hour when content is low (20 hours), and not at all above the threshold.
  The rate is an assumption.
- **Measured.**
  - Schwenke and Carew 1989, part II, rabbit aorta, 3 to 5 per site: efflux 0.11 to 0.67 per hour, breakdown 0.02 to 0.15 per
    hour. Mean stay 1.3 to 3.8 hours in resistant sites; 4.5 to 9.0 in the arch; 2.7 rising to 8.0 at abdominal branches after
    16 days of cholesterol.
  - Tozer and Carew 1997 (https://doi.org/10.1161/01.res.80.2.208), rabbit: before lesions the stay was the same in prone
    and resistant sites; with early fatty streaks it rose from 4 to 45 hours, and beyond 25 times after 21 days.
  - Nordestgaard 1995 (https://doi.org/10.1161/01.atv.15.4.534), rabbit: of the LDL present 3 hours after injection,
    0.6% per hour was lost from non-lesioned arches (2 rabbits) and 1.8% from lesioned ones (4 rabbits). HDL 11 to 15%,
    albumin 26%.
  - Bartels 2015 (https://doi.org/10.1161/CIRCRESAHA.115.307182), LDLr−/− mice with lesions: of 24 to 34 nl per cm² per hour
    entering, 0.7 to 1.7 were broken down in the wall.
- **Follows.** Two time scales. Most of what enters leaves again within hours. What is held stays for days. One pool with one
  rate cannot do both.
- **Extrapolated.** Rabbit aorta to mouse carotid.
- **Verdict.** Change: two pools, free and bound, with rates taken from these ranges.
- **Read.** Tozer and Carew: abstract only (the publisher's site refused the automatic fetch). Nordestgaard: abstract and
  the validation passage. Bartels: results text; figures and supplement not seen.

### A4. Entry rises with the lesion (M1p)
- **In the model.** Entry × (1 + 4 f), five times in a full lesion.
- **Measured.**
  - Schwenke and St Clair 1993 (https://doi.org/10.1161/01.atv.13.9.1368), pigeons, 9 and 7: without lesions, the uptake in
    1 hour was not higher at the prone site (35 against 90 nl per hour per cm² near the heart) and did not rise with
    cholesterol. Lesions took up 5 times the wall beside them, and 4 to 26 times after cholesterol feeding (175 ± 45 and
    823 ± 241 nl per hour per cm²).
  - Bartels 2015, mouse: entry into lesioned aorta fell by half one week after cholesterol was lowered by 90%. A tracer of the
    size of albumin did not change.
  - Lewis 2023, mouse aortic arch (A2): entry of labelled LDL was 4 to 5 times that of normal mice after 3.5 weeks of high
    LDL, before any plaque. It rose about 2.5 times between week 1 and week 2 and about 4 times by week 4 (read from
    Figure 2I). The rise was in the border zones, where macrophages gathered; the central zone did not change.
- **Follows.** Entry rises once macrophages gather, before a plaque is visible, and in the mouse it follows plasma
  cholesterol. The model's "5" came from the pigeon's natural lesion; the mouse arch gives 4 to 5 at 3.5 weeks.
- **Extrapolated.** Aorta to carotid; the shape 1 + 4 f.
- **Verdict.** Keep. The rise should come with the first macrophages and not only with a full lesion. The value in the
  collared carotid is not measured; late lesions may reach more (4 to 26 in the pigeon).
- **Read.** Schwenke and St Clair 1993: abstract and discussion passages. Lewis: as in A2.

### A5. Holding rises with the lesion (M1h)
- **In the model.** Off. Removal × (1 − 0.96 f).
- **Measured.** Tozer and Carew 1997 (above): 10 times longer after 16 days, over 25 times after 21 days. Against it:
  Nordestgaard 1995 found no slower loss from lesioned arches, in very few animals. Lewis 2023: mouse plaques at 12 weeks
  were not saturated at more than 20 mmol/l of LDL cholesterol, while the wall beside them was (A2).
- **Verdict.** Keep as a switch, in another form: the lesion adds capacity to hold, where the model slows removal. The full
  text of Tozer and Carew is still needed for the size.

### A6. How much of the entering LDL feeds the lesion
- **In the model.** After week 4 the cells take all the LDL that enters.
- **Measured and computed.**
  - The lipid stain of Ding 2010 grows by 1,800 µm² of section per day. If the stain were pure lipid, that is up to 108 µg
    per cm² per day (computed).
  - Entry into lesioned mouse aorta (Bartels 2015): 24 to 34 nl per cm² per hour. At Ding's 1,005 mg/dl that is 6 to 8 µg of
    cholesterol per cm² per day if all of it were kept, and 0.2 to 0.4 µg for the part broken down (computed).
  - Pigeon lesions held 21 ± 10 µg of LDL cholesterol per cm² per day (Schwenke and St Clair 1992,
    https://doi.org/10.1161/01.atv.12.4.446).
- **Follows.** Either the collared segment takes in more than ten times what a lesioned mouse aorta does, or most of the stained
  area is not lipid. Areas on sections overstate areas in life by 1.3 to 2 times (E1), which lowers the need to 54 to 83 µg
  and leaves the gap. Lewis 2023 adds that only part of what enters is held, which widens it again.
- **Verdict.** Open. It decides how large M1p must be.
- **Would decide it.** The cholesterol content of collar lesions, or the lipid mass per stained area.

### A7. Where LDL is held, and the part of smooth muscle
- **In the model.** LDL is held in the intima only, and the state of smooth muscle does not change how much is held.
- **Measured.**
  - Steffensen 2015 (A2): in normal mice the held LDL lay in the media and in the intima, and genes of synthetic smooth
    muscle and of proteoglycans were up.
  - Hamczyk 2018 (https://doi.org/10.1161/CIRCULATIONAHA.117.030856): male ApoE−/− mice making progerin everywhere, or in smooth
    muscle only. The media lost smooth muscle cells and took up lipid where there was no plaque. Labelled LDL held at
    20 hours (15 µg per g of body weight; 16 weeks old, on chow) covered about 3 times more of the arch than in controls,
    and 4 and about 10 times more of the thoracic aorta (8 and 6 mice per group; read from Figure 5). It lay in the
    media. With progerin in smooth muscle only, after 8 weeks of high-fat diet, the thoracic aorta carried 4.4 times more
    lesion, and the necrotic core was 30% of the plaque against 6% (5 per group). Progerin in macrophages only did not
    change the lesion burden.
- **Follows.** In the mouse the media holds LDL, and the state of its smooth muscle changes how much. Lesions can be made
  worse from the media alone.
- **Extrapolated.** From a model of progeria, where smooth muscle cells die, to ordinary lesions.
- **Verdict.** Open. The repair plan must say whether the bound pool spans media and intima, and whether smooth muscle sets
  its capacity.
- **Read.** Hamczyk: whole text and the text of the supplement; Figure 5 seen. Eight movie files arrived, which are three
  distinct movies; one still of each seen.

### A8. A limit on holding, lost with the lesion (M1s)
- **In the model.** A switch, off by default: before the lesion, cholesterol C counts as C (1 + 449/440) / (1 + C/440); in the
  lesion as C. The code labels the 440 mg/dl "Lewis 2023".
- **Measured.** Lewis 2023, plaques at 12 weeks (A2): beside the plaque the labelled LDL held covered about 200 µm² at
  31 mmol/l and about 650 µm² after LDL was lowered to about 2 mmol/l (9 and 9 mice, p = 0.009). In the plaque: 2,300 and
  2,500, no difference (Figure 6 seen).
- **Follows.** That the limit is lost in the plaque is measured. The 440 mg/dl (11 mmol/l) is our computation from the two
  means beside the plaque, on the assumption that labelled and own LDL share the same sites at equilibrium. The paper gives
  no such number. It measures LDL cholesterol where the model counts total cholesterol, and it shows that sites take weeks to
  fill: after 3 days none was full.
- **Verdict.** Keep as a switch. Label 440 as derived, in the code as the register already does. A bound pool that counts
  its sites (A2) would replace this rule.
- **Read.** Lewis: as in A2. The test plan of the sixth part already lists the two findings that speak against the rule.

## B. Cholesterol

### B1. The threshold
- **In the model.** Lipid accumulates upstream above 449 mg/dl. The value is 1,550 / 3.45, and any value between 262 and 731
  fits equally (`docs/identifiability.md`). Its mechanism is a removal that saturates.
- **Measured.**
  - von der Thüsen 2001, 3 mice per group, collar for 6 weeks: no lesion in LDLr−/− mice on chow (262 mg/dl); none in
    ApoE*3Leiden mice after 6 months (230 mg/dl); 40,000 ± 53,000 µm² in ApoE−/− on chow (731 mg/dl); 146,000 ± 50,000 on
    Western diet (1,127 mg/dl).
  - Kolodgie 1996 (https://doi.org/10.1161/01.atv.16.12.1454), 70 rabbits on five diets, 31 weeks: lesions were minimal below an
    exposure of about 5,000 mg/dl × weeks and grew with exposure above it.
  - Lardenoye 2000 (https://doi.org/10.1161/01.RES.87.3.248), ApoE*3Leiden mice, femoral cuff, 9 per group, 14 days: intima
    1, 2.3 and 7.8 at 2.3, 13 and 32 mmol/l (89, 503 and 1,238 mg/dl). No foam cells on chow; foam cells from day 3 at the highest
    level.
- **Follows.** In the collar, nothing happens below some level between 262 and 731 mg/dl, for up to 6 months. The rabbit's
  exposure number does not carry over: Ding's mice have lesions at about 2,000 mg/dl × weeks after the collar, and ApoE*3Leiden
  mice have none at 6,000. The kinetic studies of A3 show no saturation of removal that would make a sharp threshold.
  A candidate mechanism from Lewis 2023: in wild-type mice at 17 to 28 mmol/l of LDL cholesterol (7 per time point), the
  mouse's own LDL had accumulated in the arch at 2 weeks and the intima was not larger before 6 weeks. Plaques came first
  where LDL went on being held and macrophages gathered, and weeks later where the binding sites had filled. Whether that
  gives a threshold in plasma cholesterol is not shown.
- **Verdict.** Open. Keep the threshold as a measured range, not as an output of saturating removal.
- **Read.** Kolodgie: abstract and the passage on the threshold. Lardenoye: abstract and results passages.

### B2. Lesion size follows cholesterol (T25)
- **In the model.** Scored test: intima at 731 mg/dl between 20,000 and 80,000 µm² at week 6.
- **Measured.** von der Thüsen 2001: 3 mice per group; the authors call the chow lesions "considerably but not significantly
  smaller". By our arithmetic the two diets differ with p of about 0.06.
- **Follows.** The data do not carry a pass band. They allow one sentence: lesions on chow are probably smaller.
- **Verdict.** Withdraw as a scored test; report the value. Lardenoye 2000 gives a graded response with 9 mice per group, in
  another artery and another mouse: a transfer test to plan, not a calibration.

## C. Monocytes and inflammation

### C1. Blood monocytes double monthly (M9)
- **In the model.** Monocytes in blood rise in every group on Western diet, LDLr−/− included.
- **Measured.** Swirski 2007 (https://doi.org/10.1172/JCI29950): ApoE−/− mice, doubling in 33 to 38 days (read on an earlier
  day). Murphy 2011 (https://doi.org/10.1172/JCI57559), 6 to 8 per group: LDLr−/− mice had no significant monocytosis after
  10 weeks of Western diet and a modest one after 20, although their cholesterol was higher.
- **Verdict.** Change: ApoE−/− only. The LDLr−/− group of the calibration is affected.
- **Read.** Murphy: the passages on LDLr−/− mice.

### C2. Inflammasome blocked (T26)
- **In the model.** Scored test of M11i: with the signal to smooth muscle at zero, the intima should be 0.2 to 0.9 of control.
- **Measured.** van der Heijden 2017 (https://doi.org/10.1161/ATVBAHA.117.309575): ApoE−/− mice, Western diet, collar,
  MCC950 three times a week for 4 weeks from collar placement.
  - Plaque at its widest 116,000 → 88,000 µm²; on average 71,000 → 52,000.
  - Macrophage area 46,400 → 26,800 µm²; share 39.0 → 29.8%.
  - Collagen and necrotic core shares unchanged. Smooth muscle was not measured.
  - VCAM-1 and ICAM-1 down in the artery, MCP-1 unchanged; blood neutrophils −43%, monocytes unchanged.
- **Follows.** The loss of plaque (19,000 µm² on average) is about the loss of macrophage area (19,600). The paper tests
  monocyte recruitment through adhesion, not smooth muscle.
- **Verdict.** Withdraw as a test of M11i. It returns as a test of recruitment when a rule links IL-1 to adhesion (planned
  for 0.5.0): macrophage area down by about 40%, plaque by about 25%.
- **Read.** The whole text; figures and supplement (group sizes) not seen.

### C3. Inflammation drives smooth muscle (M11i)
- **In the model.** Planned: growth of smooth muscle × f, with f = 1 − exp(−X) and X the macrophages of the lesion.
- **Measured.** Without the IL-1 receptor on smooth muscle, plaques were over 60% smaller and almost without smooth muscle
  (Gomez 2018, https://doi.org/10.1038/s41591-018-0124-5; read on an earlier day). With NF-κB blocked in smooth muscle only,
  the neointima after carotid ligation was much smaller and fewer medial cells carried Ki67 on day 7, 5 mice per group
  (Yoshida 2013, https://doi.org/10.1161/JAHA.113.000230). Losing the inflammasome alone did not change plaques (Menu 2011,
  https://doi.org/10.1038/cddis.2011.18).
- **Follows.** Smooth muscle needs this signalling to accumulate, in plaque and after injury. None of these papers shows that
  the signal is proportional to the number of macrophages.
- **Verdict.** Keep as hypothesis. The function f is ours, and no measurement in the collar can test it yet.
- **Read.** Yoshida: abstract and the passage on proliferation.

## D. Smooth muscle

### D1. Growth rate and number of clones
- **In the model.** Growth 0.14 or 0.22 per day up to a fitted limit; founders fitted. Fits ask for 26 to 374 founders per mm
  against 2.7 measured.
- **Measured.**
  - Chappell 2016 (https://doi.org/10.1161/CIRCRESAHA.116.309799): carotid *ligation*, 28 days: patches of 48 to over
    7,000 cells, median 435; mostly 2 to 7 patches per animal.
  - Worssam 2023 (https://doi.org/10.1093/cvr/cvac138): after ligation, neointima was rare before day 10 and present in
    15 of 16 animals from day 12; fewer than 5% of smooth-muscle-derived cells carried the Ki67 reporter at any time. In
    ApoE−/− plaques (6.5 to 15 weeks of diet) only some lesions held smooth muscle, more with time, and over 40% of those held
    a single clone.
  - Misra 2018 (https://doi.org/10.1038/s41467-018-04447-7): 80, 458 and 936 smooth-muscle-derived cells per plaque
    section at 6, 12 and 16 weeks, aortic root: 0.04 then 0.03 per day (read on an earlier day).
  - Late plaques: Ki67 in 0.4% of smooth-muscle-derived cells without actin (Carramolino 2024,
    https://doi.org/10.1038/s44161-023-00412-w). Human carotid plaques: 0.49 ± 1.05% of cells, mostly macrophages
    (Brandl 1997, https://doi.org/10.1161/01.cir.96.10.3360, abstract).
- **Follows.** Few founders is solid, in injury and in plaque. The rate 0.14 to 0.32 per day belongs to ligation. In plaques
  the net rate is about 0.03 per day. The best fit holds about 16,000 smooth-muscle-derived cells per mm on day 28 (6.6 per
  endothelial cell); 2.7 clones of median size give about 1,200.
- **Verdict.** Change. The misfit on founders is real and is a fault of the model's composition (D4), not of the clone counts.
- **Read.** Chappell: text. Worssam: abstract and results passages; figures not seen.

### D2. Smooth muscle listens to plasma lipid (M11p)
- **In the model.** Planned: growth × (C − 449) / (1,005 − 449). It is negative below 449 mg/dl, and 449 is not identified.
- **Measured.**
  - For: when lipoproteins were lowered, smooth-muscle-derived cells without actin fell from about 690 to 320 per section in
    12 weeks and stopped dividing (Carramolino 2024).
  - Against a growth that needs cholesterol: in the rabbit collar a high-cholesterol diet did not change proliferation, only
    lipid (Booth 1989, https://doi.org/10.1016/0021-9150(89)90109-3); in the mouse cuff the intima on chow was smooth muscle,
    two to four cells thick, without foam cells (Lardenoye 2000). Both lesions lie inside the device.
- **Follows.** Two responses. The response to the device does not need cholesterol. In the plaque, cells without actin need
  lipid to persist.
- **Verdict.** Withdraw the formula. Keep the idea as a loss of cells when lipid falls (about 0.01 per day, derived from
  Carramolino 2024), to be planned.
- **Read.** Booth: summary only.

### D3. Smooth muscle divides near the surface (M11s)
- **Measured.** Mouse aortic root: cells of the cap divided about five times more than deeper ones (Misra 2018). Human carotid
  plaques: little proliferation where actin is dense, most in macrophage-rich central regions (Brandl 1997, abstract).
- **Verdict.** Keep as hypothesis, marked as resting on one mouse study with a human study pointing elsewhere.

### D4. How much of the collar lesion is smooth muscle
- **In the model.** On day 28 the best fit holds 6.6 smooth-muscle-derived cells and 2.5 macrophages per endothelial cell:
  about 70% smooth muscle by number. This follows Wang 2019 (aortic arch, foam cells).
- **Measured in collar or cast lesions upstream.**
  - von der Thüsen 2001: most cells were macrophages; actin stayed in the media in early lesions and appeared in the cap at
    6 weeks.
  - Ding 2010: actin 7% of the intima on day 14 (later values read on an earlier day: 14 to 16%).
  - Cheng 2006 (https://doi.org/10.1161/CIRCULATIONAHA.105.590018), shear-lowering cast, 9 weeks, 5 animals: smooth muscle
    1.9 ± 1.6% of the intima upstream against 26.3 ± 9.7% downstream; lipid 15.8%, collagen 15.3%.
- **Measured elsewhere in ApoE−/− mice.** Aortic root after 8 weeks of high-fat diet, 5 mice per group (Hamczyk 2018,
  supplement, table II): actin covered 3.3 ± 1.1 and 4.8 ± 1.0% of the plaque in the two control strains, and 8 to 14% of
  the 6 µm under the endothelium.
- **Follows.** The collar's own data describe a lesion rich in macrophages and poor in actin. Plaques poor in actin are not
  peculiar to the collar. Whether the unstained four
  fifths of Ding's early intima are smooth-muscle-derived cells without actin, matrix, or something else is not known. No
  lineage tracing exists in the collar model, to our knowledge.
- **Verdict.** Open, and the largest gap: the model's composition comes from another artery.
- **Would decide it.** Lineage tracing, or CD68, actin and a nuclear count on the same collar sections at weeks 2 and 4.

## E. The vessel

### E1. Vessel size and histological areas
- **In the model.** One vessel for every study: lumen radius 250 µm (Ding's ultrasound), compared directly with areas measured
  on sections.
- **Measured in the studies we use.**
  - Ding 2010, sections fixed at 100 mmHg: vessel 204, 206, 259; media 38, 60, 84; intima 21, 75, 171 (10³ µm², days 14, 28,
    56; Table 3 seen). The lumen left is 145, 71 and 4, so diameters of 0.43, 0.30 and 0.07 mm. The text says the artery was
    almost totally occluded on day 56.
  - Ding 2010, inside the collar: the sections show a vessel of 103, 92 and 96 ×10³ µm². The collar's bore is 0.30 mm, which
    is 71 ×10³ µm².
  - von der Thüsen 2001: outer diameter 0.36 mm at 80 mmHg.
  - Control mouse carotids tested outside the body: at rest 394 ± 8 µm wide with a wall of 94 ± 4 µm; at systolic pressure
    647 ± 9 µm wide with a wall of 26 ± 1 µm, so a lumen of about 0.60 mm; stretched 1.72 times along their length in life
    (Bersi 2014, https://doi.org/10.1007/s10439-014-0988-6; table of dimensions read).
- **Measured on what fixation and sectioning do.**
  - Pig coronary arteries, 110 segments from 8 hearts, glutaraldehyde and plastic embedding (Choy 2005,
    https://doi.org/10.1007/s10439-005-4854-4): fixing under load changed the circumferences by about 1%, and processing by
    less than 3% (wall thickness by about 6%). Elastin was not fixed: once the load was removed, the lumen circumference
    fell by about 4% and the intima-media thickened by about 70% within 3 days.
  - Human coronary arteries, 61 segments from 12 autopsies (Siegel 1985, https://doi.org/10.1016/S0735-1097(85)80056-5):
    with little disease, fixation and processing left the wall area unchanged and reduced the lumen from 47.6 to 36.2% of
    the vessel. With more disease the wall shrank and the lumen did not (21.1 to 28.7%).
  - Pig eye tissue, 6 eyes (Tran 2017, https://doi.org/10.1038/s41598-017-12006-1): formalin and frozen sectioning changed
    sizes by about 1% on average and by 8% at most.
  - Mouse brain arteries fixed by perfusion at 50, 125 and 300 mmHg, 7 mice per group (Schwarzmaier 2022,
    https://doi.org/10.1016/j.jneumeth.2022.109493): the middle cerebral artery measured 129, about 150 and 166 µm.
- **Measured on life against section, in mouse carotids.**
  - FVB mice, perfusion-fixed, paraffin (Korshunov 2017, https://doi.org/10.1038/s41598-017-12321-7): lumen diameter
    0.23 mm on sections against 0.30 to 0.38 mm by ultrasound in sham arteries, and 0.32 against 0.38 to 0.40 mm after
    ligation. The same segment measured 4 mm in life and 2 mm in the stack of sections.
  - Collar plaques at 12 weeks, from the laboratory of Ding (Ni 2008,
    https://doi.org/10.1016/j.atherosclerosis.2007.07.039): 0.17 ± 0.03 mm² by ultrasound against 0.14 ± 0.04 on sections;
    thickness 0.28 against 0.24 mm.
  - A ratio of areas held up: percent stenosis by ultrasound and on sections differed by 5 ± 13 points in 10 arteries,
    r = 0.75 (Harmon 2012, https://doi.org/10.1371/journal.pone.0029944; Figure 4 seen).
- **Follows.** Each study's intima must be compared inside that study's own vessel. A closed lumen on day 56 is what Ding
  observed. Fixing and freezing themselves change sizes by a few per cent. Elastic recoil does more, once pressure is
  released and the artery is taken out: on sections the lumen is narrower, the wall thicker and the vessel shorter than in
  life. In mouse carotids the length halved, and Ding's sections inside the collar are 1.3 to 1.5 times larger than the
  collar's bore. So areas of intima and media on sections overstate the areas in life, probably by 1.3 to 2 times. Ratios
  within one section do not carry that factor: intima to media, the share of the space inside the internal elastic lamina
  that the intima fills, the share of a stain.
- **Extrapolated.** That the lesion shortens with the wall it is attached to. If tissue keeps its volume, every area then
  grows by the same factor, which is what makes ratios safe. The factor of 1.3 to 2 rests on one paraffin study, on the
  stretch of healthy carotids and on our arithmetic inside the collar. Ding does not say whether the collar was on during
  fixation.
- **Verdict.** Change. T27 is withdrawn. Compare the model with sections through ratios first. In Ding the intima fills 13,
  51 and 98% of the space inside the internal elastic lamina on days 14, 28 and 56 (computed from Table 3), and is 0.35, 2.0
  and 2.1 times the media. Absolute areas carry an unknown factor and are the weaker test; T1 and T2 can return in that
  form. The sentence "an eighth is open at day 56" in `docs/results-0.3-supply.md` is wrong.
- **Would decide it.** One mouse carotid measured under pressure and again on its frozen sections: lumen, wall thickness and
  length.
- **Read.** Choy: whole text, Figure 2 seen. Siegel: abstract only (PubMed). Tran: abstract and discussion, Figure 8 seen.
  Schwarzmaier: abstract and the results on diameter, Figure 2 seen (the value at 125 mmHg is read from it). Korshunov:
  introduction, methods and the paragraph comparing the two methods; its Table 1 only as extracted text. Ni: methods and
  results in text, figures not seen. Ding: Table 3 and Figure 3 seen.

### E2. The outer wall is fixed
- **Measured.**
  - On sections: upstream of the cast, the vessel's cross-section was about twice the control's at 9 weeks (214 ± 19%,
    Cheng 2006). In Ding 2010 the vessel area grew from 204,000 to 259,000 µm².
  - In life, by ultrasound in the same mice over time (Harmon 2012, Table 1): the area inside the internal elastic lamina
    went from 0.10 to 0.12 to 0.14 mm² at 0, 2 and 9 weeks with a cuff of 0.3 mm (7 mice), and from 0.08 to 0.10 to 0.16 mm²
    with a cast (10 mice). The lumen ended at 0.08 and 0.04 mm².
  - Collar plaques at 12 weeks: the vessel at the plaque was 1.03 to 1.19 times the vessel beside it (Ni 2008).
  - Ding's ultrasound diameter rose from 0.50 to 0.58 mm by day 28, which is 1.35 times in area (E4).
- **Verdict.** Change: the vessel widens as the lesion grows, which delays closure. A rule is needed, or the measured size
  over time: little at 2 weeks, 1.4 to 2 times at 9 weeks.

### E3. Lumen inside the collar
- **In the model (3D volume).** All radii are scaled, so the wall inside the collar loses 71% of its tissue; lumen 268 µm.
- **Follows.** With wall tissue kept, the lumen is 162 µm (adventitia inside the collar) to 247 µm (media and intima
  only). Ding's velocities give about 240 µm; the measured drop in flow needs about 175 µm (`docs/flow-and-mechanics.md`).
- **Verdict.** Change, before 0.4.0.

### E4. What Ding's ultrasound diameter is
- **In the model.** 250 µm, half of Ding's baseline diameter, is the lumen radius. The lumen left by the lesion is counted
  from it.
- **Measured.**
  - Ding 2010: a 40 MHz probe; the maximum lumen diameter in systole, in one long-axis view, at a point 1.0 mm upstream of
    the collar: 0.50 ± 0.01 mm at baseline, 0.52 ± 0.02 on day 14, 0.58 ± 0.03 on day 28 (8 mice per group). Lesions lay
    0.5 to 2.5 mm upstream. Where the measured sections were cut is not stated.
  - Ultrasound draws boundaries, not tissue. In human arteries the two lines of the wall were the lumen-intima and the
    media-adventitia boundaries, clear on the far wall only (Pignoli 1986, https://doi.org/10.1161/01.CIR.74.6.1399; 8 MHz).
  - A layer thinner than the pulse is drawn as thick as the pulse: about 0.2 mm too thick at 30 MHz from inside the vessel.
    Single layers did not match histology; intima plus media did. Elastic arteries such as the carotid show one layer
    (Finet 1994, Echocardiography 11(4), no DOI found; Gussenhoven 1989, https://doi.org/10.1016/0735-1097(89)90471-3).
  - Lipid is echo-poor, fibromuscular tissue gives soft echoes, dense collagen and calcium bright ones (Gussenhoven 1989;
    40 MHz, 11 human arteries).
  - Mouse carotid with Ding's instrument: before a lesion only the adventitia shows, as two bright lines. A plaque is a
    diffuse signal around a narrowed lumen. Long-axis views can misjudge a stenosis when the plaque is eccentric or the plane
    is off the axis, so cross-sections are preferred (Harmon 2012).
  - Collar plaques are eccentric: index 0.5 to 0.7, where 1 is a plaque on one side only (Ni 2008; 41 plaques).
  - In ligated mouse carotids, ultrasound did not detect at 2 weeks the wall thickening that histology showed
    (Korshunov 2017).
  - Plaque-free carotids in life: 0.46 ± 0.05 mm (Sangha 2020, https://doi.org/10.1063/1.5142728; ApoE−/− mice, 40 MHz);
    0.08 to 0.10 mm² in cross-section, so 0.32 to 0.36 mm (Harmon 2012; mice of 5 and 17 weeks).
- **Follows.** Ding's number is the widest systolic distance between the wall echoes in one plane at one point. The wall of a
  mouse carotid (26 µm in systole) is thinner than the pulse (about 30 µm), so it is the vessel that is measured, to within a
  few tens of µm. A soft lesion is echo-poor and eccentric: it can lie beside that plane, or inside it without changing
  where the widest distance is taken. The rise from 0.50 to 0.58 mm is the vessel widening (E2). The 0.30 mm of the sections
  on day 28 is another quantity: the diameter of a circle as large as the lumen left, after recoil.
- **Extrapolated.** How the calipers were placed on day 28 is not described. This reading rests on the definition in Ding's
  methods and on the other papers.
- **Verdict.** Keep 250 µm as the systolic radius of the vessel in life before a lesion. Do not use the ultrasound diameter
  as the open lumen once a lesion is there, and do not test closure against it. Laboratories differ by about a third on the
  plaque-free diameter itself (0.32 to 0.50 mm, at different ages), which bounds how well any absolute size is known.
- **Read.** Ding: methods, Tables 2 and 3, Figure 3 seen. Harmon: methods, results on stenosis, Table 1 and discussion;
  Figure 4 seen. Ni: as in E1. Pignoli, Gussenhoven, Finet: abstracts and the passages on layers, resolution and lumen;
  figures not seen. Sangha: abstract and the results on diameter and resolution. Rafailidis 2017
  (https://doi.org/10.1007/s40477-017-0239-4), a review of contrast ultrasound in patients, read in abstract: used only for
  the general point that echo-poor plaques are outlined better with contrast.

## G. Endothelium, monocytes and macrophages (second part)

### G1. Shear sensing by the endothelium (M0)
- **In the model.** The endothelium answers low shear after a lag of 24 hours and then with a time constant of 24 hours.
  The code marks both as calibrated on Ding 2010: no MCP-1 at day 1, 46% at day 2, 72% at day 7. How strongly it answers a
  given shear (half-way at 0.7 of normal shear, steepness 4) and how fast it returns (48 hours) are marked as assumptions.
- **Measured.** Ding 2010, 8 mice per group, upstream of the collar: MCP-1 stained 46% at day 2 and 72% at day 7 (read from
  the bars of Figure 5B on an earlier day), and little inside the collar. The "1-day group" is something else: its collar
  was removed after one day and the mice were killed 56 days after surgery. Of that group and of the controls the paper says
  "No MCP-1 protein expression was detected in the 1-day and control groups".
- **Follows.** There is no measurement one day after placement. The two points that remain fit a rise without lag, with a
  time constant of 2.1 days and a plateau near 75%, which is the estimate the register held before the lag was introduced.
  The 1-day group says something the model does not yet use: 55 days after shear returned there was no MCP-1 and no lesion.
- **Extrapolated.** The stained share is taken as the share of activated cells. One level of low shear was measured, so the
  curve between normal and low shear is ours.
- **Verdict.** Change. Remove the lag: two points fix two numbers and leave nothing to test. Keep the response to shear as an
  assumption and say so. Use the 1-day group as a test of return.
- **Read.** Ding: methods (the groups) and the results on MCP-1. Figure 5B not viewed again.

### G2. Monocyte supply follows plasma cholesterol (B2)
- **In the model.** Monocytes enter at a rate × adhesion × cholesterol / 1,127 mg/dl. So cholesterol acts twice, on the
  entry of LDL and on the supply of monocytes. The first test plan calls the straight line an assumption.
- **Measured.**
  - Labelled monocytes found in the aorta 5 days after injection, ApoE−/− mice: 395 ± 53 on high-cholesterol diet against
    314 ± 41 on chow at 20 weeks of age; 648 ± 81 against 503 ± 67 at 50 weeks (Swirski 2006,
    https://doi.org/10.1073/pnas.0604260103). In the older mice the count rose with serum cholesterol.
  - Entry into plaques per blood monocyte about 3 times higher on high-fat diet (Tacke 2007,
    https://doi.org/10.1172/JCI28549; 5 to 8 mice per point; from the register, not re-read for this ledger).
  - Blood monocytes rise with time on diet in ApoE−/− mice and not in LDLr−/− mice (row C1).
- **Follows.** More cholesterol, more entry: the direction is measured. A straight line through zero is not. Between the
  groups of von der Thüsen (262 and 1,127 mg/dl) this rule alone gives a factor of 4.3.
- **Verdict.** Keep as an assumption. It must be varied together with the threshold (B1), since both shape the response to
  cholesterol.

### G3. Sizes and times of the cells (B3, B4)
- **In the model.** A monocyte becomes a macrophage in 24 hours. Volumes: monocyte 520 µm³, macrophage 1,800, lipid in a full
  foam cell 3,600. One endothelial cell covers 640 µm². The uptake rate of macrophages could not be identified by the fits.
- **Measured.** Nothing: the register lists all of these as assumptions, with "sources needed".
- **Follows.** These numbers turn cells into areas, so every comparison of cell numbers with sections passes through them
  (rows D1 and G12).
- **Verdict.** Keep, flagged. Sources are still to be found.

### G4. Macrophages bring in more monocytes (M7, M7s, M7f)
- **In the model.** The drive for entry is adhesion + c7 × macrophages, with c7 fitted (5.6 to 21). M7s makes it a step above
  0.05 macrophages per 640 µm²; M7f lets it act only while lipid accumulates and counts at most 5 cells.
- **Measured.** No experiment measures entry against the number of macrophages present. Swirski 2006 comes closest:
  labelled monocytes per aorta rose in a straight line with the share of the surface covered by lesions (P = 0.0003), and
  the authors conclude that entry per area of lesion stays constant. Indirectly: in the mouse arch, the zones where
  macrophages gathered first were those where LDL entry rose (Lewis 2023, row A4); blocking the inflammasome in the collar
  model lowered adhesion molecules and the macrophage area by 42% (van der Heijden 2017, row C2).
- **Follows.** Entry grows because the lesion spreads over more surface, not because each patch of lesion draws more as
  it thickens. That speaks for the step (M7s) or the capped form (M7f), and against the straight line in macrophages (M7).
- **Verdict.** Keep M7s and M7f as hypotheses; M7 as written is the form the data least support. The numbers 0.05 and 5
  are assumptions. The inflammasome study of row C2 is a natural test.
- **Read.** Swirski: abstract and the passages on lesion area and cholesterol; figures not seen.

### G5. Macrophages divide in the lesion (M8, M8f)
- **In the model.** dX/dt = g × X, with g fitted at 0.14 to 0.18 per day, and no loss unless F1 is on.
- **Measured.**
  - Robbins 2013 (https://doi.org/10.1038/nm.3258), ApoE−/− mice on diet, whole aorta: 7.0% of macrophages in S, G2 or M
    (3 to 7 mice); 2.3 ± 0.4% labelled 2 hours after a pulse; renewal from all sources 0.04 to 0.09 per day, while the
    macrophage area of the root stayed the same over those 4 weeks.
  - Lindau 2016 (https://doi.org/10.1007/s00395-016-0535-8): Ki67 in about 7% of lesional macrophages.
  - Althagafi 2026 (https://doi.org/10.1161/CIRCRESAHA.126.328541): resident macrophages of the healthy intima divide at
    6 to 7% per day.
- **Follows.** Renewal of at most 0.09 per day is measured where loss balances it. A net 0.14 to 0.18 per day without loss
  is above every measurement. The register already calls it "not plausible alone".
- **Verdict.** Change. Bound the rate by the measurements, with loss made explicit (G7). If the fit then fails, that is a
  result.
- **Read.** Robbins: text, Figure 3 seen. Lindau: abstract and results passages. Althagafi: abstract and passages.

### G6. Only some macrophages recruit or divide (M10)
- **In the model.** Of X macrophages in a column, X K / (K + X) count. The rule is called a depth limit: only cells near the
  surface recruit or divide.
- **Measured.** Zhu 2009 (https://doi.org/10.1084/jem.20090866), LDLr−/− mice, intima seen from the lumen: in nascent
  lesions proliferation began at their periphery; 88 ± 4% of labelled nuclei lay at the lesion borders 2 hours after the
  pulse (register). Most dividing cells were dendritic cells. Swirski 2006: entry per area of lesion stayed constant (G4).
- **Follows.** The source puts dividing cells at the edge of young lesions, as seen from above. It does not put them in a
  layer under the surface. For entry, a cap per area of surface is what Swirski measured; for division it is not shown.
- **Extrapolated.** From edge to depth. The model's rings have no edge.
- **Verdict.** Change the stated basis; keep the rule as a hypothesis, a cap per area. In three dimensions an edge exists,
  and the measured pattern can become a test.
- **Read.** Zhu: for this ledger the abstract, according to PubMed; the 88% was read in the paper on an earlier day, per the
  register.

### G7. Macrophages are lost (F1, F1s)
- **In the model.** A constant loss rate (F1), or one that rises with the relative plaque area up to 0.40 (F1s). The lipid
  of a lost cell returns to the pool outside cells.
- **Measured.** Potteaux 2011 (https://doi.org/10.1172/JCI43802): ApoE−/− mice after 9 weeks of high-fat diet, aortic
  sinus, plaques made to regress by giving back apoE. Macrophage area fell by 72% in 4 weeks, significant only at week 4.
  Cells did not leave. Entry of monocytes was strongly inhibited from week 2, blood monocytes did not change, and the
  number of dying macrophages per section was the same as in controls (3 to 7 mice per group). Robbins 2013: all
  macrophages renewed in about 4 weeks at a constant burden.
- **Follows.** 0.045 per day from regression (computed), and 0.04 to 0.09 per day from the balance in Robbins: two
  independent supports for the same range.
- **Extrapolated.** From regression to growing lesions. The rise of the rate with plaque size (F1s) is ours.
- **Verdict.** Keep.
- **Read.** Potteaux: abstract and the passages on macrophage content, recruitment, apoptosis and division; figures not seen.

### G8. Where new macrophages come from (T5, T7, T14)
- **The tests.** Share of new macrophages that entered from blood: above 0.50 on days 0 to 28 (T7), below 0.50 on days 28
  to 56 (T5), and their ratio at least 2 (T14).
- **Measured.** Robbins 2013, ApoE−/− mice joined in pairs for 4 to 5 weeks, whole aorta by flow cytometry. Established
  disease (4 to 5 months old, 8 to 12 weeks of diet): 4% of newly made macrophages came from the partner, against 30% of
  blood monocytes, so at most about 13% came from blood. Early disease (2 to 3 months old, 0 to 4 weeks of diet): 70% from
  blood (Figure 3j seen). One representative experiment of two is shown; no error is given.
- **Measured elsewhere, and not in agreement.** In ApoE−/− mice on chow, aortic root, 43% of dividing macrophages of early
  lesions (12 weeks) had divided in place, and division fell as lesions advanced (Lhoták 2016). When entry was suppressed in
  plaques after 9 weeks of diet, macrophages fell by 72% in 4 weeks, and the dividing cells seen were mostly smooth muscle
  (Potteaux 2011; data not shown there, and cholesterol had been lowered too).
- **Extrapolated.** From the whole aorta to the collared carotid. From "early" and "established", which in the paper mean
  weeks and months of diet, to days 0 to 28 and 28 to 56 after the collar. A collar lesion at day 28 already fills half of
  the vessel (E1); by size it is not early.
- **Verdict.** Keep as transfer tests with their wide bands. The stages should be mapped by the state of the lesion, for
  which the paper's own criterion is the macrophage burden, and not by the calendar. That late lesions live on division is
  one laboratory's finding, with two others pointing the other way; T5 and T14 should carry that note.

### G9. Half the monocytes (T6)
- **The test.** Supply halved from day 28 to 56: the lesion keeps at least 0.75 of its growth, the macrophages 0.62.
- **Measured.** Lindau 2016, ApoE−/− mice, aortic root. A drug given from week 8 to week 20 of diet lowered blood monocytes
  by about half. Lesion 0.41 mm² at week 8, then 0.67 without and 0.61 with the drug; macrophage area 0.126, then 0.185 and
  0.169 (12 to 18 mice per group; read from plots, per the register). The differences were not significant.
- **Follows.** Growth kept: 0.77 and 0.73 (computed). The drug also lowered adhesion and the maturing of monocytes, so entry
  fell by more than half. Given from the start of the diet, the same drug did reduce lesions.
- **Verdict.** Keep. The thresholds sit at the measured means; they should come from the uncertainty of those means. The
  early arm of the same study is a second test, not yet extracted.

### G10. Macrophage number between days 28 and 56 (T9)
- **The test.** Macrophages at day 56 over day 28: 2.1, within a factor of 1.5.
- **Measured.** Althagafi 2026, LDLr−/− mice on a cholesterol-rich diet, aortic arch, cells counted from the lumen side:
  3.2 and 6.6 thousand at days 28 and 56 of diet (7 to 14 mice; read from a plot, per the register).
- **Follows.** That is a natural lesion of the arch. In the collar's own data the macrophage stain grows 4.8 times between
  days 28 and 56 (Ding 2010; computed), which the results of the second part already noted.
- **Verdict.** Withdraw as a scored test of the collar. Keep it for a run without collar.

### G11. Division falls and entry rises with the lesion (T10, T11, T12)
- **The tests.** Divisions per macrophage lower at day 56 than at day 14 (T10); entry per unit of supply at least 1.1 times
  higher (T11); divisions at most 0.10 per day (T12).
- **Measured.** Lhoták 2016 (https://doi.org/10.1161/JAHA.116.003945), ApoE−/− mice on chow, aortic root: labelled cells
  per section 2 hours after a pulse, 3.64 ± 0.80 at 12 weeks and 1.31 ± 0.40 at 24 weeks (11 and 9 mice). Swirski 2006: the
  counts of G2 are per aorta, and entry per area of lesion stayed constant (G4). Robbins 2013: the renewal of G5.
- **Extrapolated.** Ages of 12 and 24 weeks, and of 20 and 50 weeks, to days 14 and 56 after a collar. Counts per section
  and per aorta to rates per cell and per ring.
- **Follows.** T11 reads a count per aorta as a rate per ring. At a ring that is already lesion, Swirski's result is a
  ratio of 1, which T11 fails by construction.
- **Verdict.** T10 and T12: keep as weak tests of direction; as the fourth plan says, they test nothing where the division
  rate is a constant. T11: change. The test that follows from the paper is that total entry grows with the surface the
  lesion covers, at a constant entry per area.
- **Read.** Lhoták: methods and the results on labelling; figures not seen. Swirski: as in G4.

### G12. Macrophage stain at day 56 (T13)
- **The test.** Stained area 58,000 µm², within a factor of 1.5.
- **Measured.** Ding 2010: macrophage stain 6, 16 and 34% of the intima at days 14, 28 and 56 (read from bars, ± 2),
  multiplied by the intima of the sections.
- **Follows.** The share is the measured quantity. The area carries the factor of 1.3 to 2 of row E1. The stain may also
  mark cells that come from smooth muscle (row D4).
- **Verdict.** Change: test the shares, 16% at day 28 and 34% at day 56.

## H. Smooth muscle, matrix and the lipid stain (second part)

Rows D1 to D4 already treat the growth rate, the clones and the composition. These rows treat the rules and tests not yet
covered.

### H1. How smooth muscle enters the intima (M11, triggers a to d)
- **In the model.** A few medial cells per mm start dividing in the intima when a trigger acts: low shear, through the
  endothelium (a); macrophages (b); the collar itself, from day 2 (c); low shear, but only while lipid accumulates (d). The
  number of starting cells and their limit are fitted.
- **Measured.**
  - Steffensen 2015, normal mice: no intimal thickening upstream of the collar at 2 weeks, although genes of synthetic
    smooth muscle were up in the media.
  - Ding 2010, ApoE−/− on diet: at day 7 smooth muscle of the synthetic type predominated upstream on electron microscopy;
    actin covered 7% of the intima at day 14. Inside the collar, actin covered about 18, 52 and 67% of a small intima at
    days 14, 28 and 56, with lipid and macrophages under 4% (read from bars, per the register).
  - von der Thüsen 2001: upstream, actin stayed in the media early and appeared in the cap at 6 weeks.
  - Inside devices, smooth muscle intima formed without high cholesterol (Booth 1989, Lardenoye 2000, row D2; Baetta 2007,
    https://doi.org/10.1016/j.atherosclerosis.2007.03.035, from the register, not re-read for this ledger).
- **Follows.** Two processes. Inside the device smooth muscle responds to the device and needs no cholesterol. Upstream it
  comes only with the lesion. Upstream, triggers a and c are refuted, as the fourth part already recorded. Triggers b and
  d remain, and the present data cannot tell them apart.
- **Verdict.** Change. Retire a and c for the lesion upstream; keep c as the rule for the inside of the collar, which is a
  separate process. Keep b and d as hypotheses.

### H2. Smooth muscle loses actin and takes up lipid (M12, M12a, M12e)
- **In the model.** Cells with actin become cells without at a fitted rate. Those without take up LDL as macrophages do, at
  a multiple of their rate, and give none back. M12a: cells with actin take up lipid too. M12e: a share of the starting
  cells arrives already without actin.
- **Measured.**
  - About 82% of the cells that come from smooth muscle carry no actin at 18 weeks of diet (Shankman 2015,
    https://doi.org/10.1038/nm.3866; from the register, not re-read for this ledger).
  - ApoE−/− aortic arch, cells counted by flow cytometry after digestion (Wang 2019,
    https://doi.org/10.1161/ATVBAHA.119.312434): after 6 weeks of Western diet about 70% of foam cells were not leukocytes
    (9 mice of each sex), with a similar result in mice with traced smooth muscle (5 mice). On chow: 37% at 27 weeks of
    age and 75% at 57 weeks. These cells expressed less of the cholesterol exporter ABCA1.
  - Rabbit aorta after 2 weeks of cholesterol diet (Guyton 1992, Am J Pathol 141:925, no DOI printed): of 72 random fields,
    15 showed lipid droplets in smooth muscle cells that kept their filaments, and 4 in cells without them.
- **Follows.** The directions are measured: smooth muscle loses actin, and it takes up lipid with and without actin. No rate
  is measured. That these cells give no lipid back rests on the lower ABCA1 alone.
- **Extrapolated.** From the arch and the brachiocephalic artery to the collared carotid; from the rabbit for M12a.
- **Verdict.** Keep as hypotheses. M12e has no source: it was introduced to fill the early intima (see H3).
- **Read.** Wang: abstract and the passages on counts. Guyton: abstract and the passages on prevalence.

### H3. Matrix made, broken down, made early (M13, M13d, M13e)
- **In the model.** Matrix is laid down in proportion to smooth muscle cells, at a fitted rate (M13). It is lost at 0.023 per
  day × the macrophage share of the intima / 0.29 (M13d). Early matrix is laid by the media under low shear while lipid
  accumulates (M13e).
- **Measured.**
  - Quillard 2011 (https://doi.org/10.1161/ATVBAHA.111.231563), male ApoE−/− mice on diet, a blocker of MMP-13 for
    10 weeks: collagen rose from 8.1 ± 1.1 to 13.9 ± 1.7% of the plaque (10 mice; per the register), with plaque size and
    macrophages unchanged.
  - Maiwald 2014 (https://doi.org/10.1371/journal.pone.0098289), collar in ApoE−/− mice: keratocan stained about 12, 22, 19,
    29 and 32% of the lesion at weeks 2 to 10 (3 to 4 mice per time; read from bars, per the register).
  - Steffensen 2015: genes of proteoglycans up in the media upstream of the collar, in normal mice.
  - Ding 2010: at day 14 more than 80% of the intima stained neither for macrophages, lipid nor actin (computed).
- **Follows.** 0.023 per day is our computation from Quillard, assuming constant deposition and that all breakdown runs
  through MMP-13. Its proportionality to macrophages is an assumption, and all matrix is treated as collagen. Something
  fills the early intima, and M13e was written to supply it; the fifth part found that it fits the areas with the wrong
  timing.
- **Verdict.** Keep M13 and M13d, with the derivation labelled as ours. M13e stands in for a filler that is not identified;
  that is the gap of row D4, not a rule to keep.
- **Read.** Quillard and Maiwald: the passages on design and numbers; figures not seen.

### H4. Matrix holds LDL (M13r)
- **In the model.** Off by default. The capacity to hold LDL rises with the matrix share of the intima and doubles at 25%.
  The plan calls it an assumption.
- **Measured.** Nothing for the number. For the direction: perlecan rose where the arch went on holding LDL (Lewis 2023,
  A2); proteoglycan genes rose upstream of the collar (Steffensen 2015); a smooth muscle intima held lipoproteins at
  moderate cholesterol (Kijani 2017, https://doi.org/10.14814/phy2.13334; abstract only, per the register).
- **Verdict.** Keep as a switch. In the repair it belongs to the bound pool of rows A2 and A7: matrix is what offers the
  sites.

### H5. Crystals at the endothelium (M2c)
- **In the model.** Off by default: crystals raise permeability and adhesion without low shear.
- **Measured.** Cell culture only (Thazhathveettil 2025, https://doi.org/10.3390/ijms26199758; per the register, not
  re-read for this ledger).
- **Verdict.** Keep off. Nothing in the collar model speaks for or against it.

### H6. Read-out of the lipid stain, and calibration on Ding's stains
- **In the model.** Stained lipid = lipid in cells + s × lipid outside cells, with s = 0.15 and never fitted; runs also with
  0, 0.30 and 1. The fits aim at Ding's stains as areas: share × intima, for macrophages, actin and lipid at days 14, 28
  and 56.
- **Measured.**
  - Rabbit aorta (Guyton 1992): after 1 to 2 weeks the lipid outside cells was mostly membranous, rich in unesterified
    cholesterol, with variable neutral lipid. At 4 weeks foam cells held the bulk of the lipid.
  - Oil Red O stains triglycerides and cholesteryl esters, and its solvent can dissolve lipid (Xu 2010,
    https://doi.org/10.1007/s10616-010-9290-0; from the register).
  - Ding 2010: shares read from bars, ± 2 points; how the three stains overlap is not known.
- **Follows.** That early lipid outside cells stains weakly has support, in the rabbit. No value of s is measured. The
  areas carry the factor of row E1; the shares do not.
- **Verdict.** Keep s as a declared unknown, scanned from 0 to 1. Calibrate on shares, not on areas. Ding's staining
  protocol is still to be checked.

### H7. Composition tests (T16, T17, T18, T20)
- **The tests.** Lipid and actin stains at day 56, 72 and 27 ×10³ µm² (T16). Smooth muscle share of lipid-laden cells at
  day 28 above 0.50 (T17). Share of smooth-muscle-derived cells without actin at day 56 above 0.50 (T18). Share of all lipid
  that is inside cells at day 28 above 0.50 (T20).
- **Measured.** T16: Ding's shares, 42 and 16% of the intima. T17: Wang 2019, the arch (H2). T18: Shankman 2015, 18 weeks of
  diet (H2). T20: Guyton 1992, rabbit aorta at 4 weeks, a statement without a number (H6).
- **Extrapolated.** T17 and T18 from other arteries and longer times; T17 also from cells that survive digestion to cells
  in the tissue. T20 from the rabbit, and from "the bulk" to one half.
- **Verdict.** T16: change to the shares. T17, T18 and T20: transfer tests. They say what holds elsewhere, and they should
  not decide between rules for the collar until row D4 is settled.

### H8. Matrix tests (T19, T23)
- **The tests.** Matrix 23 to 42% of the intima at day 70 with the collar kept on (T19). Matrix at least 8% at day 14, and
  1.5 to 4.5 times that at day 70 (T23).
- **Measured.** T19: collagen 23 and 31% of the intima upstream of the collar at week 10, in two studies where the collar
  was removed at week 6 (Zhang 2018, https://doi.org/10.1371/journal.pone.0202797; Zhou 2015,
  https://doi.org/10.1371/journal.pone.0121823; both from the register, not re-read for this ledger). T23: keratocan
  in the collar lesion (Maiwald 2014, H3).
- **Extrapolated.** T19 keeps the collar on where the studies took it off. T23 takes one proteoglycan, in 3 to 4 mice per
  time, as the share of all matrix.
- **Verdict.** Keep as weak tests. T19 should be run as measured, with the collar removed at week 6; that needs the return
  of the endothelium (G1).

### H9. Tests on size and place (T15, T21, T22, T24)
- **The tests.** Intima 171 ×10³ µm² at day 56 (T15). Occlusion at most 0.95 at day 42 (T21). Stained lipid inside the
  collar at most 0.10 of upstream at day 28 (T22). No intima without high lipid (T24).
- **Measured.** T15, T22: Ding 2010. T21: von der Thüsen 2001, stenosis 85 ± 5% at week 6 in 3 mice. T24: Steffensen 2015 and
  von der Thüsen 2001 (row B1).
- **Follows.** T15 is an area and carries the factor of row E1; the measured ratio is that the intima fills 98% of the
  space inside the lamina. T21 and T22 are ratios. Between the two laboratories the vessel is 85% closed at week 6 and
  51% at week 4, then 98% at week 8.
- **Verdict.** T15: change to the share of the vessel filled. T21, T22 and T24: keep.

## I. Flow, geometry and calibration (second part)

### I1. The lesion narrows the lumen and flow follows (M6)
- **In the model.** The intima takes its area from the lumen; the outer wall does not move. Flow follows from a fixed
  pressure drop (80 mmHg) over the plaque in series with the rest of the circuit, and that circuit is set so that the collar
  leaves 0.38 of the flow. Shear, as flow over the cube of the radius, feeds M0 and M1.
- **Measured.**
  - Collar, male ApoE−/− mice, ultrasound, 8 per group (Ding 2010, Table 2): peak systolic velocity upstream 1.21 m/s
    before; 0.46, 0.48, 0.47 and 0.48 m/s at days 2, 7, 14 and 28. No value after day 28 with the constrictive collar.
  - Tapered cast, female ApoE−/− mice on Western diet, 7 of 9 mice followed by micro-CT and Doppler (Xing 2018,
    https://doi.org/10.1098/rsos.171447): flow 38.4 ± 9.0 mm³/s before, 28.0 ± 5.5 after placement, then 19.8 ± 9.2,
    16.4 ± 6.0 and 9.9 ± 11.3 at weeks 5, 7 and 9, while the lumen lost 41, 57 and 62% of its area. Shear over the plaque
    fell: 5.0, 3.4 and 1.7 Pa. Flow fell also in animals whose stenosis did not change, and the authors ascribe part of
    the fall to resistance beyond the bifurcation.
- **Follows.** In the cast, flow fell faster than the lumen narrowed, so shear over the plaque fell. The model has it rise
  (6.1, 6.8, 7.5 Pa; `docs/results-0.3.md`). A narrowing of 62% over the whole plaque, in series at fixed pressure, lowers
  flow by a tenth at most (computed); measured flow fell by two thirds. In the collar, velocity upstream stayed level for
  the 28 days it was followed.
- **Extrapolated.** A fixed pressure drop and a circuit that does not adapt; steady flow in a round tube; growth inward
  only, against row E2.
- **Verdict.** Change. Flow through the carotid is not set by the plaque alone, and nothing here measures what else sets
  it. For the collar the measured course is level to day 28 and unknown after. The consequence so far is small: at 0.38
  the endothelium of the model is already almost fully activated, so no run depended on this rule. That rests on the
  assumed curve of row G1.
- **Read.** Xing: full text from PubMed Central; figures and supplement not seen. Ding: Table 2.

### I2. Flow imposed as measured (M6b)
- **In the model.** Xing's course after placement (1, 0.71, 0.59 and 0.35 at weeks 0, 5, 7 and 9, straight lines between)
  multiplies the collar's 0.38.
- **Measured.** As I1. The cast left 0.73 of the flow at placement, the collar 0.38 of the peak velocity. Between
  placement and week 5 the cast has no measurement.
- **Follows.** By day 28 the rule has lowered flow to 0.77 of its value after placement. In the collar the measured
  velocity is unchanged at day 28 (0.48 against 0.46 m/s).
- **Extrapolated.** From a cast to a collar, from female to male mice, and a straight line across five weeks without data.
- **Verdict.** Keep as a sensitivity run. It is not a rule for the collar.

### I3. Shear upstream after placement (0.38 of normal)
- **In the model.** Every run sets shear upstream of the collar to 0.38 of normal from the day of placement.
- **Measured.** Ding 2010: peak systolic velocity 1.21 to 0.46 m/s at an unchanged diameter. Mean velocity is not
  reported. With a tapered cuff the mean fell to 0.65 (Pedrigi 2016, https://doi.org/10.1098/rsos.160588; from the
  register), with the tapered cast mean flow fell to 0.73 (Xing 2018).
- **Follows.** 0.38 is the fall of the peak. `docs/flow-and-mechanics.md` already holds this as its first open question:
  if the mean fell less, shear upstream has been set too low in every run.
- **Verdict.** Open, as recorded there. It matters through the assumed curve of row G1 and nowhere else.

### I4. Stenosis and lumen in other laboratories (T1, T2)
- **The tests.** Stenosis 36 ± 26% at week 3 and 85 ± 5% at week 6 (T1). Lumen at the section of maximal stenosis from
  24.6 to 7.5 ×10³ µm² between weeks 5 and 9 (T2). Both left the criterion in the second part, because the model put one
  laboratory's intima into another laboratory's vessel.
- **Measured.**
  - von der Thüsen 2001 (https://doi.org/10.1161/01.CIR.103.8.1164): male ApoE−/− mice, fixed by perfusion at 80 mmHg,
    frozen sections 0.5 mm upstream, 3 mice per time. Stenosis is the intima over the area inside the internal elastic
    lamina. Intima over media 2.96 ± 1.72 at week 6.
  - Donners 2005 (https://doi.org/10.1111/j.1600-6143.2005.00821.x), from the same group and with the same method as
    von der Thüsen 2001: male ApoE−/− mice on Western diet, controls carrying a pump of saline; fixed by perfusion in
    situ, frozen sections, section of maximal stenosis. Plaque 58.5 ± 10.6 and lumen 24.6 ± 5.8 ×10³ µm² at week 5
    (8 mice), 76.7 ± 9.8 and 7.5 ± 2.2 at week 9 (9 mice), mean ± standard error. Cholesterol 813 ± 56 mg/dl.
  - Ding 2010: the intima fills 13, 51 and 98% of the space inside the lamina at days 14, 28 and 56 (row E1).
- **Follows.** As shares of the space inside the lamina, Donners' sections give 70 ± 6% at week 5 and 91 ± 3% at week 9
  (computed from the means and their standard errors; the paper prints 0.7 ± 0.1 and 0.9 ± 0.1). In order of time, from
  three studies of two laboratories: 13% (day 14), 36% (day 21), 51% (day 28), 70% (day 35), 85%
  (day 42), 98% (day 56), 91% (day 63). The areas behind them differ about twofold, even between the two studies of one group.
- **Extrapolated.** Donners' site is the section of maximal stenosis, not 0.5 mm upstream. It is at least as closed as
  that one, so its share is an upper reading for it.
- **Verdict.** Change. T1 and T2 return as shares of the space inside the lamina. On that scale the studies agree,
  which the areas hid.
- **Read.** von der Thüsen: methods and the results on size. Donners: full text; figures not seen.
- **Corrected on 1 January 2027**, after Donners 2005 was read in full. The first version took its values from the
  register and said: three laboratories; sections perhaps fixed without pressure; shares without their error. The paper
  also gives macrophages as 36% of the plaque at week 5 and 11% at week 9, a course opposite to Ding's 16% and 34% at
  days 28 and 56 (another antibody, another site). The two laboratories agree on how fast the vessel closes, not on
  what fills it.

### I5. Shear over time (T3)
- **The test.** Shear over the lesion falls from week 5 to week 9 (Xing 2018): direction only.
- **Measured.** As I1, in the cast. In the collar, Ding's printed shear upstream is 0.38, 0.37, 0.34 and 0.31 of its value
  before, at days 2, 7, 14 and 28 (computed from Table 2): the velocity stays level and the diameter read by ultrasound
  widens (row E4).
- **Extrapolated.** From the cast to the collar, and from weeks 5 to 9 to the run of the model.
- **Verdict.** Change. For the collar, test against the collar's own table: velocity level to day 28. Keep Xing's course
  as a transfer test of direction, for a run with the cast.

### I6. Pattern along the vessel (T4)
- **The test.** The younger part of the lesion, further from the device, is richer in macrophages (28%) than the older
  part next to it (13%). The results called it impossible to pass in one dimension.
- **Measured.**
  - Xing 2018, week 9, 7 mice: far part 0.03 ± 0.01 mm² with 28.3 ± 6.9% macrophages; part next to the cast
    0.12 ± 0.02 mm² with 13.4 ± 3.5%.
  - Further upstream the vessel stayed healthy, although its shear was lower than over the plaque at every time (2.2, 1.3
    and 0.3 Pa against 5.0, 3.4 and 1.7). Average shear was 14.4 ± 9.4 Pa before and 12.9 ± 4.4 Pa just after placement.
  - Collar: earliest lesions within 0.5 mm of the collar, most between 0.5 and 2.5 mm upstream (Ding 2010); maximal
    stenosis at some distance from the collar (von der Thüsen 2001).
- **Follows.** In the cast the plaque does not sit where shear is lowest: it starts next to the device and spreads
  upstream. In the collar, shear is low along the whole vessel upstream and the lesion keeps within 2.5 mm. A rule in which
  low shear alone activates the endothelium puts lesion everywhere upstream, in any number of dimensions. So the failure
  of T4 is not one of dimension. What ties the lesion to the device, or to its own edge, is not in the model.
- **Extrapolated.** Shear in the healthy segment is not known between placement and week 5.
- **Verdict.** Keep as a transfer test, and record the observation: with rows A1, G1 and H1 it says that low shear is not
  sufficient, even with high cholesterol. Candidates already named in the repository: stretch next to the splinted
  segment (M3), and spread from the lesion's edge (M7s, M1p).

### I7. Stages within one run (T8)
- **The test.** The day on which the plaque reaches 15% and 40% of the space inside the lamina. Reported, not scored.
- **Measured.** 40% is where human coronary arteries stop compensating (Glagov 1987,
  https://doi.org/10.1056/NEJM198705283162204; from the register). 15% is marked illustrative in `scripts/geometry/stages.py`.
- **Verdict.** Keep as a report. With the outer wall fixed (row E2) the stage it was written for cannot appear.

### I8. What the fits aim at, and with what weight
- **In the model.** Every fit minimises the logarithm of model over observed, each value with the same weight:
  von der Thüsen's intima at weeks 1, 3 and 6, and Ding's intima and stains at days 14 and 28, all as areas, in one vessel
  of Ding's size. Cholesterol 1,127 mg/dl for von der Thüsen and 1,005 for Ding; Donners' group is given von der Thüsen's
  (its paper reports 813 mg/dl).
- **Measured.**
  - von der Thüsen 2001: 0.07 ± 0.04, 0.34 ± 0.25 and 1.46 ± 0.46 ×10⁵ µm², mean ± SD of 3 mice.
  - Ding 2010: 21 ± 8, 75 ± 6 and 171 ± 12 ×10³ µm², mean ± SE of 8 mice. The stains are shares read from bars, ± 2 points.
- **Follows.** The spread differs widely: the standard deviation is 57, 74 and 32% of the mean in von der Thüsen and about
  110, 23 and 20% in Ding (computed from the SE). Equal weights let a mean of three mice with a spread of 74% count as much
  as a mean of eight with 23%. The areas of the two laboratories are not on one scale (I4, E1); the shares are.
- **Extrapolated.** That one vessel, one fixation and one cholesterol course serve both laboratories.
- **Verdict.** Change. Aim at shares and ratios, weigh each value by its uncertainty, and keep one laboratory's course out
  of the fit as a test. That belongs to the repair plan.

## What the ledger shows

**How the translations went wrong.** The sources hold up. The errors are of six kinds.

1. *One quantity taken for another.* A capacity to bind coded as a rate of entry (A2). The edge of a lesion read as a depth
   under its surface (G6). A count per aorta read as a rate per ring (G11). A group whose collar had been removed read as a
   measurement on day 1 (G1). A diameter between wall echoes read as the open lumen (E4). The fall of a peak velocity read
   as the fall of flow (I3).
2. *Areas compared across laboratories and with life.* Sections do not keep the sizes of life, and laboratories differ
   about twofold. Ratios within one section are what the sources support (E1, G12, H6, H7, H9, I4, I8).
3. *Our own numbers read as measurements.* 440 mg/dl (A8), 0.023 per day (H3), the formula of M11p (D2), the days onto
   which "early" and "established" were mapped (G8).
4. *A transfer taken as a measurement.* Other arteries (G8, G10, H7), another species (H2, H6, H7), other devices (D1, I2,
   I5), another genotype (C1).
5. *Rules written to fill a gap.* Early matrix and cells arriving without actin (H2, H3) stand in for a filler of the
   early intima that is not identified (D4).
6. *Fits.* A rate fitted above every measured one (G5), and equal weights on unequal data (I8).

**What the sources say and the model does not yet hold.**

- LDL is held by a capacity that fills, in the intima and in the media, and smooth muscle changes how much (A2, A7).
- Lesions need a cholesterol level between 262 and 731 mg/dl; the mechanism is not known (B1).
- Low shear is not sufficient, with normal or with high cholesterol, and lesions do not sit where shear is lowest (B1, H1,
  I6).
- The vessel widens as the lesion grows (E2).
- Entry of monocytes per area of lesion stays constant (G4).
- Three studies from two laboratories agree on how fast the collared vessel closes, once it is read as a share of the
  vessel (I4).

**What stays open, and would need an experiment or a source.**

- What fills four fifths of the early intima (D4).
- How much LDL per area of wall enters and stays in the mouse carotid (A6).
- By how much sections of the mouse carotid differ from life (E1).
- How the endothelium answers shear between normal and low, and whether mean flow fell to 0.38 (G1, I3).
- What sets flow through the carotid once a lesion is there (I1).

**Verdicts.** Of 50 rows: 21 keep, most of them as assumptions, hypotheses or switches; 17 change; 5 are open; 4 withdraw; 3 are
mixed (G11, H7, H9). The repair plan follows from the rows marked change and withdraw; it is written before any code.

## What is not in this ledger

Rules that exist only in the catalogue (M2a, M2b, M3, M5) and M4, which is not started, have no function and no test yet,
so they have no row. The requirements for BioDynaMo and abm-io (R1 to R15) are not rules of the model; the one input
they share with it, the growth rate of the intima, is corrected in `docs/corrections-2026-12-30.md`.

Within sections G to I, taken from the register and not re-read for this ledger: Zhu 2009 (abstract only), Tacke 2007,
Shankman 2015, Baetta 2007, Kijani 2017, Zhang 2018 and Zhou 2015 (collagen), Xu 2010, Pedrigi 2016,
Glagov 1987, and the paper behind M2c.

On file and not yet read: a review of smooth muscle plasticity (2013, https://doi.org/10.1161/CIRCRESAHA.112.281048),
Wang 2006 (KLF2 and flow, https://doi.org/10.1016/j.bbrc.2006.01.089), Cheng 2011 (Ets2,
https://doi.org/10.1161/CIRCRESAHA.111.243444), two injury models (Zhou 2015, https://doi.org/10.1161/ATVBAHA.115.305881;
Shin 2023, https://doi.org/10.3389/fcvm.2023.1276945), Steffensen 2025 beyond its abstract (clones in human plaques,
https://doi.org/10.1172/jci.insight.188281), the model of Parton 2018 (preprint, https://doi.org/10.1101/256750), a
histology study of the PDAY cohort (https://doi.org/10.1016/j.atherosclerosis.2007.07.027), and a methods handbook
(Atherosclerosis: Experimental Methods and Protocols, Humana Press; no DOI in the file) beyond a search for fixation and
proliferation.

On file and without numbers for this ledger: Chung 2018 (fixatives and tissue quality,
https://doi.org/10.1369/0022155417741467), Singhal 2016 (fixatives on goat tongue,
https://doi.org/10.7860/JCDR/2016/19007.8236), Corti 2022 (computed stress in plaque caps,
https://doi.org/10.3389/fcvm.2022.1019917), Ihling 1998 (review of coronary plaque morphology, in German,
https://doi.org/10.1007/BF03044538), Takov 2026 (review of experimental models,
https://doi.org/10.1016/j.atherosclerosis.2026.120787), Tasouli-Drakou 2025 (review of molecular mechanisms,
https://doi.org/10.3390/ijms26031364), and the review of Muhtaroglu and İlgi (Anatomia 2027, 6, 1) on
preserved human tissue, used only as the pointer to Siegel 1985. Abstracts read, and the text searched for dimensions.

Could not be read: the full texts of Tozer and Carew 1997 and Brandl 1997, and the supplement of van der Heijden 2017.
