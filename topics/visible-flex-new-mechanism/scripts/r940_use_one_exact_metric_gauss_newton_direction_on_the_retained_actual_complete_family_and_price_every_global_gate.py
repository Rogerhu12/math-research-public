"""Audit and use the new exact current-mean Jacobian on the retained real family.

Restores the actual final field of run 47754850563. No original geometry solve,
430-step optimization, or donor transport is repeated. One new matrix-free
Gauss-Newton direction is priced with the actual complete geometry.
"""
from pathlib import Path
import json
import sys
import time
import numpy as np

import whole_time
import moving_geometry as geometry
from common_metric import CurrentMeanCommonGram
from metric_jacobian import CommonMetricResidual,gauss_newton_direction
from free_disk import FourierHermiteDisk,ClampedDiskGrid,ClampedDiskPoints


def save(path,data):
    path.write_text(json.dumps(data,indent=2)+"\n")


def compact(rec):
    return {k:rec[k] for k in ("total","common_metric","temporal_chords","phases",
        "peak_curvature","peak_ordinary","peak_opposite","initial_diameter",
        "initial_inside_ball_diameter","common_metric_frozen","whole_closed_completion_claimed")}


class Parameters:
    def __init__(self,scene,C,P):
        self.scene=scene;self.C=C;self.P=P
        self.n=len(scene.nodes);self.cs=scene.B.size
        self.size=self.n*(self.cs+6)
        self.scales=np.array([.3]*3+[.25]*3)
        self.W,self.H,self.N,self.rot,self.poses=scene.actual(C,P)

    def unpack(self,x):
        x=np.asarray(x,float)
        dc=np.stack([self.scene.forward(y) for y in x[:self.n*self.cs].reshape(self.n,self.cs)])
        dp=x[self.n*self.cs:].reshape(self.n,6)*self.scales
        return dc,dp

    def actual(self,x):
        dc,dp=self.unpack(x)
        return self.scene.actual(self.C+dc,self.P+dp)[0]

    def forward(self,x):
        dc,dp=self.unpack(x)
        ct=np.einsum("tj,jabc->tabc",self.scene.temporal,dc,optimize=True)
        pt=self.scene.temporal@dp
        out=[]
        for t,(R,Jr) in enumerate(self.rot):
            d=self.scene.B.eval(ct[t])+self.scene.translation*pt[t,:3]
            d+=np.cross(Jr@pt[t,3:],self.scene.rotation_lift[t])@R.T
            out.append(d)
        return np.stack(out)

    def pack_load(self,gC,gP):
        return np.r_[np.concatenate([self.scene.adjoint(g) for g in gC]),
                     (gP*self.scales).ravel()]

    def transpose(self,loads):
        cc=[];pp=[]
        for t,(R,Jr) in enumerate(self.rot):
            cc.append(self.scene.B.transpose(loads[t]))
            trans=np.sum(self.scene.translation*loads[t],axis=(0,1,2))
            omega=geometry.rigid_load(self.scene.rotation_lift[t],R,Jr,loads[t])
            pp.append(np.r_[trans,omega])
        gC=np.einsum("tj,tabc->jabc",self.scene.temporal,np.stack(cc),optimize=True)
        gP=self.scene.temporal.T@np.stack(pp)
        return self.pack_load(gC,gP)


def metric_audit(parameter,weights):
    rng=np.random.default_rng(9652307)
    state=CommonMetricResidual(parameter.W,0,weights)
    value,oldgrad=CurrentMeanCommonGram(0,weights,fourth_weight=0).value_and_loads(parameter.W)
    gradient=state.gradient()
    comparison=dict(value_difference=float(abs(value-state.value())),
         gradient_max_difference=float(np.max(abs(oldgrad-gradient))),
         gradient_relative_l2=float(np.linalg.norm(oldgrad-gradient)/max(1e-30,np.linalg.norm(oldgrad))))
    if comparison["gradient_relative_l2"]>3e-10:
        raise ArithmeticError(("The exact Jacobian and existing objective gradient differ",comparison))
    checks=[]
    for i in range(2):
        x=rng.normal(size=parameter.size);x/=np.linalg.norm(x)
        dW=parameter.forward(x)
        a=state.jvp(dW)
        v=rng.normal(size=state.residual().shape)
        lhs=float(np.sum(v*a));rhs=float(x@parameter.transpose(state.vjp(v)))
        rel=abs(lhs-rhs)/max(1e-20,abs(lhs),abs(rhs))
        if rel>3e-9:raise ArithmeticError(("Actual rectangular adjoint failed",lhs,rhs,rel))
        rows=[]
        for h in (1e-3,2e-4,4e-5,8e-6):
            plus=CommonMetricResidual(parameter.actual(h*x),0,weights).residual()
            minus=CommonMetricResidual(parameter.actual(-h*x),0,weights).residual()
            fd=(plus-minus)/(2*h)
            rows.append(dict(step=h,absolute_l2=float(np.linalg.norm(fd-a)),
                            relative_l2=float(np.linalg.norm(fd-a)/max(1e-20,np.linalg.norm(a)))))
        checks.append(dict(direction=i,transpose_left=lhs,transpose_right=rhs,
                           transpose_relative_error=rel,finite_differences=rows))
    return state,dict(actual_nonzero_residual=state.diagnostics(),gradient_comparison=comparison,
                      directions=checks,scope="Actual all-time final field and true coefficient/SE3 variations; no manufactured substitute.")


