"""Tests of the 3D label volume, the cell sampler and virtual sectioning.
    python model/volume/test_volume.py [workdir]
Writes volumes to workdir (default: model/volume/build) for the C++ test."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "analysis"))
import distance_profiles  # noqa: E402
import generate_volume as gv  # noqa: E402
import sample_cells  # noqa: E402
import deformation as df  # noqa: E402
import shear  # noqa: E402
import virtual_section  # noqa: E402

work = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "build"
fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)
        print("FAIL:", msg)


def peak_section(labels, p):
    lum = (labels == gv.R["lumen"]).sum(axis=(1, 2)) * p.voxel ** 2
    zs = (np.arange(labels.shape[0]) + 0.5) * p.voxel
    iz = int(np.argmin(np.where(zs < p.collar_start, lum, np.inf)))
    inside = np.isin(labels[iz], [gv.R[n] for n in gv.REGIONS[:10]]).sum() * p.voxel ** 2
    return iz, zs[iz], lum[iz], inside - lum[iz]


# Healthy segment
p = gv.preset_params("healthy")
L, D, Dp, m = gv.build(p)
gv.write(work / "healthy", L, D, Dp, m)
lum_far = (L[100] == gv.R["lumen"]).sum() * p.voxel ** 2
lum_collar = (L[900] == gv.R["lumen"]).sum() * p.voxel ** 2
check(abs(lum_far - np.pi * 250 ** 2) / (np.pi * 250 ** 2) < 0.02, f"healthy lumen area in vivo {lum_far}")
# Collar of 0.3 mm inner diameter around a vessel of 0.56 mm: lumen diameter
# about 0.27 mm (Ding 2010 assumed 0.30; continuity of their velocities gives 0.24).
d_collar = 2 * np.sqrt(lum_collar / np.pi)
check(240 < d_collar < 300, f"lumen diameter inside the collar {d_collar:.0f} um")
check(not (L == gv.R["cap"]).any(), "healthy segment has no cap")

# Shear (Poiseuille): baseline against Xing 2018 (14.4 +/- 9.4 Pa); inside the
# collar relative to baseline against Ding 2010 (2.7 to 3.6 times).
z, tau0 = shear.profile(L, m, shear.FLOW_BASELINE_MM3_S)
check(8 < tau0[100] < 20, f"baseline shear {tau0[100]:.1f} Pa")
_, tau1 = shear.profile(L, m, shear.FLOW_BASELINE_MM3_S * shear.FLOW_FACTOR_COLLAR)
check(abs(tau1[100] / tau0[100] - 0.38) < 0.01, "upstream shear falls to 0.38 of baseline")
check(2.0 < tau1[900] / tau0[100] < 4.0, f"shear inside the collar {tau1[900] / tau0[100]:.2f} times baseline")

# Deformation: a healthy in vivo section, processed, shows the histological
# wall the in vivo layers were derived from (radii 125, 127, 152, 180 um).
pr = df.PROTOCOLS["immersion_paraffin"]
check(abs(pr.axial_factor - 0.49) < 0.005, f"axial factor {pr.axial_factor:.3f} (Xing 2018: 0.49)")
a = np.full(360, 250.0)
for r_v, r_h in [(250.0, 125.0), (251.0, 127.0), (264.0, 152.0), (280.0, 180.0)]:
    x, y = df.to_section(np.array([0.0]), np.array([r_v]), a, (0.0, 0.0), pr)
    check(abs(y[0] - r_h) < 1.5, f"in vivo radius {r_v} -> slide {y[0]:.1f} (expected {r_h})")
rng = np.random.default_rng(0)
rr = np.sqrt(rng.uniform(250 ** 2, 280 ** 2, 20000)); th = rng.uniform(-np.pi, np.pi, 20000)
x, y = df.to_section(rr * np.sin(th), rr * np.cos(th), a, (0.0, 0.0), pr)
inner = (np.hypot(x, y) ** 2 < (125 ** 2 + 180 ** 2) / 2).mean()
check(abs(inner - 0.5) < 0.02, f"deformation conserves relative tissue area ({inner:.3f})")
same = df.PROTOCOLS["in_vivo"]
x2, y2 = df.to_section(rr * np.sin(th), rr * np.cos(th), a, (0.0, 0.0), same)
check(np.allclose(x2, rr * np.sin(th)) and np.allclose(y2, rr * np.cos(th)), "in_vivo protocol changes nothing")

# Plaques: the peak section, upstream of the collar, reproduces Donners 2005
# once converted to the slide (lumen by c^2, tissue by f).
for preset, lumen_t, plaque_t in [("collar_5w", 24600, 58500), ("collar_9w", 7500, 76700)]:
    p = gv.preset_params(preset)
    L, D, Dp, m = gv.build(p)
    iz, zpk, lum, plq = peak_section(L, p)
    lum, plq = lum * pr.lumen_area_factor, plq * pr.tissue_area_factor
    check(abs(lum - lumen_t) / lumen_t < 0.05, f"{preset} peak lumen {lum} vs {lumen_t}")
    check(abs(plq - plaque_t) / plaque_t < 0.03, f"{preset} peak plaque {plq} vs {plaque_t}")
    check(zpk < p.collar_start, f"{preset} peak upstream of the collar ({zpk})")
    check(abs(m["core_share_of_plaque"] - 0.21) < 0.02, f"{preset} core share {m['core_share_of_plaque']:.3f}")
    for r in ["cap", "necrotic_core", "shoulder_left", "shoulder_right", "shoulder_upstream",
              "shoulder_downstream", "plaque_base", "plaque_fibrous"]:
        check((L == gv.R[r]).any(), f"{preset} has region {r}")
    check(m["shoulder_z_um"]["upstream"] < zpk < m["shoulder_z_um"]["downstream"],
          f"{preset} shoulders bracket the peak")
    cap = L == gv.R["cap"]
    check(np.all(D[cap] == 0) and D[~cap].min() > 0, f"{preset} distance zero exactly in the cap")
    left = (L == gv.R["shoulder_left"]).sum(); right = (L == gv.R["shoulder_right"]).sum()
    check(abs(left - right) <= 0.05 * max(left, right), f"{preset} lateral shoulders symmetric")
    if preset == "collar_5w":
        gv.write(work / "collar_5w", L, D, Dp, m)
        L5, D5 = L, D

# Round trip
L2, D2, Dp2, m2 = gv.read(work / "collar_5w")
check(np.array_equal(L2, L5) and np.array_equal(D2, D5), "volume files read back identically")

# Cells and virtual sections
cells = sample_cells.sample(work / "collar_5w", density_per_mm3=90000, seed=1)
check(10_000 < len(cells) < 100_000, f"cell count {len(cells)} in the expected order of magnitude")
labels, _, _, meta = gv.read(work / "collar_5w")
zs = virtual_section.section_positions(1000, 2900, 100, "immersion_paraffin")
check(abs((zs[1] - zs[0]) - 100 / 0.49) < 1.0, f"100 um on the block is {zs[1] - zs[0]:.0f} um in vivo")
sec = virtual_section.cut(cells, labels, meta, zs, thickness=10, protocol="immersion_paraffin")
thick = 10 / df.PROTOCOLS["immersion_paraffin"].axial_factor      # the same tissue, before it shortens
raw = virtual_section.cut(cells, labels, meta, zs, thickness=thick, protocol="in_vivo")
check(abs(thick - 10 / 0.49) < 0.1, f"a cut of 10 um on the slide holds {thick:.1f} um of the living vessel")
check(sec.section_id.nunique() == len(zs), f"{len(zs)} sections")
with_cap = sec.groupby("section_z_um").distance_to_cap_um.max()
check((with_cap > 0).sum() >= 3, "several sections cross the capped plaque")
check(((sec.z_cell_um - sec.section_z_um).abs() <= thick / 2 + 1e-3).all(), "sections keep the cells of their own cut")
# Endothelium: a closed sheet on the lumen, over the plaque too
ec = cells[cells.cell_type == "endothelial"]
check(15000 < len(ec) < 17000, f"{len(ec)} endothelial cells (about 16,000, as in endothelium.py)")
check((ec.region == "cap").sum() > 100 and (ec.region != "lumen").mean() > 0.995, f"{(ec.region == 'cap').sum()} of them over the cap")
# Pooled sections: twice the same section has the same density
one = sec[(sec.section_id == sec.section_id[sec.region == "cap"].iloc[0]) & (sec.distance_to_cap_um >= 0)]
band = pd.DataFrame({"band_start_um": range(0, 1000, 50), "plaque_area_um2": 1e4})
two = pd.concat([one, one.assign(section_id=99)])
both = pd.concat([band.assign(section_id=one.section_id.iloc[0]), band.assign(section_id=99)])
d1, d2, d3 = (distance_profiles.profile(a, 50, b).density_per_mm2 for a, b in ((one, band), (two, band), (two, both)))
check(np.allclose(d1, d2) and np.allclose(d1, d3), "density of pooled sections equals that of one")
# What the deformation must not change: which cells, their regions, their
# area depth fraction. What it must change: sizes.
check(len(sec) == len(raw) and (sec.region.values == raw.region.values).all(), "same cells and regions on the slide")
check(np.allclose(sec.intima_depth_fraction.fillna(-1), raw.intima_depth_fraction.fillna(-1)), "depth fraction unchanged")
check(np.allclose(raw.x_um, raw.x_invivo_um, atol=0.006) and np.allclose(raw.distance_to_cap_um[raw.region == "cap"], 0), "in vivo sections undeformed")
pk = sec[sec.section_z_um == sec.section_z_um.unique()[np.argmin(np.abs(sec.section_z_um.unique() - 2490))]]
r_slide = np.hypot(pk.x_um - pk.x_um.mean(), pk.y_um - pk.y_um.mean()).max()
r_vivo = np.hypot(pk.x_invivo_um - pk.x_invivo_um.mean(), pk.y_invivo_um - pk.y_invivo_um.mean()).max()
check(r_slide < 0.9 * r_vivo, f"slide smaller than the living vessel ({r_slide:.0f} vs {r_vivo:.0f} um)")
inside = sec[sec.region.isin(["cap", "necrotic_core", "plaque_base", "plaque_fibrous"])]
frac = inside.intima_depth_fraction
check(frac.notna().mean() > 0.95 and frac.dropna().between(0, 1).all(), "depth fraction within 0..1 in the plaque")
check(sec[sec.region == "cap"].intima_depth_fraction.mean() < sec[sec.region == "plaque_base"].intima_depth_fraction.mean(),
      "cap cells lie nearer the lumen than base cells, by depth fraction")

print(f"{len(fails)} FAILED" if fails else "all volume tests passed")
sys.exit(1 if fails else 0)
