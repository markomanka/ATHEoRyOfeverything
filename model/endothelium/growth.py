"""Milestone 0.3: flow feedback and candidate accelerating mechanisms, as
switches on top of M0, M1 and B2 to B4. Python reference; rules, calibration
and tests decided beforehand in docs/test-plan-0.3.md.

    M6   flow feedback: the intima narrows the lumen; flow follows from a fixed
         pressure drop over the circuit in series; shear feeds M0 and M1
    M6b  as M6, but flow is imposed as measured (Xing 2018), not computed
    M7   entry = k * (adhesion + c7 * macrophages per 640 um^2) * supply
    M8   dX/dt += g8 * X (net rate: no loss exists yet)
    M9   monocyte supply doubles every dt9 days from the start of the diet
    M2c  endothelial crystals (rule of ldl.py), here with B2 to B4

Second part, what stops the feedback (docs/test-plan-0.3-brake.md):

    F1   macrophages die at a constant rate; the lipid they held returns to
         the extracellular pool (no corpses or core yet)
    F1s  the same, with a rate that rises with relative plaque area
    M10  depth limit: X K / (K + X) macrophages recruit (M7) or divide (M8)
    occlusion  entry of cells and LDL, and division, stop in a closed lumen

Third part, smooth muscle and matrix (docs/test-plan-0.3-wall.md). Cells per
640 um^2: C with actin, S without; E matrix volume (um^3); QS lipid held by S.

    M11  founders (cells per mm of artery) appear with the trigger, then
         dN/dt = g N (1 - N / limit), N = C + S. Trigger a: activation of the
         endothelium (M0); b: macrophages, X / (1 + X); c: the collar, day 2
    M12  C -> S at k_mod; S takes up LDL as macrophages do, at a multiple of
         their rate, and gives none back
    M13  dE/dt = k_matrix (C + S)
    M13r LDL held back by the wall rises with the matrix share of the intima,
         twice at MATRIX_DOUBLES_AT
    M10 split: k_depth limits recruitment, k_div limits division

Fourth part, read-out of the lipid stain and matrix breakdown
(docs/test-plan-0.3-lipid.md).

    M12a smooth muscle cells with actin take up lipid too, at the same rate
         per cell; QS is then shared by C and S
    M13d dE/dt = -k_break (macrophage share of the intima / 0.29) E
    read-out  stained lipid = lipid in cells + s * lipid outside (stained_lipid)
    l_start   multiplies the lipid of the healthy wall at the start

Fifth part, what holds lipid and fills the early intima
(docs/test-plan-0.3-retention.md). u is how far shear has fallen, 0 to 1; R(t)
rises from 0 to 0.37 at day 1 and 1 at day 14 after the collar.

    M1r  phi = C / c* [1 + (A - 1) R u], A the full factor of M1: low shear
         raises retention, not entry; nothing where shear is raised
    M11  trigger d: as a, but only while lipid accumulates (phi > 1)
    M13e early matrix: dE/dt = k_early R u while phi > 1, laid by the media
    M7s  recruitment as a switch: with more than 0.05 macrophages per 640 um^2
         entry = k * (adhesion + c7s) * supply

Sixth part, why the supply of lipid grows (docs/test-plan-0.3-supply.md).
f = 1 - exp(-X) is how far the wall has become a lesion.

    M1p  phi * (1 + 4 f): entry rises with the lesion
    M1h  removal of LDL * (1 - 0.96 f): holding rises with the lesion
    M1s  before the lesion cholesterol C counts as C (1 + 449/440) / (1 + C/440):
         a limit on holding, lost with the lesion; weighted by f
    M7f  as M7 with its depth limit, only while lipid accumulates (phi > 1)
    M8f  M8 only while lipid accumulates
    M12e a share w of the smooth muscle founders arrives already without actin
    "phi > 1" is read after the supply rule has acted.

The vessel is axisymmetric in all of these rules, so the state is held per
ring, not per cell. Every array has shape (parameter sets, rings): many
parameter sets run together.

CORRECTION to foam.py: there the intimal thickness is volume over the area of
the lamina, as on a flat wall, and the section area is the annulus of that
thickness. On a wall that grows inward this loses volume (5% at 38,000 um^2,
11% at 72,000, 32% at 146,000). Here the section area is volume over ring length, which
conserves volume. flat_wall=True restores the old read-out, for comparison.
"""
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "model" / "volume"))
import endothelium as en  # noqa: E402
import foam  # noqa: E402
import ldl  # noqa: E402
import shear  # noqa: E402

