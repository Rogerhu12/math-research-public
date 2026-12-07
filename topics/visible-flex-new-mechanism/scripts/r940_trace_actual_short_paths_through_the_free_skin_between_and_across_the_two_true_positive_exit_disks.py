"""Find actual short intrinsic routes through an entire two-disk Wells initial surface."""
import json
from pathlib import Path
import subprocess

import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from skimage.measure import marching_cubes

from close import physical

OUT=Path("out")
R=.375


def query(points):
    np.savetxt("query.txt", points,header=str(len(points)),comments="",fmt="%.16g")
    subprocess.run(["./oracle","eval","sites.txt","query.txt","values.bin"],check=True)
    v=np.fromfile("values.bin","<f8").reshape(-1,16)
    if len(v)!=len(points) or not np.all(np.isfinite(v)):raise ArithmeticError("invalid oracle")
    return v


def roots(X):
    X=X.copy()
    for _ in range(7):
        v=query(X);g=v[:,1:4];g2=np.einsum("ij,ij->i",g,g)
        if g2.min()<=.001:raise ArithmeticError("station reached a critical region")
        X-=v[:,0,None]*g/g2[:,None]
        if np.max(np.abs(v[:,0]))<2e-11:break
    v=query(X)
    if np.max(np.maximum(np.abs(v[:,0]),v[:,5]/(2*R)))>2e-9:raise ArithmeticError("projection lost")
    return X,v


