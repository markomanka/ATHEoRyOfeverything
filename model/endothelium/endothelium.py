"""Endothelial cells as surface agents, and switch M0 (shear sensing).

Reference implementation of behaviour B1 (docs/behaviour-catalogue.md). The
rule is written here first, with its tests, so that the BioDynaMo behaviour
can be checked against it. One agent per endothelial cell; each will also
carry the LDL of the intima column beneath it (switch M1, not yet written).

Surface: a structured sheet of n_z rings by n_theta cells around the lumen.
The number of cells per ring is constant, so cells narrow where the lumen
narrows (the collar compresses the vessel; it does not remove cells).

Shear: steady Poiseuille estimate from the lumen radius of each ring
(model/volume/shear.py), used relative to the animal's baseline. It is
axisymmetric and cannot represent the jet and recirculation downstream of the
collar (documented limit).

M0: each cell has a shear activation a and a second activation b, both in [0, 1].
    target of a A(s) = max(0, (h(s) - h(1)) / (1 - h(1))),  h(s) = 1 / (1 + (s / s_half)^n)
                so A(1) = 0, A(0) = 1 and A = 0 for shear above baseline
    target of b e in [0, 1]: other drive (IL-1, crystals, danger signals; M2, F2)
    lag         none by default. With lag_h > 0 a cell responds only after that many
                hours of continuous drive (the old rule; docs/repair-plan-0.3.md, row 5)
    kinetics    a and b move to their targets with tau_on_h, back with tau_off_h
Outputs: CCL2 proportional to a; adhesion molecules to 1 - (1 - a)(1 - b);
eNOS to 1 - a. The other drive raises adhesion but not CCL2: blocking the
inflammasome lowered VCAM-1 and ICAM-1 and left MCP-1 unchanged (van der
Heijden 2017, collared carotid).
Permeability is NOT an output of M0: in Ding 2010 it rose both upstream of
the collar (low shear) and inside it (high shear). See ldl.py (switch M1).

Time in hours, lengths in micrometres.
"""
import sys
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "volume"))
import shear  # noqa: E402


@dataclass
class M0Params:
    # REPAIRED 2 January 2027 (docs/repair-plan-0.3.md, rows 5 and 6). MCP-1 upstream 46% at day 2 and 72% at
    # day 7 (Ding 2010) fit a rise without lag: time constant 2.1 days, plateau 75%. Two values fix two numbers,
    # so nothing is left to test. The share of positive cells is read as the activation of the average cell.
    s_half: float = 0.5082     # set so that activation is 0.746 at the collar's shear, for the steepness below (half_for)
    steepness: float = 4.0     # ASSUMPTION: one level of low shear was measured; scan with M0Params.curve(steepness)
    lag_h: float = 0.0         # no lag: Ding's "1-day group" was examined 56 days after surgery, not at day 1
    tau_on_h: float = 50.2     # CALIBRATED: 2.09 days
    tau_off_h: float = 48.0    # ASSUMPTION
    drive_threshold: float = 0.05   # ASSUMPTION: drive below this does not start the lag clock
    ccl2_scale: float = 1.0    # MCP-1 positive share of the intima = ccl2_scale * a
    dt_h: float = 1.0

    @classmethod
    def curve(cls, steepness, **kw):
        """Another shape between normal shear and the collar's, with the same activation at the collar's."""
        return cls(s_half=half_for(steepness), steepness=steepness, **kw)


PLATEAU = 0.746                # activation at the collar's shear (Ding 2010, two points, no lag)


def half_for(steepness, plateau=PLATEAU):
    """s_half at which activation is `plateau` at the collar's shear (bisection)."""
    lo, hi = 0.05, 20.0
    for _ in range(80):
        mid = np.sqrt(lo * hi)
        lo, hi = (mid, hi) if target(shear.FLOW_FACTOR_COLLAR, M0Params(s_half=mid, steepness=steepness)) < plateau else (lo, mid)
    if hi >= 19.99:
        raise ValueError(f"no s_half gives {plateau} at the collar's shear with steepness {steepness}")
    return float(mid)


