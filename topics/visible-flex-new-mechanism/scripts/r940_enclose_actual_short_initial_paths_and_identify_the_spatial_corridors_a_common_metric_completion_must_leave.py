"""Verify actual marked-path corridors and search the native hard disk itself for cross-phase short chords."""
import hashlib
import io
import itertools
import json
import math
import sys
import time
import zipfile
from fractions import Fraction as Fr
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist,cdist
from scipy.sparse.csgraph import dijkstra
from flint import arb,ctx

ctx.prec=144
scale=10**8
ratio=(arb(1000001)/999999).sqrt()
def ar(q):
    if isinstance(q,Fr):return arb(q.numerator)/q.denominator
    return arb(int(q))
def norm(v):return sum((a*a for a in v),arb(0)).sqrt()
def length(a,b):return norm([x-y for x,y in zip(a,b)])
def zipread(path,cfg):
    p=Path(path);raw=p.read_bytes()
    if len(raw)!=cfg[0] or hashlib.sha256(raw).hexdigest()!=cfg[1]:raise ArithmeticError(path)
    z=zipfile.ZipFile(io.BytesIO(raw))
    def get(name):
        k=next(i for i in z.namelist() if i.endswith("/"+name) or i==name)
        data=z.read(k)
        if name.endswith(".json"):return json.loads(data)
        return np.load(io.BytesIO(data))
    return get

def hard_radius(X,N,ee,sgn):
    ids=[(j,i) for j in range(0,257,8) for i in range(0,1024,16)]
    XX=np.array([X[a] for a in ids])/scale
    NN=sgn*np.array([N[a] for a in ids])/scale
    cursor=0.
    for _ in range(4):
        pts=XX-cursor*NN;h=ConvexHull(pts)
        dd=cdist(pts[h.vertices],pts[h.vertices])
        f,g=h.vertices[list(np.unravel_index(np.argmax(dd),dd.shape))]
        i,j=ids[f],ids[g];cursor=float(dd.max())/8
    for den in [10000]:
        for k in range(int(cursor*den)+10,0,-1):
            r=arb(k)/den
            delta=[(ar(X[i][a])-ar(X[j][a])-sgn*r*(ar(N[i][a])-ar(N[j][a])))/scale for a in range(3)]
            gap=norm(delta)-(ar(ee[i][0]+ee[j][0])+r*ar(ee[i][1]+ee[j][1]))/scale-8*r
            if gap>0:return Fr(k,den),dict(sign=sgn,station=[i,j],r_fraction=str(Fr(k,den)),positive_gap=str(gap))
    raise ArithmeticError("could not force a positive reach")
def hit_in_hard(X,ee,r0):
    ids=[(j,i) for j in range(8,257,8) for i in range(0,1024,16)]
    rr=float(r0);records=[];worst=None
    # Arrays at the same material labels for nine true phases. Use packets for memory.
    x=[np.array([X[j,(i+16*t)%1024] for j,i in ids])/scale for t in range(9)]
    for base in range(0,len(ids),96):
        ds=np.asarray([cdist(v[base:base+96],v) for v in x])
        vmin,vmax=ds.min(axis=0),ds.max(axis=0)
        possible=(vmin<2*rr)&(vmax>.25)
        excess=np.where(possible,vmax-2*rr*np.arcsin(np.minimum(1,vmin/(2*rr)))*float(ratio.mid()),-np.inf)
        a,b=np.unravel_index(np.argmax(excess),excess.shape)
        if worst is None or excess[a,b]>worst[0]:
            worst=(float(excess[a,b]),ids[base+a],ids[b],int(ds[:,a,b].argmin()),int(ds[:,a,b].argmax()))
    gain,i,j,ta,tb=worst;r=ar(r0)
    def ch(t,upper):
        p=(i[0],(i[1]+16*t)%1024);q=(j[0],(j[1]+16*t)%1024)
        raw=norm([(ar(a)-ar(b))/scale for a,b in zip(X[p],X[q])])
        err=ar(ee[p][0]+ee[q][0])/scale
        return raw+err if upper else raw-err
    d=ch(ta,True);D=ch(tb,False)
    gap=D-ratio*2*r*(d/(2*r)).asin() if d<2*r else None
    return dict(finite_search_max=gain,stations=[i,j],phases=[ta,tb],short_upper=str(d),long_lower=str(D),
                verified_positive=bool(gap is not None and gap>0),directed_gap=str(gap),pairs_per_phase=len(ids)**2)
def recpoint(x):
    return [ar(Fr(float(a))) for a in x]