def build_stations(A,hardX,nstep):
    lo=A.min(0)-R-.08;hi=A.max(0)+R+.08
    counts=(np.ceil((hi-lo)/nstep)).astype(int)+1
    grid=np.meshgrid(*[np.arange(n) for n in counts],indexing="ij")
    X=np.stack(grid,-1).reshape(-1,3)*nstep+lo
    vals=np.concatenate([query(b)[:,0] for b in np.array_split(X,max(1,len(X)//18000))])
    V,F,_,_=marching_cubes(vals.reshape(counts), level=0, spacing=(nstep,)*3)
    Y,v=roots(np.vstack((hardX,V+lo)))
    shift=np.linalg.norm(Y[:len(hardX)]-hardX,axis=1).max()
    print("WHOLE_SURFACE_STATIONS",len(X),len(V),len(F),shift,np.abs(v[:,0]).max(),v[:,5].max(),flush=True)
    return Y,F+len(hardX),v


def material_stations(shapeA,shapeB):
    marks=[]
    for radius,angles,p in [(shapeA[0],shapeA[1],0),(shapeB[0],shapeB[1],1)]:
        marks.append((p,0,0))
        for i in np.unique(np.rint(np.array([.375,.625,.8125,1.])*(radius-1)).astype(int)):
            for j in range(0,angles,angles//32):marks.append((p,i,j))
    return np.asarray(marks,int)


def positioned(disks,tags,shift,clock):
    X=np.empty((len(tags),3))
    for part,(positions,_) in enumerate(disks):
        h=tags[:,0]==part
        r,u=tags[h,1:].T
        du=shift*positions.shape[1]/512*(clock if part else 1.)
        # FFT evaluation uses native radius stations and exact material bearings.
        from scipy.signal import resample
        for d in np.unique(r):
            j=r==d
            if abs(du-round(du))<1e-10:
                X[np.where(h)[0][j]]=positions[d,(u[j]+round(du))%positions.shape[1]]
            else:
                z=resample(positions[d],8*positions.shape[1],axis=0)
                ids=np.rint(8*(u[j]+du)).astype(int)
                if np.max(abs(ids-8*(u[j]+du)))>1e-9:raise ArithmeticError("shift")
                X[np.where(h)[0][j]]=z[ids%len(z)]
    return X


def main():
    OUT.mkdir(exist_ok=True)
    routed=list(Path("skin").rglob("whole-two-positive-exit-skin-routed.npz"))
    if routed:
        data=np.load(routed[0]);chosen=dict(global_gradient_radius=float(data["global_gradient_radius"]))
        rows=json.loads(next(Path("skin").rglob("all-complete-nonconvex-routes.json")).read_text())
        if not any(row["topology"]["regular_boundary_components"]==1 and row["topology"]["b1"]==0 for row in rows):
            print("NO_CONNECTED_REGULAR_ROUTED_SURFACE",flush=True);return
    else:
        base=next(Path("skin").rglob("all-complete-skins.json"))
        rec=json.loads(base.read_text())
        viable=[row for row in rec if row["finite_topology"]["regular_boundary_components"]==1
                and row["global_gradient_radius"]>.04]
        if not viable:
            print("NO_REGULAR_SPHERICAL_FINITE_SKIN",[(r["index"],r["finite_topology"]) for r in rec]);return
        chosen=max(viable,key=lambda r:r["global_gradient_radius"])
        data=np.load(next(Path("skin").rglob("whole-two-positive-exit-skin-"+str(chosen["index"])+".npz")))
    A=data["A"];np.savetxt("sites.txt",A,header=f"{len(A)} {R}",comments="",fmt="%.17g")
    disks=physical();tags=material_stations(disks[0][0].shape,disks[1][0].shape)
    X0=positioned(disks,tags,0,0)
    Y,F,V=build_stations(A,X0,.054)
    rr=chosen["global_gradient_radius"]-.00005
    # Path estimates are conditional on the measured finite reference reach.
    # A later interval proof can reuse precisely the same material stations.
    pair=cKDTree(Y).query_pairs(min(.24,.95*rr),output_type="ndarray")
    lens=np.linalg.norm(Y[pair[:,0]]-Y[pair[:,1]],axis=1)+2e-8
    edge=2*rr*np.arcsin(lens/(2*rr))
    p,q=pair.T
    K=coo_matrix((np.r_[edge,edge],(np.r_[p,q],np.r_[q,p])),shape=(len(Y),len(Y))).tocsr()
    ids=np.arange(len(tags))
    D,prev=dijkstra(K,directed=False,indices=ids,return_predecessors=True)
    U=D[:,:len(ids)]
    if not np.all(np.isfinite(U)):raise ArithmeticError("disconnected graph on material points")
    sel=np.triu(np.ones(U.shape,bool),1)
    diff=tags[:,None,0]!=tags[None,:,0]
    records=[];paths={}
    for clock in [-1,-.5,0,.5,1]:
        allmax=np.zeros_like(U);phase=np.zeros(U.shape,int)
        for sh in range(0,65,4):
            Xt=positioned(disks,tags,sh,clock)
            dist=np.linalg.norm(Xt[:,None]-Xt[None],axis=2)
            new=dist>allmax;phase[new]=sh;allmax=np.maximum(dist,allmax)
        gap=allmax*np.sqrt((1-1e-6)/(1+1e-6))-U
        for cat,mask in [("upper",~diff&(tags[:,0,None]==0)),("cross",diff),("lower",~diff&(tags[:,0,None]==1))]:
            i,j=np.unravel_index(np.argmax(np.where(sel&mask,gap,-np.inf)),U.shape)
            walk=[j]
            while walk[-1]!=i:
                nxt=prev[i,walk[-1]]
                if nxt<0:raise ArithmeticError("path reconstruction")
                walk.append(nxt)
            walk=np.array(walk[::-1]);key=cat+"-"+str(clock)
            paths[key]=walk
            records.append(dict(group=cat,clock=clock,pair=[int(i),int(j)],tags=tags[[i,j]].tolist(),phase=float(phase[i,j]*2*np.pi/512),
                                alltime_chord=float(allmax[i,j]),initial_path=float(U[i,j]),gap=float(gap[i,j]),sites=len(walk)))
            print("REAL_INITIAL_SURFACE_ROUTE",records[-1],flush=True)
    (OUT/"upper-and-cross-and-lower-material-route-tests.json").write_text(json.dumps(records,indent=2))
    np.savez_compressed(OUT/"entire-numerical-physical-skin-and-material-paths.npz",
                        Y=Y,F=F,implicit_records=V,tags=tags,hardX=X0,hard_projection_displacement=Y[:len(tags)]-X0,
                        initial_path_lengths=U,graph_radius=rr,**paths)

if __name__=="__main__":main()
