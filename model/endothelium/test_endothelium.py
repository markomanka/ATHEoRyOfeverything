"""Tests of the endothelial surface and of switch M0 run alone.
    python model/endothelium/test_endothelium.py

"Calibration" marks checks that only confirm the fit to the data used to set
the parameters; "Test" marks outcomes the parameters were not fitted to.
M0 alone says where and when the endothelium is activated. Whether a lesion
follows is decided by M1 and B2, so the lesion outcomes are not tested here.
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "volume"))
import endothelium as en  # noqa: E402
import generate_volume as gv  # noqa: E402
import shear  # noqa: E402

fails = []


def check(cond, msg):
    print(("ok:   " if cond else "FAIL: ") + msg)
    if not cond:
        fails.append(msg)


prm = gv.preset_params("healthy")
L, _, _, meta = gv.build(prm)
z = meta["origin_um"][0] + (np.arange(L.shape[0]) + 0.5) * meta["voxel_um"]
r_collar = shear.lumen_radius(L, meta)
R0 = prm.lumen_radius
P = en.M0Params()


def run(name, days, **kw):
    return en.run(en.EXPERIMENTS[name], r_collar, R0, z, days * 24, P, **kw)


def at(history, day):
    return next(ring for h, ring in history if abs(h - day * 24) < 1e-6)


# Surface
surf = en.surface_from_volume(L, meta)
check(15000 < surf.n_cells < 17000, f"surface has {surf.n_cells} cells (about 16,000 expected)")
area = surf.cell_area_um2()
check(abs(area[5, 0] - 640) < 30, f"cell area away from the collar {area[5, 0]:.0f} um2")

up = (surf.z_um > 1000) & (surf.z_um < 2500)                       # upstream of the collar
inside = (surf.z_um > prm.collar_start + 500) & (surf.z_um < prm.collar_start + prm.collar_length - 500)
down = surf.z_um > prm.collar_start + prm.collar_length + 300

# Shear relative to baseline (Ding 2010: 0.38 upstream, 2.7 to 3.6 inside)
s = en.relative_shear(np.interp(surf.z_um, z, r_collar), shear.FLOW_FACTOR_COLLAR, R0)
check(abs(s[up].mean() - 0.38) < 0.01, f"relative shear upstream {s[up].mean():.2f}")
check(2.0 < s[inside].mean() < 3.6, f"relative shear inside the collar {s[inside].mean():.2f}")
check(float(en.target(1.0, P)) == 0.0 and float(en.target(3.0, P)) == 0.0, "no activation at or above baseline shear")

# Test: sham and non-constrictive collar leave the endothelium quiescent
for name in ("sham", "non_constrictive_collar"):
    sf, _ = run(name, 42)
    check(sf.a.max() == 0.0, f"{name}: no activation in 6 weeks")

# Constrictive collar
sf, hist = run("constrictive_collar", 42)
m = P.ccl2_scale
d2, d7 = (at(hist, d)[up].mean() * m for d in (2, 7))
check(abs(d2 - 0.46) < 0.02, f"Calibration: MCP-1 share upstream at day 2 = {d2:.2f} (Ding: 0.46)")
check(abs(d7 - 0.72) < 0.02, f"Calibration: MCP-1 share upstream at day 7 = {d7:.2f} (Ding: 0.72)")
check(at(hist, 42)[inside].max() == 0.0, "Test: no M0 activation inside the collar (Ding: MCP-1 rare there, 7%)")
ratio = at(hist, 42)[down].mean() / at(hist, 42)[up].mean()
check(abs(ratio - 1) < 0.05,
      f"Known limit: downstream activation equals upstream ({ratio:.2f}); M0 alone does not explain an upstream lesion")
check(np.allclose(sf.a, sf.a[:, :1]), "activation is uniform around the lumen (axisymmetric shear)")
exposure_collar = sum(ring[up].mean() for _, ring in hist)

# Collar removed after one day (Ding 2010: 55 days later no MCP-1 and no lesion). The endothelium answers and returns.
sf, hist = run("collar_one_day", 56)
exposure_1d = sum(ring[up].mean() for _, ring in hist)
check(at(hist, 1)[up].mean() > 0.1, f"collar for one day: activation {at(hist, 1)[up].mean():.2f} on the day of removal (not measured by Ding)")
check(at(hist, 56).max() < 1e-6, "Test: collar for one day: no activation at day 56 (Ding: no MCP-1)")
check(exposure_1d < 0.03 * exposure_collar, f"collar for one day: cumulated activation {exposure_1d / exposure_collar:.1%} of that of the permanent collar")

# Reversibility (assumption tau_off): collar for 7 days, then removed
sf, hist = en.run(en.Experiment("collar_7d", True, shear.FLOW_FACTOR_COLLAR, 7 * 24), r_collar, R0, z, 28 * 24, P)
check(at(hist, 7)[up].mean() > 0.7 and at(hist, 28)[up].mean() < 0.01,
      f"activation returns to rest after removal ({at(hist, 7)[up].mean():.2f} at day 7, {at(hist, 28)[up].mean():.4f} at day 28)")

# Another drive (IL-1, crystals) raises adhesion molecules but not CCL2
# (van der Heijden 2017: NLRP3 inhibition lowered VCAM-1 and ICAM-1, not MCP-1)
sf, hist = run("sham", 14, other_drive=0.5)
check(abs(en.adhesion(sf).mean() - 0.5) < 0.01 and sf.a.max() == 0.0,
      "other drive of 0.5 at normal shear: adhesion 0.5, CCL2 unchanged")
sf_on, _ = run("constrictive_collar", 28, other_drive=0.5)
sf_off, _ = run("constrictive_collar", 28)
u_on, u_off = en.adhesion(sf_on)[up].mean(), en.adhesion(sf_off)[up].mean()
check(u_off < u_on and np.allclose(sf_on.a, sf_off.a),
      f"removing the other drive lowers adhesion upstream ({u_on:.2f} to {u_off:.2f}) and leaves CCL2 unchanged")

# The lag as an option (the old rule): its clock stops at the lag, so a second stimulus meets the same lag
Q = en.M0Params(lag_h=24.0, tau_on_h=24.0)
a, clock = np.zeros(1), np.zeros(1)
for h in range(21 * 24):
    a, clock = en.follow(a, clock, np.full(1, 0.9), Q)
check(clock[0] <= Q.lag_h + Q.dt_h, f"with a lag: after 21 days of stimulus the clock stands at {clock[0]:.0f} h, not at 504")
for n in (2, 4, 8, 12):
    q = en.M0Params.curve(n)
    check(abs(float(en.target(shear.FLOW_FACTOR_COLLAR, q)) - en.PLATEAU) < 1e-6, f"curve of steepness {n}: same activation at the collar's shear (half-way at {q.s_half:.2f})")

print()
if fails:
    print(f"{len(fails)} check(s) failed")
    sys.exit(1)
print("all endothelium checks passed")
