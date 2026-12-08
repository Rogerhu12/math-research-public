"""Direct whole-disk metric construction in genuine sparse C2 physical coefficients.

The target is one smooth radial metric in the two literal Cartesian disks.
The same true open cylindrical collar remains exact. This is a new joint
construction from the already fitted n64 field, not a rerun of its four fits.
"""
import json
import sys
import time
from pathlib import Path

import clarabel
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog

import disk_phase_one as P
from finite_focal_reserve import FiniteFocalReserve,triplet

emit,save,dot=P.emit,P.save,P.dot
padded,norm_cones,pair_jacobian=P.padded,P.norm_cones,P.pair_jacobian


class RadialMetric:
    def __init__(self, model, full, cfg):
        self.model=model
        self.count=int(cfg["radial_coefficients"])
        self.knots=np.r_[np.zeros(4),np.linspace(0,1,self.count-2)[1:-1],np.ones(4)]
        if len(self.knots)!=self.count+4:raise ArithmeticError("radial cubic knot dimension")
        if cfg.get("_retained_radial_snapshot"):
            with np.load(cfg["_retained_radial_snapshot"]) as parent:
                knots=np.asarray(parent["radial_log_density_knots"])
                coefficients=np.asarray(parent["radial_log_density_coefficients"])
                if not np.array_equal(knots,self.knots) or coefficients.shape!=(self.count,):
                    raise ArithmeticError("The actual retained radial snapshot uses a different finite space")
                self.coefficients=coefficients.copy()
            self.initial_lp_peak=None
            return
        rr=np.r_[0.,model.radii]
        base,design=self.rows(rr.astype(complex))
        eig=np.linalg.eigvalsh(np.einsum("nic,njc->nij",full["W"][:,1:3],full["W"][:,1:3]))
        lg=np.log(eig)
        rings=lg[1:].reshape(len(model.radii),len(model.angles),2)
        low=np.r_[lg[0].min(),rings.min(axis=(1,2))]
        high=np.r_[lg[0].max(),rings.max(axis=(1,2))]
        A=sparse.vstack((sparse.hstack((design,-np.ones((len(rr),1)))),
                          sparse.hstack((-design,-np.ones((len(rr),1))))),format="csc")
        b=np.r_[low-base,-high+base]
        objective=np.zeros(self.count+1);objective[-1]=1.
        fit=linprog(objective,A_ub=A,b_ub=b,
            bounds=[(-12.,12.)]*self.count+[(0.,None)],method="highs")
        if not fit.success:raise ArithmeticError(("initial actual radial density LP",fit.message))
        self.coefficients=np.asarray(fit.x[:-1])
        self.initial_lp_peak=float(fit.x[-1])

    def rows(self,z):
        radius_squared=np.clip(abs(np.asarray(z))**2,0.,1.)
        rr=np.sqrt(radius_squared)
        length=-np.log(np.maximum(rr,1e-200))/self.model.carrier.sigma
        u=np.clip((length-self.model.carrier.extension)/self.model.carrier.transition,0.,1.)
        H=u**3*(10-15*u+6*u*u)
        base=-(1-H)*(2*np.log(self.model.carrier.sigma)+np.log(np.maximum(radius_squared,1e-200)))
        B=BSpline.design_matrix(radius_squared,self.knots,3,extrapolate=False).tocsr()
        return base,B.multiply(H[:,None]).tocsr()

    def evaluate(self,z):
        base,design=self.rows(z)
        return base+design@self.coefficients


def log_gram(W):
    G=np.einsum("nic,njc->nij",W[:,1:3],W[:,1:3])
    eig,V=np.linalg.eigh(G)
    if np.any(eig<=0):raise ArithmeticError("actual disk Gram has lost rank")
    loge=np.log(eig)
    L=(V*loge[:,None,:])@V.swapaxes(1,2)
    delta=eig[:,1]-eig[:,0]
    center=(eig[:,1]+eig[:,0])/2
    off=np.empty(len(W))
    small=abs(delta)<1e-6*center
    x=delta[small]/(2*center[small])
    off[small]=(1+x*x/3+x**4/5)/center[small]
    off[~small]=(loge[~small,1]-loge[~small,0])/delta[~small]
    factor=np.zeros_like(G)
    factor[:,0,0]=1/eig[:,0];factor[:,1,1]=1/eig[:,1]
    factor[:,0,1]=factor[:,1,0]=off
    return G,eig,V,L,factor


def log_jvp(W,V,factor,dW):
    dG=np.einsum("nic,njc->nij",W[:,1:3],dW[:,1:3])
    dG=dG+dG.swapaxes(1,2)
    inner=V.swapaxes(1,2)@dG@V
    return V@(factor*inner)@V.swapaxes(1,2)


