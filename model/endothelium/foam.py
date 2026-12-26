"""B2 to B4: monocyte entry, differentiation into macrophages, lipid uptake
into foam cells. Python reference on top of M0 and M1 (maturity level 1, see
docs/roadmap.md); calibration and tests decided beforehand in
docs/test-plan-b2-b4.md.

Each endothelial agent carries, for the intima column beneath it:
    L  LDL content (as in M1, units of the half-saturation of clearance)
    M  monocytes (cells), X macrophages (cells), Q lipid held by macrophages (um^3)

    entry        dM/dt  = k_entry * adhesion * C / C_ref  - M / t_diff     (B2)
                 (rates and volumes per 640 um^2 of wall; a column scales them by its footprint)
    maturation   dX/dt  = M / t_diff                                      (B3)
    uptake       U      = u * X * L / (1 + L) * (1 - Q / (X * q_max))     (B4)
                 dL/dt -= U / scale ;  dQ/dt = U * v_lipid   (lipid volume is conserved)

Volume of the column: M v_mono + X v_mac + Q + v_lipid L (scaled), over the footprint
of the endothelial cell, gives the intimal thickness; the intima grows inward
from the internal elastic lamina. Stained areas follow volume shares
(Delesse): macrophage stain = M v_mono + X v_mac + Q; lipid stain = Q + v_lipid L.

FREE (calibrated): k_entry, u, v_lipid. FIXED by assumption (the calibration
data cannot fix them): supply proportional to plasma cholesterol; t_diff;
cell volumes; q_max. No smooth muscle, matrix, cell death, egress or lumen
feedback yet: shear stays that of the healthy collared vessel.

KNOWN ERROR (found 26 December 2026): the section area treats the wall as
flat and loses volume as the plaque grows (11% at 72,000 um^2). Kept as the
record of docs/results-b2-b4.md; corrected in growth.py, which with all
switches off replaces this module (docs/results-0.3.md).
"""
import sys
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "model" / "volume"))
import endothelium as en  # noqa: E402
import ldl  # noqa: E402

C_REF = ldl.GROUPS["apoe_western"]["cholesterol"]   # mg/dl, the calibration group
DING_CHOLESTEROL = 1005.0                            # 26 mmol/l, middle of 22-30 (Ding 2010)
READ_Z_UM = 2500.0                                   # 0.5 mm upstream of the collar
A_REF_UM2 = 640.0          # reference footprint: rates and volumes are per 640 um^2 of wall,
                           # so results do not depend on how finely the wall is divided


@dataclass
class FoamParams:
    # CALIBRATED on the four calibration values of docs/test-plan-b2-b4.md
    # (calibrate() below; 15 December 2026). Best fit: uptake at zero, but the fit is
    # nearly flat in uptake (objective 0.891 at 0, 0.921 at 0.01, 0.966 at 0.1): the
    # calibration data do not fix it. Tests are therefore run at both ends (SETS).
    k_entry_per_h: float = 0.00741103   # monocytes per 640 um^2 per hour at full adhesion, C = C_REF
    uptake_per_h: float = 0.0           # per macrophage, L units per hour at saturation
    v_lipid_um3: float = 261.595        # extracellular lipid volume per unit L per 640 um^2
    # ASSUMPTIONS (register, status Assumption)
    t_diff_h: float = 24.0            # monocyte to macrophage
    v_mono_um3: float = 520.0         # 10 um diameter
    v_mac_um3: float = 1800.0         # 15 um diameter
    q_max_um3: float = 3600.0         # lipid a foam cell can hold (cell volume x 3 when full)
    baseline_intima_um: float = 1.0   # healthy intima


SETS = {
    "best fit, no uptake": FoamParams(),
    "uptake 0.1 per h, refitted": FoamParams(k_entry_per_h=0.00351559, uptake_per_h=0.1, v_lipid_um3=325.367),
}
WINDOW = (2380.0, 2620.0)


def column_volumes(M, X, Q, L, f, scale):
    mac = M * f.v_mono_um3 + X * f.v_mac_um3 + Q
    extracellular = f.v_lipid_um3 * L * scale
    return mac, extracellular, Q


def intimal_area_um2(thickness_um, iel_radius_um):
    h = np.clip(thickness_um, 0.0, iel_radius_um)
    return np.pi * (iel_radius_um ** 2 - (iel_radius_um - h) ** 2)


