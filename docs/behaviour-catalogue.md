# Behaviour catalogue (draft 0.3)

What each cell type does in the model, which signals it uses, which values it
needs and which benchmark tests it. Behaviours are mechanisms proposed in the
literature; whether they are sufficient to reproduce the benchmarks is the
question the model asks. Values come from `references/reference_register.csv`;
interactions from `references/interactions/interactions.csv` (ids I01–I19).

Status: draft, 9 December 2026 (0.3: S0 written and tested; cell fates under
stress; crystals at initiation; Piezo1 by cell type. 0.2: mechanism switches,
control groups as tests, lipid pools). First target: the collared mouse carotid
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
- **Death has a mode, and the mode has consequences.** A cell under stress
  adapts, dies silently or dies by lysis. The model tracks the consequences
  (what is released, what is left to clear), and treats the molecular routes
  as switches (section "Cell fates under stress").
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
| S0 Shear sensing | Shear below baseline activates the endothelium (adhesion molecules and CCL2 up, eNOS down) after a lag; normal or high shear keeps it quiescent. Sensor: endothelial Piezo1. Written and tested (B1) | Where monocytes can enter | von der Thüsen 2001; Ding 2010; Lan 2024; Shinge 2021 (review) |
| S1 LDL residence | LDL entry scales with plasma level and with residence time at the wall, which rises as shear falls; LDL is retained in the intima | Whether and where a lesion starts | von der Thüsen 2001 (diet dependence; coarctation models cited there) |
| S2a Crystals, immune | Free cholesterol above a threshold crystallises; primed macrophages touching crystals, or overloaded with cholesterol without crystals, activate the inflammasome, secrete IL-1β (I15) and shift to the inflammatory state; they recruit neutrophils (B7) | Initiation, growth, inflammation | Yutani 2025; Nishimura 2017; O'Rourke 2022; Li and Sallam 2024 (commentary) |
| S2c Crystals, endothelial | Endothelial cells overloaded with LDL form crystals beneath themselves; crystals raise permeability (feeding S1) and activate the endothelium without low shear (the "other drive" of S0) | Initiation, spread along the vessel | Baumer 2017; Thazhathveettil 2025 (culture) |
| S2b Crystals, mechanical | Crystals damage neighbouring cells and the cap; endothelial damage raises permeability and feeds S1 | Instability | Nishimura 2017 (sizes from Abela) |
| S3 Stretch sensing | Cyclic stretch activates endothelium, smooth muscle and macrophages (Piezo1); the collar splints the wall, so stretch falls inside it and concentrates at its edges | Location along the low-shear segment | von der Thüsen 2001 (discussion); Shinge 2021 (review) |
| S4 Lymphatic drainage | Lipid and immune cells leave through the adventitia at a set rate, which can be lowered | Growth, instability | Published sources still to be registered |
| S5 Lipid phase state | An ester pool is liquid or smectic at 37 °C according to its fatty acids; smectic droplets are hydrolysed and cleared more slowly | Persistence, regression | Engelman 1976; Ginsburg 1984 |

Links between switches, each of which can be cut in a run:

- **S1 → S2c → S1.** LDL entry overloads the endothelial cell, crystals form
  (within 1 week of diet in Ldlr−/− mice, before macrophages; Baumer 2017),
  permeability rises (2.5 times in culture), more LDL enters. A positive
  feedback with a threshold.
- **S2 → S0.** Crystals activate endothelium directly (Thazhathveettil 2025,
  culture), so activation can outlast or outgrow the low-shear segment.
