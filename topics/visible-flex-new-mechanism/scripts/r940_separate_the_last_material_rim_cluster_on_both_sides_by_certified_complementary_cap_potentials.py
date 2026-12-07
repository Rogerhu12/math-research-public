"""Resolve the concentrated residual angular cluster with genuinely new two-sided boundary loads."""
import itertools,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.csgraph import connected_components,dijkstra
from scipy.sparse.linalg import splu
from r940_certify_intrinsic_marked_distances_by_tangent_lipschitz_potentials_on_the_true_continuous_cap import make_shell,tangent_certificate,ball_project,isup
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import Q,read
def main(cfg,out):
    tick=time.perf_counter();co=read("cones.zip",cfg["cones"],"true-normal-cones-and-hard-only-cubes-7.npz")
    data=read("ledger.zip",cfg["ledger"],"updated-complete-rim-pair-ledger.npz")
    d=7;h=16*Q//(1<<d);w=h/Q;cubes=co["cube_indices"];xyz,tet,codes=make_shell(cubes,d);n=len(xyz)
    cone=co["tet_cone"].copy();cone[np.repeat(co["hard_only"],6),0]=0;active=cone[:,0]!=0
    gn=np.linalg.norm(cone[:,1:4].astype(float),axis=1);nv=cone[:,1:4]/np.maximum(gn,1)[:,None];nv[gn==0]=[1,0,0]
    s=np.minimum(1,cone[:,4]/np.maximum(gn,1));c=np.sqrt(np.maximum(0,1-s*s))
    X=data["nominal_x"];E=data["position_errors"];lower=data["free_distance_lower_lattice"].copy()
    upper=data["terminal_world_upper_lattice"];offset=cfg["endpoint_arc_budget"]+cfg["terminal_cover_budget"]
    rhs_bound=upper+offset;non=data["nonlocal_cell"];ii,jj=np.triu_indices(len(X),1)
    ii,jj=ii[non[ii,jj]],jj[non[ii,jj]];m=len(ii)
    def status():return int(np.sum(lower[ii,jj]>=rhs_bound[ii,jj]))
    stride=(1<<d)+1;shift=X+8*Q;i,rem=np.divmod(shift,h);order=np.argsort(-rem,axis=1,kind="stable")
    v=i.copy();rim=[]
    for j in range(4):
        tag=(v[:,0]*stride+v[:,1])*stride+v[:,2];idx=np.searchsorted(codes,tag)
        if np.any(idx>=n) or not np.array_equal(xyz[idx],v):raise ArithmeticError("missing rim interpolation node")
        rim.append(idx)
        if j<3:v[np.arange(len(X)),order[:,j]]+=1
    rim=np.column_stack(rim);ur=np.take_along_axis(rem,order,axis=1)
    weight=-np.diff(np.column_stack([np.full(len(X),h),ur,np.zeros(len(X),np.int64)]),axis=1)
    cubeSet=set(map(tuple,cubes))
    for p,e in zip(shift,E):
        if any(v not in cubeSet for v in itertools.product(*[range((int(z)-int(e))//h,(int(z)+int(e))//h+1) for z in p])):
            raise ArithmeticError("rim enclosures outside extension domain")
    fst,lst=tet[:,:-1].ravel(),tet[:,1:].ravel();make=lambda i,j,val:coo_matrix((val,(i,j)),shape=(n,n)).tocsr()
    adj=make(fst,lst,np.ones(len(fst)));adj=adj+adj.T
    nc,lab=connected_components(adj,directed=False);keep=np.ones(n,bool);keep[np.unique(lab,return_index=True)[1]]=False
    if nc!=1:raise ArithmeticError("unconnected saved volume")
    lu=splu((diags(np.asarray(adj.sum(axis=1)).ravel())-adj)[keep][:,keep].tocsc(),permc_spec="MMD_AT_PLUS_A")
    edgepairs=np.sort(np.vstack([tet[:,[j,k]] for j,k in itertools.combinations(range(4),2)]),axis=1)
    edges,inv=np.unique(edgepairs,return_inverse=True,axis=0);es=np.full(len(edges),8.0)
    np.minimum.at(es,inv.ravel(),np.tile(np.where(active,1.,8.),6))
    j,k=edges.T;gr=make(j,k,w*np.linalg.norm(xyz[j]-xyz[k],axis=1)*es);gr=gr+gr.T
    apply=lambda f:(f[lst]-f[fst]).reshape(-1,3)
    trans=lambda v:np.bincount(lst,weights=v.ravel(),minlength=n)-np.bincount(fst,weights=v.ravel(),minlength=n)
    logs=[];source_history=[];kept=0
    for batch in range(cfg["source_limit"]):
        deficit=(rhs_bound-lower)[ii,jj]
        miss=deficit>0
        if not np.any(miss):break
        I=ii[miss];J=jj[miss];gap=deficit[miss]
        nmark=int(np.argmax(gap));p=int(I[nmark]);q=int(J[nmark])
        if batch%2:q,p=p,q;I,J=J,I
        if batch%3==0:
            weights=np.zeros(len(X));weights[q]=1.;weights[p]=-1.
        else:
            # Concentrate BOTH signs on the true residual cluster. This avoids
            # an artificial gauge or a source already cleared by a preceding field.
            delta=lambda lab,k: np.minimum((lab-k)%len(X),(k-lab)%len(X))
            chosen=(delta(I,p)<=10)&(delta(J,q)<=10)
            lam=np.maximum(1.,gap[chosen])**.5;lam/=lam.sum()
            weights=np.bincount(J[chosen],weights=lam,minlength=len(X))-np.bincount(I[chosen],weights=lam,minlength=len(X))
            weights*=.65;weights[p]-=.35;weights[q]+=.35
        if abs(weights.sum())>1.e-12 or not np.isfinite(weights).all():raise ArithmeticError("invalid signed boundary loads")
        load=np.bincount(rim.ravel(),weights=(weights[:,None]*weight/h).ravel(),minlength=n)
        a=rim[p,weight[p].argmax()];b=rim[q,weight[q].argmax()]
        g0,g1=dijkstra(gr,indices=[a,b],directed=False)
        f=.85*g0-.15*g1;f-=f[0];u=np.zeros((len(tet),3));z=apply(f);before=status();scores=[]
        for it in range(1,cfg["iterations"]+1):
            rhs=trans(z-u)+load;f[keep]=lu.solve(rhs[keep]);f[~keep]=0.
            vplus=1.7*apply(f)-.7*z+u
            z=ball_project(vplus,nv,s,c,w,active);u=vplus-z
            if it not in cfg["save_at"] and it!=cfg["iterations"]:continue
            pot=np.rint(f*10**7).astype(np.int64);df=apply(pot)
            if not np.isfinite(f).all():raise ArithmeticError("nonfinite spatial solution")
            if abs(pot).max()>1500000000 or abs(df).max()>1000000000:raise ArithmeticError("integer slope overflow")
            sp=isup(int(np.max(np.sum(df*df,axis=1))))
            norm=tangent_certificate(df[active],cone[active])
            if norm<=0:continue
            pay=np.sum(pot[rim]*weight,axis=1);est=(np.abs(pay[:,None]-pay[None,:])-sp*(E[:,None]+E[None,:]))//norm
            gain=int(np.sum((est[ii,jj]>=rhs_bound[ii,jj])&(lower[ii,jj]<rhs_bound[ii,jj])))
            np.maximum(lower,est,out=lower)
            np.savez_compressed(out/f"calibration-{batch}-{it}.npz",nodes=xyz,integer_potential=pot,scope="free",h=h,
                 Q=Q,depth=d,edge_norm_ceil=norm,global_spatial_norm_ceil=sp,rim_value_numerators=pay,rim_node_errors=E,
                 source=p,target=q,iterations=it)
            kept+=1;scores.append([it,gain,status(),int(lower[p,q])])
        log=dict(batch=batch,p=p,q=q,nonlocal_cells=m,cleared_before=before,cleared_after=status(),tests=scores,
                 chord_upper=upper[p,q]/Q,distance_lower=lower[p,q]/Q,seconds=time.perf_counter()-tick)
        print("ADAPTIVE_RIM_CALIBRATION",json.dumps(log),flush=True);logs.append(log)
    np.savez_compressed(out/"updated-complete-rim-pair-ledger.npz",free_distance_lower_lattice=lower,terminal_world_upper_lattice=upper,
        certified_continuum_margin=lower-rhs_bound,nonlocal_cell=non,Q=Q,nominal_x=X,position_errors=E)
    rec=dict(stages=logs,kept=kept,total_nonlocal=m,cleared=status(),unresolved=m-status(),seconds=time.perf_counter()-tick)
    (out/"summary.json").write_text(json.dumps(rec,indent=2));print("FINAL_ADAPTIVE_CALIBRATION",json.dumps({k:v for k,v in rec.items() if k!="stages"}),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
