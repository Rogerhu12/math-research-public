"""Search actual registered material pairs, then enclose the chosen true tangent geodesic comparison."""
import hashlib
import io
import json
import math
import sys
import time
import zipfile
from pathlib import Path
import numpy as np
from flint import arb,ctx
ctx.prec=176

def norm(a):return np.linalg.norm(a,axis=-1)
def normalize(a):return a/np.maximum(norm(a)[:,None],1e-30)
def move_dir(v,N):
    y=v-N*np.sum(v*N,axis=1)[:,None]
    bad=norm(y)<1e-9
    if bad.any():
        i=np.argmin(abs(N[bad]),axis=1)
        a=np.eye(3)[i];n=N[bad]
        y[bad]=a-(a*n).sum(axis=1)[:,None]*n
    return normalize(y)

def proposals(X,N,r,step,rad):
    ell=np.arange(0,257,rad);angle=np.arange(0,1024,step)
    l,u=np.meshgrid(ell,angle,indexing="ij");l=l.ravel();u=u.ravel()
    keep=(l>0)|(u==0);l,u=l[keep],u[keep]
    x=X[l,u];n=N[l,u];n=normalize(n)
    records=[]
    for i in range(len(l)):
        j=np.arange(i+1,len(l))
        if len(j)==0:continue
        d=x[j]-x[i];near=norm(d);dn=d/np.maximum(near[:,None],1e-16)
        far=near.copy();shift=np.zeros(len(j),dtype=int)
        for v in (-128,-112,-96,-80,-64,-48,-32,-16,16,32,48,64,80,96,112,128):
            z=norm(X[l[j],(u[j]+v)%1024]-X[l[i],(u[i]+v)%1024]);rep=z>far
            far[rep]=z[rep];shift[rep]=v
        # Designed only for the search; certification uses true interval geometry afterwards.
        tang1=np.sqrt(np.maximum(0,1-(dn@n[i])**2));tang2=np.sqrt(np.maximum(0,1-(dn*n[j]).sum(axis=1)**2))
        gain=r*(np.sqrt(1+tang1*tang1)-1+np.sqrt(1+tang2*tang2)-1)
        penalty=near-gain-2*r*np.sin(np.minimum(np.pi,np.maximum(0,far/r-(tang1+tang2)/2))/2)
        good=np.where((near>.2)&(far>near+.15))[0]
        if len(good):
            ii=good[np.argsort(penalty[good])[:10]]
            records.extend((float(penalty[k]),int(l[i]),int(u[i]),int(l[j[k]]),int(u[j[k]]),int(shift[k])) for k in ii)
    return sorted(records)[:5200]

def choose(records,X,N,r):
    meta=np.asarray([a[1:] for a in records],dtype=int);i,u,j,v,k=meta.T
    x=X[i,u];y=X[j,v];np0=normalize(N[i,u]);nq=normalize(N[j,v]);d=y-x
    terminal=norm(X[j,(v+k)%1024]-X[i,(u+k)%1024])
    best=np.full(len(x),-np.inf);pulse=np.zeros((len(x),2),dtype=int);vec=np.zeros((len(x),2,3))
    for a in range(0,18):
        t=a/20;ax=r*2*t/(1+t*t);ap=2*r*t*t/(1+t*t)
        for b in range(0,18):
            t=b/20;bx=r*2*t/(1+t*t);bp=2*r*t*t/(1+t*t)
            U=move_dir(d,np0);V=move_dir(-d,nq)
            for _ in range(3):
                U=move_dir(d+bx*V,np0)
                V=move_dir(-d+ax*U,nq)
            new=norm(d+bx*V-ax*U)+ap+bp
            remain=terminal*np.sqrt(.999999/1.000001)-2*r*(np.arctan(a/20)+np.arctan(b/20))
            threshold=2*r*np.sin(np.clip(remain/(2*r),0,np.pi/2))
            score=threshold-new;ii=score>best
            best[ii]=score[ii];pulse[ii]=[a,b];vec[ii,0]=U[ii];vec[ii,1]=V[ii]
    order=np.argsort(-best)
    return [dict(mat=meta[i].tolist(),tanhalf_num=pulse[i].tolist(),world_directions_integer=np.rint(vec[i]*1e6).astype(int).tolist(),
                predicted=float(best[i]),estimated_static=float(norm(d[i])),estimated_moving=float(terminal[i])) for i in order[:30]]

