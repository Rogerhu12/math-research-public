"""Price the entire three-dimensional maximal visible body and check a proposed exterior rolling ball using integer witnesses."""
from pathlib import Path
from math import isqrt,ceil
import json,sys
import numpy as np
from scipy import ndimage
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
out=Path("max-star")
Q=10_000_000;R=4_900_000;C=np.array([-672071,-15809357,13798040],dtype=np.int64)
def ceil_sqrt(x):
    x=int(x);r=isqrt(x);return r+(r*r<x)
def main(h):
    data=np.fromfile(out/"cell.bin",np.uint8);n=round(len(data)**(1/3));assert n**3==len(data)
    bits=data.reshape((n,n,n));dh=ceil_sqrt(3*(h//2)**2)+1
    pad=ceil(1.60*Q/h);off=n//2+pad;n=n+2*pad
    cube=np.zeros((n,n,n),np.uint8)
    cube[pad:-pad,pad:-pad,pad:-pad]=bits
    safe=np.argwhere(cube==3).astype(np.int32);poss=np.argwhere(cube!=0).astype(np.int32)
    tree=cKDTree(safe);ptree=cKDTree(poss)
    sd=ndimage.distance_transform_edt(cube!=3).astype(np.float32)*(h/Q)
    pd=ndimage.distance_transform_edt(cube==0).astype(np.float32)*(h/Q)
    # These meshes visualize the two bounding offset sets. The exact signs below use integer distances.
    for name,field,level in [('inside',sd,R/Q),('outside',pd,(R+dh)/Q)]:
        verts,faces,normals,_=marching_cubes(field,level,allow_degenerate=False)
        X=(verts.astype(np.float64)-off)*(h/Q)+C/Q
        np.savez_compressed(out/(name+'-complete-world-shell.npz'),X=X,F=faces,N_marching=normals,site_grid_step=h/Q,center=C/Q)
    np.savez_compressed(out/'all-allowed-and-possible-center-cells.npz',safe=safe,possible=poss,origin=C/Q-off*h/Q,step=h/Q)
    # Distances between occupied interior centers supply independently valid diameter lower bounds.
    far=safe[np.argmax(np.sum((safe-safe[0])**2,axis=1))]
    other=safe[np.argmax(np.sum((safe-far)**2,axis=1))]
    span=other.astype(np.int64)-far
    diam_lower=isqrt(int(span@span)*h*h)+2*R
    result=dict(grid_step=h/Q,whole_possible=len(poss),whole_proved_inside=len(safe),N=n,diameter_lower=diam_lower/Q,tests=[])
    for rq in (4820000,4700000,4500000,4200000,3800000):
        # Preliminary floating EDT selects promising exterior points, never a positive certificate.
        outer=(sd>=(R+rq-dh)/Q)
        center_distance=ndimage.distance_transform_edt(~outer).astype(np.float32)*(h/Q)
        s=(pd-(dh+R)/Q)
        gain=center_distance-(rq+dh)/Q+s
        valid=(s>0)&(s<rq/Q)&(center_distance>0)
        gain[~valid]=-100.
        idx=np.argpartition(gain.ravel(),-48)[-48:];ids=idx[np.argsort(-gain.ravel()[idx])]
        best=None;passed=False
        for flat in ids:
            z=np.array(np.unravel_index(flat,gain.shape),dtype=np.int64)
            if not valid[tuple(z)]:continue
            # Recompute the global minimum against every center of a possible cube, exactly.
            dtab=poss-z;d2=int(np.min(np.einsum('ij,ij->i',dtab,dtab)))
            slo=isqrt(d2*h*h)-dh-R
            if not 0<slo<rq:continue
            A=rq-slo+dh;ch=(A+h-1)//h
            raw=np.mgrid[-ch:ch+1,-ch:ch+1,-ch:ch+1].reshape(3,-1).T.astype(np.int64)
            raw=raw[np.einsum('ij,ij->i',raw,raw)*h*h<=A*A]
            cc=z+raw
            # A KD-tree proposes one actual interior class-3 point for each candidate center cube.
            _,i=tree.query(cc,workers=1);pick=safe[i];assert np.all(cube[tuple(pick.T)]==3)
            delta=pick-cc
            mx=int(np.einsum('ij,ij->i',delta,delta).max())*h*h
            slack=R+rq-dh-ceil_sqrt(mx)
            rec=dict(r=rq/Q,z=((z-off)*h+C).tolist(),z_index=z.tolist(),exterior_ball=slo/Q,covering_cubes=len(cc),integer_margin=slack,heuristic=float(gain[tuple(z)]))
            if best is None or slack>best["integer_margin"]:best=rec
            if slack>0:
                passed=True
                np.savez_compressed(out/('outside-roll-rejection-'+str(rq)+'.npz'),z=z,voxel_centers=cc,inside_witnesses=pick,scale=Q,h=h,halfdiag=dh,R=R,r=rq,s=slo,integer_margin=slack)
                break
        result["tests"].append(dict(r=rq/Q,strict_rejection=passed,best=best,search_max=float(gain.max())))
        print(json.dumps(result["tests"][-1]),flush=True)
    (out/'whole-body-price.json').write_text(json.dumps(result,indent=2));print(json.dumps({k:v for k,v in result.items() if k!='tests'}),flush=True)
if __name__=="__main__":main(int(sys.argv[1]))
