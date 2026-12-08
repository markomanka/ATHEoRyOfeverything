# Behaviour catalogue (draft 0.2)

What each cell type does in the model, which signals it uses, which values it
needs and which benchmark tests it. Behaviours are mechanisms proposed in the
literature; whether they are sufficient to reproduce the benchmarks is the
question the model asks. Values come from `references/reference_register.csv`;
interactions from `references/interactions/interactions.csv` (ids I01–I19).

Status: draft, 8 December 2026 (0.2: mechanism switches, control groups as
tests, lipid pools). First target: the collared mouse carotid
(`docs/vessel-segment-spec.md`). Almost all rate parameters are still gaps.

## Rules

- **Benchmarks stay outputs.** No behaviour is written to produce a benchmark
  directly (for example, "macrophages gather at the shoulders"); patterns must
  follow from local rules.
- **States, not a continuum.** Macrophages switch among a few defined states at
  rates set by local signals. Disease and stimuli shift the proportions of
  coexisting states rather than creating new ones (Bound 2026, preprint).
- **Signals are fields.** Ligands diffuse and decay in the volume; a cell
  responds to the concentration where it sits. Contact signals (adhesion,
  efferocytosis) act between neighbours.
- **Shear acts through the endothelium.** It sets endothelial behaviour; it is
  not a force on other cells (Slager 2005b).
- **Mouse first.** Each interaction is checked for a mouse counterpart.
- **Competing explanations are switches.** Where the literature offers more
  than one mechanism, each is a rule that can be turned on or off, and the
  control experiments decide between them. Every run records its switches;
  combinations that fail are kept as results.
- **Shear is relative.** Absolute shear in the mouse carotid (about 14 Pa)
  exceeds human values, so cells respond to shear relative to the animal's own
  baseline (Cheng 2006; Xing 2018).
- **Two lipid pools.** Cholesteryl esters (droplets: liquid or smectic) and
  free cholesterol (which can crystallise) are tracked separately; hydrolysis
  in foam cells links them.

## Two lesions in the collar model

The experiments separate two processes, and the model keeps them apart.

| | Plaque upstream of the collar | Neointima inside the collar |
| --- | --- | --- |
| Needs constriction | Yes: none with a 0.5 mm collar or sham (von der Thüsen 2001) | Yes: none in sham arteries (Baetta 2007) |
| Needs high cholesterol | Yes: absolute in LDLr−/−, relative in ApoE−/− (von der Thüsen 2001) | No: same size in wild-type on chow (Baetta 2007) |
| Needs time | Yes: none if the collar is removed after 1 day (Ding 2010) | Not tested |
| First cells | Monocyte-derived foam cells; smooth muscle later, in the cap | Smooth muscle cells; few macrophages |
| Endothelium | Intact (vWF), activated: ICAM-1, VCAM-1, MCP-1 up, eNOS down | Shear raised; adhesion molecules lower |
| Rule in the model | Switches S0 to S5 below | A separate, lipid-independent response of the wall to the device (to be written with B9); off in the human version |

## Mechanism switches

S0 is always on. The others are alternatives or additions to be tested; "Acts
on" says which question the switch addresses.

| Switch | Rule | Acts on | Main sources |
| --- | --- | --- | --- |
| S0 Shear sensing | Shear below baseline activates the endothelium (adhesion molecules and CCL2 up, eNOS down); normal or high shear keeps it quiescent. Sensor: endothelial Piezo1 | Where monocytes can enter | von der Thüsen 2001; Ding 2010; Shinge 2021 (review) |
| S1 LDL residence | LDL entry scales with plasma level and with residence time at the wall, which rises as shear falls; LDL is retained in the intima | Whether and where a lesion starts | von der Thüsen 2001 (diet dependence; coarctation models cited there) |
| S2a Crystals, immune | Free cholesterol above a threshold crystallises; macrophages touching crystals secrete IL-1β (I15) and IL-6 and recruit neutrophils (B7) | Growth, inflammation | Yutani 2025; Nishimura 2017 |
| S2b Crystals, mechanical | Crystals damage neighbouring cells and the cap; endothelial damage raises permeability and feeds S1 | Instability | Nishimura 2017 (sizes from Abela) |
| S3 Stretch sensing | Cyclic stretch activates endothelium, smooth muscle and macrophages (Piezo1); the collar splints the wall, so stretch falls inside it and concentrates at its edges | Location along the low-shear segment | von der Thüsen 2001 (discussion); Shinge 2021 (review) |
| S4 Lymphatic drainage | Lipid and immune cells leave through the adventitia at a set rate, which can be lowered | Growth, instability | Published sources still to be registered |
| S5 Lipid phase state | An ester pool is liquid or smectic at 37 °C according to its fatty acids; smectic droplets are hydrolysed and cleared more slowly | Persistence, regression | Engelman 1976; Ginsburg 1984 |

Hypothesis without a rule:

