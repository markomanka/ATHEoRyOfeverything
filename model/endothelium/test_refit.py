"""Milestone 0.3, step 3 of the repair plan (docs/repair-plan-0.3.md, section 5): the fits on the repaired code.
What was fixed before any of them ran: docs/results-0.3-repair.md, section 1.

    python model/endothelium/test_refit.py               # recorded fits read again, against the tests (reported, not enforced; 15 minutes)
    python model/endothelium/test_refit.py --check       # only that they are reproduced (GitHub)
    python model/endothelium/test_refit.py --explore read   # what makes T28 pass; exploratory (4 minutes)
    python model/endothelium/test_refit.py --fit old     # the 60 fits of the sixth part, old targets, repaired code (long)
    python model/endothelium/test_refit.py --fit new     # the 96 new fits on the shares of Ding 2010 (long)
    python model/endothelium/test_refit.py --variants    # the scans of the best fit (5 minutes)
"""
import argparse
import itertools
import json
import sys
from dataclasses import replace
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import growth as g  # noqa: E402
import test_repair as rp  # noqa: E402
import test_supply as ts  # noqa: E402
import test_wall as w  # noqa: E402

OLD, NEW, SCANS, EXPLORE = (HERE / f"refit_{n}.json" for n in ("old", "new", "scans", "explore"))
S0 = ts.SHARE                                       # share of the lipid outside cells that the stain shows, in the fits
w.START.update(t_fill_d=(3.0, 24.5))
SUPPLY = {k: v for k, v in ts.SUPPLY.items() if k != "M1s"}      # M1b replaces M1s
RUNS = {" | ".join([s] + [x for x in (f, "M13r" if h else "", "" if r else "no M7f") if x]): g.Switches(**dict(rp.BASE, m7f=r), **a, **b, m13r=h)
        for (s, a), (f, b), h, r in itertools.product(SUPPLY.items(), ts.FILLER.items(), (False, True), (True, False))}


def fixed(sw):
    """Two growth rates of smooth muscle. With a filler the time to fill is held at 10 days: never more than 8 free parameters."""
    hold = dict(t_fill_d=10.0) if sw.m13e or sw.m12e else {}
    return {k: dict(v, **hold) for k, v in ts.KEYS.items()}


def res(s=S0):
    return lambda P, sw, stride=1, flat_wall=False: g.residuals_shares(P, sw, stride, flat_wall, s=s)


def work(job):
    kind, name = job
    if kind == "old":
        sw, rec = ts.RUNS[name], json.loads(ts.FITS.read_text())["runs"][name]
        names = [n for n in g.free_names(sw) if n not in next(iter(ts.KEYS.values()))]
        seeds = [{n: float(np.clip(r["params"][g.NAMES.index(n)], g.BOUNDS[n][0] * 1.01, g.BOUNDS[n][1] / 1.01)) for n in names} for r in rec.values()]
        fits = w.fit_run(sw, list(ts.KEYS.values()), n=60, res=ts.tr.res_fun(), extra=seeds)
        return name, {k: w.rec_of(P, o) for k, (P, o) in zip(ts.KEYS, fits)}
    sw = RUNS[name]
    fits = w.fit_run(sw, list(fixed(sw).values()), n=60, res=res())
    return name, {k: w.rec_of(P, o) for k, (P, o) in zip(ts.KEYS, fits)}


def refit(kind, jobs):
    path, runs = (OLD, ts.RUNS) if kind == "old" else (NEW, RUNS)
    out = json.loads(path.read_text()) if path.exists() else dict(columns=list(g.NAMES), key="smooth muscle growth per day", stained_share=S0, runs={})
    todo = [(kind, n) for n in runs if n not in out["runs"]]
    with Pool(jobs) as pool:
        for name, part in pool.imap_unordered(work, todo):
            out["runs"][name] = part
            path.write_text(json.dumps(out, indent=1))
            print(name, {k: v["objective"] for k, v in part.items()}, flush=True)


def z_scores(P, sw, s=S0, p0=None):
    return g.residuals_shares(P, sw, s=s, p0=p0)[0]


