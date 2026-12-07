"""Couple true cap material points by their mutual distances and all moving hard-rim distances."""
import json,sys,time,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import clarabel
from scipy.sparse import csc_matrix,coo_matrix
from flint import arb,ctx
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import Q,read,root,cdiv
def choose(d,balls,n):
    q=d["endpoint"]/Q;sel=np.where(d["upper"].min(axis=1)>.06*Q)[0];slack=balls["minimum_signed_slack_lattice"][-1,sel,0]
    order=sel[np.argsort(slack)];idx=[];available=np.ones(len(q),bool);dist=np.full(len(q),np.inf)
    def add(j):
        idx.append(int(j));available[j]=False
        np.minimum(dist,np.linalg.norm(q-q[j],axis=1),out=dist)
    for j in order:
        if dist[j]>.32:add(j)
        if len(idx)>=n//4:break
    while len(idx)<n:
        cand=sel[available[sel]];add(cand[np.argmax(dist[cand])])
    return np.asarray(idx,dtype=np.int64)
def edge_upper(xx,ep):
    n=len(xx);z=xx[:,None,:]-xx[None,:,:];ds=np.einsum("ijk,ijk->ij",z,z)
    dl=np.maximum(0,root(ds,False)-ep[:,None]-ep[None,:])
    dh=root(ds,True)+ep[:,None]+ep[None,:];rad=814*Q//1000
    direct=np.full((n,n),10**11,np.int64);mask=dh<2*rad-4
    ctx.prec=100
    for key in np.unique(dh[mask]):
        a=arb(2*rad)*(arb(int(key))/(2*rad)).asin();u=int(float(a.upper()))+2
        assert a<=arb(u);direct[dh==key]=u
    np.fill_diagonal(direct,0);return dl,direct,int(np.sum(np.triu(mask,1)))
def distance_data(d,idx):
    q=d["endpoint"][idx].astype(np.int64);err=d["query_error"][idx].astype(np.int64)
    a=d["upper"][idx].astype(np.int64);b=d["lower"][idx].astype(np.int64)
    low,one,nlocal=edge_upper(q,err);hi=one.copy()
    for k in range(a.shape[1]):
        hi=np.minimum(hi,a[:,k,None]+a[None,:,k]);low=np.maximum(low,np.maximum(b[:,k,None]-a[None,:,k],b[None,:,k]-a[:,k,None]))
    np.fill_diagonal(hi,0)
    for k in range(len(hi)):hi=np.minimum(hi,hi[:,k,None]+hi[None,k,:])
    assert np.all(low<=hi) and np.all(b<=a)
    return a,b,hi,low,one,nlocal
def cone(i,j,hard,dist,err,mask,C,n):
    # All constraints use exactly one positive slack scalar and three Euclidean components.
    ix=np.flatnonzero(mask);ne=len(ix);p=i[ix];q=j[ix];fixed=hard[ix];r=dist[ix]/Q;e=err[ix]/Q
    rr=[];cc=[];dd=[];b=np.zeros((ne,4));b[:,0]=e;b[fixed,1:]=-C[q[fixed]]/Q
    v=np.arange(ne)
    rr.append(4*v);cc.append(np.full(ne,3*n));dd.append(-r)
    for k in range(3):
        rr.append(4*v+1+k);cc.append(3*p+k);dd.append(-np.ones(ne))
        rr.append(4*v[~fixed]+1+k);cc.append(3*q[~fixed]+k);dd.append(np.ones(np.sum(~fixed)))
    A=coo_matrix((np.concatenate(dd),(np.concatenate(rr),np.concatenate(cc))),shape=(4*ne,3*n+1)).tocsc()
    P=csc_matrix((3*n+1,3*n+1));objective=np.zeros(3*n+1);objective[-1]=1
    st=clarabel.DefaultSettings();st.verbose=False;st.max_iter=145;st.tol_gap_abs=2.e-8;st.tol_gap_rel=2.e-8;st.tol_feas=2.e-8
    return clarabel.DefaultSolver(P,objective,A,b.ravel(),[clarabel.SecondOrderConeT(4)]*ne,st).solve(),ix
def ratios(y,i,j,hard,dist,err,C):
    z=y[i].copy();z[hard]-=C[j[hard]]/Q;z[~hard]-=y[j[~hard]]
    return (np.linalg.norm(z,axis=1)*Q-err)/np.maximum(1,dist)
