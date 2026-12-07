"""Place a complete small flat pole against a saved twisted disk using continuous receiver variables."""
import hashlib
import importlib.util
import io
import json
import math
import sys
import time
import zipfile
from pathlib import Path

import numpy as np
from scipy.optimize import minimize


def masks(X,N,C,w,eta,r,a):
    z=(X-C)@w
    n=N@w
    x=X-C-z[:,None]*w
    nxy=N-n[:,None]*w
    raw=np.sqrt(np.maximum(0,np.linalg.norm(x,axis=1)-a)**2+z*z)
    best=math.inf
    for i,j in ((-1,0),(1,0),(0,-1),(0,1),(-1,1),(1,-1)):
        h=np.maximum(0,np.linalg.norm(x+i*r*nxy,axis=1)-a)
        d=np.hypot(h,z+i*r*n+j*r)
        best=min(best,float(d.min()-r*(abs(i)+abs(j))))
    inward=x-eta*r*nxy
    far=np.sqrt((np.linalg.norm(inward,axis=1)+a)**2+(z-eta*r*(n+1))**2)
    diameter=float(8*r-far.max())
    # Lower bound on the min over lower disk points of their largest signed
    # center separation. Each of the four center combinations gives a
    # lower bound, so max(min distances) is safe for this initial filter.
    lower=[]
    for sign in (-1,1):
        h=np.maximum(0,np.linalg.norm(x+sign*r*nxy,axis=1)-a)
        lower.append(np.hypot(h,np.abs(z+sign*r*n)+r))
    pursuit=float(np.maximum(lower[0],lower[1]).min()-4*r)
    return dict(opposite_and_ordinary=best,all_raw_far=float(raw.min()-2*r),
                inward_diameter=diameter,four_center=pursuit)


def horizontal_basis(w):
    i=int(np.argmin(abs(w)));u=np.cross(w,np.eye(3)[i]);u/=np.linalg.norm(u)
    return np.stack((u,np.cross(w,u),w),axis=1)


def axis(angle,height):
    c=math.cos(height)
    return np.array((c*math.cos(angle),c*math.sin(angle),math.sin(height)))


def orbit(x,w,C,a,r):
    # The hard planar receiver is invariant under any rotation about w.
    # For fixed donor radius, receiver radius, and angular material difference
    # the near and far chords over a complete orbit bound a common distance.
    ns,nu=x.shape[:2];u=np.arange(nu)*2*np.pi/nu
    basis=horizontal_basis(w);planar=np.stack((np.cos(u),np.sin(u)),axis=1)@basis[:,:2].T
    best=-math.inf;witness=None
    for rad in (0.,a/2,a):
        for j in (range(nu) if rad>0 else [0]):
            q=C+rad*np.roll(planar,-j,axis=0)
            d=np.linalg.norm(x-q[None,:,:],axis=-1)
            lo=d.min(axis=1);hi=d.max(axis=1)
            req=2*r*np.sin(np.minimum(np.sqrt((1-1e-6)/(1+1e-6))*hi,np.pi*r)/(2*r))
            idx=int(np.argmax(req-lo))
            if req[idx]-lo[idx]>best:
                best=float(req[idx]-lo[idx])
                witness=(idx,j,rad,float(lo[idx]),float(hi[idx]))
    return best,witness


def minimum(row):
    return min(row.values())