PRESSURE_DROP_PA = 80 * 133.322          # mean pressure, Ding 2010 (register)
XING_WEEKS = (0.0, 5.0, 7.0, 9.0)        # flow after placement, Xing 2018 (register)
XING_FLOW = (1.0, 19.8 / 28.0, 16.4 / 28.0, 9.9 / 28.0)
FLOW_EVERY_H = 0.0                       # M6: hours between updates of flow; 0 = every step
FLOW_AREA_FRAC = 0.0                     # M6: also update when the lumen area has changed by this fraction anywhere
SHEAR_BIAS = 0.0                         # M6: constant relative error put on shear, to test how much is tolerated
FLOW_SOLUTIONS = [0]                     # M6: updates of flow in the last run
MAX_STENOSIS = 0.99                      # numerical floor of the lumen
F1S_FULL_AT = 0.40                       # relative plaque area at which F1s is complete
MAC_SHARE_QUILLARD = 0.29                # macrophage share of the intima at which k_break was derived (Quillard 2011)
MATRIX_DOUBLES_AT = 0.25                 # matrix share of the intima at which M13r doubles LDL retention
RETENTION_D, RETENTION_R = (0.0, 1.0, 14.0), (0.0, 0.37, 1.0)   # M1r, M13e: Steffensen 2015, Fig. 7B
M7S_FROM = 0.05                          # M7s: macrophages per 640 um^2 that switch recruitment on
M1H_CUT = 0.96                           # M1h: removal lost in a full lesion (Tozer and Carew 1997)
M1S_ANCHOR = 449.0                       # M1s: mg/dl above which lipid accumulates upstream of the collar; the rule leaves it unmoved
M7F_DEPTH = 5.0                          # M7f: macrophages per 640 um^2 that count for recruitment, at most (assumption)
COLLAR_TRIGGER_D = 2.0                   # M11c: founders appear on this day
DOUBLING_CHOW_D = 74.0                   # Apoe-/- on chow, middle of 63-86 days (Swirski 2007)


@dataclass(frozen=True)
class Switches:
    m6: bool = False
    m6b: bool = False
    m7: bool = False
    m8: bool = False
    m9: bool = False
    m2c: bool = False
    doubling_d: float = 35.5             # M9; run at 33 and 38
    m10: bool = False
    f1_per_day: float = 0.0              # F1: constant loss rate
    f1s_per_day: float = 0.0             # F1s: loss rate reached at F1S_FULL_AT
    occlusion: bool = False              # on in the second part; off reproduces the first
    m10_split: bool = False              # separate depth limits for recruitment and division
    m11: str = ""                        # "", "a", "b", "c" or "d": trigger of smooth muscle entry
    m12: bool = False
    m13: bool = False
    m13r: bool = False
    m12a: bool = False
    m13d: bool = False
    m1r: bool = False
    m13e: bool = False
    m7s: bool = False
    m1p: bool = False
    m1h: bool = False
    m1s: bool = False
    m7f: bool = False
    m8f: bool = False
    m12e: bool = False
    m1p_gain: float = 4.0                # M1p: entry in a full lesion is 1 + this (Schwenke and St Clair 1993)
    m1s_half: float = 440.0              # M1s: mg/dl at which half of the sites are taken (our computation from Lewis 2023, Fig. 6: register row 348)
    m7f_depth: float = M7F_DEPTH         # M7f: macrophages per 640 um^2 that count, at most
    lesion_per_mac: float = 1.0          # f = 1 - exp(-this * X)


@dataclass(frozen=True)
class Group:
    cholesterol: float                   # mg/dl
    diet_before_surgery_d: float = 0.0   # ASSUMPTION where the study does not say
    chow: bool = False


GROUPS = {
    "vdt": Group(foam.C_REF, 14.0),      # von der Thuesen 2001: diet 2 weeks before surgery
    "ding": Group(foam.DING_CHOLESTEROL, 14.0),   # diet 2 weeks before surgery (corrected 26 December 2026)
    "donners": Group(foam.C_REF),
    "vdt_chow": Group(ldl.GROUPS["apoe_chow"]["cholesterol"], 14.0, True),
    "vdt_ldlr": Group(ldl.GROUPS["ldlr_western"]["cholesterol"], 14.0),
}

