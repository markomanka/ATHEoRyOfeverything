"""Flow and wall numbers behind docs/flow-and-mechanics.md (arithmetic, no
simulation): Reynolds and Womersley numbers, entrance length, pressure lost in
the collar and the fall in flow it can explain, and the stiffness of the mouse
carotid: published model inputs against constants measured in single vessels.

    python model/volume/flow_numbers.py
"""
import numpy as np

import shear

RHO = 1050.0                      # kg/m^3 (Patel 2021)
MU = shear.VISCOSITY_PA_S
R0 = 250.0                        # um, in vivo lumen radius (Ding 2010)
R_COLLAR = 134.0                  # um, lumen radius inside the collar of our geometry (register)
L_COLLAR = 3.0                    # mm (Baetta 2007)
P_MEAN = 80.0                     # mmHg (Ding 2010)
MMHG = 133.322
# Measured constants, one row per vessel: c, c1 and c2 along, c1 and c2 around,
# c1 and c2 diagonal (kPa and none), angle of the diagonal fibres (degrees).
EBERTH_WT = (                     # wild type; Supplemental Table 1 of Eberth 2009a
    (2.081, 7.558, 0.091, 10.846, 0.012, 0.662, 0.670, 27.58), (4.105, 5.101, 0.159, 0.000, 1.690, 1.322, 0.448, 44.16),
    (24.292, 0.469, 0.493, 1.873, 0.278, 0.021, 1.425, 39.98), (1.348, 1.792, 0.316, 3.021, 0.001, 0.503, 0.322, 30.20),
    (13.577, 0.757, 0.519, 9.419, 0.018, 1.394, 0.670, 34.45), (0.034, 0.000, 2.942, 0.014, 1.827, 0.091, 1.838, 37.56),
    (12.728, 0.055, 1.016, 3.772, 0.001, 0.047, 0.992, 34.12))
FERRUZZI_HET = (                  # mgR/+, same mechanics as wild type; Table 2 of Ferruzzi 2011
    (2.347, 5.635, 0.0, 8.291, 0.0, 2.490, 0.432, 30.381), (3.487, 15.036, 0.022, 1.622, 0.027, 0.010, 1.263, 24.621),
    (3.849, 8.996, 0.215, 3.040, 2.99e-3, 7.65e-6, 2.571, 28.962), (4.721, 15.204, 0.058, 3.613, 5.56e-3, 0.010, 1.321, 23.837),
    (1.393, 14.089, 0.067, 4.387, 0.0, 8.39e-3, 1.039, 25.978), (11.732, 14.058, 0.031, 8.789, 0.016, 0.012, 1.313, 27.055),
    (25.280, 1.652, 0.213, 15.128, 0.046, 0.385, 0.915, 37.484))
R_UNLOADED = 197.0                # um, outer radius at rest (Ferruzzi 2011: diameter 394 um)
OGDEN = ((20.56, 1e-5), (0.785, 10.10))   # mu, alpha (Patel 2021; units not stated there)


def womersley(r_um, bpm):
    return r_um * 1e-6 * np.sqrt(2 * np.pi * bpm / 60 * RHO / MU)


def stress(stretch, radial):
    """Cauchy stress (same units as mu) of a thin incompressible tube, radial stress zero."""
    return sum(2 * m / a * (stretch ** a - radial ** a) for m, a in OGDEN)


def solve(f, x):
    """Newton with a numerical Jacobian."""
    x = np.array(x, float)
    for _ in range(100):
        y = np.array(f(x))
        J = np.array([(np.array(f(x + d)) - y) / 1e-6 for d in np.eye(x.size) * 1e-6]).T
        step = np.linalg.solve(J, y)
        x = x - np.clip(step, -0.1, 0.1)
        if np.abs(step).max() < 1e-10:
            return x
    raise RuntimeError("no convergence")


def distension(r_um, h_um, p1, p2, axial_kpa=40.0):
    """Circumferential and axial stretch at p1 (mmHg), and % rise of radius from p1 to p2."""
    kpa = MMHG / 1000
    lt, lz = solve(lambda v: (stress(v[0], 1 / (v[0] * v[1])) - p1 * kpa * r_um / h_um,
                              stress(v[1], 1 / (v[0] * v[1])) - axial_kpa), (1.4, 1.3))
    q = solve(lambda v: (stress(lt * v[0], 1 / (lt * v[0] * lz)) - p2 * kpa * r_um / h_um * v[0] ** 2,), (1.05,))[0]
    return lt, lz, 100 * (q - 1)


def four_fibre(p, lt, lz):
    """Stress around and along (kPa) at stretches lt and lz; Eberth 2009a, Ferruzzi 2011 eq. 4."""
    c, a1, a2, b1, b2, d1, d2, angle = p
    s2 = np.sin(np.radians(angle)) ** 2
    lr2 = 1 / (lt * lz) ** 2
    i4 = lz ** 2 * (1 - s2) + lt ** 2 * s2
    diagonal = 2 * d1 * (i4 - 1) * np.exp(d2 * (i4 - 1) ** 2)
    around = c * (lt ** 2 - lr2) + b1 * (lt ** 2 - 1) * np.exp(b2 * (lt ** 2 - 1) ** 2) * lt ** 2 + diagonal * lt ** 2 * s2
    along = c * (lz ** 2 - lr2) + a1 * (lz ** 2 - 1) * np.exp(a2 * (lz ** 2 - 1) ** 2) * lz ** 2 + diagonal * lz ** 2 * (1 - s2)
    return around, along


