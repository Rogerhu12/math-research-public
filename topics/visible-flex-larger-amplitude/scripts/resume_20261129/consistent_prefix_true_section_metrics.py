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
    u,p=j[...,1,:],j[...,2,:]
    u0,p0=b[...,1,:],b[...,2,:]
    s=np.linalg.norm(u,axis=-1);s0=np.linalg.norm(u0,axis=-1)
    if np.minimum(s,s0).min()<=1.e-13:
        raise ArithmeticError("zero represented radial speed")
    tn=u/s[...,None];tn0=u0/s0[...,None]
    a=geometry.dot(tn,p);f=geometry.dot(tn0,p0)
    v=np.linalg.norm(p-a[...,None]*tn,axis=-1)
    w=np.linalg.norm(p0-f[...,None]*tn0,axis=-1)
    if w.min()<=1.e-13:
        raise ArithmeticError("singular represented initial metric")
    r=s/s0;off=(a-r*f)/w
    e=r*r-1;m=r*off;n=off*off+(v/w)**2-1
    op=.5*(abs(e+n)+np.hypot(e-n,2*m))
    return np.stack((op,abs(geometry.dot(u,p)-geometry.dot(u0,p0)),
                    abs(geometry.dot(p,p)-geometry.dot(p0,p0))),axis=-1)


def measure(world, phases, nx, nq):
    return measure_sections(world, phases, nx, nq, row_comparison)
