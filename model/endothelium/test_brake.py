"""Milestone 0.3, second part: what stops the feedback. Code checks (fail the
build) and the test plan of docs/test-plan-0.3-brake.md (reported, not
enforced).

    python model/endothelium/test_brake.py            # checks and tests, recorded fits
    python model/endothelium/test_brake.py --fit      # refit every run, rewrite brake_fits.json
"""
import argparse
import itertools
import json
import sys
from dataclasses import replace
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import foam  # noqa: E402
import growth as g  # noqa: E402

ROOT = HERE.parents[1]
FITS = HERE / "brake_fits.json"
S = g.Switches
LOW, HIGH = 0.045, 0.09                    # F1 per day: Potteaux 2011; Robbins 2013
UPTAKES = (0.0, 0.1)
SOURCES = {"M7": dict(m7=True), "M8": dict(m8=True), "M7+M8": dict(m7=True, m8=True)}
BRAKES = {"no brake": {}, "F1 low": dict(f1_per_day=LOW), "F1 high": dict(f1_per_day=HIGH), "F1s": dict(f1s_per_day=HIGH),
          "M10": dict(m10=True), "M10+F1 low": dict(m10=True, f1_per_day=LOW), "M10+F1 high": dict(m10=True, f1_per_day=HIGH)}
RUNS = {f"{s} | {b}": S(occlusion=True, **a, **c) for (s, a), (b, c) in itertools.product(SOURCES.items(), BRAKES.items())}
RUNS.update({f"M6+{n}": replace(sw, m6=True) for n, sw in list(RUNS.items())})
SCORED = ("cal", "T5", "T6", "T7", "T9", "T10", "T11", "T12", "T13")
fails = []


def check(cond, msg):
    print(("ok:   " if cond else "FAIL: ") + msg)
    if not cond:
        fails.append(msg)


def ratio_ok(m, o):
    return bool(1 / 1.5 <= m / o <= 1.5)


def code_checks():
    print("Code checks")
    P = np.vstack([g.params(k_entry=1e-3, c7=2.0, g8_per_day=0.12, uptake=u, k_depth=8.0) for u in UPTAKES])
    kw = dict(only_ring=True)
    a = g.run(P, S(m7=True, m8=True), "vdt", 42, (42,), **kw)[42]
    b = g.run(np.hstack([P[:, :6], [[1e12]] * 2]), S(m7=True, m8=True, m10=True), "vdt", 42, (42,), **kw)[42]
    check(np.allclose(a["area"], b["area"], rtol=1e-4), "M10 with no depth limit changes nothing (to rounding)")
    c = g.run(P, S(m7=True, m8=True, m10=True, f1_per_day=0.09, occlusion=True), "vdt", 42, (42,), **kw)[42]
    check(np.allclose(c["count"], c["entered"] + c["divided"] - c["died"], rtol=1e-9), "cells present = entered + born - died")
    # paper argument: loss d with division g is division g - d (no uptake, so no lipid returned)
    q = g.params(k_entry=1e-3, g8_per_day=0.137)
    x = g.run(q, S(m8=True), "vdt", 42, (21, 42), **kw)
    y = g.run(g.params(k_entry=1e-3 * np.exp(0.09 / 24), g8_per_day=0.137 + 0.09),   # entry shifted by one step of loss
              S(m8=True, f1_per_day=0.09), "vdt", 42, (21, 42), **kw)
    check(all(abs(x[d]["X"][0, 0] / y[d]["X"][0, 0] - 1) < 1e-9 for d in x),
          "constant loss with faster division gives exactly the same macrophages (paper argument)")
    # lipid: what dead cells held goes back to the pool, nothing is lost
    p = foam.FoamParams()
    st = dict(only_ring=True, stop_entry_from_d=0)
    z = g.run(g.params(k_entry=0.01, uptake=0.1), S(f1_per_day=0.09), "vdt", 5, (5,), **st)[5]
    check(z["count"][0, 0] == 0.0, "no monocytes, no macrophages when entry is stopped from the start")
    h = g.run(g.params(k_entry=0.01, uptake=0.0), S(f1_per_day=LOW), "vdt", 56, (30, 56), only_ring=True, stop_entry_from_d=28)
    left = h[56]["X"][0, 0] / h[30]["count"][0, 0]
    check(abs(left / np.exp(-LOW * 26) - 1) < 0.06, f"with entry stopped, macrophages fall at the loss rate ({1 - left:.0%} in 26 days)")
    full = g.run(g.params(k_entry=0.02, g8_per_day=0.3), S(m8=True, occlusion=True, f1_per_day=LOW), "vdt", 63, tuple(range(1, 64)), **kw)
    shut = [d for d in full if full[d]["closed"][0, 0]]
    check(shut and shut == list(range(shut[0], 64)) and full[shut[0]]["entered"][0, 0] == full[63]["entered"][0, 0] and
          full[shut[0]]["divided"][0, 0] == full[63]["divided"][0, 0] and max(full[d]["stenosis"][0, 0] for d in full) <= 1.0,
          f"once closed (day {shut[0] if shut else '-'}), closed: nothing enters or divides afterwards, although cells go on dying")
    bad = [n for n, sw in RUNS.items() for r in [g.run(P, sw, "vdt", 63, (63,), stride=5 if sw.m6 else 1, only_ring=not sw.m6)[63]]
           if not all(np.isfinite(r[k]).all() and (r[k] >= 0).all() for k in ("L", "M", "X", "Q", "area"))]
    check(not bad, f"every run stays finite and non-negative over 9 weeks {bad or ''}")


