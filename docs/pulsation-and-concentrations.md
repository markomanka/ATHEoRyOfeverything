# Pulsation, distortion and concentrations: first principles, and what the codes must keep

> **Note of 30 December 2026.** The dilution by growth, 3% a day, uses the growth of the lipid stain, not of the intima:
> it may be up to 2.3 times higher (`docs/corrections-2026-12-30.md`, row 11). The requirements stand as written. The
> text below is left as written.

27 December 2026, Marco Manca (drafted with Claude). The question came from the work on the BioDynaMo
fork: do pulsation and changes of volume and space alter the concentration of substances in the wall, and
can they produce patterns? No study of plaques answers it, so this page starts from conservation of
matter, from the two arteries where it was measured, and from other tissues. **No rule, test or prediction of the model changes here.**

Each statement is **measured**, **model**, **computed** or **assumed**. Computed numbers come from
`model/volume/pulsation_numbers.py`.

## In short

1. **Pulsation raises the entry of a protein into an artery. That is measured.** In pig aorta in a bath, a pulsing pressure raised albumin
   uptake up to 5.8 times over the same steady pressure; at a normal pulse, about 2 to 3 times (Batten & Newman 1980).
2. **The averages of steady pressures cannot explain it.** Even a steady 150 mmHg gave only 2.1 times. So the beat itself counts.
3. **A simple mechanism gives the right size:** water drawn in and pushed out through the endothelium at each beat. With nothing
   adjusted it matches the data at 5 Hz, and is 1.4 to 1.6 times too high at 1 and 11 Hz. An idea that survived a first test, not a finding.
4. **Inside the matrix, large molecules can be pumped too.** Measured in gels and cartilage, 6 to 16 times. For the artery our calculation gives only
   -2 to +3%, but it fails on those gels, so it rules nothing out.
5. **Concentrations cannot follow a single beat.** Averages over the beat are enough, taken in the tissue and not at a fixed point in space.
6. **A wall moving through a fixed grid can create a false pump.** This is the most urgent point for the codes.
7. **Growth is a distortion too.** Between two flow solutions the wall may gain 10% of its area: amounts must be kept and concentrations must fall.
8. **The heartbeat draws no pattern by itself.** Uneven pulse and stretch, and cells that react to stretch, can.
9. **In our mouse the pulse cannot place the lesion upstream by being higher there** (computed: 1%). By being lost inside and beyond the collar, it may explain why
   little grows elsewhere.

## 1. What conservation says

A substance in the tissue obeys one balance: what a piece of tissue holds changes only by what crosses its
borders and by what cells make or remove. Motion enters in five ways.

| Way | What happens | Size in the healthy mouse carotid |
| --- | --- | --- |
| Shape | A stretched wall is thinner and larger, so easier to cross | 18% easier at the widest moment, 0.4% on average (computed) |
| Volume | Water leaves or enters; what cannot leave with it becomes more concentrated | Up to about 4% of the volume, within 5 µm of a free surface; 0.1% under intact endothelium (computed) |
| Water carried back and forth | It carries substances, large ones less than water | See sections 2 and 3 |
| Passage through the endothelium | Water that goes in carries blood concentrations, water that comes out carries those of the wall | See section 4 |
| Growth | New volume dilutes what is held | 3% a day, 10% between two flow solutions (computed) |

**Time decides what can follow.** In one heartbeat of the mouse LDL diffuses 0.1 to 0.4 µm and a small signal
2.5 µm, in a wall of 32 µm. In 10 seconds, 1 to 3 and 23 µm. A signal crosses the wall in about 20 seconds, LDL in a quarter of an
hour to 3 hours (computed, two measured or fitted diffusion coefficients: Truskey 1992, Zeng 2007).

**Depth depends on the rhythm.** The beat moves water in a layer of about 5 µm. A rhythm of 0.1 Hz, such as the slow
contractions of brain arteries, would reach 44 µm, the whole wall (computed).

## 2. What experiments show

