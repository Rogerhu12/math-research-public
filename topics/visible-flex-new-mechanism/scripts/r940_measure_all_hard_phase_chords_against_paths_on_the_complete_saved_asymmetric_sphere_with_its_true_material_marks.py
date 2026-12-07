"""Search real material shortcuts on the recovered closed asymmetrical surface using all saved vertices."""
import hashlib
import io
import json
import sys
import time
import zipfile
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

def tree_graph(x,e,edges,r):
    n=len(x);keys=[]
    for group in edges:
        g=np.sort(np.asarray(group,dtype=np.int64).reshape(-1,2),axis=1)
        g=g[g[:,0]<g[:,1]];keys.append(g[:,0]*n+g[:,1])
    ids=np.unique(np.concatenate(keys));i,j=np.divmod(ids,n)
    ds=np.linalg.norm(x[i]-x[j],axis=1)+e[i]+e[j]
    cut=ds<1.965*r;i,j,ds=i[cut],j[cut],ds[cut]
    w=2*r*np.arcsin(ds/(2*r))
    A=coo_matrix((w,(i,j)),shape=(n,n)).tocsr();return A+A.T,len(w)

def klinks(tree,x,target,start,k):
    ds,idx=tree.query(x,k=min(k,len(tree.data)))
    return np.stack([np.broadcast_to(start[:,None],idx.shape),target[idx]],axis=-1).reshape(-1,2)

def read(path,info):
    b=Path(path).read_bytes()
    if len(b)!=info[0] or hashlib.sha256(b).hexdigest()!=info[1]:raise ArithmeticError("fixed artifact")
    z=zipfile.ZipFile(io.BytesIO(b));return lambda name:np.load(io.BytesIO(z.read(next(k for k in z.namelist() if k.endswith(name)))))