def run(cholesterol, experiment, days, f=None, p=None, p0=None, record_days=(), foam_on=True,
        window_um=None, read_z_um=READ_Z_UM):
    """M0, M1 and B2-B4 together. Returns per-day read-outs at the reading ring
    and the final state. Columns do not interact, so window_um=(z0, z1) runs
    only the rings in that window (same result, faster)."""
    f, p, p0 = f or FoamParams(), p or ldl.M1Params(), p0 or en.M0Params()
    exp = en.EXPERIMENTS[experiment]
    C = float(cholesterol)
    prm, z, radius_collared = ldl.healthy_vessel()
    R0 = prm.lumen_radius
    if window_um is not None:
        keep = (z >= window_um[0]) & (z <= window_um[1])
        z, radius_collared = z[keep], radius_collared[keep]
    surf = en.build_surface(z, np.full(z.shape, R0))
    collared = np.interp(surf.z_um, z, radius_collared)
    free = np.full_like(collared, R0)
    foot = surf.cell_area_um2()
    scale = foot / A_REF_UM2
    shape = surf.a.shape
    ring = int(np.argmin(np.abs(surf.z_um - read_z_um)))
    iel = R0 + f.baseline_intima_um

    L = np.full(shape, ldl.healthy_content(C, p))
    q, q_clock = np.zeros(shape), np.zeros(shape)
    M, X, Q = np.zeros(shape), np.zeros(shape), np.zeros(shape)
    rec = {}
    want = {int(round(d * 24 / p0.dt_h)): d for d in record_days}
    n = int(round(days * 24 / p0.dt_h))
    for k in range(n):
        t = k * p0.dt_h
        on = t < exp.removed_after_h
        s = en.relative_shear(collared if (exp.constricted and on) else free,
                              exp.flow_factor if on else 1.0, R0)
        s2 = np.repeat(s[:, None], shape[1], axis=1)
        en.step(surf, s, p0)
        q, q_clock = en.follow(q, q_clock, ldl.permeability_target(s2, p), p0)
        perm = 1.0 + (p.perm_collar - 1.0) * q
        phi = ldl.load(s2, perm, C, p)
        dL = p.rate_per_h * (phi - L / (1.0 + L)) * p0.dt_h
        if foam_on:
            adh = en.adhesion(surf)
            entry = f.k_entry_per_h * adh * C / C_REF * scale * p0.dt_h
            mature = M * (1.0 - np.exp(-p0.dt_h / f.t_diff_h))
            room = np.clip(1.0 - Q / np.maximum(X * f.q_max_um3, 1e-12), 0.0, 1.0)
            # U: lipid taken up by the column's macrophages, in units of L per 640 um^2
            U = f.uptake_per_h * X * L / (1.0 + L) * room * p0.dt_h
            U = np.minimum(U, np.maximum(L + dL, 0.0) * scale)
            M = M + entry - mature
            X = X + mature
            Q = Q + U * f.v_lipid_um3
            dL = dL - U / scale
        L = np.maximum(0.0, L + dL)
        if (k + 1) in want:
            rec[want[k + 1]] = readout(M[ring], X[ring], Q[ring], L[ring], foot[ring], iel, f)
    return rec, dict(M=M, X=X, Q=Q, L=L, z_um=surf.z_um, foot=foot, iel=iel, ring=ring)


def readout(M, X, Q, L, foot, iel, f):
    mac, extra, held = column_volumes(M, X, Q, L, f, foot / A_REF_UM2)
    thick = f.baseline_intima_um + (mac + extra).mean() / foot.mean()
    lipid = held + extra
    return dict(intima_um2=float(intimal_area_um2(thick, iel)),
                thickness_um=float(thick),
                mac_to_lipid=float(mac.sum() / max(lipid.sum(), 1e-12)),
                macrophages_per_640um2=float(((M + X) / (foot / A_REF_UM2)).mean()),
                foam_fill=float((Q.sum() / max((X * f.q_max_um3).sum(), 1e-12))))


# ---------------------------------------------------------------- data (register rows)
VDT_APOE = {7: (0.07e5, 0.04e5), 21: (0.34e5, 0.25e5), 42: (1.46e5, 0.46e5)}   # rows 171-172, mean, SD
VDT_LDLR = {7: 0.03e5, 21: 0.10e5, 42: 0.59e5}                                  # row 172
VDT_APOE_CHOW_42 = (0.40e5, 0.53e5)                                              # row 171
VDT_SHAM_42 = (0.03e5, 0.01e5)                                                   # row 171
DING_RATIO = {14: 6 / 6, 28: 16 / 29, 56: 34 / 42}                              # row 164
DING_AREA = {14: (21e3, 8e3), 28: (75e3, 6e3), 56: (171e3, 12e3)}               # row 162, mean, SE
DONNERS = {35: 58500.0, 63: 76700.0}                                             # spec, test 1


def calibration_residuals(f):
    """log(model / observed) for the four calibration values."""
    a, _ = run(C_REF, "constrictive_collar", 42, f, record_days=(7, 21, 42), window_um=WINDOW)
    b, _ = run(DING_CHOLESTEROL, "constrictive_collar", 28, f, record_days=(28,), window_um=WINDOW)
    return [float(np.log(a[d]["intima_um2"] / VDT_APOE[d][0])) for d in (7, 21, 42)] + \
           [float(np.log(b[28]["mac_to_lipid"] / DING_RATIO[28]))]


def calibrate(starts=((0.02, 0.05, 300.0), (0.05, 0.01, 3000.0), (0.01, 0.5, 1000.0)), fixed_uptake=None):
    """Least squares on the log residuals, Nelder-Mead from several starts (needs scipy)."""
    from scipy.optimize import minimize
    best = None
    for k0, u0, v0 in starts:
        if fixed_uptake is None:
            fun = lambda x: sum(r * r for r in calibration_residuals(  # noqa: E731
                FoamParams(k_entry_per_h=np.exp(x[0]), uptake_per_h=np.exp(x[1]), v_lipid_um3=np.exp(x[2]))))
            x0 = np.log([k0, u0, v0])
        else:
            fun = lambda x: sum(r * r for r in calibration_residuals(  # noqa: E731
                FoamParams(k_entry_per_h=np.exp(x[0]), uptake_per_h=fixed_uptake, v_lipid_um3=np.exp(x[1]))))
            x0 = np.log([k0, v0])
        res = minimize(fun, x0, method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-6, maxiter=600))
        if best is None or res.fun < best.fun:
            best = res
    return np.exp(best.x), float(best.fun)