def dot(x,y):return sum((a*b for a,b in zip(x,y)),arb(0))
def uppernorm(a):return sum((abs(x).upper()**2 for x in a),arb(0)).sqrt().upper()
def true_lower(a):
    v=dot(a,a)
    return v.sqrt().lower() if v>0 else arb(0)
def directed(aa,ee,key,l,u):
    e=arb(int(ee[l,u,0 if key=="X" else 1]))/10**8
    return [arb(int(b))/10**8+arb(0,e) for b in aa[key][l,u]]
def strict_probe(a,bank):
    px,pu,qx,qu,k=a["mat"];R=arb(727)/1000;ee=bank["eX_N"]
    P=directed(bank,ee,"X",px,pu);Q=directed(bank,ee,"X",qx,qu);N=directed(bank,ee,"N",px,pu);M=directed(bank,ee,"N",qx,qu)
    PF=directed(bank,ee,"X",px,(pu+k)%1024);QF=directed(bank,ee,"X",qx,(qu+k)%1024)
    low=true_lower([b-a for a,b in zip(PF,QF)])*((arb(999999)/1000001).sqrt())
    added=arb(0);ds=[];world=[]
    for x,n,vec,num in zip((P,Q),(N,M),a["world_directions_integer"],a["tanhalf_num"]):
        v=[arb(int(vv))/10**6 for vv in vec]
        z=dot(n,v);v=[a-z*b for a,b in zip(v,n)];unit=dot(v,v).sqrt()
        if not unit>arb(1)/100:raise ArithmeticError("singular proposed tangent")
        v=[b/unit for b in v];t=arb(num)/20
        ds.append(2*R*t.atan());sn=2*t/(1+t*t);om=2*t*t/(1+t*t);added+=R*om
        world.append([b+R*sn*vv for b,vv in zip(x,v)])
    dist=uppernorm([b-a for a,b in zip(world[0],world[1])])+added
    residual=low-ds[0]-ds[1]
    if residual>=R*arb.pi():wall=2*R
    elif residual>0:wall=2*R*(residual.lower()/(2*R)).sin().lower()
    else:wall=arb(0)
    a.update(far_chord_lower=str(true_lower([b-a for a,b in zip(PF,QF)])),near_chord_upper=str(uppernorm([b-a for a,b in zip(P,Q)])),
        pursued_chord_upper=str(dist),remaining_intrinsic_lower=str(residual),required_chord_lower=str(wall),
        strictly_rejected=bool(wall>dist),strict_gap=str(wall-dist),signed_rim_angles=[str(s) for s in ds])
    return a

def main(c,out):
    tick=time.perf_counter();raw=Path("input-native.zip").read_bytes()
    if len(raw)!=c["bytes"] or hashlib.sha256(raw).hexdigest()!=c["sha256"]:raise ArithmeticError("source bank")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        name=next(n for n in z.namelist() if n.endswith("directed-native-entire-disk-and-both-normal-centers.npz"))
        with np.load(io.BytesIO(z.read(name))) as aa:bank={k:aa[k].copy() for k in ["X","N","eX_N"]}
    X=bank["X"]/1e8;N=bank["N"]/1e8;r=.727
    # Both orders of the saved original material pair are retained explicitly.
    initial=[(0,256,496,256,0,k) for k in (-128,-96,-64,64,96,128)]
    original=[strict_probe(z,bank) for z in choose(initial,X,N,r)]
    rows=proposals(X,N,r,8,16)
    if not rows:raise ArithmeticError("no pair candidates")
    results=[strict_probe(z,bank) for z in choose(rows,X,N,r)]
    report=dict(original_pair=original,selected=results,strict_total=sum(z["strictly_rejected"] for z in original+results),
                seconds=time.perf_counter()-tick,
                scope="One directed positive gap rules out the full native donor with the specified movement in every closed completion. Negative results of the finite search would have only their sampled scope.")
    (out/"exact-two-ended-arbitrary-cap-pursuit.json").write_text(json.dumps(report,indent=2))
    print("PURSUIT_FIXED_DONOR",json.dumps(original[0]),flush=True)
    print("PURSUIT_OVER_ALL_CLOSED_COMPLETIONS",report["strict_total"],report["seconds"],json.dumps(results[0]),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))