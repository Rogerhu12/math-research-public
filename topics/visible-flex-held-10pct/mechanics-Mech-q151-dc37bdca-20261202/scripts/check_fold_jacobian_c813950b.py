"""Manufactured reduced fold and an independent assembled real-material check."""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy import sparse
from scipy.optimize import root

from amplitude_fold_jacobian_c813950b import block_derivatives, thickness_response
from amplitude_free_spline import FreeShell,E,NU
from amplitude_native_quadrature import NativeQuadrature
from amplitude_native_tangent import _block_reference,block_hessians
from q151_geometry import Q151Geometry


def manufactured():
    a,b,gamma=.7,.5,.8
    def grad(x,h):
        c,z=x;u=c*c+.2*c**3;up=2*c+.6*c*c
        gz=(h+h**3)*(z-u)+gamma*h**3
        return np.array([h*((c-a)**2-b*b)+h**3-up*gz,gz])
    delta=1e-25
    def tangent(x,h):
        return np.column_stack([grad(x+1j*delta*t,h).imag/delta for t in np.eye(2)])
    def at(c,h):
        x=np.array([c,c*c+.2*c**3-gamma*h*h/(1+h*h)])
        v=np.array([1.,2*c+.6*c*c]);H=tangent(x,h)
        dh=1e-5
        gh=grad(x,h+1j*delta).imag/delta
        xh,err=thickness_response(sparse.csc_matrix(H),[[1.,0.]],gh)
        Hh=(tangent(x,h+dh)-tangent(x,h-dh))/(2*dh)
        eps=1e-5
        T=(grad(x+eps*v+1j*delta*v,h).imag-grad(x-eps*v+1j*delta*v,h).imag)/(2*eps*delta)
        jac=np.array([[v@H@v,v@gh],[v@T,v@Hh@v+xh@T]])
        expected=[[2*h*(c-a),(c-a)**2+3*h**2-b*b],[2*h,2*(c-a)]]
        assert np.max(abs(jac-expected))<2e-8
        return np.array([grad(x,h)[0],v@H@v]),jac,err
    for c,h in ((.8,.4),(.6,.55),(.7,.5)):
        at(c,h)
    fit=root(lambda z:at(*z)[0],[.78,.43],jac=lambda z:at(*z)[1])
    assert fit.success and np.max(abs(fit.x-[a,b]))<1e-8
    return dict(C_mm=fit.x[0],h_mm=fit.x[1],residual=fit.fun.tolist(),analytic_jacobian=at(*fit.x)[1].tolist())


def physical(cache):
    geo=Q151Geometry.from_cache(cache)
    m=SimpleNamespace(geometry=geo,n_meridian=12,n_angular=16,family_order=24,
            length=150/geo.height,n=574,h_mm=.11383253079065316)
    m.cm=E*m.h_mm/(2*(1-NU**2));m.cb=E*m.h_mm**3/(24*(1-NU**2))
    cfg=dict(angular_rule="cell_gauss",angular_cells=64,angular_order=4,radial_common_n=48,peak_n_angle=512)
    plan=NativeQuadrature(geo,4,256,cfg)
    q,w,u,wu=plan.integration("shoulder",1)
    q,w=q[[720,2000]],w[[720,2000]]
    u,wu=u[5::17],wu[5::17]
    weights=np.outer(w,wu).ravel()
    natural,mats=FreeShell.evaluation_design(m,"shoulder",1,q,u)
    rng=np.random.default_rng(151)
    x=rng.normal(0,.15,m.n);v=rng.normal(0,.3,m.n)
    x[-28:]=0.;v[-28:]=0.
    gh,vhv,third=block_derivatives(m,x,v,natural,mats,weights,.002)
    def assemble(s,h):
        model=SimpleNamespace(cm=m.cm*h/m.h_mm,cb=m.cb*(h/m.h_mm)**3)
        return next(block_hessians(model,[s],natural,mats,weights))
    def gradient(s,h):
        model=SimpleNamespace(cm=m.cm*h/m.h_mm,cb=m.cb*(h/m.h_mm)**3)
        material=natural.reshape(-1,6,3)
        ref=_block_reference(material,weights,model)
        y=material[:,1:]+np.stack([(A@s).reshape(-1,3) for A in mats[1:]],axis=1)
        fy=FreeShell._point(ref,y)[1]
        return sum(A.T@fy[:,j].ravel() for j,A in enumerate(mats[1:]))
    dh=1e-5*m.h_mm
    gh_ref=(gradient(x,m.h_mm+dh)-gradient(x,m.h_mm-dh))/(2*dh)
    hv_ref=v@((assemble(x,m.h_mm+dh)-assemble(x,m.h_mm-dh))@v)/(2*dh)
    ds=.0005
    Tref=((assemble(x+ds*v,m.h_mm)-assemble(x-ds*v,m.h_mm))@v)/(2*ds)
    rel=lambda u,v:float(np.linalg.norm(u-v)/max(np.linalg.norm(v),1e-16))
    errors=dict(g_h_relative=rel(gh,gh_ref),v_H_h_v_relative=rel(vhv,hv_ref),
                third_vector_relative=rel(third[1],Tref),third_two_steps_relative=rel(third[0],third[1]))
    assert max(errors.values())<3e-6,errors
    return dict(scope="30 actual shoulder quadrature nodes of H150; a prescribed smooth coefficient perturbation",
                model_h_mm=m.h_mm,nodes=len(weights),actual_C0_state_used=False,quadrature=plan.metadata()["integration_sha256"],
                v_H_h_v=float(vhv),v_T_vv=float(v@third[1]),errors=errors)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    a=p.parse_args()
    here=Path(__file__)
    d=dict(manufactured=manufactured(),material_block=physical(a.cache),
       sources={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in
                (here,here.with_name("amplitude_fold_jacobian_c813950b.py"))})
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(d,indent=2)+"\n")
