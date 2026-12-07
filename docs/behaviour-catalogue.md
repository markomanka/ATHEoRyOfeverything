# Behaviour catalogue (draft 0.1)

What each cell type does in the model, which signals it uses, which values it
needs and which benchmark tests it. Behaviours are mechanisms proposed in the
literature; whether they are sufficient to reproduce the benchmarks is the
question the model asks. Values come from `references/reference_register.csv`;
interactions from `references/interactions/interactions.csv` (ids I01–I19).

Status: draft, 7 December 2026. First target: the collared mouse carotid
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

- **Inputs:** wall shear stress at the cell (imposed field, per stage).
- **Outputs:** adhesion level (I04–I06), CCL2 (I01), LDL permeability, TGF-β (I12).
- **Values needed:** shear thresholds for mouse carotid with collar (gap);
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
