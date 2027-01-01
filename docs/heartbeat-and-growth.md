# Heartbeat and growth: what the model requires, and what it only wants

> **Note of 30 December 2026.** The growth of 1,800 µm² per day used here is that of the lipid stain, not of the intima.
> The numbers that scale with it may be too low by up to 2.3 times; the requirements stand as written
> (`docs/corrections-2026-12-30.md`, row 11). The text below is left as written.

27 December 2026, Marco Manca (drafted with Claude). Answers the fourteen questions sent the same
day by the work on the BioDynaMo fork. **No rule, test or prediction of the model
changes here.** The pass marks under questions 13 and 14 are set before anything runs; they will be copied into the
test plan of the flow and stretch experiment (`docs/roadmap.md`, 0.4.0).

Each answer says what it rests on: **measured**, **model**, or **assumed**. Numbers marked
(computed) come from `model/volume/heartbeat_numbers.py`, on the 14 mouse carotids measured
one by one (`docs/flow-and-mechanics.md`).

## In short

1. **Keep a summary of each beat, not the beat.** The summary must hold the delay between shear and
   stretch: in cell culture that delay alone changes the endothelium.
2. **Pulse or mean? Not settled.** The full text of Eberth 2009b supports the pulse less than its
   abstract does.
3. **Two still states are enough for stretch in the healthy vessel** (computed).
4. **Do not let stress drive growth yet.** In the mouse carotid stress did not return to a target.
5. **One limit serves flow and stress:** a new solution when the lumen area has changed by 3%.
6. **Rupture and fatigue stay out** of the mouse model. The human papers on them are kept for later.

## A. What the heartbeat does

### 1. Which features matter, and to whom?

| Who | Feature | Rests on |
| --- | --- | --- |
| Endothelium | Mean shear, relative to the healthy vessel | Measured in the collar; the basis of M0, M1r and M6 |
| Endothelium | Shear that changes direction | Measured downstream of a tapered cuff only (Pedrigi 2016). No rule uses it |
| Endothelium | Size of the cyclic stretch, and its delay from shear | Measured in culture (Qiu 2000, Dancu 2004, Amaya 2015) |
| Smooth muscle | Size of the cyclic stretch | Culture and reviews (Brown 2016). In the living mouse the side with the higher pulse contracted less and had 2.2 times the nuclei of the other side, all layers together (Eberth 2009b) |
| Macrophages | Size of the cyclic stretch, **only once activated** | Measured in culture: 4% at 1 Hz raised MMP-1 five times with a stimulus and not at all without (Yang 2000) |
| Collagen | Steady tension, which slows its breakdown | Measured on single molecules, with a bacterial enzyme (Camp 2011); review (Saini 2020) |
| Elastin | Number of cycles and their size | A model needed it to reproduce the banded mouse (Cardamone 2010, abstract). Not measured |

**Number of beats, or their frequency: open, and it may matter.** In ApoE−/− mice ivabradine slowed the
heart by 13% with the same pressure and lipids. Plaque fell by more than 40% in the aortic
root and 70% in the ascending aorta (Custodis 2008, abstract). A slower heart also changes the shape of the beat, so
frequency, number and shape cannot be told apart. The drug may act by itself: in another study metoprolol slowed
the heart as much and did not restore the endothelium (Schirmer 2012, abstract).

**Rate of change: nobody separates it from size and frequency** in what we read.

### 2. Is a summary of the beat enough?

**Yes, if it holds the delay between peak shear and peak stretch.** Endothelial cells given the same
shear and the same stretch, in step or in opposition, differ: 17 of 38 genes rose in
opposition, most of them ones that favour plaque, NF-κB included; VCAM-1 was 2.3 times higher, p = 0.07 (Amaya 2015). No rule of
the model uses the delay today. It is one number per place: cheap to keep, impossible
to recover later.

In our healthy carotid the delay should hardly differ from place to place: the pulse crosses 10 mm
in 8 degrees of the beat, and shear leads flow by 2 (computed). It is set by the pressure and flow
that enter the vessel. The collar can change it by changing those two.

