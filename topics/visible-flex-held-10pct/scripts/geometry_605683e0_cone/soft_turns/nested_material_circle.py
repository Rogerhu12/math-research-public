"""Short exact circle on a smaller subarc of an actually solved material core, preserving the original outer phase."""
from copy import copy
from functools import partial
from types import MethodType

import numpy as np

import broad_protected as broad
from material_complement import compensate
from physical_gap_protected import get_cell,replace_cell


def reference(row):
    if row.get("complement_core_anchor") or row.get("nested_window_anchor"):
        raise ValueError("The inner reference must be the original saved physical support chart")
    return dict(source=row["raw_sha256"],lam=row["protection_homotopy"],G=row["frozen_core_gap"],
                S=row["material_halfwidth"],b=row["broad_outer_transition"],k=row["target_curvature"],
                eta=row["material_tent_transition"])


def cutoff(u,L,S,b):
    x=np.asarray(u,float)-L;z=np.abs(x);t=np.clip((z-S)/b,0.,1.);a=t*(1-t);side=np.sign(x)
    t0=np.minimum(t,1-t)
    sm=t0**5*(126+t0*(-420+t0*(540+t0*(-315+70*t0))))
    w=np.where(t<=.5,1-sm,sm)
    wp=-630*a**4*side/b
    wpp=-2520*a**3*(1-2*t)/b**2
    wppp=-2520*(3*a**2*(1-2*t)**2-2*a**3)*side/b**3
    return w,wp,wpp,wppp


def finish(inner,a,lam,G,S,b,k):
    L=inner.halfperiod
    if not (0<S and 0<b and S+b<a["S"] and k==a["k"] and a["lam"]<1):
        raise ValueError("The short transition must lie strictly inside the old true flattening sector")
    sigma=(lam-a["lam"])/(1-a["lam"]);c=copy(inner);old=inner._phase_fields
    c.halfwidth=S;c.transition=b;c.k=k;c.target_curvature=k;c.homotopy=lam
    def phase(t):
        v=old(t);chi,cp,cpp,cppp=cutoff(t,L,S,b);d=L+k*(t-L)-v["phi"];dk=k-v["kappa"]
        oldku=v["kappa_u"].copy();oldkp=v["kappa_p"].copy();oldpp=v["phi_p"].copy()
        f=1-sigma*chi
        v["phi"]+=sigma*chi*d
        v["kappa"]+=sigma*(cp*d+chi*dk)
        v["kappa_uu"]=f*v["kappa_uu"]+sigma*(cppp*d+3*cpp*dk-3*cp*oldku)
        v["kappa_u"]=f*oldku+sigma*(cpp*d+2*cp*dk)
        v["phi_p"]=f*oldpp;v["kappa_p"]=f*oldkp-sigma*cp*oldpp
        return v
    c._phase_fields=phase
    grid=inner._integration_grid;new=np.r_[L-S-b,L-S,L+S,L+S+b]
    c.additional_gap_breaks=np.unique(np.r_[grid[grid<=L],new[new<=L]])
    c._integration_grid=np.unique(np.r_[grid,new])
    orig=inner.original;bounds=np.array([1/orig.rho_upper,1/orig.rho_lower]);lo1,lo2=inner._bound_provider(orig)
    delta=(1-a["lam"])*float(max(abs(bounds-k)));D1=630/256;D2=2520/64;D3=2520*(3/16+2/64)
    oldfirst=inner.curvature_guard["first_derivative_bound"]
    second=(lo2+2*a["lam"]*D1/a["b"]*lo1+a["lam"]*D2/a["b"]**2*max(abs(bounds-k+inner.beta))
            +abs(inner.tent_control)*60/(a["eta"]*(L-a["S"]))**2)
    amp=max(1.,abs(1-sigma));ss=abs(sigma);dm=(S+b)*delta
    k1=amp*oldfirst+ss*(D2/b**2*dm+2*D1/b*delta)
    k2=amp*second+ss*(D3/b**3*dm+3*D2/b**2*delta+3*D1/b*oldfirst)
    c._bound_provider=lambda raw:(k1,k2)
    # This scalar controls only the complement of the NEW accurate circle. At the seed
    # the old independently normalized phase already has the requested prescribed gap.
    q=compensate(c,G,a["eta"],None,0.)
    gx,gw=np.polynomial.legendre.leggauss(14)
    knots=np.unique(np.r_[q._integration_grid[(q._integration_grid>=0)&(q._integration_grid<=L)],0.,L])
    t=((knots[1:,None]+knots[:-1,None])+(knots[1:,None]-knots[:-1,None])*gx)/2
    weights=(((knots[1:,None]-knots[:-1,None])*gw)/2).ravel();t=t.ravel()
    phi=q._phase_fields(t)["phi"];chi=cutoff(t,L,S,b)[0]
    dlam=chi*(L+k*(t-L)-old(t)["phi"])/(1-a["lam"])
    q.tent_lambda_derivative=-float(weights@((np.sin(phi)+np.cos(phi))*dlam))/q.tent_derivative
    q.nested_window_anchor=a;q.nested_fraction=sigma
    return q


def control(obj,anchor,fixed_gap=None):
    if fixed_gap is None:raise ValueError("The outer physical support must be explicitly prescribed")
    original=obj.initial.__func__;outer=get_cell(original,"PlanarSupportCore")
    settings=outer.flattening_settings
    klass=get_cell(outer,"reference");maker=outer.__globals__["make_factory"]
    inneropts=dict(settings,homotopy=anchor["lam"],halfwidth=anchor["S"],transition=anchor["b"],target_curvature=anchor["k"])
    factory=maker(klass,inneropts)
    def core(q,corrections=(),base_mode=2):
        if base_mode!=2:raise ValueError("Expected twofold true material curve")
        p=np.asarray(corrections,float);raw=q-np.sum(p[1::2])
        if raw<0:raise FloatingPointError("The original true support coordinate left its domain")
        inner=factory(raw,p,base_mode);native=inner._phase_fields
        def true_derivative(t):
            v=native(t)
            for n in ("phi_p","kappa_p"):v[n][2::2]-=v[n][0]
            return v
        inner._phase_fields=true_derivative
        inner=compensate(inner,anchor["G"],anchor["eta"],None,0.)
        return finish(inner,anchor,settings["homotopy"],fixed_gap,settings["halfwidth"],settings["transition"],settings["target_curvature"])
    obj.initial=MethodType(replace_cell(original,"PlanarSupportCore",core),obj)


def install(anchor):
    broad.core_control=partial(control,anchor=anchor)
