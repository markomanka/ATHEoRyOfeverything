# Vessel segment model: specification v1.0 (3D, mouse first)

26 November 2026 · Marco Manca

## Purpose and scope

The model is a 3D vessel segment, because plaques, their cells and their signals are 3D; it is compared with data the way pathology produces them, by cutting virtual sections and measuring each with the same code as real slides.

It starts in the mouse, as proof of concept, and moves to the human carotid once it holds. The mouse segment fits at cell resolution on a modest machine, 3D mouse data exist for comparison, and the CXCR4 and pDC findings to reproduce are mouse findings.

Three rules apply throughout:

- **Benchmarks are outputs, never initial conditions.** Regional patterns of cell subsets must emerge.
- **Development is a test.** Starting from one stage, the model should reach the next, measured as the data are measured.
- **Predictions come before new data.** New Maastricht measurements are requested only once the model holds against published data.

## Choosing the mouse site

The two mouse studies to reproduce settle the site: the pDC study used carotid arteries with a semi-constrictive collar, and the CXCR4 study the aortic root. The collared carotid comes first: a near-straight tube whose lesion forms at a place set by the collar, close in anatomy to the human target, and whose plaque was measured in 3D, as volume from sections every 100 µm.

| Site | Studies | What was measured | Geometry |
| --- | --- | --- | --- |
| Carotid with semi-constrictive collar | Daissormont 2011 (pDC) | Plaque volume from sections every 100 µm; core, cap smooth muscle cells, T cells | Near-straight tube with a collar; lesion position set by the collar |
| Aortic root | Bot 2014 (CXCR4); Daissormont 2011 (secondary) | Lesion area from sections every 20 µm; haemorrhage, neutrophils | Sinuses and valve leaflets: harder to describe |
| Arch with brachiocephalic branch | Jurtz 2020 | Plaque distribution in 3D | Curved tube with a branch: for later 3D comparisons |

The collar changes local flow, and lesions in this model form predominantly upstream of the collar (von der Thüsen 2001; Donners 2005), which becomes a test in itself. The aortic root follows as the second geometry, for the CXCR4 findings.

## Geometry in 3D

Every geometry, generated or imaged, ends up as one 3D volume in which each voxel holds a region label, the distance to the cap, and local coordinates along and around the vessel; the simulation only looks these up, so it needs no mesh code.

The volume is built at in vivo size, the pressurised and stretched vessel: for the mouse carotid a lumen 0.50 mm across (Ding 2010), about half of that on an immersion-fixed slide. Shear, diffusion and migration all depend on true lengths, so the shrinkage of histology is applied where it happens, at virtual sectioning, and targets taken from slides are converted to in vivo size with the same factors.

The parametric generator builds the volume from a few descriptions:

- **Centreline.** A curve with arc length s: for the collared carotid, a near-straight tube narrowed by the collar over a short length; for the arch later, a bend plus a branch leaving at angle α from position s_b, with its own centreline.
- **Cross-sections.** Perpendicular to the centreline, lumen and outer contours are described by a few Fourier terms in the angle θ, so walls need not be circular, and they change smoothly along s.
- **Wall layers.** Intima, media and adventitia thicknesses are fields over (s, θ), not constants.
- **Plaque.** A 3D body given by its thickness over the wall surface, h(s, θ) = H · a(s) · c(θ), where a(s) is the axial profile (length, peak position, separate upstream and downstream slopes) and c(θ) the circumferential one (eccentricity). These are the four parameters Hossain 2024 used for 3D plaques in a coronary tree: axial extent, maximum stenosis, skewness (where along the plaque the maximum sits) and eccentricity.
- **Cap and core.** Measured in depth from the lumen surface: the cap is the first t_cap of plaque, the core lies below it down to t_base above the IEL, wherever the plaque is thick enough.

The stages become 3D plaques that grow in length and around the vessel as well as in depth, following the two shapes Liu 2021 describes: early plaques cover part of the circumference and spread around it, while developed plaques form a near-complete ring with slanted, asymmetric ends. In 49 coronary plaques, surface area scaled with volume to the power 0.74 and length to the power 0.41.

Imaged geometries enter through the same volume: lumen, outer wall and plaque surfaces reconstructed from imaging (CT angiography as in Kigka 2018, MR vessel-wall imaging for carotids, micro-CT or light-sheet for mice) are voxelised outside the simulation.

## Regions in 3D

Shoulders exist at both ends of the plaque as well as at its sides, so upstream and downstream can be compared directly.

| Region | Definition |
| --- | --- |
| Lumen | Inside the lumen surface |
| Cap | The first t_cap of plaque depth, over the core |
| Necrotic core | Below the cap and t_base above the IEL, where the plaque is thick enough |
| Shoulder, left or right | Side edges of the plaque: where h changes fastest around the circumference (Pasterkamp 1999) |
| Shoulder, upstream or downstream | Ends of the plaque: where h changes fastest along the vessel, facing or away from the flow |
| Plaque base | Between core and IEL |
| Plaque-free wall | The rest of the intima |
| Media | IEL to EEL |
| Adventitia | EEL to the outer boundary |