# columns of a parameter array
NAMES = ("k_entry", "uptake", "v_lipid", "c7", "g8_per_day", "l_crystal", "k_depth",
         "k_div", "founders", "smc_limit", "k_mod", "k_matrix", "smc_uptake", "g_smc", "v_smc", "k_break", "l_start",
         "k_early", "c7s", "w_early")
OFF = dict(k_depth=1e9, k_div=1e9, founders=0.0, smc_limit=10.0, k_mod=0.0, k_matrix=0.0,
           smc_uptake=1.0, g_smc=0.217, v_smc=2000.0, k_break=0.0, l_start=1.0, k_early=0.0, c7s=0.0, w_early=0.0)          # values for rows recorded before these existed
FREE_OF = {"m7": "c7", "m8": "g8_per_day", "m2c": "l_crystal", "m10": "k_depth", "m10_split": "k_div",
           "m11": ("founders", "smc_limit"), "m12": "k_mod", "m13": "k_matrix",
           "m7s": "c7s", "m13e": "k_early", "m7f": "c7", "m12e": "w_early"}


def params(**kw):
    """One row of parameters; anything not given takes the B2-B4 value or off."""
    f = foam.FoamParams()
    d = dict(k_entry=f.k_entry_per_h, uptake=f.uptake_per_h, v_lipid=f.v_lipid_um3, c7=0.0, g8_per_day=0.0,
             l_crystal=ldl.M1Params().l_crystal, **OFF)
    d.update(kw)
    return np.array([[d[n] for n in NAMES]], float)


def lesion(X, sw=Switches()):
    """f, how far the wall has become a lesion: 0 with no macrophage, 0.63 with one per endothelial cell."""
    return 1.0 - np.exp(-sw.lesion_per_mac * X)


def counted_cholesterol(C, f, sw=Switches(m1s=True)):
    """M1s: the cholesterol that counts for retention (mg/dl)."""
    if not sw.m1s:
        return C
    return C * (f + (1.0 - f) * (1.0 + M1S_ANCHOR / sw.m1s_half) / (1.0 + C / sw.m1s_half))


_VESSEL = {}


def vessel(stride=1):
    """Rings of the healthy vessel with the collar; stride > 1 keeps every
    n-th ring (always including the reading ring), each standing for n."""
    if stride not in _VESSEL:
        prm, z, rc = ldl.healthy_vessel()
        R0 = prm.lumen_radius
        surf = en.build_surface(z, np.full(z.shape, R0))
        ring = int(np.argmin(np.abs(surf.z_um - foam.READ_Z_UM)))
        idx = np.arange(ring % stride, surf.z_um.size, stride)
        _VESSEL[stride] = dict(z=surf.z_um[idx], R0=R0, collared=np.interp(surf.z_um, z, rc)[idx],
                               ring=int(np.where(idx == ring)[0][0]), dz=surf.ring_length_um,
                               weight=stride, collar_start=prm.collar_start)
    return _VESSEL[stride]


def circuit(collared, R0):
    """Baseline and collared resistance (Pa s / m^3) of the whole circuit."""
    q0 = shear.FLOW_BASELINE_MM3_S * 1e-9
    base = PRESSURE_DROP_PA / q0
    return base, base / shear.FLOW_FACTOR_COLLAR


def flow_factor(r_um, r_ref_um, dz_um, total):
    """Flow over the pre-surgery flow, with the plaque's extra Poiseuille
    resistance in series with the circuit it sits in."""
    k = 8 * shear.VISCOSITY_PA_S * dz_um * 1e-6 / np.pi
    extra = k * ((r_um * 1e-6) ** -4.0 - (r_ref_um * 1e-6) ** -4.0).sum(axis=-1)
    return PRESSURE_DROP_PA / (total + extra) / (shear.FLOW_BASELINE_MM3_S * 1e-9)


