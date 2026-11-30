"""Developmental stages of the wall cross-section (human stages S0-S4).

Computes, for stages S0-S4, the geometry descriptors and draws two SVG figures:
  docs/figures/stages.svg     all stages side by side, same scale
  docs/figures/stage_s4.svg   the advanced stage with region labels

Geometry (cross-section of a stage; see docs/vessel-segment-spec.md): concentric wall layers around an internal
elastic lamina (IEL) of radius R_IEL = rho * R_IEL0; a circular lumen of radius
r_L whose centre lies at distance d = e * (R_IEL - t_I - r_L) from the vessel
centre, away from the plaque. Core, cap and shoulders are defined in polar
coordinates around the lumen centre, phi = 0 pointing at the plaque.

Run from the repository root:  python scripts/geometry/stages.py
Needs only numpy.
"""
from pathlib import Path
import json
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
FIG = ROOT / "docs" / "figures"
DEG = np.pi / 180

# Wall constants (register: Gamble 1993, verified in paper)
T_I, T_M, T_A = 0.09, 0.61, 0.35          # mm
LUMEN_HEALTHY = 3.9                        # mm, Schulte-Altedorneburg 2001 (tool-extracted)
R_IEL0 = LUMEN_HEALTHY + T_I

# Stage inputs: relative plaque area, lumen kept (compensation) or not,
# eccentricity, core angle (deg, None = fit to core fraction target), cap, base
STAGES = {
    "S0": dict(rpa=None, keep=True, e=0.0, core=0, t_cap=0.0, t_base=0.0),
    "S1": dict(rpa=0.15, keep=True, e=1.0, core=0, t_cap=0.0, t_base=0.0),
    "S2": dict(rpa=0.40, keep=True, e=1.0, core=90, t_cap=0.5, t_base=0.25),
    "S3": dict(rpa=0.60, keep=False, e=0.85, core=90, t_cap=0.3, t_base=0.25),
    "S4": dict(rpa=0.85, keep=False, e=0.70, core=None, t_cap=0.1, t_base=0.2),
}
CORE_FRACTION_S4 = 0.42                    # Funaki 2011, non-mobile plaques
RPA_END_OF_COMPENSATION = 0.40             # Glagov 1987
SHOULDER_WIDTH = 20 * DEG                  # assumption


def build(rpa, keep, e, core, t_cap, t_base):
    if rpa is None:                                    # healthy wall
        r_iel, r_l = R_IEL0, LUMEN_HEALTHY
    elif keep:                                         # lumen preserved
        r_iel, r_l = LUMEN_HEALTHY / np.sqrt(1 - rpa), LUMEN_HEALTHY
    else:                                              # remodelling has stopped
        r_iel = LUMEN_HEALTHY / np.sqrt(1 - RPA_END_OF_COMPENSATION)
        r_l = r_iel * np.sqrt(1 - rpa)
    d = e * max(r_iel - T_I - r_l, 0.0)
    g = dict(r_iel=r_iel, r_l=r_l, d=d, t_cap=t_cap, t_base=t_base, core=core * DEG if core else 0.0)
    if core is None:
        g["core"] = fit_core(g)
    g["phi_s"] = shoulder_angle(g) if d > 0 else 0.0
    return g


def rho_iel(g, phi):
    """Distance from the lumen centre to the IEL along direction phi."""
    c = np.array([0.0, -g["d"]])
    v = np.array([np.sin(phi), np.cos(phi)])
    b = v @ c
    return -b + np.sqrt(b * b - (c @ c - g["r_iel"] ** 2))


def core_fraction(g):
    if g["core"] == 0:
        return 0.0
    ph = np.linspace(-g["core"] / 2, g["core"] / 2, 1001)
    area = np.trapezoid([max((rho_iel(g, p) - g["t_base"]) ** 2 - (g["r_l"] + g["t_cap"]) ** 2, 0) / 2
                         for p in ph], ph)
    return area / (np.pi * (g["r_iel"] ** 2 - g["r_l"] ** 2))


def fit_core(g):
    best = None
    for a in range(40, 300, 2):
        f = core_fraction({**g, "core": a * DEG})
        if best is None or abs(f - CORE_FRACTION_S4) < abs(best[1] - CORE_FRACTION_S4):
            best = (a * DEG, f)
    return best[0]


def shoulder_angle(g):
    """Pasterkamp 1999: where plaque thickness, measured from the lumen, changes fastest."""
    ph = np.linspace(0, np.pi, 3601)
    t = np.array([rho_iel(g, p) - g["r_l"] for p in ph])
    return ph[np.argmax(np.abs(np.gradient(t, ph)))]