def read(P, sw, s=S0, p0=None):
    """Everything reported for one fit: the eight values in units of their error, the scored tests, a few values beside them."""
    v = rp.values(P, sw, s, p0)
    z = z_scores(P, sw, s, p0)
    b = g.run(P, sw, "ding", 56, (14, 56), only_ring=True, p0=p0)
    d = g.run(P, sw, "donners", 35, (35,), only_ring=True, p0=p0)
    v["lipid outside cells, share of the intima, day 14"] = float(b[14]["lipid_out"][0, 0] * np.ravel(b[14]["to_area"])[0] / b[14]["area"][0, 0])
    v["macrophage share, Donners, day 35"] = float(g.shares(d, 35, s)["mac"][0])
    v["foam cells from smooth muscle, day 28"] = float(g.foam_cells(g.run(P, sw, "ding", 28, (28,), only_ring=True, p0=p0), 28)[0])
    v["T25 filled, ApoE-/- on chow, day 42"] = float(g.run(P, sw, "vdt_chow", 42, (42,), only_ring=True, p0=p0)[42]["stenosis"][0, 0])
    v.update({f"{k} share, day 56": float(x[0]) for k, x in g.shares(b, 56, s).items()})
    v["matrix share, day 14"] = float(g.shares(b, 14, s)["matrix"][0])
    return dict(values=v, z=[float(x) for x in z], misfit=float((z ** 2).sum()), calibrated=bool((np.abs(z) <= 2).all()), tests=rp.verdicts(v))


def old_tests(P, sw):
    """The criteria of the sixth part, as they were written (docs/test-plan-0.3-supply.md)."""
    return {k: bool(x) for k, x in w.verdicts(ts.evaluate(P, sw)).items() if k in ts.SCORED}


def table():
    rec = json.loads(NEW.read_text())["runs"]
    jobs = [(n, k, rec[n][k]) for n in RUNS for k in rec[n]]
    return [dict(run=n, growth=k, recorded=r["objective"], P=np.array(r["params"])[None], sw=RUNS[n], **read(np.array(r["params"])[None], RUNS[n])) for n, k, r in jobs]


def choose(rows):
    return min(rows, key=lambda r: (-sum(r["tests"].values()), r["misfit"]))


TESTS = ("T1", "T2", "T22", "T24", "T28")


def line(r):
    return f"{r['misfit']:8.2f} {'yes' if r['calibrated'] else ' no'}  " + " ".join(f"{'+' if r['tests'][t] else '-':>4s}" for t in TESTS) + \
        f"   {r['values']['T1 filled, day 21']:.2f} {r['values']['T1 day three quarters full']:5.1f} {r['values']['T2 filled, day 35']:.2f} {r['values']['T28 filled, collar for one day, day 56']:.3f}"


CURVES = (2.0, 8.0, 12.0)                            # steepness of the endothelium's answer to shear; 4 is the default


def scans(sw):
    """name: (switches, values held beyond those of every fit, stained share). Section 1, point 8 of the results page."""
    out = {"best fit": (sw, {}, S0)}
    out.update({f"M14, space {m:g} times in a full vessel": (replace(sw, m14=m), {}, S0) for m in (1.4, 2.0)})
    out.update({f"s = {s:g}": (sw, {}, s) for s in (0.0, 0.3, 0.5, 1.0)})
    out.update({f"time to fill {d:g} days": (sw, dict(t_fill_d=d), S0) for d in (3.0, 10.0, 24.5)})
    out.update({f"share that binds {k:g}": (replace(sw, kept=k), {}, S0) for k in (0.25, 0.75)})
    out.update({f"free LDL stays {h:g} hours": (replace(sw, stay_h=h), {}, S0) for h in (1.3, 9.0)})
    out.update({f"lipid accumulates above {c:g} mg/dl": (replace(sw, threshold=c), {}, S0) for c in (300.0, 700.0)})
    return out


def scan_work(job):
    name, run, growth, row = job
    sw, hold, s = scans(RUNS[run])[name]
    fx = dict(fixed(RUNS[run])[growth], **hold)
    seed = {n: float(np.clip(row[g.NAMES.index(n)], g.BOUNDS[n][0] * 1.01, g.BOUNDS[n][1] / 1.01)) for n in g.free_names(sw) if n not in fx}
    (P, o), = w.fit_run(sw, [fx], n=60, res=res(s), extra=[seed])
    return name, w.rec_of(P, o)