### 3. Mean or pulse?

Full text of Eberth 2009b now read. **It supports a role for the pulse. It does not support a growth rule driven by the
pulse alone**, for four reasons:

| | Normal | Right, high pulse | Left, low pulse |
| --- | --- | --- | --- |
| Pulse pressure, mmHg (computed) | 43 | 56 | 27 |
| Mean pressure, mmHg (computed) | 92 | 87 | 77 |
| Mean flow, ml/s | 0.016 | 0.022 | 0.012 |
| Wall, µm | 25 | 88 | 42 |
| Stress around the vessel, kPa | 124 | 45 | 53 |

1. **The left carotid thickened too, with a *lower* pulse than normal.** A rule in which wall follows pulse gets it wrong.
2. **Mean pressure differed little between groups**, so a correlation of 0.02 with it cannot
   exclude it.
3. Flow changed together with the pulse.
4. Most of the growth was in the **outer** layer, in mice without high lipid. It is not a plaque.

**For the model: M3 does not change, and no mechanism is added.** The candidate on record is
the one of Cardamone 2010: growth responds to stress *and* to its rate of change. MCP-1 also rose with the pulse, which could link M3 to
recruitment: worth a test when M3 is built (0.6.0).

### 4. Does damage add up over beats?

**In this model, not before 1.0.0, except elastin as a candidate.**

- **Rupture of a cap: left out.** There is no cap before 0.6.0. The evidence is human:
  carotid plaque softens and stretches for good over two hours of cycles, more at 1.5 than at 1 Hz (Paritala
  2020, eight strips in all), and in a simulation a heart at 150 instead of 60 beats raises the peak stress of the cap by up to 18% (Zareh 2019).
- **The simulated crack does not settle pulse against mean** (Rezvani-Sharif 2016, eight human
  coronary plaques). Halving the pulse made plaques last 2.5 to 3.5 times longer. But its law of
  crack growth counts only the *change* of stress in a beat, so the pulse was bound to win: that is an
  assumption, not a finding. Its cycles cannot be read as time either: the constant of the law was set to 1,
  and the plaques would last from half an hour to 13 hours at 70 beats per minute (computed). What it does
  show, for the human stage: cracks start at the shoulder, and a crack moves the stress elsewhere, so wall stress must be solved again
  after each step.
- **Elastin under the plaque: a candidate** for outward remodelling. Not a rule.

Asked of the fork: nothing now. Keep heart rate as an input, so that cycles can be counted.

### 5. Does the beat move substances?

**Stretch does. Whether the beat does is not known.** In rabbit aorta kept in a bath, LDL in the wall rose about
9 times when pressure went from 70 to 120 mmHg. **With a rigid sleeve that stopped the wall from widening, it did not
rise at all** (Meyer 1996, abstract; steady pressure, 30 minutes). So what counts there is
the stretched wall, not the pressure.

This matters for the collar, which is a rigid sleeve: less LDL would enter inside it because the
wall is not stretched. It is a rival to the explanation by shear. On record, not a rule. The
experiment that would tell about the beat: the same bath, steady against pulsing pressure with
the same mean.

Worked out from first principles and other tissues, with the requirements that follow (R9 to R14):
`docs/pulsation-and-concentrations.md`.

### 6. Where in the wall?

| Where | Status |
| --- | --- |
| One value per place on the lumen, for shear and its delay | Requirement |
| Around the vessel, not only along it, once the plaque is eccentric | Requirement in 3D. With an unchanged outer wall, stress next to the plaque shoulder reached 1.5 times normal and fell below normal behind the plaque (Rezvani-Sharif 2018, human coronary, idealised model) |
| By depth: endothelium, intima, media | Requirement when M3 exists |
| Edges of the collar | Requirement for the experiment, desideratum for the cells. The vessel bends there and our thin-tube arithmetic does not hold |
| Around a soft plaque | Desideratum. The moving wall lowers shear by 24% there against 11% over the whole artery (Patel 2021, model) |

