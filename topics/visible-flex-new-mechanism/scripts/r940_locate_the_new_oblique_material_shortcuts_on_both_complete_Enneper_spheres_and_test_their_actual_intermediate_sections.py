"""Locate the unsupported surface regions actually used by the worst oblique material paths."""
from pathlib import Path
import json
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial.distance import cdist

from allroutes import field

def main():
    out=Path("out");out.mkdir(exist_ok=True)
    cfg=json.loads(Path("input.json").read_text());k=cfg["case"]
    src=np.load(next(Path("world").rglob("complete-world-zero-and-321-label-prices-"+k+".npz")))
    cap=np.load(next(Path("skin").rglob("complete-two-signs-independent-hard-refinement.npz")));q=float(cap["q"]);rr=float(src["global_gradient_radius"])
    Y=src["Y"];v=src["oracle"];A=cap["A"];tags=src["tags"];n=len(tags)
    normal=v[:,1:4].copy();normal/=np.linalg.norm(normal,axis=1)[:,None]
    tree=cKDTree(cap["hardX"]);dist=tree.query(Y)[0]
    pair=cKDTree(Y).query_pairs(min(.235,.94*rr),output_type="ndarray");p,j=pair.T
    d=np.linalg.norm(Y[p]-Y[j],axis=1)+4e-8;costs=2*rr*np.arcsin(d/(2*rr))
    graph=coo_matrix((np.r_[costs,costs],(np.r_[p,j],np.r_[j,p])),shape=(len(Y),)*2).tocsr()
    _,pr=dijkstra(graph,directed=False,indices=np.arange(n),return_predecessors=True)
    gap=src["terminal_chord"]*.999999-src["U"];ii,jj=np.triu_indices(n,1)
    order=np.argsort(-gap[ii,jj]);load=np.zeros(len(Y));trace=[];maxn=0;outrows=[]
    for rank,ind in enumerate(order):
        i,j=ii[ind],jj[ind];ex=gap[i,j]
        if ex<=.008:break
        walk=[int(j)]
        while walk[-1]!=i:walk.append(int(pr[i,walk[-1]]))
        w=np.array(walk[::-1]);x=Y[w];nn=normal[w];ds=np.linalg.norm(np.diff(x,axis=0),axis=1)
        t=np.diff(x,axis=0)/ds[:,None]
        # Force is the exact first-order length response of this ordered polygon.
        derivative=((t[:-1]-t[1:])*nn[1:-1]).sum(1)
        np.add.at(load,w[1:-1],ex*derivative)
        mid=int(np.searchsorted(np.cumsum(ds),ds.sum()/2));cm=w[mid]
        beta=np.sign(derivative);maxn+=1
        if rank<180:trace.append((int(i),int(j),float(ex),w))
        if rank<5:print("REAL_OBLIQUE_PATH_MIDPOINT",k,rank,tags[[i,j]].tolist(),ex,Y[cm].tolist(),normal[cm].tolist(),dist[cm],flush=True)
        if rank==0:
            for idx in np.unique(np.rint(np.linspace(0,len(w)-1,11)).astype(int)):
                print("ACTUAL_ORDERED_OBLIQUE_STATION",k,idx,x[idx].tolist(),nn[idx].tolist(),dist[w[idx]],flush=True)
    print("ALL_SHORT_ROUTES_WITH_MORE_THAN_EIGHT_MILLIMETERS_DEFICIT",k,maxn,flush=True)
    # Smooth the aggregated physical normal thickness demand in world space,
    # separating sheets by incident outward normal and exempting fixed hard points.
    sh=cKDTree(Y);pairs=sh.sparse_distance_matrix(sh,.33,output_type="coo_matrix");a,b=pairs.row,pairs.col
    wt=np.exp(-(pairs.data/.16)**2)*np.maximum(0,(normal[a]*normal[b]).sum(1))**4
    lhs=np.bincount(a,weights=wt*load[b],minlength=len(Y));den=np.bincount(a,weights=wt,minlength=len(Y))
    score=lhs/np.maximum(1e-12,den);score*=np.clip((dist-.045)/.14,0,1)
    for sg in [-1,1]:
        inds=np.argsort(-sg*score);seen=[]
        for i in inds:
            if sg*score[i]<.0002:break
            if any(np.linalg.norm(Y[i]-Y[h])<.32 for h in seen):continue
            seen.append(i)
            if len(seen)>=12:break
        print("ACTUAL_LENGTH_RESPONSE",k,sg,[(i,round(float(score[i]),5),Y[i].round(3).tolist()) for i in seen[:6]],flush=True)
    np.savez_compressed(out/("oblique-surface-length-correction-"+k+".npz"),Y=Y,N=normal,hard_dist=dist,raw_load=load,smoothed_load=score,
                        q=q,source_keys=np.array([[i,j] for i,j,e,w in trace]),source_weights=np.array([e for i,j,e,w in trace]),
                        **{"route-"+str(t):w for t,(i,j,e,w) in enumerate(trace)})

if __name__=="__main__":main()
