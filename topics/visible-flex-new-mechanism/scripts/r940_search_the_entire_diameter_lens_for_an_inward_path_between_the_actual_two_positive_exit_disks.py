"""Price every cube in the full diameter lens and test connectivity of the two eroded hard caps."""
import json
from pathlib import Path

import numpy as np
from scipy.ndimage import label
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import minimum_spanning_tree
import directed
from close import OUT, physical, regular_samples, price, R, S, all_cells


def directed_nodes():
    a,nr,_=directed.recover(".",32800,25300)
    upper=a.reshape(1024,nr,19)[::8,::2].reshape(-1,19)
    low=np.load(next(Path("lowerbound").rglob("complete-positive-lower-directed-cell-enclosures.npz")))
    lu=low["X"].reshape(-1,512,3)[::3,::4].reshape(-1,3)
    ln=low["N"].reshape(-1,512,3)[::3,::4].reshape(-1,3)
    le=low["position_error"].reshape(-1,512)[::3,::4].ravel()
    ne=low["normal_error"].reshape(-1,512)[::3,::4].ravel()
    z=np.r_[upper[:,:3],lu];n=np.r_[-upper[:,3:6],ln]
    return z,n,np.r_[upper[:,12],le],np.r_[upper[:,13],ne],len(upper)


def norm2(x):return np.sum(x*x,axis=-1,dtype=np.int64)