def run(P, sw=Switches(), group="vdt", days=42, record_days=(), collar=True, stride=1, only_ring=False,
        flat_wall=False, halve_supply_from_d=None, stop_entry_from_d=None, cut_ldl=None, p=None, p0=None):
    """Run every row of P. Returns {day: arrays (sets, rings)}. cut_ldl: (day, factor on LDL entry from then on)."""
    P = np.atleast_2d(np.asarray(P, float))
    missing = NAMES[P.shape[1]:]                      # rows recorded before a rule existed
    if missing:
        P = np.hstack([P, np.tile([OFF[n] for n in missing], (len(P), 1))])
    (k_entry, uptake, v_lipid, c7, g8, l_crystal, k_depth, k_div, founders, smc_limit, k_mod, k_matrix,
     smc_uptake, g_smc, v_smc, k_break, l_start, k_early, c7s, w_early) = (P[:, [i]] for i in range(P.shape[1]))
    f, p, p0 = foam.FoamParams(), p or ldl.M1Params(), p0 or en.M0Params()
    g = GROUPS[group] if isinstance(group, str) else group
    v = vessel(stride)
    if only_ring and (sw.m6 or sw.m6b):
        raise ValueError("flow feedback needs the whole vessel")
    sel = slice(v["ring"], v["ring"] + 1) if only_ring else slice(None)
    R0, dz = v["R0"], v["dz"]
    r_ref = (v["collared"] if collar else np.full_like(v["collared"], R0))[sel]
    z = v["z"][sel]
    shape = (P.shape[0], z.size)
    lam = r_ref + f.baseline_intima_um                # internal elastic lamina, fixed
    lam_area = np.pi * lam ** 2
    foot_ring = 2 * np.pi * R0 * dz                   # endothelial area of a ring (um^2)
    scale = foot_ring / foam.A_REF_UM2                # reference footprints per ring
    dt = p0.dt_h
    base_ff = shear.FLOW_FACTOR_COLLAR if collar else 1.0
    base_res, coll_res = circuit(v["collared"], R0)
    total = coll_res if collar else base_res
    s_ref = np.broadcast_to(base_ff * (R0 / r_ref) ** 3, shape)

    # per 640 um^2 of wall: L content, M monocytes, X macrophages, Q lipid held
    L = np.full(shape, ldl.healthy_content(counted_cholesterol(g.cholesterol, 0.0, sw), p)) * l_start
    M, X, Q, q, qc, a, ac, b, bc = (np.zeros(shape) for _ in range(9))
    crystals = np.zeros(shape, bool)
    entered, divided, died, cell_days = (np.zeros(shape) for _ in range(4))
    C, S, QS, E, seeded = (np.zeros(shape) for _ in range(5))
    per_ref = founders * dz / 1000.0 / scale          # founders per 640 um^2

    def area():
        vol = M * f.v_mono_um3 + X * f.v_mac_um3 + Q + v_lipid * L      # um^3 per 640 um^2
        if sw.m11:
            vol = vol + (C + S) * v_smc + QS + E
        if flat_wall:
            return foam.intimal_area_um2(f.baseline_intima_um + vol / foam.A_REF_UM2, lam)
        return np.pi * (lam ** 2 - r_ref ** 2) + vol * scale / dz

    A0 = area()
    ff = np.full((shape[0], 1), base_ff)
    s, rec = s_ref, {}
    want = {int(round(d * 24 / dt)): d for d in record_days}
    lnd = np.log(2.0) / ((DOUBLING_CHOW_D if g.chow else sw.doubling_d) * 24.0)
    mature_frac = 1.0 - np.exp(-dt / f.t_diff_h)
    divide_frac = np.expm1(g8 / 24.0 * dt)
    loses = sw.f1_per_day > 0 or sw.f1s_per_day > 0
    flow_steps = max(1, int(round(FLOW_EVERY_H / dt)))
    FLOW_SOLUTIONS[0], solved_at, solved_r = 0, 0, None
    for step in range(int(round(days * 24 / dt))):
        t = step * dt
        solve = (sw.m6 or sw.m6b) and (step == 0 or step - solved_at >= flow_steps)
        if (sw.m6 or sw.m6b) and (solve or FLOW_AREA_FRAC > 0):
            gone = np.clip(area() - A0, 0.0, MAX_STENOSIS * np.pi * r_ref ** 2)
            r = np.sqrt(r_ref ** 2 - gone / np.pi)
            solve = solve or bool((np.abs((r / solved_r) ** 2 - 1.0) >= FLOW_AREA_FRAC).any())
        if solve:
            solved_at, solved_r = step, r
            FLOW_SOLUTIONS[0] += 1
            if sw.m6b:
                ff = np.full((shape[0], 1), base_ff * (np.interp(t / 168.0, XING_WEEKS, XING_FLOW) if collar else 1.0))
            else:
                ff = flow_factor(r, r_ref, dz * v["weight"], total)[:, None]
            s = ff * (R0 / r) ** 3 * (1.0 + SHEAR_BIAS)
        a, ac = en.follow(a, ac, en.target(s, p0), p0)
        if sw.m2c:
            b, bc = en.follow(b, bc, np.where(crystals, p.drive_crystal, 0.0), p0)
        q, qc = en.follow(q, qc, ldl.permeability_target(s, p), p0)
        perm = 1.0 + (p.perm_collar - 1.0) * q
        if sw.m2c:
            perm = perm * np.where(crystals, p.perm_crystal, 1.0)
        f_lesion = lesion(X, sw)
        chol = counted_cholesterol(g.cholesterol, f_lesion, sw)
        phi = ldl.load(s, perm, chol, p)
        if sw.m1r or sw.m13e:
            held = np.interp(t / 24.0, RETENTION_D, RETENTION_R) * np.clip(np.log(s) / np.log(p.s_reference), 0.0, 1.0)
        # KNOWN DEFECT, not repaired (docs/corrections-2026-12-30.md, row 3): M1r and M13r raise entry; removal is untouched.
        if sw.m1r:
            phi = chol / p.c_star * (1.0 + (p.perm_collar * p.s_reference ** -p.residence_exponent - 1.0) * held)
        if sw.m13r:
            phi = phi * (1.0 + E * scale / dz / area() / MATRIX_DOUBLES_AT)
        if sw.m1p:
            phi = phi * (1.0 + sw.m1p_gain * f_lesion)
        if cut_ldl is not None and t >= cut_ldl[0] * 24.0:
            phi = phi * cut_ldl[1]
        lumen_open = 1.0
        if sw.occlusion or sw.f1s_per_day > 0:
            rpa = area() / lam_area
        # KNOWN DEFECT, not repaired (docs/corrections-2026-12-30.md, section 2): the closure does not hold; losses open the lumen again.
        if sw.occlusion:
            lumen_open = (rpa < MAX_STENOSIS).astype(float)
            phi = phi * lumen_open
        counted = X * k_depth / (k_depth + X) if sw.m10 else X
        fed = phi > 1.0                               # lipid accumulates
        dividing = X * k_div / (k_div + X) if sw.m10_split else counted
        dL = p.rate_per_h * (phi - L / (1.0 + L) * (1.0 - M1H_CUT * f_lesion if sw.m1h else 1.0)) * dt
        drive = 1.0 - (1.0 - a) * (1.0 - b)
        if sw.m7:
            drive = drive + c7 * counted
        if sw.m7s:
            drive = drive + c7s * (X > M7S_FROM)
        if sw.m7f:
            drive = drive + c7 * X * sw.m7f_depth / (sw.m7f_depth + X) * fed
        supply = g.cholesterol / foam.C_REF
        if sw.m9:
            supply *= np.exp(lnd * (t + g.diet_before_surgery_d * 24.0))
        if halve_supply_from_d is not None and t >= halve_supply_from_d * 24.0:
            supply *= 0.5
        if stop_entry_from_d is not None and t >= stop_entry_from_d * 24.0:
            supply = 0.0
        entry = k_entry * drive * supply * lumen_open * dt
        mature = M * mature_frac
        division = dividing * divide_frac * lumen_open if sw.m8 else np.zeros(shape)
        if sw.m8f:
            division = division * fed
        room = np.clip(1.0 - Q / np.maximum(X * f.q_max_um3, 1e-12), 0.0, 1.0)
        # KNOWN DEFECT, not repaired (docs/corrections-2026-12-30.md, section 2): macrophages (here) and smooth muscle (below) take up LDL in turn,
        # not together, so late in a run the split of lipid depends on the step.
        U = np.minimum(uptake * X * L / (1.0 + L) * room * dt, np.maximum(L + dL, 0.0))
        M = M + entry - mature
        X = X + mature + division
        Q = Q + U * v_lipid
        L = np.maximum(0.0, L + dL - U)
        if sw.m11:
            go = {"a": a, "b": X / (1.0 + X), "c": float(collar and t >= COLLAR_TRIGGER_D * 24.0),
                  "d": a * (phi > 1.0)}[sw.m11]
            new = np.maximum(per_ref * go - seeded, 0.0) * lumen_open
            N = C + S
            grow = g_smc / 24.0 * dt * np.clip(1.0 - N / smc_limit, 0.0, None) * lumen_open
            if sw.m13d:
                share = (M * f.v_mono_um3 + X * f.v_mac_um3 + Q) * scale / dz / area()
                E = E * np.exp(-k_break / 24.0 * dt * share / MAC_SHARE_QUILLARD)
            if sw.m13:
                E = E + k_matrix / 24.0 * dt * N * lumen_open
            if sw.m13e:
                E = E + k_early / 24.0 * dt * held * (phi > 1.0) * lumen_open
            bare = w_early * new if sw.m12e else 0.0
            C, S, seeded = C * (1.0 + grow) + new - bare, S * (1.0 + grow) + bare, seeded + new
            if sw.m12:
                lost = C * (1.0 - np.exp(-k_mod / 24.0 * dt))
                C, S = C - lost, S + lost
            if sw.m12 or sw.m12a:
                eat = S + C if sw.m12a else S
                roomS = np.clip(1.0 - QS / np.maximum(eat * f.q_max_um3, 1e-12), 0.0, 1.0)
                US = np.minimum(smc_uptake * uptake * eat * L / (1.0 + L) * roomS * dt, L)
                L, QS = L - US, QS + US * v_lipid
        cell_days = cell_days + X * dt / 24.0
        if loses:
            rate = sw.f1_per_day + sw.f1s_per_day * (np.clip(rpa / F1S_FULL_AT, 0.0, 1.0) if sw.f1s_per_day > 0 else 0.0)
            gone_frac = 1.0 - np.exp(-rate / 24.0 * dt)
            died = died + X * gone_frac
            L = L + Q * gone_frac / v_lipid
            X, Q = X * (1.0 - gone_frac), Q * (1.0 - gone_frac)
        entered, divided = entered + entry, divided + division
        if sw.m2c:
            crystals = crystals | (L > l_crystal)
        if (step + 1) in want:
            A = area()
            rec[want[step + 1]] = dict(
                area=A, stenosis=np.minimum(A, lam_area) / lam_area, lumen=np.maximum(lam_area - A, 0.0),
                mac=M * f.v_mono_um3 + X * f.v_mac_um3 + Q, lipid=Q + QS + v_lipid * L,
                lipid_out=v_lipid * L, count=M + X,
                volume=(A - np.pi * (lam ** 2 - r_ref ** 2)) * dz / scale if not flat_wall else None,
                entered=entered.copy(), divided=np.broadcast_to(divided, shape).copy(), shear_rel=s * np.ones(shape),
                died=died.copy(), cell_days=cell_days.copy(), drive=drive * lumen_open * np.ones(shape),
                divisions_per_cell_day=(g8 * dividing * lumen_open / np.maximum(X, 1e-30) * (fed if sw.m8f else 1.0) if sw.m8 else np.zeros(shape)),
                to_area=scale / dz, flow_rel=ff[:, 0].copy(), adhesion=drive if not (sw.m7 or sw.m7s or sw.m7f) else 1.0 - (1.0 - a) * (1.0 - b),
                L=L.copy(), Q=Q.copy(), X=X.copy(), M=M.copy(), crystals=crystals.copy(),
                actin=C * v_smc, smc_changed=S * v_smc + QS, matrix=E.copy(), C=C.copy(), S=S.copy(), QS=QS.copy())
    return rec


