"""How often must flow be recomputed as the lumen narrows? Recorded fits with
flow feedback (M6), with the time step halved and with flow updated less and
less often (docs/flow-and-mechanics.md). About one minute; not in CI.

    python model/endothelium/flow_exchange.py
"""
import json
from dataclasses import replace

import numpy as np

import endothelium as en
import growth as g
import test_growth as tg
import test_lipid as tl

STRIDE = 4
DAYS = (42, 56)


def cases():
    runs = json.loads((g.HERE / "growth_fits.json").read_text())["runs"]
    for n in ("M6", "M6+M7", "M6+M8"):
        best = min(runs[n]["fits"].values(), key=lambda d: d["objective"])
        yield n, tg.RUNS[n], np.array([best["params"]])
    runs = json.loads((g.HERE / "lipid_fits.json").read_text())["runs"]
    n, k = min(((n, k) for n in runs for k in runs[n] if "M8" in n), key=lambda q: runs[q[0]][q[1]]["objective"])
    yield f"{n} ({k}), M6 added", replace(tl.RUNS[n][0], m6=True), np.array([runs[n][k]["params"]])


def main():
    for name, sw, P in cases():
        print(f"\n{name}")
        ref = None
        for dt, every in ((1.0, 0.0), (0.5, 0.0), (1.0, 24.0), (1.0, 72.0), (1.0, 168.0), (1.0, 336.0)):
            g.FLOW_EVERY_H = every
            r = g.run(P, sw, "vdt", max(DAYS), DAYS, stride=STRIDE, p0=en.M0Params(dt_h=dt))
            g.FLOW_EVERY_H = 0.0
            ref = ref or r
            err = lambda d, k: 100 * np.abs(r[d][k][0] / ref[d][k][0] - 1).max()  # noqa: E731
            if r is ref:
                print("  narrowest lumen left: " + ", ".join(f"{(r[d]['lumen'][0] / (r[d]['lumen'][0] + r[d]['area'][0])).min():.2f} at day {d}" for d in DAYS))
                continue
            print(f"  step {dt} h, flow every {every or dt:g} h: largest error of the intima "
                  + ", ".join(f"{err(d, 'area'):.1f}% at day {d}" for d in DAYS) + f"; of shear {err(42, 'shear_rel'):.0f}% at day 42")


if __name__ == "__main__":
    main()
