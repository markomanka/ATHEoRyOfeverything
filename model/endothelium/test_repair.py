"""Milestone 0.3: guards of the repairs (docs/repair-plan-0.3.md, section 2; fail the build) and the tests as they are
scored from now on (section 4; reported, not enforced).

    python model/endothelium/test_repair.py          # guards, then the scored tests on two examples
    python model/endothelium/test_repair.py --t28    # the report on T28 (half a minute)

The examples are not fits: the new fits are step 3 of the plan.
"""
import json
import sys
from dataclasses import replace
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import endothelium as en  # noqa: E402
import foam  # noqa: E402
import growth as g  # noqa: E402

S = g.Switches
NORMAL = g.Group(100.0, 0.0, True, apoe_ko=False)
LDLR_CHOW = g.Group(261.6, 0.0, True, apoe_ko=False)
CLOSING = 0.75                                     # a value counts while less than this share of the vessel is filled
BASE = dict(occlusion=True, f1_per_day=0.045, m1b=True, m11="d", m12=True, m13=True, m13d=True, m7f=True, m8=True, m8f=True)
fails = []


def check(cond, msg):
    print(("ok:   " if cond else "FAIL: ") + msg)
    if not cond:
        fails.append(msg)


def example(**kw):
    return g.params(**dict(dict(k_entry=2e-3, uptake=0.1, v_lipid=60.0, c7=3.0, g8_per_day=0.05, founders=30.0, smc_limit=8.0, k_mod=0.05,
                                k_matrix=200.0, k_break=0.023, smc_uptake=3.0, t_fill_d=10.0), **kw))


def old_best():
    """The best fit of the sixth part, as recorded (made at ecc1d88; read here, not refitted)."""
    import test_supply as ts
    name, key = ts.best()
    return ts.RUNS[name], np.array(json.loads(ts.FITS.read_text())["runs"][name][key]["params"])[None]


