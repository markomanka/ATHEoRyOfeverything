# Calibration and tests for B2 to B4, decided before building

> **Note of 30 December 2026.** The calibration planned here uses the lag of M0 and areas on sections; both are
> corrected (`docs/corrections-2026-12-30.md`, rows 2 and 12, section 4). The text below is left as written.

Dated 14 December 2026, Marco Manca. Written and committed before any code for
B2 to B4 exists and before any of these comparisons has been run. The split
below is not changed after the first run; if it has to change, the change is
added below with its date and reason, and the old split stays readable.

## What is being built

Monocyte entry (B2), differentiation into macrophages (B3) and lipid uptake
into foam cells (B4), as a Python reference on top of M0 and M1: each
endothelial column also carries monocytes, macrophages, the lipid they hold,
and extracellular lipid. The intimal area of a section follows from the
volume of these contents per column. Smooth muscle cells, matrix, cell death
and drainage are not in this step (B9, F1 to F5, M4).

## Parameters

| Parameter | Treatment |
| --- | --- |
| Monocyte entry per unit endothelial adhesion | Free, calibrated |
| Lipid uptake by macrophages (rate, with a capacity per cell) | Free, calibrated |
| Volume per unit of extracellular lipid content | Free, calibrated |
| Monocyte supply in blood, rising with plasma cholesterol | Fixed form (proportional to cholesterol), assumption: one cholesterol level in the calibration data cannot fix it |
| Differentiation time, monocyte to macrophage | Fixed, assumption: both are stained as macrophages, so the data cannot fix it |
| Cell volumes (monocyte, macrophage, fully loaded foam cell) | Fixed, from literature or stated as assumption in the register before fitting |

Three free parameters against four calibration values. The identifiability
audit (`docs/identifiability.md`) is rerun for them after calibration.

## Split

| Use | Data (register rows) | Read-out in the model |
| --- | --- | --- |
| **Calibration** | ApoE−/−, Western diet, constrictive collar: intimal area 0.5 mm upstream at weeks 1, 3 and 6 (von der Thüsen 2001; rows 171, 172) | Intimal area of a virtual section 0.5 mm upstream, protocol `pressure_fixed_cryo` |
| **Calibration** | Ratio of macrophage to lipid stained area upstream at day 28: 16% to 29% (Ding 2010; row 164) | Macrophage area over lipid area |
| **Test** | The same ratio at days 14 (6% to 6%) and 56 (34% to 42%) (row 164) | As above |
| **Test** | Upstream intimal area at days 14, 28 and 56: 21, 75 and 171 ×10³ µm² (Ding 2010; row 162) | Intimal area, Ding's protocol |
| **Test** | ApoE−/−, chow, constrictive collar: 0.40 ×10⁵ µm² at week 6 (row 171) | Intimal area, no retuning |
| **Test** | Plaque growth upstream between weeks 5 and 9, about 58,500 to 76,700 µm² (Donners 2005; `docs/vessel-segment-spec.md`, test 1) | Intimal area; different laboratory |
| **Test** | Upstream, younger part richer in macrophages than the older part next to the device (Xing 2018; row 154) | Macrophage share along the vessel; pattern only |
| **Known failure, carried over** | LDLr−/− time course: 0.03, 0.10, 0.59 ×10⁵ µm² at weeks 1, 3, 6 (row 172) | Recorded, not tuned away (M1 genotype failure) |

## Choices made in advance

- **Ratios, not shares.** Ding's shares are of the whole intima, which also
  holds smooth muscle (7 to 16%) and matrix that this step does not model.
  A share would then be fitted to a denominator the model lacks. The
  macrophage to lipid ratio uses only what the model holds. The stains
  overlap (a foam cell is both), so the model counts lipid inside foam cells
  in both areas, as the stains would.
- **Areas through virtual sections,** with each study's protocol, never
  in vivo values compared with slide values directly.
- **Pass criteria.** A calibration or test value passes when the model lies
  within the reported spread (mean ± SD or ± SE as reported, n as in the
  register); ratios pass within a factor of 1.5, given that the shares are
  read from figures. The criteria are not widened after the first run.
- **Expected failures, stated now.** Without smooth muscle, cell death and a
  necrotic core, the model is expected to fall short of the late values
  (day 56, week 6 composition) and to miss the core altogether. A pass there
  would itself need checking.

## Amendment, 15 December 2026, before the first run

Details the split left open, fixed before any B2 to B4 code was run:

- **Site and conversion.** Intimal area is read 0.5 mm upstream of the
  collar (the ring centred at z = 2500 µm). von der Thüsen 2001 and Ding 2010
  were pressure-fixed (`pressure_fixed_cryo`, no conversion); Donners 2005 was
  immersion-fixed paraffin (`immersion_paraffin`, tissue area factor 1.04).
- **Plasma cholesterol of Ding 2010:** 22 to 30 mmol/l (row 167); the model
  uses the middle, 26 mmol/l = 1005 mg/dl.
- **Donners 2005:** the register holds no spread, so its test is the growth
  ratio between weeks 5 and 9 (observed 1.31), passing within a factor of
  1.5, with the absolute areas reported beside it.
- **Volume to area.** Area shares in a section equal volume shares in the
  tissue (Delesse principle); the intimal thickness of a column is its volume
  over the footprint of its endothelial cell, and the intima grows inward
  from the internal elastic lamina.
- **Outside the plan, reported but not scored:** the sham intimal area of
  ApoE−/− on Western diet (0.03 ×10⁵ µm², row 171), as a check of the healthy
  baseline.
- **Known limit, stated before running:** the lumen does not narrow as the
  plaque grows (milestone 0.3), so shear stays that of the healthy collared
  vessel. The Xing 2018 pattern along the vessel cannot emerge without a
  growth front and is expected to be absent.