| Tissue | Finding | What carries over |
| --- | --- | --- |
| **Pig aorta in a bath**, mean 50 mmHg, one hour (Batten & Newman 1980) | Albumin uptake grew with the pressure swing: up to 3.2 times at 1 Hz, 5.8 at 5 Hz, 3.6 at 11 Hz. **Measured**, 25 vessels | **The closest to our question: an artery, a pulse, a protein.** Limits in section 4 |
| **Dog aorta, narrowed, living animal** (Newman 1977) | Albumin uptake rose just upstream, up to 4 times, and fell downstream. **Measured** | Close to our collar. The pulse is the authors' explanation, not a measurement. Section 4 |
| Agarose gel, 1 Hz, ±5% on 15% (Albro 2008) | After 40 h, 70 kDa 6.6 times and 500 kDa 16 times the level without loading; 10 kDa 1.15 times. It vanished when loading stopped. **Measured** | A water-filled mesh, surface free, no cells |
| The same gel, leaving (Albro 2010) | Loading did not speed up the exit. **Measured** | The effect may favour entry |
| Calf cartilage with vessel canals, 0.2 Hz, ±10% on 10% (Albro 2011) | After 20 h, 10 kDa 6.1, 70 kDa 9.0, transferrin (80 kDa) 5.5 times; a 0.3 kDa dye 1.0. Already visible at the canals after 30 seconds. **Measured** | A real, dense matrix fed by canals. But frozen tissue, and leaky or no endothelium |
| Rabbit aorta in a bath (Meyer 1996) | LDL in the wall rose about 9 times from 70 to 120 mmHg, not at all inside a rigid sleeve. **Measured**, steady pressure | Stretch opens the wall. Steady, so silent on the beat |
| Brain, spaces around arteries (Mestre 2018, Causemann 2026, Aldea 2019) | Wall motion drives fluid. The heartbeat drives least and slow rhythms most. Mestre **measured**, the others **model** | The ranking of rhythms. Not the sizes: those spaces are open channels |
| Oscillating flow in open or porous channels (Troyetsky 2021) | Oscillation adds up to 5% to diffusion in an open channel, practically nothing in a porous one. **Model** | Shaking the water inside a mesh does not mix it |

The conditions of the gels are the ones that matter: a surface open to the source, a molecule much slower in the tissue than in water, water that can
leave the tissue, and several percent of change in volume. Healthy arteries meet the second. Where the endothelium is lost or leaky, at the outer face, and along
small vessels growing into a plaque, the others may be met too.

## 3. A disagreement we cannot settle, and why it matters for the codes

The published theory of those gels predicts the pumping (Mauck 2003, abstract; equations in Albro 2010). We solved its equations in two ways that differ in one
point only: where the outside concentration is applied.

| Gel, substance | Measured, 40 h | Edge fixed in space | Edge attached to the gel |
| --- | --- | --- | --- |
| 6%, 70 kDa | 2.1 | 2.7 | 0.8 |
| 7%, 70 kDa | 6.6 | 3.4 | 0.6 |
| 7%, 10 kDa | 1.15 | 1.10 | 1.00 |
| 9%, 70 kDa | 14 | 12.8 | 0.5 |

(2 January 2027: with the hindrance factor defined as D / D0 in every part of the script, the third column reads 2.7, 3.5, 1.1
and 12.9. Nothing else changes. `docs/repairs-0.3.md`, section 2.)

(Values below 1: not yet full after 40 hours. Without loading the last column would be the same.)

- **With the edge fixed in space**, as published, theory and experiment agree fairly well.
- **With the edge moving with the gel**, as it does in reality, the same equations give no pumping at all. The rim moves about 50 µm, and
  the substance diffuses less than 3 µm in the same time, so the fixed edge is not a small approximation.
- **The experiment is not in doubt.** Something real pumps, and we do not know what our version leaves out.
- **The code of the same authors that follows the moving tissue does not settle it** (Ateshian 2011, full text). Its equations are those of our last
  column, and on its own test, one compression of 20% then held, we agree: 1.25 times the bath against 1.26. But the
  paper shows no repeated loading. It refers to the earlier theory for the pumping.

**For BioDynaMo this is not a detail.** The lumen surface of the carotid moves about 20 µm each beat. If substances live on a
grid fixed in space and the wall moves through it, a pump appears by itself, of a size nobody chose. If it should exist, it must be
put in on purpose and measured.

## 4. The artery

**Inside the wall** (computed; wall as a wet elastic layer, equal in all directions, moving with the tissue). The beat changes the LDL
held by -0.5% with intact endothelium and by -1.4% without. A rhythm of 0.1 Hz as strong as the beat: up to +3% for a small signal.
Over the measured range of compressibility: -2 to +3%. Section 3 tells how far to trust this.

