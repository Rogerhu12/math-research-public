"""Independent true-initial Cartesian lip rows and full-period background diagnostics."""
import numpy as np
import ruled_closed_lip_system as geometry
import mixed_type_lip_waypoints as control
import mixed_type_lip_transport as full
import positive_macro_lip_transport as charts
import positive_macro_lip_flow as flow
import positive_macro_lip_contacts as contacts
from fractions import Fraction as F

curvature, observed_shape, box, certificate, measure_sections = full.section_integrals(
    geometry, control, full, charts, flow, contacts, F)


def row_comparison(j, b):
    u = j[...,1,:]
    p = j[...,2,:]
    u0 = b[...,1,:]
    p0 = b[...,2,:]
    u = u/np.linalg.norm(u,axis=-1)[...,None]
    u0 = u0/np.linalg.norm(u0,axis=-1)[...,None]
    f = geometry.dot(u,p)
    F = geometry.dot(u0,p0)
    g = geometry.dot(p,p)
    G = geometry.dot(p0,p0)
    W = G-F*F
    if np.min(W)<=0:
        raise ArithmeticError("singular physical initial angular frame")
    a = f-F
    z = (g-G-2*F*a)/W
    return np.stack((.5*(abs(z)+np.sqrt(z*z+4*a*a/W)),abs(a),abs(g-G)),axis=-1)


def measure(world, phases, nx, nq):
    return measure_sections(world, phases, nx, nq, row_comparison)
