"""Milestone 0.3, fifth part: what holds lipid and fills the early intima.
Code checks (fail the build) and the test plan of
docs/test-plan-0.3-retention.md (reported, not enforced).

    python model/endothelium/test_retention.py              # checks and tests, recorded fits
    python model/endothelium/test_retention.py --fit all    # refit the 64 fits (long)
    python model/endothelium/test_retention.py --variants   # refit the variants of the best fit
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
import test_lipid as tl  # noqa: E402
import test_wall as w  # noqa: E402

ROOT = HERE.parents[1]
FITS, EXTRAS = HERE / "retention_fits.json", HERE / "retention_variants.json"
SHARE = tl.SHARE
BASE = dict(occlusion=True, f1_per_day=tb.LOW, m7s=True, m8=True, m12=True, m13=True, m13d=True)
FIXED = dict(g8_per_day=0.09, k_div=1e9)
KEYS = {k: dict(d, **FIXED) for k, d in tl.KEYS.items()}
RUNS = {f"{'M1r' if r else 'M1'} | M11{t}{' | M13e' if e else ''}{' | M13r' if h else ''}": g.Switches(**BASE, m1r=r, m11=t, m13e=e, m13r=h)
        for r, t, e, h in itertools.product((False, True), "ad", (False, True), (False, True))}
CAL = w.CAL + ["Lipid outside cells over the limit of 20%, day 14"]
SCORED = tuple(k for k in tl.SCORED if k not in tl.BY_CONSTRUCTION) + ("T22", "T23", "T24")
w.START.update(c7s=(0.1, 1000.0), k_early=(10.0, 2000.0))
NORMAL, LDLR_CHOW = g.Group(100.0, 0.0, True), g.Group(261.6, 0.0, True)
fails, check, fmt = tb.fails, tb.check, tb.fmt


def res_fun(s=SHARE, limit=g.OUTSIDE_LIMIT):
    return lambda P, sw, stride=1, flat_wall=False: g.residuals_retention(P, sw, stride, flat_wall, s=s, limit=limit)


def example(**kw):
    return w.example(**dict(dict(FIXED, c7s=10.0, k_early=150.0, k_break=tl.K_BREAK), **kw))


def middle_of_collar():
    v = g.vessel()
    inside = np.where(v["collared"] < v["R0"] * 0.75)[0]
    return int(inside[len(inside) // 2])


def code_checks():
    print("Code checks")
    kw = dict(only_ring=True)
    full = g.Switches(**BASE, m1r=True, m11="d", m13e=True, m13r=True)
    v, p = g.vessel(), g.ldl.M1Params()
    # the new switches at zero change nothing
    old = g.Switches(**dict(BASE, m7s=False), m11="a")
    a = g.run(example(), old, "ding", 28, (28,), **kw)[28]
    b = g.run(example(c7s=0.0, k_early=0.0), replace(old, m7s=True, m13e=True), "ding", 28, (28,), **kw)[28]
    check(np.allclose(a["area"], b["area"], rtol=1e-12), "M7s and M13e at zero change nothing")
    # M1r reaches the same total as M1 upstream, and is exactly 1 inside the collar
    quiet = example(k_entry=1e-12, uptake=0.0, founders=0.0, c7s=0.0, k_early=0.0)
    only = g.Switches(m1r=True)
    x, y = (g.run(quiet, s, NORMAL, 60, (60,))[60]["L"][0] for s in (only, g.Switches()))
    r, c = v["ring"], middle_of_collar()
    check(abs(x[r] / y[r] - 1) < 0.01, f"M1r and M1 hold the same lipid upstream in the end ({x[r]:.4f}, {y[r]:.4f})")
    h = g.ldl.healthy_content(NORMAL.cholesterol, p)
    check(abs(x[c] / h - 1) < 1e-6 and y[c] > 1.5 * h, "inside the collar M1r leaves the healthy wall, M1 raises it")
    e = g.run(quiet, only, NORMAL, 14, (1, 5, 14))
    check(e[1]["L"][0, r] < e[5]["L"][0, r] < e[14]["L"][0, r], "retention builds up over two weeks")
    # M11d and M13e need lipid that accumulates
    n = g.run(example(), full, NORMAL, 42, (42,), **kw)[42]
    check(n["C"][0, 0] == 0 and n["matrix"][0, 0] == 0, "normal cholesterol: no smooth muscle, no early matrix (M11d, M13e)")
    n = g.run(example(), replace(full, m11="a"), NORMAL, 42, (42,), **kw)[42]
    check(n["C"][0, 0] > 0, "normal cholesterol: smooth muscle enters with M11a")
    # M13e: with no cells and no breakdown the volume laid is the rate times the integral of R(t)
    q = g.run(example(founders=0.0, k_entry=1e-12, k_break=0.0), replace(full, m13r=False), "ding", 28, (28,), **kw)[28]
    t = np.arange(28 * 24) / 24
    R = np.interp(t, g.RETENTION_D, g.RETENTION_R)
    phi = foam.DING_CHOLESTEROL / p.c_star * (1 + (p.perm_collar * p.s_reference ** -p.residence_exponent - 1) * R)
    check(abs(q["matrix"][0, 0] / (150.0 * (R * (phi > 1)).sum() / 24) - 1) < 0.02, "M13e lays its rate times R(t) while lipid accumulates")
    f = g.run(example(), full, "ding", 28, (0.5, 28), **kw)
    check(f[0.5]["drive"][0, 0] < 10 <= f[28]["drive"][0, 0], "M7s switches recruitment on once macrophages are present")
    # the twelfth value
    P = np.concatenate([example(v_lipid=5.0), example(v_lipid=3000.0)])
    z = g.residuals_retention(P, full)
    b = g.run(P, full, "ding", 14, (14,), **kw)[14]
    s = b["lipid_out"][:, 0] * b["to_area"] / b["area"][:, 0]
    check(z[0, 11] == 0 and abs(z[1, 11] - np.log(s[1] / 0.2)) < 1e-9 and s[0] < 0.2 < s[1], "lipid outside cells costs nothing below 20% of the intima, its excess above")
    check(np.allclose(z[:, :11], g.residuals_lipid(P, full), rtol=1e-12), "the first eleven values are those of the fourth part")
    bad = [n for n, sw in RUNS.items() for r in [g.run(example(), sw, "ding", 70, (70,), **kw)[70]]
           if not all(np.isfinite(r[k]).all() and (r[k] >= 0).all() for k in ("L", "M", "X", "Q", "C", "S", "QS", "matrix", "area"))]
    check(not bad, f"every run stays finite and non-negative over 10 weeks {bad or ''}")


def evaluate(P, sw, s=SHARE, limit=g.OUTSIDE_LIMIT):
    """Rows (test, item, model, observed, passed): those of the fourth part, with T10
    and T12 reported only, then the twelfth value and T22 to T24."""
    rows = [("info", f"{i}: {it}", m, o, None) if i in tl.BY_CONSTRUCTION else (i, it, m, o, p) for i, it, m, o, p in tl.evaluate(P, sw, s)]
    x = float(np.exp(g.residuals_retention(P, sw, s=s, limit=limit)[0, 11]))
    rows.insert(11, ("cal", CAL[11] + " (1 = within it)", x, "1", bool(x <= 1.5)))
    kw = dict(only_ring=True)
    r, c = g.vessel()["ring"], middle_of_collar()
    b = g.run(P, sw, "ding", 70, (14, 28, 56, 70))
    st = g.stained_lipid(b, 28, s)[0] * np.ravel(b[28]["to_area"])
    rows.append(("T22", "Stained lipid inside the collar over upstream, day 28", float(st[c] / st[r]), "none; at most 0.10", bool(st[c] / st[r] <= 0.10)))
    m = {d: float(b[d]["matrix"][0, r] * np.ravel(b[d]["to_area"])[0] / b[d]["area"][0, r]) for d in (14, 28, 70)}
    rows.append(("T23", "Matrix share of the intima, day 14", m[14], "0.12 ± 0.07; at least 0.08", m[14] >= 0.08))
    k = m[70] / max(m[14], 1e-30)
    rows.append(("T23", "Matrix share, day 70 over day 14", k, "2.7; 1.5 to 4.5", 1.5 <= k <= 4.5))
    n = float(g.run(P, sw, NORMAL, 14, (14,), **kw)[14]["area"][0, 0])
    l = float(g.run(P, sw, LDLR_CHOW, 42, (42,), **kw)[42]["area"][0, 0])
    rows.append(("T24", "Intima in a normal mouse, day 14 (um2)", n, "none; at most 2000", n <= 2000))
    rows.append(("T24", "Intima in LDLr-/- on chow, day 42 (um2)", l, "1000; at most 5000", l <= 5000))
    base = np.pi * (2 * g.vessel()["collared"][c] + 1)
    rows.append(("info", "Intima inside the collar, days 14, 28, 56 (um2)", ", ".join(f"{b[d]['area'][0, c] - base:.0f}" for d in (14, 28, 56)), "0, 5000, 14000 (Ding)", None))
    vc = [float(b[d]["area"][0, r] / np.ravel(b[d]["to_area"])[0] / max((b[d]["count"] + b[d]["C"] + b[d]["S"])[0, r], 1e-30)) for d in (14, 28)]
    rows.append(("info", "Tissue per cell, days 14 and 28 (um3)", ", ".join(f"{q:.0f}" for q in vc), "2000 to 4200 (later lesions)", None))
    rows.append(("info", "All lipid, day 14 over day 28", float(b[14]["lipid"][0, r] / b[28]["lipid"][0, r]), "", None))
    wk = g.run(P, sw, "vdt", 21, (7, 14, 21), **kw)
    rows.append(("info", "Intima at weeks 1, 2, 3 (um2)", ", ".join(f"{wk[d]['area'][0, 0]:.0f}" for d in wk), "7000, 70000, 200000 (Nam 2009, another model)", None))
    return rows


def refit(which):
    for name, sw in RUNS.items():
        if which != "all" and name.split(" | ")[0] != which:
            continue
        fits = w.fit_run(sw, list(KEYS.values()), n=60, res=res_fun())
        part = {k: w.rec_of(P, o) for k, (P, o) in zip(KEYS, fits)}
        out = json.loads(FITS.read_text()) if FITS.exists() else dict(columns=list(g.NAMES), key="smooth muscle uptake ratio, growth per day", stained_share=SHARE, outside_limit=g.OUTSIDE_LIMIT, runs={})
        out["runs"][name] = part
        FITS.write_text(json.dumps(out, indent=1))
        print(name, {k: v["objective"] for k, v in part.items()}, flush=True)


def best():
    """Lowest misfit. M11a and M11d tie where cholesterol is high, as in all calibration
    data; the tie goes to M11d, since M11a grows a lesion in normal mice (T24)."""
    fits = json.loads(FITS.read_text())["runs"]
    return min(((n, k) for n in RUNS for k in fits[n]), key=lambda t: (round(fits[t[0]][t[1]]["objective"], 3), "M11a" in t[0]))


def variants(name, key):
    """name: (switches, fixed values, stained share, limit on lipid outside cells)"""
    sw, fx, m = RUNS[name], KEYS[key], g.OUTSIDE_LIMIT
    out = {"best fit": (sw, fx, SHARE, m), "s = 0": (sw, fx, 0.0, m), "s = 0.30": (sw, fx, 0.30, m), "s = 1": (sw, fx, 1.0, m),
           "limit lifted": (sw, fx, SHARE, None),
           "without M7s": (replace(sw, m7s=False), fx, SHARE, m), "without M8": (replace(sw, m8=False), dict(fx, g8_per_day=0.0), SHARE, m),
           "without F1": (replace(sw, f1_per_day=0.0), fx, SHARE, m), "without M12": (replace(sw, m12=False), fx, SHARE, m),
           "without M13": (replace(sw, m13=False, m13d=False, m13r=False), fx, SHARE, m), "without M13d": (replace(sw, m13d=False), fx, SHARE, m)}
    for f, n in (("m1r", "M1r"), ("m13e", "M13e"), ("m13r", "M13r")):
        out[("without " if getattr(sw, f) else "with ") + n] = (replace(sw, **{f: not getattr(sw, f)}), fx, SHARE, m)
    return out


def refit_variants():
    name, key = best()
    base, out = json.loads(FITS.read_text())["runs"][name][key]["params"], {}
    for v, (sw, fx, s, m) in variants(name, key).items():
        seed = {k: float(np.clip(base[g.NAMES.index(k)], g.BOUNDS[k][0] * 1.01, g.BOUNDS[k][1] / 1.01)) for k in g.free_names(sw) if k not in fx}
        (P, o), = w.fit_run(sw, [fx], n=60, res=res_fun(s, m), extra=[seed])
        out[v] = w.rec_of(P, o)
        print(f"{v:20s} {o:.3f}", flush=True)
        EXTRAS.write_text(json.dumps(dict(columns=list(g.NAMES), best=[name, key], variants=out), indent=1))


def summary(vd):
    return " ".join(f"{'+' if vd[k] else '-':>4s}" for k in SCORED) + f"   {sum(vd[k] for k in SCORED)}/{len(SCORED)}"


def as_json(obj, rows):
    return dict(objective=round(obj, 4), rows=[dict(test=i, item=it, model=m if isinstance(m, str) else float(f"{float(m):.4g}"), observed=o,
                                                    passed=None if p is None else bool(p)) for i, it, m, o, p in rows])


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fit", metavar="LIPID", help="'M1', 'M1r' or all; long")
    ap.add_argument("--variants", action="store_true")
    ap.add_argument("--checks", action="store_true", help="code checks only")
    ap.add_argument("--out", default=str(ROOT / "analysis/output/retention_tests.json"))
    a = ap.parse_args()
    code_checks()
    if a.checks:
        sys.exit(bool(fails))
    if a.fit:
        refit(a.fit)
    if a.variants:
        refit_variants()
    if a.fit or a.variants:
        return
    fits, report, table = json.loads(FITS.read_text())["runs"], {}, []
    for name, sw in RUNS.items():
        for key, rec in fits[name].items():
            P = np.array(rec["params"])[None]
            obj = float((g.residuals_retention(P, sw, s=SHARE) ** 2).sum())
            if abs(obj - rec["objective"]) > 0.02:
                check(False, f"recorded fit of '{name}' ({key}): objective {obj:.4f}, recorded {rec['objective']}")
            rows = evaluate(P, sw)
            table.append((name, key, obj, w.verdicts(rows), rows))
            report[f"{name} ({key})"] = as_json(obj, rows)
    head = " ".join(f"{k:>4s}" for k in SCORED)
    print(f"\nEach run at its best growth and uptake (+ pass, - fail)\n{'run':28s}{'uptake, growth':>15s}{'obj':>7s}  {head}")
    for name in RUNS:
        n, key, obj, vd, _ = min((t for t in table if t[0] == name), key=lambda t: t[2])
        print(f"{n:28s}{key:>15s}{obj:7.2f}  {summary(vd)}")
    print(f"\nAll {len(table)} fits: objective {min(t[2] for t in table):.2f} to {max(t[2] for t in table):.2f}; passes per test: " +
          ", ".join(f"{k} {sum(bool(t[3][k]) for t in table)}" for k in SCORED))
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
    print(f"\nVariants of the best fit, refitted\n{'variant':20s}{'obj':>7s}  {head}")
    for v, (sw, fx, s, m) in variants(name, key).items():
        P = np.array(rec["variants"][v]["params"])[None]
        o = float((g.residuals_retention(P, sw, s=s, limit=m) ** 2).sum())
        if abs(o - rec["variants"][v]["objective"]) > 0.02:
            check(False, f"recorded variant '{v}' does not reproduce")
        rows = evaluate(P, sw, s, m)
        report[f"variant: {v}"] = as_json(o, rows)
        print(f"{v:20s}{o:7.2f}  {summary(w.verdicts(rows))}")
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=1))
    print(f"\nwritten: {out}")
    if fails:
        print(f"{len(fails)} code check(s) failed")
        sys.exit(1)
    print("all retention code checks passed (scientific results above are reported, not enforced)")


if __name__ == "__main__":
    main()
