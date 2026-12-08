"""Wall shear stress along the vessel, from the label volume.

Steady Poiseuille flow in a tube of the local lumen area:

    tau = 4 * mu * Q / (pi * r**3),   r = sqrt(lumen area / pi)

Time-averaged shear, as in Xing 2018, who also argue that steady flow and a
Newtonian fluid are adequate for the mouse common carotid. Valid for slowly
varying, roughly round lumens; not for the jet and recirculation downstream
of the collar, which this formula cannot represent (documented limit).

Units: micrometres in, pascal out (1 Pa = 10 dyn/cm^2).
"""
import numpy as np

import generate_volume as gv

VISCOSITY_PA_S = 3.5e-3          # Xing 2018; Ding 2010 (0.035 poise)
# Mean flow in the right common carotid, mm^3/s (Xing 2018, n = 7, tapered cast).
FLOW_BASELINE_MM3_S = 38.4
# Flow after device placement relative to baseline. Constrictive collar:
# peak velocity upstream fell from 1.21 to 0.46 m/s at unchanged diameter
# (Ding 2010, day 2), so 0.38. Tapered cast: 28.0 / 38.4 = 0.73 (Xing 2018).
FLOW_FACTOR_COLLAR = 0.38


def lumen_radius(labels, meta):
    """Equivalent lumen radius (um) in each slice along z."""
    area = (labels == gv.R["lumen"]).sum(axis=(1, 2)) * meta["voxel_um"] ** 2
    return np.sqrt(area / np.pi)


def poiseuille(flow_mm3_s, radius_um, viscosity=VISCOSITY_PA_S):
    r = np.asarray(radius_um, dtype=float) * 1e-6
    q = flow_mm3_s * 1e-9
    return np.divide(4 * viscosity * q, np.pi * r ** 3, out=np.full(r.shape, np.inf), where=r > 0)


def profile(labels, meta, flow_mm3_s):
    """z (um) and wall shear stress (Pa) in each slice."""
    v = meta["voxel_um"]
    z = meta["origin_um"][0] + (np.arange(labels.shape[0]) + 0.5) * v
    return z, poiseuille(flow_mm3_s, lumen_radius(labels, meta))
