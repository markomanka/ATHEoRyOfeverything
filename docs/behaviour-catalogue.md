# Behaviour catalogue (draft 0.5)

> **Note of 30 December 2026.** The lag of M0 rests on a misread group of Ding 2010: the rows "Collar removed after 1
> day" and "lag, 24 h" are wrong as written (`docs/corrections-2026-12-30.md`, row 2; `docs/translation-ledger.md`, G1).
> The text below is left as written.

What each cell type does in the model, which signals it uses, which values it
needs and which benchmark tests it. Behaviours are mechanisms proposed in the
literature; whether they are sufficient to reproduce the benchmarks is the
question the model asks. Values come from `references/reference_register.csv`;
interactions from `references/interactions/interactions.csv` (ids I01–I19).

Status: draft, 14 December 2026 (0.5: mechanism switches renamed M0 to M5,
see `docs/naming.md`; what the calibration data pin down in M0 and M1 is in
`docs/identifiability.md`. 0.4: M1 written and tested with M0; M0
outputs split; fate rules revised after Duewell 2010, Lin 2013 and van der
Heijden 2017. 0.3: M0 written and tested; cell fates under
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
| Rule in the model | Switches M0 to M5 below | A separate, lipid-independent response of the wall to the device (to be written with B9); off in the human version |

## Mechanism switches

M0 is always on. The others are alternatives or additions to be tested; "Acts
on" says which question the switch addresses.

| Switch | Rule | Acts on | Main sources |
| --- | --- | --- | --- |
| M0 Shear sensing | Shear below baseline activates the endothelium (adhesion molecules and CCL2 up, eNOS down) after a lag; normal or high shear keeps it quiescent. Sensor: endothelial Piezo1. Written and tested (B1) | Where monocytes can enter | von der Thüsen 2001; Ding 2010; Lan 2024; Shinge 2021 (review) |
| M1 LDL residence | LDL entry scales with plasma level, permeability and residence time at the wall, which rises as shear falls; clearance from the intima saturates, which gives a cholesterol threshold. Written and tested (B1b) | Whether and where a lesion starts | von der Thüsen 2001 (diet dependence; coarctation models cited there) |
| M1r LDL retention | Low shear raises the *holding* of LDL in the wall over two weeks, not its entry; nothing where shear is raised. Same total as M1, no extra parameter. Fits better than M1 in 32 of 32 pairs (`docs/results-0.3-retention.md`); the working rule since 27 December 2026 | Whether and where a lesion starts | Steffensen 2015 |
| M1p Entry rises with the lesion | Entry of LDL up to five times higher where macrophages have gathered. Working rule for supply since 27 December 2026; its size (2.5 or 5 times) is open (`docs/results-0.3-supply.md`) | How fast an established lesion grows | Schwenke and St Clair 1993 |
| M1h, M1s Holding in the lesion | M1h: removal of LDL up to 25 times slower in the lesion. M1s: a limit on holding, lost with the lesion. Both switches, off: M1h changes little, M1s fits less well than M1p but is not excluded | As M1p | Tozer and Carew 1997; Lewis 2023 |
| M2a Crystals, immune | Free cholesterol above a threshold crystallises; primed macrophages touching crystals, or overloaded with cholesterol without crystals, activate the inflammasome, secrete IL-1β (I15) and shift to the inflammatory state; they recruit neutrophils (B7) | Initiation, growth, inflammation | Yutani 2025; Nishimura 2017; O'Rourke 2022; Li and Sallam 2024 (commentary) |
| M2c Crystals, endothelial | Endothelial cells overloaded with LDL form crystals beneath themselves; crystals raise permeability (feeding M1) and activate the endothelium without low shear (the "other drive" of M0) | Initiation, spread along the vessel | Baumer 2017; Thazhathveettil 2025 (culture) |
| M2b Crystals, mechanical | Crystals damage neighbouring cells and the cap; endothelial damage raises permeability and feeds M1 | Instability | Nishimura 2017 (sizes from Abela) |
| M3 Stretch sensing | Cyclic stretch activates endothelium, smooth muscle and macrophages (Piezo1); the collar splints the wall, so stretch falls inside it and concentrates at its edges. Half supported: in one mouse with a tapered cuff stretch is near zero inside, highest just downstream and only moderate upstream (`docs/flow-and-mechanics.md`) | Location along the low-shear segment | von der Thüsen 2001 (discussion); Shinge 2021 (review); Patel 2021 |
| M4 Lymphatic drainage | Lipid and immune cells leave through the adventitia at a set rate, which can be lowered | Growth, instability | Published sources still to be registered |
| M5 Lipid phase state | An ester pool is liquid or smectic at 37 °C according to its fatty acids; smectic droplets are hydrolysed and cleared more slowly | Persistence, regression | Engelman 1976; Ginsburg 1984 |
| M6 Flow feedback | The intima narrows the lumen; flow follows from a fixed pressure drop over the circuit (downstream bed, collar, plaque, in series); shear feeds M0 and M1 | Whether growth accelerates or self-limits; stenosis | Physics; Xing 2018 (flow and shear over time) |
| M7 Lesional recruitment | Macrophages in the intima add to monocyte entry (chemokine from lesional cells, not only from the endothelium) | Acceleration | Tacke 2007 (background) |
| M8 Local proliferation | Lesional macrophages divide; net rate until loss exists (F1 to F3) | Acceleration; source of macrophages late | Robbins 2013; Lindau 2016 |
| M7f, M8f Recruitment and division need lipid | M7 with a depth limit of 5 macrophages, and M8, only while lipid accumulates. Keep mice on low cholesterol free of lesions; with them the share of macrophages coming from blood no longer falls enough (T14) | Acceleration; threshold in cholesterol | Härdtner 2020 |
| M9 Hypercholesterolaemic monocytosis | Monocyte supply doubles every month on diet | Acceleration | Swirski 2007 |
| M10 Depth limit | Only macrophages near the lesion surface recruit (M7) or divide (M8); the number that counts saturates | What stops the feedback | Swirski 2006; Zhu 2009; Lhoták 2016 |

Links between switches, each of which can be cut in a run:

- **M1 → M2c → M1.** LDL entry overloads the endothelial cell, crystals form
  (within 1 week of diet in Ldlr−/− mice, before macrophages; Baumer 2017),
  permeability rises (2.5 times in culture), more LDL enters. A positive
  feedback with a threshold.
- **M2 → M0.** Crystals activate endothelium directly (Thazhathveettil 2025,
  culture), so activation can outlast or outgrow the low-shear segment. With
  M2c on, the model predicts that lipid entry and adhesion persist after the
  collar is removed at 3 weeks; with M2c off both return to rest (B1b).
- **F2 → M0.** IL-1β from the inflammasome raises adhesion molecules but not
  CCL2: with NLRP3 blocked in the collared carotid, VCAM-1 and ICAM-1 fell,
  MCP-1 did not, and the plaque had fewer macrophages (van der Heijden 2017).
- **Lytic death → M0 and M2a.** Cells dying by lysis release danger signals
  and IL-1 that prime and activate neighbours (section "Cell fates under
  stress").

Piezo1 differs by cell type, so "Piezo1" is not one rule:

| Cell | Stimulus | Effect | Source |
| --- | --- | --- | --- |
| Endothelium | Disturbed or oscillatory flow | Ca²⁺, CaMKII, FAK/Src, YAP; adhesion molecules up; blocking it (GsMTx4) slows plaque growth | Lan 2024 (mouse, culture) |
| Macrophage | Agonist Yoda1 | Foam cell apoptosis, more phagocytosis; plaque regression, smaller core | Pourteymour 2024 (mouse, culture) |
| Smooth muscle | Stretch | Part of M3 | Shinge 2021; Mu 2026 (reviews) |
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
| Cholesteryl esters (droplets, 0.5–5 µm) | Liquid; smectic (layers 35–36 Å) | Fatty acid mix: oleate and saturated esters raise the transition, linoleate lowers it; lesion droplets melt between 28 and 42 °C | M5 |
| Free cholesterol | Dissolved in membranes and droplets; crystals (50–150 µm long in human plaques) | Amount relative to phospholipid and ester; ester hydrolysis in dying foam cells | M2a, M2b |

A cholesteric phase exists in pure esters only in a narrow window above the
smectic one and has not been shown in lesions (Ginsburg 1984; Engelman 1976).
One consequence to test, so far speculative: at equal cholesterol load, the
fatty acid composition of the esters should change persistence and regression.

### How the experiments discriminate

Each row is a simulation with a known outcome.

| Experiment | Outcome | Rules out |
| --- | --- | --- |
| LDLr−/− on chow, constrictive collar | No lesion at 6 weeks | M0 alone |
| ApoE3-Leiden, cholesterol 230 mg/dl | No lesion at 26 weeks | M0 alone; sets a floor for M1 |
| Non-constrictive collar; sham | No lesion | Surgery or contact as trigger |
| Collar removed after 1 day | No lesion at 8 weeks; no MCP-1 and no permeability change at day 1 | Any rule irreversible within a day |
| ICAM-1 raised on both sides, lesion mainly upstream | Asymmetry | M0 alone; tests whether M1 predicts too much lesion downstream |
| Maximal stenosis some distance upstream; in the cast model, plaque starts near the device and grows upstream | Location | Separates M1 from M3 |
| Wild-type on chow, collar | Neointima inside the collar, no plaque upstream | Mixing the two lesions |
| Upstream part young and macrophage-rich (28% against 13%), older part with larger core (21% against 15%) | Sequence | Timing of M2 relative to M1 |
| MCP-1 up at day 2; macrophages 6%, 16%, 34% of intima at 2, 4, 8 weeks | Time course | Rates of B1 to B3 |

Knock-outs and drugs that test the fate rules (primary papers read as text;
figures not seen):

| Experiment | Outcome | Tests |
| --- | --- | --- |
| NLRP3 inhibitor MCC950, ApoE−/−, carotid collar, 4 weeks (van der Heijden 2017) | Plaque at maximal stenosis 1.16 to 0.88 ×10⁵ µm²; mean plaque size −26%; volume 0.84 to 0.37 ×10⁸ µm³; macrophage share 39.0% to 29.8%; necrotic core share and collagen unchanged; VCAM-1, ICAM-1 down, MCP-1 unchanged | F2 off in our own model: smaller and (derived from volume and mean size) about 40% shorter plaque, fewer macrophages, same core share |
| Marrow without NLRP3, ASC or IL-1α/β in LDLr−/− mice, 8 weeks of diet, aortic sinus (Duewell 2010) | Lesion area −69% on average; IL-18 lower | F2 off early |
| RIP3 loss in LDLr−/− and ApoE−/− mice, aorta and aortic root (Lin 2013) | 8 weeks: no effect, death mostly apoptotic. 16 weeks: smaller lesions, necrotic area −60%, necrotic macrophages about halved, apoptosis unchanged, fewer macrophages, less VCAM-1 | F3 off: no effect early, smaller core late |
| IL-1β neutralisation in patients (CANTOS; cited in Frank and Vince 2019, not read) | Fewer events | F2, human |

The effect of F2 differs widely between the two models (69% against about
26%); neither number is to be fitted. The contrary report is Menu 2011
(https://doi.org/10.1038/cddis.2011.18): ApoE−/− mice without NLRP3 or caspase-1, 11 weeks of
diet, no collar, had the same plaque size, macrophage share and actin share as controls. IL-1α,
which does not need the inflammasome, may explain it: marrow without it gave lesions 52% smaller
(Kamari 2011, https://doi.org/10.1016/j.bbrc.2011.01.008).

Limits: the shear field is a Poiseuille estimate (`model/volume/shear.py`),
valid upstream and inside the collar but not for the jet and recirculation
downstream; its fall to 0.38 upstream rests on peak, not mean, velocity
(`docs/flow-and-mechanics.md`); wall stretch is not yet computed; crystal damage in a mouse cap of
about 10 µm is a strong assumption, since the crystals described in human
plaques are longer than that.

## Cell types and states

| Cell type | States | Source of the states |
| --- | --- | --- |
| Endothelium | Activation between 0 and 1 (quiescent at normal or high shear); cholesterol load, crystals (M2c); dying | Slager 2005b; Tricot 2000 via Slager |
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
beneath it (M1), so no volumetric grid is needed.

**Rule M0** (`model/endothelium/endothelium.py`, reference implementation;
time step 1 hour). Each cell has an activation *a* between 0 and 1. With *s*
the shear relative to baseline:

    h(s)   = 1 / (1 + (s / s_half)^n)
    A(s)   = max(0, (h(s) - h(1)) / (1 - h(1)))        target from shear
    drive  = 1 - (1 - A)(1 - e)                        e: other drive (M2, danger signals)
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

- **Outputs:** CCL2 (I01) proportional to *a*; eNOS and TGF-β (I12) to
  1 − *a*. Adhesion molecules (I04–I06) follow 1 − (1 − *a*)(1 − *b*), where
  *b* tracks the other drive with the same lag and time constants. So IL-1
  raises adhesion without raising CCL2 (van der Heijden 2017). In draft 0.3
  both outputs followed one activation; that was wrong.
- **Not an output: permeability.** In Ding 2010 permeability rose both
  upstream (low shear) and inside the collar (high shear), so it cannot follow
  from M0 alone. It belongs to M1, with separate inputs.
- **Results of M0 alone** (`model/endothelium/test_endothelium.py`):
  sham and non-constrictive collar give no activation; inside the collar none
  (shear 2.5 times baseline); a collar removed after one day gives none.
  Downstream activation equals upstream: with a Poiseuille field M0 cannot
  explain an upstream lesion, in line with adhesion molecules being raised on
  both sides (von der Thüsen 2001).
- **Negative result kept:** first-order kinetics without a lag cannot give
  none at day 1, 46% at day 2 and 72% at day 7; it predicts 27% at day 1.
  The lag may be biological (transcription, protein) or the detection limit
  of the staining; the data do not separate the two.
- **Unexplained:** MCP-1 on 7% of the intima inside the collar, where M0
  gives none. Endothelial damage upstream at days 2 to 7 (less von Willebrand
  factor staining, platelets adhering; Ding 2010) is not yet a rule; it
  belongs to the fates below.
- **Values needed:** the response between shear 0.38 and 1 (gap); tau_off
  (gap); endothelial cell density of the mouse carotid (gap);
  apoptosis 2.7% upstream vs 18.8% downstream (Tricot 2000 via Slager 2005b, human).
- **Next:** port to a BioDynaMo behaviour, checked against the reference.

### B1b. LDL entry, retention and clearance (M1)

Each endothelial agent carries *L*, the LDL content of the intima column
beneath it (`model/endothelium/ldl.py`, reference implementation):

    dL/dt = rate × (φ − L / (1 + L))
    φ     = permeability × s^(−k) × C / C*

*C* is plasma total cholesterol, *s* shear relative to baseline, *C** the
plasma level at which entry equals maximal clearance in a healthy vessel.
Below φ = 1 the content settles; above it, it rises without limit. Saturable
clearance is threshold candidate (a).

**Permeability** has its own inputs. With the constrictive collar it rose
upstream and inside, at days 2 and 7 but not at day 1 (Ding 2010). Assumption:
it follows the deviation of shear from baseline in either direction, with the
lag and time constant of M0. Crystals multiply it (M2c).

| Parameter | Value | Status |
| --- | --- | --- |
| C* | 1550 mg/dl | Calibrated on the control groups (range, see below) |
| Permeability with the collar | 2.5 times | Assumption within the calibrated range; Ding 2010 is qualitative |
| k (residence) | 1/3 | Assumption, from memory; source needed |
| rate | 0.05 per hour | Assumption |
| M2c: content at which crystals form | 20 | Assumption |
| M2c: permeability with crystals | 2.5 times | Baumer 2017, culture |
| M2c: drive to adhesion | 0.5 | Assumption |

**Calibration.** The control groups of von der Thüsen 2001 fix two ranges:
no lesion without constriction at 1281 mg/dl, so C* is above 1281; with the
collar, no lesion at 262 mg/dl and a lesion at 731, so the threshold upstream,
C* / (1.38 × permeability), lies between them. One pair of values fits all
ten group-and-intervention combinations; that is a consistency check, not a
test.

**A lesion needs both switches.** Until B2 to B4 exist, a lesion is
"predicted" where lipid accumulates (φ above 1) and adhesion is raised.

| Switches | Result against the control groups |
| --- | --- |
| M0 alone | Activation upstream in every group, including LDLr−/− on chow and ApoE3-Leiden, which have no lesion. Fails |
| M1 alone | Lipid accumulates inside the collar at high cholesterol, where no plaque forms. Fails as a lesion rule |
| M0 and M1 | All groups reproduced (calibration). Tests passed: nothing after a one-day collar; lipid without activation inside the collar in ApoE−/− mice and none in wild type, in line with the extracellular lipid Baetta 2007 found there; less excess entry on chow than on Western diet in ApoE−/− (ratio 0.42; observed lesion ratio 0.27) |

- **Known failure:** LDLr−/− on Western diet gets 1.23 times the excess entry
  of ApoE−/− but has a lesion 0.4 times as large. Total cholesterol is the
  wrong input across genotypes; the lipoprotein classes differ. To fit the two
  genotypes separately, or to find what differs.
- **Identifiability (14 December 2026, `docs/identifiability.md`):** the ten
  calibration outcomes fix two quantities, both as intervals: C* above 1281
  mg/dl and the lesion threshold upstream between 262 and 731 mg/dl. The
  permeability factor and k are not separated, and the rate is not
  constrained. Over all parameter sets that fit, lipid inside the collar in
  ApoE−/− holds in only 42% (fragile: it passed because of the values
  chosen), the chow against Western ratio in 93%, no lipid inside the collar
  in wild type in all. The one-day collar test is a consistency check: it
  repeats the day-1 information used to set the lag of M0. The genotype
  failure holds in every set (1.18 to 1.39 times), so it is structural.
- **Known limit:** downstream equals upstream (Poiseuille field).
- **M2c, predictions not yet tested:** no crystals in sham animals or after a
  one-day collar. Collar removed at 3 weeks: with M2c off, lipid clears and
  the endothelium rests by week 8; with M2c on, entry stays above clearance
  and adhesion persists at 0.5. Whether a collar plaque persists after removal
  of the collar would separate the two.
- **Threshold candidate (c),** monocyte supply, belongs to B2.
- **Values needed:** LDL permeability of the mouse carotid and its change with
  shear (gap); intimal LDL turnover (gap); source for the residence scaling.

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
  threshold; (a) saturable clearance and (b) endothelial overload sit in M1.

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
  rupture, cathepsins B and L), cholesterol overload, or ATP from lysed
  neighbours; nearly all act through potassium loss. In a macrophage loaded
  with modified LDL, priming is not a separate hurdle: modified LDL primes,
  and oxidised LDL alone gave IL-1β release in 24 hours (Duewell 2010,
  culture). The main effect in vivo is through monocyte entry (F2 → M0), not
  through the core (van der Heijden 2017). A primed and triggered cell secretes IL-1β and
  IL-18, and then lyses with a set probability: secretion can precede death or
  occur without it, since pores are repaired. Apoptotic caspases later switch
  gasdermin D off, which limits the response.
- **F3 Necroptosis (switch).** Where a death signal arrives and caspase-8 is
  held back, a cell with enough RIPK3 lyses through MLKL instead of dying
  silently. In plaque this is stage-dependent: RIP3 loss changed nothing at
  8 weeks and cut necrotic area by 60% at 16 weeks; oxidised LDL killed
  macrophages by apoptosis unless caspase-8 was blocked or RIP3 raised above a
  threshold; necrotic cells were cleared less well than apoptotic ones (Lin
  2013).
- **F3r Rise of RIP3 (switch within F3, a condition to test).** RIP3 in
  lesional macrophages rose with lesion size, and heterozygotes had
  intermediate lesions; what raises it is unknown (Lin 2013). With F3r on, a
  macrophage's RIP3 level rises with its lipid load, and F3 applies above a
  threshold. This is an imposed rule, an ASSUMPTION: it passes only if it
  gives no effect of F3 early and a smaller core late without being tuned to
  do so stage by stage. With F3r off, RIP3 is constant. Potassium loss through MLKL pores also triggers NLRP3, so
  necroptosis yields IL-1β as well. MLKL activation does not always kill.
- **F4 Adaptation by autophagy (switch).** Autophagy lowers the load and
  opposes pyroptosis; pyroptotic signalling suppresses autophagy in turn. The
  two act as a toggle. Some reports have autophagy promoting pyroptosis
  through cathepsin B, so the sign is a parameter.
- **F5 Ferroptosis (on record, not written).** Iron-dependent lipid
  peroxidation; lytic. Needs an iron source, such as bleeding into the plaque,
  which the collar model at 6 weeks is not known to have.
- **Crystals inside macrophages.** Macrophages given oxidised LDL form
  crystals in lysosomes within hours (Duewell 2010): a third source, besides
  endothelial cells (M2c) and the extracellular pool. In ApoE−/− mice small
  crystals appear at 2 weeks of diet with the first immune cells, while clefts
  show on ordinary histology only after 8 weeks, so histology underestimates
  early crystals.
- **Lysis feeds back.** Whatever the route, lysis puts the cell's free
  cholesterol, esters and crystals into the extracellular pool (the core) and
  danger signals into the field, which prime and trigger neighbours (F2) and
  activate endothelium (the other drive of M0). The core can therefore grow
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

- **Inputs:** cholesterol load and crystal contact (B4, M2); TNF, IL-1β and
  danger-signal fields; clearance capacity of neighbours.
- **Values in hand:** with oxidised LDL in culture, 10% of macrophages were
  apoptotic at 12 hours and all by 60 hours, with membranes failing only after
  that (Lin 2013): days as the order of magnitude before an uncleared corpse
  lyses.
- **Values needed, all gaps:** hazard of each fate per cell type and state in
  plaque; trigger thresholds; clearance capacity per macrophage; which route dominates in foam
  cells, smooth muscle cells and endothelium in vivo.
- **Tests:** core share and growth (Xing 2018; Donners 2005; Daissormont 2011,
  larger core with pDC depletion); macrophage time course (Ding 2010); the
  knock-outs listed under "How the experiments discriminate"; Pourteymour 2024 (more foam cell apoptosis with more
  phagocytosis gives a smaller core: silent death with clearance shrinks the
  plaque).
- **Sources still to read:** primary work on clearance capacity and on smooth
  muscle cell death in plaque; the contrary report on NLRP3 in ApoE−/− mice.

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

- **Lipid:** smooth muscle cells are 63 to 73% of foam cells in ApoE−/− mice at 6
  weeks of Western diet (Wang 2019, https://doi.org/10.1161/ATVBAHA.119.312434);
  most have lost actin (Shankman 2015, https://doi.org/10.1038/nm.3866).
- **Proliferation:** about 0.22 per day (0.14 to 0.32), derived from clone sizes 28
  days after carotid ligation (Chappell 2016,
  https://doi.org/10.1161/CIRCRESAHA.116.309799).
- **Values needed:** migration rate and matrix laid down per cell (gap). First form
  in `docs/test-plan-0.3-wall.md`.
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
