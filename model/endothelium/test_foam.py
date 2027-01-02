"""B2 to B4: code checks (fail the build) and the test plan of
docs/test-plan-b2-b4.md (reported, passed or failed; scientific failures do not
fail the build, they are results).

    python model/endothelium/test_foam.py [--out analysis/output/foam_tests.json]
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "model" / "volume"))
import deformation  # noqa: E402
import foam  # noqa: E402
import ldl  # noqa: E402

ROOT = HERE.parents[1]
fails = []


def check(cond, msg):
    print(("ok:   " if cond else "FAIL: ") + msg)
    if not cond:
        fails.append(msg)


def code_checks():
    print("Code checks")
    _, _, st = ldl.run("apoe_western", "constrictive_collar", 10)
    _, s2 = foam.run(foam.C_REF, "constrictive_collar", 10, foam_on=False)
    check(np.abs(st["L"] - s2["L"]).max() == 0.0, "with B2-B4 off, LDL content equals M1 exactly")
    a, _ = foam.run(foam.C_REF, "constrictive_collar", 21, record_days=(21,))
    b, _ = foam.run(foam.C_REF, "constrictive_collar", 21, record_days=(21,), window_um=foam.WINDOW)
    check(abs(a[21]["intima_um2"] - b[21]["intima_um2"]) < 1e-6 * a[21]["intima_um2"],
          "running only the rings near the reading site gives the same intima")
    for name, f in foam.SETS.items():
        obj = sum(r * r for r in foam.calibration_residuals(f))
        ref = {"best fit, no uptake": 0.891, "uptake 0.1 per h, refitted": 0.966}[name]
        print(f"note: calibration objective of '{name}' is {obj:.3f}; {ref} when it was fitted, with the lag of M0 (ecc1d88)")
    _, s3 = foam.run(foam.C_REF, "constrictive_collar", 42, foam.SETS["uptake 0.1 per h, refitted"],
                     window_um=foam.WINDOW)
    f = foam.SETS["uptake 0.1 per h, refitted"]
    lipid_total = (s3["Q"] / f.v_lipid_um3).sum() + (s3["L"] * s3["foot"] / foam.A_REF_UM2).sum()
    check(np.isfinite(lipid_total) and (s3["Q"] >= 0).all() and (s3["L"] >= 0).all(),
          "contents stay finite and non-negative")


def within(model, mean, spread):
    return abs(model - mean) <= spread


def ratio_ok(model, obs):
    return 1 / 1.5 <= model / obs <= 1.5


def plan(f):
    """Every row of the test plan for one parameter set."""
    rows = []
    W = foam.WINDOW
    a, _ = foam.run(foam.C_REF, "constrictive_collar", 42, f, record_days=(7, 21, 42), window_um=W)
    for d in (7, 21, 42):
        m, (mu, sd) = a[d]["intima_um2"], foam.VDT_APOE[d]
        rows.append(("calibration", f"ApoE Western intima, week {d // 7}", m, f"{mu:.0f} ± {sd:.0f}", within(m, mu, sd)))
    b, _ = foam.run(foam.DING_CHOLESTEROL, "constrictive_collar", 56, f, record_days=(14, 28, 56), window_um=W)
    rows.append(("calibration", "Macrophage to lipid stain, day 28", b[28]["mac_to_lipid"],
                 f"{foam.DING_RATIO[28]:.2f}", ratio_ok(b[28]["mac_to_lipid"], foam.DING_RATIO[28])))
    for d in (14, 56):
        rows.append(("test", f"Macrophage to lipid stain, day {d}", b[d]["mac_to_lipid"],
                     f"{foam.DING_RATIO[d]:.2f}", ratio_ok(b[d]["mac_to_lipid"], foam.DING_RATIO[d])))
    for d in (14, 28, 56):
        m, (mu, se) = b[d]["intima_um2"], foam.DING_AREA[d]
        rows.append(("test", f"Ding intima, day {d}", m, f"{mu:.0f} ± {se:.0f} (SE)", within(m, mu, se)))
    c, _ = foam.run(ldl.GROUPS["apoe_chow"]["cholesterol"], "constrictive_collar", 42, f, record_days=(42,), window_um=W)
    mu, sd = foam.VDT_APOE_CHOW_42
    rows.append(("test", "ApoE chow intima, week 6", c[42]["intima_um2"], f"{mu:.0f} ± {sd:.0f}",
                 within(c[42]["intima_um2"], mu, sd)))
    g = deformation.PROTOCOLS["immersion_paraffin"].tissue_area_factor
    dn, _ = foam.run(foam.C_REF, "constrictive_collar", 63, f, record_days=(35, 63), window_um=W)
    r = dn[63]["intima_um2"] / dn[35]["intima_um2"]
    obs = foam.DONNERS[63] / foam.DONNERS[35]
    rows.append(("test", "Donners growth, week 9 over week 5", r, f"{obs:.2f}", ratio_ok(r, obs)))
    rows.append(("reported", "Donners intima on the slide, weeks 5 and 9",
                 f"{dn[35]['intima_um2'] * g:.0f}, {dn[63]['intima_um2'] * g:.0f}",
                 f"{foam.DONNERS[35]:.0f}, {foam.DONNERS[63]:.0f}", None))
    near, _ = foam.run(foam.C_REF, "constrictive_collar", 42, f, record_days=(42,), window_um=W)
    far, _ = foam.run(foam.C_REF, "constrictive_collar", 42, f, record_days=(42,),
                      window_um=(1380.0, 1620.0), read_z_um=1500.0)
    diff = far[42]["mac_to_lipid"] - near[42]["mac_to_lipid"]
    rows.append(("test", "Xing pattern: more macrophages further upstream (difference of ratios)", diff,
                 "> 0", diff > 1e-3))
    ld, _ = foam.run(ldl.GROUPS["ldlr_western"]["cholesterol"], "constrictive_collar", 42, f,
                     record_days=(7, 21, 42), window_um=W)
    rows.append(("known failure", "LDLr Western intima, weeks 1, 3, 6",
                 ", ".join(f"{ld[d]['intima_um2']:.0f}" for d in (7, 21, 42)),
                 ", ".join(f"{foam.VDT_LDLR[d]:.0f}" for d in (7, 21, 42)), None))
    sh, _ = foam.run(foam.C_REF, "sham", 42, f, record_days=(42,), window_um=W)
    mu, sd = foam.VDT_SHAM_42
    rows.append(("outside the plan", "ApoE Western sham intima, week 6", sh[42]["intima_um2"], f"{mu:.0f} ± {sd:.0f}",
                 within(sh[42]["intima_um2"], mu, sd)))
    return rows


def fmt(v):
    return f"{v:.3g}" if isinstance(v, float) else str(v)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default=str(ROOT / "analysis/output/foam_tests.json"))
    a = ap.parse_args()
    code_checks()
    report = {}
    for name, f in foam.SETS.items():
        print(f"\nTest plan, parameter set '{name}'")
        rows = plan(f)
        report[name] = [dict(kind=k, item=i, model=m if not isinstance(m, float) else round(m, 4),
                             observed=o, passed=p) for k, i, m, o, p in rows]
        for k, i, m, o, p in rows:
            verdict = {True: "PASS", False: "FAIL", None: "----"}[p]
            print(f"  {verdict}  {k:16s} {i}: model {fmt(m)}, observed {o}")
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=1))
    print(f"\nwritten: {out}")
    if fails:
        print(f"{len(fails)} code check(s) failed")
        sys.exit(1)
    print("all foam code checks passed (scientific results above are reported, not enforced)")


if __name__ == "__main__":
    main()