# ---------------------------------------------------------------- calibration
CAL_DAYS = (7, 21, 42)


def residuals(P, sw, stride=1, flat_wall=False):
    """log(model / observed) of the four calibration values, shape (sets, 4)."""
    only = not (sw.m6 or sw.m6b)
    r = 0 if only else vessel(stride)["ring"]
    kw = dict(stride=stride, only_ring=only, flat_wall=flat_wall)
    a = run(P, sw, "vdt", 42, CAL_DAYS, **kw)
    b = run(P, sw, "ding", 28, (28,), **kw)[28]
    cols = [np.log(a[d]["area"][:, r] / foam.VDT_APOE[d][0]) for d in CAL_DAYS]
    cols.append(np.log(b["mac"][:, r] / b["lipid"][:, r] / foam.DING_RATIO[28]))
    return np.stack(cols, axis=1)


DING_MAC_AREA = {14: 0.06 * 21e3, 28: 0.16 * 75e3, 56: 0.34 * 171e3}      # um^2, shares x intima, Ding 2010
DING_ACTIN_AREA = {14: 0.07 * 21e3, 28: 0.14 * 75e3, 56: 0.16 * 171e3}
DING_LIPID_AREA = {14: 0.06 * 21e3, 28: 0.29 * 75e3, 56: 0.42 * 171e3}


