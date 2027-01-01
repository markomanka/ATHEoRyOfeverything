# Literature

## Findings the model should test

| Paper | Finding (spatial level) | Module |
|---|---|---|
| CXCR4 blockade and neutrophils, J Mol Cell Cardiol 2014, https://doi.org/10.1016/j.yjmcc.2014.04.021 | Neutrophil adhesion, plaque expansion, intraplaque haemorrhage (mouse) | Wall, mouse scale |
| SRF multiomics network, Clin Transl Med 2021, https://doi.org/10.1002/ctm2.458 | Human carotid plaque composition and haemorrhage | Wall, human scale |
| Macrophage polarization markers, Atherosclerosis 2012, https://doi.org/10.1016/j.atherosclerosis.2012.09.013 | M1 at shoulders, M2 in adventitia, CD163 with haemorrhage | Wall, human scale |
| SPTBN1 and leaky microvessels, Angiogenesis 2024, https://doi.org/10.1007/s10456-024-09921-z | Microvessel stiffness and permeability | Microvessel |
| Plasmacytoid dendritic cells and T cells, Circ Res 2011, https://doi.org/10.1161/CIRCRESAHA.111.256529 | pDCs scarce in plaque; act in lymphoid tissue | Lymphoid |
| Monocyte LPS response and blood pressure, Front Immunol 2024, https://doi.org/10.3389/fimmu.2024.1286382 | Circulating monocytes, ex vivo | Systemic input |
| CC chemokine ligands, Neth Heart J 2016, https://doi.org/10.1007/s12471-016-0884-9 | Serum CCL5 and CCL18 vs coronary disease | Systemic input |

## Similar work (airways and other)

| Paper | Use |
|---|---|
| Alveolar duct model, Int J Mol Sci 2022, https://doi.org/10.3390/ijms232213920 | Analytic surfaces in a small domain, as planned here |
| Coupled model, Commun Med 2024, https://doi.org/10.1038/s43856-024-00442-w | Coupling approach |

## Earlier agent-based models of atherosclerosis (method benchmarks)

| Paper | Use |
|---|---|
| Bhui and Hayenga 2017, https://doi.org/10.1371/journal.pcbi.1005523 | Leukocyte transmigration with diffusing LDL and cytokines; parameter source |
| Corti et al. 2020, https://doi.org/10.1016/j.compbiomed.2020.103623 | 2D cross-sections coupled to 3D flow; supports the thin-slab choice |
| Caballero et al. 2025, https://doi.org/10.3389/fbioe.2025.1549104 | Hybrid model |
| Caballero et al. 2026, https://doi.org/10.1016/j.compbiomed.2026.111715 | Validation against imaging in minipigs |
| Ciri et al. 2021, https://doi.org/10.1038/s41598-021-92084-4 | Shear-dependent leukocyte adhesion vs patient follow-up |

## Single-cell references

| Paper | Use |
|---|---|
| Integrated plaque atlas, Nat Commun 2025, https://doi.org/10.1038/s41467-025-63202-x | Agent types and soft bounds on proportions (see `data/atlas/`) |
| Femoral plaque atlas, J Cardiovasc Dev Dis 2022, https://doi.org/10.3390/jcdd9120465 | Low weight: one sample; warns that vascular beds differ |

Parameter values with sources are in `references/reference_register.csv`.

## Geometry, remodelling and flow (full texts checked)

