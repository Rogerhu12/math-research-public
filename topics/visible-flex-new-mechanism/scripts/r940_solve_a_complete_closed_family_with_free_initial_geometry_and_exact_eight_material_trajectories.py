"""Solve a complete closed family in one smooth ambient material representation.

The initial geometry is free. Eight actual material marker trajectories are
eliminated exactly. No hard lower disk, cap chart, rotational metric, or whole
donor patch is imposed. All actual sampled geometric gates are recomputed at
each nonlinear trial. A small residual alone is not a continuous certificate.
"""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
from ambient_basis import WholeAmbientBasis,ExactMarkerSpace,farthest_indices,temporal_matrix
from reference_build import ActualRingTargets,named,macro_rms
from metric_jacobian import CommonMetricResidual,symmetric_coordinates,symmetric_load
from geometry_jacobian import CompleteGeometryResidual,ActualTemporalChordResidual

class QuarticCommonMetric:
    def __init__(self,W,weights,weight,alpha=.4):
        self.base=CommonMetricResidual(W,0,weights)
        self.scale=np.sqrt(float(weight));self.fourth=np.sqrt(float(alpha)/2)
        a=self.base.residual()
        b=self.fourth*self.base.sqrt_weight[...,None]*symmetric_coordinates(self.base.B@self.base.B)
        self.shape=a.shape;self.n=a.size
        self._residual=self.scale*np.r_[a.ravel(),b.ravel()]

    def residual(self):
        return self._residual

    def jvp(self,dW):
        a=self.base.jvp(dW)
        A=symmetric_load(a);B=self.base.B
        b=self.fourth*symmetric_coordinates(B@A+A@B)
        return self.scale*np.r_[a.ravel(),b.ravel()]

    def vjp(self,v):
        v=np.asarray(v,float).ravel()*self.scale
        a=v[:self.n].reshape(self.shape);b=symmetric_load(v[self.n:].reshape(self.shape))
        B=self.base.B
        effective=a+self.fourth*symmetric_coordinates(B@b+b@B)
        return self.base.vjp(effective)




def save(path,value):
    Path(path).write_text(json.dumps(value,indent=2)+"\n")


class WholeScene:
    def __init__(self,data,ids,cfg,nodes):
        self.W=np.asarray(data["reference_six"])[ids];self.points=self.W[:,0]
        self.nodes=np.asarray(nodes,float);self.cfg=cfg
        options=dict(origin=data["basis_origin"],linear_scale=float(data["basis_linear_scale"]),
                     background=float(data["basis_background"]))
        self.B=WholeAmbientBasis(self.W,data["basis_centers"],float(data["basis_support"]),**options)
        marker=WholeAmbientBasis(data["marker_reference"],data["basis_centers"],
                                     float(data["basis_support"]),**options)
        self.space=ExactMarkerSpace(marker,data["coefficient_scales"])
        self.targets=ActualRingTargets(data["original_ring"],data["material_marker_ids"])
        self.shape=(len(self.nodes),self.B.size,3)
        self.size=int(np.prod(self.shape))
        self.ids=np.unique(np.r_[farthest_indices(self.points[:-8],min(cfg["chord_points"],len(self.points)-8)),
                                np.arange(len(self.points)-8,len(self.points))])

    def coefficients(self,Z,times):
        T=temporal_matrix(self.nodes,times)
        actual=np.einsum("ti,ikc->tkc",T,np.asarray(Z).reshape(self.shape))
        return self.space.coefficients(actual,self.targets(times))

    def eval(self,Z,times):
        return self.W[None]+self.B.eval_times(self.coefficients(Z,times))

    def forward(self,x,times):
        T=temporal_matrix(self.nodes,times)
        dZ=np.einsum("ti,ikc->tkc",T,np.asarray(x).reshape(self.shape))
        return self.B.eval_times(self.space.variation(dZ))

    def transpose(self,L,times):
        T=temporal_matrix(self.nodes,times)
        grad=self.space.transpose(self.B.transpose_times(L))
        return np.einsum("ti,tkc->ikc",T,grad).ravel()

    def markers(self,Z,times):
        C=self.coefficients(Z,times)
        actual=self.space.reference[None]+np.einsum("mk,tkc->tmc",self.space.M,C)
        target=self.targets(times)
        return dict(maximum_error=float(np.max(abs(actual-target))),
            endpoint_full_O3_RMS=macro_rms(actual[0],actual[-1]),
            exact_linear_elimination=True,hard_patch_preserved=False)


