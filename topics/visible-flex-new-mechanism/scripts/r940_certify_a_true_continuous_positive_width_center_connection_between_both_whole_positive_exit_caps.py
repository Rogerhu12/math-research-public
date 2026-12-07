"""Construct an exact through-corridor of inward-ball centers with a common positive cross-section."""
import json
from math import isqrt
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from close import OUT, S, all_cells, price
import directed

def marks():
    values,nr,_=directed.recover(".",32800,25300)
    a=values.reshape(1024,nr,19)[::8,::3]
    uu=np.broadcast_to(np.arange(0,1024,8)[:,None],a.shape[:2])
    A0=8*a[:,:,:3]+3*a[:,:,3:6];E0=8*a[:,:,12]+3*a[:,:,13]
    tag0=np.stack((np.zeros_like(uu),a[:,:,16],uu),axis=-1)
    low=np.load(next(Path("lowerbound").rglob("complete-positive-lower-directed-cell-enclosures.npz")))
    X=low["X"].reshape(-1,512,3)[::3,::4];N=low["N"].reshape(-1,512,3)[::3,::4]
    e=low["position_error"].reshape(-1,512)[::3,::4];f=low["normal_error"].reshape(-1,512)[::3,::4]
    s,u=np.meshgrid(np.arange(X.shape[0])*15000,np.arange(0,512,4),indexing="ij")
    return [(A0.reshape(-1,3),E0.ravel(),tag0.reshape(-1,3)),
            ((8*X-3*N).reshape(-1,3),(8*e+3*f).ravel(),np.stack((np.ones_like(s),s,u),-1).reshape(-1,3))]


def norm2(q):return (q*q).sum(axis=-1,dtype=np.int64)

def endpoint(z,m,d,w):
    a,e,tag=m;t=cKDTree(a)
    dd,idx=t.query(z,k=4)
    q=np.rint(dd).astype(np.int64)+2
    if not np.all(q*q>=norm2(z[:,None]-a[idx])):raise ArithmeticError("endpoint distance rounding")
    upper=q+e[idx]+w
    which=np.argmin(upper,axis=1);best=idx[np.arange(len(z)),which];val=np.min(upper,axis=1)
    # Endpoint cone uses a hard foot and ANY point of the width-w terminal ball, with remaining exterior margin d-w.
    h=d-w
    good=val*val<2*(3*S//4)*h+h*h
    return good,best,val


def main():
    OUT.mkdir(exist_ok=True);cloud=np.load(next(Path("lens").rglob("certified-full-lens-fill-and-both-hard-inward-disks.npz")))
    base=np.rint(cloud["fill"]*S).astype(np.int64);B,I,e=all_cells();bt=directed.tree(B,e);it=directed.tree(I,e);m=marks()
    C=3*S//4
    result=[]
    for d_microns,w_microns in [(4000,1000),(10000,2500),(25000,6500),(50000,12000)]:
        d,w=d_microns*8,w_microns*8
        ok,_=price(base,B,e,*bt,C+d,False)
        z=base[ok>0]
        ok,_=price(z,I,e,*it,23600000-w,True);z=z[ok>0]
        if not len(z):continue
        endpoints=[endpoint(z,comp,d,w) for comp in m]
        U,V=[np.flatnonzero(ans[0]) for ans in endpoints]
        if not len(U) or not len(V):
            print("ENDPOINT_CONES",d,w,len(z),len(U),len(V),flush=True);continue
        tree=cKDTree(z)
        p=tree.query_pairs(416000,output_type="ndarray");lens=norm2(z[p[:,0]]-z[p[:,1]])
        # Entire Minkowski capsules between such center pairs clear all exterior balls.
        safe=lens<=4*((C+d)**2-(C+w)**2);p=p[safe];lens=lens[safe]
        i,j=p.T;k=len(z)
        src=np.r_[i,j,np.full(len(U),k),V];dst=np.r_[j,i,U,np.full(len(V),k+1)]
        weights=np.r_[np.sqrt(lens),np.sqrt(lens),endpoints[0][2][U],endpoints[1][2][V]]
        G=coo_matrix((weights,(src,dst)),shape=(k+2,k+2)).tocsr()
        dist,pr=dijkstra(G,indices=k,return_predecessors=True)
        if not np.isfinite(dist[-1]):
            print("NO_WIDE_ROUTE",d,w,len(z),len(U),len(V),flush=True);continue
        path=[];cur=int(pr[-1])
        while cur!=k:path.append(cur);cur=int(pr[cur])
        path=np.array(path[::-1]);verts=z[path]
        diam2=max(int(norm2(verts-p).max()) for p in verts)
        pairdiam=isqrt(diam2)+1+2*w
        if pairdiam>=23600000:
            print("OVERWIDE_PATH",d,w,pairdiam/S,flush=True);continue
        anchors=[int(ans[1][p]) for ans,p in zip(endpoints,[path[0],path[-1]])]
        tags=[M[2][index].tolist() for M,index in zip(m,anchors)]
        gaps=[int(ans[2][p]) for ans,p in zip(endpoints,[path[0],path[-1]])]
        maxedge=int(norm2(verts[1:]-verts[:-1]).max())
        assert maxedge<=4*((C+d)**2-(C+w)**2)
        assert max(gaps)**2<2*C*(d-w)+(d-w)**2
        row=dict(margin=d_microns,width=w_microns,sites=len(z),ports=[len(U),len(V)],path=len(path),
                 endpoint_upper_units8m=gaps,tags=tags,diameter_upper_units8m=pairdiam,max_edge2=maxedge)
        result.append(row);print("CONTINUOUS_POSITIVE_WIDTH_REAL_CONNECTION",row,flush=True)
        np.savez_compressed(OUT/f"rigorous-connection-width-{w_microns}.npz",vertices=verts,
                            hard_labels=np.array(tags),endpoints_upper=np.array(gaps),width=w,margin=d,scale=S)
    (OUT/"true-widest-corridors-of-finite-sampled-ranges.json").write_text(json.dumps(result,indent=2))

if __name__=="__main__":main()