def refit_scans(jobs):
    b = choose(table())
    out = dict(columns=list(g.NAMES), best=[b["run"], b["growth"]], scans={})
    with Pool(jobs) as pool:
        for name, r in pool.imap_unordered(scan_work, [(n, b["run"], b["growth"], b["P"][0]) for n in scans(b["sw"])]):
            out["scans"][name] = r
            SCANS.write_text(json.dumps(out, indent=1))
            print(f"{name:40s}{r['objective']:.3f}", flush=True)


def with_flow(P, sw, p0=None):
    """M6 and M6b need the whole vessel: the eight values, and how full it is for T1 and T2."""
    k = g.vessel()["ring"]
    z = g.residuals_shares(P, sw, p0=p0)[0]
    a = g.run(P, sw, "vdt", 56, tuple(range(1, 57)), p0=p0)
    fill = [float(a[d]["stenosis"][0, k]) for d in a]
    full = next((d for d, x in enumerate(fill, 1) if x >= rp.CLOSING), float("inf"))
    d35 = g.run(P, sw, "donners", 35, (35,), p0=p0)[35]["stenosis"][0, k]
    return dict(misfit=float((z ** 2).sum()), day21=fill[20], full=full, day35=float(d35), shear=float(a[42]["shear_rel"][0, k]))


# EXPLORATORY, decided after the 96 fits had been read: what makes T28 pass
GATES = (0.4, 0.5, 0.7)
AFTER = {n: sw for n, sw in ts.RUNS.items() if n.startswith("M1s")}
AFTER.update({f"{n} | gate {x:g}": replace(sw, gate_sites=x) for n, sw in RUNS.items() if sw.m13e and sw.m7f for x in GATES})


def explore_work(name):
    fits = w.fit_run(AFTER[name], list(fixed(AFTER[name]).values() if AFTER[name].m1b else ts.KEYS.values()), n=60, res=res())
    return name, {k: w.rec_of(P, o) for k, (P, o) in zip(ts.KEYS, fits)}


def refit_explore(jobs):
    with Pool(jobs) as pool:
        out = dict(columns=list(g.NAMES), key="smooth muscle growth per day", stained_share=S0, runs=dict(pool.map(explore_work, AFTER, chunksize=1)))
    EXPLORE.write_text(json.dumps(out, indent=1))


def report_explore():
    print("EXPLORATORY: decided after the 96 fits had been read. Filled at day 56 when the collar is removed on day 1, 2, 3, 4, 5, 7, 10, 14")
    rec, rows = json.loads(EXPLORE.read_text())["runs"], []
    for name, sw in AFTER.items():
        for k, r in rec[name].items():
            P = np.array(r["params"])[None]
            q = read(P, sw)
            x = [float(g.run(P, sw, "ding", 56, (56,), collar_until_d=d, only_ring=True)[56]["stenosis"][0, 0]) for d in (1, 2, 3, 4, 5, 7, 10, 14)]
            rows.append((name, k, q, x))
            print(f"   {name:34s}{k:>6s}{line(q)}   " + " ".join(f"{v:.2f}" for v in x))
    for label, pick in [("M1s", lambda n: n.startswith("M1s"))] + [(f"gate {x:g}", lambda n, x=x: n.endswith(f"gate {x:g}")) for x in GATES]:
        q = [r for r in rows if pick(r[0])]
        c = [r for r in q if r[2]["calibrated"]]
        print(f"   {label}: {len(q)} fits, {len(c)} calibrated, {sum(r[2]['tests']['T28'] for r in q)} pass T28, {sum(all(r[2]['tests'].values()) for r in c)} calibrated and pass all five; "
              f"calibrated, collar for 14 days: filled {min(r[3][-1] for r in c):.2f} to {max(r[3][-1] for r in c):.2f}; ApoE-/- on chow {min(r[2]['values']['T25 filled, ApoE-/- on chow, day 42'] for r in c):.2f} to {max(r[2]['values']['T25 filled, ApoE-/- on chow, day 42'] for r in c):.2f}")