## B. Growth and the moving wall

### 7. What drives growth?

**Only the tissue that cells add, for now** (assumed). A stress target is the usual rule in models of the
healthy artery, but it fails twice here:

- **It did not hold in the mouse carotid**: five to eight weeks after banding, stress was 36% and 43% of normal (Eberth 2009b).
  The authors warn that new collagen may not carry load yet.
- **In a plaque it would ask for the opposite of what is seen.** With the outer wall in place, an intima of 38,000 µm² halves
  the stress averaged across the wall, and 72,000 µm² leave a third (computed). A target would
  then remove tissue.

If stress is added later, the target is the stress of the same vessel before the collar: 95 kPa at mean pressure
(77 to 136 across vessels; computed). Taken vessel by vessel, never from an average.

### 8. What must the wall remember?

| Memory | Status | Why |
| --- | --- | --- |
| Growth so far, by place and by kind of tissue | Requirement | Mass must be conserved |
| Unloaded shape, or the prestress of the living vessel | Requirement for stretch | Without it plaque and wall get the wrong stretch. New plaque starts without prestress |
| Stretch along the vessel (1.7) | Requirement for stretch | Measured; it fell to 1.27 in the banded mouse |
| Elastin left, by place | Desideratum | Hardly replaced in the adult (assumed); it holds the vessel's shape |
| Age of collagen | Left out at first | Half-life 60 to 70 days in normal rats, 17 in hypertensive ones (Nissen 1978, abstract); our runs last 56 days |

### 9. How should the wall move between two solutions?

**Let growth accumulate, and move the wall in steps.** The hourly movement of the Python model is a
convenience, not a requirement. At the fastest growth we have to reproduce the surface moves 3.5 µm in three days (computed), less than
a cell. **Requirement:** no step moves the surface by more than 5 µm, half a small cell (assumed).
Cells, matrix and amounts of substances move together, and totals are conserved.

### 10. When is a solution too old?

**By how much the lumen has changed, not by days.** At 3% of the lumen area shear is 4.7% off (first written 4.5%) and stress averaged across
the wall 12% off (computed). Stress ages almost three times faster than shear, because the wall is thin.

| Quantity | Limit | Status |
| --- | --- | --- |
| Lumen area, at any place | 3% | Requirement. Our tests put the intima at most 1.6% off with an exchange every 3 days |
| Days | 3 at most | Requirement |
| Tissue added in a section, once a rule uses stress | 5% of the wall (about 2,800 µm², a day and a half at full speed) | Desideratum |

How much error biology tolerates is not known. For scale: lesions of equally treated mice differ from one
another by more than their mean (40,000 ± 53,000 µm², von der Thüsen 2001). An error of 5% in the
intima is far below that.

### 11. What happens as the lumen closes?

**The model follows it until three quarters of the lumen are gone, then the run ends** and is
reported as closed (assumed). Beyond that, turbulence, clotting and collapse would decide,
and none of them is in the model. A run that closes where mice stay open is a failure, not an error of the solver.

## C. The experiment

### 12. Can it separate the possibilities?

**Partly. Downstream yes, upstream no.** For the healthy vessel (computed, medians of 14 vessels):

| Place | Mean stress | Peak stress | Cyclic stretch |
| --- | --- | --- | --- |
| Upstream | As without the collar | As without the collar | 17.5% (3 to 23) at 78 to 120 mmHg |
| Inside a rigid collar | Carried by the collar | Carried by the collar | 0 |
| Downstream, if the collar lets the whole pulse through | −17% | −12% | **+22%** |
| Downstream, if it halves the pulse | −17% | −29% | −39% |

- **Upstream nothing but shear changes, away from the edge.** Unless the full solution finds more, neither stress nor
  stretch can place the lesion upstream. This weakens M3 for our collar again.
- **Downstream, mean stress and stretch can move in opposite directions.** Lower pressure leaves the
  wall softer; Patel's map also has stretch highest just downstream. How much of the pulse passes decides it, and that is the number to get first.