def residuals_brake(P, sw, stride=1, flat_wall=False):
    """The four values above and the macrophage-stained area at days 14 and 28
    (docs/test-plan-0.3-brake.md), shape (sets, 6)."""
    only = not (sw.m6 or sw.m6b)
    r = 0 if only else vessel(stride)["ring"]
    kw = dict(stride=stride, only_ring=only, flat_wall=flat_wall)
    a = run(P, sw, "vdt", 42, CAL_DAYS, **kw)
    b = run(P, sw, "ding", 28, (14, 28), **kw)
    cols = [np.log(a[d]["area"][:, r] / foam.VDT_APOE[d][0]) for d in CAL_DAYS]
    cols.append(np.log(b[28]["mac"][:, r] / b[28]["lipid"][:, r] / foam.DING_RATIO[28]))
    cols += [np.log(b[d]["mac"][:, r] * b[d]["to_area"] / DING_MAC_AREA[d]) for d in (14, 28)]
    return np.stack(cols, axis=1)


def residuals_wall(P, sw, stride=1, flat_wall=False, stain=1.0, smc_in_mac=0.0):
    """The eleven values of docs/test-plan-0.3-wall.md, shape (sets, 11): von der
    Thuesen intima at weeks 1, 3, 6; Ding intima, macrophage, lipid and actin
    area at days 14 and 28. stain multiplies Ding's macrophage and lipid areas;
    smc_in_mac is the share of changed smooth muscle cells in the macrophage stain."""
    only = not (sw.m6 or sw.m6b)
    r = 0 if only else vessel(stride)["ring"]
    kw = dict(stride=stride, only_ring=only, flat_wall=flat_wall)
    a = run(P, sw, "vdt", 42, CAL_DAYS, **kw)
    b = run(P, sw, "ding", 28, (14, 28), **kw)
    cols = [np.log(a[d]["area"][:, r] / foam.VDT_APOE[d][0]) for d in CAL_DAYS]
    for d in (14, 28):
        k = b[d]["to_area"]
        cols += [np.log(b[d]["area"][:, r] / foam.DING_AREA[d][0]),
                 np.log((b[d]["mac"] + smc_in_mac * b[d]["smc_changed"])[:, r] * k / (stain * DING_MAC_AREA[d])),
                 np.log(b[d]["lipid"][:, r] * k / (stain * DING_LIPID_AREA[d])),
                 np.log(np.maximum(b[d]["actin"][:, r] * k, 1e-3) / DING_ACTIN_AREA[d])]
    return np.stack(cols, axis=1)


