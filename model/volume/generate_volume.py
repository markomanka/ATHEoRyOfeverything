"""3D label volume of a vessel segment: the collared mouse carotid first.

Writes a volume in which every voxel holds a region label, the 3D distance to
the fibrous cap and the depth below the lumen surface. The simulation looks
these up; imaged geometries are converted to the same files. Specification:
docs/vessel-segment-spec.md.

    python model/volume/generate_volume.py --preset collar_5w --out volume/collar_5w

All lengths are in vivo sizes (the pressurised, stretched vessel). What a
histological section shows after excision and processing is computed at
virtual sectioning, by model/volume/deformation.py; targets taken from
histology are converted to in vivo size with the same factors.

Coordinates in micrometres. The vessel axis is z (flow towards +z, so smaller
z is upstream); the plaque points towards +y; theta = 0 at +y, theta > 0
towards +x ("right"). Needs numpy and scipy.
"""
import argparse
import json
from dataclasses import dataclass, field, asdict
from pathlib import Path

import numpy as np
from scipy import ndimage

from deformation import PROTOCOLS

REGIONS = ["lumen", "cap", "necrotic_core", "shoulder_left", "shoulder_right",
           "shoulder_upstream", "shoulder_downstream", "plaque_base",
           "plaque_fibrous", "plaque_free_wall", "media", "adventitia", "outside"]
R = {name: i for i, name in enumerate(REGIONS)}


@dataclass
class Params:
    """Values marked ASSUMPTION await measurements (reference register)."""
    # Healthy mouse common carotid in vivo. Lumen diameter 0.50 mm by
    # ultrasound (Ding 2010). Wall layers: the histological 2, 25 and 28 um
    # (Baetta 2007 Table 2; von der Thuesen 2001) converted to in vivo size
    # with the immersion_paraffin factors, tissue area conserved (derived).
    lumen_radius: float = 250.0
    t_intima: float = 1.0            # ASSUMPTION: endothelium and thin intima
    t_media: float = 13.0
    t_adventitia: float = 16.0       # outer radius 280 um
    # Collar: inner diameter 0.3 mm (von der Thuesen 2001; Ding 2010); length
    # 3 mm (Baetta 2007; 2.5 mm in Ding 2010; Maastricht protocol to confirm).
    collar_start: float = 3000.0
    collar_length: float = 3000.0
    collar_inner_radius: float = 150.0
    collar_taper: float = 50.0       # ASSUMPTION: transition length at each edge
    # Plaque upstream of the collar (von der Thuesen 2001; Donners 2005);
    # lesions lie 0.5 to 2.5 mm upstream of the collar (Ding 2010).
    plaque: bool = False
    plaque_length: float = 2500.0
    plaque_peak: float = 0.8         # ASSUMPTION: 0 upstream end, 1 at the collar
    eccentricity: float = 0.5        # ASSUMPTION: 0 concentric, 1 fully eccentric
    target_lumen_area: float = 0.0   # at the peak; 0 means use plaque_thickness
    plaque_thickness: float = 0.0    # H, used when no target lumen area
    remodelling: float = 1.0         # IEL radius factor at the peak
    t_media_peak: float = 0.0        # media thickness at the peak; 0 keeps t_media
    # Cap and base in vivo. On an immersion-fixed section the tissue next to
    # the lumen appears about twice as thick (deformation.py).
    t_cap: float = 10.0              # ASSUMPTION
    t_base: float = 10.0             # ASSUMPTION
    min_core: float = 20.0           # core only where plaque is this much thicker than cap + base
    target_core_share: float = 0.0   # share of plaque volume; > 0 fits min_core to it
    shoulder_angle_width: float = 20.0   # degrees, ASSUMPTION
    shoulder_axial_width: float = 100.0  # um, ASSUMPTION
    # Domain and resolution
    length: float = 6500.0
    voxel: float = 5.0
    margin: float = 10.0
    preset: str = "custom"
    sources: dict = field(default_factory=dict)