- These figures leave out bending at the edges and a possible rise of pressure upstream.

**Published data that already separate them:** a rigid cast around arterial branches of rabbits, set at low
pressure *without* narrowing the lumen, prevented lesions that formed everywhere else (Thubrikar 1988, abstract; 10
rabbits). Silicone casts and casts set at normal pressure did not. The cast removes stretch and stress without the high
shear of our collar. It does not separate stress from stretch.

### 13. A full beat with a moving wall, or two still states?

**Two still states for stretch and stress, plus one beat of flow with a rigid wall.** The pulse reaches
the whole vessel almost at once (8 degrees over 10 mm), and moving the wall takes about a millionth of the pulse pressure
(computed). Shear comes from the beat of flow.

**Two states are not enough if**, in one full beat with a moving wall run on one vessel as a check, any of these holds:

- cyclic stretch differs by more than 10% of its value at any place more than 0.25 mm from an edge;
- its maximum moves by more than 0.5 mm;
- mean shear relative to baseline differs by more than 10% at any place;
- the delay between shear and stretch differs by more than 45 degrees between two places.

### 14. What would refute a summary of the beat?

**The model alone cannot:** its cells only see the summary, so two beats with the same summary give
the same lesion. The summary can be refuted in two ways, with these marks (assumed, set before any run):

- **By computation.** If the delay differs by more than 45 degrees between the upstream side and the same place without the
  collar, a summary *without* the delay is refuted for our vessel. Below 45 degrees the delay is
  kept but no rule needs it. Culture has tested only the extremes, in step or opposite.
- **In the laboratory.** Two beats with the same mean, size, frequency and delay but a different *shape*, on
  endothelial cells for 7 hours as in Amaya 2015. If VCAM-1 differs by more than 1.5 times, the
  summary is refuted.

## Requirements

| Requirement or desideratum | Where and when | Accuracy needed | Rests on | How it will be tested | Needed from |
| --- | --- | --- | --- | --- | --- |
| **R1** (amended below) Mean shear, relative to the healthy vessel | Each endothelial cell, each exchange | 5% | Measured (Ding 2010, Steffensen 2015) | Against `shear.py` upstream, steady flow | 0.4.0 |
| **R2** (amended below) New solution at 3% of lumen area, and every 3 days at most | Anywhere | Intima within 5% of an exchange ten times as often | Model (`flow_exchange.py`) | The same comparison, in 3D | 0.4.0 |
| **R3** (amended below) Growth moves cells, matrix and substances together | Each step, 5 µm at most | Totals conserved to 0.1% | Assumed | Totals before and after a step | 0.4.0 |
| **R4** Growth kept by place and kind of tissue | Whole wall | As R3 | Assumed | As R3 | 0.4.0 |
| **R5** (amended below) Wall mesh saved at each exchange, fluid mesh made anew from it | Each exchange | Lumen area within 1% | Agreed on 27 December | Lumen area before and after | 0.4.0 |
| **R6** (amended below) Room for a summary per place: mean, highest and lowest shear along the vessel; mean and peak stress; cyclic stretch; delay; heart rate | Lumen surface | Stretch 10% of its value; delay 15 degrees | Culture; computed | Questions 13 and 14 | Format 0.4.0, used 0.6.0 |
| **R7** Living prestress and stretch along the vessel in the wall solution | Whole wall | Widening of each measured vessel within 10% of its value | Measured (Eberth 2009a, Ferruzzi 2011) | Inflation of each vessel | Experiment |
| **R8** Values around the vessel | Each endothelial cell | As R1 | Model (Rezvani-Sharif 2018, Pfaller 2024) | An eccentric plaque | First eccentric plaque |
| **D1** Stress and stretch by depth | Intima, media | 10% | Culture (smooth muscle, macrophages) | Against a thick tube | 0.6.0 |
| **D2** Own limit for stress: 5% of the wall added | Each section | See question 10 | Computed | Halve the interval | With the first stress rule |
| **D3** Elastin left, by place, and an outer wall that can move | Media | To be set | Measured without elastin (Ferruzzi 2011) | Not planned | After 0.6.0 |
| **D4** Values at the collar edges | Within 0.25 mm | 20% | Model (Patel 2021) | Finer mesh | Experiment |

