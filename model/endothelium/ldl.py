"""Switch M1: LDL entry, retention and clearance in the intima under each
endothelial cell. Reference implementation (docs/behaviour-catalogue.md, B1b).

Each endothelial agent carries L, the LDL content of the intima column beneath
it, in units of the half-saturation content of clearance:

    dL/dt = rate * (phi - L / (1 + L))
    phi   = permeability * s^(-k) * C / c_star

C is plasma total cholesterol, s the shear relative to baseline, c_star the
plasma level at which entry equals the maximal clearance in a healthy vessel.
Clearance saturates (threshold candidate a): for phi < 1 the content settles
at phi / (1 - phi); for phi > 1 it rises without limit. That is the threshold.

Permeability is not an output of M0. With the constrictive collar it rose both
upstream (low shear) and inside (high shear), at days 2 and 7 but not at day 1
(Ding 2010). ASSUMPTION: it follows the deviation of shear from baseline in
either direction, with the same lag and time constant as M0.

Switch M2c (off by default): a column whose content passes l_crystal forms
crystals, for good; crystals raise permeability (Baumer 2017) and drive
adhesion molecules through the other drive of M0 (Thazhathveettil 2025).

M1 gives lipid; M0 gives adhesion molecules. A foam-cell lesion needs both,
and the cells that make it (B2 to B4) are not written yet. Until then a lesion
is "predicted" where lipid is accumulating and the endothelium is activated.
"""
import functools
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "volume"))
import endothelium as en  # noqa: E402
import shear  # noqa: E402


@dataclass
class M1Params:
    # CALIBRATED on the control groups of von der Thuesen 2001 (see GROUPS):
    # any value with c_star > 1281 and 262 < c_star / (1.38 * perm_collar) < 731 fits.
    c_star: float = 1550.0            # mg/dl
    perm_collar: float = 2.5          # ASSUMPTION within that range; Ding 2010 is qualitative
    residence_exponent: float = 1 / 3  # ASSUMPTION: from memory, source needed
    s_reference: float = shear.FLOW_FACTOR_COLLAR   # deviation at which permeability is fully raised
    rate_per_h: float = 0.05          # ASSUMPTION: sets how fast content follows entry
    m2c: bool = False
    l_crystal: float = 20.0           # ASSUMPTION
    perm_crystal: float = 2.5         # Baumer 2017, endothelial cells in culture
    drive_crystal: float = 0.5        # ASSUMPTION


# Plasma total cholesterol (mg/dl) and outcome 0.5 mm upstream of a constrictive
# collar at 6 weeks (intimal area, 10^5 um^2). von der Thuesen 2001; wild type:
# Baetta 2007 (cholesterol at surgery; neointima inside the collar only).
GROUPS = {
    "apoe_western": dict(cholesterol=1126.6, intima=1.46, lesion=True),
    "apoe_chow": dict(cholesterol=731.0, intima=0.40, lesion=True),
    "ldlr_western": dict(cholesterol=1281.2, intima=0.59, lesion=True),
    "ldlr_chow": dict(cholesterol=261.6, intima=0.01, lesion=False),
    "apoe3_leiden_western": dict(cholesterol=229.6, intima=0.005, lesion=False),
    "wild_type_western": dict(cholesterol=150.0, intima=None, lesion=False),
}


def permeability_target(s, p):
    return np.clip(np.abs(np.log(s)) / abs(np.log(p.s_reference)), 0.0, 1.0)


def load(s, perm, cholesterol, p):
    return perm * np.clip(s, 0.05, None) ** (-p.residence_exponent) * cholesterol / p.c_star


def healthy_content(cholesterol, p):
    phi = cholesterol / p.c_star
    return phi / (1.0 - phi) if phi < 1 else np.inf


@functools.lru_cache(maxsize=1)
def healthy_vessel():
    import generate_volume as gv
    prm = gv.preset_params("healthy")
    labels, _, _, meta = gv.build(prm)
    z = meta["origin_um"][0] + (np.arange(labels.shape[0]) + 0.5) * meta["voxel_um"]
    return prm, z, shear.lumen_radius(labels, meta)