Each voxel also records its vessel (main or branch) and its coordinates s, θ and depth, so any region can be split by position, for example inner versus outer curvature of the arch, or near versus far from the branch.

## Virtual histology

The model is measured where pathology measures: virtual sections are cut through the 3D segment at chosen positions, and each becomes a per-cell table read by the same code as a real slide.

*(The shared document includes a schematic: a vessel segment with three virtual sections and the 2D sections they produce.)*

Sections a short distance apart can show no plaque, a large eccentric one, or only its tail; which of these a slide shows depends on where it was cut.

- **Positions** follow each benchmark's own protocol: every 100 µm across the carotid plaque and every 20 µm in the aortic root for the mouse, as in Daissormont 2011; for the human carotid later, Funaki's sections at the bifurcation and 5 and 10 mm beyond it.
- **Thickness:** a section keeps the cells whose centre lies within half a cell diameter of the plane, comparable to counting nuclei on a slide a few micrometres thick.
- **Distance to the cap** is measured within the section plane, as on a slide; the full 3D distance is kept for analyses that only the model can do.
- **Sampling error becomes visible.** Cutting many sections across one simulated plaque shows how much a single slide can differ from the plaque it came from.
- **3D data are compared in 3D:** plaque volume along the segment, and immune content against plaque volume (Jurtz 2020).

### From the living vessel to the slide

A slide shows the vessel after two changes, modelled separately (model/volume/deformation.py):

- **Unloading.** On excision the vessel loses pressure and axial tension: it shortens, the lumen narrows and the wall thickens. Tissue volume is taken as conserved, so wall that shortens gains cross-sectional area by the same factor.
- **Processing.** Dehydration and embedding shrink the tissue by one factor, taken as equal in all directions.

Each histology dataset carries a protocol with three numbers: axial stretch, processing shrinkage and lumen radius factor. For immersion-fixed paraffin sections these are 1.63, 0.80 (assumed) and 0.50, giving an axial length factor of 0.49 (Xing 2018) and a tissue area factor of 1.04; for pressure-fixed cryosections (Ding 2010) all are close to 1.

Within a section each point moves along its ray from the lumen centre so that every piece of tissue changes area by the same factor, whatever the plaque shape. Three kinds of quantity are unaffected and are compared first: cell-type proportions, counts per region and area ratios, and the area depth fraction of a cell (the share of intima area between the lumen and the cell). Absolute distances and densities depend on the factors and are compared second, with the factors' uncertainty carried along.

Not modelled: different shrinkage of lipid core and media, and folding of the elastic laminae.

## Fields and flow

For the mouse, the fork's own diffusion grid fits: a segment of a few millimetres sits in a cube small enough for cell-scale voxels, about 34 million per substance for the 6.5 mm cube at 20 µm, most of them outside the vessel until the fork allows a grid that is not cubic. The lumen condition is imposed by resetting lumen voxels after each diffusion step, which the fork allows. For the human carotid later, a centimetre-scale cube would need billions of voxels, so a grid confined to the wall will be needed.

| Field | Lumen surface | Outer adventitia | Produced or consumed by cells |
| --- | --- | --- | --- |
| Oxygen | Fixed | Fixed (vasa vasorum) | Consumed |
| LDL and lipid | Plasma level, entry limited by endothelium | Zero flux | Taken up by macrophages and smooth muscle cells |
| Chemokines (e.g. CCL5) | Systemic level | Zero flux | Secreted, decaying |

Wall shear stress is an input to endothelial behaviour, not a field cells diffuse: in 3D it varies along the plaque, highest on its upstream side. It is computed outside the simulation by a steady-flow solver on the same geometry, as in Groen 2007, mapped onto the lumen surface, and recomputed when the lumen changes enough between stages. In a parametric flow study, plaques skewed upstream and eccentric carried the highest shear together with a steep positive shear gradient (Hossain 2024), consistent with upstream cap failure. For the collared carotid, a first estimate comes from steady Poiseuille flow in the local lumen (model/volume/shear.py): with the measured flow of 38.4 mm³/s it gives 10.9 Pa at baseline against 14.4 ± 9.4 Pa measured (Xing 2018), and 2.5 times baseline inside the collar against 2.7 to 3.6 measured (Ding 2010). Upstream of the collar shear falls to about 0.38 of baseline within two days and stays there. Because absolute values in the mouse exceed human ones, cells respond to shear relative to the animal's baseline. Shear in the arch is still a gap.

## Mouse development and tests