def complete_metric(model,full,cfg):
    _,eig,_,_,_=log_gram(full["W"])
    h=model.radial.evaluate(model.z)
    error=np.log(eig)-h[:,None]
    peak=np.max(abs(error),axis=1)
    gram=np.max(abs(np.expm1(error)),axis=1)
    geom=full["report"]["maximum_actual_dimensionless_geometry_violation"]
    joint=max(float(peak.max()),cfg["geometry_weight"]*geom)
    full["metric_error"]=peak
    full["log_radial_density"]=h
    full["joint_merit"]=joint
    full["report"].update(maximum_absolute_radial_log_gram_error=float(peak.max()),
        maximum_relative_radial_gram_error=float(gram.max()),
        maximum_joint_metric_and_geometry_defect=joint,
        physical_parameters=model.physical_size,radial_parameters=model.radial.count,
        fixed_disk_chart=True,true_radial_metric_smooth_at_the_pole=True)
    return full


def metric_hot(model,full,count):
    chosen=np.argsort(full["metric_error"])[-int(count):]
    return P.canonical_points(model.z[chosen])


def augment_metric_state(model,state,cfg):
    W=state["W"];z=state["z"];n=len(z)
    _,eig,V,L,factor=log_gram(W)
    base,design=model.radial.rows(z)
    h=base+design@model.radial.coefficients
    state["metric_residual"]=L-h[:,None,None]*np.eye(2)[None]
    ids,weights=state["ids"],state["weights"]
    rr=[];cc=[];vv=[]
    for axis in range(3):
        for slot in range(16):
            columns=model.ids[ids[:,slot],axis]
            signs=model.signs[ids[:,slot],axis]
            dW=np.zeros_like(W);dW[:,:,axis]=weights[:,:,slot]*signs[:,None]
            dlog=triplet(log_jvp(W,V,factor,dW))
            rows=3*np.arange(n)[:,None]+np.arange(3)[None,:]
            cols=np.broadcast_to(columns[:,None],rows.shape)
            keep=(cols>=0)&(dlog!=0)
            rr.append(rows[keep]);cc.append(cols[keep]);vv.append(dlog[keep])
    q=design.tocoo()
    rr.append(3*q.row);cc.append(model.physical_size+q.col);vv.append(-q.data)
    jac=sparse.csc_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(3*n,model.size))
    probe=.0001*np.sin(np.arange(model.size)+.9271)
    dF=P.actual_increment(model,z,model.coefficient_increment(probe))
    dh=design@probe[model.physical_size:]
    direct=triplet(log_jvp(W,V,factor,dF)-dh[:,None,None]*np.eye(2)[None])
    error=float(np.max(abs(jac@probe-direct.ravel()),initial=0.))
    if error>cfg["sparse_column_audit_tolerance"]:
        raise ArithmeticError(("actual sparse matrix-log/radial chain",error))
    state["metric_jacobian"]=jac
    state["metric_audit"]=error
    if not getattr(model,"metric_fd_checked",False):
        # Independently price matrix logarithms of two actual perturbed tangent
        # frames, rather than reusing their differential in this check.
        finite=[]
        for epsilon in (2e-3,5e-4,1e-4):
            plus=log_gram(W+epsilon*dF)[3]-(h+epsilon*dh)[:,None,None]*np.eye(2)[None]
            minus=log_gram(W-epsilon*dF)[3]-(h-epsilon*dh)[:,None,None]*np.eye(2)[None]
            fd=triplet((plus-minus)/(2*epsilon))
            finite.append(float(np.max(abs(fd-direct))))
        if min(finite)>cfg["metric_finite_difference_tolerance"]:
            raise ArithmeticError(("Actual disk/radial metric finite difference",finite))
        emit("ACTUAL_C2_DISK_NEW_DIRECT_METRIC_DERIVATIVE_AUDIT",
            epsilons=[2e-3,5e-4,1e-4],max_absolute_errors=finite,
            sparse_column_error=error,true_complete_coefficient_direction=True)
        model.metric_fd_checked=True
    return state