def run(group, experiment, days, p=None, p0=None, removed_after_days=None, record_days=()):
    """M0 and M1 together on the healthy vessel with the given intervention.
    Returns a dict of regions -> summary, plus the surface and the state."""
    p, p0 = p or M1Params(), p0 or en.M0Params()
    exp = en.EXPERIMENTS[experiment] if isinstance(experiment, str) else experiment
    if removed_after_days is not None:
        exp = en.Experiment(exp.name, exp.constricted, exp.flow_factor, removed_after_days * 24.0)
    C = GROUPS[group]["cholesterol"] if isinstance(group, str) else float(group)

    prm, z, radius_collared = healthy_vessel()
    R0 = prm.lumen_radius
    surf = en.build_surface(z, np.full(z.shape, R0))
    collared = np.interp(surf.z_um, z, radius_collared)
    free = np.full_like(collared, R0)

    shape = surf.a.shape
    L = np.full(shape, healthy_content(C, p))
    q, q_clock = np.zeros(shape), np.zeros(shape)
    crystals = np.zeros(shape, bool)
    dL = np.zeros(shape)
    snapshots = {}
    for k in range(int(round(days * 24 / p0.dt_h))):
        t = k * p0.dt_h
        on = t < exp.removed_after_h
        s = en.relative_shear(collared if (exp.constricted and on) else free,
                              exp.flow_factor if on else 1.0, R0)
        s2 = np.repeat(s[:, None], shape[1], axis=1)
        en.step(surf, s, p0, other_drive=np.where(crystals, p.drive_crystal, 0.0))
        q, q_clock = en.follow(q, q_clock, permeability_target(s2, p), p0)
        perm = (1.0 + (p.perm_collar - 1.0) * q) * np.where(crystals, p.perm_crystal, 1.0)
        phi = load(s2, perm, C, p)
        dL = p.rate_per_h * (phi - L / (1.0 + L)) * p0.dt_h
        L = np.maximum(0.0, L + dL)
        if p.m2c:
            crystals |= L > p.l_crystal
        day = (t + p0.dt_h) / 24.0
        if day in record_days:
            snapshots[day] = dict(L=L.mean(axis=1).copy(), adhesion=en.adhesion(surf).mean(axis=1).copy())

    c0, c1 = prm.collar_start, prm.collar_start + prm.collar_length
    regions = {"upstream": (surf.z_um > 1000) & (surf.z_um < 2500),
               "inside": (surf.z_um > c0 + 500) & (surf.z_um < c1 - 500),
               "downstream": surf.z_um > c1 + 300}
    L0 = healthy_content(C, p)
    out = {}
    for name, m in regions.items():
        lipid = L[m].mean()
        rising = phi[m].mean() > 1.0          # entry exceeds maximal clearance
        adh = en.adhesion(surf)[m].mean()
        out[name] = dict(content=float(lipid), relative_to_healthy=float(lipid / L0),
                         accumulating=bool(rising), phi=float(phi[m].mean()),
                         excess_entry=float(max(0.0, phi[m].mean() - 1.0)),
                         adhesion=float(adh), ccl2=float(surf.a[m].mean()),
                         crystals=float(crystals[m].mean()),
                         lesion_predicted=bool(rising and adh > 0.5))
    return out, surf, dict(L=L, crystals=crystals, snapshots=snapshots, z_um=surf.z_um)


if __name__ == "__main__":
    import argparse
    import json
    ap = argparse.ArgumentParser(description="M0 and M1 on the collared carotid")
    ap.add_argument("--group", choices=sorted(GROUPS), default="apoe_western")
    ap.add_argument("--experiment", choices=sorted(en.EXPERIMENTS), default="constrictive_collar")
    ap.add_argument("--days", type=float, default=42)
    ap.add_argument("--m2c", "--s2c", dest="m2c", action="store_true",
                    help="endothelial crystals (switch M2c; --s2c is the old name)")
    a = ap.parse_args()
    res, _, _ = run(a.group, a.experiment, a.days, M1Params(m2c=a.m2c))
    print(json.dumps({"group": a.group, "experiment": a.experiment, "days": a.days,
                      "switches": {"M0": True, "M1": True, "M2c": a.m2c}, "regions": res}, indent=1))
