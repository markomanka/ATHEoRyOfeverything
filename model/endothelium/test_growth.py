"""Milestone 0.3: code checks (fail the build) and the test plan of
docs/test-plan-0.3.md (reported, passed or failed; scientific failures are
results and do not fail the build).

    python model/endothelium/test_growth.py            # checks and tests, recorded fits
    python model/endothelium/test_growth.py --fit      # refit every run (needs minutes), rewrite growth_fits.json
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import foam  # noqa: E402
import growth as g  # noqa: E402

ROOT = HERE.parents[1]
FITS = HERE / "growth_fits.json"
S = g.Switches
RUNS = {
    "none": S(),
    "M6": S(m6=True),
    "M6b": S(m6b=True),
    "M7": S(m7=True),
    "M6+M7": S(m6=True, m7=True),
    "M8": S(m8=True),
    "M6+M8": S(m6=True, m8=True),
    "M6b+M8": S(m6b=True, m8=True),
    "M9 (33 d)": S(m9=True, doubling_d=33.0),
    "M9 (38 d)": S(m9=True, doubling_d=38.0),
    "M6+M9 (33 d)": S(m6=True, m9=True, doubling_d=33.0),
    "M6+M9 (38 d)": S(m6=True, m9=True, doubling_d=38.0),
    "M2c": S(m2c=True),
    "M6+M2c": S(m6=True, m2c=True),
    "all": S(m6=True, m7=True, m8=True, m9=True, m2c=True, doubling_d=35.5),
}
UPTAKES = (0.0, 0.1)                                    # both ends, as in B2 to B4
UPTAKE_PROFILE = (0.0, 0.001, 0.003, 0.01, 0.03, 0.1, 0.3, 1.0)
PARAM_PROFILE = {"M7": ("c7", np.geomspace(1e-3, 1.0, 10)), "M8": ("g8_per_day", np.geomspace(0.01, 0.3, 10)),
                 "M2c": ("l_crystal", np.geomspace(3.0, 100.0, 10))}
DONNERS_LUMEN = {35: (24.6e3, 5.8e3), 63: (7.5e3, 2.2e3)}   # register, section of maximal stenosis, slide
VDT_STENOSIS = {21: (0.36, 0.26), 42: (0.85, 0.05)}          # register, von der Thuesen 2001
T9_RATIO = 2.1                                               # Althagafi 2026, Fig. 6R (read from plot)
fails = []


def check(cond, msg):
    print(("ok:   " if cond else "FAIL: ") + msg)
    if not cond:
        fails.append(msg)


def ratio_ok(m, o):
    return bool(1 / 1.5 <= m / o <= 1.5)


# ---------------------------------------------------------------- code checks
def code_checks():
    print("Code checks")
    P = np.vstack([g.params(k_entry=f.k_entry_per_h, uptake=f.uptake_per_h, v_lipid=f.v_lipid_um3)
                   for f in foam.SETS.values()])
    old = np.array([foam.calibration_residuals(f) for f in foam.SETS.values()])
    new = g.residuals(P, S(), flat_wall=True)
    check(np.abs(old - new).max() < 1e-3, "all switches off, old read-out: same calibration residuals as foam.py")
    one = g.run(P, S(), "vdt", 42, (42,), only_ring=True)[42]["area"][:, 0]
    v = g.vessel()
    allr = g.run(P, S(), "vdt", 42, (42,))[42]
    check(np.allclose(one, allr["area"][:, v["ring"]], rtol=1e-12), "one ring alone equals that ring in the whole vessel")
    f = foam.FoamParams()
    vol = allr["M"] * f.v_mono_um3 + allr["X"] * f.v_mac_um3 + allr["Q"] + P[:, [2]] * allr["L"]
    check(np.allclose(allr["volume"], vol, rtol=1e-9), "section area times ring length equals the volume held")

    r0 = v["collared"]
    base, coll = g.circuit(r0, v["R0"])
    check(abs(g.flow_factor(r0, r0, v["dz"], coll) - 0.38) < 1e-12 and
          abs(g.flow_factor(r0, r0, v["dz"], base) - 1.0) < 1e-12, "circuit without plaque: flow 1 before and 0.38 with the collar")
    print("      paper estimate of P-03-1 (flow lost, shear rise at the plaque; 1 and 2 mm long):")
    good = True
    for st, lo, hi, rise in ((0.36, 0.0, 0.012, 2), (0.62, 0.015, 0.045, 4), (0.85, 0.11, 0.22, 14)):
        got = []
        for length in (1000.0, 2000.0):
            r = r0.copy()
            m = (v["z"] < v["collar_start"] - 100) & (v["z"] > v["collar_start"] - 100 - length)
            r[m] *= np.sqrt(1 - st)
            got.append((1 - g.flow_factor(r, r0, v["dz"], coll) / 0.38, m))
        losses = [x[0] for x in got]
        rises = [(1 - x) * (1 - st) ** -1.5 for x in losses]
        good &= lo <= losses[0] and losses[1] <= hi and abs(rises[0] / rise - 1) < 0.15
        print(f"      stenosis {st:.0%}: flow lost {losses[0]:.1%} and {losses[1]:.1%}, shear x{rises[0]:.1f} and x{rises[1]:.1f}")
    check(good, "the circuit gives the numbers written in the plan")

    a = g.run(g.params(k_entry=1e-12), S(m6=True), "vdt", 5, (5,))[5]
    b = g.run(g.params(k_entry=1e-12), S(), "vdt", 5, (5,))[5]
    check(abs(a["shear_rel"][0, v["ring"]] / b["shear_rel"][0, v["ring"]] - 1) < 0.05, "M6 starts from the shear without plaque")
    Pm = np.vstack([g.params(g8_per_day=0.08), g.params(g8_per_day=0.08, uptake=0.1), g.params(g8_per_day=0.0)])
    m8 = g.run(Pm, S(m8=True), "vdt", 42, (42,), only_ring=True)[42]
    check(np.allclose(m8["count"], m8["entered"] + m8["divided"], rtol=1e-12), "cells present equal cells entered plus cells born")
    check(m8["divided"][2, 0] == 0.0 and
          np.isclose(m8["area"][2, 0], g.run(Pm[2], S(), "vdt", 42, (42,), only_ring=True)[42]["area"][0, 0], rtol=1e-12),
          "M8 at rate zero changes nothing")
    m7 = g.run(g.params(c7=0.0), S(m7=True), "vdt", 42, (42,), only_ring=True)[42]["area"]
    check(np.allclose(m7, one[0], rtol=1e-12), "M7 at strength zero changes nothing")
    h = g.run(P, S(), "vdt", 56, (28, 56), only_ring=True, halve_supply_from_d=28)
    c = g.run(P, S(), "vdt", 56, (28, 56), only_ring=True)
    check(np.allclose((h[56]["entered"] - h[28]["entered"]) / (c[56]["entered"] - c[28]["entered"]), 0.5, rtol=1e-9),
          "halving the supply halves entry")
    for name, sw in RUNS.items():
        r = g.run(np.vstack([g.params(c7=0.05, g8_per_day=0.05, uptake=u) for u in UPTAKES]), sw, "vdt", 63, (63,))[63]
        if not all(np.isfinite(r[k]).all() and (r[k] >= 0).all() for k in ("L", "M", "X", "Q", "area", "shear_rel")):
            check(False, f"finite and non-negative over 9 weeks: {name}")
    check(True, "every run stays finite and non-negative over 9 weeks (failures listed above, if any)")


# ---------------------------------------------------------------- test plan
def evaluate(P, sw):
    """Every test of the plan for one parameter row. Rows: (id, item, model, observed, passed)."""
    import deformation
    v = g.vessel()
    k, up = v["ring"], v["z"] < v["collar_start"]
    para = deformation.PROTOCOLS["immersion_paraffin"]
    rows = []

    def add(i, item, m, o, p):
        rows.append((i, item, m, o, None if p is None else bool(p)))

    a = g.run(P, sw, "vdt", 63, tuple(range(1, 64)))
    A = {d: a[d]["area"][0, k] for d in a}
    for d in g.CAL_DAYS:
        mu, sd = foam.VDT_APOE[d]
        add("cal", f"ApoE Western intima, week {d // 7} (um2)", A[d], f"{mu:.0f} ± {sd:.0f}", abs(A[d] - mu) <= sd)
    b = g.run(P, sw, "ding", 56, (14, 28, 56))
    ratio = {d: b[d]["mac"][0, k] / b[d]["lipid"][0, k] for d in b}
    add("cal", "Macrophage to lipid stain, day 28", ratio[28], f"{foam.DING_RATIO[28]:.2f}", ratio_ok(ratio[28], foam.DING_RATIO[28]))

    for d, (mu, sd) in VDT_STENOSIS.items():
        m = a[d]["stenosis"][0, k]
        add("T1", f"Stenosis, week {d // 7}", m, f"{mu:.2f} ± {sd:.2f}", abs(m - mu) <= sd)
    dn = g.run(P, sw, "donners", 63, (35, 63))
    for d, (mu, sd) in DONNERS_LUMEN.items():
        j = int(np.argmax(np.where(up, dn[d]["stenosis"][0], -1)))
        m = dn[d]["lumen"][0, j] * para.lumen_area_factor
        add("T2", f"Lumen at maximal stenosis, week {d // 7} (um2, slide)", m, f"{mu:.0f} ± {sd:.0f}", abs(m - mu) <= sd)
    tau0 = 4 * g.shear.VISCOSITY_PA_S * g.shear.FLOW_BASELINE_MM3_S * 1e-9 / (np.pi * (v["R0"] * 1e-6) ** 3)
    j = int(np.argmax(np.where(up, a[63]["stenosis"][0], -1)))
    tau = [a[d]["shear_rel"][0, j] * tau0 for d in (35, 49, 63)]
    add("T3", "Shear at maximal stenosis, weeks 5, 7, 9 (Pa)", ", ".join(f"{t:.1f}" for t in tau), "falling (5.0, 3.4, 1.7)",
        tau[1] < tau[0] * 0.999 and tau[2] < tau[1] * 0.999)
    fl = [a[d]["flow_rel"][0] / 0.38 for d in (35, 49, 63)]
    add("info", "Flow over post-placement flow, weeks 5, 7, 9", ", ".join(f"{x:.2f}" for x in fl), "0.71, 0.59, 0.35", None)
    st = np.stack([a[d]["stenosis"][0] for d in range(1, 64)])
    onset = np.where((st >= 0.05).any(axis=0), (st >= 0.05).argmax(axis=0) + 1, 999)
    les = np.where(up & (onset < 999))[0]
    if les.size:
        share = a[63]["mac"][0] / (a[63]["mac"][0] + P[2] * a[63]["L"][0])
        old, young = les[np.argmin(onset[les])], les[np.argmax(onset[les])]
        gap = int(onset[young] - onset[old])
        diff = share[young] - share[old]
        add("T4", "Macrophage share, youngest minus oldest lesion (age gap in days)", f"{diff:+.3f} ({gap})", "+0.15", gap >= 7 and diff > 0.01)
    else:
        add("T4", "Macrophage share, youngest minus oldest lesion", "no lesion", "+0.15", False)

    def entry_share(d0, d1):
        e = a[d1]["entered"][0, k] - (a[d0]["entered"][0, k] if d0 else 0.0)
        dv = a[d1]["divided"][0, k] - (a[d0]["divided"][0, k] if d0 else 0.0)
        return e / max(e + dv, 1e-30)

    late, early = entry_share(28, 56), entry_share(0, 28)
    add("T5", "Share of new macrophages from blood, days 28-56", late, "0.13", late < 0.5)
    h = g.run(P, sw, "vdt", 56, (28, 56), halve_supply_from_d=28)
    keep = (h[56]["area"][0, k] - h[28]["area"][0, k]) / max(A[56] - A[28], 1e-30)
    keepn = (h[56]["count"][0, k] - h[28]["count"][0, k]) / max(a[56]["count"][0, k] - a[28]["count"][0, k], 1e-30)
    add("T6", "Growth kept with half the monocytes, days 28-56", keep, "at least 0.75", keep >= 0.75)
    add("info", "The same for macrophage number", keepn, "", None)
    add("T7", "Share of new macrophages from blood, days 0-28", early, "0.70", early > 0.5)
    n = a[56]["count"][0, k] / a[28]["count"][0, k]
    add("T9", "Macrophage number, day 56 over day 28", n, f"{T9_RATIO}", ratio_ok(n, T9_RATIO))
    rp = [a[d]["stenosis"][0, k] for d in range(1, 64)]
    cross = [next((d + 1 for d, x in enumerate(rp) if x >= thr), None) for thr in (0.15, 0.40)]
    add("T8", "Day at relative plaque area 0.15 and 0.40", f"{cross[0]}, {cross[1]}", "reported", None)

    add("carried", "Growth, week 6 over week 3 (von der Thuesen)", A[42] / A[21], f"{foam.VDT_APOE[42][0] / foam.VDT_APOE[21][0]:.1f}", None)
    for d in (14, 56):
        add("carried", f"Macrophage to lipid stain, day {d}", ratio[d], f"{foam.DING_RATIO[d]:.2f}", ratio_ok(ratio[d], foam.DING_RATIO[d]))
    for d, (mu, se) in foam.DING_AREA.items():
        m = b[d]["area"][0, k]
        add("carried", f"Ding intima, day {d} (um2)", m, f"{mu:.0f} ± {se:.0f} (SE)", abs(m - mu) <= se)
    m = dn[63]["area"][0, k] / dn[35]["area"][0, k]
    o = foam.DONNERS[63] / foam.DONNERS[35]
    add("carried", "Donners growth, week 9 over week 5", m, f"{o:.2f}", ratio_ok(m, o))
    c = g.run(P, sw, "vdt_chow", 42, (42,))[42]["area"][0, k]
    mu, sd = foam.VDT_APOE_CHOW_42
    add("carried", "ApoE chow intima, week 6 (um2)", c, f"{mu:.0f} ± {sd:.0f}", abs(c - mu) <= sd)
    ld = g.run(P, sw, "vdt_ldlr", 42, g.CAL_DAYS)
    add("known", "LDLr Western intima, weeks 1, 3, 6 (um2)", ", ".join(f"{ld[d]['area'][0, k]:.0f}" for d in g.CAL_DAYS),
        ", ".join(f"{foam.VDT_LDLR[d]:.0f}" for d in g.CAL_DAYS), None)
    sh = g.run(P, sw, "vdt", 42, (42,), collar=False)[42]["area"][0, k]
    mu, sd = foam.VDT_SHAM_42
    add("carried", "ApoE Western sham intima, week 6 (um2)", sh, f"{mu:.0f} ± {sd:.0f}", abs(sh - mu) <= sd)
    return rows


# ---------------------------------------------------------------- fits
def refit():
    out = {}
    for name, sw in RUNS.items():
        stride = 5 if (sw.m6 or sw.m6b) else 1
        prof = UPTAKE_PROFILE if name != "all" else UPTAKES
        res = g.fit(sw, [dict(uptake=u) for u in prof], stride)
        out[name] = {"fits": {str(u): dict(params=[float(f"{x:.6g}") for x in P], objective=round(o, 4))
                              for u, (P, o) in zip(prof, res)}}
        print(name, {u: round(o, 3) for u, (_, o) in zip(prof, res)}, flush=True)
        if name in PARAM_PROFILE:
            par, grid = PARAM_PROFILE[name]
            res = g.fit(sw, [{par: float(x), "uptake": 0.0} for x in grid], stride)
            out[name]["profile"] = dict(parameter=par, values=[float(f"{x:.4g}") for x in grid],
                                        objective=[round(o, 4) for _, o in res])
            print("  profile", par, [(float(f"{x:.3g}"), round(o, 3)) for x, (_, o) in zip(grid, res)], flush=True)
    FITS.write_text(json.dumps(dict(columns=list(g.NAMES), runs=out), indent=1))


def fmt(x):
    return x if isinstance(x, str) else f"{x:.3g}" if abs(x) < 1000 else f"{x:.0f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fit", action="store_true")
    ap.add_argument("--out", default=str(ROOT / "analysis/output/growth_tests.json"))
    a = ap.parse_args()
    code_checks()
    if a.fit:
        refit()
    fits, report, summary = json.loads(FITS.read_text())["runs"], {}, []
    for name, sw in RUNS.items():
        for u in UPTAKES:
            rec = fits[name]["fits"][str(u)]
            P = np.array(rec["params"])
            obj = float((g.residuals(P[None, :], sw) ** 2).sum())
            if abs(obj - rec["objective"]) > 0.01:
                check(False, f"recorded fit of '{name}', uptake {u}: objective {obj:.4f}, recorded {rec['objective']}")
            rows = evaluate(P, sw)
            free = {n: float(P[g.NAMES.index(n)]) for n in g.free_names(sw)}
            print(f"\n{name}, uptake {u}: objective {obj:.3f}; " + ", ".join(f"{k} {x:.3g}" for k, x in free.items()))
            for i, item, m, o, p in rows:
                print(f"  {dict([(True, 'PASS'), (False, 'FAIL'), (None, '----')])[p]}  {i:8s}{item}: model {fmt(m)}, observed {o}")
            report[f"{name}, uptake {u}"] = dict(objective=round(obj, 4), parameters=free, rows=[
                dict(test=i, item=it, model=m if isinstance(m, str) else float(f"{m:.4g}"), observed=o, passed=p) for i, it, m, o, p in rows])
            verdict = {}
            for i, _, _, _, p in rows:
                if p is not None:
                    verdict[i] = verdict.get(i, True) and p
            summary.append((name, u, obj, verdict, next(m for i, it, m, _, _ in rows if it.startswith("Growth, week 6"))))
    # uptake profile against T9
    print("\nUptake profile: objective / macrophage number ratio (T9, observed 2.1)")
    prof = {}
    for name, sw in RUNS.items():
        if name == "all":
            continue
        us = list(fits[name]["fits"])
        P = np.array([fits[name]["fits"][u]["params"] for u in us])
        whole = sw.m6 or sw.m6b
        r = g.run(P, sw, "vdt", 56, (28, 56), only_ring=not whole, stride=5 if whole else 1)
        k = g.vessel(5)["ring"] if whole else 0
        n = r[56]["count"][:, k] / r[28]["count"][:, k]
        prof[name] = {u: [fits[name]["fits"][u]["objective"], round(float(x), 3)] for u, x in zip(us, n)}
        print(f"  {name:14s}" + "  ".join(f"{u}: {o:.2f}/{x:.2f}" for u, (o, x) in prof[name].items()))
    keys = ["cal", "T1", "T2", "T3", "T4", "T5", "T6", "T7", "T9"]
    print("\nSummary (+ pass, - fail)\n" + f"{'run':16s}{'uptake':>7s}{'obj':>7s}{'wk6/3':>7s}  " + " ".join(f"{k:>3s}" for k in keys))
    for name, u, obj, vd, gr in summary:
        print(f"{name:16s}{u:7.1f}{obj:7.3f}{gr:7.2f}  " + " ".join(f"{'+' if vd[k] else '-':>3s}" for k in keys))
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(dict(tests=report, uptake_profile=prof), indent=1))
    print(f"\nwritten: {out}")
    if fails:
        print(f"{len(fails)} code check(s) failed")
        sys.exit(1)
    print("all growth code checks passed (scientific results above are reported, not enforced)")


if __name__ == "__main__":
    main()
