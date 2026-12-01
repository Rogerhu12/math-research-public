"""Differentiate every original shoulder collocation and endpoint equation with respect to rim H."""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import _bvp
from scipy.linalg import lu_solve, solve_triangular

from paged_collocation import BlockRows, DiskQR
from shoulder_dirichlet import attach, read_tail, R, W, digest, write, solve, regular_joint
from physical_port import audit, install, install_recorded


def local_jets(obj,f,y,p):
    s=np.array([f.end])
    yp=f.fun(s,y[:,None],p)
    fr,_,dv=f.velocity_s(s,y[:,None],yp)
    ypp=f.project(dv-fr["geo"]["s2"],f.B)/obj.q
    _,B1,B2=f.basis(max(1024,32*obj.M))
    full,_,dd=f.velocity_s(s,y[:,None],yp,B1,B2)
    c=math.hypot(1.,W)
    return np.r_[c*obj.q*yp[obj.iz:,0],-c*c*obj.q*ypp[obj.iz:,0],
                 c*full["V"][0,:,2].mean()-W,-c*c*dd[0,:,2].mean(),-obj.q*y[obj.iz:]]


def endpoint_columns(A, qr, weights):
    """All interval RHS are zero. Apply the full original QR to the boundary columns together."""
    n, nodes, k = A.n, A.m, A.k
    rhs_end = np.zeros((2*n+k,k))
    rhs_end[-k:] = np.diag(1/weights)
    edges = lu_solve(qr.final_factor,rhs_end/qr.row_scale[:,None],check_finite=False)/qr.col_scale[:,None]
    states = np.empty((nodes,n,k))
    states[0], states[-1], controls = edges[:n], edges[n:2*n], edges[2*n:]
    for level in reversed(qr.levels):
        for item in level:
            if item is None:
                continue
            left,mid,right,path = item
            with np.load(path,allow_pickle=False) as pair:
                outer = np.vstack((states[left],states[right],controls))
                states[mid,pair["pivot"]] = solve_triangular(pair["hh"][:n],-pair["top"]@outer,
                                                            lower=False,check_finite=False)
    columns = np.vstack((states.reshape((nodes*n,k)),controls))
    defects = np.zeros(k)
    for first in range(0,nodes*n+k,512):
        last = min(first+512,nodes*n+k)
        residual = A[first:last] @ columns
        lo = max(first,nodes*n)
        if last>lo:
            residual[lo-first:] -= rhs_end[2*n+lo-nodes*n:2*n+last-nodes*n]
        defects = np.maximum(defects,np.max(abs(residual),axis=0))
    backward = defects/(1/weights+qr.matrix_inf*np.max(abs(columns),axis=0))
    return states[-1],controls,defects,backward