def solve_joint(model, state, full, pairs, cfg, reserved):
    began=time.perf_counter()
    n=model.size;ng=len(state["z"]);ne=ng if reserved else 0;nv=n+ne+1
    jac=state["jac"]
    blocks=[];right=[];cones=[]
    focal=jac["focal"]
    rr=6*np.arange(ng)[:,None]+np.array([0,3])[None,:]
    cc=np.broadcast_to(np.arange(ng)[:,None],rr.shape)
    if reserved:
        eta=sparse.csc_matrix((np.ones(rr.size),(rr.ravel(),cc.ravel())),shape=(ng*6,ne))
    else:eta=sparse.csc_matrix((ng*6,0))
    peak=sparse.csc_matrix((-np.ones(rr.size)/cfg['geometry_weight'],(rr.ravel(),np.zeros(rr.size,int))),shape=(ng*6,1))
    blocks.append(sparse.hstack((-focal,eta,peak),format="csc"))
    right.append(triplet(state["focal"].base).ravel())
    cones.extend(clarabel.SecondOrderConeT(3) for _ in range(2*ng))
    # Two genuine matrix-log inequalities for the actual Cartesian disk metric.
    jm=state["metric_jacobian"].tocoo()
    metric_rows=np.r_[(jm.row//3)*6+jm.row%3,(jm.row//3)*6+3+jm.row%3]
    metric_cols=np.r_[jm.col,jm.col]
    metric_values=np.r_[jm.data,-jm.data]
    mj=sparse.csc_matrix((metric_values,(metric_rows,metric_cols)),shape=(6*ng,n))
    erows=(6*np.arange(ng)[:,None]+np.array([0,3])[None,:]).ravel()
    ep=sparse.csc_matrix((-np.ones(len(erows)),(erows,np.zeros(len(erows),int))),shape=(6*ng,1))
    blocks.append(sparse.hstack((mj,sparse.csc_matrix((6*ng,ne)),ep),format="csc"))
    residual=triplet(state["metric_residual"])
    right.append(np.stack((-residual,residual),axis=1).ravel())
    cones.extend(clarabel.SecondOrderConeT(3) for _ in range(2*ng))
    for key,width,limit in (("world",3,cfg["world_step_trust"]),("tangent",4,cfg["tangent_frobenius_trust"])):
        mat,rhs,co=norm_cones(jac[key],width,limit,nv,ne)
        blocks.append(mat);right.append(rhs);cones.extend(co)
    if reserved:
        sigma=cfg["focal_epigraph_scale"];q=jac["quadratic"].tocoo()
        rows=(q.row//12)*14+2+q.row%12
        rr=np.r_[rows,14*np.arange(ng),14*np.arange(ng)+1]
        cc=np.r_[q.col,n+np.arange(ng),n+np.arange(ng)]
        vv=np.r_[-2*np.sqrt(sigma)*q.data,-np.ones(ng),-np.ones(ng)]
        blocks.append(sparse.csc_matrix((vv,(rr,cc)),shape=(14*ng,nv)))
        rhs=np.zeros(14*ng);rhs[::14]=sigma;rhs[1::14]=-sigma
        right.append(rhs);cones.extend(clarabel.SecondOrderConeT(14) for _ in range(ng))
    # The actual centered point diameter is an exact affine norm constraint.
    q=jac["world"].tocoo()
    rr=(q.row//3)*4+1+q.row%3
    blocks.append(sparse.csc_matrix((-2*q.data,(rr,q.col)),shape=(4*ng,nv)))
    rhs=np.empty((ng,4));rhs[:,0]=model.d;rhs[:,1:]=2*state["W"][:,0]
    right.append(rhs.ravel());cones.extend(clarabel.SecondOrderConeT(4) for _ in range(ng))
    Jpair,bpair=pair_jacobian(model,full,pairs)
    rows=[padded(jac["scalars"],ne)]
    rhs=[-state["geometry"].scalars.ravel()/np.tile([model.d,model.d,model.r],ng)]
    if len(pairs):
        rows.append(sparse.hstack((Jpair,sparse.csc_matrix((len(pairs),ne)),-np.ones((len(pairs),1))/cfg['geometry_weight']),format="csc"))
        rhs.append(bpair)
    box=padded(sparse.eye(n,format="csc"),ne)
    rows.extend((box,-box));rhs.extend((np.r_[np.full(model.physical_size,cfg["coefficient_step_trust"]),np.full(model.radial.count,cfg["radial_coefficient_step_trust"])],np.r_[np.full(model.physical_size,cfg["coefficient_step_trust"]),np.full(model.radial.count,cfg["radial_coefficient_step_trust"])]))
    rows.append(sparse.csc_matrix(([-1.],([0],[nv-1])),shape=(1,nv)));rhs.append(np.zeros(1))
    ss=sparse.vstack(rows,format="csc");sr=np.concatenate(rhs)
    blocks.append(ss);right.append(sr);cones.append(clarabel.NonnegativeConeT(len(sr)))
    matrix=sparse.vstack(blocks,format="csc");bound=np.concatenate(right)
    objective=np.zeros(nv);objective[-1]=1.
    P=sparse.diags(np.r_[np.full(n,cfg["step_penalty"]),np.zeros(ne+1)],format="csc")
    settings=clarabel.DefaultSettings();settings.verbose=False
    settings.max_iter=cfg["cone_iterations"]
    settings.tol_gap_abs=settings.tol_gap_rel=settings.tol_feas=cfg["cone_tolerance"]
    result=clarabel.DefaultSolver(P,objective,matrix,bound,cones,settings).solve()
    report=dict(status=str(result.status),reserved=bool(reserved),working_disk_stations=ng,
        coefficient_parameters=n,actual_pair_rows=len(pairs),matrix_rows=int(matrix.shape[0]),
        matrix_nonzeros=int(matrix.nnz),seconds=time.perf_counter()-began,sparse_JVP_errors=state["audit"],metric_JVP_error=state["metric_audit"])
    for key in ("iterations","r_prim","r_dual","obj_val","obj_val_dual","solve_time"):
        value=getattr(result,key,None)
        if value is not None:report["solver_"+key]=float(value)
    if result.x is None or str(result.status) not in ("Solved","AlmostSolved"):
        return None,report
    x=np.asarray(result.x)
    slack=bound-matrix@x
    off=0;viol=0.
    for cone in cones:
        dim=int(cone.dim)
        block=slack[off:off+dim]
        if isinstance(cone,clarabel.SecondOrderConeT):
            v=float(np.linalg.norm(block[1:])-block[0])
        else:v=float(-block.min())
        viol=max(viol,v);off+=dim
    report.update(raw_cone_violation=viol,joint_log_and_geometry_epigraph=float(x[-1]),
        direction_norm=float(np.linalg.norm(x[:n])))
    if viol>cfg["raw_cone_tolerance"]:return None,report
    return x[:n],report



def export(model,full,work,out,accepted):
    P.export(model,full,work,out,accepted)
    np.savez_compressed(out/"latest-actual-C2-disk-and-common-radial-metric.npz",
        coefficients=model.field.coefficients,cells=model.field.cells,period=model.period,
        h=model.carrier.h,extension=model.carrier.extension,transition=model.carrier.transition,
        outward_sign=model.carrier.outward_sign,reflections=model.reflections,
        waist_parameters=model.cfg["waist_parameters"],working_disk_points=work,
        radial_log_density_knots=model.radial.knots,
        radial_log_density_coefficients=model.radial.coefficients,
        radial_coordinate="squared Cartesian disk radius",
        radial_degree=3,
        radial_blend="same genuine C2 cylindrical collar cutoff",
        diameter_bound=model.d,radius=model.r,new_joint_steps=accepted,
        full_north_disk_log_density=full["log_radial_density"])


def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(exist_ok=True)
    cfg=dict(cfg)
    parent_path=next(root.rglob(cfg["parent_member"]))
    with np.load(parent_path) as retained:
        if "radial_log_density_coefficients" in retained.files:
            cfg["_retained_radial_snapshot"]=str(parent_path)
    model=P.DiskModel(root,cfg)
    model.physical_size=model.size
    full=model.complete()
    model.radial=RadialMetric(model,full,cfg)
    model.size+=model.radial.count
    full=complete_metric(model,full,cfg)
    initial=full["report"].copy()
    if initial["nonpositive_actual_disk_faces"]:
        raise ArithmeticError(("actual disk mesh orientation",initial))
    save(out/"actual-new-disk-and-radial-metric-baseline.json",initial)
    emit("ACTUAL_C2_DISK_DIRECT_RADIAL_BASELINE",**initial)
    rr=np.linspace(0,1,cfg["initial_working_radii"])
    aa=np.linspace(0,np.pi/2,cfg["initial_working_angles"])
    work=P.canonical_points((rr[:,None]*np.exp(1j*aa)).ravel())
    work=P.canonical_points(np.r_[work,model.hot_points(full,cfg["new_hot_stations"]),
                                  metric_hot(model,full,cfg["new_metric_hot_stations"])])
    accepted=0;stop="outer native budget";export(model,full,work,out,accepted)
    for outer in range(cfg["outer_iterations"]):
        if time.perf_counter()-began>cfg["seconds_budget"]:
            stop="elapsed native budget; actual joint field retained";break
        if full["joint_merit"]<=cfg["joint_construction_goal"]:
            stop="finite construction goal reached; continuous checks and fixed-parameter refinement remain";break
        pairs=model.bad_pairs(full)
        state=augment_metric_state(model,P.local_sparse(model,work,cfg),cfg)
        pilot,report=solve_joint(model,state,full,pairs,cfg,False)
        save(out/("direct-radial-pilot-%02d.json"%outer),report)
        emit("ACTUAL_C2_DISK_DIRECT_RADIAL_MAJORIZE_ONLY_PILOT",outer=outer,**report)
        if pilot is not None:
            dF=P.actual_increment(model,work,model.coefficient_increment(pilot))
            weights=state["focal"].choose_majorizers_from_direction(dF,0.)
            state=augment_metric_state(model,P.local_sparse(model,work,cfg,
                state["focal"].gamma,state["focal"].gamma_radius),cfg)
            save(out/("direct-radial-majorizers-%02d.json"%outer),weights)
        direction,report=solve_joint(model,state,full,pairs,cfg,True)
        save(out/("direct-radial-reserved-cone-%02d.json"%outer),report)
        emit("ACTUAL_C2_DISK_DIRECT_RADIAL_RESERVED_CONE",outer=outer,**report)
        if direction is None:
            stop="no verified actual joint cone direction; report retained";break
        original=model.field.coefficients.copy()
        old_density=model.radial.coefficients.copy()
        delta=model.coefficient_increment(direction)
        dc=direction[model.physical_size:]
        dW=P.actual_increment(model,model.z,delta)
        focal=FiniteFocalReserve(full["W"],model.r,model.r,
            tangent_norm_bound=cfg["tangent_frobenius_trust"],
            gamma=cfg["initial_focal_gamma"],gamma_radius=cfg["initial_focal_gamma_radius"])
        focal.choose_majorizers_from_direction(dW,0.)
        old_merit=full["joint_merit"];success=False
        for back in range(cfg["line_search_steps"]):
            factor=.5**back
            model.field.coefficients=original+factor*delta
            model.radial.coefficients=old_density+factor*dc
            trial=complete_metric(model,model.complete(),cfg)
            actual_delta=trial["W"]-full["W"]
            affine_error=float(np.max(abs(actual_delta-factor*dW)/np.maximum(1.,abs(full["W"]))))
            audit=focal.actual_step_report(factor*dW,0.)
            good=(affine_error<=cfg["actual_affine_gate"] and audit["trust_or_radius_failures"]==0
                and audit["minimum_proved_matrix_difference"]>=-cfg["focal_formula_tolerance"]
                and audit["inner_pass_but_actual_fail"]==0
                and trial["report"]["nonpositive_actual_disk_faces"]==0
                and trial["joint_merit"]<old_merit-cfg["minimum_joint_decrease"]*factor)
            record=dict(outer=outer,factor=factor,accepted=bool(good),full=trial["report"],
                actual_affine_increment_relative_error=affine_error,whole_true_focal_identity=audit)
            save(out/("actual-direct-radial-trial-%02d-%02d.json"%(outer,back)),record)
            emit("ACTUAL_C2_DISK_DIRECT_RADIAL_WHOLE_TRIAL",**record)
            if good:
                full=trial;accepted+=1;success=True;break
            model.field.coefficients=original
            model.radial.coefficients=old_density
        if not success:
            model.field.coefficients=original;model.radial.coefficients=old_density
        work=P.canonical_points(np.r_[work,model.hot_points(full,cfg["new_hot_stations"]),
                                      metric_hot(model,full,cfg["new_metric_hot_stations"])])
        if not success:
            work=P.canonical_points(np.r_[work,model.hot_points(trial,cfg["new_hot_stations"]),
                                          metric_hot(model,trial,cfg["new_metric_hot_stations"])])
        export(model,full,work,out,accepted)
        save(out/"latest-actual-direct-radial-summary.json",dict(initial=initial,final=full["report"],
            new_joint_steps=accepted,seconds=time.perf_counter()-began,
            working_stations=len(work),completion_claimed=False))
        if not success and len(work)==len(state["z"]):
            stop="no actual joint decrease and no new material station";break
    export(model,full,work,out,accepted)
    result=dict(initial=initial,final=full["report"],new_joint_steps=accepted,
        seconds=time.perf_counter()-began,working_stations=len(work),stop=stop,
        all_actual_fields_are_complete_C2_disks_with_exact_flat_collars=True,
        original_four_fits_repeated=False,older_physical_steps_repeated=False,
        geometric_phase_one_uses_actual_infeasible_baseline=True,
        common_metric_not_yet_frozen=True,continuous_global_reach_certified=False,
        completion_claimed=False)
    save(out/"summary.json",result);emit("ACTUAL_C2_DISK_DIRECT_RADIAL_RESULT",**result)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
