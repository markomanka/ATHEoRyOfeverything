"""How fast the intima grows, and what follows for the wall, the flow solutions and the grid of the substances.
Numbers behind the amendments of 1 January 2027 in docs/heartbeat-and-growth.md and
docs/pulsation-and-concentrations.md (docs/corrections-2026-12-30.md, row 11). A few seconds; not in CI.

    python model/volume/growth_rate_numbers.py
"""
import numpy as np

R = 250.8            # um, lumen radius at mean pressure (heartbeat_numbers.py)
T_INTIMA = 1.0       # um, healthy intima (generate_volume.py, assumption)
WALL = 56223.0       # um^2, healthy wall at mean pressure (heartbeat_numbers.py)
END = 0.75           # the run ends when three quarters of the lumen are gone (heartbeat-and-growth.md, section 11)
STAIN = 1800.0       # um^2 of section per day: lipid stain, Ding 2010, days 28 to 56 (the rate used until now)
DING = (171e3 - 75e3) / 28        # intima, Ding 2010, days 28 to 56
VDT = (146e3 - 34e3) / 21         # intima, von der Thusen 2001, weeks 3 to 6
LIFE = (1.3, 2.0)    # areas on sections over areas in life (docs/translation-ledger.md, E1)
LUMEN = np.pi * R ** 2
A0 = np.pi * ((R + T_INTIMA) ** 2 - R ** 2)
FAST = VDT / LIFE[0]


def remakes(depth, stop, lamina=1.0):
    """Times a voxel doubles while the intima grows from healthy to `stop` of the space inside the lamina,
    if all growth is division or swelling within `depth` under the surface. Worst case: entry at the surface stretches nothing."""
    riel = (R + T_INTIMA) * np.sqrt(lamina)
    a, n, end = A0, 0.0, stop * np.pi * riel ** 2
    while a < end:
        r = np.sqrt(max(riel ** 2 - a / np.pi, 0.0))
        n += 1.0 / (np.pi * ((r + min(depth, riel - r)) ** 2 - r ** 2)) / np.log(2)
        a += 1.0
    return n


if __name__ == "__main__":
    print("Growth of the intima, um^2 of section per day")
    print(f"  lipid stain, used until now {STAIN:.0f}; intima: Ding {DING:.0f}, von der Thusen {VDT:.0f}")
    print(f"  in life, sections overstating by {LIFE[0]} to {LIFE[1]}: {DING / LIFE[1]:.0f} to {FAST:.0f}; over the old rate: up to {FAST / STAIN:.1f} times")
    print("The wall between two flow solutions (lumen radius %.1f um)" % R)
    for g in (STAIN, DING / LIFE[1], FAST):
        print(f"  at {g:.0f}: {R - np.sqrt(R * R - 3 * g / np.pi):.1f} um in three days ({100 * 3 * g / LUMEN:.1f}% of the lumen); 3% of the lumen after {0.03 * LUMEN / g:.1f} days; "
              f"held substances diluted by {100 * (1 - 1 / (1 + g / WALL)):.1f}% a day")
    k = 1 - np.sqrt(0.97)
    print(f"  3% of the lumen moves the surface {R * k:.1f} um, and 5 um at a radius of {5 / k:.0f} um, if growth is even around the circumference")
    for f in (0.75, 0.5, 0.25):
        print(f"    lesion on {f:.2f} of the circumference: {R * k / f:.1f} um there")
    print("Flow solutions by the 3% rule, relative to the lumen at the last solution")
    for stop in (END, 0.85, 0.98):
        gap = 24 * 0.03 * (1 - stop) * LUMEN / FAST
        print(f"  to {100 * stop:.0f}% closed: {np.log(1 - stop) / np.log(0.97):.0f} solutions; at the end one every {gap:.1f} hours at {FAST:.0f}")
    print(f"  one hour of growth at {FAST:.0f} equals 3% of the lumen when {100 * (1 - FAST / 24 / 0.03 / LUMEN):.1f}% is closed")
    print("Times the grid of the substances is made again (a voxel has doubled)")
    print(f"  Ding, intima, days 14 to 56: {np.log2(171 / 21):.1f} doublings ({np.log2(171 / 29):.1f} to {np.log2(171 / 13):.1f} within the standard error of day 14); lipid stain {np.log2(0.42 * 171 / (0.06 * 21)):.1f}")
    for stop in (END, 0.98):
        row = ", ".join(f"{'all' if d > 1e8 else f'{d:.0f} um'}: {remakes(d, stop):.1f}" for d in (1e9, 50, 40, 30, 20, 10))
        print(f"  healthy wall to {100 * stop:.0f}% closed, by depth of the growing layer: {row}")
    print(f"  the same with the space inside the lamina doubled, growth throughout: {remakes(1e9, END, 2.0):.1f} and {remakes(1e9, 0.98, 2.0):.1f}")
