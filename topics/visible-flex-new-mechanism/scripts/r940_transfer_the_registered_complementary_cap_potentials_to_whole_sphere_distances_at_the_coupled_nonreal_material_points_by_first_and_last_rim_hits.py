"""Transfer fixed free-cap calibrations to genuine whole-sphere distances using first and last rim hits."""
import itertools,json,math,sys,time
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from r940_recheck_every_complementary_cap_calibration_by_an_independent_squared_normal_cone_test_and_price_all_continuous_rim_cells import load_members,member,integer_sqrt
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import Q,read
from r940_place_many_actual_free_nonreal_cap_points_together_with_every_fixed_hard_rim_station_by_a_single_spatial_cone_problem import cone,ratios,certify
def bary(x,e,box,codes):
    stride=129;h=16*Q//128;n=len(x);shift=x+8*Q;cell,rem=np.divmod(shift,h);order=np.argsort(-rem,axis=1,kind="stable");v=cell.copy();idx=[]
    safe=np.fromiter((all(q in box for q in itertools.product(*[range((int(z)-int(er))//h,(int(z)+int(er))//h+1) for z in pt])) for pt,er in zip(shift,e)),bool,count=n)
    for j in range(4):
        tag=(v[:,0]*stride+v[:,1])*stride+v[:,2];k=np.searchsorted(codes,tag);k=np.minimum(k,len(codes)-1);safe&=codes[k]==tag;idx.append(k)
        if j<3:v[np.arange(n),order[:,j]]+=1
    z=np.take_along_axis(rem,order,axis=1);w=np.column_stack([h-z[:,0],z[:,0]-z[:,1],z[:,1]-z[:,2],z[:,2]])
    return np.column_stack(idx),w,safe
def hard_material_free(q,e,bank):
    raw=bank["X"].reshape(-1,3);sites=(raw*Q+50000000)//10**8
    gap=int(np.ceil(bank["eX_N"][...,0].max()*Q/1e8))+math.ceil(Q*(F(1,128)+4*F(355,113*1024)))+3
    ok=[]
    for pt,er in zip(q,e):
        dx=sites-pt;d=int(np.min(np.einsum("ij,ij->i",dx,dx)))
        ok.append(d>(gap+int(er))**2)
    return np.array(ok)
def proof_limits(f,i,j,hard,U,L,er,C):
    flows=[]
    for role in range(2):
        for t in (8,6,4):
            key=f"phase{t}_role{role}";es=f[key+"_load_edge"];v=f[key+"_integer_load"]
            normlo=np.array([math.isqrt(sum(int(z)**2 for z in w)) for w in v],np.int64)
            normhi=np.array([int(d)+int(int(d)**2<sum(int(z)**2 for z in w)) for d,w in zip(normlo,v)],np.int64)
            work=abs(sum(sum(int(k)*int(z) for k,z in zip(w,C[t,j[a]])) for a,w in zip(es,v) if hard[a]))
            E=er[t,es];wl=work-sum(int(k)*int(z) for k,z in zip(normhi,E));wu=work+sum(int(k)*int(z) for k,z in zip(normhi,E))
            denomU=sum(int(k)*int(z) for k,z in zip(normhi,U[es]));denomL=sum(int(k)*int(z) for k,z in zip(normlo,L[es]))
            best_possible=float(F(wu,denomL));lower=float(F(wl,denomU))
            priority=normhi*(U[es]-L[es]);sort=np.argsort(-priority)
            flows.append(dict(phase=t,role=role,number=len(es),current_lower=lower,optimistic_true_contraction_upper=best_possible,
                edge_priority=es[sort[:20]].tolist(),top_uncertainty_share=float(priority[sort[:20]].sum()/max(1,priority.sum()))))
    return flows
def main(cfg,out):
    ti=time.perf_counter();archives={k:load_members(k+".zip",d) for k,d in cfg["calibration_archives"].items()}
    cone_data=member(archives["cones"],"true-normal-cones-and-hard-only-cubes-7.npz");bank=member(archives["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    f=read("coupled.zip",cfg["coupled"],"simultaneous-rim-and-mutual-free-point-positions-with-balanced-integer-stresses.npz")
    replay=read("replay.zip",cfg["replay"],"independently-replayed-all-phase-free-cap-prices.npz");X=replay["X"];E=replay["E"]
    q=f["initial_coordinate"];e=f["initial_error"];n=len(q);N=len(X);assert N==1024
    h=16*Q//128;cells=cone_data["cube_indices"];box=set(map(tuple,cells));a0=next(iter(cfg["fields"]));z0=member(archives[a0],cfg["fields"][a0][0]);nd=z0["nodes"];codes=(nd[:,0]*129+nd[:,1])*129+nd[:,2]
    allx=np.vstack([q,X]);alle=np.r_[e,E];idx,wgt,valid=bary(allx,alle,box,codes);assert valid[n:].all()
    usable=valid[:n]&hard_material_free(q,e,bank)
    PF=np.zeros((n,N),np.int64);FF=np.zeros((n,n),np.int64)
    for name,files in cfg["fields"].items():
        for file in files:
            z=member(archives[name],file);assert np.array_equal(z["nodes"],nd)
            a=z["integer_potential"];m=int(z["edge_norm_ceil"]);s=int(z.get("global_spatial_norm_ceil",m));v=(a[idx]*wgt).sum(axis=1)
            PF=np.maximum(PF,(abs(v[:n,None]-v[None,n:])-s*(e[:,None]+E[None,:]))//m)
            FF=np.maximum(FF,(abs(v[:n,None]-v[None,:n])-s*(e[:,None]+e[None,:]))//m)
    # These ordinary Euclidean chords also bound the free-only paths.
    dx=q[:,None]-X[None,:];PF=np.maximum(PF,integer_sqrt(np.sum(dx*dx,axis=2),False)-e[:,None]-E[None,:])
    dx=q[:,None]-q[None,:];FF=np.maximum(FF,integer_sqrt(np.sum(dx*dx,axis=2),False)-e[:,None]-e[None,:])
    dx=X[:,None]-X[None,:];H=np.maximum(0,integer_sqrt(np.sum(dx*dx,axis=2),False)-E[:,None]-E[None,:])
    orig=H.copy()
    for shift in range(1,129):H=np.maximum(H,np.roll(orig,(-shift,-shift),axis=(0,1)))
    # Any free-to-rim path has a first hit on the rim; any free-to-free route which leaves the cap has first and last hits.
    arc=math.ceil(F(3999,1000)*F(355,113)*Q/N);J=np.empty((n,N),np.int64)
    for k in range(n):J[k]=(PF[k,:,None]+H).min(axis=0)
    L=f["hard_lower"].copy();LL=f["free_lower"].copy();src=f["source_angles"]
    L[usable]=np.maximum(L[usable],J[usable][:,src]-2*arc)
    for k in np.where(usable)[0]:
        z=(J[k,None,:]+PF[usable]).min(axis=1)-4*arc
        LL[k,usable]=np.maximum(LL[k,usable],np.minimum(FF[k,usable],z))
    LL=np.maximum(LL,LL.T);np.fill_diagonal(LL,0)
    assert np.all(L<=f["hard_upper"]) and np.all(LL<=f["free_upper"])
    i=f["edge_from"];j=f["edge_to"];hard=f["hard_target"];aa,bb=np.triu_indices(n,1);K=len(src)
    oldds=np.r_[f["hard_lower"].ravel(),f["free_lower"][aa,bb]];ds=np.r_[L.ravel(),LL[aa,bb]]
    U=np.r_[f["hard_upper"].ravel(),f["free_upper"][aa,bb]];allerr=np.column_stack([np.tile(f["hard_error"],(1,n)),np.zeros((len(f["hard_error"]),len(aa)),np.int64)])
    flow=proof_limits(f,i,j,hard,U,ds,allerr,f["hard_center"])
    records=[];fields=dict(material_index=f["material_index"],valid_free_point=usable,free_cap_to_rim_lower=PF,free_cap_pair_lower=FF,
        whole_hard_to_rim_lower=H,new_material_rim_lower=L,new_material_pair_lower=LL,angle_error_lattice=arc)
    for t in (8,6,4):
        C=f["hard_center"][t];er=-allerr[t];Y=f[f"phase{t}_role1_position"]/Q;r=ratios(Y,i,j,hard,ds,er,C)
        mask=np.zeros(len(i),bool);mask[f[f"phase{t}_role1_load_edge"]]=True
        a=np.arange(n)[:,None]*K+np.argsort(-r[:n*K].reshape(n,K),axis=1)[:,:8];mask[a.ravel()]=True;mask[np.argsort(-r)[0:700]]=True
        best=None;low=None;hr=[]
        for step in range(6):
            sol,ix=cone(i,j,hard,ds,er,mask,C,n);v=np.asarray(sol.x);assert np.isfinite(v).all()
            y=v[:-1].reshape(n,3);dual=np.asarray(sol.z).reshape(-1,4)[:,1:];ub,lb,ed,iflow,yq=certify(y,dual,ix,i,j,hard,ds,er,C,n,K)
            hr.append(dict(step=step,active=len(ix),status=str(sol.status),upper=ub/1e8,lower=lb/1e8))
            if best is None or ub<best[0]:best=ub,yq.copy()
            if low is None or lb>low[0]:low=lb,ed.copy(),iflow.copy()
            r=ratios(y,i,j,hard,ds,er,C);bad=(r>v[-1]+4e-6)&~mask
            if not bad.any() or best[0]<99999999:break
            sel=np.flatnonzero(bad);mask[sel[np.argsort(-r[sel])[:1200]]]=True
        records.append(dict(phase=t,upper=best[0]/1e8,lower=low[0]/1e8,stages=hr))
        fields[f"phase{t}_positions"]=best[1];fields[f"phase{t}_edge"]=low[1];fields[f"phase{t}_integer_load"]=low[2]
    np.savez_compressed(out/"true-first-last-material-distance-transfer-and-coupled-placement.npz",**fields)
    ret=dict(verified_free_points=int(usable.sum()),registered_points=n,potentials=sum(map(len,cfg["fields"].values())),
      improved_edges=int(np.sum(ds>oldds)),max_true_lower_improvement=float((ds-oldds).max()/Q),records=records,prior_balanced_stress_potential=flow,
      seconds=time.perf_counter()-ti,meaning="Only the first and last passages through the complete material rim transfer free-cap calibrations into bounds on the whole initial surface. The true inside/outside tests concern the registered point clouds, not arbitrary fillings or all material points.")
    (out/"summary.json").write_text(json.dumps(ret,indent=2));print("WHOLE_TRANSFER_AND_COUPLED_SOLVES",json.dumps({**ret,"prior_balanced_stress_potential":[{k:v for k,v in row.items() if k!="edge_priority"} for row in flow]}),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