def quick():
    """For GitHub: every new fit and scan gives its recorded misfit, and the best fit is read against the scored tests."""
    bad, n = [], 0
    for name, part in {**json.loads(NEW.read_text())["runs"], **json.loads(EXPLORE.read_text())["runs"]}.items():
        z = g.residuals_shares(np.array([r["params"] for r in part.values()]), {**RUNS, **AFTER}[name], s=S0)
        for (k, r), o in zip(part.items(), (z ** 2).sum(axis=1)):
            n += 1
            bad += [f"{name} ({k}): {o:.3f}, recorded {r['objective']:.3f}"] * int(abs(o - r["objective"]) > 0.01 * max(1.0, r["objective"]))
    rec = json.loads(SCANS.read_text())
    sw0 = RUNS[rec["best"][0]]
    for name, (sw, _, s) in scans(sw0).items():
        n += 1
        o, r = float((z_scores(np.array(rec["scans"][name]["params"])[None], sw, s) ** 2).sum()), rec["scans"][name]["objective"]
        bad += [f"{name}: {o:.3f}, recorded {r:.3f}"] * int(abs(o - r) > 0.01 * max(1.0, r))
    r = json.loads(NEW.read_text())["runs"][rec["best"][0]][rec["best"][1]]
    print("best fit, " + ", ".join(rec["best"]) + ": misfit, calibrated, T1 T2 T22 T24 T28, filled at day 21, day three quarters full, filled at day 35, T28")
    print(line(read(np.array(r["params"])[None], sw0)))
    print("\n".join(["FAIL: not reproduced"] + bad) if bad else f"all {n} recorded misfits of step 3 are reproduced (tests are reported, not enforced)")
    sys.exit(bool(bad))