class WholeConstraints:
    def __init__(self,scene,Z,times=None):
        self.scene=scene;self.times=scene.nodes if times is None else np.asarray(times,float)
        self.W=scene.eval(Z,self.times);self.nt=len(self.times)
        cfg=scene.cfg;n=len(scene.W)
        self.metric=QuarticCommonMetric(self.W,np.ones(n),cfg["metric_weight"],cfg["metric_quartic"])
        self.geos=[CompleteGeometryResidual(W,np.ones(n),np.zeros((0,3)),np.zeros((0,3)),
           radius=cfg["radius"],diameter_limit=cfg["diameter_limit"] if t==0 else None,
           outward_sign=1,weights=cfg["geometry_weights"]) for t,W in enumerate(self.W)]
        self.chord=ActualTemporalChordResidual(self.W[:,scene.ids,0],radius=cfg["radius"],
                 weight=cfg["chord_weight"],metric_tolerance=1e-6)
        parts=[self.metric.residual()]
        parts += [g.residual()/np.sqrt(self.nt) for g in self.geos]
        parts += [self.chord.residual()]
        self.offset=np.r_[0,np.cumsum([len(a) for a in parts])]
        self.r=np.concatenate(parts)
        self.cost=.5*float(self.r@self.r)

    def jvp(self,x):
        dW=self.scene.forward(x,self.times)
        return np.r_[self.metric.jvp(dW),
               *[g.jvp(v)/np.sqrt(self.nt) for g,v in zip(self.geos,dW)],
               self.chord.jvp(dW[:,self.scene.ids,0])]

    def vjp(self,L):
        blocks=[L[self.offset[j]:self.offset[j+1]] for j in range(len(self.offset)-1)]
        W=self.metric.vjp(blocks[0])
        for t,g in enumerate(self.geos):W[t]+=g.vjp(blocks[t+1]/np.sqrt(self.nt))[0]
        extra=self.chord.vjp(blocks[-1])
        for t in range(self.nt):np.add.at(W[t,:,0],self.scene.ids,extra[t])
        return self.scene.transpose(W,self.times)

    def operator(self):
        return LinearOperator((len(self.r),self.scene.size),matvec=self.jvp,
                   rmatvec=self.vjp,dtype=np.dtype(float))

    def report(self,Z):
        geo=[g.diagnostics() for g in self.geos]
        return dict(total=self.cost,metric=self.metric.base.diagnostics(),
          peak_curvature=max(g["max_abs_k"] for g in geo),
          peak_ordinary=max(max(g["ordinary_-1"],g["ordinary_1"]) for g in geo),
          peak_opposite=max(max(g["opposite_-1"],g["opposite_1"]) for g in geo),
          minimum_gram=min(g["minimum_actual_gram_eigenvalue"] for g in geo),
          initial_diameter=geo[0].get("point_D"),initial_inside_ball_diameter=geo[0].get("inside_ball_D"),
          temporal_chords=self.chord.diagnostics(),material_markers=self.scene.markers(Z,self.times),
          actual_times=self.times.tolist(),actual_material_points=len(self.scene.W),
          whole_domain_formula=True,whole_time_continuous_certificate=False,
          fixed_metric_selected=False,completion_claimed=False)