def evaluate(P, sw):
    """Rows (test, item, model, observed, passed)."""
    whole = sw.m6
    kw = dict(only_ring=not whole, stride=1)
    k = g.vessel()["ring"] if whole else 0
    rows = []

    def add(i, item, m, o, ok):
        rows.append((i, item, m, o, None if ok is None else bool(ok)))

    a = g.run(P, sw, "vdt", 63, (7, 14, 21, 28, 42, 56, 63), **kw)
    b = g.run(P, sw, "ding", 56, (14, 28, 56), **kw)
    A = {d: a[d]["area"][0, k] for d in a}
    for d in g.CAL_DAYS:
        mu, sd = foam.VDT_APOE[d]
        add("cal", f"ApoE Western intima, week {d // 7} (um2)", A[d], f"{mu:.0f} ± {sd:.0f}", abs(A[d] - mu) <= sd)
    ra = b[28]["mac"][0, k] / b[28]["lipid"][0, k]
    add("cal", "Macrophage to lipid stain, day 28", ra, f"{foam.DING_RATIO[28]:.2f}", ratio_ok(ra, foam.DING_RATIO[28]))
    mac = {d: b[d]["mac"][0, k] * b[d]["to_area"] for d in b}
    lip = {d: b[d]["lipid"][0, k] * b[d]["to_area"] for d in b}
    for d in (14, 28):
        add("cal", f"Macrophage-stained area, day {d} (um2)", mac[d], f"{g.DING_MAC_AREA[d]:.0f}", ratio_ok(mac[d], g.DING_MAC_AREA[d]))

    def between(key, d0, d1):
        return a[d1][key][0, k] - (a[d0][key][0, k] if d0 else 0.0)

    def share(d0, d1):
        e, v = between("entered", d0, d1), between("divided", d0, d1)
        return e / max(e + v, 1e-30)

    late, early = share(28, 56), share(0, 28)
    add("T5", "New macrophages from blood, days 28-56", late, "0.13; below 0.50", late < 0.5)
    h = g.run(P, sw, "vdt", 56, (28, 56), halve_supply_from_d=28, **kw)
    ka = (h[56]["area"][0, k] - A[28]) / (A[56] - A[28])
    gain = a[56]["count"][0, k] - a[28]["count"][0, k]
    kn = (h[56]["count"][0, k] - a[28]["count"][0, k]) / gain if gain > 0 else np.nan
    add("T6", "Growth kept with half the monocytes, area", ka, "0.75; at least 0.75", ka >= 0.75)
    add("T6", "Growth kept with half the monocytes, macrophages", kn, "0.73; at least 0.62", kn >= 0.62)
    add("T7", "New macrophages from blood, days 0-28", early, "0.70; above 0.50", early > 0.5)
    n = a[56]["count"][0, k] / a[28]["count"][0, k]
    add("T9", "Macrophage number, day 56 over day 28", n, "2.1", ratio_ok(n, 2.1))
    v14, v56 = (a[d]["divisions_per_cell_day"][0, k] for d in (14, 56))
    add("T10", "Divisions per macrophage per day, days 14 and 56", f"{v14:.3f}, {v56:.3f}", "falling", v56 < v14 * 0.999)
    e = a[56]["drive"][0, k] / a[14]["drive"][0, k]
    add("T11", "Entry per monocyte in blood, day 56 over day 14", e, "at least 1.1", e >= 1.1)
    turn = between("divided", 28, 56) / between("cell_days", 28, 56)
    add("T12", "Divisions per macrophage per day, days 28-56", turn, "0.04-0.09; at most 0.10", turn <= 0.10)
    add("T13", "Macrophage-stained area, day 56 (um2)", mac[56], f"{g.DING_MAC_AREA[56]:.0f}", ratio_ok(mac[56], g.DING_MAC_AREA[56]))
    x = g.run(P, sw, "vdt", 56, (28, 56), stop_entry_from_d=28, **kw)
    add("info", "Macrophages lost in 4 weeks without entry", 1 - x[56]["count"][0, k] / x[28]["count"][0, k], "0.72 (net, Potteaux)", None)
    add("info", "Ding intima, days 14, 28, 56 (um2)", ", ".join(f"{b[d]['area'][0, k]:.0f}" for d in b), "21000, 75000, 171000", None)
    for d in (14, 28, 56):
        add("info", f"Lipid-stained area, day {d} (um2)", lip[d], f"{g.DING_LIPID_AREA[d]:.0f}", None)
    add("info", "Growth, week 6 over week 3", A[42] / A[21], "4.3", None)
    st = [a[d]["stenosis"][0, k] for d in (21, 42, 63)]
    add("info", "Stenosis, weeks 3, 6, 9 (T1: 0.36, 0.85)", ", ".join(f"{s:.2f}" for s in st), "", None)
    if whole:
        add("info", "Shear over baseline, days 42 and 63 (T3: falling)", ", ".join(f"{a[d]['shear_rel'][0, k]:.2f}" for d in (42, 63)), "", None)
    return rows


