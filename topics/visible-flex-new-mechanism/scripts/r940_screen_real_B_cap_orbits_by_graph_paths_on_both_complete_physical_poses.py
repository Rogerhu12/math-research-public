"""Look for complete reflection orbits outside the B waist that can still buy a 30 percent displacement."""
import itertools
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
from r940_continue_the_true_adjacent_B_endpoint_with_an_off_waist_material_label import restore

R=.33065
DLOW=3.30305801
DTOP=3.306938
# The certified B metric comparison over its old clock is smaller than this.
SCALE=1.00000001


def edges_for_poses(points):
    # Use several scales. A valid graph path bounds intrinsic distance even
    # when its Euclidean projection or material stationary path crosses a seam.
    n=len(points[0])
    edges=[]
    for P in points:
        tree=cKDTree(P)
        dist,idx=tree.query(P,k=112,workers=1)
        for j in [1,2,3,4,6,9,13,17,24,31,44,63,87,111]:
            q=np.arange(n);v=idx[:,j];length=dist[:,j]
            keep=(length<1.94*R)&(q!=v)
            a=np.minimum(q[keep],v[keep]);b=np.maximum(q[keep],v[keep])
            d=2*R*np.arcsin(length[keep]/(2*R))*SCALE+5.e-10
            edges.append(np.c_[a,b,d])
    E=np.vstack(edges)
    ids=E[:,0].astype(np.int64)*n+E[:,1].astype(np.int64)
    order=np.lexsort((E[:,2],ids))
    first=np.r_[True,np.diff(ids[order])!=0]
    best=E[order[first]]
    return best[:,0].astype(int),best[:,1].astype(int),best[:,2]


def projections(material,poses):
    n=len(material)
    i,j,dist=edges_for_poses(poses)
    lo={};hi={}
    for mask in range(1,8):
        subset=np.array([(mask>>k)&1 for k in range(3)],dtype=bool)
        lens=np.stack([np.linalg.norm(P[:,subset],axis=1) for P in poses])
        # Small errors in the initial and known endpoint positions are guarded
        # numerically here. A proof would interval-evaluate the original jets.
        low=lens.max(axis=0)/SCALE-1.e-8
        lo[mask]=R*np.sin(np.clip(low/R,0.,np.pi/2))
        best=lens.min(axis=0)+1.e-8;loc=np.flatnonzero(best<.997*R)
        if not len(loc):
            hi[mask]=np.full(n,np.inf);continue
        d0=SCALE*R*np.arcsin(best[loc]/R)+1.e-8
        to=np.full(len(loc),n)
        graph=coo_matrix((np.r_[dist,dist,d0],(np.r_[i,j,to],np.r_[j,i,loc])),shape=(n+1,n+1))
        hi[mask]=dijkstra(graph.tocsr(),indices=n,directed=True)[:-1]
        assert np.isfinite(hi[mask]).all()
    # Two commuting material reflections can be applied successively. A
    # shortest route through a fixed axis yields a stronger pair constraint.
    for unused in range(3):
        for mask in range(1,8):
            for m in range(1,mask):
                k=mask^m
                if (m&mask)==m:hi[mask]=np.minimum(hi[mask],hi[m]+hi[k])
    return lo,hi


def select(H,Y,ma):
    A=np.abs(H[0]);B=np.abs(Y[0]);n=len(B)
    lo,hi=projections(ma,[A,B])
    low=np.stack([lo[2**j] for j in range(3)],axis=1)
    high=np.stack([hi[2**j] for j in range(3)],axis=1)
    outside=np.minimum(A[:,2],B[:,2])>.20
    base=np.linalg.norm(B-A,axis=1)
    possible=np.sqrt(np.maximum((high-A)**2,(A-low)**2).sum(axis=1))
    goal=.3*DTOP
    # For exploration first use the corners of the three ranges. For each
    # corner test every sum of squares in addition to the three coordinates.
    best=np.zeros(n)-np.inf
    extra=np.full(n,np.inf);direction=np.zeros((n,3))
    for corner in itertools.product((0,1),repeat=3):
        C=np.where(corner,high,low)
        v=C-B
        upper=np.ones(n)
        for mask in (3,5,6,7):
            ix=np.array([(mask>>k)&1 for k in range(3)],dtype=bool)
            aa=(v[:,ix]**2).sum(axis=1);bb=(B[:,ix]*v[:,ix]).sum(axis=1)
            cc=(B[:,ix]**2).sum(axis=1)-hi[mask]**2
            upper=np.minimum(upper,(-bb+np.sqrt(np.maximum(0.,bb**2-aa*cc)))/np.maximum(aa,1e-50))
        upper=np.maximum(0.,upper)
        W=B-A
        far=np.linalg.norm(W+upper[:,None]*v,axis=1)
        best=np.maximum(best,far)
        aa=(v*v).sum(axis=1);bb=(W*v).sum(axis=1);cc=(W*W).sum(axis=1)-goal**2
        step=(-bb+np.sqrt(np.maximum(0.,bb*bb-aa*cc)))/np.maximum(aa,1.e-50)
        pay=step*np.sqrt(aa)
        use=(far>goal+1.e-4)&(pay<extra)&outside
        extra[use]=pay[use]
        direction[use]=v[use]/np.sqrt(aa[use,None])
    for key,score in [('SEED',base),('BOX',possible),('SUBSET_CORNER',best),('CLOSEST_TO_GOAL',-extra)]:
        idx=np.argmax(np.where(outside,score,-np.inf))
        print(key,json.dumps(dict(material=ma[idx].tolist(),initial=A[idx].tolist(),endpoint=B[idx].tolist(),
            seed=base[idx],box=possible[idx],corner=best[idx],min_extra_by_trials=extra[idx],axis_direction=direction[idx].tolist(),
            coordinate_upper=high[idx].tolist(),half_intrinsic_upper=[hi[m][idx] for m in range(1,8)])),flush=True)
    print('GLOBAL_RANGE',n,outside.sum(),np.count_nonzero(outside&(possible>=.3*DLOW)),
          np.count_nonzero(outside&(best>=goal)),float(possible.max()),flush=True)
    return extra,direction,possible


if __name__=='__main__':
    for i,(H,Y,ma) in enumerate(restore()):
        print('GRID',i,flush=True)
        select(H,Y,ma)