- **Lytic death → S0 and S2a.** Cells dying by lysis release danger signals
  and IL-1 that prime and activate neighbours (section "Cell fates under
  stress").

Piezo1 differs by cell type, so "Piezo1" is not one rule:

| Cell | Stimulus | Effect | Source |
| --- | --- | --- | --- |
| Endothelium | Disturbed or oscillatory flow | Ca²⁺, CaMKII, FAK/Src, YAP; adhesion molecules up; blocking it (GsMTx4) slows plaque growth | Lan 2024 (mouse, culture) |
| Macrophage | Agonist Yoda1 | Foam cell apoptosis, more phagocytosis; plaque regression, smaller core | Pourteymour 2024 (mouse, culture) |
| Smooth muscle | Stretch | Part of S3 | Shinge 2021; Mu 2026 (reviews) |
| All three | Low shear (femoral model) | Expression up about 1.8, 2.4 and 2.8 times | Zhao 2025 |

Lan 2024 and Pourteymour 2024 point in opposite directions for the plaque
(blocking helps; activating helps). The model can hold both only if the effect
is cell-type specific; reproducing both is a later test. Optional sub-rule,
off by default and not yet written: low shear raises the amount of sensor.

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

Knock-outs and drugs that test the fate rules. These are cited in the reviews
read so far; the primary papers have not been read, so no outcome is entered:

| Experiment | Tests | Cited in |
| --- | --- | --- |
| Loss of NLRP3 or IL-1 signalling in LDLr−/− mice (Duewell 2010) | F2, S2a | Frank and Vince 2019 |
| NLRP3 inhibitor MCC950 in ApoE−/− mice, 4 weeks: smaller lesions, fewer macrophages (van der Heijden 2017) | F2 | Mardi 2026 |
| RIPK3-dependent macrophage necrosis (Lin 2013) | F3 | Pan 2016; Frank and Vince 2019 |
| IL-1β neutralisation in patients (CANTOS) | F2, human | Frank and Vince 2019 |

Limits: the shear field is a Poiseuille estimate (`model/volume/shear.py`),
valid upstream and inside the collar but not for the jet and recirculation
downstream; wall stretch is not yet computed; crystal damage in a mouse cap of
about 10 µm is a strong assumption, since the crystals described in human
plaques are longer than that.

## Cell types and states

| Cell type | States | Source of the states |
| --- | --- | --- |
| Endothelium | Activation between 0 and 1 (quiescent at normal or high shear); cholesterol load, crystals (S2c); dying | Slager 2005b; Tricot 2000 via Slager |
| Monocyte | Circulating; adherent; transmigrated | Classical sequence; to reference |
| Macrophage | Monocyte-derived (undifferentiated); inflammatory, chemokine-secreting; lipid-associated (TREM2+); scar-associated (TREM2+, SPP1+); primed or not; dying (silent or lytic, B6) | Bound 2026 (preprint); integrated plaque atlas subsets |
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
(VCAM1, ICAM1, E-selectin) and CCL2 rise, apoptosis is more frequent. Normal
or high shear keeps it quiescent and induces NO, TGF-β and plasmin; under high
shear these thin the cap by suppressing synthetic smooth muscle cells and
activating macrophage proteases (Slager 2005b, review).

**Agents.** Endothelial cells are surface agents: a sheet of rings around the
lumen, 98 cells per ring, 40 µm long, about 16,000 cells on the 6.5 mm segment
(cell size is an assumption). Each will carry the LDL of the intima column
beneath it (S1), so no volumetric grid is needed.

**Rule S0** (`model/endothelium/endothelium.py`, reference implementation;
time step 1 hour). Each cell has an activation *a* between 0 and 1. With *s*
the shear relative to baseline:

    h(s)   = 1 / (1 + (s / s_half)^n)
    A(s)   = max(0, (h(s) - h(1)) / (1 - h(1)))        target from shear
    drive  = 1 - (1 - A)(1 - e)                        e: other drive (S2, danger signals)
    a moves to the drive with time constant tau_on, but only after lag hours
    of continuous drive; it returns to rest with tau_off

| Parameter | Value | Status |
| --- | --- | --- |
| s_half | 0.7 | Assumption (between 0.38 and 1) |
| n | 4 | Assumption |
| lag | 24 h | Calibrated: no MCP-1 at day 1 (Ding 2010) |
| tau_on | 24 h | Calibrated: MCP-1 on 46% of the intima at day 2, 72% at day 7 (Ding 2010) |
| tau_off | 48 h | Assumption |
| MCP-1 positive share | 0.80 × a | Calibrated on the same data |

- **Outputs:** adhesion level (I04–I06) and CCL2 (I01) proportional to *a*;
  eNOS and TGF-β (I12) to 1 − *a*.
- **Not an output: permeability.** In Ding 2010 permeability rose both
  upstream (low shear) and inside the collar (high shear), so it cannot follow
  from S0 alone. It belongs to S1, with separate inputs.
- **Results of S0 alone** (`model/endothelium/test_endothelium.py`):
  sham and non-constrictive collar give no activation; inside the collar none
  (shear 2.5 times baseline); a collar removed after one day gives none.
  Downstream activation equals upstream: with a Poiseuille field S0 cannot
  explain an upstream lesion, in line with adhesion molecules being raised on
  both sides (von der Thüsen 2001).
- **Negative result kept:** first-order kinetics without a lag cannot give
  none at day 1, 46% at day 2 and 72% at day 7; it predicts 27% at day 1.
  The lag may be biological (transcription, protein) or the detection limit
  of the staining; the data do not separate the two.
- **Unexplained:** MCP-1 on 7% of the intima inside the collar, where S0
  gives none. Endothelial damage upstream at days 2 to 7 (less von Willebrand
  factor staining, platelets adhering; Ding 2010) is not yet a rule; it
  belongs to the fates below.
- **Values needed:** the response between shear 0.38 and 1 (gap); tau_off
  (gap); endothelial cell density of the mouse carotid (gap);
  apoptosis 2.7% upstream vs 18.8% downstream (Tricot 2000 via Slager 2005b, human).
- **Next:** port to a BioDynaMo behaviour, checked against the reference.

### B2. Monocyte and lymphocyte entry

Monocytes enter where the endothelium is activated, by rolling (I06), firm
adhesion (I04, I05) and migration up chemokine gradients (I01–I03). A second
route enters from microvessels at the plaque base and adventitia, which
Slager 2005b proposes as the main one for advanced plaques (hypothesis).

- **Inputs:** endothelial adhesion level; CCL2, CCL5, CX3CL1 fields.
- **Values needed:** entry rate per activated endothelial cell (gap); share
  entering from microvessels (gap).
- **Tests:** growth over weeks (Donners 2005 collar series); order of arrival.

- **Added input:** the number of inflammatory (Ly6C-high) monocytes in blood,
  which rises with plasma cholesterol (Mauersberger 2022, review); entry needs
  CCR2 and VLA-4 with VCAM-1. In people, 6-year plaque volume rose 32.6% per
  SD of white cell count, 40.9% per SD of LDL cholesterol and 42.7% per SD of
  systolic pressure (Mendieta 2026). This is candidate (c) for the cholesterol
  threshold; (a) saturable clearance and (b) endothelial overload sit in S1.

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
- Contact with cholesterol crystals pushes towards the inflammatory state
  (CXCL9, CXCL10 up; MRC1, CCL13 down; through glycolysis; O'Rourke 2022,
  human macrophages in culture).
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

### B6. Cell fates under stress, clearance and the necrotic core

A stressed cell has several possible fates, and they differ in what they leave
behind. The reviews read for this section (Frank and Vince 2019; Eskander
2025; Xiao 2026; Pan 2016; Mardi 2026) describe the routes in infection,
cancer and reproductive disease, not in plaque: they justify the structure of
the rule, not its rates or which route dominates in a foam cell.

**What the model tracks.** The consequence, since histology cannot tell the
routes apart (annexin V does not separate apoptosis, pyroptosis and
necroptosis; Frank and Vince 2019):

| Fate | Membrane | Released | Left behind | Route (switch) |
| --- | --- | --- | --- | --- |
| Adapts | Intact | Nothing | Nothing; load falls | Autophagy (F4) |
| Silent death | Intact until cleared | "Eat me" signals | A corpse to clear | Apoptosis, caspase-8 or mitochondrial (F1) |
| Secretes, survives | Pores, repaired | IL-1β, IL-18 | Nothing | Inflammasome without death (F2) |
| Lytic death with IL-1 | Ruptured | IL-1β, IL-18, danger signals, its lipid and crystals | Debris in the core | Pyroptosis: inflammasome, caspase-1, gasdermin D (F2) |
| Lytic death, backup | Ruptured | Danger signals, IL-1α, its lipid and crystals; IL-1β through NLRP3 | Debris in the core | Necroptosis: RIPK1, RIPK3, MLKL, when caspase-8 is blocked (F3) |
| Late lysis of a corpse | Ruptured | As lytic death | Debris in the core | Secondary necrosis of an uncleared apoptotic cell (F1) |

**Rules.**

- **F1 Silent death and clearance (base, always on).** Death signals (TNF,
  Fas ligand) or internal stress (cholesterol load) kill through caspase-8 or
  the mitochondrial route. A neighbouring macrophage clears the corpse
  (GAS6–MERTK, I18) if it has capacity; a corpse not cleared within a set time
  lyses. Clearance pushes the macrophage towards the scar-associated state (B5).
- **F2 Inflammasome and pyroptosis (switch).** Two signals are needed.
  Priming: NF-κB through TLRs, TNF or IL-1; within minutes without new
  protein, stronger over hours with it. Trigger: crystals taken up (lysosomal
  rupture), cholesterol overload, or ATP from lysed neighbours; nearly all act
  through potassium loss. A primed and triggered cell secretes IL-1β and
  IL-18, and then lyses with a set probability: secretion can precede death or
  occur without it, since pores are repaired. Apoptotic caspases later switch
  gasdermin D off, which limits the response.
- **F3 Necroptosis (switch).** Where a death signal arrives and caspase-8 is
  held back, a cell with enough RIPK3 lyses through MLKL instead of dying
  silently. Potassium loss through MLKL pores also triggers NLRP3, so
  necroptosis yields IL-1β as well. MLKL activation does not always kill.
- **F4 Adaptation by autophagy (switch).** Autophagy lowers the load and
  opposes pyroptosis; pyroptotic signalling suppresses autophagy in turn. The
  two act as a toggle. Some reports have autophagy promoting pyroptosis
  through cathepsin B, so the sign is a parameter.
- **F5 Ferroptosis (on record, not written).** Iron-dependent lipid
  peroxidation; lytic. Needs an iron source, such as bleeding into the plaque,
  which the collar model at 6 weeks is not known to have.
- **Lysis feeds back.** Whatever the route, lysis puts the cell's free
  cholesterol, esters and crystals into the extracellular pool (the core) and
  danger signals into the field, which prime and trigger neighbours (F2) and
  activate endothelium (the other drive of S0). The core can therefore grow
  by propagation. Whether it does is a question for the model.
- **Death also silences.** A dead cell stops secreting. Death is not always
  more inflammatory than survival (Frank and Vince 2019), so the net effect of
  each route is an output, not an assumption.

**Interplay kept as structure** (Eskander 2025; Xiao 2026): caspase-8 decides
between silent death and necroptosis and also helps priming; caspase-1 without
gasdermin D gives apoptosis; apoptotic caspase-3 can lyse the cell through
gasdermin E; all three programmes can run together (PANoptosis). One route
blocked opens another, so a knock-out is tested as a run with the switch off,
never by removing death.

- **Inputs:** cholesterol load and crystal contact (B4, S2); TNF, IL-1β and
  danger-signal fields; clearance capacity of neighbours.
- **Values needed, all gaps:** hazard of each fate per cell type and state in
  plaque; priming and trigger thresholds; time before an uncleared corpse
  lyses; clearance capacity per macrophage; which route dominates in foam
  cells, smooth muscle cells and endothelium in vivo.
- **Tests:** core share and growth (Xing 2018; Donners 2005; Daissormont 2011,
  larger core with pDC depletion); macrophage time course (Ding 2010); the
  knock-outs listed under "How the experiments discriminate", once the primary
  papers are read; Pourteymour 2024 (more foam cell apoptosis with more
  phagocytosis gives a smaller core: silent death with clearance shrinks the
  plaque).
- **Sources to read before any rate is set:** Duewell 2010; Lin 2013; van der
  Heijden 2017; primary work on clearance capacity and on smooth muscle cell
  death in plaque.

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