**Through the endothelium: what was measured.** Uptake over that of a steady 50 mmHg (Batten & Newman 1980, from their table, lines of best fit and Fig. 3):

| | 1 Hz | 5 Hz | 11 Hz | Steady 100 mmHg | Steady 150 mmHg |
| --- | --- | --- | --- | --- | --- |
| At a normal pulse (21 mmHg up and down) | 1.9 | 3.2 | 2.3 | 1.7 | 2.1 |
| Highest found (39 to 45 mmHg up and down) | 3.2 | 5.8 | 3.6 | | |

**Limits.** Mean pressure was 50 mmHg, half of normal, because vessels leaked at higher pressure. The largest swings nearly emptied the vessel. The bath held salts without
protein, which may make endothelium leakier. Albumin is not LDL. Shear pulsed too, more at higher frequency; the
authors judge it secondary. The endothelium passed two tests, but was not looked at closely.

**What could do it** (computed, an idea). When the wall is stretched, water is drawn in; when it recoils, water is pushed out. In: blood
concentration. Out: the same water, with the low concentration of the wall. If the swing exceeds the steady flow, the substance gains.

| | Measured over idea, median | Idea, normal pulse |
| --- | --- | --- |
| Pig, 1 Hz | 0.62 | |
| Pig, 5 Hz | 1.03 | |
| Pig, 11 Hz | 0.70 | |
| Pig, brought to a normal mean pressure | | ×1.8 |
| Mouse carotid, normal pressure | | ×1.3, and none below half of the normal pulse |
| Same, with the thicker wall of the rabbit | | ×2.6 |

- **Nothing was adjusted**, but the water conductances are from rabbits and the wall is taken as equally elastic in all directions. The agreement at 5 Hz may be luck.
- **It does not explain why 5 Hz did better than 1 Hz** (significant; 5 against 11 Hz was not). The authors point to another mechanism, vesicles crossing the cell, that has a preferred
  frequency (theory of Weinbaum and Caro, cited there). They also think proteins cross by diffusion more than with water. The two can be told apart: see section 7.
- **Inside a rigid collar both disappear**, because the wall does not stretch. This adds to the steady effect of stretch (Meyer 1996).
- LDL entry measured in living animals already contains the pulse. **It must not be added on top of a fitted entry**, only as a change relative to the healthy vessel.

**What a narrowing does in a living animal** (Newman 1977, dogs, abdominal aorta, 40 mm above its end). Albumin uptake against dogs with a loose band:

| Place or time | Uptake |
| --- | --- |
| Just upstream, area left 0.15 to 0.16 (read from Fig. 5) | 1.4 times after 3 hours, 2.3 after 1 week, 3.6 after 4 weeks |
| Farther upstream, at the kidneys | Normal again |
| Narrow band touching the narrowing, wall held still | Spared |
| Downstream | Below normal |
| Upstream, narrowing removed just before the test | Still 3.6 times, 3 dogs |

- **The authors blame the higher pulse upstream**, because shear should fall on both sides alike. They did not measure the pulse in these dogs; an earlier
  study of theirs did.
- **Part of the effect outlives its cause.** The endothelium itself changes over days to weeks. So entry is not only a matter of the present pulse.
- **The spared band fits stretch:** where the wall is held, nothing enters. In our mouse too the narrowest point lies some distance upstream of the collar.

**What it means for our lesion.** Can a *higher* pulse explain why plaque grows upstream of the collar? **Hardly, in the mouse** (computed). The carotid is about 10 mm long and
opens into the arch of the aorta, which sets its pressure; the pulse wave is 439 mm long. Even if the collar sent everything back, the pulse
would rise by 1% (10% for its third harmonic). In the dog conditions differ.

But the pulse may explain the other half: **why little grows downstream.** Shear is low on both sides. Upstream the pulse stays whole; inside the rigid collar the wall
does not stretch; downstream part of the pulse is lost. "Low shear *and* a full pulse" is true only upstream. In our model shear alone cannot
tell the two sides apart (`docs/behaviour-catalogue.md`, known limit of M0). On record as a rival, not a rule. It
needs one number we lack: how much of the pulse passes the collar.