def bisect(f, a, b):
    fa = f(a)
    if fa * f(b) > 0:
        return np.nan
    for _ in range(80):
        m = (a + b) / 2
        if fa * f(m) <= 0:
            b = m
        else:
            a, fa = m, f(m)
    return m


def living_vessel(p, lz, lumen_um=R0, at_mmhg=91.0):
    """The wall at rest was not reported, so it is set to give the lumen radius of
    the living vessel at diastole. Returns wall (um) and stress along (kPa) at
    diastole, and % widening from 82 to 110 mmHg."""
    def state(mmhg, H):
        def shape(lt):
            h = H / (lt * lz)
            return lt * (R_UNLOADED - H / 2) - h / 2, h
        lt = bisect(lambda x: four_fibre(p, x, lz)[0] - mmhg * MMHG / 1000 * shape(x)[0] / shape(x)[1], 1.0, 3.0)
        return shape(lt) + (lt,)
    H = bisect(lambda x: state(at_mmhg, x)[0] - lumen_um, 45.0, 180.0)
    if np.isnan(H):
        return np.full(3, np.nan)
    _, h, lt = state(at_mmhg, H)
    return np.array([h, four_fibre(p, lt, lz)[1], 100 * (state(110, H)[0] / state(82, H)[0] - 1)])


def main():
    q0 = shear.FLOW_BASELINE_MM3_S
    print("Flow")
    for name, q, r in (("baseline", q0, R0), ("upstream of the collar", 0.38 * q0, R0), ("inside the collar", 0.38 * q0, R_COLLAR)):
        u = q * 1e-9 / (np.pi * (r * 1e-6) ** 2)
        re = RHO * u * 2 * r * 1e-6 / MU
        print(f"  {name:24s} Re {re:5.1f}  Womersley {womersley(r, 500):.2f} at 500 beats/min, {womersley(r, 600):.2f} at 600  "
              f"entrance length {0.06 * re * 2 * r:4.0f} um  shear {shear.poiseuille(q, r):5.1f} Pa")

    print("Collar as a resistance in series, Poiseuille, 80 mmHg over the circuit")
    k = 8 * MU * L_COLLAR * 1e-3 / np.pi
    base = P_MEAN * MMHG / (q0 * 1e-9)
    extra = k * ((R_COLLAR * 1e-6) ** -4 - (R0 * 1e-6) ** -4)
    print(f"  pressure lost in the collar at 0.38 of the flow: {0.38 * q0 * 1e-9 * k * (R_COLLAR * 1e-6) ** -4 / MMHG:.0f} mmHg")
    print(f"  flow left by a lumen of {2 * R_COLLAR:.0f} um: {base / (base + extra):.2f} of baseline")
    need = (k / (base * (1 / 0.38 - 1) + k * (R0 * 1e-6) ** -4)) ** 0.25 * 1e6
    print(f"  lumen needed to leave 0.38: {2 * need:.0f} um, with shear inside {0.38 * (R0 / need) ** 3:.1f} times baseline (measured 2.7 to 3.6)")

    print("Stiffness of Patel 2021, thin tube, mu read as kPa")
    for r, h, p1, p2 in ((250, 50, 82, 110), (275, 50, 82, 110), (275, 28, 91, 124)):
        lt, lz, d = distension(r, h, p1, p2)
        print(f"  radius {r}, wall {h} um, {p1} to {p2} mmHg: stretch {lt:.2f} around, {lz:.2f} along; radius +{d:.1f}%")

    print("Wild-type carotid of Eberth 2009, from the printed stresses (117 and 188 kPa at 91 and 124 mmHg)")
    k1, k2 = 117 / (91 * MMHG / 1000), 188 / (124 * MMHG / 1000)
    ratio = np.sqrt((2 / k1 + k1 ** -2) / (2 / k2 + k2 ** -2))
    print(f"  radius over wall {k1:.1f} and {k2:.1f}; radius +{100 * (ratio - 1):.0f}% from 91 to 124 mmHg; "
          f"wall {250 / k1:.0f} to {300 / k1:.0f} um for a radius of 250 to 300 um")

    print("Measured constants, vessel by vessel, lumen radius 250 um at 91 mmHg: wall, stress along, widening from 82 to 110 mmHg")
    for name, rows, lz in (("Eberth 2009a, wild type", EBERTH_WT, 1.71), ("Ferruzzi 2011, mgR/+", FERRUZZI_HET, 1.69)):
        v = np.array([living_vessel(p, lz) for p in rows])
        ok = v[~np.isnan(v[:, 0])]
        m, lo, hi = np.median(ok, 0), ok.min(0), ok.max(0)
        print(f"  {name}, {len(ok)} of {len(rows)} vessels: wall {m[0]:.0f} um ({lo[0]:.0f} to {hi[0]:.0f}); along {m[1]:.0f} kPa "
              f"({lo[1]:.0f} to {hi[1]:.0f}); widening {m[2]:.0f}% ({lo[2]:.0f} to {hi[2]:.0f})")
    v = living_vessel(np.mean(EBERTH_WT, 0), 1.71)
    print(f"  average of Eberth's constants, not to be used: along {v[1]:.0f} kPa, widening {v[2]:.0f}%")


if __name__ == "__main__":
    main()
