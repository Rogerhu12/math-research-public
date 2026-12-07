"""Read one frozen center set, mesh the entire level, and evaluate it independently in physical coordinates."""
import hashlib
import io
import json
import os
import subprocess
import sys
import time
import zipfile
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

def parse_off(path):
    with path.open() as f:
        lines=(s.strip() for s in f)
        lines=(s for s in lines if s and not s.startswith("#"))
        header=next(lines).split()
        if header[0]!="OFF":raise ValueError(header)
        dims=header[1:] if len(header)>1 else next(lines).split()
        nv,nf=map(int,dims[:2])
        V=np.asarray([np.fromstring(next(lines),sep=" ",count=3) for _ in range(nv)])
        F=np.asarray([list(map(int,next(lines).split()[:4])) for _ in range(nf)])
        if np.any(F[:,0]!=3):raise ArithmeticError("nontriangle")
        return V,F[:,1:].astype(np.int32)

class PhysicalSkin:
    def __init__(self,A,R):
        self.A=A;self.R=R
        self.sites=Path("world-skin-sites.txt")
        np.savetxt(self.sites,A,fmt="%.17g",header=f"{len(A)} {R:.17g}",comments="")
    def oracle(self,X):
        inp,out=Path("world-physical-queries.txt"),Path("world-physical-results.bin")
        np.savetxt(inp,X,fmt="%.17g",header=str(len(X)),comments="")
        subprocess.run(["./wells-physical","eval",str(self.sites),str(inp),str(out)],check=True)
        return np.fromfile(out).reshape(len(X),16)
    def project(self,V):
        V=V.copy();report=[]
        for step in range(4):
            v=self.oracle(V)
            gf=v[:,1:4];gn=np.linalg.norm(gf,axis=1)
            gap=np.maximum(0,v[:,5])
            ferr=np.abs(v[:,0])+gap/(2*self.R)
            gnlow=gn-np.sqrt(2*gap)/self.R
            disc=gnlow**2-2*ferr/self.R
            pos=(disc>0)&(gnlow>0)
            bound=np.full(len(v),np.inf)
            bound[pos]=2*ferr[pos]/(gnlow[pos]+np.sqrt(disc[pos]))
            report.append(dict(max_abs=float(np.abs(v[:,0]).max()),dual_gap=float(gap.max()),
                               ambient_to_zero=float(bound.max()),min_grad=float(gn.min()),steps=int(v[:,6].max())))
            if step==3 or report[-1]["ambient_to_zero"]<2e-8:break
            V-=gf*(v[:,0]/np.maximum(gn**2,1e-24))[:,None]
        return V,v,bound,report

def path_test(skin,V,donor,native_rows=65,angles=256):
    # Each graph edge only needs two true nearby points of the same regular skin.
    # The chord upper price uses the actual point-projection error at both endpoints.
    R=.85
    levels=np.arange(8,native_rows,8)
    ub=np.arange(0,angles,4)
    selected=np.array([1+(l-1)*angles+u for l in levels for u in ub])
    p=donor[selected];position,q,error,steps=skin.project(p)
    _,pick=np.unique(np.floor(V/.105).astype(int),axis=0,return_index=True)
    x,qq,ef,rs=skin.project(V[np.sort(pick)])
    allp=np.concatenate([position,x]);ep=np.concatenate([error,ef])
    tree=cKDTree(allp)
    pairs=tree.query_pairs(.52,output_type="ndarray")
    # Add some substantially longer chords when they make an economical true intrinsic shortcut.
    dist,ids=tree.query(allp,k=min(240,len(allp)))
    a=np.broadcast_to(np.arange(len(allp))[:,None],ids.shape).ravel();b=ids.ravel()
    both=np.vstack([pairs,np.column_stack([a,b])[a<b]])
    both=np.unique(both,axis=0)
    dist=np.linalg.norm(allp[both[:,0]]-allp[both[:,1]],axis=1)+ep[both].sum(axis=1)
    ok=dist<1.90*R;both=both[ok];dist=dist[ok]
    lens=2*R*np.arcsin(dist/(2*R))
    g=coo_matrix((lens,(both[:,0],both[:,1])),shape=(len(allp),len(allp))).tocsr()
    g=g+g.T;upper,pr=dijkstra(g,directed=False,indices=np.arange(len(p)),return_predecessors=True)
    paths=upper[:,:len(p)]
    traces=[]
    for j in range(9):
        ids=np.array([1+(l-1)*angles+(u+j*4)%angles for l in levels for u in ub])
        dest=donor[ids]
        chord=np.linalg.norm(dest[:,None]-dest[None,:],axis=-1)
        margin=chord-paths*np.sqrt((1+1e-6)/(1-1e-6))
        np.fill_diagonal(margin,-np.inf)
        i,k=np.unravel_index(np.argmax(margin),margin.shape)
        h=int(k);route=[h]
        while h!=i:
            h=int(pr[i,h])
            if h<0:raise ValueError("unreachable selected witness")
            route.append(h)
        traces.append(dict(time=j,from_id=int(selected[i]),to_id=int(selected[k]),length=float(paths[i,k]),
                           final_chord=float(chord[i,k]),excess=float(margin[i,k]),route=route[::-1]))
    return dict(radius_used=R,graph_nodes=len(allp),edges=len(both),hard_count=len(p),
                maximum_hard_shift=float((np.linalg.norm(position-p,axis=1)+error).max()),
                phases=traces),dict(allp=allp,ep=ep,selected=selected,hard_true=p,paths=paths)