**The healthy intima may breathe.** In rats it was 0.27, 0.15 and 0.12 µm thick at 50, 100 and 150 mmHg (Huang 1998, measured, steady pressure). Following
each beat would take about 66 nm of water; the endothelium lets through about 9. So it probably keeps an average thickness. A thick
lesion was not measured.

## 5. Patterns

- **The beat is too fast for cell signals.** A signal inside cells that takes about 5 minutes (Boocock 2020, epithelium, preprint) keeps less than a
  ten-thousandth of a swing at the heartbeat, and 0.5% at 0.1 Hz (computed). Cells can still sense the *size* of the swing.
- **The pulse wave is far too long** (439 mm) to leave bands in a 10 mm carotid.
- **Reflected waves can still make the pulse uneven**, higher just before a junction or a narrowing (Batten & Newman 1980).
- **Uneven stretch can draw patterns**: collar edges, soft plaque, shoulders. Wherever entry or pumping depends on stretch,
  concentrations will copy the map of stretch.
- **Cells that react to stretch and pull on their neighbours can make waves**, in epithelium: 50 to 90 minutes, 10 to 18 cells, only above a
  threshold (Boocock 2020, model with experiment); pulses that last need feedback (Staddon 2022, model). Not shown in smooth muscle in a wall.
- **Binding plus slow flow makes gradients** around single cells (Fleury 2006, model, abstract). Retained LDL and signals that bind to matrix are candidates.

## 6. Requirements for BioDynaMo and abm-io

They continue the list in `docs/heartbeat-and-growth.md`. Names and limits are provisional.

| Requirement | Accuracy | Test | Rests on | From |
| --- | --- | --- | --- | --- |
| **R9** Substances belong to the tissue. They move with it, and the blood concentration is applied on the moving surface | Profile unchanged within 0.1% | Move a slab with a gradient back and forth by 20 µm, no swelling, 1,000 times: nothing may change | Computed (section 3) | First moving wall |
| **R10** When a volume changes, amounts are kept and concentrations change. Free and held substances are separate | Totals within 0.1%, as R3 | Swell a closed box by 10%: concentrations fall by 9.1%, amounts stay | Conservation | 0.4.0 |
| **R11** Substances are solved on the state averaged over the beat, not beat by beat | 3% of the content | The script of this page, frame of the tissue | Computed | 0.4.0 |
| **R12** Room for a factor on the entry of each substance, by place and time, relative to the healthy vessel. **Set to 1** | Exact at 1; room up to 10 | Factor 1 reproduces the run without it | Measured in pig aorta, 2 to 6 times, and upstream of a narrowing in dogs, growing over 4 weeks; size in the mouse unknown | Format 0.4.0 |
| **R13** Room for an inward or outward drift and for a factor on diffusion, by place, direction and substance. **Set to 0 and 1** | 1% | Steady profile between a fixed value and a closed end: exp(drift × distance / diffusion) | Measured in gels and cartilage, not in arteries | Format 0.4.0 |
| **R14** Each stored field says: per volume of tissue or of water, or an amount; averaged over the beat or at a moment; attached to tissue or to space; free or held; unit | None missing | Reading a file without one of these fails | Sections 1 and 3 | Format 0.4.0 |
| **R15** (explained below) Making the grid of the substances again | Amounts: exact. Held: not on the grid; if unavoidable, 0.5% each time and 5% over the run. Free: 5% each time, then at least ten minutes of diffusion before cells read them | Known profiles, moved once and ten times; restart in two cases (below) | Computed; limits assumed | First moving wall |
| **D5** Frequency and size of a slow rhythm (0.01 to 0.3 Hz), next to heart rate | — | — | Measured in brain arteries (Skøtt 2025), unknown in the carotid | When measured |
| **D6** If cells ever signal through stretch: steps of 5 minutes at most, grid at most a tenth of the wavelength | — | Halve both | Boocock 2020 | With that rule |

**For BioDynaMo:** R9 first. The grid is attached to the tissue (tested by the fork on 27 December 2026; see below, R15). **For abm-io:** R12, R13 and R14 are fields to
reserve. Not asked for: water flow solved inside the wall, or substances solved within the beat.

### The grid of the substances: answer to the fork, 27 December 2026

