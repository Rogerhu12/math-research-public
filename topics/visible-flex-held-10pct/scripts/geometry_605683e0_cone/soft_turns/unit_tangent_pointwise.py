"""Compare true pointwise Frenet velocity and its Galerkin projections on the solved unit-tangent rings."""
import argparse
import json
from pathlib import Path

import numpy as np

from metric_ring_test import geometry
from solve import write
from unit_tangent_rings import TangentRing,correction,phase,primitive


def du(v):
    n=v.shape[-2];k=np.arange(n//2+1);k[-1]=0
    return np.fft.irfft(np.fft.rfft(v,axis=-2)*(1j*k[:,None]),n=n,axis=-2)


def point(q,r,rp,chi,chip,core,cu,y,z,rule):
    m=q.m;g=chi*core+y[:m]@q.sine;h=y[m:]@q.sine
    waves=2*np.arange(1,m+1)[:,None];dc=waves*np.cos(waves*q.u)
    T,Tg,Th,B=q.geometry(g,h);Tu=Tg*(1.+chi*cu+y[:m]@dc)[:,None]+Th*(y[m:]@dc)[:,None]
    k=np.linalg.norm(Tu,axis=1);alpha=-rp/k
    margin=1-alpha*alpha
    if margin.min()<=0:raise FloatingPointError("Pointwise signed root outside domain: "+str(margin.min()))
    nn=Tu/k[:,None];WW=alpha[:,None]*nn+np.sqrt(margin)[:,None]*np.cross(T,nn);Wu=du(WW)
    C=np.concatenate([r*primitive(q.sine[:,:,None]*Tg),r*primitive(q.sine[:,:,None]*Th),q.vertical])
    U0=rp*B+r*chip*primitive(Tg*core[:,None])
    if rule=="phase":
        ug=q.ps@((Wu*Tg).sum(axis=1)/(r*np.cos(h)**2)-chip*core)
        uh=q.ps@((Wu*Th).sum(axis=1)/r)
        vel=np.r_[ug,uh,WW[:,2].mean()]
    elif rule=="nearest":
        A=C.reshape(len(C),-1);b=(WW-U0).ravel();vel=np.linalg.solve(A@A.T,A@b)
    elif rule=="square":vel=z
    else:raise ValueError("Unknown physical velocity")
    W=U0+np.einsum("k,kuA->uA",vel,C)
    E=(W*W).sum(axis=1)-1;F=(T*W).sum(axis=1)
    residual=np.linalg.norm(W-WW,axis=1)
    return [abs(E).max(),abs(F).max(),abs(q.pc@E).max(),abs(q.ps@F).max(),
            residual.max(),np.sqrt(np.mean(residual**2)),margin.min(),np.cos(h).min()],vel


def run(a):
    a.out.mkdir(parents=True,exist_ok=False);r,obj,flow,_,_=geometry(a.source,a.seed)
    with np.load(a.rings/"unit-tangent-fields.npz",allow_pickle=False) as f:
        if f["source"].item()!=r["raw_sha256"]:raise ValueError("Different genuine unit tangent ring image")
        ss=f["s"].copy();levels=sorted(int(k[6:]) for k in f.files if k.startswith("states"))
        y={m:f["states"+str(m)].copy() for m in levels}
    qs={m:TangentRing(m,512) for m in levels};u=qs[levels[0]].u
    data=obj._core.evaluate(u);t=data["Ft"].real;tu=data["Ftt"].real
    c=phase(t,u);cu=t[:,0]*tu[:,1]-t[:,1]*tu[:,0]-1.
    rad,ap,_=flow.profile(ss);cc,dd=correction(ss,flow)
    allrows={};raw={};ans={}
    for m,q in qs.items():
        ans[str(m)]={}
        for method in ("square","phase","nearest"):
            dest=[];vlist=[];invalid=[]
            for i,s in enumerate(ss):
                Y=y[m][i];state=Y[:2*m];z=Y[2*m:]
                try:
                    rec,v=point(q,float(rad[i]),float(ap[i]),cc[i],dd[i],c,cu,state,z,method)
                except FloatingPointError as err:
                    invalid.append([int(i),float(s),str(err)])
                    rec=[float("nan")]*8;v=np.zeros(2*m+1)
                dest.append(rec);vlist.append(v)
            vv=np.array(dest);key=f"{method}{m}";raw[key]=np.array(vlist);raw["residual"+key]=vv
            ans[str(m)][method]=dict(samples=len(ss),invalid=len(invalid),first_invalid=invalid[:1],
                max_E_F=np.nanmax(vv[:,:2],axis=0).tolist(),max_low_E_F=np.nanmax(vv[:,2:4],axis=0).tolist(),
                max_velocity_difference=float(np.nanmax(vv[:,4])),max_rms_velocity_difference=float(np.nanmax(vv[:,5])),
                min_squared_root=float(np.nanmin(vv[:,6])),min_cos_height=float(np.nanmin(vv[:,7])),
                worst_s=[float(ss[np.nanargmax(vv[:,j])]) for j in (0,1)])
    ret=dict(seed=r["raw_sha256"],ring_input_sha=r["raw_sha256"],lambda_core=r["protection_homotopy"],
             angular=512,results=ans,scope="Same true closure and prescribed pointwise angular speed. The two new alternatives are radial velocities on fixed input rings; no global BVP is inferred.")
    write(a.out/"pointwise-true-velocities.json",ret)
    np.savez_compressed(a.out/"pointwise-true-velocities.npz",s=ss,**raw)
    print(json.dumps({"pointwise_true_metric_rates":ret}),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("source","seed","rings","out"):p.add_argument("--"+n,type=Path,required=True)
    run(p.parse_args())
