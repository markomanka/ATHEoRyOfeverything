"""Milestone 0.3, fourth part: read-out of the lipid stain, matrix breakdown,
division at measured rates. Code checks (fail the build) and the test plan of
docs/test-plan-0.3-lipid.md (reported, not enforced).

    python model/endothelium/test_lipid.py              # checks and tests, recorded fits
    python model/endothelium/test_lipid.py --fit all    # refit the 48 runs (long)
    python model/endothelium/test_lipid.py --variants   # refit the variants of the best run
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
import test_growth as tg  # noqa: E402
import test_wall as w  # noqa: E402

ROOT = HERE.parents[1]
FITS, EXTRAS = HERE / "lipid_fits.json", HERE / "lipid_variants.json"
SHARE = 0.15                               # stained share of lipid outside cells, main case
SHARES = (0.0, 0.15, 0.30, 1.0)
K_BREAK = 0.023                            # per day, Quillard 2011
OPEN = dict(k_div=1e9)                     # division has no depth limit of its own
BASE = dict(occlusion=True, f1_per_day=tb.LOW, m10=True, m7=True, m12=True, m13=True, m13d=True)
SOURCES = {"M7": {}, "M7+M8 0.04": dict(g8_per_day=0.04), "M7+M8 0.09": dict(g8_per_day=0.09)}
RATIOS, GROWTH = (1.0, 3.0), (0.217, 0.14)
KEYS = {f"{q:g}, {x:g}": dict(uptake=w.UPTAKE, smc_uptake=q, g_smc=x, k_break=K_BREAK) for x in GROWTH for q in RATIOS}
RUNS = {f"{s} | M11{t}{' | M13r' if r else ''}": (g.Switches(**BASE, m11=t, m13r=r, m8="M8" in s, m10_split="M8" in s), dict(d, **(OPEN if d else {})))
        for (s, d), t, r in itertools.product(SOURCES.items(), "ac", (False, True))}
SCORED = w.SCORED + ("T20", "T21")
BY_CONSTRUCTION = ("T10", "T12")           # amendment to the plan: decided by the fixed division rate
fails, check, ratio_ok, fmt = tb.fails, tb.check, tb.ratio_ok, tb.fmt


def res_fun(s):
    return lambda P, sw, stride=1, flat_wall=False: g.residuals_lipid(P, sw, stride, flat_wall, s=s)


def cell_share(r, k=0):
    return float((r["Q"] + r["QS"])[0, k] / max(r["lipid"][0, k], 1e-30))


def code_checks():
    print("Code checks")
    kw = dict(only_ring=True)
    full = g.Switches(**dict(BASE, m13d=False), m8=True, m10_split=True, m11="c", m13r=True)
    ex = w.example(k_break=K_BREAK)
    a = g.residuals_lipid(ex, full, s=1.0)
    check(np.allclose(a, g.residuals_wall(ex, full), rtol=1e-12), "s = 1 is the read-out of the third part")
    o = g.run(ex, full, "ding", 56, (14, 56), **kw)
    z = g.run(w.example(k_break=0.0), replace(full, m13d=True), "ding", 56, (56,), **kw)[56]
    check(np.allclose(o[56]["area"], z["area"], rtol=1e-12), "M13d at rate 0 changes nothing")
    check(np.allclose(g.stained_lipid(o, 56, 0.3), (o[56]["Q"] + o[56]["QS"]) + 0.3 * o[56]["lipid_out"], rtol=1e-12) and
          np.allclose(o[56]["Q"] + o[56]["QS"] + o[56]["lipid_out"], o[56]["lipid"], rtol=1e-12), "lipid in cells and outside add up to all lipid")
    check(abs(g.stained_share("rising", 14) - 0.15) < 1e-12 and abs(g.stained_share("rising", 56) - 1.0) < 1e-12, "the rising share goes from 0.15 to 1")
    # breakdown: matrix with no deposition cannot rise, and one with breakdown ends lower
    b = g.run(ex, replace(full, m13d=True), "ding", 56, (56,), **kw)[56]
    check(0 < b["matrix"][0, 0] < o[56]["matrix"][0, 0], f"M13d lowers matrix ({b['matrix'][0, 0] / o[56]['matrix'][0, 0]:.2f} of it left at day 56)")
    # paper check of the rate: constant deposition, macrophages held at the reference share, 70 days
    x = K_BREAK * 70
    f = lambda q: (1 - np.exp(-q)) / q  # noqa: E731
    check(abs(f(x) / f(0.2 * x) - 8.1 / 13.9) < 0.01, "0.023 per day with an 80% block gives the collagen ratio of Quillard 2011")
    c = g.run(w.example(k_mod=0.0, smc_uptake=1.0), replace(full, m12a=True), "ding", 28, (28,), **kw)[28]
    d = g.run(w.example(k_mod=0.0, smc_uptake=1.0), full, "ding", 28, (28,), **kw)[28]
    check(c["QS"][0, 0] > 0 and d["QS"][0, 0] == 0.0, "M12a: cells with actin take up lipid; without it they do not")
    check(c["QS"][0, 0] <= (c["C"] + c["S"])[0, 0] * foam.FoamParams().q_max_um3 * (1 + 1e-9), "smooth muscle holds no more than its capacity with M12a")
    h = g.run(w.example(l_start=3.0), full, "ding", 1, (0.05, 1), **kw)
    h1 = g.run(w.example(), full, "ding", 1, (0.05, 1), **kw)
    check(h[0.05]["L"][0, 0] > 2.5 * h1[0.05]["L"][0, 0], "l_start sets the lipid at the start")
    q = g.run(w.example(g8_per_day=0.09, k_div=1e9), replace(full, occlusion=False), "ding", 56, (14, 56), **kw)
    check(all(abs(q[t]["divisions_per_cell_day"][0, 0] / 0.09 - 1) < 0.01 for t in q), "fixed division is the same per macrophage at every size (while the lumen is open)")
    bad = [n for n, (sw, fx) in RUNS.items() for r in [g.run(w.example(**dict(fx, k_break=0.05)), replace(sw, m12a=True), "ding", 70, (70,), **kw)[70]]
           if not all(np.isfinite(r[k]).all() and (r[k] >= 0).all() for k in ("L", "M", "X", "Q", "C", "S", "QS", "matrix", "area"))]
    check(not bad, f"every run stays finite and non-negative over 10 weeks {bad or ''}")


def evaluate(P, sw, s=SHARE):
    """Rows (test, item, model, observed, passed): the tests of the third part with
    the lipid stain read at share s, then T20 and T21."""
    whole = sw.m6
    kw = dict(only_ring=not whole)
    k = g.vessel()["ring"] if whole else 0
    rows = [("cal", n + ", model over observed", float(x), "1", bool(1 / 1.5 <= x <= 1.5)) for n, x in zip(w.CAL, np.exp(g.residuals_lipid(P, sw, s=s)[0]))]
    b = g.run(P, sw, "ding", 56, (7, 14, 28, 56), **kw)
    v = g.run(P, sw, "vdt", 42, (42,), **kw)[42]
    for r in w.evaluate(P, sw):
        if r[0] == "cal":
            continue
        if r[0] == "T16" and "Lipid" in r[1]:
            rows.append(("info", r[1] + ", old read-out", r[2], r[3], None))
            lip = float(g.stained_lipid(b, 56, s)[0, k] * b[56]["to_area"])
            r = (r[0], r[1], lip, r[3], ratio_ok(lip, g.DING_LIPID_AREA[56]))
        rows.append(r)
    c28 = cell_share(b[28], k)
    rows.append(("T20", "Share of all lipid inside cells, day 28", c28, "the bulk; above 0.50", c28 > 0.5))
    st = float(v["stenosis"][0, k])
    rows.append(("T21", "Occlusion at week 6", st, "0.85 ± 0.05; at most 0.95", st <= 0.95))
    out14 = float(b[14]["lipid_out"][0, k] * b[14]["to_area"] / b[14]["area"][0, k])
    rows.append(("info", "Lipid outside cells over intima, day 14 (above 0.20: hard to believe)", out14, "about 0.13 in one field", None))
    rows.append(("info", "Smooth muscle share of lipid in cells, day 7", float(b[7]["QS"][0, k] / max((b[7]["QS"] + b[7]["Q"])[0, k], 1e-30)), "15 of 19 fields (rabbit)", None))
    if sw.m13d:
        n = g.run(P, replace(sw, m13d=False), "vdt", 42, (42,), **kw)[42]
        rows.append(("info", "Intima at week 6 with M13d off over on", float(n["area"][0, k] / v["area"][0, k]), "1.15 and 0.90, not significant", None))
    return rows


def refit(which):
    names = [n for n in RUNS if which in ("all", n.split(" | ")[0])]
    for name in names:
        sw, fx = RUNS[name]
        fits = w.fit_run(sw, [dict(d, **fx) for d in KEYS.values()], n=60, res=res_fun(SHARE))
        part = {k: w.rec_of(P, o) for k, (P, o) in zip(KEYS, fits)}
        out = json.loads(FITS.read_text()) if FITS.exists() else dict(columns=list(g.NAMES), key="smooth muscle uptake ratio, growth per day", stained_share=SHARE, runs={})
        out["runs"][name] = part
        FITS.write_text(json.dumps(out, indent=1))
        print(name, {k: v["objective"] for k, v in part.items()}, flush=True)


def best():
    fits = json.loads(FITS.read_text())["runs"]
    return min(((n, k) for n in fits for k in fits[n]), key=lambda t: fits[t[0]][t[1]]["objective"])


def variants(name, key):
    """name: (switches, fixed values, stained share)"""
    sw, fx = RUNS[name]
    fx = dict(KEYS[key], **fx)
    out = {"best run": (sw, fx, SHARE), "s = 0": (sw, fx, 0.0), "s = 0.30": (sw, fx, 0.30), "s = 1 (old read-out)": (sw, fx, 1.0),
           "s rising, 0.15 to 1": (sw, fx, "rising"), "with M12a": (replace(sw, m12a=True), fx, SHARE),
           "without M13d": (replace(sw, m13d=False), fx, SHARE), "M13d at 0.05": (sw, dict(fx, k_break=0.05), SHARE),
           "starting lipid x3": (sw, dict(fx, l_start=3.0), SHARE), "with M6": (replace(sw, m6=True), fx, SHARE),
           "without M7": (replace(sw, m7=False), fx, SHARE), "without M10": (replace(sw, m10=False), fx, SHARE),
           "without F1": (replace(sw, f1_per_day=0.0), fx, SHARE), "without M12": (replace(sw, m12=False), fx, SHARE),
           "without M13": (replace(sw, m13=False, m13r=False, m13d=False), fx, SHARE),
           ("without" if sw.m13r else "with") + " M13r": (replace(sw, m13r=not sw.m13r), fx, SHARE)}
    if sw.m8:
        out["without M8"] = (replace(sw, m8=False, m10_split=False), dict(fx, g8_per_day=0.0), SHARE)
    return out


def refit_variants():
    name, key = best()
    base = json.loads(FITS.read_text())["runs"][name][key]["params"]
    out = {}
    for v, (sw, fx, s) in variants(name, key).items():
        names = [n for n in g.free_names(sw) if n not in fx]
        seed = {k: float(np.clip(base[g.NAMES.index(k)], g.BOUNDS[k][0] * 1.01, g.BOUNDS[k][1] / 1.01)) for k in names}
        if v == "with M6":
            starts = [seed] + [{k: float(np.clip(x * f, g.BOUNDS[k][0] * 1.01, g.BOUNDS[k][1] * 0.99)) for k, x in seed.items()} for f in (0.8, 1.25)]
            (P, o), = g.fit(sw, [fx], 5, residuals=res_fun(s), starts=starts, iterations=30)
            o = float((res_fun(s)(P[None], sw) ** 2).sum())
        else:
            (P, o), = w.fit_run(sw, [fx], n=60, res=res_fun(s), extra=[seed])
        out[v] = w.rec_of(P, o)
        print(f"{v:28s} {o:.3f}", flush=True)
        EXTRAS.write_text(json.dumps(dict(columns=list(g.NAMES), best=[name, key], variants=out), indent=1))


HIGHEST = ("M7+M8 0.09 | M11c | M13r", "1, 0.217")
EXPLORE = {"division 0.09, as planned": (100.0, SHARE), "division 0.09, c7 unbounded": (1e5, SHARE), "division 0.09, s = 0": (100.0, 0.0),
           "division 0.09, s = 0.30": (100.0, 0.30), "division 0.09, s rising": (100.0, "rising")}


def refit_exploratory():
    """EXPLORATORY, decided after seeing the fits: the read-outs on the run with
    division at 0.09, and c7 freed from the bound it sits on."""
    sw, fx = RUNS[HIGHEST[0]]
    rec, old, start = json.loads(EXTRAS.read_text()), g.BOUNDS["c7"], w.START["c7"]
    rec["exploratory"] = {}
    for v, (top, s) in EXPLORE.items():
        g.BOUNDS["c7"], w.START["c7"] = (old[0], top), (start[0], start[1] if top == old[1] else 3e3)
        (P, o), = w.fit_run(sw, [dict(KEYS[HIGHEST[1]], **fx)], n=60, res=res_fun(s))
        rec["exploratory"][v] = w.rec_of(P, o)
        print(f"{v:32s} {o:.3f}", flush=True)
    g.BOUNDS["c7"], w.START["c7"] = old, start
    EXTRAS.write_text(json.dumps(rec, indent=1))


def earlier_parts():
    """Recorded fits of the first three parts, not refitted: calibration values
    that involve the lipid stain, read at each share."""
    print("\nEarlier parts, recorded fits read again without refitting (lipid values within a factor of 1.5; all calibration within 1.5; T16 lipid)")
    table = []
    for part, mod, res in (("first", tg, g.residuals), ("second", tb, g.residuals_brake)):
        for name, sw in mod.RUNS.items():
            for u, rec in json.loads(mod.FITS.read_text())["runs"][name]["fits"].items():
                if float(u) in (0.0, 0.1):
                    table.append((part, name, u, np.array(rec["params"])[None], sw, res))
    for name, sw in w.RUNS.items():
        for key, rec in json.loads(w.FITS.read_text())["runs"][name].items():
            table.append(("third", name, key, np.array(rec["params"])[None], sw, None))
    count, detail = {}, []
    for part, name, key, P, sw, res in table:
        whole = sw.m6 or sw.m6b
        k = g.vessel()["ring"] if whole else 0
        r = g.run(P, sw, "ding", 56, (14, 28, 56), only_ring=not whole)
        old = None if res is None else res(P, sw)[0]
        for s in SHARES:
            st = {d: max(float(g.stained_lipid(r, d, s)[0, k] * r[d]["to_area"]), 1e-3) for d in r}
            if res is None:
                x = g.residuals_lipid(P, sw, s=s)[0]
                lip, allcal = np.abs(x[[5, 9]]).max(), np.abs(x).max()
            else:
                x = old.copy()
                x[3] = np.log(r[28]["mac"][0, k] * r[28]["to_area"] / st[28] / foam.DING_RATIO[28])
                lip, allcal = abs(x[3]), np.abs(x).max()
            c = count.setdefault((part, s), [0, 0, 0, 0])
            t16 = ratio_ok(st[56], g.DING_LIPID_AREA[56])
            for i, v in enumerate((True, lip <= np.log(1.5), allcal <= np.log(1.5), t16)):
                c[i] += bool(v)
            detail.append(dict(part=part, run=name, key=key, s=s, lipid_ok=bool(lip <= np.log(1.5)), calibrated=bool(allcal <= np.log(1.5)), t16_lipid=bool(t16),
                               lipid_over_observed={d: round(st[d] / g.DING_LIPID_AREA[d], 3) for d in st}))
    print(f"{'part':8s}{'s':>6s}{'fits':>6s}{'lipid':>7s}{'all cal':>9s}{'T16 lipid':>11s}")
    for (part, s), (n, a, b, c) in count.items():
        print(f"{part:8s}{s:6.2f}{n:6d}{a:7d}{b:9d}{c:11d}")
    return detail


def summary(vd):
    return " ".join(f"{'+' if vd[k] else '-':>4s}" for k in SCORED) + f"   {sum(vd[k] for k in SCORED)}/{len(SCORED)}"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fit", metavar="SOURCE", help="'M7', 'M7+M8 0.04', 'M7+M8 0.09' or all; long")
    ap.add_argument("--variants", action="store_true")
    ap.add_argument("--explore", action="store_true", help="refit the exploratory runs")
    ap.add_argument("--checks", action="store_true", help="code checks only")
    ap.add_argument("--out", default=str(ROOT / "analysis/output/lipid_tests.json"))
    a = ap.parse_args()
    code_checks()
    if a.checks:
        sys.exit(bool(fails))
    if a.fit:
        refit(a.fit)
    if a.variants:
        refit_variants()
    if a.explore:
        refit_exploratory()
    if a.fit or a.variants or a.explore:
        return
    fits, report, table = json.loads(FITS.read_text())["runs"], {}, []
    for name, (sw, _) in RUNS.items():
        for key, rec in fits[name].items():
            P = np.array(rec["params"])[None]
            obj = float((g.residuals_lipid(P, sw, s=SHARE) ** 2).sum())
            if abs(obj - rec["objective"]) > 0.02:
                check(False, f"recorded fit of '{name}' ({key}): objective {obj:.4f}, recorded {rec['objective']}")
            rows = evaluate(P, sw)
            table.append((name, key, obj, w.verdicts(rows), rows))
            report[f"{name} ({key})"] = dict(objective=round(obj, 4), rows=[
                dict(test=i, item=it, model=m if isinstance(m, str) else float(f"{float(m):.4g}"), observed=o, passed=None if p is None else bool(p)) for i, it, m, o, p in rows])
    head = " ".join(f"{k:>4s}" for k in SCORED)
    print(f"\nEach run at its best growth and uptake, stained share {SHARE} (+ pass, - fail)\n{'run':28s}{'uptake, growth':>15s}{'obj':>7s}  {head}")
    for name in RUNS:
        n, key, obj, vd, _ = min((t for t in table if t[0] == name), key=lambda t: t[2])
        print(f"{n:28s}{key:>15s}{obj:7.2f}  {summary(vd)}")
    print(f"\nAll {len(table)} fits: objective {min(t[2] for t in table):.2f} to {max(t[2] for t in table):.2f}; passes per test: " +
          ", ".join(f"{k} {sum(bool(t[3][k]) for t in table)}" for k in SCORED))
    print(f"explain the acceleration: {sum(all(t[3][k] for k in SCORED) for t in table)}; the same without {' and '.join(BY_CONSTRUCTION)}, "
          f"which the fixed division rate decides: {sum(all(t[3][k] for k in SCORED if k not in BY_CONSTRUCTION) for t in table)}")
    name, key = best()
    for t in table:
        if (t[0], t[1]) == (name, key):
            print(f"\nBest run, {name} ({key}): objective {t[2]:.3f}")
            for i, item, m, o, p in t[4]:
                print(f"  {'----' if p is None else 'PASS' if p else 'FAIL'}  {i:5s}{item}: model {fmt(m) if isinstance(m, str) else fmt(float(m))}, observed {o}")
    rec = json.loads(EXTRAS.read_text())
    if rec["best"] != [name, key]:
        check(False, "recorded variants belong to another run")
    print(f"\nVariants of the best run, refitted\n{'variant':28s}{'obj':>7s}  {head}   lipid d14, d28 (model over observed)")
    for v, (sw, fx, s) in variants(name, key).items():
        P = np.array(rec["variants"][v]["params"])[None]
        r = g.residuals_lipid(P, sw, s=s)[0]
        if abs(float((r ** 2).sum()) - rec["variants"][v]["objective"]) > 0.02:
            check(False, f"recorded variant '{v}' does not reproduce")
        rows = evaluate(P, sw, s)
        report[f"variant: {v}"] = dict(objective=round(float((r ** 2).sum()), 4), rows=[
            dict(test=i, item=it, model=m if isinstance(m, str) else float(f"{float(m):.4g}"), observed=o, passed=None if p is None else bool(p)) for i, it, m, o, p in rows])
        print(f"{v:28s}{(r ** 2).sum():7.2f}  {summary(w.verdicts(rows))}   {np.exp(r[5]):.2f}, {np.exp(r[9]):.2f}")
    print(f"\nEXPLORATORY, {HIGHEST[0]} ({HIGHEST[1]})\n{'':32s}{'obj':>7s}  {head}   lipid d14, d28; all lipid at day 14 over day 28")
    sw = RUNS[HIGHEST[0]][0]
    for v, (_, s) in EXPLORE.items():
        P = np.array(rec["exploratory"][v]["params"])[None]
        r = g.residuals_lipid(P, sw, s=s)[0]
        if abs(float((r ** 2).sum()) - rec["exploratory"][v]["objective"]) > 0.02:
            check(False, f"recorded exploratory run '{v}' does not reproduce")
        rows = evaluate(P, sw, s)
        report[f"exploratory: {v}"] = dict(objective=round(float((r ** 2).sum()), 4), rows=[
            dict(test=i, item=it, model=m if isinstance(m, str) else float(f"{float(m):.4g}"), observed=o, passed=None if p is None else bool(p)) for i, it, m, o, p in rows])
        b = g.run(P, sw, "ding", 28, (14, 28), only_ring=True)
        print(f"{v:32s}{(r ** 2).sum():7.2f}  {summary(w.verdicts(rows))}   {np.exp(r[5]):.2f}, {np.exp(r[9]):.2f}; {b[14]['lipid'][0, 0] / b[28]['lipid'][0, 0]:.2f}")
    print("\nInside the collar (Ding 2010: intima 0, 5, 14; no lipid), best run of each trigger; intima, actin, lipid in 10^3 um^2 at days 14, 28, 56")
    for t in "ac":
        n, k, *_ = min((x for x in table if f"M11{t}" in x[0]), key=lambda x: x[2])
        rows = w.inside_collar(np.array(fits[n][k]["params"])[None], RUNS[n][0])
        print(f"  {n} ({k}): " + "; ".join(f"{i / 1e3:.1f}, {ac / 1e3:.1f}, {l / 1e3:.1f}" for _, i, ac, l in rows))
    report["earlier parts"] = earlier_parts()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=1))
    print(f"\nwritten: {out}")
    if fails:
        print(f"{len(fails)} code check(s) failed")
        sys.exit(1)
    print("all lipid code checks passed (scientific results above are reported, not enforced)")


if __name__ == "__main__":
    main()
