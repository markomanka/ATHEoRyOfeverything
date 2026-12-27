"""Milestone 0.3, sixth part: why the supply of lipid grows. Code checks (fail
the build) and the test plan of docs/test-plan-0.3-supply.md (reported, not enforced).

    python model/endothelium/test_supply.py              # checks and tests, recorded fits
    python model/endothelium/test_supply.py --fit all    # refit the 60 fits (long)
    python model/endothelium/test_supply.py --variants   # refit the variants of the best fit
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
import growth as g  # noqa: E402
import test_brake as tb  # noqa: E402
import test_retention as tr  # noqa: E402
import test_wall as w  # noqa: E402

ROOT = HERE.parents[1]
FITS, EXTRAS = HERE / "supply_fits.json", HERE / "supply_variants.json"
SHARE = tr.SHARE
BASE = dict(occlusion=True, f1_per_day=tb.LOW, m1r=True, m11="d", m12=True, m13=True, m13d=True, m7f=True, m8=True, m8f=True)
KEYS = {k.split(", ")[1]: v for k, v in tr.KEYS.items() if k.startswith("3")}        # uptake ratio 3
SUPPLY = {"none": {}, "M1p": dict(m1p=True), "M1h": dict(m1h=True), "M1p+M1h": dict(m1p=True, m1h=True), "M1s": dict(m1s=True)}
FILLER = {"": {}, "M13e": dict(m13e=True), "M12e": dict(m12e=True)}
RUNS = {" | ".join([s] + [x for x in (f, "M13r" if h else "") if x]): g.Switches(**BASE, **a, **b, m13r=h)
        for (s, a), (f, b), h in itertools.product(SUPPLY.items(), FILLER.items(), (False, True))}
SCORED = tr.SCORED + ("T25",)
w.START.update(w_early=(0.05, 0.95))
CHOW = g.GROUPS["vdt_chow"]                 # ApoE-/- on chow, 731 mg/dl
fails, check, fmt = tb.fails, tb.check, tb.fmt


def example(**kw):
    return tr.example(**dict(dict(w_early=0.5, c7=3.0, c7s=0.0), **kw))


def code_checks():
    print("Code checks")
    kw = dict(only_ring=True)
    # rules at zero change nothing
    old = g.Switches(**dict(BASE, m7f=False, m8f=False))
    a = g.run(example(), old, "ding", 28, (28,), **kw)[28]
    b = g.run(example(c7=0.0, w_early=0.0), replace(old, m7f=True, m12e=True, m1p=True, m1p_gain=0.0), "ding", 28, (28,), **kw)[28]
    check(np.allclose(a["area"], b["area"], rtol=1e-12), "M7f, M12e and M1p at zero change nothing")
    # the lesion and the limit on holding
    check(abs(g.lesion(1.0) - 0.632) < 1e-3 and g.lesion(0.0) == 0, "f is 0 with no macrophage and 0.63 with one per endothelial cell")
    c = g.counted_cholesterol
    check(abs(c(449.0, 0.0) - 449) < 1e-9 and abs(c(449.0, 0.7) - 449) < 1e-9, "M1s does not move the threshold of 449 mg/dl")
    check(c(1005.0, 1.0) == 1005 and abs(c(1005.0, 0.0) - 618) < 2, f"M1s: 1005 mg/dl counts as {c(1005.0, 0.0):.0f} before the lesion and as 1005 in it")
    full = float(c(1005.0, 1.0) / 449), float(c(1005.0, 0.0) / 449)
    check(abs((full[0] - 1) / (full[1] - 1) - 3.3) < 0.1, "M1s: lipid gained is 3.3 times larger in the lesion, as in the plan")
    # M1p and M1h with a wall full of macrophages: gain of lipid per day against no rule
    p, day = example(k_entry=1.0, uptake=0.0, founders=0.0), 100
    gain = {}
    for n, sw in (("none", {}), ("M1p", dict(m1p=True)), ("M1h", dict(m1h=True))):
        q = g.run(p, g.Switches(m1r=True, **sw), "ding", day, (day - 1, day), **kw)
        gain[n] = float((q[day]["lipid"] - q[day - 1]["lipid"])[0, 0])
    phi = 1005.0 / 449
    check(abs(gain["M1p"] / gain["none"] / ((5 * phi - 1) / (phi - 1)) - 1) < 0.03, f"M1p in a full lesion: {gain['M1p'] / gain['none']:.1f} times the lipid gained, as the arithmetic of the plan")
    check(abs(gain["M1h"] / gain["none"] / ((phi - 0.04) / (phi - 1)) - 1) < 0.03, f"M1h in a full lesion: {gain['M1h'] / gain['none']:.2f} times")
    # division and recruitment need lipid
    fed = g.Switches(**BASE)
    n = g.run(example(), fed, tr.NORMAL, 42, (42,), **kw)[42]
    m = g.run(example(), replace(fed, m8f=False), tr.NORMAL, 42, (42,), **kw)[42]
    check(n["divided"][0, 0] == 0 < m["divided"][0, 0], "normal cholesterol: no division with M8f, some without")
    check(np.allclose(n["entered"], g.run(example(), replace(fed, m7f=False), tr.NORMAL, 42, (42,), **kw)[42]["entered"], rtol=1e-12), "normal cholesterol: M7f adds no entry")
    # M12e: same cells, less actin
    early = replace(fed, m12e=True, m12=False)
    x, y, z = (g.run(example(w_early=v), early, "ding", 14, (14,), **kw)[14] for v in (0.0, 0.5, 1.0))
    check(np.allclose(x["C"] + x["S"], y["C"] + y["S"], rtol=1e-9) and abs(y["C"][0, 0] / x["C"][0, 0] - 0.5) < 1e-9 and z["C"][0, 0] == 0,
          "M12e: the number of cells stays, the share w of founders has no actin")
    cut = g.run(example(), fed, "ding", 40, (28, 40), cut_ldl=(28, 0.7), **kw)
    ref = g.run(example(), fed, "ding", 40, (28, 40), **kw)
    check(np.allclose(cut[28]["area"], ref[28]["area"]) and cut[40]["area"][0, 0] < ref[40]["area"][0, 0], "a cut of LDL entry acts from its day on")
    bad = [n for n, sw in RUNS.items() for r in [g.run(example(), sw, "ding", 70, (70,), **kw)[70]]
           if not all(np.isfinite(r[k]).all() and (r[k] >= 0).all() for k in ("L", "M", "X", "Q", "C", "S", "QS", "matrix", "area"))]
    check(not bad, f"every run stays finite and non-negative over 10 weeks {bad or ''}")


def evaluate(P, sw, s=SHARE):
    """The rows of the fifth part, T25 and the three values reported only."""
    rows = tr.evaluate(P, sw, s)
    kw = dict(only_ring=True)
    a = float(g.run(P, sw, CHOW, 42, (42,), **kw)[42]["area"][0, 0])
    rows.append(("T25", "Intima in ApoE-/- on chow, day 42 (um2)", a, "40000 ± 53000; 20000 to 80000", 2e4 <= a <= 8e4))
    a = float(g.run(P, sw, "vdt_ldlr", 42, (42,), **kw)[42]["area"][0, 0])
    rows.append(("info", "Intima in LDLr-/- on Western diet, day 42 (um2)", a, "59000 (known failure of M1)", None))
    b = g.run(P, sw, "ding", 56, (27, 28, 29, 55, 56), **kw)
    k = float(np.ravel(b[56]["to_area"])[0])
    day = {d: float((b[d]["lipid"] - b[d - 1]["lipid"])[0, 0]) * k for d in (28, 56)}
    first = g.run(P, sw, "ding", 1, (1.0 / 24, 1), **kw)
    one = float((first[1]["lipid"] - first[1.0 / 24]["lipid"])[0, 0]) * k * 24 / 23
    rows.append(("info", "Lipid gained in a day, days 28 and 56 (um2)", ", ".join(f"{day[d]:.0f}" for d in day), "1800 stained, weeks 4 to 8 (Ding)", None))
    rows.append(("info", "Lipid gained in a day, day 56 over day 1", day[56] / one if one > 0 else float("nan"), "about 6 (pigeon)", None))
    c = g.run(P, sw, "ding", 56, (56,), cut_ldl=(28, 0.7), **kw)[56]["area"][0, 0]
    rows.append(("info", "Intima at day 56 with LDL entry cut by 30% from day 28, change", f"{100 * (c / b[56]['area'][0, 0] - 1):.0f}%", "none seen (Muñiz-Anquela 2026, another artery, later)", None))
    return rows


def objective(P, sw, s=SHARE):
    x = g.residuals_retention(P, sw, s=s)[0]
    share = float(np.exp(x[11])) * g.OUTSIDE_LIMIT
    return float((x ** 2).sum()), share


def refit(which, path):
    for name, sw in RUNS.items():
        if which != "all" and name.split(" | ")[0] not in which.split(","):
            continue
        fits = w.fit_run(sw, list(KEYS.values()), n=60, res=tr.res_fun())
        part = {k: w.rec_of(P, o) for k, (P, o) in zip(KEYS, fits)}
        out = json.loads(path.read_text()) if path.exists() else dict(columns=list(g.NAMES), key="smooth muscle growth per day; uptake ratio 3", stained_share=SHARE, outside_limit=g.OUTSIDE_LIMIT, runs={})
        out["runs"][name] = part
        path.write_text(json.dumps(out, indent=1))
        print(name, {k: v["objective"] for k, v in part.items()}, flush=True)


def best():
    fits = json.loads(FITS.read_text())["runs"]
    return min(((n, k) for n in RUNS for k in fits[n]), key=lambda t: fits[t[0]][t[1]]["objective"])


def variants(name, key):
    """name: (switches, fixed values, stained share)"""
    sw, fx = RUNS[name], KEYS[key]
    out = {"best fit": (sw, fx, SHARE)}
    if sw.m1p:
        out["entry x2.5 in the lesion"] = (replace(sw, m1p_gain=1.5), fx, SHARE)
        out["entry x10 in the lesion"] = (replace(sw, m1p_gain=9.0), fx, SHARE)
    if sw.m1p or sw.m1h or sw.m1s:
        out["f with a third of the macrophages"] = (replace(sw, lesion_per_mac=3.0), fx, SHARE)
        out["f with three times the macrophages"] = (replace(sw, lesion_per_mac=1.0 / 3.0), fx, SHARE)
    out["depth limit 1"] = (replace(sw, m7f_depth=1.0), fx, SHARE)
    out["depth limit 20"] = (replace(sw, m7f_depth=20.0), fx, SHARE)
    both = replace(sw, m1p=True, m1h=False, m1s=True)
    out["M1p with M1s"] = (both, fx, SHARE)
    lim = replace(sw, m1p=False, m1h=False, m1s=True)
    out["M1s, half of the sites at 200 mg/dl"] = (replace(lim, m1s_half=200.0), fx, SHARE)
    out["M1s, half of the sites at 900 mg/dl"] = (replace(lim, m1s_half=900.0), fx, SHARE)
    out["s = 0"], out["s = 0.30"] = (sw, fx, 0.0), (sw, fx, 0.30)
    for n, d, on in (("M1p", dict(m1p=False), sw.m1p), ("M1h", dict(m1h=False), sw.m1h), ("M1s", dict(m1s=False), sw.m1s), ("M7f", dict(m7f=False), True),
                     ("M8f, division always", dict(m8f=False), True), ("F1", dict(f1_per_day=0.0), True), ("M12", dict(m12=False), True),
                     ("M12e", dict(m12e=False), sw.m12e), ("M13e", dict(m13e=False), sw.m13e), ("M13r", dict(m13r=False), sw.m13r),
                     ("M13", dict(m13=False, m13d=False, m13r=False), True), ("M13d", dict(m13d=False), True), ("M1r", dict(m1r=False), True)):
        if on:
            out["without " + n] = (replace(sw, **d), fx, SHARE)
    out["without division"] = (replace(sw, m8=False, m8f=False), dict(fx, g8_per_day=0.0), SHARE)
    return out


def refit_variants():
    name, key = best()
    base, out = json.loads(FITS.read_text())["runs"][name][key]["params"], {}
    if EXTRAS.exists() and json.loads(EXTRAS.read_text())["best"] == [name, key]:
        out = json.loads(EXTRAS.read_text())["variants"]              # resume; delete the file to start again
    for v, (sw, fx, s) in variants(name, key).items():
        if v in out:
            continue
        seed = {k: float(np.clip(base[g.NAMES.index(k)], g.BOUNDS[k][0] * 1.01, g.BOUNDS[k][1] / 1.01)) for k in g.free_names(sw) if k not in fx}
        (P, o), = w.fit_run(sw, [fx], n=60, res=tr.res_fun(s), extra=[seed])
        out[v] = w.rec_of(P, o)
        print(f"{v:38s} {o:.3f}", flush=True)
        EXTRAS.write_text(json.dumps(dict(columns=list(g.NAMES), best=[name, key], variants=out), indent=1))


def summary(vd):
    return " ".join(f"{'+' if vd[k] else '-':>4s}" for k in SCORED) + f"   {sum(vd[k] for k in SCORED)}/{len(SCORED)}"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fit", metavar="SUPPLY", help="none, M1p, M1h, M1p+M1h, M1s, several with commas, or all; long")
    ap.add_argument("--variants", action="store_true")
    ap.add_argument("--checks", action="store_true", help="code checks only")
    ap.add_argument("--fits-to", default=str(FITS), help="where --fit writes")
    ap.add_argument("--out", default=str(ROOT / "analysis/output/supply_tests.json"))
    a = ap.parse_args()
    code_checks()
    if a.checks:
        sys.exit(bool(fails))
    if a.fit:
        refit(a.fit, Path(a.fits_to))
    if a.variants:
        refit_variants()
    if a.fit or a.variants:
        return
    fits, report, table = json.loads(FITS.read_text())["runs"], {}, []
    for name, sw in RUNS.items():
        for key, rec in fits[name].items():
            P = np.array(rec["params"])[None]
            obj, share = objective(P, sw)
            if abs(obj - rec["objective"]) > 0.02:
                check(False, f"recorded fit of '{name}' ({key}): objective {obj:.4f}, recorded {rec['objective']}")
            rows = evaluate(P, sw)
            table.append((name, key, obj, w.verdicts(rows), rows, share))
            report[f"{name} ({key})"] = tr.as_json(obj, rows)
    head = " ".join(f"{k:>4s}" for k in SCORED)
    print(f"\nEach run at its best growth (+ pass, - fail)\n{'run':24s}{'growth':>8s}{'obj':>7s}  {head}")
    for name in RUNS:
        n, key, obj, vd, *_ = min((t for t in table if t[0] == name), key=lambda t: t[2])
        print(f"{n:24s}{key:>8s}{obj:7.2f}  {summary(vd)}")
    print(f"\nAll {len(table)} fits: objective {min(t[2] for t in table):.2f} to {max(t[2] for t in table):.2f}; passes per test: " +
          ", ".join(f"{k} {sum(bool(t[3][k]) for t in table)}" for k in SCORED))
    print(f"lipid outside cells within 20% of the intima, day 14: {sum(t[5] <= g.OUTSIDE_LIMIT * 1.001 for t in table)}")
    print(f"explain the acceleration: {sum(all(t[3][k] for k in SCORED) for t in table)}")
    name, key = best()
    for t in table:
        if (t[0], t[1]) == (name, key):
            print(f"\nBest fit, {name} ({key}): objective {t[2]:.3f}")
            for i, item, m, o, p in t[4]:
                print(f"  {'----' if p is None else 'PASS' if p else 'FAIL'}  {i:5s}{item}: model {fmt(m) if isinstance(m, str) else fmt(float(m))}, observed {o}")
    rec = json.loads(EXTRAS.read_text())
    if rec["best"] != [name, key]:
        check(False, "recorded variants belong to another run")
    print(f"\nVariants of the best fit, refitted\n{'variant':38s}{'obj':>7s}  {head}")
    for v, (sw, fx, s) in variants(name, key).items():
        P = np.array(rec["variants"][v]["params"])[None]
        o, _ = objective(P, sw, s)
        if abs(o - rec["variants"][v]["objective"]) > 0.02:
            check(False, f"recorded variant '{v}' does not reproduce")
        rows = evaluate(P, sw, s)
        report[f"variant: {v}"] = tr.as_json(o, rows)
        print(f"{v:38s}{o:7.2f}  {summary(w.verdicts(rows))}")
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=1))
    print(f"\nwritten: {out}")
    if fails:
        print(f"{len(fails)} code check(s) failed")
        sys.exit(1)
    print("all supply code checks passed (scientific results above are reported, not enforced)")


if __name__ == "__main__":
    main()
