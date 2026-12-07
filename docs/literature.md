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