def descriptors(g):
    rpa = 1 - (g["r_l"] / g["r_iel"]) ** 2
    cap_area = np.pi * ((g["r_l"] + g["t_cap"]) ** 2 - g["r_l"] ** 2) * g["core"] / (2 * np.pi)
    return dict(RPA=float(round(rpa, 3)), rho=float(round(g["r_iel"] / R_IEL0, 3)), lumen_radius_mm=float(round(g["r_l"], 2)),
                core_angle_deg=int(round(g["core"] / DEG)), core_fraction=float(round(core_fraction(g), 2)),
                cap_area_um2=int(round(cap_area * 1e6)), shoulder_angle_deg=int(round(g["phi_s"] / DEG)))


# ---------- drawing ----------
COL = dict(adv=("#2a9d8f", 0.14), med=("#e76f51", 0.18), pl=("#4a7fc1", 0.12),
           sh=("#3d5a80", 0.30), core=("#b5507a", 0.32), cap=("#2f9e44", 0.45))
EDGE, INK, QUIET = "#9a9a8f", "#1f1f1f", "#5f5f5f"


def shapes(g, cx, cy, s, n=16):
    def ring(r):
        R = r * s
        return f"M{cx - R:.1f} {cy}a{R:.1f} {R:.1f} 0 1 0 {2 * R:.1f} 0a{R:.1f} {R:.1f} 0 1 0 {-2 * R:.1f} 0z"

    def lumen():
        R = g["r_l"] * s
        y = cy + g["d"] * s
        return f"M{cx - R:.1f} {y:.1f}a{R:.1f} {R:.1f} 0 1 0 {2 * R:.1f} 0a{R:.1f} {R:.1f} 0 1 0 {-2 * R:.1f} 0z"

    def pt(phi, r):
        return f"{cx + r * np.sin(phi) * s:.1f} {cy - (-g['d'] + r * np.cos(phi)) * s:.1f}"

    def band(a, b, fin, fout):
        A = np.linspace(a, b, n)
        return "M" + "L".join(pt(p, fin(p)) for p in A) + "L" + "L".join(pt(p, fout(p)) for p in A[::-1]) + "z"

    rI = g["r_iel"]
    out = [("adv", ring(rI + T_M + T_A) + ring(rI + T_M), True), ("med", ring(rI + T_M) + ring(rI), True),
           ("pl", ring(rI) + lumen(), True)]
    if g["d"] > 0:
        f, w = g["phi_s"], SHOULDER_WIDTH / 2
        out.append(("sh", band(f - w, f + w, lambda p: g["r_l"], lambda p: rho_iel(g, p)) +
                    band(-f - w, -f + w, lambda p: g["r_l"], lambda p: rho_iel(g, p)), False))
    if g["core"] > 0:
        h = g["core"] / 2
        out.append(("core", band(-h, h, lambda p: g["r_l"] + g["t_cap"], lambda p: rho_iel(g, p) - g["t_base"]), False))
        out.append(("cap", band(-h, h, lambda p: g["r_l"], lambda p: g["r_l"] + g["t_cap"]), False))
    svg = ""
    for k, d, evenodd in out:
        c, op = COL[k]
        rule = ' fill-rule="evenodd"' if evenodd else ""
        svg += f'<path d="{d}"{rule} fill="{c}" fill-opacity="{op}" stroke="{EDGE}" stroke-width="1"/>'
    return svg


def text(x, y, s, size=13, bold=False, quiet=False, anchor="middle"):
    w = ' font-weight="600"' if bold else ""
    return (f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}"{w} fill="{QUIET if quiet else INK}" '
            f'text-anchor="{anchor}">{s}</text>')