def main(c,out):
    tick=time.perf_counter();rd=read("input-whole-cap.zip",c["archive"])
    with rd("entire-coarse-physical-skin-0.npz") as mm:V,F=mm["V"],mm["faces"]
    with rd("genuine-nine-time-hard-boundary-six-jets-and-exterior-buffer.npz") as hh:X=hh["hardX"]
    r=.8133237
    grid=np.array([(l,u) for l in range(4,65,4) for u in range(0,256,2)],dtype=int)
    rows=1+(grid[:,0]-1)*256+grid[:,1];P=X[rows];nt=len(P);root=np.arange(nt)
    targets=[X[1+(grid[:,0]-1)*256+(grid[:,1]+4*k)%256] for k in range(1,9)]
    # Include every native hard sphere station in a peripheral hull fingerprint, with finer material source subset.
    rm=cKDTree(P).query(V)[0]>1e-5
    _,reps=np.unique(np.floor(V[rm]/c["hub_cell"]).astype(int),axis=0,return_index=True)
    hub=np.where(rm)[0][reps];x0=np.vstack([P,V[hub]]);e0=np.full(len(x0),2e-7)
    kdt=cKDTree(x0);hubs=np.arange(len(x0))
    ep=kdt.query_pairs(c["long_chord"],output_type="ndarray")
    A,nedge=tree_graph(x0,e0,[ep,klinks(kdt,x0,hubs,hubs,96)],r)
    # All eight phases are compared to each actually computed initial route; exclude tiny-pair confusion by reporting distance bins.
    sep=[0,.35,1.,2.,np.pi*r,3.5,4.7,5.1]
    high=[];candidates=[];factor=np.sqrt(1.000001/.999999)
    byphase=np.full((8,len(sep)),-np.inf)
    for first in range(0,nt,64):
        src=np.arange(first,min(nt,first+64))
        distances=dijkstra(A,directed=False,indices=src)[:,:nt]*factor
        if not np.isfinite(distances).all():raise ArithmeticError("disconnected entire hub graph")
        scores=np.full(len(src),-np.inf)
        for j,p in enumerate(targets):
            dc=np.linalg.norm(p[src,None]-p[None],axis=2);err=dc-distances
            err[np.arange(len(src)),src]=-np.inf
            for z,se in enumerate(sep):
                good=dc>=se
                if good.any():byphase[j,z]=max(byphase[j,z],np.max(err[good]))
            sk=np.max(np.where(dc>2.,err,-np.inf),axis=1);scores=np.maximum(scores,sk)
        high.extend((float(sco),int(v)) for sco,v in zip(scores,src))
    _,newidx=np.unique(np.r_[np.arange(nt),nt+hub],return_index=True)
    allx=np.vstack([P,V]);alle=np.full(len(allx),2e-7)
    # The mesh contributes all incidence edges and fresh shorts in independent tangent directions.
    me=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]])+nt
    hubidx=np.r_[root,nt+hub]
    rawids=np.arange(len(V))+nt
    actual_hub_edges=hubidx[ep]
    tree_all=cKDTree(allx)
    Af,mfull=tree_graph(allx,alle,[me,actual_hub_edges,klinks(kdt,allx,hubidx,np.arange(len(allx)),28),
               klinks(tree_all,allx,np.arange(len(allx)),np.arange(len(allx)),15)],r)
    ix=np.argsort(-np.asarray([v[0] for v in high]))
    sources={v[1] for v in [high[k] for k in ix[:c["top_sources"]]]}
    # Include low/high limb at eight angles and all rim predicted-shortcut witnesses.
    sources.update(np.where((grid[:,0]==64)&(grid[:,1]%4==0))[0].tolist())
    sources.update(np.where((grid[:,0]%16==0)&(grid[:,1]%32==0))[0].tolist())
    sources=sorted(sources);acc=np.full_like(byphase,-np.inf)
    for first in range(0,len(sources),8):
        src=np.array(sources[first:first+8]);ds,pr=dijkstra(Af,directed=False,indices=src,return_predecessors=True)
        prices=ds[:,:nt]*factor
        for j,p in enumerate(targets):
            dc=np.linalg.norm(p[src,None]-p[None],axis=2);err=dc-prices;err[np.arange(len(src)),src]=-np.inf
            for z,se in enumerate(sep):
                good=dc>=se
                if not good.any():continue
                dif=np.where(good,err,-np.inf);i,target=np.unravel_index(np.argmax(dif),dif.shape);mx=float(dif[i,target])
                if not np.isfinite(mx) or mx<=acc[j,z]:continue
                acc[j,z]=mx
                if z in (1,4,6,7):
                    path=[int(target)];cur=int(target)
                    while cur!=src[i]:
                        cur=int(pr[i,cur])
                        if cur<0:raise ArithmeticError("bad recovered path")
                        path.append(cur)
                    path=path[::-1]
                    candidates.append(dict(phase=j+1,minimum_far=se,initial_label=grid[src[i]].tolist(),other_label=grid[target].tolist(),
                                        charge=prices[i,target],chord=dc[i,target],excess=mx,ids=path,xyz=allx[path].tolist()))
    def numeric(aa):return [[None if not np.isfinite(v) else float(v) for v in row] for row in aa]
    best=[]
    for phase in range(1,9):
        for cutoff in (1,4,6,7):
            qq=[p for p in candidates if p["phase"]==phase and p["minimum_far"]==sep[cutoff]]
            if qq:best.append(max(qq,key=lambda q:q["excess"]))
    res=dict(doubled_hub_edges=2*nedge,hub_vertices=len(x0),all_edges=mfull,all_vertices=len(allx),fine_sources=len(sources),
             hard_labels=nt,minimum_terminal_chords=sep,all_source_hub_maxima=numeric(byphase),selected_source_whole_maxima=numeric(acc),
             worst_paths=best,seconds=time.perf_counter()-tick,
             scope="Actual complete closed mesh, same endpoints/phase and finite true-implicit location budget on this candidate. A positive excess gives an obstructing route up to directed numerical validation. Nonpositive finite upper paths do not prove geodesic lower bounds.")
    (out/"actual-whole-asymmetric-cap-routes.json").write_text(json.dumps(res,indent=2))
    print("ENTIRE_PHYSICAL_MARK_PATHS",len(x0),nedge,len(allx),mfull,len(sources),np.max(byphase,axis=0),np.max(acc,axis=0),res["seconds"],flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
