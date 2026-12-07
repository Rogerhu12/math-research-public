"""Enrich a fixed complete first-velocity field in local world coordinates, retaining both sides of the true rim."""
import json,sys,time,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix,csr_matrix
from scipy.sparse.linalg import lsmr
from flint import ctx
from r940_solve_for_all_three_world_velocity_components_on_the_true_fixed_nonreal_sphere_with_the_entire_native_material_disk_prescribed import Motion,stats,peak,ff,aa,exact_far_rate
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import read
def centers_from_grid(x,spacing):
    key=np.floor((x-x.min(axis=0))/spacing).astype(np.int64)
    code=np.ravel_multi_index(key.T,key.max(axis=0)+1);_,inv=np.unique(code,return_inverse=True)
    group=np.bincount(inv);c=np.column_stack([np.bincount(inv,weights=v)/group for v in x.T])
    err=np.sum((x-c[inv])**2,axis=1);order=np.lexsort((np.arange(len(x)),err,inv))
    idx=order[np.r_[True,np.diff(inv[order])!=0]]
    return x[idx]
def connectivity(X,c,r):
    a=cKDTree(X).sparse_distance_matrix(cKDTree(c),r,output_type="coo_matrix")
    ys=X[a.row]-c[a.col];q=np.maximum(0.,1-np.einsum("ij,ij->i",ys,ys)/r**2)
    keep=q>0
    return (a.row[keep],a.col[keep],ys[keep],q[keep])
def features(m,X,C,radii,inner_width):
    hh=m.h;old=hh.b;hh.b=inner_width;ms=[];ds=[];d2=[]
    for i in range(0,len(X),160):
        _,_,_,wt,gd,hess=hh.chart(X[i:i+160]);ms.append(1-wt);ds.append(-gd);d2.append(-hess)
    hh.b=old;mask=np.concatenate(ms);dm=np.vstack(ds);hm=np.vstack(d2)
    I=[];J=[];D=[];V=[];H=[];off=0
    for c,r in zip(C,radii):
        i,j,y,q=connectivity(X,c,r);k=q**5;dg=(-10*q**4/r**2)[:,None]*y
        grad=mask[i,None]*dg+k[:,None]*dm[i]
        base=(-10*q**4/r**2)[:,None,None]*np.eye(3)+(80*q**3/r**4)[:,None,None]*y[:,:,None]*y[:,None,:]
        hess=mask[i,None,None]*base+k[:,None,None]*hm[i]+dm[i,:,None]*dg[:,None,:]+dg[:,:,None]*dm[i,None,:]
        I.append(i);J.append(j+off);D.append(grad);H.append(hess[:,[0,0,0,1,1,2],[0,1,2,1,2,2]]);V.append(mask[i]*k);off+=len(c)
    return tuple(np.concatenate(v) for v in (I,J,V,D,H))
def scalar_operator(E,I,J,D,n,K):
    a=np.einsum("ij,ij->i",D,E[I,0]);b=np.einsum("ij,ij->i",D,E[I,1])
    blocks=[2*a[:,None]*E[I,0],2*b[:,None]*E[I,1],2**.5*(a[:,None]*E[I,1]+b[:,None]*E[I,0])]
    rr=np.tile(np.repeat(I,3)*3,3)+np.repeat(np.arange(3),3*len(I))
    cc=np.tile(np.repeat(J,3)*3+np.tile(np.arange(3),len(J)),3)
    return coo_matrix((np.concatenate(blocks).ravel(),(rr,cc)),shape=(3*n,3*K)).tocsr()
def solve(A,base,w,tr,ho,radii,cfg):
    K=A.shape[1];current=np.zeros(K);hist=[];best=None
    # A coefficient of a shorter-supported kernel carries a larger second derivative.
    rough=np.repeat((np.median(radii)/radii)**2,3)
    for j in range(cfg["rounds"]+1):
        v=base+(A@current).reshape(-1,3);s=peak(v);T=stats(s,w,tr);H=stats(s,w,ho)
        score=.50*T["max"]+.32*T["p99"]+.18*T["rms"];row=dict(step=j,train=T,held=H,objective=score)
        hist.append(row)
        if best is None or score<best[0]:best=(score,current.copy(),j)
        if j==cfg["rounds"]:break
        lev=np.maximum(.01,(s[tr]/max(T["p99"],1.e-8))**min(9,2+j))
        if j==0:lev=np.ones(len(tr))
        dw=np.sqrt(w[tr]/np.median(w[tr])*np.minimum(lev,200))
        ii=(3*tr[:,None]+np.arange(3)).ravel();M=A[ii].multiply(np.repeat(dw,3)[:,None]).tocsr()
        b=(-base[tr]*dw[:,None]).ravel();diag=np.maximum(np.sqrt(np.asarray(M.multiply(M).sum(axis=0)).ravel()),.12*rough)
        # A diagonal right scaling and an explicit physical roughness floor keep small active supports measurable.
        col=1/np.maximum(diag,rough);B=M.multiply(col).tocsr()
        out=lsmr(B,b,damp=cfg["damp"],atol=1.5e-7,btol=1.5e-7,maxiter=cfg["iterations"],x0=current/col)
        trial=out[0]*col;row.update(lsmr_stop=int(out[1]),iterations=int(out[2]),normal_residual=float(out[4]))
        current=trial if j==0 else .55*trial+.45*current
    return best,hist