def middle_of_collar():
    v = g.vessel()
    inside = np.where(v["collared"] < v["R0"] * 0.75)[0]
    return int(inside[len(inside) // 2])


# ---------------------------------------------------------------- the scored tests (section 4)
def values(P, sw, s=0.15, p0=None):
    """Every number the scored tests and the calibration read."""
    kw = dict(only_ring=True, p0=p0)
    v = {}
    b = g.run(P, sw, "ding", 28, (14, 28), **kw)
    for d in (14, 28):
        v.update({f"share of {w}, day {d}": float(x[0]) for w, x in g.shares(b, d, s).items() if w != "matrix"})
    a = g.run(P, sw, "vdt", 42, tuple(range(1, 43)), **kw)
    fill = np.array([a[d]["stenosis"][0, 0] for d in range(1, 43)])
    v["T1 filled, day 21"] = float(fill[20])
    j = int(np.argmax(fill >= CLOSING)) if (fill >= CLOSING).any() else None
    before = fill[j - 1] if j else 0.0
    v["T1 day three quarters full"] = float("inf") if j is None else j + float((CLOSING - before) / (fill[j] - before))
    v["T2 filled, day 35"] = float(g.run(P, sw, "donners", 35, (35,), **kw)[35]["stenosis"][0, 0])
    w = g.run(P, sw, "ding", 28, (28,), p0=p0)
    st = g.stained_lipid(w, 28, s)[0] * np.ravel(w[28]["to_area"])
    v["T22 stained lipid inside over upstream"] = float(st[middle_of_collar()] / st[g.vessel()["ring"]])
    v["T24 filled, normal mouse, day 14"] = float(g.run(P, sw, NORMAL, 14, (14,), **kw)[14]["stenosis"][0, 0])
    v["T24 filled, LDLr-/- on chow, day 42"] = float(g.run(P, sw, LDLR_CHOW, 42, (42,), **kw)[42]["stenosis"][0, 0])
    v["T28 filled, collar for one day, day 56"] = float(g.run(P, sw, "ding", 56, (56,), collar_until_d=1, **kw)[56]["stenosis"][0, 0])
    return v


def verdicts(v):
    full = v["T1 day three quarters full"]
    return {"T1": 0.06 <= v["T1 filled, day 21"] <= 0.66 and 28 < full <= 42, "T2": v["T2 filled, day 35"] <= 0.83,
            "T22": v["T22 stained lipid inside over upstream"] <= 0.10,
            "T24": v["T24 filled, normal mouse, day 14"] < 0.01 and v["T24 filled, LDLr-/- on chow, day 42"] < 0.03,
            "T28": v["T28 filled, collar for one day, day 56"] < 0.03}


# ---------------------------------------------------------------- guards
def at_rest(C, sw=S(m1b=True), t_fill=3.0, days=400):
    q = example(k_entry=1e-12, uptake=0.0, founders=0.0, t_fill_d=t_fill)
    return g.run(q, sw, g.Group(C), days, (days,), only_ring=True)[days]


def guards():
    kw = dict(only_ring=True)
    sw = S(**BASE)
    print("Row 1, LDL binds to sites that fill (M1b)")
    share = {C: float((lambda r: r["bound"] / r["sites"])(at_rest(C))[0, 0]) for C in (100.0, 440.0, 1005.0)}
    check(all(abs(x / (C / (440 + C)) - 1) < 0.01 for C, x in share.items()), "at rest bound = sites x C / (440 + C): " +
          ", ".join(f"{x:.2f} at {C:.0f}" for C, x in share.items()))
    full = S(**BASE, m1h=True, m13r=True, m1p=True)
    r = g.run(example(), full, "ding", 70, tuple(range(1, 71)), **kw)
    check(all((r[d]["bound"] <= r[d]["sites"] * (1 + 1e-9)).all() for d in r), "bound LDL never exceeds the sites over 10 weeks, lesion and matrix included")
    sham = g.run(example(), sw, "ding", 42, (42,), collar=False, **kw)[42]
    check(sham["sites"][0, 0] == 0 and sham["bound"][0, 0] == 0 and sham["L"][0, 0] > 0, "no low shear, no sites: nothing binds, free LDL passes")
    hi, lo = (g.run(example(uptake=0.0), sw, "ding", 20, (20,), collar=c, **kw)[20]["ldl_in"][0, 0] for c in (True, False))
    check(abs(hi / lo - 1) < 1e-12, "entry of LDL does not depend on shear")
    day = {}
    for t in (3.0, 10.0, 24.5):
        # sites at their full number from the start: relaxation of the bound pool alone
        k_out, k_off, k_on, N = (float(x) for x in g.binding(t))
        p, F, B, h = g.ldl.M1Params(), 0.0, 0.0, 0
        end = N * g.LEWIS_C / (440 + g.LEWIS_C)
        while B < (1 - np.exp(-1)) * end and h < 1e5:
            F = (F + p.rate_per_h * g.LEWIS_C / p.c_star + k_off * B) / (1 + k_out + k_on * (N - B))
            B += k_on * (N - B) * F - k_off * B
            h += 1
        day[t] = h / 24
    check(all(0.8 < d / t < 1.6 for t, d in day.items()), "the time to fill means what it says: " + ", ".join(f"{t:g} d gives {d:.1f}" for t, d in day.items()))
    eats = [g.run(example(uptake=u), sw, "ding", 28, (28,), **kw)[28]["bound"][0, 0] for u in (0.0, 0.1)]
    check(eats[1] < eats[0], f"cells that take up LDL free the sites (bound {eats[0]:.2f} without uptake, {eats[1]:.2f} with)")
    for bad in (dict(m1r=True), dict(m1s=True)):
        try:
            g.run(example(), S(m1b=True, **bad), "ding", 1)
            check(False, f"M1b refuses {bad}")
        except ValueError:
            pass

    osw, oP = old_best()
    print("Row 2, LDL is conserved")
    for name, P, w in (("one pool, best fit of the sixth part", oP, osw), ("two pools", example(), full)):
        x = g.run(P, w, "ding", 56, (14, 28, 56), **kw)
        off = max(abs(float(((x[d]["ldl_start"] + x[d]["ldl_in"] - x[d]["ldl_out"] - x[d]["lipid"]) / x[d]["ldl_in"])[0, 0])) for d in x)
        check(off < 1e-3, f"{name}: entered = left + held, to {off:.0e}")

    print("Rows 3 and 12, the result does not depend on the step: 1 hour against 15 minutes")
    for name, P, w in (("best fit of the sixth part", oP, osw), ("M1b", example(), full)):
        a, b = values(P, w), values(P, w, p0=en.M0Params(dt_h=0.25))
        # shares of an empty wall are compared in absolute terms: 0.0002 of the vessel
        off = {k: 0.0 if a[k] == b[k] or abs(a[k] - b[k]) < 2e-4 else abs(a[k] / b[k] - 1) for k in a}
        k = max(off, key=off.get)
        check(off[k] <= 0.02, f"{name}: every calibrated and scored value within 2%; largest difference {off[k]:.1%} ({k})")
        late = [g.run(P, w, "ding", 42, (42,), p0=q, **kw)[42] for q in (None, en.M0Params(dt_h=0.25))]
        part = {n: float(late[0][n][0, 0] / late[1][n][0, 0]) for n in ("Q", "QS", "lipid_out")}
        check(all(abs(x - 1) < 0.03 for x in part.values()), f"{name}: the split of lipid at day 42 too ({', '.join(f'{n} x{x:.3f}' for n, x in part.items())})")

    print("Row 4, once closed, closed")
    P = example(c7=30.0, k_entry=1e-2, g8_per_day=0.09, founders=300.0, smc_limit=20.0)
    x = g.run(P, full, "ding", 70, tuple(d / 24 for d in range(24, 70 * 24 + 1, 1)), **kw)
    days = sorted(x)
    shut = [d for d in days if x[d]["closed"][0, 0]]
    check(bool(shut) and shut == days[days.index(shut[0]):], f"closes on day {shut[0]:.1f} and is closed in every later hour" if shut else "the example closes")
    if shut:
        u, z = x[shut[0]], x[days[-1]]
        check(all(u[k][0, 0] == z[k][0, 0] for k in ("entered", "divided", "ldl_in")) and z["died"][0, 0] > u["died"][0, 0],
              "after closure no cell or LDL enters and none divides; cells go on dying")

    print("Rows 5 and 6, the endothelium answers without a lag")
    p = en.M0Params()
    a, c = np.zeros(1), np.zeros(1)
    seen = {}
    for h in range(1, 169):
        a, c = en.follow(a, c, en.target(np.full(1, 0.38), p), p)
        seen[h / 24] = float(a[0])
    check(abs(seen[2] - 0.46) < 0.02 and abs(seen[7] - 0.72) < 0.02, f"MCP-1 {seen[2]:.2f} at day 2 and {seen[7]:.2f} at day 7 (0.46 and 0.72, Ding 2010)")

    print("Row 7, division of macrophages is bounded")
    check(g.BOUNDS["g8_per_day"][1] == 0.09, "at most 0.09 per day in every fit")
    P, _ = g.fit(S(m8=True), [dict(uptake=0.0)], iterations=3)[0]
    check(P[g.NAMES.index("g8_per_day")] <= 0.09 + 1e-12, f"a fit that would like more stops at {P[g.NAMES.index('g8_per_day')]:.3f}")

    print("Row 8, monocytosis in ApoE-/- mice only")
    q = example()
    same = [g.run(q, S(m9=m), "vdt_ldlr", 28, (28,), **kw)[28]["entered"][0, 0] for m in (False, True)]
    more = [g.run(q, S(m9=m), "vdt", 28, (28,), **kw)[28]["entered"][0, 0] for m in (False, True)]
    check(same[0] == same[1] and more[1] > 1.2 * more[0], f"M9 leaves LDLr-/- unchanged and raises entry {more[1] / more[0]:.2f} times in ApoE-/-")

    print("Row 9, shear upstream is an input")
    w = g.run(example(), sw, "ding", 42, (1, 42))
    k = g.vessel()["ring"]
    check(w[1]["shear_rel"][0, k] == w[42]["shear_rel"][0, k] and abs(w[42]["shear_rel"][0, k] / 0.38 - 1) < 0.01 and w[42]["stenosis"][0, k] > 0.3,
          f"0.38 on day 1 and on day 42, with {w[42]['stenosis'][0, k]:.0%} of the vessel filled (M6 and M6b off)")

    print("Row 10, the vessel widens with the lesion (M14)")
    off, two = (g.run(example(), replace(sw, m14=m), "ding", 56, (28, 56), **kw) for m in (1.0, 2.0))
    lam = np.pi * (g.vessel()["collared"][k] + 1.0) ** 2
    check(off[56]["lamina"][0, 0] == lam, "off: the space inside the lamina does not move")
    f = two[56]["stenosis"][0, 0]
    check(abs(two[56]["lamina"][0, 0] / lam - (1 + f)) < 1e-9 and abs(two[56]["area"][0, 0] / two[56]["lamina"][0, 0] - f) < 1e-9,
          f"x2: {two[56]['lamina'][0, 0] / lam:.2f} times as wide when {f:.0%} full")
    i = middle_of_collar()
    w = g.run(example(), replace(sw, m14=2.0), "ding", 42, (42,))[42]
    check(abs(w["lamina"][0, i] / (np.pi * (g.vessel()["collared"][i] + 1.0) ** 2) - 1) < 1e-12, "inside the collar it does not")
    m6 = [g.run(example(), replace(sw, m6=True, m14=m), "ding", 28, (28,))[28]["shear_rel"][0, k] for m in (1.0, 2.0)]
    check(m6[1] < m6[0], "with M6, a vessel that widens keeps a lower shear")

    print("Row 11, the fits aim at shares, weighted by their error")
    g.print_weights()
    b = g.run(example(), sw, "ding", 28, (14, 28), **kw)
    x = g.residuals_shares(example(), sw)[0]
    h = b[28]["area"][0, 0] / b[28]["lamina"][0, 0]
    check(x.shape == (8,) and abs(x[4] - np.log(h / 0.51) / 0.10) < 1e-12, "eight values; the intima at day 28 is read as a share of the space inside the lamina")
    try:
        many = S(**dict(BASE, m13e=True, m12e=True))
        g.fit(many, [dict(uptake=0.1, smc_uptake=3.0)], residuals=g.residuals_shares, starts=[{n: float(np.sqrt(np.prod(g.BOUNDS[n]))) for n in g.free_names(many)}], iterations=1)
        check(False, "a fit with more parameters than values is refused")
    except ValueError as e:
        check("free parameters for 8 values" in str(e), f"a fit with more parameters than values is refused ({str(e).split(':')[0]})")

    print("Row 14, smaller repairs")
    P, _ = g.fit(S(**dict(BASE, m12e=True)), [dict(uptake=0.1, smc_uptake=3.0, c7=3.0, g8_per_day=0.05, founders=30.0, smc_limit=8.0, k_mod=0.05, k_matrix=200.0, t_fill_d=10.0)],
                 residuals=lambda Q, w, *a, **k: seen_w(Q, w), starts=[dict(k_entry=2e-3, v_lipid=60.0, w_early=1.0)], iterations=2)[0]
    check(max(SEEN) <= 1.0, f"the fit never tries a share of founders above 1 (largest tried {max(SEEN):.4f})")
    w = S(**dict(BASE, m12a=True))
    r = g.run(example(), w, "ding", 28, (28,), **kw)[28]
    c, n = r["C"][0, 0], (r["C"] + r["S"])[0, 0]
    check(abs(r["actin"][0, 0] - (c * 2000.0 + r["QS"][0, 0] * c / n)) < 1e-9 and r["QS"][0, 0] > 0, "M12a: lipid in cells with actin counts with those cells")
    fake = {1: dict(X=np.ones((1, 1)), S=3 * np.ones((1, 1)), Q=np.full((1, 1), 3000.0), QS=np.full((1, 1), 900.0))}
    check(abs(g.foam_cells(fake, 1)[0] - 0.75) < 1e-12, "T17 counts cells: 3 smooth muscle cells to 1 macrophage is 75%, though they hold 23% of the lipid")

    print("Row 15, each group at the cholesterol of its paper")
    g.print_groups()
    check(g.GROUPS["donners"].cholesterol == 813.0, "Donners 2005 at 813 mg/dl")


SEEN = [0.0]


def seen_w(P, sw):
    SEEN.append(float(P[:, g.NAMES.index("w_early")].max()))
    return g.residuals_shares(P, sw)


def t28_report():
    """What docs/repairs-0.3.md, section 4, says about T28. Exploratory: no fit, no result."""
    import test_supply as ts
    osw, oP = old_best()
    B = S(**BASE)
    both = replace(B, m1h=True, m1p=True)
    i, lag = g.NAMES.index, en.M0Params(lag_h=24.0, tau_on_h=24.0)

    def filled(P, sw, days=1.0, **kw):
        return float(g.run(P, sw, "ding", 56, (56,), collar_until_d=days, only_ring=True, **kw)[56]["stenosis"][0, 0])

    def put(P, **kw):
        P = np.array(P)
        for n, v in kw.items():
            P[:, i(n)] = v
        return P

    for name, P, sw in (("A, best fit of the sixth part, not refitted", oP, osw), ("B, M1b with M1h and M1p, example values", example(), both)):
        for until in (1.0, None):
            print(f"{name}; collar {'for one day' if until else 'kept'}\n   day filled  macrophages  smooth muscle (per 640 um2); shares of the intima: macrophages, smooth muscle, matrix")
            b = g.run(P, sw, "ding", 56, (1, 7, 14, 21, 28, 42, 56), collar_until_d=until, only_ring=True)
            for d, r in b.items():
                q = {k: float(r[k][0, 0] * np.ravel(r["to_area"])[0] / r["area"][0, 0]) for k in ("mac", "actin", "smc_changed", "matrix")}
                print(f"   {d:3d} {r['stenosis'][0, 0]:6.3f} {r['count'][0, 0]:12.4f} {(r['C'] + r['S'])[0, 0]:14.4f}        {q['mac']:.2f}, {q['actin'] + q['smc_changed']:.2f}, {q['matrix']:.2f}")
        print("   filled at day 56, by hours of collar: " + ", ".join(f"{h}: {filled(P, sw, h / 24):.3f}" for h in (1, 6, 12, 24, 48)))
        print("   by growth rate of smooth muscle per day: " + ", ".join(f"{x}: {filled(put(P, g_smc=x), sw):.3f}" for x in (0.0, 0.03, 0.06, 0.1, 0.14, 0.217)))
        print("   by founders: " + ", ".join(f"x{x}: {filled(put(P, founders=P[0, i('founders')] * x), sw):.3f}" for x in (0.001, 0.01, 0.1, 1)))
        print("   by time constant of return, hours: " + ", ".join(f"{h}: {filled(P, sw, p0=en.M0Params(tau_off_h=h)):.3f}" for h in (1.0, 12.0, 96.0)) + f"; with the old lag: {filled(P, sw, p0=lag):.3f}")
    print("Which loop, filled at day 56: all on; smooth muscle does not divide; nor does M7f act")
    for name, sw in (("M1b", B), ("M1b, M1p", replace(B, m1p=True)), ("M1b, M1h", replace(B, m1h=True)), ("M1b, M1h, M1p", both)):
        print(f"   {name:14s} {filled(example(), sw):.3f}, {filled(example(g_smc=0.0), sw):.3f}, {filled(example(g_smc=0.0), replace(sw, m7f=False)):.3f}")
    fits, tally = json.loads(ts.FITS.read_text())["runs"], {}
    for n, sw in ts.RUNS.items():
        for rec in fits[n].values():
            P, t = np.array(rec["params"])[None], tally.setdefault(n.split(" | ")[0], [0, 0, 0])
            tally[n.split(" | ")[0]] = [t[0] + 1, t[1] + (filled(P, sw) < 0.03), t[2] + (filled(P, sw, p0=lag) < 0.03)]
    print("Recorded fits of the sixth part, not refitted: " + "; ".join(f"{k}: {a} of {n} pass, {b} with the old lag" for k, (n, a, b) in tally.items()))


def main():
    if "--t28" in sys.argv:
        t28_report()
        return
    guards()
    osw, oP = old_best()
    cases = {"best fit of the sixth part, not refitted": (osw, oP), "M1b, example values, not a fit": (S(**BASE, m1h=True, m1p=True), example())}
    print("\nThe scored tests, read on two examples. NOT RESULTS: the new fits are step 3 of docs/repair-plan-0.3.md")
    for n, (sw, P) in cases.items():
        v = values(P, sw)
        print(f"  {n}: " + ", ".join(f"{k} {'+' if x else '-'}" for k, x in verdicts(v).items()))
        for k, x in v.items():
            print(f"      {k}: {x:.3g}")
    if fails:
        print(f"{len(fails)} guard(s) failed")
        sys.exit(1)
    print("all guards of the repairs passed (the tests above are reported, not enforced)")


if __name__ == "__main__":
    main()
