# What the calibration data pin down in M0 and M1

> **Note of 30 December 2026.** The lag of 24 hours has no basis in Ding 2010, so what this page concludes from the
> one-day collar and about the lag is to be redone (`docs/corrections-2026-12-30.md`, row 2;
> `docs/translation-ledger.md`, G1). The text below is left as written.

Audit of 14 December 2026. Script: `model/endothelium/identifiability.py`
(about 10 seconds; run in CI with `--check`). Numbers below are from seed
20261214 and 20,000 samples; the script writes them to
`analysis/output/identifiability_m0_m1.json`.

## Why an audit and not a fit

Calibration consumes evidence. Most checks that pass in `test_ldl.py` and
`test_endothelium.py` were used to set parameters, so passing them shows only
that one parameter set fits all of them at once. The questions here are:
how many parameter combinations do the data actually fix; do the tests hold
over every parameter set that fits the calibration data, or only near the
chosen one; and which untried experiments would separate the sets that fit
equally well. The method follows the idea of parameter sloppiness
(Gutenkunst 2007, as summarised in Branson 2026): data fix a few stiff
combinations and leave other directions free, and sets that agree on the
calibration data can disagree on a new experiment.

The M1 calibration data are outcomes (lesion or none), so they give
inequalities rather than a likelihood. Instead of a Fisher information
matrix, the script samples a declared prior box and keeps the admissible
sets: those that reproduce every calibration outcome. Results are
conditional on the box (assumption): C* log-uniform 1000 to 10,000 mg/dl;
permeability factor with the collar 1 to 6; residence exponent k 0 to 1.
The steady-state entry load is computed in closed form and checked against
`ldl.run()`.

## M1: LDL residence

7,149 of 20,000 sampled sets reproduce all ten calibration outcomes.

| Quantity | Admissible range | What bounds it |
| --- | --- | --- |
| C* | 1282 mg/dl to the top of the prior | Lower bound only: no accumulation without constriction at 1281 mg/dl (LDLr−/−, Western diet, sham and non-constrictive collar) |
| Lesion threshold upstream, C* / (permeability factor × s^(−k)) | 262 to 731 mg/dl | LDLr−/− on chow (no lesion) and ApoE−/− on chow (lesion) |
| Permeability factor with the collar | 1.0 to 6.0 (whole prior) | Not separated from k |
| Residence exponent k | 0 to 1 (whole prior) | Not separated from the permeability factor |
| Rate | Unconstrained | Lesion outcomes do not depend on it; the one-day collar test passes at every rate down to 10⁻⁴ per hour |

So the ten calibration outcomes fix two quantities, each only as an
interval. Three groups set the bounds (LDLr−/− on Western diet without
constriction, LDLr−/− on chow, ApoE−/− on chow); the other outcomes follow
from them.
The permeability factor and k trade against each other along the threshold;
the rate is free.

**Tests over the admissible set.** A test that holds in every admissible set
is robust; one that holds in only part of it passed partly because of the
values chosen within the calibrated range, and counts as weaker evidence.

| Test | Holds in | Reading |
| --- | --- | --- |
| No lipid accumulating inside the collar in wild type (Baetta 2007) | 100% | Robust |
| Excess entry on chow against Western diet in ApoE−/− between 0.1 and 0.7 (observed lesion ratio 0.27) | 93% | Fragile; the ratio ranges from 0.00 to 0.54 |
| Lipid accumulating inside the collar in ApoE−/− on Western diet (Baetta 2007) | 42% | Fragile: it passed because permeability 2.5 and k = 1/3 were chosen. Negative result on record |
| Nothing after a one-day collar (Ding 2010) | All sets | Not informative about M1: within one day the lag of M0 keeps permeability at rest. It repeats the information used to set the lag (no MCP-1 at day 1), so it is a consistency check, not an independent test |

**Known failure, structural.** LDLr−/− on Western diet gets 1.18 to 1.39
times the excess entry of ApoE−/− in every admissible set, against a lesion
0.4 times as large. No choice of M1 parameters repairs it: total cholesterol
is the wrong input across genotypes.

**Untried experiments, most discriminating first.** Share of admissible sets
predicting "yes"; disagreement is 1 when the sets split evenly, 0 when they
agree.

