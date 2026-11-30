# Literature extraction prompts (Paperclip Datasets)

Tool: Paperclip Datasets, https://paperclip.gxl.ai/datasets (GXL), free tier.
It reads full texts and links each value to the passage it came from.
**It finds sources; it does not replace them.** Every value used in the model
must be checked in the paper, and the paper is what we cite.

The texts below are the prompts as drafted; the text actually submitted may
have been edited in the tool. Raw exports are not kept in this repository.

## 1. Cap thickness (calibration run, known answer)

Purpose: test the tool on a value we already knew (Redgrave 2008: median
minimum cap 150 µm ruptured, 250 µm non-ruptured).

```
Fibrous cap thickness in human carotid atherosclerotic plaques measured by histology.
One row per study and patient group. Columns: cap thickness value with unit, which
statistic (minimum or representative; mean or median), dispersion, ruptured or
non-ruptured, symptomatic or asymptomatic, number of plaques, measurement method,
paper title, citation.
```

Outcome: the known values came back correctly. About a quarter of rows were
usable; most of the rest were classification thresholds (e.g. "< 200 µm")
rather than measurements.

## 2. Carotid wall histology

```
Histological measurements of the human carotid artery wall, healthy or atherosclerotic.
Include only studies that report their own measured numeric values with units, from
peer-reviewed full-text papers. Exclude classification thresholds, values cited from
other papers, simulated or modelled values, imaging-only measurements, preprints and
conference abstracts. One row per measurement per study. Columns: quantity measured
(intima, media or adventitia thickness; lumen diameter; cell or nuclear density per
area or volume), value with unit, dispersion, wall layer or plaque region, cell type
and marker, healthy or diseased, age group, number of specimens, section thickness,
fixation or shrinkage correction, paper title, citation.
```

Outcome: 20 rows, about half usable. The tool missed values present in some
abstracts (e.g. all layer thicknesses in Gamble 1993).

## 3. Mouse lesions, first version (failed)

Comma-separated lists inside column names were split wrongly, so lesion area
and vessel dimensions were never collected; most rows held only relative
effects. 4 of 38 rows usable. Kept for the record.

## 4. Mouse lesions, second version (one quantity per column)

```
Atherosclerotic lesion measurements in LDL receptor-deficient mice, control or
untreated groups only. Include only peer-reviewed full-text papers that report
absolute measured values with units. Exclude rows that give only a relative change
(percent reduction or fold change), values cited from other papers, preprints and
conference abstracts. One row per control group per study.
Columns:
1. Vascular site
2. Lesion area (absolute, with unit)
3. Lumen diameter or vessel wall thickness (with unit)
4. Macrophage content (count per area or percent of lesion area, with marker)
5. T cell content (count per area, with marker)
6. Neutrophil content (count per area, with marker)
7. Smooth muscle cell content (percent of lesion area, with marker)
8. Necrotic core size (absolute or percent of lesion area)
9. Diet composition
10. Diet duration
11. Age at sacrifice
12. Sex
13. Number of animals
14. Statistic and dispersion type (mean or median; SD or SEM)
```

Outcome: 26 rows, 22 with absolute lesion area. No neutrophil or vessel
dimension rows; all usable rows are aortic root, arch or whole aorta, none
carotid. Two preprints got through despite the exclusion.

## Lessons for future prompts

- Exclude thresholds and relative changes explicitly.
- One quantity per column; never a list inside a column name.
- Exclusions are not always respected: filter preprints afterwards.
- Expect missed values: the abstract may hold more than the tool extracted.
