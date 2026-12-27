# Flow, wall mechanics and a vessel that deforms

27 December 2026, Marco Manca. What this project needs from flow and wall
mechanics, what the literature already settles, and what to compute first. It
starts from a note exchanged with the work on the BioDynaMo fork. **This is not a
test plan:** the experiment below gets its own dated plan, with pass marks, before
any solver runs. What the heartbeat does to cells, and how growth moves the wall:
`docs/heartbeat-and-growth.md`. Numbers marked (computed) come from
`model/volume/flow_numbers.py` and `model/endothelium/flow_exchange.py`.

## Two deformations, kept apart

| | Heartbeat | Growth |
| --- | --- | --- |
| Time | 0.12 s, reversible | Days to weeks, permanent |
| Solved | Outside BioDynaMo, for one cycle, on the current geometry | In the model: tissue added or lost moves the lumen, cells, matrix and fields |
| Reaches the cells as | Fields on the wall: mean shear, change of its direction, cyclic stretch | New positions |

A space that deforms continuously is not needed for this model. The map in
`model/volume/deformation.py` is the starting point for growth, not the solution:
it carries a finished vessel to the slide at constant tissue area. Growth needs the
same map with tissue added where it forms, cells and amounts conserved, and
concentrations diluted by the change of volume. The model also keeps the outer
wall fixed, so it cannot yet show outward remodelling.

## What the literature settles

1. **Upstream of the collar, only the size of the shear matters, not its
   direction.** Pulsatile flow was computed in seven ApoE−/− mice with a tapered
   cuff: changes of direction were negligible upstream and large downstream, where
   a vortex comes and goes with the beat (Pedrigi 2016). Our numbers agree:
   Reynolds 11 upstream, Womersley 1 (computed). Steady flow is enough there. In the
   aortic arch it is not: averaging the pulse changed the shear pattern and removed
   the oscillation (Thon 2018, one mouse, mean Reynolds number 92).
2. **Wall motion changes the shear little.** About −11% over the whole artery in one
   mouse, which cancels in *relative* shear; −24% over soft plaque, which does not
   (Patel 2021). In the arch the effect was minor (Thon 2018). A rigid wall will do.
3. **Permanent narrowing changes the shear a lot** (Thon 2018). That is M6.
4. **LDL needs no flow term inside the wall.** Carried with the water that crosses
   the wall, it changed no species by more than 10%. *Through the endothelium* that
   water matters: it carries most of the LDL entry where shear is low (Thon 2018, a
   model). This bears on M1. It cannot place the lesion by itself: the collar costs
   about 9 mmHg (computed), so pressure hardly differs along the vessel.

## What stays open, and matters

**1. Did mean flow fall to 0.38, or only its peak?** M0 and M1 use 0.38, taken from
*peak systolic* velocity (Ding 2010). In Pedrigi 2016 the *mean* velocity upstream
of a cuff that takes 75% of the lumen fell only to 0.65 of baseline; with a tapered
cast mean flow fell to 0.73 (Xing 2018). Our collar takes
71%, and as a resistance in series it leaves 0.78 of the flow; to leave 0.38 the lumen
inside would have to be 175 µm, with shear there 8.9 times baseline against 2.7 to 3.6
measured (computed). Three explanations: the collar damps the pulse, so the peak falls
more than the mean; losses that Poiseuille flow leaves out; or a different experiment.
Nothing is changed until this is computed. If the mean is what falls less, shear
upstream has been set too low in every run so far.

**2. M3 is only half supported.** In Patel's maps cyclic stretch is close to zero
inside the cuff, as M3 says. It is highest just *downstream* (about 9 to 11%) and
moderate just upstream (6 to 8%), where most of the lipid lies (Fig. 4, uniform wall,
read by eye). One mouse, a tapered cuff, a vessel that already had plaque, and a peak
close to the end of the model. With our constrictive collar the vessel downstream stays
virtually unaltered (von der Thüsen 2001). So if the same map holds there, stretch alone
puts the lesion in the wrong place.

**3. Entry or retention (M1, M1r).** Thon 2018 and Caballero 2026 let low shear raise
the *permeability* of the endothelium, and their models place plaques reasonably. That
does not favour M1: retention under the same shear map would place them in the same
spot. Steffensen 2015 separates the two; location does not.

**4. How stiff is the mouse carotid?** Measured, but it differs from vessel to vessel.
Two studies from the same laboratory give constants for single carotids: seven of wild
type (Eberth 2009a) and seven of mgR/+ mice, whose carotids behave as wild type
(Ferruzzi 2011). Patel's inputs, by comparison:

| | Patel 2021 (inputs) | Eberth 2009a, wild type | Ferruzzi 2011, mgR/+ |
| --- | --- | --- | --- |
| Wall under pressure | 50 µm, assumed | 30 µm (25 to 39) (computed) | 38 µm (23 to 40) (computed) |
| Stretch along the vessel | About 1.3 (computed) | 1.71 | 1.69 ± 0.05 |
| Stress along the vessel | 40 kPa applied | 133 kPa (68 to 226) (computed) | 136 kPa (109 to 141) (computed) |
| Widening, 82 to 110 mmHg | 11.6% | 11% (2 to 13) (computed) | 12% (6 to 15) (computed) |

Medians and ranges over the seven vessels. Neither study reports the wall at rest, so it
is set to give the living lumen of 250 µm radius at diastole.

- **Around the vessel Patel's model is right; along it, it is far too slack**, and its
  wall is too thick. That matters at the edges of the collar, where the vessel bends.
- **Use single vessels, never the average.** The mean of Eberth's constants gives a wall
  that widens by 4%, less than six of its seven vessels. The experiment runs on several vessels,
  and the spread between them is part of the result.
- The units of Patel's stiffness are not stated. Read as kPa, a thin tube widens by 13
  to 15%, near their 11.6%; so kPa it is (computed).
- The printed blood viscosities (55 and 3.45 Pa·s) are a thousand times too high. Not
  to be copied.
- Prestress is computed with a normal wall and set to zero in plaque; otherwise soft
  plaque behaves as normal wall. This holds whatever the source.
- **Elastin holds the vessel's shape.** Without it the carotid at rest is 1.8 times as
  wide and 1.6 times as long, and stiff (Ferruzzi 2011). Breakdown of elastin under a
  plaque is therefore a candidate for outward remodelling. Not a rule; kept on record.

## The first experiment

Proposed **after the fifth part of 0.3 and before the port (0.4.0)**, because M0, M1,
M1r, M3 and M6 all rest on it. The M3 *rule* for cells stays in 0.6.0. Healthy vessel
with the collar, no plaque, no cells:

1. **Steady flow** in 3D against `shear.py`: upstream, at both edges of the collar,
   inside, downstream.
2. **One beat**: how much peak and mean fall upstream for the same collar (question 1),
   and whether the vortex seen downstream of Pedrigi's cuff exists at our lower
   Reynolds number.
3. **Cyclic stretch** along the vessel, with and without the collar.
4. **Checks set in advance:** for each vessel used, the widening and the stress along
   it in the table above; then the pattern of Patel's Fig. 4, which is itself a model.
5. **Question:** do shear and stretch single out different places? If they coincide,
   location cannot separate M3 from the others, and that is the result.

If step 1 changes little upstream, `shear.py` stays, with a documented reason.

## What the cells need

| Field | Where | When | For |
| --- | --- | --- | --- |
| Mean shear, relative to the healthy vessel | Each endothelial cell | At each growth exchange | M0, M1, M1r, M6 |
| Change of shear direction over a beat | Each endothelial cell, downstream only | Once, then only if the geometry changes much | Not a rule yet |
| Cyclic stretch around the vessel | Endothelium, and by depth in media and intima | At each growth exchange, once M3 exists | M3 |
| Pressure across the wall | One number per vessel | Once | M1, if entry carried by water is added |

**How often.** The Python model recomputes flow at every step (1 h). Tested on four
recorded fits with M6 on:

| Flow recomputed | Error of the intima, day 42 | Day 56 |
| --- | --- | --- |
| Every half hour (step halved) | At most 1.0% | At most 1.8% |
| Every 3 days | At most 1.6% | At most 1.4% |
| Every week | At most 3.9% | Up to 21% where the vessel closes |
| Every 2 weeks | At most 8.1% | Up to 62% where the vessel closes |

Halving the step brings no instability, unlike the one-exchange scheme of Pfaller 2024,
whose growth model jumps straight to equilibrium. Shear itself is less forgiving: once
three quarters of the lumen are gone, it is 50% off with an exchange every 3 days.
**Working rule: every 3 days, and sooner if the lumen area has changed by 3% anywhere**
(which is 4.7% of shear). It is a proposal to be tested again in 3D; the limits and
the test are in `docs/heartbeat-and-growth.md`, amendment.

One caution from Pfaller 2024: 3D and Poiseuille shear gave different growth once the
vessel was asymmetric. Their Poiseuille version uses the local radius at each point;
ours uses the area of the whole slice, so it gives one shear per slice. An eccentric
plaque needs the 3D field.

