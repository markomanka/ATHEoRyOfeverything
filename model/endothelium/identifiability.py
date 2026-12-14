"""What the calibration data pin down in switches M0 and M1.

    python model/endothelium/identifiability.py            # report
    python model/endothelium/identifiability.py --check    # report, and fail if a check fails

The calibration data of M1 are outcomes (lesion or none), so they give
inequalities, not a likelihood. This script therefore does three things
instead of fitting:

1. M1. Samples parameter sets from a declared prior box and keeps those that
   reproduce every calibration outcome (the admissible set). The steady-state
   entry load is computed in closed form from the shear and permeability of
   each ring, checked against ldl.run(). For the admissible set it reports
   which parameters and combinations the data bound, whether each test holds
   over the whole set (robust) or only part of it (fragile), and on which
   untried experiments the admissible sets disagree most.
2. M1 rate. Lesion outcomes do not depend on the rate; only the one-day collar
   test does. A bisection finds the lowest rate that passes it.
3. M0. Two calibration values (MCP-1 share at days 2 and 7) and one inequality
   (none at day 1). The rank of the sensitivity matrix shows how many
   parameter combinations they can fix; two families of parameter sets that
   fit equally well are traced, with the measurements that would separate them.

Prior box (ASSUMPTION; results are conditional on it): c_star log-uniform
1000 to 10,000 mg/dl, perm_collar 1 to 6, residence_exponent 0 to 1;
M0: s_half 0.39 to 0.99, steepness 1 to 12, ccl2_scale at most 1.
See docs/identifiability.md for the reading of the results.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import endothelium as en  # noqa: E402
import ldl  # noqa: E402

ROOT = HERE.parents[1]
fails = []


def check(cond, msg):
    print(("ok:   " if cond else "FAIL: ") + msg)
    if not cond:
        fails.append(msg)


# ------------------------------------------------------------------ M1 setup
def geometry(experiment):
    """Relative shear of each ring with the device on, and the region masks."""
    prm, z, radius_collared = ldl.healthy_vessel()
    R0 = prm.lumen_radius
    surf = en.build_surface(z, np.full(z.shape, R0))
    collared = np.interp(surf.z_um, z, radius_collared)
    exp = en.EXPERIMENTS[experiment]
    s = en.relative_shear(collared if exp.constricted else np.full_like(collared, R0), exp.flow_factor, R0)
    c0, c1 = prm.collar_start, prm.collar_start + prm.collar_length
    regions = {"upstream": (surf.z_um > 1000) & (surf.z_um < 2500),
               "inside": (surf.z_um > c0 + 500) & (surf.z_um < c1 - 500),
               "downstream": surf.z_um > c1 + 300}
    return s, regions


P1 = ldl.M1Params()
EXPS = ("constrictive_collar", "sham", "non_constrictive_collar")
GEO = {e: geometry(e) for e in EXPS}


def factor(experiment, region, perm, k):
    """Mean over the rings of a region of (1 + (perm - 1) q) * s^-k at steady state.
    perm and k may be arrays (one value per sample)."""
    s, regions = GEO[experiment]
    s = s[regions[region]]
    q = ldl.permeability_target(s, P1)
    perm, k = np.atleast_1d(perm)[:, None], np.atleast_1d(k)[:, None]
    return ((1.0 + (perm - 1.0) * q[None, :]) * np.clip(s, 0.05, None)[None, :] ** (-k)).mean(axis=1)


def phi(experiment, region, C, c_star, perm, k):
    return factor(experiment, region, perm, k) * C / np.atleast_1d(c_star)


# Adhesion does not depend on M1 parameters while M2c is off: take it from one run.
ADH = {}
for e in EXPS:
    r, _, _ = ldl.run("apoe_western", e, 42)
    ADH[e] = {reg: v["adhesion"] for reg, v in r.items()}


def shortcut_matches(group, experiment, p):
    r, _, _ = ldl.run(group, experiment, 42, p)
    C = ldl.GROUPS[group]["cholesterol"]
    out = []
    for reg in ("upstream", "inside"):
        f = phi(experiment, reg, C, p.c_star, p.perm_collar, p.residence_exponent)[0]
        out.append(abs(f - r[reg]["phi"]) < 1e-6 * max(1.0, f))
    return all(out)


def admissible(c_star, perm, k):
    """True where every calibration outcome of test_ldl.py is reproduced."""
    ok = np.ones(np.size(c_star), bool)
    for g, obs in ldl.GROUPS.items():
        C = obs["cholesterol"]
        up = (phi("constrictive_collar", "upstream", C, c_star, perm, k) > 1) & (ADH["constrictive_collar"]["upstream"] > 0.5)
        ok &= up == obs["lesion"]
    for g in ("apoe_western", "ldlr_western"):
        C = ldl.GROUPS[g]["cholesterol"]
        for e in ("sham", "non_constrictive_collar"):
            for reg in ("upstream", "inside", "downstream"):
                ok &= phi(e, reg, C, c_star, perm, k) <= 1
    return ok


def m1_report(n, seed):
    rng = np.random.default_rng(seed)
    c_star = np.exp(rng.uniform(np.log(1000), np.log(10000), n))
    perm = rng.uniform(1.0, 6.0, n)
    k = rng.uniform(0.0, 1.0, n)
    ok = admissible(c_star, perm, k)
    c, pm, kk = c_star[ok], perm[ok], k[ok]
    up = factor("constrictive_collar", "upstream", pm, kk)
    c_th = c / up                         # plasma level at which a lesion starts upstream
    G = {g: v["cholesterol"] for g, v in ldl.GROUPS.items()}

    def ph(exp, reg, C):
        return phi(exp, reg, C, c, pm, kk)

    res = {"samples": n, "admissible": int(ok.sum()), "admissible_share": float(ok.mean())}
    res["bounds"] = {
        "c_star_mg_dl": [float(c.min()), float(c.max())],
        "perm_collar": [float(pm.min()), float(pm.max())],
        "residence_exponent": [float(kk.min()), float(kk.max())],
        "lesion_threshold_upstream_mg_dl": [float(c_th.min()), float(c_th.max())],
    }
    # Tests over the admissible set: robust if they hold everywhere, fragile if only in part
    inside_apoe = ph("constrictive_collar", "inside", G["apoe_western"]) > 1
    inside_wt = ph("constrictive_collar", "inside", G["wild_type_western"]) <= 1
    ratio = (ph("constrictive_collar", "upstream", G["apoe_chow"]) - 1) / (ph("constrictive_collar", "upstream", G["apoe_western"]) - 1)
    geno = (ph("constrictive_collar", "upstream", G["ldlr_western"]) - 1) / (ph("constrictive_collar", "upstream", G["apoe_western"]) - 1)
    res["tests"] = {
        "lipid_inside_collar_apoe_western": float(inside_apoe.mean()),
        "no_lipid_inside_collar_wild_type": float(inside_wt.mean()),
        "chow_against_western_ratio_0.1_to_0.7": float(((ratio > 0.1) & (ratio < 0.7)).mean()),
        "chow_against_western_ratio_range": [float(ratio.min()), float(ratio.max())],
        "known_failure_genotype_ratio_range": [float(geno.min()), float(geno.max())],
    }
    # Untried experiments: share of admissible sets that predict the outcome
    d = []
    for C in (350, 450, 550, 650):
        f = float((ph("constrictive_collar", "upstream", C) > 1).mean())
        d.append(("constrictive collar, plasma cholesterol %d mg/dl: lesion upstream" % C, f))
    for C in (731.0, 1281.2):
        f = float((ph("constrictive_collar", "inside", C) > 1).mean())
        d.append(("constrictive collar, %.0f mg/dl: lipid accumulating inside the collar" % C, f))
    for C in (1500, 2500, 4000):
        f = float((ph("sham", "upstream", C) > 1).mean())
        d.append(("no collar, %d mg/dl: lipid accumulating (prior-limited above)" % C, f))
    res["discriminating"] = sorted(
        [{"experiment": e, "share_predicting_yes": f, "disagreement": 2 * min(f, 1 - f)} for e, f in d],
        key=lambda x: -x["disagreement"])
    res["default_admissible"] = bool(admissible(P1.c_star, P1.perm_collar, P1.residence_exponent)[0])
    res["correlations"] = {
        "perm_collar_vs_residence_exponent": float(np.corrcoef(pm, kk)[0, 1]),
        "c_star_vs_perm_collar": float(np.corrcoef(np.log(c), pm)[0, 1]),
    }
    return res


def one_day_passes(rate):
    p = ldl.M1Params(rate_per_h=rate)
    r, _, _ = ldl.run("apoe_western", "collar_one_day", 56, p)
    return (not r["upstream"]["lesion_predicted"]) and abs(r["upstream"]["relative_to_healthy"] - 1) < 0.01


def m1_rate():
    lo, hi = 1e-4, P1.rate_per_h
    if not one_day_passes(hi):
        return {"lowest_rate_per_h": None, "note": "default rate fails the one-day test"}
    # the search below runs only if the test fails at the slowest rate
    if one_day_passes(lo):
        return {"lowest_rate_per_h": lo, "note": "passes at the lower end of the search"}
    for _ in range(12):
        mid = np.sqrt(lo * hi)
        lo, hi = (lo, mid) if one_day_passes(mid) else (mid, hi)
    return {"lowest_rate_per_h": float(hi), "default_rate_per_h": P1.rate_per_h,
            "upper_bound": "none from the data", "note": "bounded below"}


# ------------------------------------------------------------------ M0
def upstream_targets(p):
    s, regions = GEO["constrictive_collar"]
    return en.target(s[regions["upstream"]], p)


def mcp_share(days, p):
    """MCP-1 positive share upstream at the given days, for a constrictive collar."""
    A = upstream_targets(p)
    a, clock = np.zeros_like(A), np.zeros_like(A)
    want = {int(round(d * 24)): d for d in days}
    out = {}
    for h in range(1, max(want) + 1):
        a, clock = en.follow(a, clock, A, p)
        if h in want:
            out[want[h]] = float(p.ccl2_scale * a.mean())
    return out


DING = {1: 0.0, 2: 0.46, 7: 0.72}


def fits(p):
    m = mcp_share((1, 2, 7), p)
    return m[1] < 0.01 and abs(m[2] - 0.46) < 0.03 and abs(m[7] - 0.72) < 0.03, m


def tau_for(lag, p0):
    """tau_on that gives 46% at day 2 for this lag, by bisection; None if none does."""
    lo, hi = 0.5, 400.0
    f = lambda t: mcp_share((2,), en.M0Params(**{**p0.__dict__, "lag_h": lag, "tau_on_h": t}))[2] - 0.46  # noqa: E731
    if f(lo) < 0 or f(hi) > 0:
        return None
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return 0.5 * (lo + hi)


def m0_report(seed):
    p0 = en.M0Params()
    res = {}
    ok, m = fits(p0)
    res["default_fit"] = {"fits": ok, "mcp1_share": m}
    # Sensitivity of the two calibration values to five parameters (log scale, 10% secant steps)
    names = ["lag_h", "tau_on_h", "ccl2_scale", "s_half", "steepness"]
    base = mcp_share((2, 7), p0)
    J = []
    for nm in names:
        col = []
        for sgn in (+1, -1):
            q = en.M0Params(**{**p0.__dict__, nm: getattr(p0, nm) * (1 + 0.1 * sgn)})
            col.append(mcp_share((2, 7), q))
        J.append([(col[0][d] - col[1][d]) / (2 * 0.1) / 0.03 for d in (2, 7)])  # per log-unit, in units of the tolerance
    J = np.array(J).T
    sv = np.linalg.svd(J, compute_uv=False)
    res["sensitivity"] = {"parameters": names, "observations": ["MCP-1 day 2", "MCP-1 day 7"],
                          "singular_values": [float(x) for x in sv],
                          "rank": int((sv > 1e-6 * sv.max()).sum()), "free_directions": len(names) - int((sv > 1e-6 * sv.max()).sum()),
                          "base": base}
    # Family 1: lag against tau_on
    fam = []
    for lag in np.arange(0.0, 48.0, 2.0):
        t = tau_for(lag, p0)
        if t is None:
            continue
        q = en.M0Params(**{**p0.__dict__, "lag_h": float(lag), "tau_on_h": t})
        ok, m = fits(q)
        if ok:
            pred = mcp_share((1.25, 1.5, 1.75), q)
            fam.append({"lag_h": float(lag), "tau_on_h": round(t, 2),
                        "mcp1_30h": round(pred[1.25], 3), "mcp1_36h": round(pred[1.5], 3), "mcp1_42h": round(pred[1.75], 3)})
    res["lag_tau_family"] = fam
    # Family 2: shape of the shear response with the same plateau upstream
    rng = np.random.default_rng(seed)
    plateau = p0.ccl2_scale * upstream_targets(p0).mean()
    rows = []
    for _ in range(4000):
        sh, n = rng.uniform(0.39, 0.99), rng.uniform(1.0, 12.0)
        q = en.M0Params(**{**p0.__dict__, "s_half": sh, "steepness": n, "ccl2_scale": 1.0})
        A = upstream_targets(q).mean()
        scale = plateau / A if A > 0 else np.inf
        if scale > 1.0:
            continue                       # would need more than 100% of cells positive
        q.ccl2_scale = scale
        rows.append([sh, n, scale] + [scale * float(en.target(x, q)) for x in (0.5, 0.6, 0.7, 0.8, 0.9)])
    rows = np.array(rows)
    res["shear_curve_family"] = {
        "admissible": int(len(rows)), "plateau_upstream": float(plateau),
        "s_half": [float(rows[:, 0].min()), float(rows[:, 0].max())],
        "steepness": [float(rows[:, 1].min()), float(rows[:, 1].max())],
        "ccl2_scale": [float(rows[:, 2].min()), float(rows[:, 2].max())],
        "plateau_at_relative_shear": {str(x): [float(rows[:, 3 + i].min()), float(rows[:, 3 + i].max())]
                                      for i, x in enumerate((0.5, 0.6, 0.7, 0.8, 0.9))},
    }
    return res


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="exit with an error if a check fails")
    ap.add_argument("--samples", type=int, default=20000)
    ap.add_argument("--seed", type=int, default=20261214)
    ap.add_argument("--out", default=str(ROOT / "analysis/output/identifiability_m0_m1.json"))
    a = ap.parse_args()

    print("M1: closed-form entry load against ldl.run()")
    check(shortcut_matches("apoe_western", "constrictive_collar", P1), "default parameters")
    check(shortcut_matches("ldlr_chow", "constrictive_collar", ldl.M1Params(c_star=4000, perm_collar=5.0, residence_exponent=0.8)),
          "another parameter set (c_star 4000, perm 5, exponent 0.8)")
    check(shortcut_matches("apoe_western", "sham", ldl.M1Params(c_star=1300, perm_collar=1.2, residence_exponent=0.1)),
          "sham, c_star 1300")

    m1 = m1_report(a.samples, a.seed)
    b = m1["bounds"]
    print(f"\nM1: {m1['admissible']} of {m1['samples']} sampled sets reproduce all calibration outcomes")
    check(m1["default_admissible"], "default parameters are in the admissible set")
    check(b["c_star_mg_dl"][0] > 1281.2, f"c_star bounded below at {b['c_star_mg_dl'][0]:.0f} (data: above 1281); "
          f"upper end {b['c_star_mg_dl'][1]:.0f} is the prior's")
    lt = b["lesion_threshold_upstream_mg_dl"]
    check(261.6 < lt[0] and lt[1] < 731.0, f"lesion threshold upstream {lt[0]:.0f} to {lt[1]:.0f} mg/dl (data: 262 to 731)")
    print(f"note: perm_collar spans {b['perm_collar'][0]:.2f} to {b['perm_collar'][1]:.2f} and the residence exponent "
          f"{b['residence_exponent'][0]:.2f} to {b['residence_exponent'][1]:.2f}: the data do not separate them")
    t = m1["tests"]
    for name in ("lipid_inside_collar_apoe_western", "no_lipid_inside_collar_wild_type", "chow_against_western_ratio_0.1_to_0.7"):
        kind = "robust" if t[name] == 1.0 else ("fragile" if t[name] > 0 else "fails everywhere")
        print(f"note: test {name}: holds in {100 * t[name]:.0f}% of the admissible set ({kind})")
    g = t["known_failure_genotype_ratio_range"]
    check(g[0] > 1.0, f"known failure is structural: LDLr-/- gets {g[0]:.2f} to {g[1]:.2f} times the excess entry of "
          "ApoE-/- in every admissible set (observed lesion 0.4 times)")
    print("\nM1: untried experiments, most discriminating first (share of admissible sets predicting yes)")
    for d in m1["discriminating"]:
        print(f"  {d['disagreement']:.2f}  {100 * d['share_predicting_yes']:5.1f}%  {d['experiment']}")

    print("\nM1 rate: lesion outcomes do not depend on it; only the one-day collar test could bound it")
    m1r = m1_rate()
    if m1r["note"] == "passes at the lower end of the search":
        print(f"note: the one-day test passes at every rate down to {m1r['lowest_rate_per_h']:g} per hour: within one day "
              "the lag keeps permeability at rest, so content never moves. The rate is not constrained by any data")
    else:
        print(f"note: lowest rate passing the one-day test {m1r['lowest_rate_per_h']:.4f} per hour "
              f"(default {P1.rate_per_h}); no upper bound from the data")

    print("\nM0")
    m0 = m0_report(a.seed)
    check(m0["default_fit"]["fits"], f"default parameters fit Ding 2010: {m0['default_fit']['mcp1_share']}")
    sv = m0["sensitivity"]
    check(sv["rank"] == 2, f"two calibration values fix {sv['rank']} combinations of five parameters; "
          f"{sv['free_directions']} directions are free (singular values {', '.join(f'{x:.2g}' for x in sv['singular_values'])})")
    fam = m0["lag_tau_family"]
    check(len(fam) >= 2, f"lag and tau_on: {len(fam)} pairs fit equally well, lag {fam[0]['lag_h']:.0f} to "
          f"{fam[-1]['lag_h']:.0f} h, tau_on {fam[-1]['tau_on_h']:.1f} to {fam[0]['tau_on_h']:.1f} h")
    print(f"note: they disagree on MCP-1 at 36 h: {min(f['mcp1_36h'] for f in fam):.2f} to {max(f['mcp1_36h'] for f in fam):.2f}")
    sc = m0["shear_curve_family"]
    print(f"note: shear-curve shapes with the same upstream plateau ({sc['plateau_upstream']:.3f}): {sc['admissible']} sets; "
          f"s_half {sc['s_half'][0]:.2f} to {sc['s_half'][1]:.2f}, steepness {sc['steepness'][0]:.1f} to {sc['steepness'][1]:.1f}")
    for x, (lo, hi) in sc["plateau_at_relative_shear"].items():
        print(f"      MCP-1 plateau at relative shear {x}: {lo:.2f} to {hi:.2f}")

    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"m1": m1, "m1_rate": m1r, "m0": m0}, indent=1))
    print(f"\nwritten: {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}")
    if fails:
        print(f"{len(fails)} check(s) failed")
        if a.check:
            sys.exit(1)
    else:
        print("all identifiability checks passed")


if __name__ == "__main__":
    main()
