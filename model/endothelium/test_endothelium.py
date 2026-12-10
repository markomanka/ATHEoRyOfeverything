"""Tests of the endothelial surface and of switch S0 run alone.
    python model/endothelium/test_endothelium.py

"Calibration" marks checks that only confirm the fit to the data used to set
the parameters; "Test" marks outcomes the parameters were not fitted to.
S0 alone says where and when the endothelium is activated. Whether a lesion
follows is decided by S1 and B2, so the lesion outcomes are not tested here.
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
P = en.S0Params()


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
d1, d2, d7 = (at(hist, d)[up].mean() * m for d in (1, 2, 7))
check(d1 < 0.01, f"Calibration: MCP-1 share upstream at day 1 = {d1:.2f} (Ding: none)")
check(abs(d2 - 0.46) < 0.03, f"Calibration: MCP-1 share upstream at day 2 = {d2:.2f} (Ding: 0.46)")
check(abs(d7 - 0.72) < 0.03, f"Calibration: MCP-1 share upstream at day 7 = {d7:.2f} (Ding: 0.72)")
check(at(hist, 42)[inside].max() == 0.0, "Test: no S0 activation inside the collar (Ding: MCP-1 rare there, 7%)")
ratio = at(hist, 42)[down].mean() / at(hist, 42)[up].mean()
check(abs(ratio - 1) < 0.05,
      f"Known limit: downstream activation equals upstream ({ratio:.2f}); S0 alone does not explain an upstream lesion")
check(np.allclose(sf.a, sf.a[:, :1]), "activation is uniform around the lumen (axisymmetric shear)")
exposure_collar = sum(ring[up].mean() for _, ring in hist)

# Collar removed after one day (Ding 2010: no MCP-1 at day 1, no lesion at 8 weeks)
sf, hist = run("collar_one_day", 56)
exposure_1d = sum(ring[up].mean() for _, ring in hist)
check(max(ring.max() for _, ring in hist) < 0.02, "collar for one day: activation never exceeds 0.02")
check(exposure_1d < 0.01 * exposure_collar, "collar for one day: cumulated activation below 1% of the permanent collar")

# Reversibility (assumption tau_off): collar for 7 days, then removed
sf, hist = en.run(en.Experiment("collar_7d", True, shear.FLOW_FACTOR_COLLAR, 7 * 24), r_collar, R0, z, 28 * 24, P)
check(at(hist, 7)[up].mean() > 0.8 and at(hist, 28)[up].mean() < 0.01,
      f"activation returns to rest after removal ({at(hist, 7)[up].mean():.2f} at day 7, {at(hist, 28)[up].mean():.4f} at day 28)")

# Another drive (IL-1, crystals) raises adhesion molecules but not CCL2
# (van der Heijden 2017: NLRP3 inhibition lowered VCAM-1 and ICAM-1, not MCP-1)
sf, hist = run("sham", 7, other_drive=0.5)
check(abs(en.adhesion(sf).mean() - 0.5) < 0.01 and sf.a.max() == 0.0,
      "other drive of 0.5 at normal shear: adhesion 0.5, CCL2 unchanged")
sf_on, _ = run("constrictive_collar", 28, other_drive=0.5)
sf_off, _ = run("constrictive_collar", 28)
u_on, u_off = en.adhesion(sf_on)[up].mean(), en.adhesion(sf_off)[up].mean()
check(u_off < u_on and np.allclose(sf_on.a, sf_off.a),
      f"removing the other drive lowers adhesion upstream ({u_on:.2f} to {u_off:.2f}) and leaves CCL2 unchanged")

# Alternative without lag: first-order kinetics cannot give 0, 46 and 72% together
Q = en.S0Params(lag_h=0.0, tau_on_h=50.0)
_, hist = en.run(en.EXPERIMENTS["constrictive_collar"], r_collar, R0, z, 7 * 24, Q)
d1n = at(hist, 1)[up].mean() * Q.ccl2_scale
check(d1n > 0.2, f"Recorded negative result: without a lag, MCP-1 share at day 1 would be {d1n:.2f}, against none observed")

print()
if fails:
    print(f"{len(fails)} check(s) failed")
    sys.exit(1)
print("all endothelium checks passed")