def main(cfg,out):
    start=time.perf_counter();data=Path("input-donor.zip").read_bytes()
    assert len(data)==cfg["input_size"] and hashlib.sha256(data).hexdigest()==cfg["input_sha"]
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        name,=[n for n in archive.namelist() if Path(n).name==cfg["member"]];raw=archive.read(name)
    z=np.load(io.BytesIO(raw)); X=z["six"][:,:,0];N=z["N"];mean=X[0,0]
    assert X.shape==(65,256,3) and np.linalg.norm(mean)<1e-12
    xx=X[::8,::8].reshape(-1,3);nn=N[::8,::8].reshape(-1,3)
    index=Path(__file__).with_name(cfg["pursuit_source"].split("/")[-1])
    spec=importlib.util.spec_from_file_location("pursuit",index);pursuit=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pursuit)
    trials=[];held=[]
    for r in cfg["radii"]:
        for a in cfg["receiver_radii"]:
            for eta in (-1,1):
                def pose(v):
                    n=axis(v[0],v[1]);w=axis(v[3],v[4])
                    return v[2]*n,w
                def metric(v):
                    C,w=pose(v);return masks(xx,nn,C,w,eta,r,a)
                seeds=[]
                for j in range(cfg["directions"]):
                    n=axis(j*np.pi*(3-np.sqrt(5)),np.arcsin(1-2*(j+.5)/cfg["directions"]))
                    for t in cfg["distances"]:
                        C=t*n;w=-eta*n;m=masks(xx,nn,C,w,eta,r,a)
                        seeds.append((minimum(m),[np.arctan2(n[1],n[0]),np.arcsin(n[2]),t,
                                                  np.arctan2(w[1],w[0]),np.arcsin(w[2])]))
                seeds.sort(reverse=True,key=lambda a:a[0]);candidates=[]
                for score,v in seeds[:3]:
                    obj=lambda v:-minimum(metric(v))+max(0,1-v[2])+max(0,v[2]-8)
                    result=minimize(obj,v,method="Nelder-Mead",options={"maxiter":190,"xatol":1e-5,"fatol":1e-5})
                    m=metric(result.x);C,w=pose(result.x);candidates.append((minimum(m),C,w,m))
                score,C,w,m=max(candidates,key=lambda a:a[0])
                trials.append(dict(r=r,a=a,eta=eta,center=C.tolist(),axis=w.tolist(),coarse=m,score=score))
    trials.sort(key=lambda x:-x["score"])
    for k,row in enumerate(trials[:cfg["held"]]):
        r,a,eta=row["r"],row["a"],row["eta"];C=np.array(row["center"]);w=np.array(row["axis"])
        ff=X.reshape(-1,3);no=N.reshape(-1,3);basis=horizontal_basis(w)
        m=masks(ff,no,C,w,eta,r,a)
        du,pr,mu,q=pursuit.receiver_dual((ff-C)@basis,no@basis,r,a,0.)
        gap,loc=orbit(X[:,::2],w,C,a,r)
        rim=X[-1];zrim=(rim-C)@w;perp=rim-C-zrim[:,None]*w
        Lmin=float(np.sqrt(np.maximum(0,np.linalg.norm(perp,axis=1)-a)**2+zrim*zrim).max())
        m["four_center_exact_min_over_entire_receiver_at_samples"]=float(du.min()-4*r)
        m["four_center_numerical_dual_gap"]=float(np.max(pr-du))
        m["full_phase_cross_orbit_deficit"]=gap
        cost=dict(**row,all_hard=m,far_price_applicable=Lmin>math.pi*r,
                  radial_bridge_lower=Lmin,full_orbit_worst=loc,passing_sufficient_four_center=m["four_center_exact_min_over_entire_receiver_at_samples"]>=0)
        held.append(cost)
        np.savez_compressed(out/(f"twisted-pole-complete-price-{k}.npz"),center=C,axis=w,basis=basis,r=r,a=a,eta=eta,
                            dual=du.reshape(X.shape[:2]),primal=pr.reshape(X.shape[:2]),mu=mu.reshape(X.shape[:2]),
                            contact=q.reshape((*X.shape[:2],2)),P=z["P"],u=np.arange(X.shape[1])*2*np.pi/X.shape[1])
    (out/"all-poses.json").write_text(json.dumps(trials,indent=2))
    res=dict(geometry_calls=0,source_membersha=hashlib.sha256(raw).hexdigest(),retained=held,seconds=time.perf_counter()-start)
    (out/"summary.json").write_text(json.dumps(res,indent=2))
    print("TWISTED_ACTUAL_POLE",json.dumps(res),flush=True)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