def refit():
    out = {}
    for name, sw in RUNS.items():
        names = g.free_names(sw)
        starts = None
        stride = 1
        if sw.m6:                                  # start from the same run without M6, and around it
            base = [out[name[3:]]["fits"][str(u)]["params"] for u in UPTAKES]
            rng = np.random.default_rng(20261226)
            starts = []
            for row in base:
                d = {n: row[g.NAMES.index(n)] for n in names}
                starts += [d] + [{n: float(np.clip(v * np.exp(rng.normal(0, 0.5)), g.BOUNDS[n][0] * 1.01, g.BOUNDS[n][1] / 1.01))
                                  for n, v in d.items()} for _ in range(5)]
            stride = 5
        res = g.fit(sw, [dict(uptake=u) for u in UPTAKES], stride, residuals=g.residuals_brake, starts=starts, iterations=60)
        out[name] = {"fits": {str(u): dict(params=[float(f"{x:.6g}") for x in P], objective=round(o, 4)) for u, (P, o) in zip(UPTAKES, res)}}
        print(f"{name:26s}", {u: (round(o, 3), {n: float(f"{P[g.NAMES.index(n)]:.3g}") for n in names}) for u, (P, o) in zip(UPTAKES, res)}, flush=True)
    FITS.write_text(json.dumps(dict(columns=list(g.NAMES), runs=out), indent=1))


G8_GRID = (0.0001, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.14, 0.17, 0.20, 0.24)
K_GRID = (1.0, 2.0, 4.0, 6.0, 9.0, 13.0, 20.0, 30.0, 50.0, 100.0, 1000.0)
MAP_LOSS = {"no loss": {}, "F1 low": dict(f1_per_day=LOW), "F1 high": dict(f1_per_day=HIGH), "F1s": dict(f1s_per_day=HIGH)}


def make_map():
    """M7+M8 with M10, without M6: division rate and depth limit fixed on a
    grid, everything else refitted, every test read at every point."""
    out = {}
    pts = [(gg, kk) for gg in G8_GRID for kk in K_GRID]
    for loss, c in MAP_LOSS.items():
        sw = S(occlusion=True, m7=True, m8=True, m10=True, **c)
        for u in UPTAKES:
            res = g.fit(sw, [dict(uptake=u, g8_per_day=a, k_depth=b) for a, b in pts], 1, residuals=g.residuals_brake, iterations=30)
            rows = []
            for (a, b), (P, o) in zip(pts, res):
                ev = evaluate(P, sw)
                vd = {}
                for i, _, _, _, p in ev:
                    if p is not None:
                        vd[i] = vd.get(i, True) and p
                val = {it: m for _, it, m, _, _ in ev}
                rows.append(dict(g8=a, K=b, objective=round(o, 4), params=[float(f"{x:.6g}") for x in P],
                                 passed=[k for k in SCORED if vd[k]],
                                 T5=round(float(val["New macrophages from blood, days 28-56"]), 3),
                                 T7=round(float(val["New macrophages from blood, days 0-28"]), 3),
                                 T9=round(float(val["Macrophage number, day 56 over day 28"]), 2),
                                 T13=round(float(val["Macrophage-stained area, day 56 (um2)"]))))
            out[f"{loss}, uptake {u}"] = rows
            best = max(len(r["passed"]) for r in rows)
            print(f"map {loss}, uptake {u}: best {best}/{len(SCORED)}; lowest objective {min(r['objective'] for r in rows)}", flush=True)
    (HERE / "brake_map.json").write_text(json.dumps(dict(columns=list(g.NAMES), scored=SCORED, map=out)))


