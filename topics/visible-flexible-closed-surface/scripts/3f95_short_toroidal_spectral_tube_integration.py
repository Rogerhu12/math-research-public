"""Integrate only the physically overstretched or overcompressed frames of the registered torus."""
import importlib
import sys
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
core=importlib.import_module("3f95_short_toroidal_frame_integration")
probe=importlib.import_module("3f95_short_toroidal_frame_integration_probe")


def project_tube(v,u,goal):
    if not 0<goal<1:raise ValueError("Require a positive relative Gram error below one")
    e,b,g=core.dot(v,v),core.dot(v,u),core.dot(u,u)
    c=.5*(e+g);d=.5*(e-g);h=np.hypot(d,b)
    low,high=c-h,c+h
    if np.min(low)<1e-12:raise ArithmeticError("Need full rank to project the physical frame")
    l,r=np.sqrt(1-goal),np.sqrt(1+goal)
    factors=[np.clip(q,l,r)/q for q in (np.sqrt(low),np.sqrt(high))]
    # f(G)=fm I + slope (G-cI). In the interior use exactly the unchanged vector.
    fm=.5*(factors[0]+factors[1]);slope=np.divide(.5*(factors[1]-factors[0]),h,out=np.zeros_like(h),where=h>0)
    a=(fm+slope*d)[...,None];z=(slope*b)[...,None];k=(fm-slope*d)[...,None]
    y=a*v+z*u;x=z*v+k*u
    keep=(low>=1-goal)&(high<=1+goal)
    return np.where(keep[...,None],v,y),np.where(keep[...,None],u,x)


def iterate(proj,iterations,method):
    bv,bu=proj.j.v/proj.se,proj.j.u/proj.sg
    initial=float(core.upper(bv,bu).max())
    best=(initial,np.zeros(proj.j.shape),0,0.)
    v,u=bv.copy(),bu.copy()
    coeff=best[1].copy()
    history=[]
    stage_size=max(1,iterations//4)
    for n in range(1,iterations+1):
        if (n-1)%stage_size==0:
            stage=(n-1)//stage_size
            ratio=(.96,.89,.77,.60)[min(stage,3)]
            goal=ratio*best[0]
            dv,du=proj.normalized(best[1]);v,u=bv+dv,bu+du
            old=None
        q,r=project_tube(v,u,goal)
        aim=(q,r) if method=="alternating" else (2*q-v,2*r-u)
        coeff=proj.solve(aim[0]-bv,aim[1]-bu)
        dv,du=proj.normalized(coeff);xv,xu=bv+dv,bu+du
        score=float(core.upper(xv,xu).max())
        qx,rx=project_tube(xv,xu,goal)
        energy=float(np.mean(proj.w[:,:,0]*(core.dot(xv-qx,xv-qx)+core.dot(xu-rx,xu-rx))))
        if score<best[0]:best=(score,coeff.copy(),n,1.)
        loc=(n-1)%stage_size+1
        if loc&(loc-1)==0 or loc==stage_size or n==iterations:
            for a in (.0625,.125,.25,.5,1.5):
                s=float(core.upper(bv+a*dv,bu+a*du).max())
                if s<best[0]:best=(s,a*coeff,n,a)
            history.append(dict(iteration=n,goal=goal,upper=score,energy=energy,
                active=int(np.count_nonzero(core.upper(xv,xu)>goal)),best=best[0]))
        if method=="alternating":
            if old is not None and energy>old*(1+3e-8)+1e-23:raise ArithmeticError(("Tube projection increased its stage energy",n,old,energy))
            old=energy;v,u=xv,xu
        elif method=="reflected":
            v,u=v+.8*(xv-q),u+.8*(xu-r)
        else:raise ValueError("Unknown integrator")
    row=dict(method=method,initial=initial,best=best[0],best_iteration=best[2],best_factor=best[3],
             observations=history,coefficient=probe.D.arrsha(best[1]),tube_source=probe.N.sha(Path(__file__)))
    return best[1],row


def fixture():
    rng=np.random.default_rng(4519)
    B=rng.normal(size=(33,12,3,2));goal=.09
    y,z=project_tube(B[...,0],B[...,1],goal)
    a,s,vt=np.linalg.svd(B,full_matrices=False)
    ref=(a*np.clip(s,np.sqrt(1-goal),np.sqrt(1+goal))[...,None,:])@vt
    recovered=np.stack([y,z],axis=-1);error=float(np.max(abs(ref-recovered)))
    q,r=core.polar(B[...,0],B[...,1])
    same=project_tube(q,r,goal)
    if not(np.array_equal(same[0],q) and np.array_equal(same[1],r)) or error>3e-12 or core.upper(y,z).max()>goal+2e-12:
        raise ArithmeticError(("Tube SVD, unchanged interior, or true spectrum differs",error))
    prior=core.iterate
    try:
        core.iterate=iterate
        core.fixture()
    finally:core.iterate=prior
    print(dict(stage="spectral_tube_projection_fixture",independent_svd_error=error))


if __name__=="__main__":
    if sys.argv[1:]==["--fixture"]:fixture()
    else:
        probe.core.iterate=iterate
        probe.main()
