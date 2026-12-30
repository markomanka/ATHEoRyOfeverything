"""Numbers behind docs/heartbeat-and-growth.md (arithmetic, no simulation): what
the heartbeat does to the wall of the healthy mouse carotid outside and inside
the collar, whether two still states are enough, and how fast growth changes
shear, stress and the position of the cells.

    python model/volume/heartbeat_numbers.py
"""
import numpy as np

import flow_numbers as fn

DIA, SYS = 77.5, 120.0            # mmHg, normal carotid (Eberth 2009b, Table 1)
PULSE_HZ = 500 / 60
LOSS = 9.0                        # mmHg lost in the collar at 0.38 of the flow (flow_numbers.py)
KPA = fn.MMHG / 1000
GROWTH = 1800.0                   # um^2 of section per day, weeks 4 to 8 (Ding 2010, stained lipid; the intima grows faster: docs/corrections-2026-12-30.md, row 11)
MU, RHO = fn.MU, fn.RHO


def vessel(p, lz):
    """Radius (um), wall (um) and mean stress around (kPa) as functions of pressure."""
    def shape(lt, H):
        h = H / (lt * lz)
        return lt * (fn.R_UNLOADED - H / 2) - h / 2, h

    def state(mmhg, H):
        lt = fn.bisect(lambda x: fn.four_fibre(p, x, lz)[0] - mmhg * KPA * shape(x, H)[0] / shape(x, H)[1], 1.0, 3.0)
        r, h = shape(lt, H)
        return np.array([r, h, mmhg * KPA * r / h])
    H = fn.bisect(lambda x: state(91.0, x)[0] - fn.R0, 45.0, 180.0)
    return None if np.isnan(H) else lambda mmhg: state(mmhg, H)


def beat(s, dia, sys):
    """Mean, peak and amplitude of the stress (kPa), and cyclic stretch (%)."""
    a, m, b = s(dia), s(dia + (sys - dia) / 3), s(sys)
    return np.array([m[2], b[2], b[2] - a[2], 100 * (b[0] / a[0] - 1)])


def show(name, v):
    m, lo, hi = np.median(v, 0), v.min(0), v.max(0)
    print(f"  {name:44s}" + "  ".join(f"{a:5.1f} ({b:.1f} to {c:.1f})" for a, b, c in zip(m, lo, hi)))


def main():
    rows = [(p, 1.71) for p in fn.EBERTH_WT] + [(p, 1.69) for p in fn.FERRUZZI_HET]
    ves = [v for v in (vessel(p, lz) for p, lz in rows) if v]
    print(f"Healthy carotid, {len(ves)} measured vessels, median (range)")
    print("  place                                       mean stress kPa, peak stress kPa, amplitude kPa, cyclic stretch %")
    up = np.array([beat(s, DIA, SYS) for s in ves])
    show(f"upstream, {DIA:g} to {SYS:g} mmHg", up)
    same = np.array([beat(s, DIA - LOSS, SYS - LOSS) for s in ves])
    mean = DIA + (SYS - DIA) / 3 - LOSS
    half = np.array([beat(s, mean - (SYS - DIA) / 6, mean + (SYS - DIA) / 3) for s in ves])
    show("downstream, same pulse, 9 mmHg lower", same)
    show("downstream, pulse halved, 9 mmHg lower", half)
    for n, v in (("same pulse", same), ("pulse halved", half)):
        print(f"  downstream over upstream, {n}: " + ", ".join(
            f"{k} {x:.2f}" for k, x in zip(("mean", "peak", "amplitude", "stretch"), np.median(v / up, 0))))
    print("  inside a rigid collar: the wall cannot widen, so cyclic stretch is 0 and the collar carries the pulse")

    print("Are two still states enough?")
    s = ves[int(np.argsort(up[:, 3])[len(ves) // 2])]
    a, b = s(DIA), s(SYS)
    area = (b[0] / a[0]) ** 2 - 1
    c = np.sqrt((SYS - DIA) * fn.MMHG / RHO / area)
    wave = c / PULSE_HZ * 1e3
    w = 2 * np.pi * PULSE_HZ
    inertia = RHO * a[1] * 1e-6 * w ** 2 * (b[0] - a[0]) / 2 * 1e-6
    al = fn.womersley(fn.R0, 500)
    print(f"  speed of the pulse {c:.1f} m/s, wavelength {wave:.0f} mm: delay over 10 mm of carotid {360 * 10 / wave:.0f} degrees of the beat")
    print(f"  force needed to accelerate the wall: {inertia / ((SYS - DIA) / 2 * fn.MMHG):.0e} of the pulse pressure")
    from scipy.special import jv
    z = al * np.exp(0.75j * np.pi)
    f10 = 2 * jv(1, z) / (z * jv(0, z))
    lag = np.degrees(np.angle(f10 / (1 - f10) * 1j))
    print(f"  Womersley {al:.2f}: shear leads flow by {lag:.0f} degrees at the first harmonic")

    print("Growth between two solutions of flow")
    r, h, _ = s(DIA + (SYS - DIA) / 3)
    lumen, wall = np.pi * r ** 2, np.pi * ((r + h) ** 2 - r ** 2)
    print(f"  lumen {lumen:.0f} um^2, wall {wall:.0f} um^2")
    for d in (1, 3, 7):
        g = GROWTH * d
        ri = np.sqrt(r ** 2 - g / np.pi)
        print(f"  {d} days at {GROWTH:.0f} um^2/day: surface moves {r - ri:.1f} um, lumen area {-100 * g / lumen:.1f}%, "
              f"shear {100 * ((r / ri) ** 3 - 1):+.0f}%, stress averaged over the thicker wall {100 * (ri / r * h / (h + r - ri) - 1):+.0f}%")
    g = 0.03 * lumen
    ri = np.sqrt(r ** 2 - g / np.pi)
    print(f"  at the limit of 3% of the lumen: {g:.0f} um^2, surface moves {r - ri:.1f} um, stress {100 * (ri / r * h / (h + r - ri) - 1):+.0f}%")
    print("  stress averaged over wall and intima, if the outer wall stays put, against the healthy vessel:")
    for g in (10e3, 38e3, 72e3, 146e3):
        ri = np.sqrt(r ** 2 - g / np.pi)
        print(f"    intima {g:6.0f} um^2: lumen left {100 * (1 - g / lumen):.0f}%, stress {ri / r * h / (h + r - ri):.2f}, shear at the same flow {(r / ri) ** 3:.1f}")

    print("Eberth 2009b, Table 1: does a stress target or a pulse rule explain the banded mice?")
    for n, sy, di, hh, rr in (("normal", 120, 77.5, 24.8, 242), ("right, high pulse", 124, 67.7, 88.1, 295.5), ("left, low pulse", 94.6, 67.9, 41.6, 205)):
        m = di + (sy - di) / 3
        print(f"  {n:18s} pulse {sy - di:4.1f}, mean {m:5.1f} mmHg, wall {hh:4.1f} um, stress {m * KPA * rr / hh:4.0f} kPa")


if __name__ == "__main__":
    main()