def stained_share(s, day):
    """Share of the lipid outside cells that Oil Red O shows. s: a number, or
    "rising": 0.15 to day 14, then in a straight line to 1 at day 56."""
    return float(np.interp(day, (14.0, 56.0), (0.15, 1.0))) if s == "rising" else float(s)


def stained_lipid(rec, day, s):
    """Volume shown by the lipid stain (um^3 per 640 um^2): all lipid in cells, a share of the rest."""
    r = rec[day]
    return r["Q"] + r["QS"] + stained_share(s, day) * r["lipid_out"]


def residuals_lipid(P, sw, stride=1, flat_wall=False, s=0.15):
    """residuals_wall with the lipid areas read by stained_lipid; s = 1 is the old read-out."""
    only = not (sw.m6 or sw.m6b)
    r = 0 if only else vessel(stride)["ring"]
    kw = dict(stride=stride, only_ring=only, flat_wall=flat_wall)
    a = run(P, sw, "vdt", 42, CAL_DAYS, **kw)
    b = run(P, sw, "ding", 28, (14, 28), **kw)
    cols = [np.log(a[d]["area"][:, r] / foam.VDT_APOE[d][0]) for d in CAL_DAYS]
    for d in (14, 28):
        k = b[d]["to_area"]
        cols += [np.log(b[d]["area"][:, r] / foam.DING_AREA[d][0]),
                 np.log(b[d]["mac"][:, r] * k / DING_MAC_AREA[d]),
                 np.log(np.maximum(stained_lipid(b, d, s)[:, r] * k, 1e-3) / DING_LIPID_AREA[d]),
                 np.log(np.maximum(b[d]["actin"][:, r] * k, 1e-3) / DING_ACTIN_AREA[d])]
    return np.stack(cols, axis=1)


OUTSIDE_LIMIT = 0.20                     # lipid outside cells over intima, day 14 (docs/test-plan-0.3-retention.md)