def profile_rhs(source,meta,x,y,control,height,step):
    _,cls=solve.setup(source)
    port,_=regular_joint.provider()
    def residual(beta):
        obj=solve.model(cls,port,meta["requested_q"],len(height),True,beta,meta["turn_caps"])
        attach(obj,height)
        def fun(s,u,p):
            return np.column_stack([obj.fun(s[j:j+12],u[:,j:j+12],p) for j in range(0,len(s),12)])
        residual,_,_,_=_bvp.collocation_fun(fun,y,control,x,np.diff(x))
        bc=obj.bc(y[:,0],y[:,-1],control)
        jet=local_jets(obj,obj.flow(control[0]),y[:,-1],control)
        return residual.T,bc,jet
    plus=residual(meta["peak"]+step)
    minus=residual(meta["peak"]-step)
    return [(a-b)/(2*step) for a,b in zip(plus,minus)]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","packet","tail","out","workspace"):
        p.add_argument("--"+k,required=True,type=Path)
    p.add_argument("--allow-linear-end",action="store_true")
    p.add_argument("--stream-boundary",action="store_true")
    p.add_argument("--persistent-factors",action="store_true")
    p.add_argument("--profile-step",type=float)
    p.add_argument("--desired-gap",type=float)
    a=p.parse_args(); a.out.mkdir(parents=True,exist_ok=False); a.workspace.mkdir(parents=True,exist_ok=True)
    tail=read_tail(a.tail,allow_linear=a.allow_linear_end); H=tail["physical_H"]; m=len(H)
    meta=json.loads((a.packet/"summary.json").read_text())
    if m>24:
        path=a.packet.parent/"regular-port-48.json"
        if not path.is_file():
            install(path)
        install_recorded(path,meta["port_file_sha256"])
    if not (meta["solver_success"] and meta["fixed"] and meta["terminal_kind"]=="prescribed-physical-Dirichlet-height"
            and np.array_equal(H,meta["imposed_height"]) and tail["metric"].item()==meta["annular_metric"]):
        raise ValueError("The accepted shoulder is not for this exact nonlinear tail boundary height")
    if meta["verified_deep_reference"] and meta["specification_sha256"]!=digest(a.tail):
        raise ValueError("The shoulder names a different nonlinear DN receipt")
    _,obj,f,physical=audit.read_field(a.source.resolve(),a.packet)
    attach(obj,H)
    with np.load(a.packet/"state.npz") as z:
        x,y,control=z["x"],z["y"],z["p"]
    assert f is obj.flow(control[0]) and f is obj.flow(control[0]+1e-6)
    h=np.diff(x)
    def fun(s,u,p):
        return np.column_stack([obj.fun(s[j:j+16],u[:,j:j+16],p) for j in range(0,len(s),16)])
    residual,mid,_,_=_bvp.collocation_fun(fun,y,control,x,h)
    bc0=obj.bc(y[:,0],y[:,-1],control)
    extra={}; diagnostics={}; rows=obj.n*len(x)+m
    if a.profile_step and not a.stream_boundary:
        p.error("--profile-step requires --stream-boundary")
    if a.stream_boundary:
        from boundary_qr import blocks, solve_columns
        boundary=obj.bc_jac(y[:,0],y[:,-1],control)
        nb=int(a.profile_step is not None)
        rhs=np.zeros((obj.n+m,m+nb)); rhs[-m:,:m]=np.diag(1/obj.bcweights)
        distributed=np.empty((len(x)-1,obj.n,nb))
        if nb:
            if a.profile_step<=0 or a.desired_gap is None:
                p.error("The positive profile increment also needs --desired-gap")
            tag=meta["raw_sha256"]+":"+str(a.profile_step)
            cache=a.workspace/"profile-rhs.npz"
            if a.persistent_factors and cache.exists():
                with np.load(cache) as d:
                    if d["source"].item()!=tag:raise ValueError("Different physical shoulder or finite profile increment")
                    partial=[d[f"a{i}"] for i in range(3)];coarse=[d[f"b{i}"] for i in range(3)]
            else:
                coarse=profile_rhs(a.source,meta,x,y,control,H,2*a.profile_step)
                partial=profile_rhs(a.source,meta,x,y,control,H,a.profile_step)
                if a.persistent_factors:
                    np.savez_compressed(cache,source=tag,**{f"a{i}":v for i,v in enumerate(partial)},
                                        **{f"b{i}":v for i,v in enumerate(coarse)})
            print("PROFILE-COLUMNS",tag,flush=True)
            diagnostics["profile_increment"]=a.profile_step
            diagnostics["profile_derivative_step_doubling_max"]=[float(np.max(abs(v-w))) for v,w in zip(partial,coarse)]
            distributed[:,:,0]=-partial[0];rhs[:,-1]=-partial[1]
        endpoint,parameters,defects,backward,signature=solve_columns(
            lambda:blocks(obj,x,y,control,mid,boundary),boundary,rhs,distributed,a.workspace,persistent=a.persistent_factors)
        diagnostics["original_interval_rows_sha256"]=signature
        if nb:
            end_beta,param_beta=endpoint[:,-1].copy(),parameters[:,-1].copy()
            endpoint,parameters=endpoint[:,:m],parameters[:,:m]
    else:
        A=BlockRows(obj.n,len(x),m,a.workspace)
        A.build(x,h,y,control,mid,obj.fun_jac,obj.bc_jac)
        qr=DiskQR(A,A.root/"balanced")
        endpoint,parameters,defects,backward=endpoint_columns(A,qr,obj.bcweights)
    identity=float(np.max(abs(-obj.q*endpoint[obj.iz:]-np.eye(m))))
    if max(backward)>2e-12 or identity>2e-6:
        raise ArithmeticError("Original constrained tangent solve failed its residual or exact Dirichlet identity check")
    yb=y[:,-1]; base=local_jets(obj,f,yb,control)
    J=np.empty((3*m+2,m))
    for j,direction in enumerate(endpoint.T):
        step=1e-22/max(1.,float(np.max(abs(direction))))
        J[:,j]=np.imag(local_jets(obj,f,yb.astype(complex)+1j*step*direction,control))/step
    df,_=f.fun_jac(np.array([f.end]),yb[:,None],control)
    direct=math.hypot(1.,W)*obj.q*df[obj.iz:,:,0]@endpoint
    local_defect=float(np.max(abs(direct-J[:m])))
    kin=float(np.max(abs(J[-m:]-np.eye(m))))
    if not np.isfinite(J).all() or kin>2e-6 or local_defect>1e-7*max(1.,float(abs(direct).max())):
        raise ArithmeticError("Local outer height or slope derivative read-back failed")
    requested_values=np.r_[np.asarray(meta["physical_slope"])[1:],np.asarray(meta["physical_second"])[1:],
                           meta["physical_slope"][0],meta["physical_second"][0],meta["H"]]
    if max(abs(base-requested_values))>2e-8:
        raise ArithmeticError("Local functional differs from the accepted physical quintic")
    difference=base-tail["value"]
    schur=J[:m]-tail["J"][:m]
    svals=np.linalg.svd(schur,compute_uv=False)
    delta=np.linalg.solve(schur,-difference[:m])
    Ggradient=np.zeros(m);Ggradient[0]=2*meta["actual_primary"];Ggradient[2::2]=2*obj.pscale[1::2]
    dG=Ggradient@parameters
    if a.profile_step:
        epsilon=1e-22/max(1.,max(abs(end_beta)))
        jet_beta=partial[2]+np.imag(local_jets(obj,f,yb.astype(complex)+1j*epsilon*end_beta,control))/epsilon
        dGbeta=float(Ggradient@param_beta)
        augmented=np.block([[schur,jet_beta[:m,None]],[dG[None,:],np.array([[dGbeta]])]])
        moved=np.linalg.solve(augmented,np.r_[-difference[:m],a.desired_gap-meta["axis_support_gap"]])
        extra.update(profile_endpoint=end_beta,profile_controls=param_beta,profile_jets=jet_beta,
                     profile_G=dGbeta,augmented=augmented,augmented_proposal=moved)
        diagnostics.update(profile_jets_dH_identity=float(max(abs(jet_beta[-m:]))),
                           fixed_height_support_gap_dbeta=dGbeta,desired_gap=a.desired_gap,
                           proposed_beta_shift=float(moved[-1]),augmented_height_first=float(moved[0]))
    dest=a.out/"shoulder-dn.npz"
    np.savez_compressed(dest,H=H,value=base,J=J,tail_sha=digest(a.tail),shoulder=meta["raw_sha256"],
                        shoulder_boundary=meta["specification_sha256"],annular_metric=meta["annular_metric"],
                        physical=meta["quintic_sha256"],endpoint=endpoint,parameters=parameters,schur=schur,
                        proposed_delta=delta,support_gap_height_jacobian=dG,**extra)
    report=dict(packet=digest(dest),tail=digest(a.tail),state=meta["raw_sha256"],physical=meta["quintic_sha256"],
                verified_nonlinear_deep=tail["verified_deep"],
                shoulder_boundary=meta["specification_sha256"],annular_metric=meta["annular_metric"],
                rows=rows,columns=m,nonlinear_collocation=float(abs(residual).max()),bc=float(abs(bc0).max()),
                tangent_absolute_max=max(defects),tangent_backward=max(backward),physical_H_jacobian_identity=kin,
                endpoint_jacobian_vs_complex=local_defect,physical_jet_readback=float(max(abs(base-requested_values))),
                shoulder_D22=float(J[0,0]),tail_D22=float(tail["J"][0,0]),outer_slope_gap=float(max(abs(difference[:m]))),
                schur_singular_range=[float(svals[-1]),float(svals[0])],predicted_delta_first=float(delta[0]),
                predicted_delta_max=float(abs(delta).max()),
                scope=("Original finite shoulder and the specified tail tangent at the shared height. "
                       "The Newton displacement is a proposal; the deep endpoint type is recorded separately."),**diagnostics)
    write(a.out/"shoulder-dn.json",report);print(json.dumps(report),flush=True)


if __name__=="__main__":
    main()