PRESETS = {
    "healthy": dict(),
    # Donners 2005, controls, section of maximal stenosis upstream of the collar,
    # as measured on the slide:
    # 5 weeks: plaque 58,500, lumen 24,600, media 33,800 um^2;
    # 9 weeks: plaque 76,700, lumen 7,500, media 50,200 um^2.
    # ASSUMPTION: those sections follow the immersion_paraffin protocol.
    # Core share 21%: necrotic core 21.1 +/- 7.7 % of plaque area next to a
    # tapered cast at 9 weeks (Xing 2018). ASSUMPTION for the collar and for
    # 5 weeks; replaces 27% from the aortic root (Lee and Vazquez 2015).
    "collar_5w": dict(plaque=True, histology=dict(lumen=24600.0, plaque=58500.0, media=33800.0),
                      protocol="immersion_paraffin", target_core_share=0.21),
    # By 9 weeks the plaque must wrap further around the vessel: with the
    # 5-week eccentricity no thickness reaches the lumen area (ASSUMPTION 0.3).
    "collar_9w": dict(plaque=True, histology=dict(lumen=7500.0, plaque=76700.0, media=50200.0),
                      protocol="immersion_paraffin", eccentricity=0.3, target_core_share=0.21),
}


def in_vivo_areas(histology, protocol):
    """Areas measured on a slide -> in vivo areas (deformation.py)."""
    pr = PROTOCOLS[protocol]
    return {"lumen": histology["lumen"] / pr.lumen_area_factor,
            "plaque": histology["plaque"] / pr.tissue_area_factor,
            "media": histology["media"] / pr.tissue_area_factor}


def preset_params(name):
    p = Params(preset=name)
    spec = dict(PRESETS[name])
    histology = spec.pop("histology", None)
    protocol = spec.pop("protocol", "in_vivo")
    for k, v in spec.items():
        setattr(p, k, v)
    if histology is not None:
        area = in_vivo_areas(histology, protocol)
        p.target_lumen_area = area["lumen"]
        # IEL area = lumen + plaque at the peak; media area sets EEL.
        iel_area = area["lumen"] + area["plaque"]
        iel_radius = np.sqrt(iel_area / np.pi)
        p.remodelling = iel_radius / (p.lumen_radius + p.t_intima)
        eel_radius = np.sqrt((iel_area + area["media"]) / np.pi)
        p.t_media_peak = eel_radius - iel_radius
        p.sources = {"peak section": "Donners 2005, Table 2 (controls), converted to in vivo size",
                     "histology_um2": histology, "protocol": protocol,
                     "in_vivo_um2": {k: round(float(v), 1) for k, v in area.items()},
                     "healthy wall": "Ding 2010 (lumen); Baetta 2007 Table 2 and von der Thuesen 2001 (layers, converted)",
                     "collar": "von der Thuesen 2001, Ding 2010 (inner diameter); Baetta 2007 (length)"}
    return p


# ------------------------------------------------------------------ profiles
def smooth_step(x):
    x = np.clip(x, 0.0, 1.0)
    return x * x * (3 - 2 * x)


def collar_scale(z, p):
    """Radius factor imposed by the collar: outer radius limited to its inner radius."""
    healthy_outer = p.lumen_radius + p.t_intima + p.t_media + p.t_adventitia
    k = min(1.0, p.collar_inner_radius / healthy_outer)
    a, b, t = p.collar_start, p.collar_start + p.collar_length, p.collar_taper
    inside = smooth_step((z - a) / t) * (1 - smooth_step((z - (b - t)) / t))
    return 1 - (1 - k) * inside


def axial_profile(z, p):
    """a(s): 0 outside the plaque, 1 at its peak; separate up- and downstream slopes."""
    if not p.plaque:
        return np.zeros_like(z)
    z1 = p.collar_start                # plaque ends at the collar edge
    z0 = z1 - p.plaque_length
    u = (z - z0) / (z1 - z0)
    up = p.plaque_peak
    rise = np.sin(0.5 * np.pi * np.clip(u / up, 0, 1)) ** 2
    fall = np.cos(0.5 * np.pi * np.clip((u - up) / (1 - up), 0, 1)) ** 2
    out = np.where(u < up, rise, fall)
    return np.where((u < 0) | (u > 1), 0.0, out)


def circ_profile(theta, p):
    """c(theta): 1 at theta = 0 (plaque centre), 1 - e opposite."""
    return 1 - p.eccentricity * (1 - np.cos(theta)) / 2


def lumen_area_at_peak(H, r_iel, p, n=3600):
    th = np.linspace(-np.pi, np.pi, n, endpoint=False)
    r_l = np.clip(r_iel - p.t_intima - H * circ_profile(th, p), 0, None)
    return 0.5 * np.mean(r_l ** 2) * 2 * np.pi