| Paper | Use |
|---|---|
| Gamble et al. 1993, https://doi.org/10.1016/0021-9150(93)90158-q | Carotid wall layer thicknesses (intima 0.09, media 0.61, adventitia 0.35 mm) |
| Glagov et al. 1987, https://doi.org/10.1056/NEJM198705283162204 | Lumen kept up to about 40% relative plaque area; basis of stage S2 |
| Slager et al. 2005, https://doi.org/10.1038/ncpcardio0274 | Stage sequence: eccentric growth, outward remodelling, shoulder fissuring, narrowing |
| Slager et al. 2005b, https://doi.org/10.1038/ncpcardio0298 | Companion review: shear acts through the endothelium (plasmin, NO, TGF-β) to thin the upstream cap; macrophages upstream, smooth muscle cells downstream; endothelial apoptosis 2.7% upstream vs 18.8% downstream |
| Funaki et al. 2011, https://doi.org/10.1016/j.jvs.2010.10.105 | Advanced plaque: core fraction 0.42/0.66, minimum cap 80–100 µm, NASCET 73–77% |
| Redgrave et al. 2008, https://doi.org/10.1161/STROKEAHA.107.507988 | Cap thickness, ruptured vs non-ruptured (abstract) |
| Pasterkamp et al. 1999, https://doi.org/10.1161/01.ATV.19.1.54 | Shoulder definition; patchiness of cap and shoulder inflammation |
| Lovett and Rothwell 2003, https://doi.org/10.1159/000072559 | Carotid ulcers mostly upstream of the maximum stenosis (70.5% vs 12.6%) |
| Groen et al. 2007, https://doi.org/10.1161/STROKEAHA.107.484766 | Shear stress over a carotid plaque; ulcer at highest shear (one patient) |

Full-text PDFs are not kept in this repository (copyright); the reference
register records what was read where.

## 3D geometry and the mouse collar model (full texts checked unless noted)

| Paper | Use |
|---|---|
| von der Thüsen et al. 2001, https://doi.org/10.1161/01.CIR.103.8.1164 | Carotid collar model: 0.3 mm Silastic collar, lesions upstream; carotid outer diameter 0.36 mm |
| Daissormont et al. 2011, https://doi.org/10.1161/CIRCRESAHA.111.256529 | pDC study: collared carotid plaque volume from sections every 100 µm; pDCs adventitial |
| Bot et al. 2014, https://doi.org/10.1016/j.yjmcc.2014.04.021 | CXCR4 study: aortic root, haemorrhage 5/8 vs 1/8, neutrophils 32 vs 21 per lesion |
| Baetta et al. 2007, https://doi.org/10.1016/j.atherosclerosis.2007.03.035 | Sham and collared carotid areas over time; 3 mm collar; outward remodelling |
| Donners et al. 2005, https://doi.org/10.1111/j.1600-6143.2005.00821.x | Collar lesion growth, 5 to 9 weeks, at maximal stenosis |
| Jurtz et al. 2020, https://doi.org/10.1038/s41598-020-78632-4 | 3D plaque distribution in mouse aorta (abstract) |
| Engster et al. 2025, https://doi.org/10.1038/s41598-025-93967-6 | Automated segmentation of aortic root sections (abstract) |
| Liu et al. 2021, https://doi.org/10.3389/fphys.2021.715265 | Plaque shape scaling: area ∝ V^0.74, length ∝ V^0.41 |
| Hossain et al. 2024, https://doi.org/10.1007/s10237-024-01834-6 | Plaque parameters (extent, stenosis, skewness, eccentricity); upstream-skewed plaques see highest shear |
| Han et al. 2022, https://doi.org/10.1001/jamacardio.2021.5705 | Culprit lesions proximal and at bifurcations (abstract) |
| Deng et al. 2021, https://doi.org/10.21037/qims-20-1291 | Tortuosity and basilar plaque (abstract) |
| Kigka et al. 2018 (preprint), https://arxiv.org/abs/1903.05525; Borisenko et al. 2022, https://doi.org/10.1007/s10958-022-05842-8 | 3D reconstruction from CT (abstracts) |
| Wei et al. 2020, https://doi.org/10.21037/qims.2019.09.11; Balu et al. 2026, https://doi.org/10.1016/j.jocmr.2026.102733 | Carotid 3D vessel-wall MRI: wall measures; plaque components (abstracts) |

## Cell behaviour and signalling