def project_to_skin(sites,Q,x0):
    # A float active-set suggests a simplex. Its barycentric weights, the dual nearest site
    # and the root-existence estimate are independently recomputed as integers/rationals.
    p=sites/Q;tree=cKDTree(p);x=np.asarray(x0,float)
    ids=[int(tree.query(x)[1])]
    for _ in range(80):
        best=None
        for n in range(1,min(4,len(ids))+1):
            for jj in itertools.combinations(ids,n):
                a=p[list(jj)];d=a[1:]-a[0]
                if len(d):
                    try:t=np.linalg.solve(d@d.T,2*d@(x-a[0])-np.sum(d*d,axis=1)/2)
                    except np.linalg.LinAlgError:continue
                else:t=np.array([])
                w=np.r_[1-t.sum(),t]
                if w.min()<-1e-10:continue
                w=np.maximum(w,0);w/=w.sum();m=w@a
                val=np.sum((x-m)**2)+w@np.sum((a-m)**2,axis=1)/2
                if best is None or val<best[0]:best=(val,jj,w,m)
        h,jj,w,m=best;y=2*x-m;d,k=tree.query(y)
        ids=[i for i,wi in zip(jj,w) if wi>1e-14]
        if int(k) in ids:break
        ids.append(int(k))
    M=2**30;weights=np.floor(w*M).astype(np.int64);weights[np.argmax(w)]+=M-weights.sum()
    aa=sites[list(jj)].tolist()
    mean=[sum(Fr(int(wi)*int(z[k]),M*Q) for z,wi in zip(aa,weights)) for k in range(3)]
    z=[Fr(float(t)) for t in x]
    var=sum(Fr(int(wi),M)*sum((Fr(int(v),Q)-s)**2 for v,s in zip(t,mean)) for t,wi in zip(aa,weights))
    gn=sum((a-b)**2 for a,b in zip(z,mean));hi=gn+var/2
    yi=np.rint(y*Q).astype(np.int64)
    if np.max(np.abs(sites))+np.max(np.abs(yi))>10**9:raise ArithmeticError("squared distances could overflow int64")
    nearest=int(np.sum((sites-yi[None])**2,axis=1).min())
    lo=Fr(nearest,2*Q*Q)-sum((zz-Fr(int(yj),Q))**2 for zz,yj in zip(z,yi))
    if hi<lo:raise ArithmeticError("dual order")
    R=arb(22)/25
    # Positive/negative test in the direction of trial mean, using Lip(gradH/2)=1.
    g=ar(gn).sqrt()-ar(2*(hi-lo)).sqrt()
    value=abs(ar(hi)-R**2).max(abs(ar(lo)-R**2))
    for e in (Fr(1,10**7),Fr(1,10**6),Fr(1,10**5),Fr(1,10**4),Fr(1,1000),Fr(1,100),Fr(1,10)):
        h=ar(e)
        if 2*g*h-h*h>value:return e
    raise ArithmeticError("zero not enclosed")
def main(cfg,out):
    start=time.perf_counter();native=zipread("input-native.zip",cfg["native"])("directed-native-entire-disk-and-both-normal-centers.npz")
    X=native["X"];N=native["N"];ee=native["eX_N"]
    rnum=[];rrec=[]
    for s in (-1,1):
        f,rr=hard_radius(X,N,ee,s);rnum.append(f);rrec.append(rr)
    minimum=min(rnum);bare=hit_in_hard(X,ee,minimum)
    print("TRUE_NATIVE_HARD_RADIUS_AND_ORBIT",json.dumps([rrec,bare]),flush=True)
    skin=zipread("input-skin.zip",cfg["skin"])
    paths=skin("summary.json")["paths"]["phases"];graph=skin("actual-hard-orbit-short-path-graph.npz");cloud=graph["allp"]
    ints=zipread("input-proof.zip",cfg["proof"])("complete-ordered-integer-sites-and-scale.npz");sites=ints["sites"];Q=int(ints["Q"])
    def label(n,t):
        j,i=divmod(int(n)-1,256);return 4*(j+1),4*((i+4*t)%256)
    def xp(n,t):
        z=label(n,t);return [ar(int(v))/scale for v in X[z]],ar(ee[z][0])/scale
    proof=[];cache={}
    for row in paths[2:]:
        startid,endid=row["from_id"],row["to_id"];tt=row["time"]
        p,e=xp(startid,0);q,f=xp(endid,0)
        final,ex=xp(startid,tt);finish,ey=xp(endid,tt);dl=length(final,finish)-ex-ey
        inner=row["route"][1:-1]
        for i in inner:
            if i not in cache:cache[i]=project_to_skin(sites,Q,cloud[i])
        world=[p,*[recpoint(cloud[i]) for i in inner],q]
        def price(rad,err):
            v=arb(0);r=ar(rad)
            for k in range(len(world)-1):
                c=length(world[k],world[k+1])+err[k]+err[k+1]
                if not c<2*r:return None
                v+=2*r*(c/(2*r)).asin()
            return ratio*v
        tube=None
        for mm in range(100,0,-1):
            w=price(minimum,[e,*[ar(Fr(mm,1000)) for _ in inner],f])
            if w is not None and dl>w:tube=(mm,w);break
        first0=project_to_skin(sites,Q,X[label(startid,0)]/scale);last0=project_to_skin(sites,Q,X[label(endid,0)]/scale)
        exw=price(Fr(83,100),[e+ar(first0)+arb(1)/10**13,*[ar(cache[i]) for i in inner],f+ar(last0)+arb(1)/10**13])
        result=dict(time=tt,labels=[label(startid,0),label(endid,0)],stations=len(world),
           final_chord_lower=str(dl),raw_actual_skin_interior_projection_bounds=[str(cache[i]) for i in inner],
           rounded_skin_corresponding_true_zero_path=str(exw),endpoint_finite_skin_shifts=[str(first0),str(last0)],corridor_millimeters=tube[0] if tube else 0,
           candidate_independent_path_upper=str(tube[1]) if tube else None,
           candidate_independent_gap=str(dl-tube[1]) if tube else None,
           route_points=[[str(Fr(float(v))) for v in cloud[i]] for i in inner])
        proof.append(result)
    report=dict(forced_radius=rrec,bare=bare,paths=proof,seconds=time.perf_counter()-start,
         scope="The corridor result excludes any qualifying initial completion that visits all specified ambient balls and preserves the specified hard endpoints. Individual integer finite-envelope zeros are enclosed. Hard endpoints need separate inclusion if claiming that particular skin is an exact completion.")
    (out/"directed-world-corridor-and-hard-orbit.json").write_text(json.dumps(report,indent=2))
    (out/"summary.json").write_text(json.dumps({k:report[k] for k in ("bare","forced_radius","seconds")}))
    print("DIRECTED_ALL_MARKED_CORRIDORS",[(p["time"],p["stations"],p["corridor_millimeters"],p["candidate_independent_gap"]) for p in proof],flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
