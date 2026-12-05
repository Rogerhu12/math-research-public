"""Reconstruct either resolution of the saved physical cylinder and rotational reference."""
import json
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy.interpolate import BSpline
from c9e73f4a_true_core_joint import check,HARD,Guide,CoreChart,Shoulder,PhysicalCore,transfer,GUIDE
from c9e73f4a_core_metric_bound import radius_interval,certify


def reopen(source,warm,collar,state,state_sha,material_guide,harmonic):
    _,old=transfer(source,warm);doc=json.loads(check(collar,HARD))
    ar=np.vectorize(Q,otypes=[object])
    pieces=[(Q(b['left']),Q(b['right']),ar(b['coefficients'])) for b in doc['pieces']]
    d=json.loads(check(state,state_sha));physical=PhysicalCore(old,pieces)
    if (d['physical_collar']!=HARD or d['collar_native']!=physical.w or d['return_native']!=physical.H):
        raise ValueError('different physical cylinder')
    g=Shoulder(physical,d['shape_modes'],np.unique(d['shape_knots']),d['shape'])
    if not np.array_equal(g.base.release_coefficients,np.asarray(d['patch_fourier'])):
        # Replaying saved finite Fourier columns is part of the actual definition
        # when a different BLAS rounds their original generation differently.
        g.base.release_coefficients=np.asarray(d['patch_fourier'])
    guide=Guide.read(material_guide,d['guide'])
    for radial in (20,40):
        ch=CoreChart(g,guide,d['coordinate_modes'],radial)
        if np.array_equal(ch.V.t,d['material_knots']):break
    else:raise ValueError('cannot reconstruct saved material basis')
    q=np.array(d['metric_knots']);ch.R=BSpline(q,np.eye(len(q)-4)[:,2:-3],3)
    ch.nr=ch.R.c.shape[1];ch.n=ch.nv+ch.nq+2*ch.nr;ch.area_integral=ch.R.integrate(ch.flat,1.)
    for k,p in (('L','meridian_scale'),('rho','cap_rho'),('hard','fixed_flat_reference'),('transition','gate_end')):
        if getattr(ch,k)!=d[p]:raise ValueError('changed frozen reference '+k)
    if abs(ch.fixed_radius-d['physical_arclength_radius_approximation'])>4e-15:raise ValueError('physical perimeter mismatch')
    ch.fixed_radius=d['physical_arclength_radius_approximation']
    ch.guide.t=np.unique(np.r_[guide.t,Guide.read(harmonic,GUIDE).t])
    c=np.array(d['coordinates_and_fixed_metric'])
    if len(c)!=ch.n:raise ValueError('wrong actual state dimension')
    radius=radius_interval(pieces[0]);audit=certify(ch,c,radius)
    return g,ch,c,guide,radius,audit