def main(cfg,out):
    tick=time.perf_counter()
    b=Path("input-frozen.zip").read_bytes()
    assert len(b)==cfg["archive_bytes"] and hashlib.sha256(b).hexdigest()==cfg["archive_sha256"]
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        key=next(a for a in z.namelist() if a.endswith("true-phase-0-refined-finite-mixed-complex.npz"))
        with np.load(io.BytesIO(z.read(key))) as n:
            A=n["A"];hardX=n["hardX"];hardN=n["hardN"];R=float(n["R"]);fill=n["fill"]
    # Fine level and original deterministic displacements are exactly the frozen archived sites.
    skin=PhysicalSkin(A,R)
    off=Path("world-full-initial-skin.off")
    subprocess.run(["./wells-physical","mesh",str(skin.sites),str(off)],check=True)
    V,T=parse_off(off)
    V,oracle,err,rec=skin.project(V)
    xy=V[T];cross=np.cross(xy[:,1]-xy[:,0],xy[:,2]-xy[:,0]);len2=np.linalg.norm(cross,axis=1)
    g=oracle[:,1:4];N=g/np.linalg.norm(g,axis=1)[:,None]
    sign=np.einsum("ij,ij->i",cross,N[T].mean(axis=1))
    if np.median(sign)<0:T=T[:,[0,2,1]];sign=-sign
    edges,inc=np.unique(np.sort(T[:,[[0,1],[1,2],[2,0]]],axis=2).reshape(-1,2),axis=0,return_counts=True)
    oriented=np.array([np.sum(sign<0),np.sum(sign==0)],dtype=int).tolist()
    report=dict(R=R,sites=len(A),fill=len(fill),vertices=len(V),triangles=len(T),edges=len(edges),
                euler=len(V)-len(edges)+len(T),nonmanifold=int(np.sum(inc!=2)),orientation_issues=oriented,
                mesh_area=float(len2.sum()/2),projection=rec,
                scope="Floating closed finite body and independent pointwise primal-dual evaluation. Path existence uses radius .85 on this finite skin; true continuous hard geometry and common-metric exterior still await transfer.")
    np.savez_compressed(out/"whole-projected-finite-wells-surface.npz",V=V,F=T,N=N,oracle=oracle,world_to_level=err,
                        hardX=hardX,hardN=hardN,A=A,fill=fill,R=R)
    print("TRUE_INITIAL_WHOLE_MESH",json.dumps(report),flush=True)
    if rec[-1]["ambient_to_zero"]<1e-4:
        p,pa=path_test(skin,V,hardX)
        report["paths"]=p
        np.savez_compressed(out/"actual-hard-orbit-short-path-graph.npz",**pa)
        print("TRUE_SAME_SURFACE_PATHS",json.dumps([{k:v for k,v in row.items() if k!="route"} for row in p["phases"]]),flush=True)
    report["seconds"]=time.perf_counter()-tick
    (out/"summary.json").write_text(json.dumps(report,indent=2))
    print("FULL_FINITE_WELLS_MESH_COMPLETE",report["seconds"],flush=True)

if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
