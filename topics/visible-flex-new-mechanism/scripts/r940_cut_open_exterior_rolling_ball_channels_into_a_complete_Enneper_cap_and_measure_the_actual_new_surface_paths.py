"""Construct new complementary caps by reserving connected exterior rolling-ball channels."""
import ast
import itertools
import json
import math
import subprocess
import time
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components,dijkstra
from scipy.spatial import ConvexHull,Delaunay,cKDTree
from scipy.spatial.distance import pdist
from skimage.measure import marching_cubes
from fractions import Fraction
from prepare_fine import makefine

Q=6553600
R=.5

def functions(path,names):
    module=ast.parse(Path(path).read_text())
    selected=[n for n in module.body if isinstance(n,ast.FunctionDef) and n.name in names]
    if len(selected)!=len(names):
        raise ValueError("incomplete frozen geometry API")
    exec(compile(ast.Module(selected,[]),path,"exec"),globals())

def ray_distance2(X,tip):
    delta=X-tip
    delta[:,2]=np.maximum(delta[:,2],0)
    return (delta*delta).sum(axis=1)

def make_tip(x,y,inside):
    # Each of these integer sites represents a true donor center to within 2/Q.
    # The folded fine grid covers every native center with the usual 2.76 derivative bound.
    center=np.array([round(x*Q),round(y*Q),0],np.int64)
    tol=math.ceil(Q*2.76*(1.075/(2*352)+1.075*3.141593/1024))+5
    bound=Q+tol+200
    d=((inside[:,:2]-center[:2])**2).sum(axis=1)
    active=d<bound*bound
    z=int(np.floor(np.min(inside[active,2]-np.sqrt(bound*bound-d[active]))))-2
    center[2]=z
    if int(ray_distance2(inside,center).min())<bound*bound:
        raise ArithmeticError("exterior ray did not clear all hard-center boxes")
    return center