def certify(y,v,ix,i,j,hard,dist,err,C,n,K):
    Y=np.rint(y*Q).astype(np.int64);z=Y[i].copy();z[hard]-=C[j[hard]];z[~hard]-=Y[j[~hard]]
    delta=root(np.einsum("ij,ij->i",z,z),True)-err
    # All lengths and initial intervals are in true initial metric units.
    U=int(np.max(cdiv(np.maximum(delta,0)*10**8,np.maximum(dist,1))))
    flow=np.zeros((len(i),3),np.int64);flow[ix]=np.rint(v*10**9).astype(np.int64)
    div=np.zeros((n,3),np.int64);np.add.at(div,i,flow);np.add.at(div,j[~hard],-flow[~hard])
    # A real edge to one hard vertex per free point removes the exact residual divergence.
    idx0=np.arange(n)*K+np.argmin(dist[:n*K].reshape(n,K),axis=1);flow[idx0]-=div
    check=np.zeros_like(div);np.add.at(check,i,flow);np.add.at(check,j[~hard],-flow[~hard]);assert not check.any()
    active=np.flatnonzero(np.any(flow,axis=1))
    norm=np.array([math.isqrt(sum(int(z)*int(z) for z in flow[e])) for e in active],np.int64)
    for k,e in enumerate(active):
        if int(norm[k])**2<sum(int(z)**2 for z in flow[e]):norm[k]+=1
    work=sum(sum(int(a)*int(b) for a,b in zip(flow[e],C[j[e]])) for e in active if hard[e])
    # The sign of the boundary work can be reversed with every equilibrium load.
    # Here the necessary outer system uses nonnegative err; the inner dual is reported only for that finite system.
    denom=sum(int(u)*int(dist[e]) for e,u in zip(active,norm))
    if np.min(err)>=0:
        num=abs(work)-sum(int(u)*int(err[e]) for e,u in zip(active,norm))
    else:
        # A negative additive tolerance can be discarded for a weaker rigorous lower bound.
        num=abs(work)-sum(int(u)*max(0,int(err[e])) for e,u in zip(active,norm))
    return U,int((num*10**8)//max(denom,1)),active,flow[active],Y
def main(cfg,out):
    tic=time.perf_counter();d=read("distance.zip",cfg["distances"],"whole-fixed-metric-boundary-distance-brackets.npz")
    balls=read("one.zip",cfg["one"],"all-simultaneous-hard-ball-centers-and-power-duals.npz")
    idx=choose(d,balls,cfg["free_points"]);U,L,UU,LL,direct,nlocal=distance_data(d,idx);n,K=U.shape
    aa,bb=np.triu_indices(n,1)
    i=np.r_[np.repeat(np.arange(n),K),aa];j=np.r_[np.tile(np.arange(K),n),bb]
    hard=np.r_[np.ones(n*K,bool),np.zeros(len(aa),bool)]
    fields=dict(material_index=idx,initial_coordinate=d["endpoint"][idx],source_angles=d["source_angular_index"],initial_error=d["query_error"][idx],hard_upper=U,hard_lower=L,free_upper=UU,free_lower=LL,free_direct_upper=direct)
    reports=[]
    for t in cfg["phase_nodes"]:
        C=balls["hard_world_center"][t].astype(np.int64);E=balls["hard_world_error"][t].astype(np.int64)
        for role in (0,1):
            ds=np.r_[U.ravel(),UU[aa,bb]] if role==0 else np.r_[L.ravel(),LL[aa,bb]]
            er=np.r_[np.tile(E if role==0 else -E,n),np.zeros(len(aa),np.int64)]
            assert ds.min()>0
            y=balls["certified_integer_center"][t,idx,1 if role==0 else 0]/Q
            r=ratios(y,i,j,hard,ds,er,C);mask=np.zeros(len(i),bool);hf=np.arange(n)[:,None]*K
            for o in [np.argsort(-r[:n*K].reshape(n,K),axis=1)[:,:7],np.argsort(U,axis=1)[:,:5]]:mask[(hf+o).ravel()]=True
            for k in range(n):
                g=np.flatnonzero(~hard&((i==k)|(j==k)));mask[g[np.argsort(-r[g])[:5]]]=True
            mask[np.argsort(UU[aa,bb])[:n*3]+n*K]=True
            best=None;bestlower=None;history=[]
            for it in range(cfg["cuts"]):
                sol,ix=cone(i,j,hard,ds,er,mask,C,n);status=str(sol.status)
                if status not in ("Solved","AlmostSolved","InsufficientProgress"):raise ArithmeticError(status)
                v=np.asarray(sol.x);assert np.isfinite(v).all();y=v[:-1].reshape(n,3);zdual=np.asarray(sol.z).reshape(-1,4)[:,1:]
                upper,lower,act,load,Y=certify(y,zdual,ix,i,j,hard,ds,er,C,n,K)
                row=dict(step=it,status=status,active_cones=len(ix),model=float(v[-1]),upper=upper/1e8,dual_lower=lower/1e8);history.append(row)
                if best is None or upper<best[0]:best=(upper,Y.copy())
                if bestlower is None or lower>bestlower[0]:bestlower=(lower,act.copy(),load.copy())
                r=ratios(y,i,j,hard,ds,er,C);bad=(r>v[-1]+5.e-6)&~mask
                if not bad.any() or (role==0 and best[0]<99999999) or (role==0 and lower>100000101) or (role==1 and best[0]<99999999):break
                use=np.flatnonzero(bad)
                if len(use)>cfg["new_cones"]:use=use[np.argsort(-r[use])[:cfg["new_cones"]]]
                mask[use]=True
            label=f"phase{t}_role{role}";fields[label+"_position"]=best[1];fields[label+"_load_edge"]=bestlower[1];fields[label+"_integer_load"]=bestlower[2]
            reports.append(dict(phase=int(balls["phase"][t]),role="necessary_outer" if role==0 else "sufficient_inner",primal_upper=best[0]/1.e8,dual_lower=bestlower[0]/1.e8,cuts=history))
            print("COUPLED_TRUE_POINT_PLACEMENT",json.dumps(reports[-1]),flush=True)
    fields.update(edge_from=i,edge_to=j,hard_target=hard,material_phase=balls["phase"],hard_center=balls["hard_world_center"],hard_error=balls["hard_world_error"],Q=Q)
    np.savez_compressed(out/"simultaneous-rim-and-mutual-free-point-positions-with-balanced-integer-stresses.npz",**fields)
    report=dict(vertices=n,hard_each=K,total_constraints=len(i),new_direct_BLW_pairs=nlocal,phases=reports,
       seconds=time.perf_counter()-tic,meaning="The necessary system uses actual initial path upper bounds and outward hard-position tolerances. The sufficient system uses initial distance lower bounds and inward tolerances. Each finite k upper/lower is independently rounded by integer primal lengths or exactly equilibrated integer edge loads. Testing a finite set of free points is not a continuous cap extension.")
    (out/"summary.json").write_text(json.dumps(report,indent=2))
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