def solve_thickness(p):
    if not p.plaque:
        return 0.0
    r_iel = (p.lumen_radius + p.t_intima) * p.remodelling
    if p.target_lumen_area <= 0:
        return p.plaque_thickness
    lo, hi = 0.0, r_iel - p.t_intima
    if lumen_area_at_peak(hi, r_iel, p) > p.target_lumen_area:
        raise ValueError("target lumen area cannot be reached with this eccentricity")
    for _ in range(80):
        mid = (lo + hi) / 2
        if lumen_area_at_peak(mid, r_iel, p) > p.target_lumen_area:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


PLAQUE_REGIONS = ["cap", "necrotic_core", "shoulder_left", "shoulder_right",
                  "shoulder_upstream", "shoulder_downstream", "plaque_base", "plaque_fibrous"]


def core_share(labels):
    plaque = np.isin(labels, [R[n] for n in PLAQUE_REGIONS]).sum()
    return (labels == R["necrotic_core"]).sum() / plaque if plaque else 0.0


def fit_min_core(p):
    """Fit min_core to target_core_share on a coarse grid (10 um voxels)."""
    from dataclasses import replace
    lo, hi = 0.0, 200.0
    for _ in range(14):
        mid = (lo + hi) / 2
        share = core_share(build_once(replace(p, min_core=mid, voxel=max(p.voxel, 10.0)))[0])
        if share > p.target_core_share:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# -------------------------------------------------------------------- volume
def build(p):
    if p.plaque and p.target_core_share > 0:
        p.min_core = fit_min_core(p)
    return build_once(p)


def build_once(p):
    H = solve_thickness(p)
    a_peak_media = p.t_media_peak if p.t_media_peak > 0 else p.t_media
    r_out_max = ((p.lumen_radius + p.t_intima) * max(p.remodelling, 1.0)
                 + max(a_peak_media, p.t_media) + p.t_adventitia)
    half = r_out_max + p.margin
    v = p.voxel
    xs = np.arange(-half + v / 2, half, v)
    zs = np.arange(v / 2, p.length, v)
    X, Y = np.meshgrid(xs, xs, indexing="ij")          # (nx, ny)
    r = np.hypot(X, Y)
    theta = np.arctan2(X, Y)                            # 0 at +y, > 0 towards +x
    c = circ_profile(theta, p)

    a = axial_profile(zs, p)                            # (nz,)
    k = collar_scale(zs, p)
    rho = 1 + (p.remodelling - 1) * a
    t_media = p.t_media + (a_peak_media - p.t_media) * a
    r_iel = (p.lumen_radius + p.t_intima) * rho * k
    r_eel = r_iel + t_media * k
    r_out = r_eel + p.t_adventitia * k

    # Where plaque thickness changes fastest: around the vessel (Pasterkamp 1999)
    # and along it, separately up- and downstream of the peak.
    th_lat = np.pi / 2                                   # max |dc/dtheta| for c(theta) above
    da = np.gradient(a, zs)
    if p.plaque:
        z_up = zs[np.argmax(np.where(zs < zs[np.argmax(a)], da, -np.inf))]
        z_down = zs[np.argmin(np.where(zs > zs[np.argmax(a)], da, np.inf))]
    else:
        z_up = z_down = None
    half_w = np.radians(p.shoulder_angle_width) / 2

    labels = np.full((len(zs), len(xs), len(xs)), R["outside"], dtype=np.uint8)
    for iz, z in enumerate(zs):
        h = H * a[iz] * c * k[iz]                        # plaque thickness map
        r_l = r_iel[iz] - p.t_intima * k[iz] - h
        L = labels[iz]
        L[r < r_out[iz]] = R["adventitia"]
        L[r < r_eel[iz]] = R["media"]
        intima = r < r_iel[iz]
        L[intima] = R["plaque_free_wall"]
        if p.plaque and a[iz] > 0:
            plaque_tissue = intima & (h > 1.0)
            L[plaque_tissue] = R["plaque_fibrous"]
            depth = r - r_l                               # radial depth below lumen
            core_ok = h > p.t_cap + p.t_base + p.min_core
            base = plaque_tissue & core_ok
            L[base] = R["plaque_base"]
            lateral = plaque_tissue & (np.abs(np.abs(theta) - th_lat) <= half_w) & (h > 0.1 * H)
            L[lateral & (theta < 0)] = R["shoulder_left"]
            L[lateral & (theta > 0)] = R["shoulder_right"]
            if abs(z - z_up) <= p.shoulder_axial_width / 2:
                L[plaque_tissue & (h > 0.1 * H)] = R["shoulder_upstream"]
            if abs(z - z_down) <= p.shoulder_axial_width / 2:
                L[plaque_tissue & (h > 0.1 * H)] = R["shoulder_downstream"]
            core = base & (depth >= p.t_cap) & (r < r_iel[iz] - p.t_base)
            cap = core_ok & plaque_tissue & (depth < p.t_cap)
            L[core] = R["necrotic_core"]
            L[cap] = R["cap"]
        L[r < r_l] = R["lumen"]

    lumen = labels == R["lumen"]
    cap = labels == R["cap"]
    dist_cap = (ndimage.distance_transform_edt(~cap, sampling=v).astype(np.float32)
                if cap.any() else np.full(labels.shape, -1.0, dtype=np.float32))
    depth = ndimage.distance_transform_edt(~lumen, sampling=v).astype(np.float32)
    depth[lumen] = 0.0

    meta = {
        "format": "atheory-label-volume/1",
        "size": "in vivo",
        "shape_zxy": list(labels.shape),
        "voxel_um": v,
        "origin_um": [float(zs[0] - v / 2), float(xs[0] - v / 2), float(xs[0] - v / 2)],  # z, x, y
        "axes": "array index [z][x][y]; z vessel axis (flow +z), plaque towards +y",
        "regions": REGIONS,
        "files": {"labels": "labels.u8", "distance_to_cap_um": "distance_to_cap.f32",
                  "depth_um": "depth.f32"},
        "byte_order": "little",
        "plaque_thickness_H_um": H,
        "core_share_of_plaque": float(core_share(labels)),
        "shoulder_z_um": {"upstream": None if z_up is None else float(z_up),
                          "downstream": None if z_down is None else float(z_down)},
        "params": asdict(p),
    }
    return labels, dist_cap, depth, meta


