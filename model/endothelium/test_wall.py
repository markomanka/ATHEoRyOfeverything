"""Milestone 0.3, third part: smooth muscle and matrix. Code checks (fail the
build) and the test plan of docs/test-plan-0.3-wall.md (reported, not enforced).

    python model/endothelium/test_wall.py              # checks and tests, recorded fits
    python model/endothelium/test_wall.py --fit M7     # refit the runs of one macrophage source (long)
    python model/endothelium/test_wall.py --fit all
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
import test_brake as tb  # noqa: E402

ROOT = HERE.parents[1]
FITS = HERE / "wall_fits.json"
S = g.Switches
UPTAKE = 0.1                               # macrophages, per hour (fixed by the plan)
RATIOS = (1.0, 3.0)                        # smooth muscle uptake over macrophage uptake
GROWTH = (0.217, 0.14, 0.32)               # per day: median, smallest and largest clone, Chappell 2016
SMC_LGALS3 = 0.30                          # changed smooth muscle cells with a macrophage marker, Shankman 2015
BASE = dict(occlusion=True, f1_per_day=tb.LOW, m10=True, m12=True, m13=True)
SOURCES = {"M7": dict(m7=True), "M8": dict(m8=True), "M7+M8": dict(m7=True, m8=True, m10_split=True)}
RUNS = {f"{s} | M11{t}{' | M13r' if r else ''}": S(**BASE, **a, m11=t, m13r=r)
        for (s, a), t, r in itertools.product(SOURCES.items(), "abc", (False, True))}
CAL = ["vdT intima, week 1", "vdT intima, week 3", "vdT intima, week 6"] + \
      [f"Ding {w}, day {d}" for d in (14, 28) for w in ("intima", "macrophage stain", "lipid stain", "actin stain")]
SCORED = ("cal", "T5", "T6", "T7", "T9", "T10", "T11", "T12", "T13", "T14", "T15", "T16", "T17", "T18", "T19")
START = dict(k_entry=(1e-5, 1e-2), v_lipid=(5.0, 300.0), c7=(0.1, 60.0), g8_per_day=(0.02, 0.2), k_depth=(0.5, 50.0),
             k_div=(0.5, 50.0), founders=(1.0, 300.0), smc_limit=(1.0, 60.0), k_mod=(0.01, 0.4), k_matrix=(10.0, 2000.0))
fails = tb.fails
check, ratio_ok, fmt = tb.check, tb.ratio_ok, tb.fmt


def draw(names, n, seed=20261226):
    rng = np.random.default_rng(seed)
    return [{k: float(np.exp(rng.uniform(*np.log(START[k])))) for k in names} for _ in range(n)]


def example(**kw):
    d = dict(k_entry=1e-3, uptake=UPTAKE, v_lipid=60.0, c7=3.0, g8_per_day=0.05, k_depth=5.0, k_div=5.0,
             founders=30.0, smc_limit=8.0, k_mod=0.05, k_matrix=200.0, smc_uptake=1.0)
    d.update(kw)
    return g.params(**d)


def code_checks():
    print("Code checks")
    kw = dict(only_ring=True)
    full = S(**BASE, m7=True, m8=True, m10_split=True, m11="c", m13r=True)
    off = S(occlusion=True, f1_per_day=tb.LOW, m10=True, m7=True, m8=True)
    a = g.run(example(), off, "vdt", 42, (42,), **kw)[42]
    b = g.run(example(founders=0.0), replace(full, m13r=False), "vdt", 42, (42,), **kw)[42]
    check(np.allclose(a["area"], b["area"], rtol=1e-12), "no founders: the same as without the new rules")
    c = g.run(example(), full, "ding", 56, (14, 56), **kw)
    r = c[56]
    vol = r["mac"] + r["lipid"] - r["Q"] - r["QS"] + r["actin"] + r["smc_changed"] + r["matrix"]
    healthy = g.run(example(k_entry=1e-12, founders=0.0, v_lipid=1e-9), off, "ding", 1, (1,), **kw)[1]["area"]
    check(np.allclose(r["area"], healthy + vol * r["to_area"], rtol=1e-6), "intima = cells + lipid + matrix, nothing counted twice")
    # expansion follows the logistic curve from the founders (no change of state)
    q = example(k_mod=0.0, founders=50.0, smc_limit=5.0)
    d = g.run(q, replace(full, m12=False), "ding", 30, (10, 30), **kw)
    v = g.vessel()
    n0 = 50.0 * v["dz"] / 1000 / (2 * np.pi * v["R0"] * v["dz"] / foam.A_REF_UM2)
    exact = [5.0 / (1 + (5.0 / n0 - 1) * np.exp(-0.217 * (t - g.COLLAR_TRIGGER_D))) for t in (10, 30)]
    got = [d[t]["C"][0, 0] for t in (10, 30)]
    check(np.allclose(got, exact, rtol=0.02), f"smooth muscle follows its growth law ({got[0]:.3f}, {got[1]:.3f} against {exact[0]:.3f}, {exact[1]:.3f})")
    e = g.run(example(k_mod=0.05, smc_uptake=3.0), full, "ding", 56, (56,), **kw)[56]
    check(e["QS"][0, 0] <= e["S"][0, 0] * foam.FoamParams().q_max_um3 * (1 + 1e-9), "smooth muscle cells hold no more lipid than their capacity")
    h = g.run(example(), replace(full, m13=False, m13r=True), "ding", 56, (56,), **kw)[56]
    check(h["matrix"][0, 0] == 0.0, "no deposition, no matrix")
    check(g.run(example(), full, "ding", 42, (42,), collar=False, **kw)[42]["C"][0, 0] == 0.0, "no collar, no smooth muscle entry (M11c)")
    bad = [n for n, sw in RUNS.items() for r in [g.run(example(), sw, "ding", 70, (70,), **kw)[70]]
           if not all(np.isfinite(r[k]).all() and (r[k] >= 0).all() for k in ("L", "M", "X", "Q", "C", "S", "QS", "matrix", "area"))]
    check(not bad, f"every run stays finite and non-negative over 10 weeks {bad or ''}")


def residuals(P, sw, stride=1, flat_wall=False):
    return g.residuals_wall(P, sw, stride, flat_wall)


def evaluate(P, sw, stain=1.0, smc_in_mac=0.0):
    """Rows (test, item, model, observed, passed). T5 to T13 are those of the second part."""
    whole = sw.m6
    kw = dict(only_ring=not whole)
    k = g.vessel()["ring"] if whole else 0
    rows = []
    res = np.exp(g.residuals_wall(P, sw, stain=stain, smc_in_mac=smc_in_mac)[0])
    for name, x in zip(CAL, res):
        rows.append(("cal", name + ", model over observed", float(x), "1", bool(1 / 1.5 <= x <= 1.5)))
    b = g.run(P, sw, "ding", 70, (14, 28, 56, 70), **kw)
    at = lambda d, key: float(b[d][key][0, k])  # noqa: E731
    area = lambda d, key: at(d, key) * b[d]["to_area"]  # noqa: E731
    mac56 = area(56, "mac") + smc_in_mac * area(56, "smc_changed")
    old = [r for r in tb.evaluate(P, sw) if r[0] not in ("cal", "info", "T13")]
    rows += old
    rows.append(("T13", "Macrophage-stained area, day 56 (um2)", mac56, f"{stain * g.DING_MAC_AREA[56]:.0f}", ratio_ok(mac56, stain * g.DING_MAC_AREA[56])))
    v = {i: m for i, _, m, _, _ in old}
    fall = v["T7"] / max(v["T5"], 1e-30)
    rows.append(("T14", "Blood share of new macrophages, early over late", fall, "5.4; at least 2", fall >= 2))
    rows.append(("T15", "Intima, day 56 (um2)", at(56, "area"), "171000", ratio_ok(at(56, "area"), 171e3)))
    lip, act = area(56, "lipid"), area(56, "actin")
    rows.append(("T16", "Lipid-stained area, day 56 (um2)", lip, f"{stain * g.DING_LIPID_AREA[56]:.0f}", ratio_ok(lip, stain * g.DING_LIPID_AREA[56])))
    rows.append(("T16", "Actin-stained area, day 56 (um2)", act, f"{g.DING_ACTIN_AREA[56]:.0f}", ratio_ok(max(act, 1e-9), g.DING_ACTIN_AREA[56])))
    f17 = at(28, "QS") / max(at(28, "QS") + at(28, "Q"), 1e-30)       # lipid-laden cells, both kinds with the same capacity
    rows.append(("T17", "Foam cells from smooth muscle, day 28", f17, "0.63-0.73; above 0.50", f17 > 0.5))
    f18 = at(56, "S") / max(at(56, "S") + at(56, "C"), 1e-30)
    rows.append(("T18", "Smooth muscle cells without actin, day 56", f18, "0.82; above 0.50", f18 > 0.5))
    f19 = area(70, "matrix") / at(70, "area")
    rows.append(("T19", "Matrix share of the intima, day 70", f19, "0.23-0.42", 0.23 <= f19 <= 0.42))
    for d in (14, 28, 56):
        tot = at(d, "area")
        rows.append(("info", f"Shares of the intima, day {d}: macrophages with lipid, free lipid, smooth muscle with lipid, matrix",
                     ", ".join(f"{x / tot:.2f}" for x in (area(d, "mac"), area(d, "lipid") - area(d, "Q") - area(d, "QS"),
                                                          area(d, "actin") + area(d, "smc_changed"), area(d, "matrix"))), "", None))
    rows.append(("info", "Smooth muscle over all cells, day 28", (at(28, "C") + at(28, "S")) / (at(28, "C") + at(28, "S") + at(28, "count")), "", None))
    return rows


def inside_collar(P, sw):
    """Intima, actin and lipid share in the middle of the collar (Ding 2010: 0, 5, 14 x10^3 um^2)."""
    v = g.vessel()
    inside = np.where(v["collared"] < v["R0"] * 0.75)[0]
    k = int(inside[len(inside) // 2])
    b = g.run(P, replace(sw, m6=False), "ding", 56, (14, 28, 56))
    base = np.pi * (2 * v["collared"][k] + 1)
    return [(d, float(b[d]["area"][0, k] - base), float(b[d]["actin"][0, k] * np.ravel(b[d]["to_area"])[0]),
             float(b[d]["lipid"][0, k] * np.ravel(b[d]["to_area"])[0])) for d in b]


def verdicts(rows):
    vd = {}
    for i, _, _, _, p in rows:
        if p is not None:
            vd[i] = vd.get(i, True) and p
    return vd


def rec_of(P, o):
    return dict(params=[float(f"{x:.6g}") for x in P], objective=round(float(o), 4))


def fit_run(sw, fixed, n=60, seed=20261226, iterations=60, res=None, extra=()):
    names = [x for x in g.free_names(sw) if x not in fixed[0]]
    starts = list(extra) + draw(names, n, seed)
    return g.fit(sw, fixed, residuals=res or residuals, starts=starts, iterations=iterations)


def refit(which):
    for name, sw in RUNS.items():
        if which != "all" and name.split(" | ")[0] != which:
            continue
        combos = [(q, x) for x in GROWTH for q in RATIOS]
        fits = fit_run(sw, [dict(uptake=UPTAKE, smc_uptake=q, g_smc=x) for q, x in combos])
        part = {f"{q:g}, {x:g}": rec_of(P, o) for (q, x), (P, o) in zip(combos, fits)}
        out = json.loads(FITS.read_text()) if FITS.exists() else dict(columns=list(g.NAMES), key="smooth muscle uptake ratio, growth per day", runs={})
        out["runs"][name] = part
        FITS.write_text(json.dumps(out, indent=1))
        print(name, {k: v["objective"] for k, v in part.items()}, flush=True)


BEST = ("M8 | M11c | M13r", "3, 0.14")     # lowest objective of all 108 fits
EXTRAS = HERE / "wall_variants.json"


def cell_lipid_residuals(P, sw, stride=1, flat_wall=False):
    """EXPLORATORY, decided after seeing the fits: only lipid inside cells counts as Oil Red O stain."""
    r = g.residuals_wall(P, sw).copy()
    b = g.run(P, sw, "ding", 28, (14, 28), only_ring=True)
    for j, d in ((5, 14), (9, 28)):
        r[:, j] = np.log(np.maximum((b[d]["Q"] + b[d]["QS"])[:, 0] * b[d]["to_area"], 1e-3) / g.DING_LIPID_AREA[d])
    return r


def variants():
    """name: (switches, fixed values, residual options)"""
    sw = RUNS[BEST[0]]
    q, x = (float(v) for v in BEST[1].split(", "))
    fx = dict(uptake=UPTAKE, smc_uptake=q, g_smc=x)
    no11 = dict(m11="", m12=False, m13=False, m13r=False)
    return {
        "best fit": (sw, fx, {}),
        "colour gating: stains x1.5": (sw, fx, dict(stain=1.5)),
        "30% of changed SMC in the macrophage stain": (sw, fx, dict(smc_in_mac=SMC_LGALS3)),
        "SMC volume 1000 um3": (sw, dict(fx, v_smc=1000.0), {}),
        "SMC volume 1300 um3 (derived, amendment)": (sw, dict(fx, v_smc=1300.0), {}),
        "SMC volume 4000 um3": (sw, dict(fx, v_smc=4000.0), {}),
        "without M13r": (replace(sw, m13r=False), fx, {}),
        "without matrix (M13, M13r)": (replace(sw, m13=False, m13r=False), fx, {}),
        "without change of state (M12)": (replace(sw, m12=False), fx, {}),
        "without smooth muscle and matrix": (replace(sw, **no11), fx, {}),
        "without loss (F1)": (replace(sw, f1_per_day=0.0), fx, {}),
        "without depth limit (M10)": (replace(sw, m10=False), fx, {}),
        "with M7, separate limits": (RUNS["M7+M8 | M11c | M13r"], fx, {}),
        "with M6": (replace(sw, m6=True), fx, {}),
        "EXPLORATORY: only lipid in cells is stained": (sw, fx, dict(cells_only=True)),
        "EXPLORATORY: the same, M7+M8": (RUNS["M7+M8 | M11c | M13r"], fx, dict(cells_only=True)),
        "EXPLORATORY: the same, M7+M8 without M13r": (RUNS["M7+M8 | M11c"], fx, dict(cells_only=True)),
    }


def res_fun(opt):
    if opt.get("cells_only"):
        return cell_lipid_residuals
    return lambda P, sw, stride=1, flat_wall=False: g.residuals_wall(P, sw, stride, flat_wall, **opt)


def refit_variants():
    fits = json.loads(FITS.read_text())["runs"]
    base = fits[BEST[0]][BEST[1]]["params"]
    out = {}
    for name, (sw, fx, opt) in variants().items():
        names = g.free_names(sw)
        seed = {k: float(np.clip(base[g.NAMES.index(k)], g.BOUNDS[k][0] * 1.01, g.BOUNDS[k][1] / 1.01)) for k in names}
        if "c7" in seed:
            seed.update(c7=3.0, k_div=min(seed["k_div"], 60.0))
        if name == "with M6":
            starts = [seed] + [{k: float(np.clip(v * f, *[b * c for b, c in zip(g.BOUNDS[k], (1.01, 0.99))])) for k, v in seed.items()} for f in (0.8, 1.25)]
            (P, o), = g.fit(sw, [fx], 5, residuals=res_fun(opt), starts=starts, iterations=30)
            o = float((res_fun(opt)(P[None], sw) ** 2).sum())
        else:
            (P, o), = fit_run(sw, [fx], n=60, res=res_fun(opt), extra=[seed])
        out[name] = rec_of(P, o)
        print(f"{name:48s} {o:.3f}", flush=True)
        EXTRAS.write_text(json.dumps(dict(columns=list(g.NAMES), best=BEST, variants=out), indent=1))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fit", metavar="SOURCE", help="M7, M8, M7+M8 or all; long")
    ap.add_argument("--variants", action="store_true", help="refit the variants of the best run")
    ap.add_argument("--all", action="store_true", help="print every run in full, not only the best of each")
    ap.add_argument("--out", default=str(ROOT / "analysis/output/wall_tests.json"))
    a = ap.parse_args()
    code_checks()
    if a.fit:
        refit(a.fit)
    if a.variants:
        refit_variants()
    fits, report, table = json.loads(FITS.read_text())["runs"], {}, []
    for name, sw in RUNS.items():
        for key, rec in fits[name].items():
            P = np.array(rec["params"])[None]
            obj = float((g.residuals_wall(P, sw) ** 2).sum())
            if abs(obj - rec["objective"]) > 0.02:
                check(False, f"recorded fit of '{name}' ({key}): objective {obj:.4f}, recorded {rec['objective']}")
            rows = evaluate(P, sw)
            report[f"{name} ({key})"] = dict(objective=round(obj, 4), rows=[
                dict(test=i, item=it, model=m if isinstance(m, str) else float(f"{float(m):.4g}"), observed=o, passed=None if p is None else bool(p)) for i, it, m, o, p in rows])
            table.append((name, key, obj, verdicts(rows), rows))
    print("\nEach run at its best growth and uptake (+ pass, - fail)\n" + f"{'run':24s}{'uptake, growth':>15s}{'obj':>7s}  " + " ".join(f"{k:>4s}" for k in SCORED))
    for name in RUNS:
        n, key, obj, vd, rows = min((t for t in table if t[0] == name), key=lambda t: t[2])
        print(f"{n:24s}{key:>15s}{obj:7.2f}  " + " ".join(f"{'+' if vd[k] else '-':>4s}" for k in SCORED) + f"   {sum(vd[k] for k in SCORED)}/{len(SCORED)}")
    print(f"\nAll {len(table)} fits: objective {min(t[2] for t in table):.2f} to {max(t[2] for t in table):.2f}; " +
          "passes per test: " + ", ".join(f"{k} {sum(bool(t[3][k]) for t in table)}" for k in SCORED))
    print(f"explain the acceleration: {sum(all(t[3][k] for k in SCORED) for t in table)}")
    for t in table:
        if a.all or (t[0], t[1]) == BEST:
            print(f"\n{t[0]} ({t[1]}): objective {t[2]:.3f}")
            for i, item, m, o, p in t[4]:
                print(f"  {dict([(True, 'PASS'), (False, 'FAIL'), (None, '----')])[None if p is None else bool(p)]}  {i:5s}{item}: model {fmt(m) if isinstance(m, str) else fmt(float(m))}, observed {o}")
    ex = json.loads(EXTRAS.read_text())["variants"]
    print("\nVariants of the best run, refitted\n" + f"{'variant':48s}{'obj':>7s}  " + " ".join(f"{k:>4s}" for k in SCORED) + "   lipid d14, d28 (model over observed)")
    for name, (sw, fx, opt) in variants().items():
        P = np.array(ex[name]["params"])[None]
        r = res_fun(opt)(P, sw)[0]
        if abs(float((r ** 2).sum()) - ex[name]["objective"]) > 0.02:
            check(False, f"recorded variant '{name}' does not reproduce")
        vd = verdicts(evaluate(P, sw, **{k: v for k, v in opt.items() if k != "cells_only"}))
        if opt.get("cells_only"):
            vd["cal"] = bool(np.abs(r).max() <= np.log(1.5))
        print(f"{name:48s}{(r ** 2).sum():7.2f}  " + " ".join(f"{'+' if vd[k] else '-':>4s}" for k in SCORED) + f"   {np.exp(r[5]):.2f}, {np.exp(r[9]):.2f}")
    print("\nInside the collar (Ding 2010: intima 0, 5, 14; no lipid), best run of each trigger; intima, actin, lipid in 10^3 um^2 at days 14, 28, 56")
    for t in "abc":
        n = f"{BEST[0].split(' | ')[0]} | M11{t} | M13r"
        key = min(fits[n], key=lambda k: fits[n][k]["objective"])
        rows = inside_collar(np.array(fits[n][key]["params"])[None], RUNS[n])
        print(f"  M11{t}: " + "; ".join(f"{i / 1e3:.1f}, {ac / 1e3:.1f}, {l / 1e3:.1f}" for _, i, ac, l in rows))
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=1))
    print(f"\nwritten: {out}")
    if fails:
        print(f"{len(fails)} code check(s) failed")
        sys.exit(1)
    print("all wall code checks passed (scientific results above are reported, not enforced)")


if __name__ == "__main__":
    main()