| Paper or resource | Use |
|---|---|
| Bound et al. 2026 (preprint, not peer reviewed), https://doi.org/10.64898/2026.11.23.768742 | Myeloid states as a fixed modular set; lipid- vs scar-associated TREM2+ macrophages; TGF-beta and R848 polarizations; scLAVI mapping |
| LIANA ligand-receptor resource (OmniPath consensus, CellPhoneDB, CellChatDB and others), https://github.com/saezlab/liana-py | Source of the curated interactions in `references/interactions/` |

## Added 8 December 2026

Shear, flow and the collar model:

- Xing R, et al. Temporal and spatial changes in wall shear stress during atherosclerotic plaque progression in mice. R Soc Open Sci 2018;5:171447. https://doi.org/10.1098/rsos.171447
- Xing R. Wall shear stress and atherosclerotic plaque progression (thesis, Erasmus University Rotterdam, 2017). https://repub.eur.nl/pub/117214
- Ding SF, et al. A causal relationship between shear stress and atherosclerotic lesions in apolipoprotein E knockout mice assessed by ultrasound biomicroscopy. Am J Physiol Heart Circ Physiol 2010;298:H2121-9. https://doi.org/10.1152/ajpheart.00308.2009 (printed shear values ten times too low; see the register)
- Cheng C, et al. Atherosclerotic lesion size and vulnerability are determined by patterns of fluid shear stress. Circulation 2006;113:2744-53. https://doi.org/10.1161/CIRCULATIONAHA.105.590018 (abstract only)
- van Bochove GS, et al. MRI-determined carotid artery flow velocities and wall shear stress in a mouse model of vulnerable and stable atherosclerotic plaque. MAGMA 2010;23:77-84. https://doi.org/10.1007/s10334-010-0200-4 (abstract only)
- Zhang X, Zhu X, Chen B. Inhibition of collar-induced carotid atherosclerosis by recombinant apoA-I cysteine mutants in apoE-deficient mice. J Lipid Res 2010;51:3434-42. https://doi.org/10.1194/jlr.M008573

Lipid physical state and crystals:

- Engelman DM, Hillman GM. Molecular organization of the cholesteryl ester droplets in the fatty streaks of human aorta. J Clin Invest 1976;58:997-1007.
- Ginsburg GS, Atkinson D, Small DM. Physical properties of cholesteryl esters. Prog Lipid Res 1984;23:135-67. https://doi.org/10.1016/0163-7827(84)90002-X
- Mitov M. Cholesteric liquid crystals in living matter. Soft Matter 2017;13:4176-209. https://doi.org/10.1039/c7sm00384f
- Yutani C, et al. Hypothesis on the role of cholesterol crystals in spontaneously ruptured aortic plaques. Am Heart J Plus 2025;51:100507. https://doi.org/10.1016/j.ahjo.2025.100507
- Nishimura S, et al. Cholesterol crystal as a new feature of coronary vulnerable plaques: an optical coherence tomography study. J Cardiol 2017;69:253-9. https://doi.org/10.1016/j.jjcc.2016.04.003
- Pelcovits RA, Meyer RB. Piezoelectricity of cholesteric elastomers. Preprint, 1994. https://arxiv.org/abs/cond-mat/9412091

Mechanosensing:

- Shinge SAU, et al. Mechanosensitive Piezo1 channel evoked-mechanical signals in atherosclerosis. J Inflamm Res 2021;14:3621-36. https://doi.org/10.2147/JIR.S319789 (narrative review; primary sources still to be read)

## Added 9 December 2026

Piezo1, crystals at initiation, leukocytes:

- Lan Y, et al. Piezo1-mediated mechanotransduction contributes to disturbed flow-induced atherosclerotic endothelial inflammation. J Am Heart Assoc 2024;13:e035558. https://doi.org/10.1161/JAHA.123.035558
- Pourteymour S, et al. PIEZO1 targeting in macrophages boosts phagocytic activity and foam cell apoptosis in atherosclerosis. Cell Mol Life Sci 2024;81:331. https://doi.org/10.1007/s00018-024-05372-3
- Zhao F, et al. Piezo-type mechanosensitive ion channel component 1 (PIEZO1) is upregulated in peripheral arterial disease (PAD) and a novel murine PAD model. JVS Vasc Sci 2025. https://doi.org/10.1016/j.jvssci.2025.100394
- Konishi T, et al. Vascular 2023. https://doi.org/10.1177/17085381231192380 (abstract only)
- Mu YY, et al. The mechanosensation-metabolism-inflammation axis: the central role of Piezo1 and TRPV4 in hypertension-related atherosclerosis. Int J Gen Med 2026. https://doi.org/10.2147/IJGM.S610549 (review)
- Kowara M, Cudnoch-Jedrzejewska A. Pathophysiology of atherosclerotic plaque development: contemporary experience and new directions in research. Int J Mol Sci 2021;22:3513. https://doi.org/10.3390/ijms22073513 (review)
- Baumer Y, et al. Hyperlipidemia-induced cholesterol crystal production by endothelial cells promotes atherogenesis. Nat Commun 2017;8:1129. https://doi.org/10.1038/s41467-017-01186-z
- Thazhathveettil J, et al. Atherosclerotic plaque crystals induce endothelial dysfunction. Int J Mol Sci 2025;26:9758. https://doi.org/10.3390/ijms26199758
- O'Rourke SA, et al. Cholesterol crystals drive metabolic reprogramming and M1 macrophage polarisation in primary human macrophages. Atherosclerosis 2022;352:35-45. https://doi.org/10.1016/j.atherosclerosis.2022.05.015
- Li X, Sallam T. A (cholesterol) crystal clear path to inflammasome activation in atherosclerosis. J Lipid Res 2024;65:100554. https://doi.org/10.1016/j.jlr.2024.100554 (commentary)
- Mauersberger C, et al. Where the action is: leukocyte recruitment in atherosclerosis. Front Cardiovasc Med 2022;8:813984. https://doi.org/10.3389/fcvm.2021.813984 (review)
- Mendieta G, et al. Eur Heart J 2026. https://doi.org/10.1093/eurheartj/ehag846 (PESA cohort)

Cell death and the inflammasome (reviews; not specific to plaque; read in part):

- Frank D, Vince JE. Pyroptosis versus necroptosis: similarities, differences, and crosstalk. Cell Death Differ 2019;26:99-114. https://doi.org/10.1038/s41418-018-0212-6
- Eskander G, et al. Insights on the crosstalk among different cell death mechanisms. Cell Death Discov 2025;11:56. https://doi.org/10.1038/s41420-025-02328-9
- Xiao N, et al. The NLRP3 inflammasome at the crossroads of innate immune signaling and cell death. Cell Mol Immunol 2026;23:1194-1218. https://doi.org/10.1038/s41423-026-01463-2
- Pan YH, et al. Necroptosis: a new link between cell death and inflammation. Neuroimmunol Neuroinflammation 2016;3:156-60. https://doi.org/10.20517/2347-8659.2015.59
- Mardi A, et al. Inflammasome-mediated cell death pathways in female reproductive disorders. J Ovarian Res 2026;19:325. https://doi.org/10.1186/s13048-026-02221-8

Cited in those reviews, to read before the fate rules get rates: Duewell 2010
(Nature); Lin 2013 (Cell Rep); van der Heijden 2017 (MCC950 in ApoE-/- mice).

## Added 10 December 2026

Inflammasome and necroptosis in mouse atherosclerosis (primary papers):