The fork ran the test of R9 on a slab of 34 µm. On a grid fixed in space no method passed: after 1,000 round trips at least 40% of the
profile was wrong, even with methods that keep amounts exactly. **So substances live on a grid attached to the tissue.** What remains
is the step where that grid, distorted by growth, is made again. Numbers: `model/volume/regrid_error.py`.

**Error:** sum of the absolute differences of concentration, over the total, before and after, on the same tissue.

| Kind | Each new grid | Whole run | Why |
| --- | --- | --- | --- |
| Amounts, all kinds, also by section along the vessel | Exact, up to rounding | Exact | Cut the old voxels, hand each piece to the new ones |
| Free (LDL in the fluid, signals) | 5% | No sum needed | Diffusion erases it: to a third within 36 minutes for the slowest case, much less for small errors |
| Held (retained LDL, crystals, matrix) | **Not on the grid.** If unavoidable, 0.5% | 5%, sum of all | Nothing erases it. It would slowly move lipid in depth by itself |

After a new grid, diffusion runs for at least ten minutes of model time before cells read the free substances, with voxels of 3 µm at most. The limits are assumed; the fading is computed.

**Amended on 27 December 2026: ten minutes, not one hour.** For the slowest free substance (LDL) and peaks that fall to a third over 3 to 10 µm, the worst error of 200 new grids is 17% at once and
0.7% after ten minutes with voxels of 3 µm; 5% and 0.1% with 1.5 µm.

**Order of a step, agreed with the fork and abm-io:** cells act on the old grid; the wall moves, the grid is made again if needed, and flow is solved again if due; substances diffuse for the whole step; the checkpoint is
written. Cells never wait, and no last values are saved, for any step of ten minutes or more. What cells release or take up is placed as an amount before the wall
moves. Before the first step substances diffuse once. The checkpoint also holds the grid and the map (below).

**Corrected on 28 December 2026, after abm-io and the fork: the checkpoint holds the map, not only the deformation.** The map says where each point of the grid is in the tissue as it is now. The
deformation F says how much a voxel has stretched, not where it is, and cells need the place to know which voxel they are in. F is always worked out from the map, never the reverse, and it is not updated step by
step. The time at which the grid was made is not needed.

**Restart test.** A run stopped at a checkpoint and started again must equal, to the last digit, a run never stopped, in two cases:

1. the checkpoint falls right after a new grid;
2. the checkpoint falls between two new grids.

Reported by abm-io on 27 December 2026: a toy in one dimension passes both. Without the map the same toy restarts with no warning and gives a different run, so a checkpoint without the map must be refused.

**What one new grid costs** (computed, one way, amounts exact, each voxel with a slope, mean of 200 offsets). Widths of soft layers are at half height.

| Profile | Voxels 1.5 µm | Voxels 3 µm |
| --- | --- | --- |
| Free LDL, falling over 10 µm | below 0.05% | 0.1% |
| Held, soft, 10 µm wide | 0.2% | 1.4% |
| Held, soft, 6 µm wide | 0.8% | 5% |
| Held, soft, 3 µm wide | 5% | 20% |
| Held, sharp edges, 12 µm wide | 2.6% | 4.6% |
| Held, sharp edges, 6 µm wide | 5% | 9% |

The fork's own test gives 1.6, 7.4, 3.5 and 6.9% for the layers of 6, 3, 12 (sharp) and 6 µm (sharp) at 1.5 µm: the same picture, a little higher.

**So held substances travel with cells or points of matter. That is the rule**, for crystals, matrix and the LDL held on it. Sharp edges are out of reach for voxels of this size, and
crystals and the border of a core may well be sharp. The exception is a soft layer at least seven voxels wide at half height.

**Corrected on 27 December 2026, after the fork's reply.** The first version allowed 1% for each new grid. With up to ten grids that makes 10%, twice the limit
of the run: hence 0.5%. It also called "about 6 µm" a layer that measures 5 µm at half height.

**The equation on the grid** (asked by the fork, checked on a sheared and unevenly stretched grid). With F the deformation since the last grid, J its change of volume, c the concentration in the *water* of
the tissue as it is now, and φ the share of water:

    d(J φ c)/dt = Div( J F⁻¹ (φ D) F⁻ᵀ Grad c ) + J × (made - removed, per volume of tissue as it is now)

