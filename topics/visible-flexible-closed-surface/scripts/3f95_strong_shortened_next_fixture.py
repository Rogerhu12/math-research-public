"""Exercise the actual nonlinear-physical and Cartesian-Jacobian APIs before reconstructing any large field."""
import inspect
from types import SimpleNamespace as NS
import numpy as np
import importlib.util
from pathlib import Path

HERE=Path(__file__).resolve().parent
def mod(name):
    p=HERE/(name+".py");spec=importlib.util.spec_from_file_location(name,p);v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v);return v

def main():
    S=mod("3f95_strong_99958_sobolev_continuation")
    coupled=S.module("3f95_strong_99958_marked_coupled_strain")
    add=S.module("3f95_strong_actual_full_cartesian_metric").install(S,coupled)
    body=inspect.getsource(coupled.boundary_fixture)
    end="    diagnostic=check_composition(oracle)"
    if body.count(end)!=1:raise ValueError("Unknown nontrivial marked boundary fixture")
    body=body[:body.index(end)]+"""    rows=physical(S,None,oracle)
    if not rows or not np.isfinite(np.asarray(rows)).all():raise ValueError("Missing actual physical Jacobian directions")
    return dict(count=len(rows),largest=float(np.max(abs(np.asarray(rows)))))
"""
    env=dict(coupled.__dict__,physical=add);exec(compile(body,coupled.__file__,"exec"),env)
    jac=env["boundary_fixture"](S)
    horizontal=mod("3f95_strong_terminal_horizontal_positions");br=S.module("3f95_short_bridge")
    n=96;m=3;L=1.23;start=.75;width=.04
    F=NS(nw=n,L=L,br=br,desc=S.full.desc(m),W=np.zeros((n-1,len(S.full.desc(m)))))
    K=np.r_[np.zeros(5),np.linspace(0,1,n+1),np.ones(5)];i=np.arange(n-1)
    x=np.array([K[j+4:j+9].mean() for j in i]);left=K[i+3]
    e=np.unique(np.r_[start,1.,x[x>=start],np.linspace(start,1,45)]);u=(np.arange(181)+.5)*np.pi/(3*181)
    gl,w=np.polynomial.legendre.leggauss(5)
    t=((e[:-1,None]+e[1:,None])/2+np.diff(e)[:,None]*gl/2).ravel()
    f=(3*(t-start)**2*(1-t)**3-3*(t-start)**3*(1-t)**2)/L
    rate=np.stack((f[:,None]*np.cos(3*u),.7*f[:,None]*np.sin(6*u)),axis=-1)
    P=dict(F=F,e=e,t=t,w=L*np.diff(e)[:,None]*w/2,u=u,greville=x,left=left)
    C=horizontal.project(P,rate,start,width)
    ii=np.flatnonzero(left>=start);g=x[ii]
    h=np.clip((g-start)/width,0,1);h=h**3*(10+h*(-15+6*h))
    values=h*(g-start)**3*(1-g)**3
    expect=np.zeros((len(ii),len(F.desc)));expect[:,F.desc.index((0,3))]=values;expect[:,F.desc.index((1,6))]=.7*values
    err=float(abs(br.radial(g,n,0)@C-expect).max())
    if err>1e-15 or not np.any(C) or np.any(C[left<start]):raise ArithmeticError(("Incorrect whole physical trace projection",err))
    guard=mod("3f95_strong_shortened_continuation");stub=NS(actual_field=lambda args:NS(grids=lambda:[(np.array([1.]),np.array([0.]))]))
    guard.marked_guards(stub);tt,uu=stub.actual_field(None).grids()[0]
    for k in (98,559):
        if not np.any((tt==194373092034995150426603182777959/2596148429267413814265248164610048)&(uu==(2*k+1)*np.pi/(6*1024))):raise ArithmeticError("Missing actual two-phase witness")
    S.emit("actual-shortened-next-direction-fixture",full_jacobian=jac,nonaxis_control_error=err,exact_two_phase_material_sites=True,guard_points=len(uu))

if __name__=="__main__":main()