- Duewell P, et al. NLRP3 inflammasomes are required for atherogenesis and activated by cholesterol crystals. Nature 2010;464:1357-61. https://doi.org/10.1038/nature08938
- Lin J, et al. A role of RIP3-mediated macrophage necrosis in atherosclerosis development. Cell Rep 2013;3:200-10. https://doi.org/10.1016/j.celrep.2012.12.012
- van der Heijden T, et al. NLRP3 inflammasome inhibition by MCC950 reduces atherosclerotic lesion development in apolipoprotein E-deficient mice: brief report. Arterioscler Thromb Vasc Biol 2017;37:1457-61. https://doi.org/10.1161/ATVBAHA.117.309575 (carotid collar model)

## Aging, lymphatics and model identifiability (read 14 December 2026, text only, figures not seen)

| Paper | Use |
|---|---|
| Wagner et al. 2026, Nat Cardiovasc Res 5:961-976, https://doi.org/10.1038/s44161-026-00870-y | Cardiac lymphatics decline from 16 months; reducing them in young mice (Vegfr3 deletion, AAV9-sFlt4) raises macrophages and fibrinogen; IFN-gamma raises nuclear IL-33 in lymphatic endothelium. Published input for M4 (myocardium, not artery) |
| Aljakna Khan et al. 2026, Aging Cell 25:e70768, https://doi.org/10.1111/acel.70768 | Wild-type heart at 6 and 24 months, spatial data include the aortic root; n = 3 per sex and age; per-animal pseudotime shift not significant. Public data (SenNet), licence to check before use |
| Zeng et al. 2025, Aging Dis 16:1889-1917, https://doi.org/10.14336/AD.2024.0922 | Narrative review of vascular inflammaging; catalogue ideas only (eNOS uncoupling, paracrine senescence) |
| Branson 2026, "How would you actually build a systems immunology model?", https://www.branson.kim/p/how-would-you-actually-build | Essay, not reviewed, synthetic examples: parameter sloppiness, regularisation lowers spread not bias, shares against absolute counts. Method only |
| Gutenkunst et al. 2007, PLoS Comput Biol 3:e189, https://doi.org/10.1371/journal.pcbi.0030189 | Sloppy parameter sensitivities; basis of `docs/identifiability.md` (cited via Branson, not read) |

## Sources of lesional macrophages (read 26 December 2026; full texts with figures supplied by Marco)

| Paper | Use |
|---|---|
| Robbins et al. 2013, Nat Med 19:1166-72, https://doi.org/10.1038/nm.3258 | Full text with figures. Apoe−/− aorta, established disease: 92% of macrophages BrdU-labelled within 4 weeks; at most about 13% of new macrophages from blood, the rest local division; early lesions draw more on recruitment. Test T5 and M8 |
| Lindau et al. 2016, Basic Res Cardiol 111:20, https://doi.org/10.1007/s00395-016-0535-8 | Full text with figures. SYK inhibition halves blood monocytes; prevents early lesions but not growth of established ones (lesions still grew by more than 50%; Ki67 share unchanged). Test T6 |
| Swirski et al. 2007, J Clin Invest 117:195-205, https://doi.org/10.1172/JCI29950 | Full text with figures. Ly-6C^hi monocytes double in blood every month on high-fat diet. Rule of M9 |
| Tacke et al. 2007, J Clin Invest 117:185-94, https://doi.org/10.1172/JCI28549 | Full text with figures. Ly-6C^hi monocytes enter plaques using CCR2, CX3CR1 and CCR5. Background for M7 |
| Althagafi et al. 2026, Circ Res 139:e328541, https://doi.org/10.1161/CIRCRESAHA.126.328541 | Full text with figures. Ldlr−/−: resident intimal macrophages rise then decline; monocyte recruitment progressively expands lesion macrophages early. Tests T7 and T9 |
| Cybulsky et al. 2016, Circ Res 118:637-52, https://doi.org/10.1161/CIRCRESAHA.115.306542 | Review, full text. First foam cells are resident intimal myeloid cells; recruitment rises after about 2 weeks of hypercholesterolaemia; stages of mouse lesions by weeks of diet. Background for the open point P-03-6 |