def residuals_retention(P, sw, stride=1, flat_wall=False, s=0.15, limit=OUTSIDE_LIMIT):
    """residuals_lipid and a twelfth value: lipid outside cells over the intima at
    day 14 (Ding), which costs nothing up to the limit. limit=None lifts it."""
    x = residuals_lipid(P, sw, stride, flat_wall, s=s)
    if limit is None:
        return np.hstack([x, np.zeros((len(x), 1))])
    only = not (sw.m6 or sw.m6b)
    r = 0 if only else vessel(stride)["ring"]
    b = run(P, sw, "ding", 14, (14,), stride=stride, only_ring=only, flat_wall=flat_wall)[14]
    share = b["lipid_out"][:, r] * b["to_area"] / b["area"][:, r]
    return np.hstack([x, np.log(np.maximum(share / limit, 1.0))[:, None]])


BOUNDS = dict(k_entry=(1e-7, 1.0), v_lipid=(1.0, 1e5), c7=(1e-6, 1e2), g8_per_day=(1e-4, 1.0), l_crystal=(2.7, 1e3),
              uptake=(1e-4, 10.0), k_depth=(0.05, 1e4),
              k_div=(0.05, 1e4), founders=(1e-2, 1e4), smc_limit=(0.05, 200.0), k_mod=(1e-4, 3.0), k_matrix=(0.1, 1e5), k_early=(0.1, 1e5), c7s=(1e-3, 1e4), w_early=(1e-3, 1.0))
STARTS = dict(k_entry=(5e-4, 7e-3, 3e-2), v_lipid=(30.0, 300.0), c7=(0.003, 0.1), g8_per_day=(0.02, 0.12),
              l_crystal=(8.0, 13.0, 60.0), k_depth=(3.0, 12.0, 50.0))


def free_names(sw):
    names = ["k_entry", "v_lipid"]
    for s, n in FREE_OF.items():
        if getattr(sw, s):
            names += [n] if isinstance(n, str) else list(n)
    return list(dict.fromkeys(names))


def fit(sw, fixed, stride=1, flat_wall=False, iterations=40, residuals=residuals, starts=None):
    """Levenberg-Marquardt on the log residuals, in log parameters, from every
    combination of STARTS, all in one batch. fixed: list of dicts of fixed
    values (one fit per dict). starts: list of dicts replacing STARTS.
    Returns [(parameter row, objective)]."""
    import itertools
    names = [n for n in free_names(sw) if n not in fixed[0]]
    col = [NAMES.index(n) for n in names]
    if starts is None:
        grid = np.log(np.array(list(itertools.product(*(STARTS[n] for n in names)))))
    else:
        grid = np.log(np.array([[d[n] for n in names] for d in starts]))
    lo, hi = (np.log([BOUNDS[n][i] for n in names]) for i in (0, 1))
    ns, nf, nd = len(grid), len(fixed), len(names)
    x = np.tile(grid, (nf, 1))
    base = np.repeat(np.concatenate([params(**d) for d in fixed]), ns, axis=0)

    def rows(xx, reps):
        P = np.repeat(base, reps, axis=0)
        P[:, col] = np.exp(xx)
        return P

    def objective(xx, reps=1):
        r = residuals(rows(xx, reps), sw, stride, flat_wall)
        return r, (r ** 2).sum(axis=1)

    r, obj = objective(x)
    nr = r.shape[1]
    mu, h = np.full(len(x), 1e-2), 0.01
    for _ in range(iterations):
        steps = np.repeat(x, nd, axis=0) + np.tile(np.eye(nd) * h, (len(x), 1))
        rj, _ = objective(steps, nd)
        J = ((rj.reshape(len(x), nd, nr) - r[:, None, :]) / h).transpose(0, 2, 1)
        H, grad = J.transpose(0, 2, 1) @ J, (J.transpose(0, 2, 1) @ r[:, :, None])[:, :, 0]
        D = np.maximum(np.einsum("ijj->ij", H), 1e-6)
        dx = -np.linalg.solve(H + mu[:, None, None] * (np.eye(nd) * D[:, :, None]), grad[:, :, None])[:, :, 0]
        xn = np.clip(x + np.clip(dx, -1.0, 1.0), lo, hi)
        rn, on = objective(xn)
        better = on < obj
        gain = np.where(better, obj - on, 0.0)
        x, r, obj = np.where(better[:, None], xn, x), np.where(better[:, None], rn, r), np.where(better, on, obj)
        mu = np.clip(np.where(better, mu * 0.3, mu * 4.0), 1e-9, 1e6)
        if gain.max() < 1e-7 and mu.min() > 1e2:
            break
    P, out = rows(x, 1), []
    for i in range(nf):
        j = i * ns + int(np.argmin(obj[i * ns:(i + 1) * ns]))
        out.append((P[j], float(obj[j])))
    return out