| Disagreement | Yes | Experiment |
| --- | --- | --- |
| 0.98 | 49% | Constrictive collar at 1281 mg/dl (LDLr−/−, Western diet): lipid accumulating inside the collar |
| 0.94 | 47% | Constrictive collar at a plasma cholesterol of 450 mg/dl: lesion upstream |
| 0.86 | 43% | No collar at 2500 mg/dl: lipid accumulating (upper end set by the prior) |
| 0.63 | 68% | Constrictive collar at 550 mg/dl: lesion upstream |
| 0.46 | 23% | Constrictive collar at 350 mg/dl: lesion upstream |
| 0.36 | 18% | Constrictive collar at 731 mg/dl (ApoE−/−, chow): lipid accumulating inside the collar |
| 0.26 | 87% | Constrictive collar at 650 mg/dl: lesion upstream |

The first is already measurable on existing sections (lipid staining inside
the collar in LDLr−/− mice on Western diet) and separates the permeability
factor from k. A diet that brings plasma cholesterol to 400 to 500 mg/dl
under a constrictive collar would narrow the threshold most. This ranking
was made before any such data were looked at.

## M0: shear sensing

Calibration: MCP-1 positive share upstream of the collar, none at day 1, 46%
at day 2, 72% at day 7 (Ding 2010). Day 1 is an inequality; days 2 and 7
are two values.

**Sensitivity.** Against five parameters (lag, time constant on, read-out
scale, half-activation shear, steepness), the two values have rank 2
(singular values 32 and 10, in units of the 0.03 tolerance per log-unit of
parameter): they fix two combinations and leave three directions free. The
time constant off and the drive threshold are not touched by any data.

**Family 1, lag against time constant.** Twelve pairs fit equally well,
from lag 24 h with time constant 23.6 h to lag 46 h with 2.0 h. A lag below
about 24 h fails the day-1 value. They disagree on MCP-1 at 36 hours: 0 to
29%. One measurement between days 1 and 2 would separate them. The same lag
and time constant drive permeability in M1, so this choice also moves M1
results.

**Family 2, shape of the shear response.** With the upstream plateau fixed
(0.721), 3,168 sampled shapes keep the read-out scale at or below 1:
half-activation shear 0.41 to 0.99, steepness 2 to 12. They agree at the
calibrated shear (0.38 of baseline) and disagree elsewhere:

| Relative shear | MCP-1 plateau across the family |
| --- | --- |
| 0.5 | 10 to 72% |
| 0.6 | 1 to 72% |
| 0.7 | 0 to 70% |
| 0.8 | 0 to 62% |
| 0.9 | 0 to 39% |

A collar of intermediate constriction, with flow measured by ultrasound,
would fix the shape. Until then, any result that depends on shear between
0.4 and 1 (for example the growing plaque narrowing the lumen) rests on the
assumed half-activation 0.7 and steepness 4.

## Free parameters against independent observations

| Switch | Parameters | Calibration observations | Combinations fixed |
| --- | --- | --- | --- |
| M0 | 7 (half-activation, steepness, lag, time constant on, time constant off, drive threshold, read-out scale) | 2 values and 1 inequality (Ding 2010) | 2, plus a lower bound on the lag |
| M1 | 4 (C*, permeability factor, k, rate) plus the shear at which permeability is fully raised, set by design | 10 outcomes, 3 active | 2, both as intervals |
| M2c | 3 (crystal threshold, permeability with crystals, drive to adhesion) | None in vivo | 0; permeability with crystals from culture |

Results that depend on a free direction are to be reported with that
dependence, and the direction is a candidate for a measurement before any
claim is made.

## Limits of the audit

- The prior box is an assumption; the upper end of C* is the prior's.
- M1 uses steady state at 6 weeks; time-dependent outcomes (content, M2c)
  were not sampled, only the rate bound.
- The M0 sensitivities use 10% secant steps, because the lag acts in whole
  time steps of 1 hour.
- Switches M2 to M5 and the behaviours B2 to B9 are not written, so the
  stand-in read-out "lesion predicted" (lipid accumulating under an activated
  endothelium) is what is audited here.