def main(cfg,out):
    tic=time.perf_counter();ctx.prec=125
    p=read("mesh.zip",cfg["mesh"],"complete-free-world-cap-and-true-native-circle-0.npz")
    o=read("physical.zip",cfg["physical"],"independent-three-component-physical-cap-velocity-and-directed-first-strains.npz")
    patch=read("patches.zip",cfg["patches"],"open-true-c4-sphere-patches-and-enclosed-hamiltonian-shear.npz")
    sites=read("continuous.zip",cfg["continuous"],"genuine-native-analytic-center-family-and-retained-free-sites.npz")
    X=p["V"];E=p["local_frame"];W=o["hard_rim_W"];m=Motion(W,o["centers"],o["radii"]);tr=o["training"];ho=o["held"]
    C=[centers_from_grid(X[tr],s) for s in cfg["spacing"]];rad=np.concatenate([np.full(len(c),r) for c,r in zip(C,cfg["radii"])])
    I,J,phi,D,D2=features(m,X,C,cfg["radii"],cfg["free_gate"]);K=len(rad);A=scalar_operator(E,I,J,D,len(X),K)
    T=E@o["world_jacobian"]@E.transpose(0,2,1);T=T+T.transpose(0,2,1);base=np.stack([T[:,0,0],T[:,1,1],2**.5*T[:,0,1]],axis=1)
    (score,co,j),hist=solve(A,base,np.maximum(p["area_weight"],1e-12),tr,ho,rad,cfg);co=co.reshape(-1,3);phiM=coo_matrix((phi,(I,J)),shape=(len(X),K)).tocsr()
    V=o["world_velocity"]+phiM@co;Jtot=o["world_jacobian"].copy();Hm=[]
    for k in range(3):Jtot[:,:,k]+=coo_matrix((D[:,k],(I,J)),shape=(len(X),K)).tocsr()@co
    for k in range(6):Hm.append(coo_matrix((D2[:,k],(I,J)),shape=(len(X),K)).tocsr()@co)
    Hfine=np.stack(Hm,axis=2);Hnorm=np.sqrt(np.sum(Hfine**2*np.asarray([1,2,2,1,2,1]),axis=(1,2)))
    stiff=E@Jtot@E.transpose(0,2,1);sym=stiff+stiff.transpose(0,2,1);s=np.max(abs(np.linalg.eigvalsh(sym)),axis=1)
    assert np.max(abs(s-peak(base+(A@co.ravel()).reshape(-1,3))))<1.e-8
    # Preserve the old exact polynomial; all enrichment terms are compact radial fields on the verified far branch.
    allc=np.vstack([o["co"],co]);allx=np.vstack([o["centers"],*C]);r=np.r_[o["radii"],rad]
    coef=[[aa(ff(t)) for t in row] for row in allc];cen=[[aa(ff(t)) for t in row] for row in allx];rr=[aa(ff(t)) for t in r];am=[[aa(ff(t)) for t in row] for row in o["rigid_A"]]
    # A directed L-infinity coordinate exclusion reduces Arb work on thousands of remote supports.
    cert=[];raw=patch["sample_vertex"]
    rows=patch["certified_rate_row_lower_upper"][:,0].astype(int)
    for k in rows:
        j0=int(patch["exact_free_index"][k]);n=[F(int(a),int(patch["normal_denominators"][k])) for a in patch["normal_numerators"][k]]
        x=[ff(y)+F(181,200)*z for y,z in zip(sites["exact_free"][j0],n)];xf=np.array(list(map(float,x)))
        maybe=np.where(np.max(np.abs(allx-xf),axis=1)<=r+2.e-10)[0]
        # Coordinates are bounded by 26; the nominal double prefilter also has a dyadic safety proof.
        assert np.max(abs(allx))<26 and max(abs(z) for z in x)<26 and r.max()<10
        co1=coef[:10]+[coef[i+10] for i in maybe];c1=[cen[i] for i in maybe];r1=[rr[i] for i in maybe]
        lo,hi=exact_far_rate(x,n,F(4,10**23),F(2,10**11),co1,c1,r1,am);cert.append([int(k),lo,hi])
    cert=np.array(cert,np.int64);bn=co.ravel();d2audit=dict(max=float(Hnorm.max()),p99=float(np.quantile(Hnorm,.99)),rms=float(np.sqrt(np.average(Hnorm**2,weights=p["area_weight"]))))
    nv=np.einsum("ij,ij->i",V,p["normal"]);np.savez_compressed(out/"multiscale-local-cartesian-velocity-on-the-fixed-complete-nonreal-cap.npz",
       original_co=o["co"],original_centers=o["centers"],original_radii=o["radii"],rigid_A=o["rigid_A"],rigid_b=o["rigid_b"],new_co=co,new_centers=np.vstack(C),new_radii=rad,free_gate=cfg["free_gate"],
       world_velocity=V,total_world_jacobian=Jtot,correction_hessian=Hfine,normal_velocity=nv,proposed_peak=s,true_c4_independent_far=cert,training=tr,independent=ho)
    report=dict(previous_vertex_count=len(X),new_centers=[len(x) for x in C],new_unknowns=len(bn),sparse_nonzero=A.nnz,train=stats(s,p["area_weight"],tr),held=stats(s,p["area_weight"],ho),
       previous_train=hist[0]["train"],previous_held=hist[0]["held"],iteration_history=hist,selected=j,largest_new_co=float(np.linalg.norm(co,axis=1).max()),
       correction_ambient_hessian=d2audit,independent_spherical_points=dict(count=len(cert),maximum_lower=cert[:,1].max()/1e7,maximum_upper=cert[:,2].max()/1e7),
       seconds=time.perf_counter()-tic,meaning="One distinct multiscale world-velocity refinement on the original fixed C4 surface, retaining the exact complete hard disk velocity and its second jet. Only the independent spherical rows have directed continuum derivative enclosures.")
    (out/"summary.json").write_text(json.dumps(report,indent=2));print("MULTISCALE_CARTESIAN_FIRST_STRAIN",json.dumps({k:v for k,v in report.items() if k!="iteration_history"}),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