## How others did it

| Source | Useful here | Limit |
| --- | --- | --- |
| Warren 2025, human coronary, idealised | One mesh for flow, wall and cells; FEBio for both; growth moves the nodes; exchange every 15 steps of 6 h (3.75 days) | Cells have no position inside an element of 0.25 mm. Two runs per case |
| Caballero 2026, pig coronaries | One artery to calibrate, three to test | The mean error of wall thickening, 0.13 mm, is more than half of the thickening itself in low-shear sectors (0.20 to 0.25 mm). The test arteries come from two pigs, one of them the calibration pig, chosen for their large plaques. Geometry never updated |
| Pfaller 2024, mouse aorta | How to couple flow and growth so that they agree at each step | Aorta; growth only at equilibrium |

Tools, as hypotheses: FEBio first (flow, wall and growth in one program);
svMultiPhysics as an independent check. Files exchanged at each growth step. The wall mesh is
saved at each exchange, and the fluid mesh is made anew from it. Nothing
is installed or tested yet. Long runs go to a server or CI.

## Missing inputs

- Carotids of ApoE−/− mice: Omojola 2022 measured them (abstract only read).
- The wall at rest of the vessels in Eberth 2009a and Ferruzzi 2011.
- The true lumen inside the collar.

## References and how far each was read

- **Pedrigi 2016.** Influence of shear stress magnitude and direction on atherosclerotic plaque composition. R Soc Open Sci 3:160588. https://doi.org/10.1098/rsos.160588. Full text, figures not seen.
- **Patel 2021.** Considerations for analysis of endothelial shear stress and strain in FSI models of atherosclerosis. J Biomech 128:110720. https://doi.org/10.1016/j.jbiomech.2021.110720. Full text, Figs. 4 and 6; appendix not in hand. Its mouse comes from Pedrigi 2016.
- **Thon 2018.** Multiphysics modeling and quantification of early atherosclerosis. Dissertation, Technische Universität München. Sections 4.3 to 4.5 and 6.2 to 6.4, figures not seen. Published as https://doi.org/10.1007/s10237-017-0982-7, https://doi.org/10.1007/s11538-017-0367-1 and https://doi.org/10.1007/s11538-019-00646-5 (not read).
- **Warren 2025.** Bridging hemodynamics, tissue mechanics, and pathophysiology in coronary artery disease. J Biomech 183:112631. https://doi.org/10.1016/j.jbiomech.2025.112631. Full text, figures and supplement not seen.
- **Caballero 2026.** A personalized mechanobiology-driven multiscale model of atherosclerosis. Comput Biol Med 210:111715. https://doi.org/10.1016/j.compbiomed.2026.111715. Full text, figures not seen.
- **Pfaller 2024.** FSGe: a fast and strongly-coupled 3D fluid-solid-growth interaction method. Comput Methods Appl Mech Eng 431:117259. https://doi.org/10.1016/j.cma.2024.117259. Full text, figures not seen.
- **Eberth 2009a.** Mechanics of carotid arteries in a mouse model of Marfan syndrome. Ann Biomed Eng 37:1093-104. https://doi.org/10.1007/s10439-009-9686-1. Methods, results, discussion and Supplemental Table 1; figures and other tables not seen.
- **Ferruzzi 2011.** Mechanical assessment of elastin integrity in fibrillin-1-deficient carotid arteries: implications for Marfan syndrome. Cardiovasc Res 92:287-95. https://doi.org/10.1093/cvr/cvr195. Full text and tables; figures and supplement not seen.
- **Eberth 2009b.** Importance of pulsatility in hypertensive carotid artery growth and remodeling. J Hypertens 27:2010-21. https://doi.org/10.1097/HJH.0b013e32832e8dc8. Full text, figures not seen (abstract only until 27 December 2026): wall thickness followed pulse pressure (r 0.63), not mean pressure (r 0.02), but the side with the lower pulse thickened too; see `docs/heartbeat-and-growth.md`.
- **Omojola 2022.** Comparative analysis of arterial compliance in mice genetically null for cathepsins K, L, or S. J Biomech 143:111266. https://doi.org/10.1016/j.jbiomech.2022.111266. Abstract.
- Already in the register: **Ding 2010**, https://doi.org/10.1152/ajpheart.00308.2009; **Steffensen 2015**, https://doi.org/10.1161/ATVBAHA.115.305874; **von der Thüsen 2001**, https://doi.org/10.1161/01.CIR.103.8.1164; **Xing 2018**, https://doi.org/10.1098/rsos.171447.