def read_map():
    """Summary of the recorded map, with a few points recomputed."""
    rec = json.loads((HERE / "brake_map.json").read_text())["map"]
    print("\nMap over division rate and depth limit (M7+M8 with M10, no M6), points that pass")
    print(f"{'loss, uptake':24s}{'points':>7s}{'cal':>5s}{'cal+T9':>8s}{'cal+T13':>8s}{'cal+T5+T7':>10s}{'all':>5s}   lowest T9 with cal; largest fall of the blood share with cal")
    for name, rows in rec.items():
        ok = [x for x in rows if "cal" in x["passed"]]
        n = lambda *k: sum(all(i in x["passed"] for i in k) for x in ok)  # noqa: E731
        fall = max(ok, key=lambda x: x["T7"] - x["T5"])
        print(f"{name:24s}{len(rows):7d}{len(ok):5d}{n('T9'):8d}{n('T13'):8d}{n('T5', 'T7'):10d}{n(*SCORED):5d}   "
              f"{min(x['T9'] for x in ok):.2f}; {fall['T7']:.2f} to {fall['T5']:.2f}")
        loss, u = name.rsplit(", uptake ", 1)
        sw = S(occlusion=True, m7=True, m8=True, m10=True, **MAP_LOSS[loss])
        some = rows[::37]
        obj = (g.residuals_brake(np.array([x["params"] for x in some]), sw) ** 2).sum(axis=1)
        g.recorded(f"recorded map '{name}'", float(np.abs(obj - [x["objective"] for x in some]).max()), 0.0)


def fmt(x):
    return x if isinstance(x, str) else f"{x:.3g}" if not abs(x) >= 1000 else f"{x:.0f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fit", action="store_true")
    ap.add_argument("--map", action="store_true", help="recompute brake_map.json")
    ap.add_argument("--out", default=str(ROOT / "analysis/output/brake_tests.json"))
    a = ap.parse_args()
    code_checks()
    if a.fit:
        refit()
    if a.map:
        make_map()
        return
    fits, report, summary = json.loads(FITS.read_text())["runs"], {}, []
    for name, sw in RUNS.items():
        for u in UPTAKES:
            rec = fits[name]["fits"][str(u)]
            P = np.array(rec["params"])
            obj = float((g.residuals_brake(P[None, :], sw) ** 2).sum())
            g.recorded(f"recorded fit of '{name}', uptake {u}", obj, rec["objective"])
            rows = evaluate(P, sw)
            free = {n: float(P[g.NAMES.index(n)]) for n in g.free_names(sw)}
            print(f"\n{name}, uptake {u}: objective {obj:.3f}; " + ", ".join(f"{k} {x:.3g}" for k, x in free.items()))
            for i, item, m, o, p in rows:
                print(f"  {dict([(True, 'PASS'), (False, 'FAIL'), (None, '----')])[p]}  {i:5s}{item}: model {fmt(m)}, observed {o}")
            report[f"{name}, uptake {u}"] = dict(objective=round(obj, 4), parameters=free, rows=[
                dict(test=i, item=it, model=m if isinstance(m, str) else float(f"{m:.4g}"), observed=o, passed=p) for i, it, m, o, p in rows])
            vd = {}
            for i, _, _, _, p in rows:
                if p is not None:
                    vd[i] = vd.get(i, True) and p
            summary.append((name, u, obj, vd))
    print("\nSummary (+ pass, - fail)\n" + f"{'run':26s}{'uptake':>7s}{'obj':>8s}  " + " ".join(f"{k:>4s}" for k in SCORED))
    for name, u, obj, vd in summary:
        n = sum(vd[k] for k in SCORED)
        print(f"{name:26s}{u:7.1f}{obj:8.3f}  " + " ".join(f"{'+' if vd[k] else '-':>4s}" for k in SCORED) + f"   {n}/{len(SCORED)}" +
              ("   EXPLAINS" if n == len(SCORED) else ""))
    read_map()
    m, lip = g.DING_MAC_AREA, g.DING_LIPID_AREA
    print("\nShare of the intima stained for macrophages or lipid in Ding 2010 (overlap unknown), against 1.0 in the model")
    for d in (14, 28, 56):
        tot = foam.DING_AREA[d][0]
        print(f"  day {d}: between {max(m[d], lip[d]) / tot:.2f} and {(m[d] + lip[d]) / tot:.2f}")
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=1))
    print(f"\nwritten: {out}")
    g.print_recorded()
    if fails:
        print(f"{len(fails)} code check(s) failed")
        sys.exit(1)
    print("all brake code checks passed (scientific results above are reported, not enforced)")


if __name__ == "__main__":
    main()