def add_front(tips,kept,Btree,old_hull):
    candidate=[]
    for tip in tips:
        u=np.linspace(0,2*np.pi,90,endpoint=False)
        for rad in [1.008,1.062,1.124]:
            for alpha in np.linspace(0,np.pi/2,23):
                candidate.append(tip+rad*np.c_[np.cos(u)*np.sin(alpha),np.sin(u)*np.sin(alpha),np.full(len(u),np.cos(alpha))])
            for dz in [0.,-.10,-.22,-.37,-.60]:
                candidate.append(tip+np.c_[rad*np.cos(u),rad*np.sin(u),np.full(len(u),dz)])
    V=np.unique(np.rint(np.vstack(candidate)*Q).astype(np.int64),axis=0)/Q
    for tip in tips:
        V=V[ray_distance2(V,tip)>1.002**2]
    V=V[Btree.query(V)[0]>1.016]
    # The old convex hull is used only as a diameter budget; the new body has genuine concave pockets.
    planes=old_hull.equations
    V=np.vstack([v[(v@planes[:,:3].T+planes[:,3]).max(axis=1)<-.00004] for v in np.array_split(V, max(1,len(V)//90))])
    if len(V):
        V=V[cKDTree(kept).query(V)[0]>.021]
    if not len(V):
        return np.zeros((0,3))
    bins=np.floor(V/.029).astype(np.int64)
    return V[np.unique(bins,axis=0,return_index=True)[1]]

def field(rad,angle,t):
    return np.array([rad*np.cos(angle)-rad**3*np.cos(3*angle+4*t)/3,
           rad*np.sin(angle)+rad**3*np.sin(3*angle+4*t)/3,rad**2*np.cos(2*(angle+t))]).T

def check_paths(Y,hard0,hard1,r,D):
    n=len(hard0)
    edge=cKDTree(Y).query_pairs(min(.24,1.3*r),output_type="ndarray")
    i,j=edge.T
    chord=np.linalg.norm(Y[i]-Y[j],axis=1)+.000005
    length=2*r*np.arcsin(chord/(2*r))
    graph=coo_matrix((length,(i,j)),shape=(len(Y),)*2).tocsr()
    ds=dijkstra(graph+graph.T,indices=np.arange(n))
    if not np.isfinite(ds).all():
        raise ArithmeticError("disconnected whole surface sampling")
    pairs=np.linalg.norm(hard1[:,None]-hard1[None],axis=2)-ds[:,:n]
    gate=[];Rwork=D/10
    for offset in range(0,n,3):
        A,B,C=hard1[offset:offset+3];U,V=ds[offset:offset+2]
        bare=np.linalg.norm(Y-hard0[offset+2],axis=1)
        low=2*Rwork*np.sin(np.minimum(bare/(2*Rwork),np.pi/2))
        best=np.full(len(Y),-99.)
        for m in np.arange(1,64)/64:
            J=(1-m)*U*U+m*V*V-m*(1-m)*np.sum((A-B)**2)
            hi=np.linalg.norm((1-m)*A+m*B-C)+np.sqrt(np.maximum(J,0))
            best=np.maximum(best,low-hi)
        best[:n]=-99.
        b=int(np.argmax(best))
        gate.append(dict(mark_group=offset//3,clearance=float(best[b]),world=Y[b].tolist(),
                         upper=[float(U[b]),float(V[b])],initial_bare=float(bare[b]),bad=int((best>.001).sum())))
    return gate,float(pairs.max())

def main():
    cfg=json.loads(Path("input.json").read_text())
    functions("dual.py",["subsimplices","dual_envelope"])
    functions("smaller.py",["circles","hard"])
    functions("paths.py",["query","roots","build_stations"])
    out=Path("out");out.mkdir(exist_ok=True)
    src=np.load(next(Path("base").rglob("rigorous-physical-site-integers-and-upper-surface-samples.npz")))
    Aint=src["A"];nh=len(src["hx"]);A=Aint/Q
    if len(A)!=34000 or nh!=22529:
        raise ValueError("different native donor source")
    makefine(Fraction(43,40),int(src["eta"]),352,1024)
    fine=np.loadtxt("fine-reflected-hard.txt",skiprows=1,dtype=np.int64)
    # The four sign choices of a folded quadrant exhaust the full native disk.
    fine=np.vstack([fine*np.array([sx,sy,1],np.int64) for sx,sy in itertools.product([-1,1],repeat=2)])
    hardX,hardN,_=hard(1.075,352,1024);Btree=cKDTree(hardX+.5*hardN)
    hull=ConvexHull(A)
    qs=[];us=[]
    for shift in [0,np.pi/2,np.pi,3*np.pi/2]:
        for eps in [-1,1]:
            qs.extend([1.075,1.075,1.075*.61])
            us.extend(shift+eps*np.array([np.pi/2,99*np.pi/64,23*np.pi/16]))
    q=np.array(qs);u=np.array(us)
    h0=field(q,u,0);h1=field(q,u,.60)
    outcomes=[]
    for case,spec in enumerate(cfg["channels"]):
        started=time.perf_counter()
        tips=np.array([make_tip(x,y,fine) for x,y in spec])
        keep=np.ones(len(A),bool)
        for tip in tips:
            keep&=ray_distance2(Aint,tip)>(Q+40)**2
        if not keep[:nh].all():raise ArithmeticError("new cap would remove a native inward center")
        T=tips/Q
        material=A[keep]
        new=add_front(T,material,Btree,hull)
        sites=np.vstack([material,new])
        result,data=dual_envelope(sites,.5,317211,retain=True)
        actual=data["A"];dh=ConvexHull(actual);D=1+math.sqrt(float(pdist(actual[dh.vertices],metric="sqeuclidean").max()))
        rg=float(result["global_gradient_radius"]);top=result["finite_topology"]
        rec=dict(case=case,quantized_tips=tips.tolist(),removed=int((~keep).sum()),new=len(new),
                 radius=rg,diameter_upper=D,thickness_margin=rg-D/10,finite_topology=top,
                 active_cell=result["top_cells"][:3])
        print("NEW_COMPLEMENTARY_CHANNEL_BODY",case,len(sites),D,rg,top,flush=True)
        np.savez_compressed(out/f"connected-exterior-channel-sites-{case}.npz",source=sites,A=actual,original_site_ids=np.flatnonzero(keep),
            new_centers=new,Q=Q,tips=tips,R=.5,old_native_count=nh,initial_radius=rg,D=D)
        if rg>.18 and top["b0"]==1 and top["b1"]==0 and top["b2"]==0:
            np.savetxt("sites.txt",actual,header=f"{len(actual)} 0.5",comments="",fmt="%.17g")
            Y,F,v=build_stations(actual,h0,.074)
            gate,gap=check_paths(Y,h0,h1,rg-.00002,D)
            rec.update(gate=gate,hard_pairs_gap=gap,maximum_gate=max(z["clearance"] for z in gate),
                       donor_location_error=float(np.max(np.linalg.norm(Y[:len(h0)]-h0,axis=1))))
            np.savez_compressed(out/f"closed-physical-channel-world-{case}.npz",Y=Y,F=F,N=v[:,1:4],
                         upper0=h0,upper1=h1,all_tips=tips,upper_tags=np.c_[q,u],R=.5,D=D)
        rec["seconds"]=time.perf_counter()-started
        outcomes.append(rec)
        (out/"all-actual-open-channel-results.json").write_text(json.dumps(outcomes,indent=2))
        print("ROLLING_CHANNEL_MATERIAL_RESULT",json.dumps({k:rec.get(k) for k in ("case","radius","diameter_upper","maximum_gate","hard_pairs_gap","removed","new","seconds")}),flush=True)
if __name__=="__main__":main()
