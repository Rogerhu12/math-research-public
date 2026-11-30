"""Solve physical-material metric transport using physical-material trial functions on a genuine input."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

from metric_ring_projection import RingProjection
from metric_ring_test import geometry
from solve import write


def real(x):
    x=np.asarray(x)
    if x.dtype.kind=="c" and abs(x.imag).max()>1e-12:raise ValueError("Nonreal physical vector")
    return np.asarray(x.real,float)


def main(a):
    a.out.mkdir(parents=True,exist_ok=True);r,obj,flow,knots,poly=geometry(a.source,a.seed)
    from curve_stable_prefix_bvp import CylindricalPrefix
    m=obj.M;N=384;sourceN=1536
    u=2*np.pi*np.arange(N)/N;psi=2*np.pi*np.arange(sourceN)/sourceN
    circle=lambda ang:np.stack((np.cos(ang),np.sin(ang),np.zeros_like(ang)),axis=-1)
    tangent=lambda ang:np.stack((-np.sin(ang),np.cos(ang),np.zeros_like(ang)),axis=-1)
    uq=2*np.pi*np.arange(2048)/2048;full=obj._core.evaluate(uq);physical=obj._core.evaluate(u)
    class Trial:
        def __init__(self,L):self.M=L;self.even=2*np.arange(1,L+1)
        basis=CylindricalPrefix.basis
    trials={}
    for L in sorted(set((m,m+4,m+8,24))):
        T=Trial(L);P=RingProjection(T,L,N);Q=T.basis(2048)[0];B,B1,B2=T.basis(N)
        c=real(flow.project((full["F"]-circle(uq))[None,:,:],Q))[:,0]
        H=physical["F"]-circle(u)-flow.values(c[:,None],B)[0]
        Hu=physical["Ft"]-tangent(u)-flow.values(c[:,None],B1)[0]
        trials[L]=(P,B,B1,real(H),real(Hu))
    oldB,oldB1,oldB2=flow.basis(sourceN)
    ss=np.unique(np.r_[np.linspace(0,flow.end,211),knots,flow.actual_turns.breaks,(knots[:-1]+knots[1:])/2])
    stats={L:[] for L in trials};interpolation=0.
    for k in range(0,len(ss),4):
        s=ss[k:k+4];Y=poly(s);frame=flow.frame(s,obj.q*Y,oldB1,oldB2);g=frame["geo"]
        ru,ap,_=flow.profile(s);sh=np.clip((s-.5*flow.prefix_end)/(.4*flow.prefix_end),0.,1.)
        chi=1-sh**3*(10-15*sh+6*sh**2);chip=-30*sh**2*(1-sh)**2/(.4*flow.prefix_end)
        hp=ap*chi+ru*chip
        for j,s0 in enumerate(s):
            th=real(g["theta"][j]);rho=real(g["rho"][j]);rh=real(g["rhop"][j]);d=real(frame["d"][j]);dd=real(frame["dd"][j])
            Fu=d/rho[:,None];Fuu=dd/rho[:,None]**2-d*rh[:,None]/rho[:,None]**3
            raw=np.concatenate((Fu,Fuu,real(frame["Vnormal"][j])),axis=1)
            def interp(stride):
                return CubicSpline(np.r_[th[::stride],2*np.pi],np.vstack([raw[::stride],raw[0]]),axis=0,bc_type="periodic")(u)
            v=interp(1)
            if (k+j)%12==0:interpolation=max(interpolation,float(abs(v-interp(2)).max()))
            fu,fuu,vel=v[:,:3],v[:,3:6],v[:,6:]
            for L,(P,B,B1,H,Hu) in trials.items():
                ref=ap[j]*circle(u)+hp[j]*H;sp=ap[j]*tangent(u)+hp[j]*Hu
                geo=dict(rho=np.ones(N),v=np.zeros(N),rhop=np.zeros(N),vp=np.zeros(N),theta=u,s1=ref,sp=sp)
                fr=dict(d=fu,dd=fuu,Vnormal=vel)
                p=real(flow.project((vel-ref)[None,:,:],B))[:,0];initial=np.r_[p,vel[:,2].mean()]
                actual,out=P.solve(geo,fr,float(ru[j]),float(ap[j]),initial)
                z=np.r_[out["projected"],out["condition"],out["material_weak_derivative_difference"],
                        abs(out["original"]).max(axis=0),abs(out["new"]).max(axis=0),
                        out["new_material_low_l1"],out["correction"]]
                stats[L].append(z)
    arr={};ans={}
    for L,v in stats.items():
        z=np.asarray(v);arr["trial"+str(L)]=z
        row=dict(physical_velocity_modes=L,projected=float(z[:,0].max()),max_kappa_J=float(z[:,1].max()),
            material_integral_check=float(z[:,2].max()),whole_sup_before=z[:,3:6].max(axis=0).tolist(),
            whole_sup_after=z[:,6:9].max(axis=0).tolist(),true_material_low_modes_l1=z[:,9:12].max(axis=0).tolist(),
            maximal_velocity_change=float(z[:,12].max()),s_worst_after=[float(ss[z[:,j].argmax()]) for j in (6,7,8)])
        ans[str(L)]=row
    record=dict(physical_seed=r["raw_sha256"],original_M=m,lambda_core=r["protection_homotopy"],radial=len(ss),
                source_angular_sites=sourceN,material_angular_sites=N,source_interpolation_crosscheck=interpolation,
                trials=ans,scope="The old full physical shape is unchanged. Each trial solves the new physical velocity on each ring.")
    write(a.out/"material-basis-velocities.json",record);np.savez_compressed(a.out/"material-coordinates.npz",s=ss,**arr)
    print(json.dumps({"square_material_basis_coverage":record}),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("source","seed","out"):p.add_argument("--"+n,type=Path,required=True)
    main(p.parse_args())