Accuracies are assumptions unless the text gives a source.

R9 to R15, D5 and D6, on substances in a moving wall: `docs/pulsation-and-concentrations.md`.

## Amendment of 27 December 2026: R1, R2, R3, R5 and R6

After three remarks by the work on the fork, all accepted. The table above keeps the first version; where
they differ, this section holds. Limits are assumptions unless the text says where they come from.

**R1. Shear: at the moment of each solution, not always.** The two limits meant different things
and were not told apart. Now:

| Error on relative shear | Limit | Checked by |
| --- | --- | --- |
| Of the solution itself, mesh included | 2% | Halving the mesh |
| From age, until the next solution | What a 3% change of lumen area gives: 4.7% | R2 |
| At any time, both together | 7% | The two above |

The 5% of the first version stays only as the *test* against `shear.py` upstream: a comparison of two
methods, not an allowance.

Why 2%, from the model (`model/endothelium/flow_limits.py`, four recorded fits): **an error that never changes
sign passes to the intima almost one for one.** Shear 5% off throughout gives an intima up to 5.3% off; 10% gives
10.3%. The error of age matters less, because it returns to zero at each solution: with the 3% rule shear was at
most 3.7% off and the intima 1.8%. So the constant error is the one to keep small. The healthy vessel must be solved with the same
mesh and settings, so that shared errors cancel in the ratio.

**R5. Lumen area of the new fluid mesh: 0.5%, not 1%.** That is 0.75% of shear, inside the 2% of R1. 0.2% is
not needed, though it is cheap: a circle drawn with 40 straight sides loses 0.4% of its area, with 58 sides 0.2%
(computed). The fluid mesh is always made from the saved wall, never from the previous fluid mesh, so this
error does not add up.

**R3. Totals: 1% over the whole run, not 0.1% per step.** For each kind separately (cells by type, matrix,
lipid, LDL outside cells), against a ledger of what was added and removed, at every
exchange and not only at the end. A run with many steps therefore needs a smaller error per step. Better still, a
method that conserves by construction. Added on 27 December 2026, as proposed by abm-io and the fork:

- **The ledger is kept for the whole vessel, by kind, not by place.** By place it would balance only if every movement were
  recorded. For LDL it includes what enters from the blood and what leaves through the outer wall.
- **Each section is compared just before and just after the wall moves**, over the same tissue. The *absolute* differences are added up over
  sections and over the run, and stay within the same 1%: otherwise a loss in one place could hide behind a gain in another. No cell may be lost or doubled.
- R4 is not affected: it asks to know how much tissue is where, not to balance it by place.

The three errors together keep the intima within the 5% of R2: about 2 from the solution, 1.8 from age, 1 from
totals.

**R6. Delay: store the first harmonic, not the angle.** For shear and for stretch, two numbers each (cosine and
sine part over the beat). The delay is computed from them when it is needed.

- **Where stretch is zero, as inside the collar, the delay is "no value"**: never 0, which would mean "in
  step". The harmonic of stretch is simply zero there, which is true.
- No value is given where cyclic stretch is below 1%, or where the harmonic of shear, the square root of C² + S², is below
  5% of the **healthy** mean shear at the same place, taken in absolute value (assumed). Corrected on 27 December 2026
  after the fork's remark: 5% of the *current* mean shear fails where the mean is negative, and says nothing where it is close to
  zero. Upstream the limit is far away: with the pulse of a normal carotid (Eberth 2009b) and flow at 0.38, the harmonic is still about 20% of the
  healthy mean (computed, for a beat shaped as a sine).
  The pass marks of questions 13 and 14 compare only places that have a value.