Div and Grad are taken on the grid. Where φ is the same everywhere it drops out, and the amount per voxel is J c. Where it differs, as between a fatty core and the tissue around it, it must stay:
diffusion evens out the concentration in the water, not in the tissue. A drift (R13) adds -Div( J F⁻¹ v φ c ).

**When to make it again:** when a voxel has doubled its volume, or one side is twice as stretched as another. The intima doubled three times between
days 14 and 56 (Ding 2010), so fewer than ten times in a run (estimate). With held
substances off the grid, this touches the free ones only.

**Which shape the grid is attached to.** Not the unloaded vessel: **the wall at its average pressure, as it was when the grid was last made.** Two reasons. The diffusion
coefficients we have were measured in walls under pressure (Truskey 1992), so they hold there, equal in all directions, and direction enters only through growth since then.
And the heartbeat, being averaged (R11), never distorts it.

**New tissue brings volume, not substance.** Amounts stay, free concentrations fall and diffusion refills them; held concentrations fall and stay low until something new is held.

## Amendment of 1 January 2027: dilution by growth, and how often the grid is made again

Recomputed after `docs/corrections-2026-12-30.md`, row 11: `model/volume/growth_rate_numbers.py`. Asked by the fork on
30 December 2026 and by abm-io on 30 December 2026 and 1 January 2027.

**Dilution by growth** is 3.0 to 6.8% a day, not 3%: the intima grows by 1,700 to 4,100 µm² per day in life. Between two
flow solutions it stays at about 10%, because a solution is due at 3% of the lumen area, whatever the rate.

**"The intima doubled three times between days 14 and 56" is the intima's figure**, not the lipid stain's: 21 to
171 ×10³ µm² (Ding 2010), 3.0 doublings, 2.6 to 3.7 within the standard error of day 14. The lipid stain would give 5.8.

**How often the grid is made again does not depend on the growth rate**, only on how many times the tissue doubles and how far
the surface moves inward. From a healthy wall to the end of the run, when three quarters of the lumen are gone (computed on a ring):

| Where the growth happens | Times the grid is made again |
| --- | --- |
| Spread through the intima | 8 (8 or 9 if the space inside the lamina doubles: along with the lesion, or from the start) |
| In a layer 50, 40 or 30 µm deep under the surface | 9, 9, 11 |
| In a layer 20 or 10 µm deep | 13, 21 |

**Corrected later on 1 January 2027, after the fork.** The first counts (7 and 8; 7, 8, 9; 12, 20) used the doubling of
volume alone. The stretch rule of section 6 always comes first at the surface: as it moves inward a voxel there shortens
around the circumference while it thickens along the radius. The fork and abm-io find the same counts by their own
calculations.

These are worst cases: all growth by division or swelling inside tissue. Cells that enter at the surface add tissue
without stretching what is there. So "fewer than ten" holds for growth spread through the intima, or in a layer at least
40 µm deep (at 39 it is ten). An uneven lesion also shears the grid and may need more. Where the 3D model puts division is not decided (`docs/translation-ledger.md`, G6).

**R15, made explicit.** The limit for held substances is the sum over the run, 5%. Each run counts how often its grid is
made again and reports the sum; 0.5% each time is enough only while they are ten or fewer. With held substances off the
grid, as R15 prefers, nothing rests on the count.

## 7. What would settle it

A mouse carotid in a bath, fed from the lumen with LDL and with dextrans of 10 and 70 kDa, a few hours: steady pressure; the same mean with
an 8 Hz pulse; the same with a 0.1 Hz rhythm; each with and without endothelium, and once inside a rigid sleeve. In the living mouse: pulse and albumin uptake on both
sides of the collar at 3 hours and 1 week. Written before any such data:

| If | LDL and albumin, endothelium intact | 70 kDa, endothelium removed |
| --- | --- | --- |
| Water back and forth is the cause | Mouse: ×1.0 to 1.3 at the normal pulse, no change below half of it. Lower mean pressure, larger effect. Same factor for all large molecules | Within 2% of steady |
| Vesicles are the cause | A preferred frequency; no dependence on mean pressure expected; gone in the cold | As steady |
| The matrix pumps, as in gels | Not predicted | Clearly above steady, more than for 10 kDa |
| Pulse does not matter | As steady at the same mean. **Already unlikely, after the pig** | As steady |