def report():
    fails, out = [], {}

    def same(label, misfit, recorded):
        if abs(misfit - recorded) > 0.01 * max(1.0, recorded):
            fails.append(f"{label}: {misfit:.3f}, recorded {recorded:.3f}")

    # the old fits: what the repairs alone change, and the same fits made again
    old, base = json.loads(OLD.read_text()), json.loads(ts.FITS.read_text())["runs"]
    print("1. The 60 fits of the sixth part")
    change = {q: [] for q in ("intima14", "intima28", "out28", "mac28", "cells28")}
    for n, sw in ts.RUNS.items():
        P = np.array([r["params"] for r in base[n].values()])
        b = g.run(P, sw, "ding", 28, (14, 28), only_ring=True)
        k = float(np.ravel(b[28]["to_area"])[0])
        now = dict(intima14=b[14]["area"][:, 0], intima28=b[28]["area"][:, 0], out28=b[28]["lipid_out"][:, 0] * k, mac28=b[28]["mac"][:, 0] * k,
                   cells28=(b[28]["Q"] + b[28]["QS"])[:, 0] * k)
        for j, key in enumerate(base[n]):
            for q in change:
                change[q].append(float(now[q][j] / old["read_by_ecc1d88"][f"{n} ({key})"][q] - 1))
    for q, label in (("intima14", "intima, day 14"), ("intima28", "intima, day 28"), ("mac28", "macrophages, day 28"), ("cells28", "lipid in cells, day 28"), ("out28", "lipid outside cells, day 28")):
        x = np.array(change[q])
        print(f"   not refitted, {label:28s} median {np.median(x):+.0%} ({x.min():+.0%} to {x.max():+.0%}); below 10% in {(abs(x) < 0.1).sum()}, above 30% in {(abs(x) > 0.3).sum()}")
    rows = []
    for n, sw in ts.RUNS.items():
        for key, r in old["runs"][n].items():
            P = np.array(r["params"])[None]
            o, _ = ts.objective(P, sw)
            same(f"old targets, {n} ({key})", o, r["objective"])
            rows.append((n, key, base[n][key]["objective"], o, old_tests(P, sw), rp.verdicts(rp.values(P, sw))))
    print(f"   fitted again: misfit {min(r[3] for r in rows):.2f} to {max(r[3] for r in rows):.2f} (was {min(r[2] for r in rows):.2f} to {max(r[2] for r in rows):.2f}); lower in {sum(r[3] < r[2] - 0.005 for r in rows)}, higher in {sum(r[3] > r[2] + 0.005 for r in rows)}")
    b = min(rows, key=lambda r: r[3])
    print(f"   best: {b[0]} ({b[1]}), {b[3]:.2f}; was {min(rows, key=lambda r: r[2])[0]}")
    print("   old tests passed: " + ", ".join(f"{k} {sum(r[4][k] for r in rows)}" for k in ts.SCORED))
    print("   new tests passed: " + ", ".join(f"{k} {sum(r[5][k] for r in rows)}" for k in TESTS))
    out["old"] = [dict(run=r[0], growth=r[1], misfit_before=r[2], misfit=r[3], old_tests=r[4], tests=r[5]) for r in rows]

    # the new fits
    rows = table()
    for r in rows:
        same(f"{r['run']} ({r['growth']})", r["misfit"], r["recorded"])
        r["old_tests"] = old_tests(r["P"], r["sw"])
    V = "values"
    print("\n2. The 96 new fits: misfit (squares over errors, 8 values), calibrated, T1 T2 T22 T24 T28, filled at day 21, day three quarters full, filled at day 35, T28")
    for r in sorted(rows, key=lambda r: r["misfit"]):
        print(f"   {r['run']:32s}{r['growth']:>6s}{line(r)}")
    cal = [r for r in rows if r["calibrated"]]
    for label, s in (("all", rows), ("calibrated", cal), ("with M7f", [r for r in rows if r["sw"].m7f]), ("without M7f", [r for r in rows if not r["sw"].m7f]), ("with M13e and M7f", [r for r in rows if r["sw"].m13e and r["sw"].m7f])):
        print(f"   {label:18s}{len(s):3d} fits, {sum(r['calibrated'] for r in s):2d} calibrated; passed: " + ", ".join(f"{t} {sum(r['tests'][t] for r in s)}" for t in TESTS) +
              f"; all five {sum(all(r['tests'].values()) for r in s)}, four {sum(sum(r['tests'].values()) == 4 for r in s)}")
    print("   old tests, calibrated fits: " + ", ".join(f"{k} {sum(r['old_tests'][k] for r in cal)}" for k in ts.SCORED))
    for k in ("lipid outside cells, share of the intima, day 14", "T24 filled, normal mouse, day 14", "T24 filled, LDLr-/- on chow, day 42", "T25 filled, ApoE-/- on chow, day 42", "macrophage share, Donners, day 35",
              "foam cells from smooth muscle, day 28", "intima share, day 56", "mac share, day 56", "actin share, day 56", "lipid share, day 56", "matrix share, day 14", "matrix share, day 56", "T28 filled, collar for one day, day 56"):
        x = [r[V][k] for r in cal]
        print(f"   calibrated fits, {k}: {min(x):.3f} to {max(x):.3f}")

    print("\n3. Predictions")
    full = lambda r: r[V]["T1 day three quarters full"]  # noqa: E731
    none = [r for r in rows if not (r["sw"].m1p or r["sw"].m1h)]
    print(f"   P-03-56: three quarters by day 42 without M1h and M1p in {sum(full(r) <= 42 for r in none)} of {len(none)}")
    print(f"   P-03-57: intima at day 28 within 10% in {(np.abs(change['intima28']) < 0.1).sum()} of 60; lipid outside cells changed by more than 30% in {(np.abs(change['out28']) > 0.3).sum()}")
    lag = g.en.M0Params(lag_h=24.0, tau_on_h=24.0)
    d = [read(r["P"], r["sw"], p0=lag)[V]["share of intima, day 14"] / r[V]["share of intima, day 14"] - 1 for r in cal]
    print(f"   P-03-58: the old lag changes the intima at day 14 by {min(d):+.0%} to {max(d):+.0%} in {len(cal)} calibrated fits; below 10% in {sum(abs(x) < 0.1 for x in d)}")
    near = lambda r: 0.14 <= r[V]["share of mac, day 28"] <= 0.18  # noqa: E731
    print("   P-03-59: macrophages 14 to 18% at day 28 " + ", ".join(f"{lb} M7f in {sum(near(r) for r in rows if r['sw'].m7f == m)} of {sum(r['sw'].m7f == m for r in rows)}" for lb, m in (("with", True), ("without", False))))
    bad = [r for r in rows if not r["tests"]["T1"]]
    print(f"   P-03-60: T1 passed by {len(rows) - len(bad)} of {len(rows)}; of those that fail, {sum(full(r) > 42 for r in bad)} of {len(bad)} are not three quarters full by day 42")

    print("\n4. Scans of the best fit")
    b, rec = choose(rows), json.loads(SCANS.read_text())
    if rec["best"] != [b["run"], b["growth"]]:
        fails.append("the recorded scans belong to another fit")
    print(f"   best: {b['run']} ({b['growth']}): " + ", ".join(f"{n} {float(b['P'][0, g.NAMES.index(n)]):.4g}" for n in g.free_names(b["sw"])))
    print("   its eight values over their error: " + ", ".join(f"day {d} {k} {z:+.1f}" for (d, k), z in zip(g.SHARES, b["z"])))
    for k, x in b[V].items():
        print(f"      {k}: {x:.3g}")
    out["scans"] = {}
    for n, (sw, hold, s) in scans(b["sw"]).items():
        r = read(np.array(rec["scans"][n]["params"])[None], sw, s)
        same(n, r["misfit"], rec["scans"][n]["objective"])
        out["scans"][n] = r
        print(f"   {n:40s}{line(r)}  chow {r[V]['T25 filled, ApoE-/- on chow, day 42']:.2f}  T24 {r[V]['T24 filled, normal mouse, day 14']:.4f} {r[V]['T24 filled, LDLr-/- on chow, day 42']:.3f}")
    print("   read only:")
    for n, p0 in [("the old lag", lag)]:
        r = read(b["P"], b["sw"], p0=p0)
        out["scans"][n] = r
        print(f"   {n:40s}{line(r)}")
    # with flow as an input, shear upstream is the collar's throughout: the curve of the endothelium can only matter with M6 or M6b
    flow = [("M6", dict(m6=True), None), ("M6, M14 x2", dict(m6=True, m14=2.0), None), ("M6b", dict(m6b=True), None)]
    flow += [(f"{n}, endothelium of steepness {c:g}", kw, g.en.M0Params.curve(c)) for c in CURVES for n, kw in (("M6", dict(m6=True)), ("M6b", dict(m6b=True)))]
    for n, kw, p0 in flow:
        r = with_flow(b["P"], replace(b["sw"], **kw), p0)
        out["scans"][n] = r
        print(f"   {n:40s}misfit {r['misfit']:.2f}; filled {r['day21']:.2f} at day 21, three quarters on day {r['full']}, {r['day35']:.2f} at day 35 (Donners); shear on day 42 {r['shear']:.2f}")
    print("   T28 in the calibrated fits, filled at day 56: as fitted; smooth muscle does not divide; nor does M7f act")
    G = g.NAMES.index("g_smc")
    for r in cal:
        still = r["P"].copy()
        still[:, G] = 0.0
        x = [float(g.run(P, sw, "ding", 56, (56,), collar_until_d=1, only_ring=True)[56]["stenosis"][0, 0]) for P, sw in ((r["P"], r["sw"]), (still, r["sw"]), (still, replace(r["sw"], m7f=False)))]
        r["loops"] = x
        print(f"   {r['run']:28s}{r['growth']:>6s}  " + "  ".join(f"{v:.3f}" for v in x))
    out["new"] = [dict(run=r["run"], growth=r["growth"], misfit=r["misfit"], calibrated=r["calibrated"], z=r["z"], values=r[V], tests=r["tests"], old_tests=r["old_tests"]) for r in rows]
    path = HERE.parents[1] / "analysis/output/refit_tests.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, indent=1))
    if fails:
        print("\n".join(["FAIL: recorded fits not reproduced"] + fails))
        sys.exit(1)
    print("\nall recorded fits of step 3 are reproduced (the tests above are reported, not enforced)")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fit", choices=("old", "new"))
    ap.add_argument("--variants", action="store_true")
    ap.add_argument("--explore", choices=("fit", "read"), help="the exploratory fits on T28")
    ap.add_argument("--check", action="store_true", help="only that the recorded new fits are reproduced (short)")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    if a.fit:
        refit(a.fit, a.jobs)
    if a.variants:
        refit_scans(a.jobs)
    if a.explore == "fit":
        refit_explore(a.jobs)
    if a.explore:
        report_explore()
        return
    if a.check:
        quick()
    if a.fit or a.variants:
        return
    report()


if __name__ == "__main__":
    main()
