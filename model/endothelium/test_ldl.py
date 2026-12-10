"""Tests of switch S1 (LDL entry and retention) together with S0.
    python model/endothelium/test_ldl.py

"Calibration": the outcome was used to choose c_star and perm_collar, so the
check only shows that one pair of values fits all groups at once.
"Test": not used for any parameter. "Known failure" and "Known limit" are
results kept on record; they do not fail the run.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import endothelium as en  # noqa: E402
import ldl  # noqa: E402

fails = []


def check(cond, msg):
    print(("ok:   " if cond else "FAIL: ") + msg)
    if not cond:
        fails.append(msg)


def note(msg):
    print("note: " + msg)


P = ldl.S1Params()
up = {}

# Constrictive collar, 6 weeks, all groups (von der Thuesen 2001; Baetta 2007)
for g, obs in ldl.GROUPS.items():
    r, _, _ = ldl.run(g, "constrictive_collar", 42)
    up[g] = r
    check(r["upstream"]["lesion_predicted"] == obs["lesion"],
          f"Calibration: {g} ({obs['cholesterol']:.0f} mg/dl), constrictive collar: lesion upstream "
          f"{'predicted' if r['upstream']['lesion_predicted'] else 'not predicted'}, "
          f"{'observed' if obs['lesion'] else 'not observed'}")
    check(not r["inside"]["lesion_predicted"], f"Test: {g}: no foam-cell lesion predicted inside the collar")

# No constriction: no lesion even at the highest cholesterol
for g in ("apoe_western", "ldlr_western"):
    for e in ("sham", "non_constrictive_collar"):
        r, _, _ = ldl.run(g, e, 42)
        check(not any(v["accumulating"] or v["adhesion"] > 0 for v in r.values()),
              f"Calibration: {g}, {e}: no lipid accumulation and no activation")

# Collar removed after one day (Ding 2010: no permeability change at day 1, no lesion at 8 weeks)
r, _, st = ldl.run("apoe_western", "collar_one_day", 56, record_days=(1.0,))
check(not r["upstream"]["lesion_predicted"] and abs(r["upstream"]["relative_to_healthy"] - 1) < 0.01,
      "Test: collar for one day: lipid content back at the healthy level at 8 weeks, no lesion")

# Lipid without a lesion inside the collar at high cholesterol
a = up["apoe_western"]["inside"]
check(a["accumulating"] and a["adhesion"] == 0.0,
      "Test (qualitative): ApoE-/- on Western diet: lipid accumulates inside the collar without endothelial "
      "activation; Baetta 2007 found extracellular lipid in the intracollar intima of ApoE-/- mice, scarce in wild type")
check(not up["wild_type_western"]["inside"]["accumulating"], "Test (qualitative): wild type: no lipid accumulation inside the collar")

# Dose: chow against Western diet in ApoE-/- (observed intima 0.40 against 1.46, ratio 0.27, wide spread)
ratio = up["apoe_chow"]["upstream"]["excess_entry"] / up["apoe_western"]["upstream"]["excess_entry"]
check(0.1 < ratio < 0.7, f"Test: ApoE-/- chow against Western diet: excess lipid entry ratio {ratio:.2f} (observed lesion ratio 0.27)")

# Known failure: total cholesterol does not order the genotypes
kf = up["ldlr_western"]["upstream"]["excess_entry"] / up["apoe_western"]["upstream"]["excess_entry"]
note(f"Known failure: LDLr-/- on Western diet gets {kf:.2f} times the excess entry of ApoE-/-, but its lesion is 0.4 times "
     "as large (0.59 against 1.46). Total cholesterol is not the right input across genotypes")

# Known limit: no difference between upstream and downstream
d, u = up["apoe_western"]["downstream"], up["apoe_western"]["upstream"]
note(f"Known limit: downstream equals upstream (lesion predicted: {d['lesion_predicted']}, {u['lesion_predicted']}); "
     "the Poiseuille field cannot tell them apart, and lesions are observed upstream")

# S1 alone cannot place the lesion: record what each switch does alone
note("S0 alone: activation upstream in every group, including those without a lesion (LDLr-/- chow, ApoE3-Leiden)")
note("S1 alone: lipid accumulation inside the collar at high cholesterol, where no plaque forms")

# S2c: endothelial crystals. Predictions, not tests.
Pc = ldl.S1Params(s2c=True)
r, _, _ = ldl.run("apoe_western", "sham", 42, Pc)
check(r["upstream"]["crystals"] == 0.0, "S2c on, sham, ApoE-/- Western diet: no crystals")
r1, _, _ = ldl.run("apoe_western", "collar_one_day", 56, Pc)
check(r1["upstream"]["crystals"] == 0.0, "S2c on, collar for one day: no crystals")
r_off, _, _ = ldl.run("apoe_western", "constrictive_collar", 56, P, removed_after_days=21)
r_on, _, _ = ldl.run("apoe_western", "constrictive_collar", 56, Pc, removed_after_days=21)
check(not r_off["upstream"]["accumulating"] and r_off["upstream"]["adhesion"] < 0.01,
      "S2c off, collar removed at 3 weeks: lipid clears and the endothelium returns to rest by week 8")
check(r_on["upstream"]["accumulating"] and r_on["upstream"]["adhesion"] > 0.4,
      f"S2c on, collar removed at 3 weeks: lipid keeps accumulating and adhesion persists "
      f"({r_on['upstream']['adhesion']:.2f}) without low shear")
note("Prediction to test against data: whether a collar-induced plaque persists after the collar is removed "
     "separates S2c on from S2c off")

print()
if fails:
    print(f"{len(fails)} check(s) failed")
    sys.exit(1)
print("all LDL checks passed")