def solve_stage(scene,Z,held_scene,stage,out,stage_index):
    cfg=scene.cfg;history=[];Z=np.asarray(Z).reshape(scene.shape).copy()
    state=WholeConstraints(scene,Z)
    print("ACTUAL_WHOLE_AMBIENT_STAGE_START",json.dumps(dict(stage=stage_index,**state.report(Z))),flush=True)
    damping=float(cfg["damping"])
    for outer in range(int(stage["outer_steps"])):
        J=state.operator()
        answer=lsmr(J,-state.r,damp=damping,atol=cfg["krylov_tolerance"],
                    btol=cfg["krylov_tolerance"],maxiter=cfg["krylov_iterations"])
        direction=answer[0]
        dW=scene.forward(direction,scene.nodes)
        scale=float(np.max(np.linalg.norm(dW[:,:,0],axis=-1)))
        fraction=min(1.,cfg["world_trust"]/max(scale,1e-30))
        direction*=fraction
        predicted=state.r+J.matvec(direction)
        record=dict(stage=stage_index,outer=outer,damping=damping,krylov_iterations=int(answer[2]),
            raw_maximum_world_step=scale,world_trust_factor=fraction,
            predicted_cost=.5*float(predicted@predicted),before=state.report(Z),trials=[])
        selected=None
        for alpha in cfg["line_fractions"]:
            candidate=Z+float(alpha)*direction.reshape(scene.shape)
            try:
                trial=WholeConstraints(scene,candidate)
                row=dict(alpha=float(alpha),cost=trial.cost,
                      maximum_metric=trial.metric.base.diagnostics()["maximum_relative_gram_error"],
                      maximum_curvature=max(g.records["max_abs_k"] for g in trial.geos),
                      initial_inside_ball_diameter=trial.geos[0].records.get("inside_ball_D"),
                      actual_active_partners_rebuilt=True)
                record["trials"].append(row)
                if trial.cost<state.cost-max(1e-13,1e-10*state.cost):
                    selected=(candidate,trial,float(alpha),"gauss_newton");break
            except (ArithmeticError,np.linalg.LinAlgError) as err:
                record["trials"].append(dict(alpha=float(alpha),invalid_geometry=str(err)))
        if selected is None:
            # A genuine gradient direction is a different descent fallback,
            # not another fabricated least-squares step.
            gradient=J.rmatvec(state.r)
            norm=float(np.linalg.norm(gradient))
            if norm>1e-13:
                descent=-gradient/norm
                dW=scene.forward(descent,scene.nodes)
                amount=np.max(np.linalg.norm(dW[:,:,0],axis=-1))
                descent*=min(1.,cfg["world_trust"]/max(amount,1e-30))
                for alpha in cfg["gradient_fractions"]:
                    candidate=Z+float(alpha)*descent.reshape(scene.shape)
                    try:
                        trial=WholeConstraints(scene,candidate)
                        record["trials"].append(dict(alpha=float(alpha),kind="actual_gradient",cost=trial.cost))
                        if trial.cost<state.cost-max(1e-13,1e-10*state.cost):
                            selected=(candidate,trial,float(alpha),"actual_gradient");break
                    except (ArithmeticError,np.linalg.LinAlgError) as err:
                        record["trials"].append(dict(alpha=float(alpha),kind="actual_gradient",invalid_geometry=str(err)))
        if selected is None:
            record["accepted"]=False;record["reason"]="No actual decrease in the registered trial set"
            history.append(record);save(out/f"stage-{stage_index}-steps.json",history)
            print("ACTUAL_WHOLE_AMBIENT_STAGE_STALL",json.dumps(record),flush=True)
            break
        Z,state,alpha,kind=selected
        record.update(accepted=True,accepted_fraction=alpha,accepted_kind=kind,after=state.report(Z))
        history.append(record)
        np.savez_compressed(out/"latest-actual-whole-ambient-family.npz",Z=Z,nodes=scene.nodes,
              stage=stage_index,coefficients=scene.coefficients(Z,scene.nodes))
        save(out/f"stage-{stage_index}-steps.json",history)
        print("ACTUAL_WHOLE_AMBIENT_ACCEPTED",json.dumps(dict(stage=stage_index,outer=outer,kind=kind,
                          alpha=alpha,**state.report(Z))),flush=True)
        damping=max(1e-5,damping*.9)
    held_times=np.linspace(0,scene.nodes[-1],int(stage["held_times"]))
    try:
        held=WholeConstraints(held_scene,Z,held_times)
        held_report=held.report(Z)
        np.savez_compressed(out/f"stage-{stage_index}-held-actual-whole-surface.npz",
             Z=Z,nodes=scene.nodes,times=held_times,six=held.W,
             reference_six=held_scene.W,coefficients=held_scene.coefficients(Z,held_times))
    except (ArithmeticError,np.linalg.LinAlgError) as err:
        held_report=dict(invalid_geometry=str(err),completion_claimed=False)
    result=dict(stage=stage_index,work=state.report(Z),held=held_report,
        accepted_steps=sum(bool(r.get("accepted")) for r in history),
        actual_krylov_steps=sum(r["krylov_iterations"] for r in history),
        original_parameter_chain_retested=False,whole_closed_completion_claimed=False)
    save(out/f"stage-{stage_index}-summary.json",result)
    print("ACTUAL_WHOLE_AMBIENT_STAGE_FINAL",json.dumps(result),flush=True)
    return Z,result


def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    data=np.load(named(root,cfg["reference_member"]))
    allids=np.arange(len(data["reference_points"]));workids=np.asarray(data["work_ids"],int)
    Z=None;old_nodes=None;results=[]
    for j,stage in enumerate(cfg["stages"]):
        nodes=np.linspace(0,float(stage["phase_end"]),int(stage["control_times"]))
        scene=WholeScene(data,workids,cfg,nodes)
        held_scene=WholeScene(data,allids,cfg,nodes)
        if Z is None:Z=np.zeros(scene.shape)
        else:
            T=temporal_matrix(old_nodes,np.minimum(nodes,old_nodes[-1]))
            Z=np.einsum("ti,ikc->tkc",T,Z)
        Z,result=solve_stage(scene,Z,held_scene,stage,out,j)
        results.append(result);old_nodes=nodes
        save(out/"progress.json",dict(seconds=time.perf_counter()-began,stages=results))
    final=dict(seconds=time.perf_counter()-began,stages=results,
        input_reference_restored=True,entropy_reference_recomputed=False,
        old_cap_fit_repeated=False,old_hard_patches_preserved=False,
        initial_geometry_free=True,one_whole_closed_material_surface=True,
        exact_eight_material_trajectories=True,
        fixed_metric_refinement_performed=False,continuous_reach_certified=False,
        unmarked_extrinsic_motion_certified=False,completion_claimed=False)
    save(out/"summary.json",final)
    print("ACTUAL_WHOLE_CLOSED_AMBIENT_FAMILY_FINAL",json.dumps(final),flush=True)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