@dataclass
class Surface:
    z_um: np.ndarray           # ring centres along the vessel
    theta: np.ndarray          # cell centres around the lumen
    radius_um: np.ndarray      # lumen radius of each ring
    ring_length_um: float
    a: np.ndarray = field(default=None)          # activation, shape (n_z, n_theta)
    clock_h: np.ndarray = field(default=None)    # hours of continuous drive
    b: np.ndarray = field(default=None)          # activation by the other drive
    clock_b_h: np.ndarray = field(default=None)

    def __post_init__(self):
        shape = (self.z_um.size, self.theta.size)
        if self.a is None:
            self.a = np.zeros(shape)
        for name in ("clock_h", "b", "clock_b_h"):
            if getattr(self, name) is None:
                setattr(self, name, np.zeros(shape))

    @property
    def n_cells(self):
        return self.a.size

    def cell_area_um2(self):
        width = 2 * np.pi * self.radius_um / self.theta.size
        return np.repeat((width * self.ring_length_um)[:, None], self.theta.size, axis=1)


def build_surface(z_um, radius_um, ring_length_um=40.0, n_theta=98):
    """Sheet of endothelial cells on a lumen of radius radius_um(z_um).

    Defaults give cells of 40 x 16 um (640 um^2) on a lumen of 0.50 mm, about
    16,000 cells on 6.5 mm. ASSUMPTION: cell size; to be replaced by a
    measured endothelial density of the mouse carotid.
    """
    z_um, radius_um = np.asarray(z_um, float), np.asarray(radius_um, float)
    n_z = max(1, int(round((z_um[-1] - z_um[0]) / ring_length_um)))
    edges = np.linspace(z_um[0], z_um[-1], n_z + 1)
    centres = 0.5 * (edges[:-1] + edges[1:])
    radius = np.interp(centres, z_um, radius_um)
    theta = (np.arange(n_theta) + 0.5) * 2 * np.pi / n_theta
    return Surface(centres, theta, radius, float(edges[1] - edges[0]))


def surface_from_volume(labels, meta, **kw):
    v = meta["voxel_um"]
    z = meta["origin_um"][0] + (np.arange(labels.shape[0]) + 0.5) * v
    return build_surface(z, shear.lumen_radius(labels, meta), **kw)


def relative_shear(radius_um, flow_factor, baseline_radius_um):
    """Shear of each ring relative to the same animal before the intervention."""
    base = shear.poiseuille(shear.FLOW_BASELINE_MM3_S, baseline_radius_um)
    now = shear.poiseuille(shear.FLOW_BASELINE_MM3_S * flow_factor, radius_um)
    return now / base


def target(s, p):
    h = lambda x: 1.0 / (1.0 + (np.asarray(x, float) / p.s_half) ** p.steepness)  # noqa: E731
    return np.clip((h(s) - h(1.0)) / (1.0 - h(1.0)), 0.0, 1.0)


def follow(state, clock, drive, p):
    """First-order approach of a state to its drive, after lag_h hours of drive if lag_h > 0. The clock never
    runs past the lag, so a second stimulus meets the same lag as the first. Returns state, clock."""
    if p.lag_h <= 0:
        tau = np.where(drive > state, p.tau_on_h, p.tau_off_h)
        return state + (drive - state) * (1.0 - np.exp(-p.dt_h / tau)), clock
    driven = drive > p.drive_threshold
    clock = np.where(driven, np.minimum(clock + p.dt_h, p.lag_h + p.dt_h), np.maximum(0.0, clock - p.dt_h))
    goal = np.where(clock > p.lag_h, drive, 0.0)
    tau = np.where(goal > state, p.tau_on_h, p.tau_off_h)
    return state + (goal - state) * (1.0 - np.exp(-p.dt_h / tau)), clock


def step(surf, s_ring, p, other_drive=0.0):
    """Advance M0 by one time step. s_ring: relative shear of each ring.
    other_drive: scalar or array (n_z, n_theta) in [0, 1]."""
    A = np.repeat(target(s_ring, p)[:, None], surf.theta.size, axis=1)
    surf.a, surf.clock_h = follow(surf.a, surf.clock_h, A, p)
    e = np.broadcast_to(np.clip(other_drive, 0.0, 1.0), surf.a.shape)
    surf.b, surf.clock_b_h = follow(surf.b, surf.clock_b_h, e, p)
    return surf


