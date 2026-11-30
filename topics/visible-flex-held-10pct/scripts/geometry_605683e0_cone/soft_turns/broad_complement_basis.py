"""Material-angle unknowns supported on the whole complement of the protected circle arc."""
from functools import partial
from types import MethodType

import numpy as np

import broad_protected as broad
from material_complement import compensate
from physical_gap_protected import get_cell,replace_cell


def reference(row,parameters,scale):
    return dict(q=row["actual_primary"],coefficients=(parameters[1:]*scale).tolist(),
                source=row["raw_sha256"],gap_rate=row["support_gap_lambda_derivative"],
                transition=row.get("broad_outer_transition",.65))


def basis(t,L,U,m):
    t=np.asarray(t,float);left=t<=L;u=np.where(left,t,2*L-t)
    width=.22*U
    x=np.clip((u-(U-width))/width,0.,1.)
    w=1.-x**5*(126.+x*(-420.+x*(540.+x*(-315.+70.*x))))
    a=x*(1.-x);b=1.-2.*x
    d1=-630.*a**4/width
    d2=-2520.*a**3*b/width**2
    d3=-2520.*(3.*a*a*b*b-2.*a**3)/width**3
    w=np.where(u>=U,0.,w)
    k=(np.arange(1,m+1)*np.pi/U)[:,None]
    c=(2.*np.arange(1,m+1)-1./(2.*np.arange(1,m+1)))[:,None]
    z=k*u[None,:];si=np.sin(z);co=np.cos(z)
    s0=c*w*si
    s1=c*(d1*si+k*w*co)
    s2=c*((d2-k*k*w)*si+2*k*d1*co)
    s3=c*((d3-3*k*k*d1)*si+(3*k*d2-k**3*w)*co)
    return np.where(left,s0,-s0),s1,np.where(left,s2,-s2),s3


def supplement(obj,anchor,fixed_gap=None):
    original=obj.initial.__func__;factory=get_cell(original,"PlanarSupportCore")
    lam=factory.flattening_settings["homotopy"]
    def core(q,corrections=(),base_mode=2):
        a=np.asarray(corrections,float);m=len(a)+1
        anchor_a=np.zeros_like(a);saved=np.asarray(anchor["coefficients"])
        if len(saved)>len(a):raise ValueError("Cannot truncate the anchored physical material curve")
        anchor_a[:len(saved)]=saved
        q0=anchor["q"]
        c=factory(float(q0-np.sum(anchor_a[1::2])),anchor_a,base_mode)
        L=c.halfperiod;U=L-c.halfwidth;delta=np.r_[q-q0,a-anchor_a]
        old=c._phase_fields
        def phase(t):
            f=old(t);B0,B1,B2,B3=basis(t,L,U,m)
            f["phi"]+=delta@B0;f["kappa"]+=delta@B1
            f["kappa_u"]+=delta@B2;f["kappa_uu"]+=delta@B3
            f["phi_p"]=B0.copy();f["kappa_p"]=B1.copy()
            return f
        c._phase_fields=phase
        j=np.arange(1,m+1);k=j*np.pi/U;scale=2*j-1./(2*j);width=.22*U
        # |(w sin(ku))''| <= |w''| + 2 k |w'| + k^2 over the whole arc.
        extra=float(abs(delta)@(scale*(39.375/width**2+2*k*(630/256)/width+k*k)))
        prior_bound=c._bound_provider
        def guard(raw):
            low,high=prior_bound(raw)
            return low+extra,high
        c._bound_provider=guard
        c.additional_gap_breaks=[U*(1.-.22)]
        c._integration_grid=np.unique(np.r_[c._integration_grid,U*(1.-.22),2*L-U*(1.-.22)])
        c=(compensate(c,broad.target(q,lam),broad.ETA,broad.GROWTH) if fixed_gap is None
           else compensate(c,float(fixed_gap),broad.ETA,0.,0.))
        c.local_material_anchor=anchor;c.local_material_coefficients=delta.copy()
        return c
    obj.initial=MethodType(replace_cell(original,"PlanarSupportCore",core),obj)


def install(anchor):
    broad.core_control=partial(supplement,anchor=anchor)