def cap_primitive_audit(W,length):
    # The real Enneper hard trace has Fourier degree at most three. Keeping twelve
    # is therefore an exact-band test, compared against all original six fields.
    rng=np.random.default_rng(662771);axis=np.linspace(-1,1,31)
    B=ClampedDiskGrid(axis,axis,16)
    coeff=rng.normal(size=B.shape)*.002*B.coefficient_scale(length)
    load=rng.normal(size=(len(B.points),6,3))
    lhs=float(np.sum(B.eval(coeff)*load));rhs=float(np.sum(coeff*B.transpose(load)))
    P=ClampedDiskPoints(B.points,16)
    equivalent=float(np.max(abs(P.eval(coeff)-B.eval(coeff))))
    theta=2*np.pi*np.arange(W.shape[2])/W.shape[2]
    boundary_points=np.column_stack([np.cos(theta),np.sin(theta)])
    zero=ClampedDiskPoints(boundary_points,16).eval(coeff)
    base=[]
    for t in (0,len(W)//2,len(W)-1):
        lift=FourierHermiteDisk(W[t,0],length,maximum_mode=12)
        error=lift.boundary_error()
        value=lift.eval(np.array([[0.,0.],[1e-7,0.],[0.,-1e-7]]))
        if not np.isfinite(value).all():raise ArithmeticError("The whole disk center is not regular")
        base.append(dict(time_index=t,hard_six_error=error,center_six=value[0].tolist()))
    result=dict(actual_hard_circle=base,clamped_boundary_six_error=float(np.max(abs(zero))),
                tensor_and_arbitrary_point_difference=equivalent,
                transpose_left=lhs,transpose_right=rhs,
                transpose_relative_error=abs(lhs-rhs)/max(1e-20,abs(lhs),abs(rhs)),
                scope="Actual hard-circle two-jet and regular Cartesian disk basis. This is not an interior geometric fit or a valid closing cap.")
    if result["transpose_relative_error"]>3e-10 or equivalent>3e-9:
        raise ArithmeticError(("Free-disk parameterization audit failed",result))
    return result


def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    original=cfg["retained_configuration"]
    z=np.load(whole_time.named(root,"stage-2-work-actual-complete-family.npz"))
    C=np.asarray(z["coeff"]);P=np.asarray(z["poses"]);nodes=np.asarray(z["tau"])
    oldstage=original["stages"][-1]
    factory=whole_time.RetainedFactory(root,original)
    scene=whole_time.Scene(factory,nodes,nodes,oldstage["radial"],oldstage["angular"],
        int(z["spans"]),int(z["modes"]),original["radius"],original["initial_diameter_limit"],
        oldstage["chord_stride"])
    parameter=Parameters(scene,C,P)
    restoration=float(np.max(abs(parameter.W-z["six"])))
    if restoration>3e-10:raise ArithmeticError(("Retained final actual field differs",restoration))
    ds=np.ones(len(scene.v));ds[[0,-1]]=.5
    weights=np.broadcast_to(ds[:,None],(len(scene.v),len(scene.theta)))
    state,audit=metric_audit(parameter,weights)
    save(out/"actual-rectangular-common-metric-jacobian.json",audit)
    print("ACTUAL_COMMON_METRIC_JACOBIAN",json.dumps(audit),flush=True)
    cap=cap_primitive_audit(parameter.W,whole_time.L+whole_time.A)
    save(out/"actual-hard-circle-and-regular-whole-disk-primitive.json",cap)
    print("ACTUAL_REGULAR_WHOLE_CAP_PRIMITIVE",json.dumps(cap),flush=True)

    geo=oldstage["geometry_weights"];mw=oldstage["metric_weight"];cw=oldstage["chord_weight"]
    initial=scene.objective(C,P,geo,mw,cw,diagnostics=True)
    gmerit=parameter.pack_load(initial[1],initial[2])
    step,linear=gauss_newton_direction(state,parameter.forward,parameter.transpose,parameter.size,
        damping=cfg["damping"],maxiter=cfg["krylov_iterations"],tolerance=cfg["krylov_tolerance"])
    dW=parameter.forward(step)
    maximum_displacement=float(np.max(np.linalg.norm(dW[...,0,:],axis=-1)))
    trust=min(1.,float(cfg["maximum_linearized_world_step"])/max(1e-30,maximum_displacement))
    step*=trust
    linear.update(world_step_before_trust=maximum_displacement,trust_scale=trust,
                  merit_directional_derivative=float(gmerit@step),
                  metric_directional_derivative=float(np.sum(state.residual()*state.jvp(parameter.forward(step)))))
    save(out/"one-new-actual-gauss-newton-direction.json",linear)
    print("ONE_ACTUAL_COMMON_METRIC_GAUSS_NEWTON_DIRECTION",json.dumps(linear),flush=True)

    rows=[];chosen=(float(initial[0]),0.,C.copy(),P.copy(),initial)
    for alpha in cfg["line_steps"]:
        dc,dp=parameter.unpack(float(alpha)*step)
        val=scene.objective(C+dc,P+dp,geo,mw,cw,diagnostics=True)
        row=dict(step_fraction=float(alpha),**compact(val[3]))
        rows.append(row)
        print("ONE_DIRECTION_COMPLETE_GEOMETRY_PRICE",json.dumps(row),flush=True)
        if val[0]<chosen[0] and val[3]["common_metric"]["objective"]<initial[3]["common_metric"]["objective"]:
            chosen=(float(val[0]),float(alpha),C+dc,P+dp,val)
    cost,alpha,CC,PP,actual=chosen
    np.savez_compressed(out/"actual-accepted-or-retained-family.npz",coeff=CC,poses=PP,
        tau=nodes,v=scene.v,u=scene.theta,six=actual[4],hardX=actual[5],hardN=actual[6],
        L=whole_time.L,spans=scene.B.spans,modes=scene.B.modes,
        source_old_run=47754850563,accepted_step_fraction=alpha)
    held=None
    if alpha>0:
        tau=np.linspace(0,float(original["phase_end"]),2*len(nodes)-1)
        test=whole_time.Scene(factory,nodes,tau,2*oldstage["radial"]-1,2*oldstage["angular"],
             scene.B.spans,scene.B.modes,original["radius"],original["initial_diameter_limit"],
             2*oldstage["chord_stride"])
        val=test.objective(CC,PP,geo,mw,cw,diagnostics=True,triangles=True)
        held=compact(val[3]);held["triangles"]=val[3]["triangles"]
        chosen_times=np.array([0,len(tau)//2,len(tau)-1])
        np.savez_compressed(out/"new-direction-held-real-world-fields.npz",tau=tau[chosen_times],
             v=test.v,u=test.theta,six=val[4][chosen_times],hardX=val[5][chosen_times],
             hardN=val[6][chosen_times],coeff=CC,poses=PP,train_tau=nodes)
        print("NEW_DIRECTION_INDEPENDENT_FULL_TIME_AUDIT",json.dumps(held),flush=True)
    report=dict(seconds=time.perf_counter()-began,retained_actual_six_error=restoration,
                original_geometry_solves_repeated=0,original_430_step_optimization_repeated=0,
                actual_jacobian=audit,regular_cap_primitive=cap,new_direction=linear,
                initial=compact(initial[3]),trials=rows,accepted_step_fraction=alpha,
                selected=compact(actual[3]),independent_held=held,
                fixed_metric_selected=False,whole_closed_completion_claimed=False)
    save(out/"summary.json",report)
    print("NEW_EXACT_METRIC_JACOBIAN_ACTUAL_FINAL",json.dumps(report),flush=True)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