def strip(geoms):
    xs, cy, s = [84, 232, 380, 528, 676], 150, 10
    lab = {"S0": ("S0 Healthy wall", "intima 0.09 mm", "Gamble 1993"),
           "S1": ("S1 Thickening", "lumen kept", "no core yet"),
           "S2": ("S2 Compensated", "plaque 40% of IEL", "IEL +26%, lumen kept"),
           "S3": ("S3 Narrowing", "shoulders heal over", "lumen shrinks"),
           "S4": ("S4 Advanced", "core 0.42 of plaque", "cap 80&#8211;100 &#181;m")}
    body = ""
    for x, (k, g) in zip(xs, geoms.items()):
        body += shapes(g, x, cy, s, 8)
        a, b, c = lab[k]
        body += text(x, cy + 82, a, bold=True) + text(x, cy + 99, b, 11.5, quiet=True) + text(x, cy + 114, c, 11.5, quiet=True)
    for i in range(4):
        body += f'<path d="M{xs[i] + 63} {cy}H{xs[i + 1] - 63}" stroke="{EDGE}" stroke-width="1.25" marker-end="url(#a)"/>'
    legend = ""
    for x, (k, name) in zip([24, 140, 240, 376, 512, 580],
                            [("adv", "Adventitia"), ("med", "Media"), ("pl", "Intima, plaque"),
                             ("core", "Necrotic core"), ("cap", "Cap"), ("sh", "Shoulders")]):
        c, op = COL[k]
        legend += (f'<rect x="{x}" y="{cy + 138}" width="12" height="12" rx="2" fill="{c}" fill-opacity="{op}" '
                   f'stroke="{EDGE}"/>' + text(x + 18, cy + 148, name, 11.5, quiet=True, anchor="start"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 318" font-family="sans-serif">'
            f'<rect width="760" height="318" fill="white"/>'
            f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
            f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{EDGE}"/></marker></defs>'
            + text(24, 28, "The wall remodels outward until the plaque fills 40% of it, then the lumen narrows", 15, True, anchor="start")
            + text(24, 48, "Same scale, 1 mm = 10 units. S0 and the S2 limit are sourced; plaque sizes in S1, S3 and S4 are illustrative.", 11.5, quiet=True, anchor="start")
            + body + legend + "</svg>")


def detail(g):
    cx, cy, s = 250, 300, 34
    body = shapes(g, cx, cy, s, 14)
    def at(phi, r):
        return cx + r * np.sin(phi) * s, cy - (-g["d"] + r * np.cos(phi)) * s
    rl = g["r_l"]
    labels = [(0.15, (rl + g["t_cap"] + rho_iel(g, 0.15) - g["t_base"]) / 2, "core", "Necrotic core", "angle &#934;_C from lumen centre"),
              (-0.3, rl + g["t_cap"] / 2, "cap", "Cap", "thickness t_cap"),
              (g["phi_s"], (rl + rho_iel(g, g["phi_s"])) / 2, "sh", "Shoulders", "steepest thickness change"),
              (0.5, rho_iel(g, 0.5) - g["t_base"] / 2, "pl", "Plaque base", "t_base above the IEL"),
              (2.6, (rl + rho_iel(g, 2.6)) / 2, "pl", "Plaque-free wall", "thinnest intima"),
              (2.0, rho_iel(g, 2.0) + 0.3, "med", "Media", "t_M, IEL to EEL"),
              (2.3, rho_iel(g, 2.3) + T_M + 0.17, "adv", "Adventitia", "t_A, outer boundary")]
    for (phi, r, k, name, sym), y in zip(labels, [110, 160, 210, 260, 330, 390, 440]):
        x0, y0 = at(phi, r)
        c, op = COL[k]
        body += (f'<rect x="552" y="{y - 10}" width="12" height="12" rx="2" fill="{c}" fill-opacity="{op}" stroke="{EDGE}"/>'
                 f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="548" y2="{y - 4}" stroke="{EDGE}"/>'
                 f'<circle cx="{x0:.0f}" cy="{y0:.0f}" r="2.5" fill="{EDGE}"/>'
                 + text(572, y, name, bold=True, anchor="start") + text(572, y + 15, sym, 11.5, quiet=True, anchor="start"))
    body += text(cx, cy + g["d"] * s + 5, "Lumen", 11.5, quiet=True)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 520" font-family="sans-serif">'
            f'<rect width="760" height="520" fill="white"/>'
            + text(24, 28, "Advanced stage: a small off-centre lumen inside an eccentric plaque", 15, True, anchor="start")
            + text(24, 48, "Stage S4 to scale, 1 mm = 34 units; plaque fills 85% of the IEL area (illustrative)", 11.5, quiet=True, anchor="start")
            + body + "</svg>")


def main():
    geoms = {k: build(**v) for k, v in STAGES.items()}
    table = {k: descriptors(g) for k, g in geoms.items()}
    for k, row in table.items():
        print(k, row)
    FIG.mkdir(parents=True, exist_ok=True)
    (FIG / "stages.svg").write_text(strip(geoms))
    (FIG / "stage_s4.svg").write_text(detail(geoms["S4"]))
    (FIG / "stages.json").write_text(json.dumps(table, indent=2))
    print("wrote", FIG / "stages.svg", FIG / "stage_s4.svg", FIG / "stages.json")


if __name__ == "__main__":
    main()