def adhesion(surf):
    return 1.0 - (1.0 - surf.a) * (1.0 - surf.b)


def outputs(surf, p):
    return {"adhesion": adhesion(surf), "ccl2": surf.a, "enos": 1.0 - surf.a,
            "mcp1_positive_share": p.ccl2_scale * surf.a}


# ---------------------------------------------------------------- experiments
@dataclass
class Experiment:
    """An intervention as a function of time: lumen radius per ring and flow factor."""
    name: str
    constricted: bool          # the device narrows the lumen
    flow_factor: float         # flow relative to baseline while the device is on
    removed_after_h: float = np.inf


EXPERIMENTS = {
    # Ding 2010: peak velocity upstream 0.38 of baseline from day 2, diameter unchanged.
    "constrictive_collar": Experiment("constrictive_collar", True, shear.FLOW_FACTOR_COLLAR),
    # von der Thuesen 2001: collar of 0.5 mm inner diameter, no lesion.
    # ASSUMPTION: lumen and flow unchanged (not measured).
    "non_constrictive_collar": Experiment("non_constrictive_collar", False, 1.0),
    "sham": Experiment("sham", False, 1.0),
    # Ding 2010: collar removed after 1 day, no lesion at 8 weeks.
    # ASSUMPTION: lumen and flow return to baseline at once.
    "collar_one_day": Experiment("collar_one_day", True, shear.FLOW_FACTOR_COLLAR, 24.0),
}


def run(exp, radius_collared_um, baseline_radius_um, z_um, hours, p=None,
        record_every_h=24.0, other_drive=0.0, **surface_kw):
    """Run M0 alone. Returns the surface and a list of (hour, mean activation per ring)."""
    p = p or M0Params()
    free = np.full_like(np.asarray(radius_collared_um, float), baseline_radius_um)
    surf = build_surface(z_um, free, **surface_kw)
    collared = np.interp(surf.z_um, z_um, radius_collared_um)
    history = [(0.0, surf.a.mean(axis=1).copy())]
    for k in range(int(round(hours / p.dt_h))):
        t = k * p.dt_h
        on = t < exp.removed_after_h
        radius = collared if (exp.constricted and on) else np.full_like(collared, baseline_radius_um)
        s = relative_shear(radius, exp.flow_factor if on else 1.0, baseline_radius_um)
        surf.radius_um = radius
        step(surf, s, p, other_drive)
        if (t + p.dt_h) % record_every_h < 1e-9:
            history.append((t + p.dt_h, surf.a.mean(axis=1).copy()))
    return surf, history


if __name__ == "__main__":
    import argparse
    import json
    import generate_volume as gv

    ap = argparse.ArgumentParser(description="M0 alone on the collared carotid")
    ap.add_argument("--experiment", choices=sorted(EXPERIMENTS), default="constrictive_collar")
    ap.add_argument("--days", type=float, default=42)
    ap.add_argument("--out", required=True, help="CSV: one row per ring and day")
    a = ap.parse_args()
    prm = gv.preset_params("healthy")
    L, _, _, meta = gv.build(prm)
    z = meta["origin_um"][0] + (np.arange(L.shape[0]) + 0.5) * meta["voxel_um"]
    surf, hist = run(EXPERIMENTS[a.experiment], shear.lumen_radius(L, meta), prm.lumen_radius, z, a.days * 24)
    with open(a.out, "w") as f:
        f.write("experiment,day,z_um,activation,mcp1_positive_share\n")
        for h, ring in hist:
            for zc, v in zip(surf.z_um, ring):
                f.write(f"{a.experiment},{h / 24:g},{zc:.1f},{v:.4f},{M0Params().ccl2_scale * v:.4f}\n")
    print(json.dumps({"cells": surf.n_cells, "rings": int(surf.z_um.size), "rows": len(hist) * surf.z_um.size}))
