"""How wrong may shear be? The recorded fits of flow_exchange.py, with flow
updated only when the lumen area has changed by 3% (3 days at most), then with
a constant error on shear (docs/heartbeat-and-growth.md, amendment). Compared
every day from day 14 to day 56, or until three quarters of the lumen are gone.
A few seconds; not in CI.

    python model/endothelium/flow_limits.py
"""
import numpy as np

import growth as g
from flow_exchange import STRIDE, cases

DAYS = tuple(range(14, 57))
CLOSED = 0.25


def run(P, sw, days, every=0.0, frac=0.0, bias=0.0):
    g.FLOW_EVERY_H, g.FLOW_AREA_FRAC, g.SHEAR_BIAS = every, frac, bias
    try:
        return g.run(P, sw, "vdt", max(days), days, stride=STRIDE), g.FLOW_SOLUTIONS[0]
    finally:
        g.FLOW_EVERY_H = g.FLOW_AREA_FRAC = g.SHEAR_BIAS = 0.0


def main():
    for name, sw, P in cases():
        ref, _ = run(P, sw, DAYS)
        left = {d: (ref[d]["lumen"][0] / (ref[d]["lumen"][0] + ref[d]["area"][0])).min() for d in DAYS}
        days = [d for d in DAYS if left[d] >= CLOSED]
        print(f"\n{name}: compared to day {days[-1]}, narrowest lumen left {left[days[-1]]:.2f}")

        def worst(r, key):
            return max(100 * np.abs(r[d][key][0] / ref[d][key][0] - 1).max() for d in days)
        for label, kw in (("3% of the lumen, 3 days at most", dict(every=72.0, frac=0.03)),
                          *((f"shear {100 * b:+.0f}% throughout", dict(bias=b)) for b in (-0.10, -0.05, 0.05, 0.10, 0.20))):
            r, n = run(P, sw, days, **kw)
            print(f"  {label:34s} intima off by {worst(r, 'area'):5.1f}% at most, shear by {worst(r, 'shear_rel'):5.1f}%" + (f", {n} solutions" if kw.get("frac") else ""))


if __name__ == "__main__":
    main()