For the collar: if the pulse counts, uptake falls below normal downstream and inside, and changes little upstream in the first hours.
The rigid sleeve should cancel all of it. **Refuted:** the idea of water back and forth, if the factor does not fall when mean pressure rises with the same pulse;
our calculation inside the wall, if anything without endothelium moves by more than 10%.

## Left out on purpose

- Electric charge of the matrix and osmotic swelling.
- A wall that is stiffer in one direction: stretched fibres can squeeze water out instead of drawing it in, which changes the sign of the swing, not
  the idea.
- Drainage through the outer wall and lymphatics. Slow rhythms may matter there; it belongs to M4.
- Folding of single cells around stretched fibres.

## Papers, and how far each was read

Read in full text (figures seen only where stated):

- **Albro 2008.** Dynamic loading of deformable porous media can induce active solute transport. https://doi.org/10.1016/j.jbiomech.2008.08.023
- **Albro 2010.** Validation of theoretical framework explaining active solute uptake. https://doi.org/10.1016/j.jbiomech.2010.04.041. Equations, properties and results.
- **Albro 2011.** Dynamic loading of immature epiphyseal cartilage pumps nutrients out of vascular canals. https://doi.org/10.1016/j.jbiomech.2011.03.026
- **Ateshian 2011.** Finite element implementation of mechanochemical phenomena in neutral deformable porous media. https://doi.org/10.1115/1.4004810. File supplied by Marco; Figs. 5 and 6 seen.
- **Batten & Newman 1980.** Influence of static and oscillatory pressure/strain on albumin uptake by the pig thoracic aorta. https://doi.org/10.1093/cvr/14.10.590. File supplied by Marco; Table and Figs. 2 to 7 seen.
- **Newman 1977.** Influence of experimental stenosis on uptake of albumin by the abdominal aorta. https://doi.org/10.1016/0021-9150(77)90102-2. File supplied by Marco; Figs. 3 and 5 seen.
- **Cocciolone 2019.** Water and dextran through the mouse carotid, endothelium removed. https://doi.org/10.1115/1.4042173. The authors warn that their value may be too high.

Passages with numbers:

- **Aldea 2019**, https://doi.org/10.3389/fnagi.2019.00001; **Boocock 2020**, preprint, https://doi.org/10.1101/2020.05.15.096479; **Causemann 2026**, https://doi.org/10.1038/s41467-026-77174-z;
  **Mestre 2018**, https://doi.org/10.1038/s41467-018-07318-3; **Skøtt 2025**, https://doi.org/10.1117/1.NPh.12.S2.S22804; **Staddon 2022**, https://doi.org/10.1371/journal.pcbi.1009981;
  **Troyetsky 2021**, https://doi.org/10.1038/s41598-021-83951-1.
- Read the same way and not used for a number: **Thomas 2019**, https://doi.org/10.1098/rsif.2019.0572 (open or porous spaces in the brain); **Thiagarajan 2022**, https://doi.org/10.1016/j.isci.2022.105053 and
  **Banerjee 2026**, https://arxiv.org/abs/2509.19024 (pulsating tissues); **Meki 2023**, https://doi.org/10.1159/000524317 (vascular cells need the pulse); **Comerford 2008**, https://doi.org/10.1115/1.2838026 (ATP at the endothelium: steady
  transport gives the average); **Dowding 2018**, https://doi.org/10.3389/fphys.2018.01528 (calcium waves).

Abstract only, from PubMed:

- **Chuong & Fung 1984**, https://doi.org/10.1016/0021-9290(84)90077-0 (rabbit aorta: 0.5 to 1.26% of the volume lost per 10 kPa); **Fleury 2006**, https://doi.org/10.1529/biophysj.105.080192;
  **Huang 1998**, https://doi.org/10.1115/1.2798017; **Mauck 2003**, https://doi.org/10.1115/1.1611512 (a correction exists, not seen); **Meyer 1996**, https://doi.org/10.1161/01.res.79.3.532;
  **Tedgui & Lever 1984**, https://doi.org/10.1152/ajpheart.1984.247.5.H784; **Truskey 1992**, https://doi.org/10.1161/01.res.71.4.883 (rabbit); **Zeng 2007**, https://doi.org/10.1152/ajpheart.00608.2006 (heart valve, fitted).
