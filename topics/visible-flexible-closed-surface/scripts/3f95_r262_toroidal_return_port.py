#!/usr/bin/env python3
"""Actual R351 toroidal return pieces. All vector jets use the rotating cylindrical frame."""
from fractions import Fraction
import numpy as np

FAMILIES = {"narrow": (Fraction(3, 8), Fraction(1, 2)),
            "wide": (Fraction(9, 20), Fraction(3, 5))}
TOP = Fraction(7, 5)


def physical_jets(height, u, family="wide"):
    """Return Cartesian d_s^a d_u^b Y in (e_r,e_u,e_z), a,b=0,1,2; s increases downward."""
    if family not in FAMILIES or not 0 <= height <= float(TOP):
        raise ValueError("Return suffix requires a named family and 0 <= height <= 7/5")
    b, _ = FAMILIES[family]
    t = max(0., height - 1.)
    radial = (float(b) + 2*t**3, -6*t*t, 12*t)
    vertical = (height, -1., 0.)
    angles = np.asarray(u)
    if angles.ndim != 1:
        raise ValueError("Material angles must be a flat vector")
    jets = np.zeros((3, 3, len(angles), 3))
    for a, (p, z) in enumerate(zip(radial, vertical)):
        jets[a, 0, :, 0] = p
        jets[a, 0, :, 2] = z
        jets[a, 1, :, 1] = p
        jets[a, 2, :, 0] = -p
    return jets


def fixed_metric(height, family="wide"):
    """Physical metric entries E,F,G for s=constant-height and the material angle u."""
    z = np.asarray(height)
    if family not in FAMILIES or np.any(z < 0) or np.any(z > float(TOP)):
        raise ValueError("Height outside the named physical suffix")
    b, _ = FAMILIES[family]
    t = np.maximum(0., z - 1.)
    radius = float(b) + 2*t**3
    return np.stack((1 + 36*t**4, np.zeros_like(radius), radius**2), axis=-1)


class RightPort:
    """The actual right(end,scale,shift,u) adapter for the original bridge field."""
    def __init__(self, family="wide"):
        if family not in FAMILIES:
            raise ValueError("Unknown return suffix")
        self.family = family

    def right(self, end, scale, shift, u):
        if scale != 1 or shift != 0:
            raise ValueError("The proved material registration uses unit scale and zero shift")
        return physical_jets(end, u, self.family)