- **Formula.** For a signal x over one beat of length T, at one place:

      C = (2/T) × integral over the beat of x(t) cos(2πt/T) dt
      S = (2/T) × integral over the beat of x(t) sin(2πt/T) dt
      angle = atan2(S, C)

  so that x is its mean + C cos(2πt/T) + S sin(2πt/T) + faster parts, and a larger angle means a later peak. With N equally
  spaced samples, C = (2/N) × sum of x cos(2πk/N) for k = 0 to N − 1, and S likewise; the last sample is not a
  repeat of the first.
- **One time origin for shear and stretch**, at every place: the start of the beat, taken as the lowest pressure at the inlet of the
  vessel. Another common origin would change both angles and not the delay.
- **Delay = angle of shear minus angle of stretch**, from -180 to 180 degrees; negative when stretch peaks after shear: a
  stretch 18 degrees later gives -18. (Corrected on 27 December 2026 after the fork's check: first written the other way round, which contradicted
  the sign.) Differences are
  taken around the circle: from 170 to -170 is 20 degrees.
- **Positive shear points along the vessel from the heart to the head.** The direction is fixed once on the healthy
  vessel and does not follow the flow of the moment, so reversed flow is negative. Around the vessel, positive is
  clockwise when looking from the heart towards the head; needed only from the first eccentric plaque (R8).

**R2 and the stepwise wall: the fork is right.** In the Python model the position of the wall acts only
through flow, so our test says nothing about a wall that waits. What it does support is the 3% rule: repeated here, it needed 19 to 43
solutions in the same fits. **The test in 3D, set now:** the same growth, with the wall moved every day and then
only at each exchange. Passed if at every exchange the intima differs by at most 2% and no cell by more than 5 µm from its
position in the daily run. If it fails, the wall moves every day and only flow waits.

## Amendment of 1 January 2027: growth rate, R2 and R3

The growth rate behind sections 9 and 10 was that of the lipid stain (`docs/corrections-2026-12-30.md`, row 11). Recomputed:
`model/volume/growth_rate_numbers.py`. Raised by the fork on 30 December 2026 and by abm-io on 1 January 2027.

**Growth.** On sections the intima grows by 3,400 µm² per day (Ding 2010, days 28 to 56) and 5,300 (von der Thüsen 2001,
weeks 3 to 6). Sections overstate life by 1.3 to 2 times: 1,700 to 4,100 µm² per day in life.

| | At 1,800 (as written) | At 4,100 |
| --- | --- | --- |
| The surface moves in three days | 3.5 µm | 7.9 µm |
| 3% of the lumen area is reached after | 3.3 days | 1.4 days |
| The surface has then moved | 3.8 µm | 3.8 µm |

**R3 gets its own trigger.** The wall takes a step when any point of the surface has moved 5 µm, or when the lumen area
has changed by 3%, whichever comes first. The 3% rule alone keeps every point within 5 µm only up to a lumen radius of
331 µm, and only if growth is even around the circumference: at 3%, a lesion on half the circumference moves the surface
there by 7.6 µm, and one on a quarter by 15 µm. Three days alone no longer keep R3.

The trigger of 5 µm moves the wall only. Flow is solved again at 3% of the lumen area or after three days. Whenever flow is
due, for either reason, the wall first takes all the growth waiting, then flow is solved. So a lesion on a quarter of the
circumference takes four moves of the wall per flow solution at a lumen radius of 251 µm, and fewer as the lumen narrows.
(Made explicit later on 1 January 2027, for the fork and abm-io.)

**R2 stands, and one flow solution in a step is enough.** The 3% rule is relative to the lumen at the last solution, so
the number of solutions depends only on how far the vessel closes. The run ends when three quarters of the lumen are
gone (section 11): 46 solutions, the last ones 8.7 hours apart at the fastest growth. The step of one hour and the agreed
order of a step stay as they are. Beyond that point the rule would ask for 128 solutions to 98% closed, one every
40 minutes at the end; the run does not go there.

## What remains open