Stages S0 to S4 here are geometries of the plaque. Mechanism switches are named M0 to M5 and cell fates F1 to F5 (`docs/naming.md`).

In the mouse, development is measured in weeks of diet, which makes the whole sequence from healthy wall to established lesion simulable, unlike the decades of human disease.

| Weeks of diet | Lesion area | Other measures | Sources |
| --- | --- | --- | --- |
| 4 | — | Neutrophil infiltration peaks (Apoe−/− aorta); T cells 201 per mm² (ascending aorta) | Drechsler 2010; Roselaar 1996 |
| 9–11 | about 0.17 mm² | — | Zhang 2023; Ma 2013 |
| 12–14 | 0.45–0.47 mm² | T cells 69 per mm²; core 27% of lesion | Delsing 2011; Lee and Vázquez 2015 |
| about 13 | 0.56 mm² (ascending aorta) | T cells 51 per mm² | Roselaar 1996 |
| 20 | 0.74 mm² | — | Hoekstra 2021 |

Lesion areas are aortic root values, measured on sections, so they are compared with virtual sections of the model; most are tool-extracted and not yet verified.

Tests, all on outputs:

1. **Growth over weeks.** Lesion area in virtual sections follows the table, within the spread between studies; in the collar model, plaque area at maximal stenosis grows from about 58,500 to 76,700 µm² between weeks 5 and 9 while the lumen falls from 24,600 to 7,500 µm², both as measured on slides (Donners 2005), and inside the collar the vessel remodels outward by 18–33% (Baetta 2007).
2. **Where plaque forms in 3D.** Plaque concentrates in the arch and at the brachiocephalic branch rather than evenly along the aorta (Jurtz 2020).
3. **Immune content saturates.** Immune cells stop increasing while plaque volume keeps growing (Jurtz 2020, CD45).
4. **Order of arrival.** Neutrophils arrive early and T-cell density falls as lesions grow (Drechsler 2010, Roselaar 1996).
5. **The CXCR4 findings.** With CXCR4 blocked in bone-marrow cells, more aortic root lesions show haemorrhage at 6 weeks of diet (5 of 8 against 1 of 8) and somewhat more neutrophils (32 against 21 per lesion), while lesion size rises only by 10 weeks (Bot 2014).
6. **The pDC findings (carotid collar).** Carotid plaque volume grows from about 1.4×10⁷ to 3.3×10⁷ µm³ between weeks 4 and 7 after collar placement, and to 5.4×10⁷ with pDCs depleted, with a larger core, fewer cap smooth muscle cells and more T cells. pDCs themselves sit in the adventitia near vasa vasorum, almost never in the lesion (Daissormont 2011); depletion acts through the lymphoid module.
7. **Where the collar lesion forms.** Lesions form mainly upstream of the collar, as a result of the flow it creates, with adhesion molecules raised on both sides and eNOS lowered upstream; in LDLr−/− mice stenosis reaches about 61% at 6 weeks (von der Thüsen 2001).
8. **Section-to-section variability.** Repeated virtual sections of one plaque vary as much as serial sections of real ones.
9. **Shape follows size.** Plaques grown in the simulation keep scaling between length, surface area and volume close to the coronary values (area with volume to the 0.74, length to the 0.41; Liu 2021), and shift from partial to near-complete rings as they grow.
10. **Shear falls as the plaque grows.** Upstream of the device, absolute shear decreases between weeks 5 and 9 because flow falls faster than the lumen narrows (Xing 2018).
11. **Persistent low shear is required.** A collar removed after one day leaves no lesion eight weeks later (Ding 2010).
12. **Early sequence upstream of the collar.** MCP-1 rises within two days, before any structural change; macrophages then make up about 6%, 16% and 34% of the intima at 2, 4 and 8 weeks, while inside the collar the intima fills with smooth muscle cells and almost no macrophages (Ding 2010).
13. **Composition along the plaque.** The younger, upstream part is richer in macrophages (28% against 13% of plaque area) and the older part next to the device has the larger core (21% against 15%; Xing 2018).

## Parameters, mouse

Composition and growth are reasonably covered; the 3D anatomy of the mouse vessel is almost entirely missing and is the first gap to close.

