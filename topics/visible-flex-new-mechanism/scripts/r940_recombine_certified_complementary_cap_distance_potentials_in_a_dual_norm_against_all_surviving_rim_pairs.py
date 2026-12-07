"""Separate remaining material-pair demands using linear combinations of already certified spatial potentials."""
import itertools,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r940_certify_intrinsic_marked_distances_by_tangent_lipschitz_potentials_on_the_true_continuous_cap import make_shell,tangent_certificate,isup,Q,read
from r940_determine_the_entire_native_minimizing_angle_window_and_compare_every_other_moving_rim_chord_against_true_cap_calibrations import all_station_potential
def main(cfg,out):
    tic=time.perf_counter();data=read("stage.zip",cfg["stage"],"updated-complete-rim-pair-ledger.npz")
    raw=read("cones.zip",cfg["cones"],"true-normal-cones-and-hard-only-cubes-7.npz")
    cone=raw["tet_cone"].copy();cone[np.repeat(raw["hard_only"],6),0]=0
    dep=7;h=16*Q//(1<<dep);xyz,tet,codes=make_shell(raw["cube_indices"],dep);active=cone[:,0]!=0
    fst,lst=tet[:,:-1],tet[:,1:];basis=[];boundary=[];grads=[]
    for archive,desc,items in (("cones.zip",cfg["cones"],cfg["previous"]),("stage.zip",cfg["stage"],cfg["new"])):
        for member in items:
            p=read(archive,desc,member)
            if not np.array_equal(p["nodes"],xyz):raise ArithmeticError("different spatial atlas")
            a=p["integer_potential"].astype(float)/float(p["edge_norm_ceil"])
            basis.append((a*(h/Q))-(a[0]*(h/Q)))
            grads.append((a[lst]-a[fst])[active])
            pi,norm,sp=all_station_potential(p,raw,None,data["nominal_x"],data["position_errors"])
            boundary.append(pi/(Q*norm))
    D=np.ascontiguousarray(np.stack(grads,axis=2));basis=np.stack(basis,axis=1);boundary=np.stack(boundary,axis=1)
    nvar=D.shape[-1];upper=data["terminal_world_upper_lattice"];low=data["free_distance_lower_lattice"].copy()
    offset=cfg["endpoint_error"]+cfg["terminal_error"];bound=upper+offset;non=data["nonlocal_cell"]
    ii,jj=np.triu_indices(len(upper),1);ii,jj=ii[non[ii,jj]],jj[non[ii,jj]];count=lambda:int(np.sum(low[ii,jj]>=bound[ii,jj]))
    nn=cone[active,1:4].astype(float);nnorm=np.linalg.norm(nn,axis=1)
    unit=nn/np.maximum(1,nnorm)[:,None];unit[nnorm==0]=[1.,0.,0.]
    sine=np.minimum(1,cone[active,4]/np.maximum(1,nnorm));cos=np.sqrt(np.maximum(0,1-sine*sine))
    cuts=[np.eye(nvar),-np.eye(nvar)];cut_rhs=[np.full(nvar,8.),np.full(nvar,8.)]
    used=np.zeros(len(ii),bool);stats=[]
    def ray_of_load(a):
        g=np.einsum("ijk,k->ij",D,a);z=np.einsum("ij,ij->i",g,unit)
        horiz=g-z[:,None]*unit;ht=np.linalg.norm(horiz,axis=1)
        full=(abs(z)*cos<=ht*sine)
        ray=np.where(full[:,None],g/np.maximum(1.e-14,np.linalg.norm(g,axis=1))[:,None],
             cos[:,None]*horiz/np.maximum(1.e-14,ht)[:,None]+(np.sign(z)*sine)[:,None]*unit)
        return np.einsum("ij,ij->i",g,ray),ray
    def circle_delta(j,k):
        s=np.abs(j-k);return np.minimum(s,len(upper)-s)
    for j in range(cfg["pairs"]):
        deficit=bound[ii,jj]-low[ii,jj];scores=np.where(used,-2**44,deficit)
        if scores.max()<=0:break
        ip=int(np.argmax(scores));p,q=int(ii[ip]),int(jj[ip])
        near=np.minimum(np.maximum(circle_delta(ii,p),circle_delta(jj,q)),np.maximum(circle_delta(ii,q),circle_delta(jj,p)))
        used|=near<cfg["repulsion"]
        objective=boundary[q]-boundary[p]
        before=count();best=None;value=-np.inf
        for it in range(cfg["cut_rounds"]):
            A=np.vstack(cuts);rhs=np.concatenate(cut_rhs)
            lp=linprog(-objective,A_ub=A,b_ub=rhs,bounds=[(None,None)]*nvar,method="highs")
            if not lp.success:raise ArithmeticError("finite separation problem unexpectedly failed")
            s,ray=ray_of_load(lp.x);L=float(s.max())
            if L<=1e-12:break
            score=float(objective@lp.x/L)
            if score>value:value=score;best=lp.x/L
            if L<1.0001:break
            inds=np.argpartition(s,-24)[-24:]
            inds=inds[s[inds]>1+2e-5]
            sel=np.einsum("ij,ijk->ik",ray[inds],D[inds])
            cuts.extend([sel,-sel]);cut_rhs.extend([np.ones(len(sel)),np.ones(len(sel))])
        if best is None:continue
        pot=np.rint((basis@best)*10**7).astype(np.int64)
        if np.max(abs(pot))>1500000000:raise ArithmeticError("potential lattice range")
        df=pot[lst]-pot[fst]
        if np.max(abs(df))>1000000000:raise ArithmeticError("potential square overflow")
        M=tangent_certificate(df[active],cone[active]);sp=isup(int(np.sum(df*df,axis=1).max()))
        if M<=0:continue
        rec=dict(integer_potential=pot,nodes=xyz,edge_norm_ceil=M,global_spatial_norm_ceil=sp,h=h,depth=dep)
        pay,_,_=all_station_potential(rec,raw,None,data["nominal_x"],data["position_errors"])
        ee=data["position_errors"]
        actual=(np.abs(pay[:,None]-pay[None,:])-sp*(ee[:,None]+ee[None,:]))//M
        gain=np.maximum(actual-low,0);maxgain=int(gain[ii,jj].max())
        if maxgain:
            np.savez_compressed(out/f"certified-combined-rim-potential-{j}.npz",**rec,selected_pair=[p,q],coefficient=best)
            np.maximum(low,actual,out=low)
        rr=dict(i=j,p=p,q=q,fit_dimension=nvar,max_gain_lattice=maxgain,new_cleared=count()-before,
            remaining=len(ii)-count(),candidate_lower=float(actual[p,q]/Q),true_chord_upper=float(upper[p,q]/Q),
            lp_rounds=it+1,cut_count=sum(len(v) for v in cut_rhs))
        stats.append(rr);print("CERTIFIED_CAP_DUAL_COMBINATION",json.dumps(rr),flush=True)
    np.savez_compressed(out/"updated-complete-rim-pair-ledger.npz",free_distance_lower_lattice=low,
         terminal_world_upper_lattice=upper,certified_continuum_margin=low-bound,nonlocal_cell=non,Q=Q,
         nominal_x=data["nominal_x"],position_errors=data["position_errors"])
    summary=dict(stages=stats,closed=count(),remaining=len(ii)-count(),total=len(ii),seconds=time.perf_counter()-tic)
    (out/"summary.json").write_text(json.dumps(summary,indent=2));print("FULL_RIM_DUAL_RETURN",json.dumps({k:v for k,v in summary.items() if k!="stages"}),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