- Pulse, mean, or rate of change as a driver of growth.
- Whether frequency or number of beats acts by itself on plaque.
- How much of the pulse passes the collar, and whether mean flow falls as much as its peak.
- Whether pulsing moves LDL beyond what a steady stretch does.
- Whether stretch, not shear, explains why nothing grows *inside* the collar.

## Left out on purpose

Cap rupture and fatigue; viscous behaviour of the wall; age of collagen; a stress target for growth; flow of
water inside the wall; turbulence, clotting and collapse near closure; the motion of the heart, which bends
coronary arteries and not the carotid.

## Papers, and how far each was read

Full text: **Eberth 2009b**, from PubMed Central, figures not seen, https://doi.org/10.1097/HJH.0b013e32832e8dc8;
**Amaya 2015**, discussion and Table 2, https://doi.org/10.1371/journal.pone.0129952.

In part, from files supplied by Marco:

| Source | Use here |
| --- | --- |
| Rezvani-Sharif 2018, thesis, Macquarie University. Chapters 3, 4 and 6 are removed from the public copy; published as https://doi.org/10.1007/s13239-018-0370-1 and https://doi.org/10.1007/s11517-018-1910-4, and chapter 6 as the paper below | Question 6. Human |
| Rezvani-Sharif 2016, https://doi.org/10.1007/s11517-016-1600-z. Full text and Fig. 4 | Question 4. Flat sections, linear material, no measured growth of cracks. The text gives a loss of 10 to 14% of life for a mean pressure of 93 to 133 mmHg; the curves of Fig. 4a show 20 to 24% |
| Zareh 2019, https://doi.org/10.1007/s13239-019-00413-6 | Question 4. Its outer wall cannot move, so stresses are indicative |
| Paritala 2020, https://doi.org/10.3389/fbioe.2020.00060 | Question 4. Plaque from four patients |
| Brown 2016, https://doi.org/10.1038/nrcardio.2015.203 | Question 1. Review; accepted manuscript |
| Ohayon 2014, https://doi.org/10.1007/s10439-013-0888-1 | Background: above 10% stretch the endothelium reacts to lower shear (cited there); wall stiffness as a further factor of location |
| Wang 2025, https://doi.org/10.1038/s44325-025-00048-8 | Background, rupture and erosion |
| Kim and Weber 2021, https://doi.org/10.4070/kcj.2021.0227 | Background, pulse pressure and coronary disease in patients |
| Li 2023, https://doi.org/10.1016/j.jcin.2023.02.012 | For the human stage: strain above 12% of the lesion went with later infarction (risk 7.3 times; 44 patients, 132 controls) |
| Roy 2024, https://doi.org/10.1063/5.0226771 | For the human stage: rigid against moving wall differs most beyond the narrowing |
| Baek 2026, https://doi.org/10.1186/s40580-026-00567-9 | Not used: slope of the plaque and shear in patients, no heartbeat data |

Abstracts from PubMed: Cardamone 2010, https://doi.org/10.1093/imammb/dqq001; Meyer 1996, https://doi.org/10.1161/01.res.79.3.532;
Thubrikar 1988, https://doi.org/10.1161/01.atv.8.4.410; Custodis 2008, https://doi.org/10.1161/CIRCULATIONAHA.107.746537;
Schirmer 2012, https://doi.org/10.1093/eurheartj/ehr255; Yang 2000, https://doi.org/10.1016/S0002-9440(10)65051-1;
Qiu 2000, https://doi.org/10.1159/000025726; Dancu 2004, https://doi.org/10.1161/01.ATV.0000143855.85343.0e;
Nissen 1978, https://doi.org/10.1073/pnas.75.1.451; Camp 2011, https://doi.org/10.1021/ja110098b;
Saini 2020, https://doi.org/10.1016/j.matbio.2019.06.001.

Pedrigi 2016, Patel 2021, Pfaller 2024, Eberth 2009a and Ferruzzi 2011: see `docs/flow-and-mechanics.md`. Ding 2010, Steffensen 2015 and
von der Thüsen 2001: in the register.
