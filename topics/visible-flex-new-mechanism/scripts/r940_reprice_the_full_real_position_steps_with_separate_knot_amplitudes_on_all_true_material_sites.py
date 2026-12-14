"""Globalize the actual eight physical steps without moving their fixed comparison."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from r940_update_the_real_calibrated_time_slices_with_all_tangent_directions_and_both_signed_curvature_rows import Sphere, measured


def weights(t,knots):
    eye=np.eye(len(knots));return np.stack([np.interp(t,knots,x) for x in eye],axis=1)


def metrics(A):
    u,v=A; E=(u*u).sum(axis=0)-1;F=(u*v).sum(axis=0);G=(v*v).sum(axis=0)-1
    h=(E+G)/2;d=np.hypot((E-G)/2,F)
    return E,F,G,np.stack([h+d,-h+d])*1.e6


def main():
    f=np.load("actual-calibrated-time-slices.npz",allow_pickle=False);r,p,t=f["radius"],f["angle"],f["time"]
    raw=f["registered"];op=raw[0][:,[1,0,2],:,::-1]*np.array([1,1,-1,1,-1,1])[:,None,None,None]
    s=Sphere(np.stack([raw[0],raw[-1],op]),r,p,.16)
    old=np.load("whole-time-surface-controls.npz",allow_pickle=False)
    c=old["coefficients"][:-1];knots=old["time"]
    tw=weights(t,knots)[:,:-1]
    original=[x.reshape(6,3,-1) for x in raw]
    Y=np.stack([s.normalized(y) for y in original]);h=np.stack([s.apply(v) for v in c])
    d=np.stack([s.normalized(y) for y in h])
    n=len(c);strength=np.zeros(n);history=[]
    def evaluate(a):
        tangents=Y+np.einsum("ij,j,jkvl->ikvl",tw,a,d,optimize=True)
        peak=max(metrics(x)[3].max() for x in tangents)
        return tangents,float(peak)
    for rep in range(12):
        A,base=evaluate(strength);local=np.zeros(n);saved=local.copy();best=base
        G=[];rhs=[]
        for cut in range(25):
            U,z=evaluate(strength+local)
            if z<best:
                best=z;saved=local.copy()
            for i,cur in enumerate(U):
                a,b,c0,pair=metrics(cur)
                angle=.5*np.arctan2(2*b,a-c0)
                for sign in (0,1):
                    ids=np.argsort(pair[sign])[-5:]
                    v=angle[ids]+sign*np.pi/2
                    co,si=np.cos(v),np.sin(v)
                    point=cur[0][:,ids]*co+cur[1][:,ids]*si
                    delta=d[:,0,:,:][:,:,ids]*co+d[:,1,:,:][:,:,ids]*si
                    row=(1-2*sign)*2.e6*tw[i,:,None]*np.einsum("ci,jci->ji",point,delta)
                    G.extend(np.c_[row.T,-np.ones(len(ids))])
                    rhs.extend(-pair[sign,ids]+local@row)
            sol=linprog(np.r_[np.zeros(n),1.],A_ub=G,b_ub=rhs,
                bounds=[(-k,1.-k) for k in strength]+[(0.,None)],method="highs")
            if not sol.success:
                break
            local=sol.x[:-1]
            if z-sol.fun<.00005:
                break
        U,z=evaluate(strength+local)
        if z<best:
            best=z;saved=local.copy()
        if best>base-.00001:
            break
        strength+=saved
        history.append([base,best,strength.tolist()])
    _,peak=evaluate(strength)
    rr,pp=np.indices((len(r),len(p)))
    training=((rr+2*pp)%5!=2).ravel();training[[0,len(p)-1]]=True
    final=np.stack(original)+np.einsum("ij,j,jkvl->ikvl",tw,strength,h,optimize=True)
    stats=[measured(s,q,training) for q in final]
    result=dict(original=evaluate(np.zeros(n))[1],unscaled=evaluate(np.ones(n))[1],new_peak=peak,
                knots=knots[:-1].tolist(),strength=strength.tolist(),steps=history,
                geometry=dict(focus=max(z["focus"] for z in stats),min_flow=min(z["flow_margin"] for z in stats),
                              initial_radius=stats[0]["radius"],initial_mark=stats[0]["marked"]),
                each_clock=stats)
    print("ALL_SITE_PHASES",json.dumps(result),flush=True)
    Path("physical-common-amplitudes.json").write_text(json.dumps(result,indent=2))
    np.savez_compressed("physical-common-amplitudes.npz",knots=knots,world=np.vstack([strength[:,None]*c,old["coefficients"][-1]]),step=.16)

if __name__=="__main__":
    main()
