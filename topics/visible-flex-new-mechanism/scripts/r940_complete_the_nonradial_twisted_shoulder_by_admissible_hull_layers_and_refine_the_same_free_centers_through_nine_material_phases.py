"""Complete source meshes with a fixed set of admissible fill sites and check every zero-set cell."""
import itertools
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.spatial import ConvexHull,cKDTree

from r940_restore_a_whole_nine_time_nonneutral_twisted_donor_the_two_ended_curved_shoulder_and_its_movable_flat_lower_disk import read_archive,unit
from r940_measure_the_complete_zero_set_variance_of_the_wells_envelope_of_actual_nonreal_donor_tangent_balls import dual_envelope,far_diam

MARK=2.452416319041


def registered(z,shoulder,it,radstep,nang,tail):
    stride=z["six"].shape[1]//nang
    X=z["six"][::radstep,::stride,0];N=z["N"][::radstep,::stride]
    w=shoulder[it]["W"][1:tail+1,::shoulder[it]["W"].shape[1]//nang]
    return (np.concatenate([X[0,:1],X[1:].reshape(-1,3),w[:,:,0].reshape(-1,3)]),
            np.concatenate([N[0,:1],N[1:].reshape(-1,3),unit(np.cross(w[:,:,1],w[:,:,2])).reshape(-1,3)]))


def spatial_candidates(A,h):
    hull=ConvexHull(A);cen=A.mean(axis=0)
    # Sample the actual triangulated hull as convex combinations. Move layers inward by homotheties.
    faces=[]
    for ii in hull.simplices:
        v=A[ii]
        n=max(1,int(np.ceil(np.linalg.norm(v-v[[1,2,0]],axis=1).max()/h)))
        i,j=np.triu_indices(n+1);b=np.column_stack([i,j-i,n-j])/n
        faces.append(b@v)
    face=np.unique(np.round(np.vstack(faces),11),axis=0)
    inner=[]
    for shrink in (.98,.90,.78,.64,.48,.32,.16):
        inner.append(cen+(face-cen)*shrink)
    # Add directions leaving the given inward sheet, wherever its actual outer balls allow.
    tails=[cen+(A-cen)*s for s in (.96,.88,.78,.63,.47)]
    axes=[np.arange(a+h/3,b,h) for a,b in zip(A.min(axis=0),A.max(axis=0))]
    cart=np.stack(np.meshgrid(*axes,indexing="ij"),axis=-1).reshape(-1,3)
    pieces=[]
    for X in np.array_split(cart,max(1,len(cart)//300+1)):
        if len(X):pieces.append(X[np.max(X@hull.equations[:,:3].T+hull.equations[:,3],axis=1)<-1e-8])
    return dict(face=face,inner=np.concatenate(inner),tails=np.concatenate(tails),cart=np.vstack(pieces))


def admissible(X,Btrees,R,margin):
    if not len(X):return X
    ok=np.ones(len(X),dtype=bool)
    for tree in Btrees:
        ok&=tree.query(X)[0]>=2*R+margin
    return X[ok]


def compress(points,spacing):
    if not len(points):return points
    # Sort deterministically, retaining one physical candidate per voxel; positions stay admissible.
    labels=np.floor(points/spacing).astype(int)
    _,ids=np.unique(labels,axis=0,return_index=True)
    return points[np.sort(ids)]


def inspect(A,F,R,seed,details=False):
    cloud=np.concatenate([A,F])
    rec,arr=dual_envelope(cloud,R,seed,details)
    D=far_diam(cloud)+2*R
    return dict(D=D,margin=rec["global_gradient_radius"]-D/10,
                radius=rec["global_gradient_radius"],macro=MARK-.3*D,
                variance=rec["maximum_active_variance"],topology=rec["finite_topology"],
                sites=len(cloud),extra=len(F),max_perturb=rec["max_input_displacement"],
                limiting=rec["top_cells"][:3]),arr


def main(cfg,out):
    tm=time.perf_counter()
    z=read_archive("input-donor.zip",(cfg["input_size"],cfg["input_sha"]))("held-complete-twisted-donor-1.npz")
    rd=read_archive("input-shoulder.zip",(cfg["shoulder_size"],cfg["shoulder_sha"]))
    shoulder=[rd(f"all-real-nonradial-shoulder-{i:02d}.npz") for i in range(9)]
    params=[];best=None;winner=None
    for tail,R in itertools.product(cfg["tail_indices"],cfg["radii"]):
        # The common fill is selected against actual upper data at all nine times.
        clouds=[registered(z,shoulder,i,4,128,tail) for i in range(9)]
        X,N=clouds[0];A=X-R*N
        btrees=[cKDTree(xx+R*nn) for xx,nn in clouds]
        cand=spatial_candidates(A,cfg["candidate_spacing"])
        safety={key:admissible(val,btrees,R,cfg["margin"]) for key,val in cand.items()}
        prescriptions=(("cart",.30,["cart"]),("boundary",.26,["face","inner"]),
                       ("full32",.32,["face","inner","tails","cart"]),("full22",.22,["face","inner","tails","cart"]),
                       ("shell",.19,["face","inner","tails"]))
        for name,step,parts in prescriptions:
            F=compress(np.concatenate([safety[k] for k in parts]),step)
            stats,_=inspect(A,F,R,940)
            row=dict(R=R,tail=tail,physical_width=float(shoulder[0]["distance"][tail]),method=name,**stats)
            params.append(row)
            value=min(row["margin"],row["macro"]/.3/10)
            if row["topology"]["regular_boundary_components"]!=1:value-=1
            if best is None or value>best:
                best=value;winner=(R,tail,name,F.copy())
            print("REFINED_FILL_CANDIDATE",R,tail,name,stats["radius"],stats["D"],stats["margin"],stats["macro"],len(F),flush=True)
    R,tail,name,F=winner
    fixed=dict(fill=F,R=R,tail=tail,time_grid=np.array([float(q["tau"]) for q in shoulder]))
    np.savez_compressed(out/"fixed-admissible-physical-interior-centers.npz",**fixed)
    allrows=[]
    for dr,nu,phases in cfg["refinements"]:
        for i in phases:
            X,N=registered(z,shoulder,i,dr,nu,tail);A=X-R*N;B=X+R*N
            minclear=float(cKDTree(B).query(F)[0].min()-2*R) if len(F) else 0.
            hardgap=float(cKDTree(A).query(B)[0].min()-2*R)
            stats,data=inspect(A,F,R,940,True)
            row=dict(radial_stride=dr,angles=nu,phase=i,hardgap=hardgap,fill_clearance=minclear,**stats)
            allrows.append(row)
            if i in (0,8) and dr==cfg["refinements"][-1][0] and nu==cfg["refinements"][-1][1]:
                np.savez_compressed(out/f"true-phase-{i}-refined-finite-mixed-complex.npz",**data,hardX=X,hardN=N,B=B,sourceA=A,fill=F,R=R)
            print("FROZEN_FILL_TRUE_REFINEMENT",dr,nu,i,stats["radius"],stats["D"],stats["margin"],minclear,stats["topology"],flush=True)
    result=dict(science=time.perf_counter()-tm,search=params,selected=[R,tail,name],refinements=allrows,
                scope="The fill is fixed before true site and time refinements. These are finite floating mixed complexes, not an outward continuous-source transfer.")
    (out/"summary.json").write_text(json.dumps(result,indent=2))
    print("FROZEN_FILL_PRICE_COMPLETE",result["selected"],result["science"],flush=True)


if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
