"""Numbers behind R15 in docs/pulsation-and-concentrations.md: what it costs to move substances
from one grid to a new one, and how fast the error fades.

    python model/volume/regrid_error.py        (a few seconds)

A wall of 34 um in one dimension. Each new grid has the same voxel size and a random offset.
Amounts are conserved exactly. "Simple": each voxel is flat. "Sloped": each voxel has a limited slope.
Error: sum of absolute differences from the true profile, over the total. Mean of 200 draws of the offsets.
Widths of soft layers are at half height. (First version: median of 40, layers of 5 and 10 um called 6 and 12.)
"""
import numpy as np

WALL = 34.0                                         # um
SPECIES = {"LDL, slow (Truskey 1992)": 5.4e-2, "LDL, fast (Zeng 2007)": 0.593, "10 kDa signal": 27.0}   # um^2/s


def grid(h, off):
    e = np.arange(off, WALL, h)
    return np.r_[0.0, e[(e > 1e-6) & (e < WALL - 1e-6)], WALL]


def slopes(e, c):
    x, w = (e[1:] + e[:-1]) / 2, np.diff(e)
    d = np.diff(c) / np.diff(x)
    s = np.zeros_like(c)
    mid = np.abs(c[2:] - c[:-2]) / (x[2:] - x[:-2])
    s[1:-1] = np.where(d[1:] * d[:-1] > 0, np.sign(d[1:]) * np.minimum(mid, 2 * np.minimum(np.abs(d[1:]), np.abs(d[:-1]))), 0)
    s[0], s[-1] = d[0], d[-1]
    lim = 2 * c / w                                 # no negative concentration
    return np.clip(s, -lim, lim)


def move(e, c, f, sloped):
    """Amounts of the old voxels e cut and handed to the new voxels f."""
    x, s = (e[1:] + e[:-1]) / 2, slopes(e, c) if sloped else np.zeros_like(c)
    a, b = np.maximum(e[:-1], f[:-1, None]), np.minimum(e[1:], f[1:, None])
    part = np.clip(b - a, 0, None)
    return (part * (c + s * ((a + b) / 2 - x))).sum(1) / np.diff(f)


def true(shape, e):
    g = (np.arange(200) + .5) / 200
    return shape(e[:-1, None] + np.diff(e)[:, None] * g).mean(1)


def soft(width):
    return lambda z: np.exp(-4 * np.log(2) * ((z - 12.7) / width) ** 2)


def sharp(width):
    return lambda z: (np.abs(z - 12.7) < width / 2) * 1.0


SHAPES = {"free LDL, falling over 10 um": lambda z: np.exp(-z / 10),
          "held, soft layer, 10 um": soft(10), "held, soft layer, 6 um": soft(6), "held, soft layer, 3 um": soft(3),
          "held, sharp layer, 12 um": sharp(12), "held, sharp layer, 6 um": sharp(6)}


def cost(shape, h, times, sloped, rng):
    out = []
    for _ in range(200):
        e = grid(h, rng.uniform(0, h))
        c = true(shape, e)
        total = (c * np.diff(e)).sum()
        for _ in range(times):
            f = grid(h, rng.uniform(0, h))
            e, c = f, move(e, c, f, sloped)
        assert abs((c * np.diff(e)).sum() / total - 1) < 1e-12
        out.append((np.abs(c - true(shape, e)) * np.diff(e)).sum() / total)
    return 100 * np.mean(out)


def main():
    rng = np.random.default_rng(1)
    print("Error in %, after 1, 3, 5 and 10 new grids")
    for h in (1.5, 3.0):
        for sloped in (False, True):
            print(f"  voxels {h} um, {'sloped' if sloped else 'simple'}")
            for n, f in SHAPES.items():
                print(f"    {n:32s}" + "  ".join(f"{cost(f, h, k, sloped, rng):5.1f}" for k in (1, 3, 5, 10)))
    print("Free substances forget the error: time for it to fall to a third (minutes), by its wavelength")
    for n, D in SPECIES.items():
        print(f"    {n:32s}" + "  ".join(f"{lam:g} um: {(lam / 2 / np.pi) ** 2 / D / 60:.2g}" for lam in (6, 34, 68)))
    print(f"Doublings of the intima, days 14 to 56 (Ding 2010, 21,000 to 171,000 um2): {np.log2(171 / 21):.1f}")


if __name__ == "__main__":
    main()