def full_grid(d,D,h,nodes):
    z,n,e,f,count=nodes
    # Distances here use integer microunits. Half a cell diagonal is less than h*867/1000.
    X=z+(d*n+500000)//1000000;A=z-(d*n+500000)//1000000
    err=e+(d*f+999999)//1000000+2
    lim=D-2*d
    tree=cKDTree(X)
    shell=set([0,count])
    rng=np.random.default_rng(20261207)
    sphere=rng.normal(size=(160,3));sphere/=np.linalg.norm(sphere,axis=1)[:,None]
    for axis in sphere:
        shell.add(int(np.argmax(A@axis)))
    shell=np.array(sorted(shell))
    lower=np.max(A[shell]-lim-err[shell,None],axis=0)
    upper=np.min(A[shell]+lim+err[shell,None],axis=0)
    lower=(lower//h-1)*h;upper=((upper+h-1)//h+1)*h
    axes=[np.arange(l,r+1,h,dtype=np.int64) for l,r in zip(lower,upper)]
    shape=tuple(map(len,axes))
    rad=(h*867+999)//1000
    grid=np.zeros(shape,np.uint8)
    yz=np.stack(np.meshgrid(*axes[1:],indexing="ij"),-1).reshape(-1,2)
    for ii,v in enumerate(axes[0]):
        pts=np.c_[np.full(len(yz),v,np.int64),yz]
        _,jj=tree.query(pts)
        lo=2*d-rad-err[jj]
        ok=(lo<=0)|(norm2(pts-X[jj])>=lo*lo)
        cand=np.flatnonzero(ok)
        for i in shell:
            if not len(cand):break
            dd=lim+rad+err[i];cand=cand[norm2(pts[cand]-A[i])<=dd*dd]
        grid[ii].ravel()[cand]=1
    lbl,ncomp=label(grid,np.ones((3,3,3),np.uint8))
    def pset(p):
        j=np.array(np.rint((A[p]-lower)/h),int)
        ran=int(np.ceil((err[p]+rad)/h))+1
        ans=set()
        for x in np.ndindex(*([2*ran+1]*3)):
            ix=j+np.array(x)-ran
            if np.any(ix<0) or np.any(ix>=shape):continue
            off=np.maximum(np.abs(lower+h*ix-A[p])-(h+1)//2,0)
            if norm2(off)<=err[p]**2 and lbl[tuple(ix)]:ans.add(int(lbl[tuple(ix)]))
        return sorted(ans)
    la,lb=pset(0),pset(count)
    result=dict(offset=d,diameter_limit=D,mesh=h,shape=shape,kept=int(grid.sum()),
                components=int(ncomp),upper_base=la,lower_base=lb,
                overlap=sorted(set(la)&set(lb)),far_witnesses=len(shell))
    print("WHOLE_LENS",result,flush=True)
    if not la or not lb:raise ArithmeticError("mandatory pole leaves all boxes")
    return result,(axes,grid,lbl)


def free_cloud(axes,grid,disks):
    h=int(axes[0][1]-axes[0][0]);ii=np.asarray(np.nonzero(grid)).T
    z=np.array([a[i] for a,i in zip(axes,ii.T)]).T
    X,N,labels=regular_samples(disks,(4,3),(8,8));A=X-R*N
    B,I,e=all_cells()
    stats=[]
    for C,far,bound in [(B,False,int(.75*S)+8),(I,True,int(2.95*S)-8)]:
        tree,ids=directed.tree(C,e)
        ok,st=price(8*z,C,e,tree,ids,bound,far)
        z=z[ok>0];stats.append(st.tolist())
    z=z/1e6
    # Which components actually connect under normal-center alpha topology?
    # All hard vertices form the two connected true source patches.
    a=A[labels[:,0]==0];b=A[labels[:,0]==1]
    ka,kb=cKDTree(a),cKDTree(b)
    print("COMPLETE_ALLOWABLE_GRID",len(z),stats,flush=True)
    np.savez_compressed(OUT/"certified-full-lens-fill-and-both-hard-inward-disks.npz",
                        fill=z,originalA=A,labels=labels)
    if not len(z):return
    # Build a sparse minmax tree.  Dense allowable components are connected by
    # 26 grid neighbors; disjoint islands are linked through actual nearest cross vertices.
    from scipy.ndimage import label as components
    grid0=np.zeros(grid.shape,bool)
    idx=np.rint((z*1e6-np.array([a[0] for a in axes]))/h).astype(int)
    grid0[tuple(idx.T)]=True;lab,k=components(grid0,np.ones((3,3,3),np.uint8))
    col=lab[tuple(idx.T)]
    groups=[a,b]+[z[col==i] for i in range(1,k+1)]
    trees=[cKDTree(x) for x in groups]
    distance=np.zeros((len(groups),len(groups)));witness={}
    for i,g in enumerate(groups):
        for j in range(i):
            dd,kk=trees[j].query(g);u=int(np.argmin(dd));v=kk[u]
            distance[i,j]=distance[j,i]=dd[u]
            witness[str((i,j))]=[g[u].tolist(),groups[j][v].tolist()]
    tree=minimum_spanning_tree(distance).toarray()
    from scipy.sparse.csgraph import shortest_path
    _,pred=shortest_path(coo_matrix(tree+tree.T),indices=0,return_predecessors=True)
    route=[1]
    while route[-1]!=0:route.append(int(pred[route[-1]]))
    used=[tuple(sorted([i,j],reverse=True)) for i,j in zip(route,route[1:])]
    answer=dict(groups=[len(x) for x in groups],route=route,bridges=[witness[str(pair)] for pair in used],
                lengths=[float(distance[pair]) for pair in used])
    print("ACTUAL_CENTER_BRIDGES",answer,flush=True)
    (OUT/"actual-full-lens-center-bridges.json").write_text(json.dumps(answer,indent=2))


def main():
    OUT.mkdir(exist_ok=True);nodes=directed_nodes();disks=physical();rows=[]
    for d,D,h in [(374000,3700000,60000),(374000,3700000,30000),(374000,3750000,45000),
                  (360000,3750000,45000),(351900,3750000,45000)]:
        row,grid=full_grid(d,D,h,nodes);rows.append(row)
        (OUT/"all-complete-lens-covers.json").write_text(json.dumps(rows,indent=2))
        if d==374000 and h==30000:free_cloud(*grid[:2],disks)

if __name__=="__main__":main()
