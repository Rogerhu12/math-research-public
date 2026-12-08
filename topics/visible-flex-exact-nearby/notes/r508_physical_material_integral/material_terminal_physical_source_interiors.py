"""Recover the five local meridian coefficients of the unshifted physical responses."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from material_terminal_matched_endpoint import PhysicalSource
from material_terminal_moments import Bank,MomentMeridian
from material_terminal_wave_energy import digest
from material_terminal_reference_action import action


def recover(bank,e,i,l,r,edge,params,src):
    n=e.m+1;p=e.p+1;h=r-l
    bank.prepare(l,r,e.p,e.nodes)
    blocks=[[0. for _ in range(p)] for _ in range(p)]
    rhs=src.body[i].copy()
    for t,w,d,v in zip(e.nodes,e.weights,e.der,e.val):
        D,S,X,fl,val=e.forms(bank,l+h*t)
        for a in range(p):
            rhs[a]-=w*(d[a]*fl+h*v[a]*val)@params
            for b in range(a,p):
                blocks[a][b]-=w*(d[a]*d[b]*D/h+d[a]*v[b]*S+v[a]*d[b]*S.T+h*v[a]*v[b]*X)
    steps={}
    for k in range(p-1,1,-1):
        pivot=cho_factor(blocks[k][k],lower=True,check_finite=False)
        t=cho_solve(pivot,np.column_stack([blocks[j][k].T for j in range(k)]+[rhs[k]]),
                    check_finite=False)
        steps[k]=t
        for a in range(k):
            rhs[a]-=blocks[a][k]@t[:,k*n:]
            for b in range(a,k):
                blocks[a][b]-=blocks[a][k]@t[:,b*n:(b+1)*n]
    z=list(edge)
    for k in range(2,p):
        y=steps[k]
        z.append(y[:,k*n:]-y[:,:k*n]@np.concatenate(z,axis=0))
    # Reapply the original form in the centered basis to the dyadic trial.
    # This does not use the near-canceling condensed endpoint equations.
    ends,bubble=action(bank,e,l,r,z,params,src.body[i])
    return np.stack(z[2:]),ends,bubble


def main(o):
    summary=json.loads((o.trace/"summary.json").read_text())
    for name,x in summary["files"].items():
        if digest(o.trace/name)!=x:raise ValueError("different physical nodal response")
    src=PhysicalSource(o.source_arrays,o.source_hashes,o.source_scale)
    if src.sha!=[summary[k] for k in ("bodySHA","cutSHA","gaugeSHA")]:
        raise ValueError("different physical right hand sides")
    if digest(o.clock)!="f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d":
        raise ValueError("different physical geometry")
    bank=Bank(o.bank,o.clock,o.head,None,o.low_border,o.high_border)
    nodes=np.load(o.trace/"nodes.npy",mmap_mode="r",allow_pickle=False)
    values=np.load(o.trace/"values.npy",mmap_mode="r",allow_pickle=False)
    y=np.load(o.trace/"parameters.npy",allow_pickle=False)
    if values.shape!=(4120,355,3) or y.shape!=(2,3):raise ValueError("incomplete boundary data")
    a=o.part*4119//8;b=(o.part+1)*4119//8
    o.out.mkdir(exist_ok=True,parents=True)
    data=np.lib.format.open_memmap(o.out/"interiors.npy",mode="w+",dtype="<f8",shape=(b-a,5,355,3))
    endpoints=np.zeros((b-a+1,355,3))
    endpoint_absolute=np.zeros_like(endpoints)
    bubble_squares=np.empty((b-a,3))
    reference_radii=np.empty((b-a,7))
    E=MomentMeridian(354,6)
    for i in range(a,b):
        v,m,bubble_squares[i-a]=recover(bank,E,i,*nodes[i:i+2],values[i:i+2],y,src)
        left=np.searchsorted(bank.starts,nodes[i],side="right")-1
        right=np.searchsorted(bank.starts,nodes[i+1],side="left")
        if left<0 or right<=left:raise ValueError("incomplete coefficient tube")
        reference_radii[i-a]=np.max([row[0][2:9] for row in bank.rows[left:right]],axis=0)
        data[i-a]=v;endpoints[i-a:i-a+2]+=m
        endpoint_absolute[i-a:i-a+2]+=abs(m)
        if i+1==summary["amplitudeAnchor"]:print("contains original physical gauge",flush=True)
        if (i-a+1)%80==0:print("recovered",i+1,flush=True)
    data.flush()
    ang=3*np.arange(355)
    for active,node,which,k in ((a==0,0,0,.225620999),(b==4119,-1,1,.143429934)):
        if active:
            cap=(k*ang*E.weight)[:,None]*values[node]
            endpoints[node]+=cap-src.cut[which]
            endpoint_absolute[node]+=abs(cap)+abs(src.cut[which])
    if not np.isfinite(data).all() or not np.isfinite(endpoints).all():raise ArithmeticError("nonfinite response")
    np.save(o.out/"endpoint-residuals.npy",endpoints,allow_pickle=False)
    np.save(o.out/"reference-radii.npy",reference_radii,allow_pickle=False)
    np.save(o.out/"retained-bubble-squares.npy",bubble_squares,allow_pickle=False)
    np.save(o.out/"endpoint-radius.npy",endpoint_absolute*5e-14+1e-140,allow_pickle=False)
    result=dict(endpointRadiusSHA=digest(o.out/"endpoint-radius.npy"),retainedBubbleSHA=digest(o.out/"retained-bubble-squares.npy"),referenceRadiusSHA=digest(o.out/"reference-radii.npy"),first=a,end=b,interiorSha256=digest(o.out/"interiors.npy"),
                nodalTraceSHA=summary["files"]["values.npy"],
                endpointResidualSHA=digest(o.out/"endpoint-residuals.npy"),
                status="dyadic P6 response candidate for the reference operator")
    (o.out/"summary.json").write_text(json.dumps(result)+"\n")
    print(json.dumps(result),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("clock","head","trace","out"):
        p.add_argument("--"+k,type=Path,required=True)
    for k in ("bank","low-border","high-border"):
        p.add_argument("--"+k,type=Path,action="append",required=True)
    p.add_argument("--part",type=int,required=True,choices=range(8))
    p.add_argument("--source-arrays",nargs=3,type=Path,required=True)
    p.add_argument("--source-hashes",nargs=3,required=True)
    p.add_argument("--source-scale",type=float,default=2.**-38)
    main(p.parse_args())