- **H1 Electrical polarisation of ordered lipid.** A cholesteric phase held in
  an elastic network becomes polarised under shear along its helix (Pelcovits
  1994, theory). Plaque droplets are fluid, smectic and radially symmetric, so
  the result does not transfer directly; no magnitude or cellular response is
  known. Kept on record; not implemented.

### Lipid pools and their states

| Pool | States | What decides the state | Consequence |
| --- | --- | --- | --- |
| Cholesteryl esters (droplets, 0.5–5 µm) | Liquid; smectic (layers 35–36 Å) | Fatty acid mix: oleate and saturated esters raise the transition, linoleate lowers it; lesion droplets melt between 28 and 42 °C | S5 |
| Free cholesterol | Dissolved in membranes and droplets; crystals (50–150 µm long in human plaques) | Amount relative to phospholipid and ester; ester hydrolysis in dying foam cells | S2a, S2b |

A cholesteric phase exists in pure esters only in a narrow window above the
smectic one and has not been shown in lesions (Ginsburg 1984; Engelman 1976).
One consequence to test, so far speculative: at equal cholesterol load, the
fatty acid composition of the esters should change persistence and regression.

### How the experiments discriminate

Each row is a simulation with a known outcome.

| Experiment | Outcome | Rules out |
| --- | --- | --- |
| LDLr−/− on chow, constrictive collar | No lesion at 6 weeks | S0 alone |
| ApoE3-Leiden, cholesterol 230 mg/dl | No lesion at 26 weeks | S0 alone; sets a floor for S1 |
| Non-constrictive collar; sham | No lesion | Surgery or contact as trigger |
| Collar removed after 1 day | No lesion at 8 weeks | Any rule irreversible within a day (lower bound on the crystal threshold of S2) |
| ICAM-1 raised on both sides, lesion mainly upstream | Asymmetry | S0 alone; tests whether S1 predicts too much lesion downstream |
| Maximal stenosis some distance upstream; in the cast model, plaque starts near the device and grows upstream | Location | Separates S1 from S3 |
| Wild-type on chow, collar | Neointima inside the collar, no plaque upstream | Mixing the two lesions |
| Upstream part young and macrophage-rich (28% against 13%), older part with larger core (21% against 15%) | Sequence | Timing of S2 relative to S1 |
| MCP-1 up at day 2; macrophages 6%, 16%, 34% of intima at 2, 4, 8 weeks | Time course | Rates of B1 to B3 |

Limits: the shear field is a Poiseuille estimate (`model/volume/shear.py`),
valid upstream and inside the collar but not for the jet and recirculation
downstream; wall stretch is not yet computed; crystal damage in a mouse cap of
about 10 µm is a strong assumption, since the crystals described in human
plaques are longer than that.

## Cell types and states

| Cell type | States | Source of the states |
| --- | --- | --- |
| Endothelium | Quiescent (normal or high shear); activated (low or oscillatory shear); apoptotic | Slager 2005b; Tricot 2000 via Slager |
| Monocyte | Circulating; adherent; transmigrated | Classical sequence; to reference |
| Macrophage | Monocyte-derived (undifferentiated); inflammatory, chemokine-secreting; lipid-associated (TREM2+); scar-associated (TREM2+, SPP1+); apoptotic | Bound 2026 (preprint); integrated plaque atlas subsets |
| Smooth muscle cell | Contractile; synthetic; apoptotic | Slager 2005b |
| Neutrophil | Circulating; adherent; in tissue | Drechsler 2010; Bot 2014 |
| T cell | In tissue (supply from the lymphoid module) | Daissormont 2011 |
| Fibroblast | Adventitial | Placeholder |

The macrophage states are provisional: they must map onto the plaque
macrophage subsets measured in Maastricht and in the integrated plaque atlas
before the model's output can be compared with either.

## Behaviours

### B1. Endothelial response to shear

Low or oscillatory shear activates the endothelium: adhesion molecules
(VCAM1, ICAM1, E-selectin) and CCL2 rise, LDL entry increases, apoptosis is more
frequent. Normal or high shear keeps it quiescent and induces NO, TGF-β and
plasmin; under high shear these thin the cap by suppressing synthetic smooth
muscle cells and activating macrophage proteases (Slager 2005b, review).

- **Inputs:** wall shear stress at the cell relative to baseline, from the
  lumen of the label volume (`model/volume/shear.py`); switch S0, optionally S3.
- **Outputs:** adhesion level (I04–I06), CCL2 (I01), LDL permeability, TGF-β (I12).
- **Values in hand:** baseline 14.4 Pa time-averaged (Xing 2018); upstream of
  the collar 0.38 of baseline from day 2, inside 2.7 to 3.6 times (Ding 2010);
  MCP-1 on about 46% of the intima at day 2 and 72% at day 7 upstream, 7% inside.
- **Values needed:** the shape of the response between those points (gap);
  apoptosis 2.7% upstream vs 18.8% downstream (Tricot 2000 via Slager 2005b, human).
- **Tests:** lesions upstream of the collar (von der Thüsen 2001); adhesion
  molecules up on both sides, eNOS down upstream (same).

### B2. Monocyte and lymphocyte entry