| Parameter | Status | Where to look |
| --- | --- | --- |
| Lesion area by weeks of diet | In register (aortic root) | Verify full texts |
| Macrophage, smooth muscle and core share of lesion | In register: 14–25%, 7–16.5%, 27% | Verify full texts |
| T cells per mm² of lesion | In register: 38–69 (51–201 over time) | Verify full texts |
| Where plaque forms along the aorta | In register, qualitative (Jurtz 2020) | Their images and code, for quantities |
| Carotid lumen diameter and wall thickness; collar inner diameter and length (arch and branch anatomy later) | Outer diameter 0.36 mm, media of 3 cell layers; collar inner diameter 0.3 mm (about 30% stenosis). In vivo lumen diameter 0.50 mm (Ding 2010). On immersion-fixed slides: lumen radius about 125 µm, media about 25 µm, adventitia about 28 µm, converted to 13 and 16 µm in vivo (derived). Collar length 2.5 mm (Ding 2010) or 3 mm (Baetta 2007); Maastricht value missing | von der Thüsen 2001; Baetta 2007 (3 mm collar); the Maastricht protocol |
| Wall layer thicknesses and cell densities | Missing | Mouse histology, Maastricht |
| 3D plaque shape: length against thickness | Missing | Serial sections (Engster 2025 tool); light-sheet data |
| Wall shear stress in the mouse arch | Missing | Mouse flow modelling literature |
| Wall shear stress and flow, carotid with device | In register: baseline 14.4 Pa, flow 38.4 mm³/s, upstream 0.38 of baseline with the collar | Xing 2018 (tapered cast); Ding 2010 (collar; printed shear values suspect, ratios sound) |
| Factors from in vivo size to the slide | Axial 0.49 measured; lumen 0.50 derived; processing 0.80 assumed | The same vessels measured in vivo and on the slide; the fixation protocol of each dataset |

## Scale and where it runs

The collared mouse carotid is small enough to run at cell resolution on the laptop for development; the human carotid at cell resolution needs a large server, which is one more reason to start in the mouse.

| Configuration | Cells, order of magnitude | Where |
| --- | --- | --- |
| Geometry and labelling tests | None | Laptop, seconds |
| Mouse carotid with collar, a few millimetres | 10⁴ to 10⁵ | Laptop for development; dedicated machine for long series |
| Human carotid plaque region, about 1 cm | 10⁷ to 10⁸ | Large server |
| Human carotid segment, about 2 cm | above 10⁸ | Large server or cluster, or coarser agents |

The mouse figures use an in vivo outer diameter of 0.56 mm, a wall of about 30 µm over 6.5 mm, and an assumed 90,000 to 300,000 cells per mm³; the human figures use the advanced human stage (S4, scripts/geometry/stages.py) over the stated length.

## Existing code, and the human version

The code written so far serves the 3D model as follows.

| Component | Role in the 3D model |
| --- | --- |
| Reference register | Source of every parameter and benchmark |
| Per-cell table format and distance-to-cap profiles | Applied to each virtual section |
| Lumen and IEL fitting from cells | Applied to each virtual section |
| Cross-section geometry library | Reference for a section of the 3D geometry, and for its tests |
| Simulation scaffold (thin slab): placement, labelling, exports | Test harness; positions will be looked up in the 3D volume instead |
| Human stages S0–S4 and their transition tests | Starting geometries for the human version, as 3D plaques |

The human carotid follows once the mouse model holds. Its geometries would come from carotid MR vessel-wall imaging, the technique Groen 2007 used, ideally from a Maastricht cohort; the upstream failure test (Lovett 2003) and Funaki's section positions apply directly. The coronary studies inform plaque shape (Liu 2021) and the geometry of risk (Han 2022).

## Open questions

The first two decide the mouse geometry; the rest can follow.

- [ ] Collar length in the Maastricht protocol; von der Thüsen 2001 gives the inner diameter but not the length, and Baetta 2007 used 3 mm.
- [ ] Measured layer thicknesses to replace the derived ones (lumen, media and EEL areas from Baetta 2007 and Donners 2005 are now in the register).
- [ ] Does Maastricht hold mouse serial sections or 3D images that give plaque length as well as thickness?
- [ ] Mouse wall shear stress in the arch and at the branch, from published flow models.
- [ ] Which flow solver to use outside the simulation, on the same geometry, and how often to recompute as the lumen changes. First answers of 27 December 2026 in `docs/flow-and-mechanics.md`: FEBio to be tried first; every 3 days, or when the lumen area changes by 3%.
- [ ] Whether mean flow upstream falls as much as peak velocity does with the collar (0.38; Ding 2010).
- [ ] For the human version only: 3D carotid vessel-wall MRI with segmentations, from public datasets or from the groups behind 3D multi-contrast carotid MRI (Wei 2020; Balu 2026). Not needed before the mouse model holds.
- [ ] Whether Hossain's four plaque parameters can be fitted to Maastricht serial sections, to give measured values for extent, skewness and eccentricity.
- [ ] How each histology dataset was fixed and embedded (pressure or immersion, paraffin or cryosections), and whether any vessel was measured both in vivo and on the slide.
- [ ] With the assumed factors, the Donners 2005 sections convert to a vessel that is narrower at the plaque than the healthy vessel (IEL radius 0.88 and 0.72 of healthy at 5 and 9 weeks), while pressure-fixed sections keep their vessel area for four weeks (Ding 2010). Either processing shrinks tissue more than assumed, or the datasets differ.