## What limits lesional macrophages (26 December 2026, PubMed)

| Paper | Use |
|---|---|
| Potteaux et al. 2011, J Clin Invest 121:2025-36, https://doi.org/10.1172/JCI43802 | Abstract. Macrophages −72% in 4 weeks once recruitment is suppressed; stable apoptosis; no egress. Loss rate of F1 |
| Swirski et al. 2006, Proc Natl Acad Sci USA 103:10340-5, https://doi.org/10.1073/pnas.0604260103 | Abstract. Labelled monocytes entering the aorta rise with age and correlate with lesion surface area. Test T11, basis of M10 |
| Lhoták et al. 2016, J Am Heart Assoc 5:e003945, https://doi.org/10.1161/JAHA.116.003945 | Passages with numbers, figures not seen. BrdU-positive cells per section at 2 h: 3.64 (12 weeks) to 1.31 (24 weeks); 43% of new cells born locally early; no apoptosis in fatty streaks. Test T10. Disagrees with Robbins 2013 on when division matters |
| Zhu et al. 2009, J Exp Med 206:2141-9, https://doi.org/10.1084/jem.20090866 | Passages with numbers, figures not seen. Division and recruitment rise together over the first weeks; 88% of dividing nuclei at lesion borders. Basis of M10 |
| Härdtner et al. 2020, Basic Res Cardiol 115:78, https://doi.org/10.1007/s00395-020-00838-4 | Passages with numbers, figures not seen. Lower cholesterol halves division; no egress. Background: division depends on lipid uptake |
| Williams et al. 2020, Nat Immunol 21:1194-204, https://doi.org/10.1038/s41590-020-0768-4 | Passages with numbers, figures not seen. Resident intimal macrophages: Ki67 in 5.7%; negligible in plaque by day 84. Background |

## Flow and wall mechanics (27 December 2026)

References, use and how far each was read: `docs/flow-and-mechanics.md` (Pedrigi 2016,
Patel 2021, Thon 2018, Warren 2025, Caballero 2026, Pfaller 2024, Eberth 2009a and
2009b, Ferruzzi 2011, Omojola 2022).

## Heartbeat and growth (27 December 2026)

References, use and how far each was read: `docs/heartbeat-and-growth.md`.

## Pulsation, distortion and concentrations (27 December 2026)

References, use and how far each was read: `docs/pulsation-and-concentrations.md`.

## What makes smooth muscle grow, and inflammation (28 December 2026)

References, use and how far each was read: `docs/test-plan-0.3-muscle.md`, section "Reading".

## Translation ledger (30 December 2026)

Every rule and test of milestone 0.3 against its sources, with DOIs and how far each was read: `docs/translation-ledger.md`.

## Donners 2005 in full, and a clinical landscape (1 January 2027)

- **Donners 2005** (https://doi.org/10.1111/j.1600-6143.2005.00821.x). Full text supplied by Marco; figures not seen. Collar in ApoE−/− mice, controls of a drug
  study: the values of test T2, with fixation, statistic and cholesterol now in the register. Use:
  `docs/translation-ledger.md`, I4; `docs/repair-plan-0.3.md`, T2.
- **Bakhshi 2026** (https://doi.org/10.1016/j.jacadv.2026.103428). State-of-the-art review on the management of
  multivessel coronary artery disease. Full text supplied by Marco; the central illustration not seen. No value enters
  the register. Use: a map of the human end.
  - What clinicians decide on: anatomical complexity, flow reserve across a lesion, plaque seen by intravascular imaging
    or CT. A human model would have to produce these read-outs.
  - Natural experiments on the wall: a mammary artery graft stays open in over 90% at 10 years, a vein graft in about
    half; restenosis inside stents is a smooth muscle response to a device.
  - Accelerators: diabetes, end-stage kidney disease, immunosuppression after transplant.
  - Its outcomes are events (death, infarction, repeat procedures), not lesion size.