Monocytes enter where the endothelium is activated, by rolling (I06), firm
adhesion (I04, I05) and migration up chemokine gradients (I01–I03). A second
route enters from microvessels at the plaque base and adventitia, which
Slager 2005b proposes as the main one for advanced plaques (hypothesis).

- **Inputs:** endothelial adhesion level; CCL2, CCL5, CX3CL1 fields.
- **Values needed:** entry rate per activated endothelial cell (gap); share
  entering from microvessels (gap).
- **Tests:** growth over weeks (Donners 2005 collar series); order of arrival.

### B3. Monocyte to macrophage differentiation

Transmigrated monocytes become macrophages under CSF1 (I07), starting in the
undifferentiated state.

- **Values needed:** differentiation time (gap); monocyte lifespan in tissue (gap).

### B4. Lipid uptake and foam cells

Macrophages, and synthetic smooth muscle cells, take up LDL that entered
through the endothelium and modified within the wall; loaded cells move
towards the lipid-associated state.

- **Inputs:** LDL field.
- **Values needed:** uptake rate and capacity (gap).
- **Tests:** core share of plaque (27%, Lee and Vázquez 2015, aortic root;
  register); lipid content inside the collar (Baetta 2007).

### B5. Macrophage state switching

States change at rates set by local signals:

- TGF-β (I12) and efferocytosis push towards the scar-associated state, which
  secretes SPP1 (I13, I14) and TGF-β and activates smooth muscle cells and
  fibroblasts (Bound 2026).
- IL-1β (I15) and danger signals push towards the inflammatory state, which
  secretes CXCL1, CXCL2 (I09, I10) and IL-1β (Bound 2026).
- IFN-γ from T cells (I16) and IL-10 (I17) shift states further.
- Proposed by Bound 2026 as a hypothesis: lipid-associated macrophages adopt
  the scar-associated state after clearing dead cells. The model can test
  whether this transition is needed to reproduce plaque composition.

- **Values needed:** switching rates (gap; in vitro proportions after 7 days of
  stimulation in Bound 2026 give an order of magnitude only).
- **Tests:** regional macrophage subsets (macrophage polarization paper, 2012);
  subset composition against the integrated atlas and Maastricht data.

### B6. Efferocytosis, death and the necrotic core

Macrophages and smooth muscle cells die; neighbouring macrophages clear dead
cells through GAS6–MERTK (I18). Dead cells left uncleared become secondary
necrosis and add to the core.

- **Values needed:** death rates per state (gap); clearance rate (gap).
- **Tests:** core share and growth (Donners 2005; Daissormont 2011, larger core
  with pDC depletion).

### B7. Neutrophil entry

Neutrophils follow CXCL1 and CXCL2 through CXCR2 (I09, I10). In mouse there is
no CXCL8; the human model adds it (I11).

- **Values needed:** entry and death rates (gap; lifespan disputed, register).
- **Tests:** early neutrophil peak (Drechsler 2010); counts per lesion (Bot 2014).

### B8. CXCR4 axis

CXCL12 (I08) retains and guides CXCR4-bearing cells. In the CXCR4 study,
blocking CXCR4 in bone-marrow cells raised neutrophil adhesion and
intraplaque haemorrhage (Bot 2014).

- **Tests:** haemorrhage 5 of 8 vs 1 of 8 lesions, neutrophils 32 vs 21 per
  lesion at 6 weeks, lesion size up only at 10 weeks (Bot 2014).
- **Note:** haemorrhage needs the microvessel module.

### B9. Smooth muscle cells and the cap

Medial smooth muscle cells switch to the synthetic state, migrate into the
intima (PDGF-BB, I19), proliferate and lay down matrix; scar-associated
macrophages and TGF-β support this, while high-shear signals and macrophage
proteases thin the cap (Slager 2005b; Bound 2026).

- **Values needed:** migration and proliferation rates (gap).
- **Tests:** cap smooth muscle content (Daissormont 2011, fewer with pDC depletion).

### B10. T cells and pDCs

T cells arrive from the lymphoid module; pDCs stay in the adventitia near
vasa vasorum and act through T cells (Daissormont 2011). Their depletion
expanded plaques and cores.

- **Tests:** pDC findings in the collared carotid (Daissormont 2011).

## Interaction table

`references/interactions/interactions.csv`, built by
`scripts/curate_interactions.py` from the resources bundled with LIANA 2.1.2
(OmniPath consensus, CellPhoneDB, CellChatDB and 12 other databases). Only the
selected interactions are stored here; the databases are not redistributed.
Two cautions from the first check:

- The resources contain predicted pairs of doubtful relevance (for example
  CCL5 or CXCL1 with melatonin and glutamate receptors); nothing enters the
  model without a behaviour that needs it.
- Names can be merged (CSF1–CSF1R is listed as CSF1_IL34); the script matches
  genes inside merged names and complexes.

E-selectin with PSGL1 (I06) is absent from the consensus but present in 8
source databases, including CellPhoneDB and CellChatDB. CXCL8 (I11) has no
mouse counterpart.
