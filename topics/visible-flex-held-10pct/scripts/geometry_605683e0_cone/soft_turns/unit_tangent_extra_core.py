"""Measure and use extra true material-core directions independently of angle-field truncation."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp
from scipy.integrate._bvp import prepare_sys
from scipy.sparse.linalg import splu

import broad_protected as broad
from broad_transport import read,direct_parameters
from material_metric_flow import problem
from unit_tangent_flow import system
from unit_tangent_global import physical,audit
from unit_tangent_rings import phase
from exact_protected_inlet import parameter_jets
from solve import digest,write


def main(a):
    a.out.mkdir(parents=True,exist_ok=False)
    row,x,_,p0,sc,s0,_=read(a.seed);m=a.modes;L=a.core_modes;n=2*m;ex=L-m;N=max(216,12*m,8*L+8)
    if ex<=0:raise ValueError("Add real material parameter directions")
    if a.hybrid:
        if "complement_core_anchor" in row:raise ValueError("The retained true low support block must match the raw physical seed")
        row["hybrid_material_core_low"]=m
    obj,_=problem(a.source,row,L,N);p=direct_parameters(obj,row,p0,sc)
    with np.load(a.rings/"unit-tangent-fields.npz",allow_pickle=False) as f:
        if f["source"].item()!=row["raw_sha256"]:raise ValueError("Wrong source rings")
        ss=f["s"];idx=np.searchsorted(ss,s0)
        if abs(ss[idx]-s0).max()>3e-12:raise ValueError("Native radial material grid changed")
        y=f["states"+str(m)][idx,:n].T.copy()
    native_anchor=np.c_[np.zeros((ex,m)),np.eye(ex)]
    ops,cap,disk,fun,jac,bc,bj=system(obj,N,m,(native_anchor,p.copy()))
    def assemble(B,BJ):
        col,JJ=prepare_sys(n,len(x),L,fun,B,jac,BJ,x,np.diff(x))
        def data(y,p,need=False):
            cr,ym,fn,fm=col(y,p);b=B(y[:,0],y[:,-1],p)
            return np.r_[cr.ravel(order="F"),b],(JJ(y,p,ym,fn,fm,b) if need else None)
        return data
    data=assemble(bc,bj);F,J=data(y,p,True)
    F0=F[:-ex];JP=J[:-ex,:-ex].tocsc();C=J[:-ex,-ex:].toarray()
    lu=splu(JP);base=lu.solve(-F0);null=lu.solve(-C)
    if abs(JP@base+F0).max()>2e-8 or abs(JP@null+C).max()>2e-7:
        raise ArithmeticError("Native physical kernel or low-boundary inverse failed")
    sp=1/(1+abs(p));Vp=null[-m:];Nu=2048;u=2*np.pi*np.arange(Nu)/Nu
    def actual_core(P):
        obj.initial(P);data=obj._core.evaluate(u);T=data["Ft"].real;U=data["Ftt"].real
        return phase(T,u),T[:,0]*U[:,1]-T[:,1]*U[:,0]
    phase0,kap0=actual_core(p);dat=obj._core.evaluate(u);T,U=dat["Ft"].real,dat["Ftt"].real
    _,dT,dU=parameter_jets(obj._core,u);norm=np.r_[obj.support_amplitude,obj.pscale]
    Dt=np.asarray((T[:,0]*dT[:,:,1]-T[:,1]*dT[:,:,0]).real.T*norm,float)
    Dk=np.asarray((dT[:,:,0]*U[:,1]+T[:,0]*dU[:,:,1]-dT[:,:,1]*U[:,0]-T[:,1]*dU[:,:,0]).real.T*norm,float)
    # The selection metric is the full material H1 norm of the true tangent phase.
    K=np.vstack((Dt/np.sqrt(Nu),Dk/np.sqrt(Nu),1e-7*np.diag(sp)))
    Zp=np.vstack((Vp,np.eye(ex)));low=np.r_[base[-m:],np.zeros(ex)]
    design_trials=[]
    if a.hybrid:
        # Keep the chart of the underlying true convex normal-support curve admissible.
        # Its high added material-phase parameters never enter the raw support radius.
        modes=np.arange(1,m+1);coef=np.r_[obj.support_amplitude,p[1:m]*obj.pscale[:m-1]]
        coef[0]-=np.sum(coef[2::2]);dc=np.zeros((m,L));dc[0,0]=obj.support_amplitude
        for j in range(1,m):
            dc[j,j]=obj.pscale[j-1]
            if j%2==0:dc[0,j]=-obj.pscale[j-1]
        cos=np.cos(2*u[:,None]*modes)*(1-4*modes**2);rho=1+cos@coef
        if min(rho)<=0:raise ValueError("Recovered old raw support radius is nonpositive")
        raw=np.vstack((cos@dc/rho[:,None]/np.sqrt(Nu),np.eye(1,L)))
        K0=K.copy();best=None;orig=np.linalg.norm(F0)
        for price in (0.,.02,.08,.25,1.):
            metric=K0 if price==0 else np.vstack((K0,price*raw))
            hh=np.linalg.lstsq(metric@Zp,-metric@low,rcond=5e-14)[0]
            direction=np.r_[base+null@hh,hh];dy=direction[:-L].reshape(y.shape,order="F");dp=direction[-L:]
            local=dict(radius_weight=price,predicted_raw_relative=float(abs(raw@dp).max()),trials=[])
            for alpha in (1.,.3,.1,.03,.01,.003,.001):
                try:
                    ff=data(y+alpha*dy,p+alpha*dp)[0][:-ex];merit=float(np.linalg.norm(ff))
                    ph,kap=actual_core(p+alpha*dp)
                    local["trials"].append([alpha,merit,float(kap.min()),float(kap.max())])
                    if best is None or merit<best[0]:best=(merit,metric,price)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:local["trials"].append([alpha,str(e)[:135]])
            design_trials.append(local)
        if best is None:raise FloatingPointError("No admissible domain point from the actual hybrid nullspace")
        _,K,chosen=best
        print(json.dumps({"observed_raw_radius_chart":dict(chosen_weight=chosen,initial=orig,trials=design_trials)}),flush=True)
    S=K@Zp
    U,singular,vt=np.linalg.svd(S,full_matrices=False)
    if singular[-1]<1e-14*singular[0]:raise ArithmeticError("Unresolved physical kernel singular values "+repr(singular))
    h=vt.T@(-(U.T@(K@low))/singular)
    d=np.r_[base+null@h,h]
    # Use the left singular vectors directly. S.T@K would square the conditioning
    # before selecting the very same physical H1 chart.
    A=U.T@K
    Q,_=np.linalg.qr(A.T);anchor=Q.T
    first_gauge=float(abs(anchor@d[-L:]).max());first_res=float(abs(J[:-ex]@d+F0).max())
    def bc2(ya,yb,P):return np.r_[bc(ya,yb,P)[:-ex],anchor@(P-p)]
    def bj2(ya,yb,P):
        ba,bb,cp=bj(ya,yb,P);cp[-ex:]=anchor
        return ba,bb,cp
    next_data=assemble(bc2,bj2);F2,J2=next_data(y,p,True)
    dz=splu(J2).solve(-F2)
    dj=float(abs(dz-d).max()/max(1.,abs(d).max()))
    original_check=float(abs(J2@dz+F2).max());final_gauge=float(abs(anchor@dz[-L:]).max())
    details=dict(kernel_singular_values=singular.tolist(),original_linear_residual=original_check,final_gauge=final_gauge,
                 reduced_gauge=first_gauge,reduced_native_residual=first_res,full_to_reduced=dj)
    print(json.dumps({"actual_orthogonal_chart":details}),flush=True)
    write(a.out/"orthogonal-chart.json",details)
    if dj>3e-5 or original_check>2e-8 or final_gauge>2e-7:raise ArithmeticError("Transverse chart or native solve disagrees "+repr(details))
    d=dz
    rng=np.random.default_rng(60568318);dp=rng.normal(size=L);dy=np.zeros_like(y)
    dp[:m]=0.;dd=np.r_[dy.ravel(order="F"),dp];Jd=J2@dd;fd=[]
    for h0 in (3e-7,1e-7):
        T=(next_data(y,p+h0*dp)[0]-next_data(y,p-h0*dp)[0])/(2*h0)
        fd.append(float(abs(T-Jd).max()/max(1.,abs(Jd).max())))
    if min(fd)>3e-5:raise ArithmeticError("True added material derivatives failed: "+str(fd))
    old=np.r_[base,np.zeros(ex)];reports={}
    for name,delta in (("native",old),("extra_core",d)):
        v=np.copy(y);w=np.copy(p)
        dy=delta[:-L].reshape(v.shape,order="F");dp=delta[-L:];tries=[]
        for scale in (1.,.3,.1,.03,.01,.003,.001):
            try:
                ff=next_data(v+scale*dy,w+scale*dp)[0][:-ex]
                ph,ka=actual_core(w+scale*dp)
                tries.append(dict(fraction=scale,native=float(abs(ff).max()),l2=float(np.linalg.norm(ff)),
                         actual_phase_change=float(abs(ph-phase0).max()),actual_curvature_change=float(abs(ka-kap0).max()),
                         actual_curvature_range=[float(ka.min()),float(ka.max())]))
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:tries.append(dict(fraction=scale,domain=str(e)[:180]))
        reports[name]=dict(max_state=float(abs(dy).max()),max_core=float(abs(dp).max()),
                           scaled_core_norm=float(np.linalg.norm(sp*dp)),physical_phase_sup=float(abs(Dt@dp).max()),
                           physical_curvature_sup=float(abs(Dk@dp).max()),physical_phase_H1=float(np.linalg.norm(np.r_[Dt@dp,Dk@dp])/np.sqrt(Nu)),
                           actual_coefficient_sup=float(abs(norm*dp).max()),physical_trials=tries)
    info=dict(source=row["raw_sha256"],lambda_core=row["protection_homotopy"],angular_modes=m,physical_core_modes=L,
        native_dimension=len(F0),native_F=float(abs(F0).max()),native_l2=float(np.linalg.norm(F0)),
        physical_angular_nodes=Nu,selection="actual H1 tangent phase, including curvature; 1e-7 parameter tie breaker",
        added_chart=("compact physical phase controls retaining the complete native low block" if a.hybrid else "native support"),
        added_material_columns=ex,added_column_rank=int(np.linalg.matrix_rank(S)),column_fd=fd,
        native_parameter_response_singular_values=np.linalg.svd(sp[:m,None]*Vp,compute_uv=False).tolist(),
        independent_bordered_direction_relative_error=dj,full_direction=reports,raw_chart_trials=design_trials)
    write(a.out/"actual-extra-core.json",info)
    np.savez_compressed(a.out/"actual-extra-core.npz",hybrid=bool(a.hybrid),source=row["raw_sha256"],x=x,y=y,p=p,pscale=obj.pscale,
                        anchor=anchor,native=old,minimum=d,lambda_core=row["protection_homotopy"])
    print(json.dumps({"true_material_freedom":info}),flush=True)
    if reports["extra_core"]["physical_phase_H1"]>0.9*reports["native"]["physical_phase_H1"]:
        raise RuntimeError("The added physical central shapes did not improve the unsolved inverse problem enough to continue")
    starty,startp=y.copy(),p.copy()
    if a.prepolish:
        grid_h=np.diff(x);bc_size=n+L
        def score(ff):
            inner=ff[:-bc_size].reshape((n,-1),order="F")/grid_h
            return float(np.sqrt(np.mean(inner**2)+np.sum(ff[-bc_size:]**2)))
        trace=[]
        for i in range(22):
            base0,J0=next_data(starty,startp,True);before=score(base0);step0=splu(J0).solve(-base0)
            dy=step0[:-L].reshape(starty.shape,order="F");dp=step0[-L:]
            if not np.isfinite(step0).all():raise ArithmeticError("The real physical preconditioner produced a nonfinite trial")
            choices=[];best=None
            for power in range(14):
                alpha=.5**power;yy=starty+alpha*dy;pp=startp+alpha*dp
                try:
                    trial=next_data(yy,pp)[0];value=score(trial);ph,ka=actual_core(pp)
                    choices.append(dict(fraction=alpha,score=value,physical_phase_change=float(abs(ph-phase0).max()),
                              curvature_range=[float(ka.min()),float(ka.max())]))
                    if value<before*(1.-.001*alpha) and (best is None or value<best[0]):
                        best=(value,yy,pp,alpha)
                    if value<.55*before:break
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                    choices.append(dict(fraction=alpha,domain=str(err)[:180]))
            if best is None:
                trace.append(dict(iteration=i,before=before,trials=choices,accepted=False));break
            value,starty,startp,alpha=best
            trace.append(dict(iteration=i,before=before,trials=choices,accepted=True,after=value,alpha=alpha))
            dest=a.out/f"initializer-{i+1:03d}";dest.mkdir()
            np.savez_compressed(dest/"state.npz",x=x,y=starty,p=startp,pscale=obj.pscale,anchor=anchor,anchor_origin=p,
                                source=info["source"],angular_modes=m,material_modes=L)
            detail=dict(source=info["source"],actual_full_F=abs(next_data(starty,startp)[0]).max(),
                        true_merit=float(value),previous_merit=before,accepted_fraction=alpha,raw=digest(dest/"state.npz"))
            write(dest/"merit.json",detail);(dest/"initializer-ready").write_text(detail["raw"]+"\n")
            print(json.dumps({"true_extra_core_newton_initializer":detail}),flush=True)
            if value<2e-7:break
        write(a.out/"prepolish.json",trace)
    from f6curve_domain_newton import install
    install();sol=solve_bvp(fun,bc2,x,starty,startp,fun_jac=jac,bc_jac=bj2,tol=a.tol,bc_tol=.01*a.tol,max_nodes=2300,verbose=2)
    rr=float(sol.rms_residuals.max());b=float(abs(bc2(sol.y[:,0],sol.y[:,-1],sol.p)).max())
    path=a.out/"state.npz";np.savez_compressed(path,x=sol.x,y=sol.y,p=sol.p,pscale=obj.pscale,core_anchor=anchor,anchor_origin=p)
    if not sol.success or rr>a.tol or b>.01*a.tol:
        write(a.out/"failed.json",dict(rms=rr,bc=b,nodes=len(sol.x),raw=digest(path),message=sol.message))
        raise RuntimeError("Independent physical extra-core BVP missed its original residual gates "+repr((rr,b)))
    pp=sol.p;s=obj.chart(sol.x,pp[0])[0];field,mean,diagnostic=physical(ops,s,sol.y,pp)
    nh=max(32,2*m);H,S,_,_=ops.boundary(sol.y[:,-1],pp,nh);response=disk(H,True)
    phys=a.out/"physical.npz";hp=a.out/"mean-height.npz";cc=a.out/"cap-field.npz"
    np.savez_compressed(phys,s=s,coeff=field.c,H=H,p=pp,pscale=obj.pscale)
    np.savez_compressed(hp,s=s,coeff=mean.c,physical=digest(phys),raw=digest(path))
    np.savez_compressed(cc,b=cap.b,H=cap.H,metric=broad.DISK.sha256,scale=1.,cut=digest(phys))
    err=float(abs(S[:m]-response["slope"][:m]).max())
    if err>max(5e-12,2*np.sqrt(1+broad.DISK.slope**2)*.01*a.tol*max(obj.bcweights)):raise ValueError("Actual rim physical first jet missed its original threshold")
    response.update(cap_field_sha256=digest(cc),all_represented_first_gap=err,cap_angular_modes=nh,
                    cap_radial_degree=max(16,m),all_shoulder_H=H.tolist(),all_shoulder_slope=S.tolist(),projected_shoulder_modes=m)
    write(a.out/"response.json",response);true=audit(obj,field,mean,pp,max(768,32*m),modes=m)
    obj.initial(pp);stat=obj.physical_core_statistics()
    if abs(stat["axis_support_gap"]-row["frozen_core_gap"])>2e-11:raise ValueError("Frozen support changed")
    for k in ("audit","H","quintic_sha256","raw_sha256","cap_response_sha256","scope","rms","normalized_bc","message","parent"):
        row.pop(k,None)
    row.update(stat);row.update(field_convention="unit-tangent-physical-u-v1",angular=N,coefficient_angle="physical uniform material u",
        modes=m,material_core_modes=L,nodes=len(s),warp_e=0.,warp_reference=0.,H=H.tolist(),actual_primary=float(obj.support_amplitude),
        raw_sha256=digest(path),quintic_sha256=digest(phys),mean_height_sha256=digest(hp),cap_response_sha256=digest(a.out/"response.json"),
        cap_metric_sha256=broad.DISK.sha256,cap_angular_modes=nh,cap_radial_degree=max(16,m),rms=rr,normalized_bc=b,tolerance=a.tol,
        solver_success=True,first_jet_gap=err,source_seed=info["source"],mean_end_height=float(mean(s[-1])[0]),
        parameter_normalization="physical-curvature",reconstruction=diagnostic,audit=true,extra_core_sha256=digest(__file__),
        scope="The regular disk and shoulder use the same physical metric with extra genuine core shape controls. Whole-family and global geometric gates remain separate.")
    write(a.out/"summary.json",row);(a.out/"accepted-ready").write_text(row["raw_sha256"]+"\n")
    print(json.dumps({"actual_extra_core_return":dict(raw=row["raw_sha256"],rms=rr,bc=b,metric=true)}),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","seed","rings","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--modes",type=int,default=18);p.add_argument("--core-modes",type=int,default=30)
    p.add_argument("--hybrid",action="store_true");p.add_argument("--prepolish",action="store_true");
    p.add_argument("--tol",type=float,default=4e-6);main(p.parse_args())
