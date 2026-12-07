"""Build actual complete two-disk skins in diameter-controlled subsets of the full center lens."""
import json
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull,cKDTree,distance
from scipy.ndimage import label
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
import close
from close import OUT,R, physical, regular_samples, picked_functions, diam


def longest(q):
    ids=ConvexHull(q).vertices
    src=q[ids]
    best=(-1.,0,0)
    for i in range(0,len(ids),64):
        v=distance.cdist(src[i:i+64],src)
        a,b=np.unravel_index(np.argmax(v),v.shape)
        if v[a,b]>best[0]:best=(float(v[a,b]),int(ids[i+a]),int(ids[b]))
    return best


def beyond_hard(cloud,hard):
    v=hard[ConvexHull(hard).vertices]
    return np.concatenate([np.max(distance.cdist(g,v),axis=1) for g in np.array_split(cloud,max(1,len(cloud)//64))])


def choose(core,cloud,pressure,diam_limit):
    # Retain every center on the proposed route if they can coexist at the same diameter.
    if len(core)>1 and distance.pdist(core).max()>diam_limit:return None
    if len(core):
        safe=np.ones(len(cloud),bool)
        for group in np.array_split(core,max(1,len(core)//16)):
            safe&=distance.cdist(cloud,group).max(axis=1)<=diam_limit-1e-8
        cloud=cloud[safe];pressure=pressure[safe]
    c=np.r_[cloud,core]
    weight=np.r_[pressure, np.full(len(core),np.inf)]
    for _ in range(len(c)):
        D,i,j=longest(c)
        if D<=diam_limit-1e-8:return c
        idx=i if weight[i]<=weight[j] else j
        if not np.isfinite(weight[idx]):return None
        other=j if idx==i else i
        # All sites in the same conflicting end that have relatively low priority can be dropped together.
        take=(np.linalg.norm(c-c[other],axis=1)>diam_limit-1e-8)&(weight<=weight[other])
        take[idx]=True
        c=c[~take];weight=weight[~take]
        if len(c)<4:return None
    return None


def tracks(z,initial,labels,penalty):
    # Certified fill is already located on a regular Cartesian grid.
    tree=cKDTree(z);upper=initial[labels[:,0]==0];lower=initial[labels[:,0]==1]
    nearU=cKDTree(upper).query(z)[0];nearL=cKDTree(lower).query(z)[0]
    pairs=tree.query_pairs(.0521,output_type="ndarray")
    i,j=pairs.T; w=np.linalg.norm(z[i]-z[j],axis=1)*(1+.65*(penalty[i]+penalty[j]))
    for cap in [.14,.25,.40,.70,.92]:
        u=np.flatnonzero(nearU<=cap);v=np.flatnonzero(nearL<=cap)
        if not len(u) or not len(v):continue
        p=np.r_[i,j,np.full(len(u),len(z)),v];q=np.r_[j,i,u,np.full(len(v),len(z)+1)]
        G=coo_matrix((np.r_[w,w,nearU[u]+.000001,nearL[v]+.000001],(p,q)),shape=(len(z)+2,)*2).tocsr()
        d,pr=dijkstra(G,indices=len(z),return_predecessors=True)
        if np.isfinite(d[-1]):
            path=[];cur=int(pr[-1])
            while cur!=len(z):
                if cur<0:raise ArithmeticError("lost route")
                path.append(cur);cur=int(pr[cur])
            return np.array(path[::-1]),cap
    return None,None


def main():
    OUT.mkdir(exist_ok=True)
    close.subsimplices,close.circles=picked_functions("shared.py",("subsimplices","circles"))
    dual,=picked_functions("shared.py",("dual_envelope",))
    compress,=picked_functions("fill.py",("compress",))
    z=np.load(next(Path("lens").rglob("certified-full-lens-fill-and-both-hard-inward-disks.npz")))["fill"]
    prior=np.load(next(Path("base").rglob("all-certifiably-admissible-added-sites.npz")))["fill"]
    disks=physical();xx,nn,labels=regular_samples(disks,(2,2),(4,4));A=xx-R*nn
    dg=beyond_hard(z,A)
    # Use the actual initial admissible-region center station; these are directions in world coordinates.
    directions=np.r_[np.zeros((1,3)),np.eye(3),-np.eye(3)]
    rows=[];best=-1.e6
    for direction in directions:
        b=z@direction
        shift=(b-b.min())/max(np.ptp(b),1e-9)
        path,cap=tracks(z,A,labels,shift)
        if path is None:
            print("NO_GRID_ROUTE",direction,flush=True);continue
        core=z[path]
        for target in [2.90,2.9499]:
            if np.max(dg[path])>target:continue
            C=np.r_[z[dg<=target],prior];C=compress(C,.075)
            near=cKDTree(core).query(C)[0]
            score=-near+.17*(C@direction)
            sel=choose(core,C,score,target)
            if sel is None or not len(sel):continue
            xyz=np.r_[A,sel];D=diam(xyz)+2*R
            rec,data=dual(xyz,R,672420,retain=True)
            topology=rec["finite_topology"];margin=rec["global_gradient_radius"]-D/10
            row=dict(direction=direction.tolist(),target=target,route_len=len(path),route_step_cap=cap,
                     fill=len(sel),D=D,radius=rec["global_gradient_radius"],margin=margin,
                     topology=topology,top_cells=rec["top_cells"][:4])
            rows.append(row);print("COMPLETE_ROUTED_INITIAL_SURFACE",row,flush=True)
            (OUT/"all-complete-nonconvex-routes.json").write_text(json.dumps(rows,indent=2))
            val=margin-2*abs(topology["regular_boundary_components"]-1)-2*topology["b1"]
            if val>best:
                best=val
                np.savez_compressed(OUT/"whole-two-positive-exit-skin-routed.npz",A=data["A"],
                    T=data["T"],unperturbed=xyz,R=R,hardX=xx,hardN=nn,material_labels=labels,
                    fill=sel,route=core,diameter=D,global_gradient_radius=rec["global_gradient_radius"])
    
if __name__=="__main__":main()
