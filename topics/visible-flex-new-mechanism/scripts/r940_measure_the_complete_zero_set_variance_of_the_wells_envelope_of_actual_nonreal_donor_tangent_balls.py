"""Compute the full finite Wells envelope of true hard tangent balls using the Delaunay dual."""
import itertools
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.spatial import ConvexHull, Delaunay, cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial.distance import pdist

from r940_restore_a_whole_nine_time_nonneutral_twisted_donor_the_two_ended_curved_shoulder_and_its_movable_flat_lower_disk import read_archive, unit


def hard_source(donor,collar,native_step,angular_step,include):
    xx=donor["six"][::native_step,::angular_step,0]
    nn=donor["N"][::native_step,::angular_step]
    X=[xx[0,:1],xx[1:].reshape(-1,3)]
    N=[nn[0,:1],nn[1:].reshape(-1,3)]
    if include:
        w=collar["W"][3::3,::4*angular_step]
        X.append(w[:,:,0].reshape(-1,3))
        N.append(unit(np.cross(w[:,:,1],w[:,:,2])).reshape(-1,3))
    return np.concatenate(X),np.concatenate(N)


def far_diam(a):
    h=ConvexHull(a);X=a[h.vertices]
    return float(pdist(X).max())


def expand(A,B,R,spacing,gap):
    if spacing==0:return A.copy()
    # Every added center belongs to conv(A), so the exact finite diameter is preserved.
    axes=[np.arange(lo+spacing/3,hi,spacing) for lo,hi in zip(A.min(axis=0),A.max(axis=0))]
    x=np.stack(np.meshgrid(*axes,indexing="ij"),axis=-1).reshape(-1,3)
    ht=ConvexHull(A);eq=ht.equations;x=x[cKDTree(B).query(x)[0]>=2*R+gap]
    kept=[]
    for v in np.array_split(x,max(1,len(x)//256+1)):
        if len(v):kept.append(v[np.max(v@eq[:,:3].T+eq[:,3],axis=1)<-1e-7])
    return np.vstack([A,*kept])


def subsimplices(parent):
    d=parent.shape[1]-1
    combos=np.asarray(list(itertools.combinations(range(d+1),d)),dtype=int)
    all_simp=parent[:,combos].reshape(-1,d)
    uniq,rev=np.unique(all_simp,axis=0,return_inverse=True)
    return uniq,rev.reshape(-1,d+1)


def circles(X,T):
    x=X[T];D=x[:,1:]-x[:,:1];d=T.shape[1]-1
    if d==1:
        center=(x[:,0]+x[:,1])/2
        radius=np.sum((x[:,1]-x[:,0])**2,axis=1)/4
        return center,radius,np.full(len(T),True)
    if d==3:
        v=np.linalg.solve(D,.5*np.sum(D*D,axis=2)[...,None])[...,0]
        bary=np.linalg.solve(D.swapaxes(1,2),v[...,None])[...,0]
    else:
        M=D@D.swapaxes(1,2)
        bary=np.linalg.solve(M,.5*np.sum(D*D,axis=2)[...,None])[...,0]
        v=np.einsum("ij,ijk->ik",bary,D)
    center=x[:,0]+v
    return center,np.sum(v*v,axis=1),(bary.min(axis=1)>=-1e-11)&(bary.sum(axis=1)<=1+1e-11)


def dual_envelope(A,R,seed,retain=False):
    # The explicitly stored small displacements make the finite Delaunay input generic.
    # The signed-ball and diameter checks on unperturbed input are reported separately.
    rng=np.random.default_rng(seed)
    X=A+rng.uniform(-1.,1.,A.shape)*3e-7
    dt=Delaunay(X,qhull_options="Qbb Qc Qz Q12")
    T=np.sort(dt.simplices,axis=1)
    tris,map_tet=subsimplices(T);edges,map_tri=subsimplices(tris)
    simplices={1:edges,2:tris,3:T};maps={2:map_tri,3:map_tet};pts={}
    tree=cKDTree(X)
    for dim,ii in simplices.items():
        c,rho,inside=circles(X,ii)
        pts[dim]=dict(c=c,rho=rho,inside=inside)
    pts[1]["M"]=pts[1]["rho"]
    for dim in (2,3):
        d=pts[dim]
        d["M"]=np.where(d["inside"],d["rho"],pts[dim-1]["M"][maps[dim]].max(axis=1))
    d=pts[3];d["lo"]=d["rho"].copy();d["hi"]=d["rho"].copy()
    # An unbounded Voronoi face is detected by incidence to one hull triangle.
    hulltri=(np.bincount(map_tet.ravel(),minlength=len(tris))==1)
    for dim in (2,1):
        d=pts[dim];m=maps[dim+1];higher=pts[dim+1]
        lo=np.full(len(d["rho"]),np.inf);hi=np.full(len(lo),-np.inf)
        np.minimum.at(lo,m.ravel(),np.repeat(higher["lo"],m.shape[1]))
        np.maximum.at(hi,m.ravel(),np.repeat(higher["hi"],m.shape[1]))
        # If the affine circumcenter belongs to the dual it minimizes the empty radius.
        near=tree.query(d["c"])[0]**2
        gab=near>=d["rho"]-1e-10*np.maximum(1,d["rho"])
        d["lo"]=np.where(gab,d["rho"],lo);d["hi"]=hi
        if dim==2:d["hi"][hulltri]=np.inf
    # Skin-body homotopy: use the unshrunk alpha complex of radius sqrt(2)R.
    threshold=2*R**2
    include={i:pts[i]["lo"]<=threshold for i in (1,2,3)}
    ee=edges[include[1]]
    b0=connected_components(coo_matrix((np.ones(len(ee)),(ee[:,0],ee[:,1])),shape=(len(X),len(X))),directed=False,return_labels=False)
    out_t=~include[3];rank=np.full(len(T),-1,dtype=int);rank[out_t]=np.arange(out_t.sum())
    beyond=int(out_t.sum())
    outside_ids=np.flatnonzero(out_t)
    first=np.full(len(tris),beyond,dtype=int);second=np.full(len(tris),beyond,dtype=int)
    flat=map_tet[out_t].ravel();owners=np.repeat(rank[outside_ids],4)
    order=np.argsort(flat,kind="stable");flat=flat[order];owners=owners[order]
    starts=np.r_[True,flat[1:]!=flat[:-1]]
    if len(flat):
        first[flat[starts]]=owners[starts];second[flat[~starts]]=owners[~starts]
    free=~include[2]
    cg=coo_matrix((np.ones(free.sum()),(first[free],second[free])),shape=(beyond+1,beyond+1))
    holes=int(connected_components(cg,directed=False,return_labels=False)-1)
    euler=int(len(X)-include[1].sum()+include[2].sum()-include[3].sum())
    topo=dict(alpha_counts=[len(X),*[int(include[i].sum()) for i in (1,2,3)]],b0=int(b0),b2=holes,
              b1=int(b0)+holes-euler,regular_boundary_components=int(b0)+holes)
    maxima=[];critical=[]
    for dim,(ii,d) in enumerate(zip(simplices.values(),pts.values()),start=1):
        vmax=np.minimum(d["M"],4*R**2-d["lo"])
        vmin=np.maximum(0,4*R**2-d["hi"])
        hit=vmax>=vmin-1e-12
        if not np.any(hit):continue
        ids=np.flatnonzero(hit)
        order=ids[np.argsort(-vmax[ids])[:12]]
        maxima.append(float(vmax[order[0]]))
        for idx in order:
            critical.append(dict(dim=dim,ids=ii[idx].tolist(),variance=float(vmax[idx]),
                                 alpha_min=float(d["lo"][idx]),mec2=float(d["M"][idx]),
                                 circumradius2=float(d["rho"][idx])))
    vv=max([0.]+maxima)
    r0=np.sqrt(max(0.,R*R-vv/2))
    finite=dict(vertices=len(X),edges=len(edges),triangles=len(tris),tetrahedra=len(T),
                all_dim_max=maxima,maximum_active_variance=vv,global_gradient_radius=float(r0),
                top_cells=sorted(critical,key=lambda v:-v["variance"])[:16],
                max_input_displacement=float(np.linalg.norm(X-A,axis=1).max()),finite_topology=topo)
    data=dict(A=X,T=T,tri=tris,edges=edges) if retain else {}
    return finite,data


def measure_weighted_marks(arc_path):
    from fractions import Fraction as F
    from math import isqrt
    from scipy.optimize import linprog
    mark=read_archive(arc_path,(3148,"a0468a334016c75340dad3eb40b4ccb7274fda9868ef3f13438f056a1e960dfe"))("enclosed-64-actual-physical-marks.npz")
    X=mark["X"];e=mark["eX"];scale=int(mark["scale"])
    P=X[:16].astype(float)/scale;Q0=np.roll(X,-8,axis=0)[:16].astype(float)/scale
    v=(P*P+Q0*Q0).sum(axis=1);dot=(P[:,:2]*Q0[:,:2]).sum(axis=1);cr=P[:,0]*Q0[:,1]-P[:,1]*Q0[:,0];zz=P[:,2]*Q0[:,2]
    # Every four-point orbit has zero mean; the horizontal covariance commutes with a quarter turn.
    angles=np.arange(512)*2*np.pi/512
    ray=np.cos(angles[:,None])*dot+np.sin(angles[:,None])*cr
    A=np.block([[ray,-np.ones((len(ray),1)),np.zeros((len(ray),1))],
                [zz[None],np.zeros((1,1)),-np.ones((1,1))],[-zz[None],np.zeros((1,1)),-np.ones((1,1))]])
    sol=linprog(np.r_[-v,2.,2.],A_ub=A,b_ub=np.zeros(len(A)),A_eq=np.r_[np.ones(16),0,0][None],b_eq=[1.],
                bounds=[(0,None)]*18,method="highs")
    if not sol.success:raise ArithmeticError(sol.message)
    nums=np.maximum(0,np.rint(sol.x[:16]*10**8).astype(np.int64));total=int(nums.sum())
    w=[F(int(i),total) for i in nums]
    def rhi(q,n=10**12):
        return F(isqrt(q.numerator*n*n//q.denominator)+1,n)
    def rlo(q,n=10**12):
        return F(isqrt(q.numerator*n*n//q.denominator),n)
    totalV=F(0);D=F(0);C=F(0);Z=F(0);err=F(0)
    for i,wi in enumerate(w):
        p=[F(int(z),scale) for z in X[i]];q=[F(int(z),scale) for z in X[(i+8)%64]]
        totalV+=wi*sum(j*j for j in p+q)
        D+=wi*(p[0]*q[0]+p[1]*q[1]);C+=wi*(p[0]*q[1]-p[1]*q[0]);Z+=wi*p[2]*q[2]
        err+=wi*F(int(e[i])+int(e[(i+8)%64]),scale)**2
    nominal=totalV-2*rhi(D*D+C*C)-2*abs(Z)
    lower=rlo(nominal)-rhi(err)
    print("SAME_TRUE_WEIGHTED_MARKS",str(lower),float(lower),nums.tolist(),flush=True)
    return dict(true_lower=str(lower),decimal=float(lower),weights=[str(v0) for v0 in w],nominal_squared=str(nominal),error2=str(err))


def main(cfg,out):
    start=time.perf_counter()
    donor=read_archive("input-donor.zip",(cfg["input_size"],cfg["input_sha"]))("held-complete-twisted-donor-1.npz")
    shoulder=read_archive("input-shoulder.zip",(cfg["shoulder_size"],cfg["shoulder_sha"]))("all-real-nonradial-shoulder-00.npz")
    weighted=measure_weighted_marks("input-physical-marks.zip")
    rows=[];best=None
    for include in (False,True):
        X,N=hard_source(donor,shoulder,4,2,include)
        for R in cfg["radii"]:
            hardA=X-R*N;B=X+R*N
            D=far_diam(hardA)+2*R
            # Source zero-to-itself distances equal 2R. Report genuine violations if any.
            support_gap=float(cKDTree(hardA).query(B)[0].min()-2*R)
            for spacing in cfg["fill_spacing"]:
                A=expand(hardA,B,R,spacing,cfg["clearance"])
                fin,data=dual_envelope(A,R,940,True)
                delta=fin["global_gradient_radius"]-D/10
                rec=dict(shoulder=include,R=R,spacing=spacing,hard_count=len(hardA),centers=len(A),
                         support_gap=support_gap,initial_envelope_diameter=D,mark_margin=max(2.4511225707,weighted["decimal"])-.3*D,
                         global_radius_margin=delta,**fin)
                rows.append(rec)
                rank=delta-2*max(0.,-rec["mark_margin"])
                if best is None or rank>best[0]:
                    best=(rank,len(rows)-1)
                    np.savez_compressed(out/"actual-finite-wells-critical-complex.npz",**data,hardX=X,hardN=N,R=R,B=B,baseA=A)
                print("WHOLE_WELLS_ENVELOPE",json.dumps({k:v for k,v in rec.items() if k!="top_cells"}),flush=True)
    report=dict(science=time.perf_counter()-start,rows=rows,best=best[1],weighted_marks=weighted,scope="Finite perturbed centers, floating Delaunay dissection and all zero-set cells. True continuum transfer and sharp reach are separate.")
    (out/"summary.json").write_text(json.dumps(report,indent=2))
    print("WHOLE_WELLS_COMPLETE",best,report["science"],flush=True)


if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
