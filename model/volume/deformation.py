"""From the living vessel to the histological section, and back.

The model runs at in vivo size. Histology sees the vessel after two changes,
which are kept apart because they are physically different:

1. Unloading. On excision the vessel loses pressure and axial tension: it
   shortens (in vivo length / unloaded length = axial_stretch), the lumen
   narrows and the wall thickens. Tissue volume is taken as conserved, so a
   piece of wall that shortens by 1/axial_stretch gains that factor in
   cross-sectional area.
2. Processing. Dehydration and embedding shrink the tissue by a linear factor
   `processing`, taken as equal in all directions.

Together:
    axial length factor        = processing / axial_stretch
    tissue area factor (f)     = axial_stretch * processing**2
    lumen radius factor (c)    = lumen_factor (depends on fixation pressure)

Within a section, a point at radius r from the lumen centre, where the lumen
boundary lies at a(theta), moves to

    r_h = sqrt( (c * a)**2 + f * (r**2 - a**2) )

along the same ray. Every piece of tissue then changes area by exactly f and
the lumen by c**2, whatever the shape of the plaque. One quantity does not
change at all, and is therefore the safest to compare with histology:

    area depth fraction = (r**2 - a**2) / (R**2 - a**2)

with R(theta) the internal elastic lamina: the share of the intima area that
lies between the lumen and the cell, along its ray.

Not modelled (documented limits): different shrinkage of lipid core and
media, folding of the elastic laminae, and any change of angle around the
vessel. Factors marked ASSUMPTION await a measured protocol.
"""
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Protocol:
    name: str
    axial_stretch: float    # in vivo length / unloaded length
    processing: float       # linear shrinkage of processing (1 = none)
    lumen_factor: float     # histological lumen radius / in vivo lumen radius
    note: str = ""

    @property
    def axial_factor(self):
        return self.processing / self.axial_stretch

    @property
    def tissue_area_factor(self):
        return self.axial_stretch * self.processing ** 2

    @property
    def lumen_area_factor(self):
        return self.lumen_factor ** 2


PROTOCOLS = {
    "in_vivo": Protocol("in_vivo", 1.0, 1.0, 1.0, "no deformation"),
    # Ding 2010: perfusion fixation at 100 mmHg in situ, cryosections. Vessel
    # area 204,000 um^2 (radius ~255 um) against 0.50 mm lumen diameter in vivo.
    "pressure_fixed_cryo": Protocol("pressure_fixed_cryo", 1.0, 1.0, 1.0,
                                    "Ding 2010; factors of 1 are an approximation"),
    # Excised, fixed without pressure, paraffin. Axial factor 0.49 from Xing
    # 2018 (51 +/- 20 % longitudinal shrinkage). Lumen factor 0.5: histological
    # radius 125 um (Baetta 2007, derived) against 250 um in vivo (Ding 2010).
    # ASSUMPTION: processing 0.80, which with 0.49 gives axial stretch 1.63.
    "immersion_paraffin": Protocol("immersion_paraffin", 1.63, 0.80, 0.50,
                                   "Xing 2018 (axial); Baetta 2007 and Ding 2010 (lumen); processing ASSUMPTION"),
}


def boundary_radius(mask, x0, y0, v, centre, nbins=360):
    """Largest radius of `mask` voxels in each angular bin around `centre`
    (bins of theta = atan2(x, y), as everywhere in the model). Empty bins are
    filled from their neighbours."""
    ix, iy = np.nonzero(mask)
    out = np.full(nbins, np.nan)
    if len(ix) == 0:
        return np.zeros(nbins)
    x = x0 + (ix + 0.5) * v - centre[0]
    y = y0 + (iy + 0.5) * v - centre[1]
    r = np.hypot(x, y) + v / 2
    b = angle_bin(np.arctan2(x, y), nbins)
    np.fmax.at(out, b, r)
    if np.isnan(out).any():
        idx = np.arange(nbins)
        good = ~np.isnan(out)
        out = np.interp(idx, idx[good], out[good], period=nbins)
    return out


def angle_bin(theta, nbins=360):
    return np.floor((theta + np.pi) / (2 * np.pi) * nbins).astype(int) % nbins


def lumen_centre(lumen_mask, x0, y0, v):
    ix, iy = np.nonzero(lumen_mask)
    if len(ix) == 0:
        return None
    return (x0 + (ix.mean() + 0.5) * v, y0 + (iy.mean() + 0.5) * v)


def to_section(x, y, a_theta, centre, protocol, nbins=360):
    """In vivo in-plane positions -> positions on the slide (same centre)."""
    dx, dy = np.asarray(x) - centre[0], np.asarray(y) - centre[1]
    r = np.hypot(dx, dy)
    a = a_theta[angle_bin(np.arctan2(dx, dy), nbins)]
    c, f = protocol.lumen_factor, protocol.tissue_area_factor
    r_h = np.where(r >= a, np.sqrt((c * a) ** 2 + f * np.clip(r ** 2 - a ** 2, 0, None)), c * r)
    scale = np.divide(r_h, r, out=np.ones_like(r_h), where=r > 0)
    return centre[0] + dx * scale, centre[1] + dy * scale


def area_depth_fraction(x, y, a_theta, iel_theta, centre, nbins=360):
    """Share of the intima area between lumen and cell along its ray (0 at the
    lumen, 1 at the internal elastic lamina); unchanged by the deformation."""
    dx, dy = np.asarray(x) - centre[0], np.asarray(y) - centre[1]
    r2 = dx ** 2 + dy ** 2
    b = angle_bin(np.arctan2(dx, dy), nbins)
    a2, R2 = a_theta[b] ** 2, iel_theta[b] ** 2
    return np.clip(np.divide(r2 - a2, R2 - a2, out=np.full_like(r2, np.nan), where=R2 > a2), 0, 1)
