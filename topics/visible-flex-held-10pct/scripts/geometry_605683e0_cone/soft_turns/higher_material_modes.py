"""Use full accepted complementary-control fields to increase angular resolution in the true protected shoulder."""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import PPoly

import material_complement
import turn_profile
from audit import source_port
from exact_protected_inlet import adapter
from protected_profile import ProtectedTurns
from solve import digest, model, setup, write


def guard(source,packet,out):
    meta=json.loads((packet/"summary.json").read_text())
    if not meta.get("material_complement_gauge") or not meta["solver_success"]:
        raise ValueError("The complete accepted material complement is required")
    for name,key in (("state.npz","raw_sha256"),("physical.npz","quintic_sha256")):
        if digest(packet/name)!=meta[key]:raise ValueError("Different Cartesian source "+name)
    turn_profile.Turns=ProtectedTurns
    _,cls=setup(source)
    obj=model(cls,source_port(meta),meta["requested_q"],meta["modes"],meta["fixed"],meta["reference_peak"],meta["turn_caps"])
    adapter(meta["protection_homotopy"],meta["true_inlet_lift"],meta["turn_caps"],material_complement.material_complement)(obj)
    with np.load(packet/"physical.npz",allow_pickle=False) as z:
        p=z["p"];mesh=z["s"]
        field=PPoly.construct_fast(z["coeff"],mesh,axis=1,extrapolate=False)
    obj.initial(p);f=obj.flow(p[0])
    lam=meta["protection_homotopy"]
    report=dict(source_sha256=meta["raw_sha256"],physical_sha256=meta["quintic_sha256"],homotopy=lam,
                modes=obj.M,reference_lift=meta["true_inlet_lift"],guide=digest(__file__),grids=[])
    for ang in (obj.nt,1024):
        N=ang
        _,b1,b2=f.basis(N)
        frac=np.array([0.,.5*(1-np.sqrt(3/7)),.5,.5*(1+np.sqrt(3/7)),1.])
        nodes=np.unique((mesh[:-1,None]+np.diff(mesh)[:,None]*frac).ravel())
        bounds=np.r_[0.,f.actual_turns.pieces[1:,0],f.end]
        minima=[None]*(len(bounds)-1)
        for i in range(0,len(nodes),12):
            s=nodes[i:i+12]
            g=f.geo(s,N);Y=field(s)
            d=g["p1"]+obj.q*f.values(Y,b1);dd=g["p2"]+obj.q*f.values(Y,b2)
            ell=np.linalg.norm(d,axis=2);tt=d/ell[...,None]
            perp=dd-(dd*tt).sum(axis=2)[...,None]*tt
            k=np.linalg.norm(perp,axis=2)/ell**2
            radius,rate,_=f.profile(s)
            margin=1-(rate[:,None]/(radius[:,None]*k))**2
            for j,ss in enumerate(s):
                cell=min(len(minima)-1,max(0,int(np.searchsorted(bounds,ss,side="right")-1)))
                q=int(np.argmin(margin[j]));val=float(margin[j,q])
                if minima[cell] is None or val<minima[cell]["margin"]:
                    minima[cell]=dict(margin=val,s=float(ss),r=float(radius[j]),rate=float(rate[j]),
                        material_angle=float(g["theta"][j,q]),native_angular_index=q,curvature=float(k[j,q]),
                        meridian_cell=cell,angular_speed=float(ell[j,q]))
        row=dict(angles=N,meridian=len(nodes),segments=minima)
        row["least"]=min((v for v in minima if v is not None),key=lambda v:v["margin"])
        report["grids"].append(row)
    write(out,report);print(json.dumps({"physical_frenet_guard":report}),flush=True)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("source","initial","out"):p.add_argument("--"+name,required=True,type=Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    raw=json.loads((a.initial/"summary.json").read_text())
    guard(a.source,a.initial,a.out/"parent-domain.json")
    last=float(raw["protection_homotopy"]);m=raw["modes"];prior=a.initial;serial=0
    def attempt(v,n,freeze=None,tol=4e-6):
        nonlocal serial
        serial+=1;dest=a.out/f"step-{serial:03d}"
        args=[sys.executable,"-u",material_complement.__file__,"--source",a.source,"--out",dest,"--restart",prior,
              "--lam",str(v),"--modes",str(n),"--tol",str(tol)]
        if freeze is not None:args+=["--freeze",freeze]
        code=subprocess.run(args).returncode
        if code==22:raise RuntimeError("The material or original solver has an implementation exception")
        if code or not (dest/"accepted-ready").is_file():return None
        r=json.loads((dest/"summary.json").read_text())
        if r["modes"]!=n or r["protection_homotopy"]!=v or not r["solver_success"]:
            raise ValueError("Different physical material homotopy returned")
        print(json.dumps(dict(event="higher_material_modes",step=serial,modes=n,homotopy=v,
               actual_gap=r["axis_support_gap"],core_control=r["tent_control"],peak=r["peak"],
               metric=r["audit"]["metric_l1"],full_inlet=r["measured_full_inlet_jet"])),flush=True)
        return dest
    targets=[.05,.09,.15,.25,.4,.55,.7,.85,1.]
    for n in [m+2,m+4,m+6]:
        shift=attempt(last,n)
        if shift is None:
            one=attempt(last,n-1)
            if one is not None:
                prior=one;m=n-1
                shift=attempt(last,n)
        if shift is None:
            continue
        prior=shift;m=n
        queue=[x for x in targets if x>last+1e-10]
        while queue and serial<40:
            t=queue.pop(0);got=attempt(t,m)
            if got is not None:prior=got;last=t
            elif t-last>.003:queue[:0]=[(t+last)/2,t]
            else:break
        if last==1:break
    if last!=1:raise RuntimeError("True protected inlet not yet reached, last="+str(last))
    frozen=prior
    for k in (m,m+2,m+4,min(24,m+8)):
        step=attempt(1.,k,frozen,2e-7)
        if step is None:raise RuntimeError("Fixed physical metric refinement stopped")
        prior=step

if __name__=="__main__":main()