def write(out, labels, dist_cap, depth, meta):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    labels.astype("<u1").tofile(out / "labels.u8")
    dist_cap.astype("<f4").tofile(out / "distance_to_cap.f32")
    depth.astype("<f4").tofile(out / "depth.f32")
    (out / "volume.json").write_text(json.dumps(meta, indent=2))
    # Plain key-value copy of the essentials, for the C++ reader.
    nz, nx, ny = meta["shape_zxy"]
    z0, x0, y0 = meta["origin_um"]
    lines = [f"shape_zxy {nz} {nx} {ny}", f"voxel_um {meta['voxel_um']}",
             f"origin_zxy_um {z0} {x0} {y0}", "regions " + " ".join(meta["regions"])]
    (out / "volume.txt").write_text("\n".join(lines) + "\n")


def read(path):
    path = Path(path)
    meta = json.loads((path / "volume.json").read_text())
    shape = tuple(meta["shape_zxy"])
    f = meta["files"]
    labels = np.fromfile(path / f["labels"], dtype="<u1").reshape(shape)
    dist = np.fromfile(path / f["distance_to_cap_um"], dtype="<f4").reshape(shape)
    depth = np.fromfile(path / f["depth_um"], dtype="<f4").reshape(shape)
    return labels, dist, depth, meta


def lookup(labels, meta, x, y, z):
    """Region index at positions (arrays allowed); 'outside' beyond the volume."""
    v = meta["voxel_um"]
    z0, x0, y0 = meta["origin_um"]
    nz, nx, ny = labels.shape
    iz = np.floor((np.asarray(z) - z0) / v).astype(int)
    ix = np.floor((np.asarray(x) - x0) / v).astype(int)
    iy = np.floor((np.asarray(y) - y0) / v).astype(int)
    ok = (iz >= 0) & (iz < nz) & (ix >= 0) & (ix < nx) & (iy >= 0) & (iy < ny)
    out = np.full(np.shape(iz), R["outside"], dtype=int)
    out[ok] = labels[iz[ok], ix[ok], iy[ok]]
    return out


def summary(labels, meta):
    counts = np.bincount(labels.ravel(), minlength=len(REGIONS))
    vox_mm3 = (meta["voxel_um"] ** 3) * 1e-9
    return {name: round(float(n * vox_mm3), 5) for name, n in zip(REGIONS, counts) if n}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--preset", choices=sorted(PRESETS), default="collar_5w")
    ap.add_argument("--voxel", type=float, help="voxel size in um (default 5)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    p = preset_params(a.preset)
    if a.voxel:
        p.voxel = a.voxel
    labels, dist, depth, meta = build(p)
    write(a.out, labels, dist, depth, meta)
    print(f"{a.preset}: {labels.shape} voxels of {p.voxel} um -> {a.out}")
    print("volumes (mm^3):", summary(labels, meta))


if __name__ == "__main__":
    main()
