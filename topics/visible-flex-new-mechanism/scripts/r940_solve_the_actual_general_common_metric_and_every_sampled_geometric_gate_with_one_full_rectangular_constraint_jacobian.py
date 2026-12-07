"""Solve actual shared metric and whole-field geometry with a rectangular Jacobian.

Uses a retained genuine family, not a fabricated residual. Each nonlinear trial
rebuilds active normal balls and temporal material pairs. The initial metric and
all receiver poses remain free. No original L-BFGS or donor solve is repeated.
"""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
import whole_time
import moving_geometry as geometry
from metric_use import Parameters
from metric_jacobian import CommonMetricResidual,symmetric_coordinates,symmetric_load
from geometry_jacobian import CompleteGeometryResidual,ActualTemporalChordResidual


def save(path,data):
    path.write_text(json.dumps(data,indent=2)+"\n")


def concise(info):
    return {k:info[k] for k in ("total","common_metric","temporal_chords","phases",
       "peak_curvature","peak_ordinary","peak_opposite","initial_diameter",
       "initial_inside_ball_diameter","common_metric_frozen","whole_closed_completion_claimed")}


class FullParameters(Parameters):
    def full_forward(self,x):
        dW=self.forward(x)
        unused,dp=self.unpack(x);pt=self.scene.temporal@dp
        dH=np.zeros_like(self.H);dN=np.zeros_like(self.N)
        for t,(R,Jr) in enumerate(self.rot):
            omega=Jr@pt[t,3:]
            dH[t,self.scene.nup:]=pt[t,:3]+np.cross(omega,self.scene.low_ref)@R.T
            dN[t,self.scene.nup:]=np.cross(omega,self.scene.low_nref)@R.T
        return dW,dH,dN

    def full_transpose(self,L,H,N):
        base=self.transpose(L);extra=[]
        for t,(R,Jr) in enumerate(self.rot):
            hp=H[t,self.scene.nup:];hn=N[t,self.scene.nup:]
            trans=hp.sum(axis=0)
            omega=geometry.rigid_load(self.scene.low_ref,R,Jr,hp)
            omega+=geometry.rigid_load(self.scene.low_nref,R,Jr,hn)
            extra.append(np.r_[trans,omega])
        gP=self.scene.temporal.T@np.stack(extra)
        base[self.n*self.cs:]+=(gP*self.scales).ravel()
        return base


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


class JointResidual:
    def __init__(self,scene,C,P,geo_weights,metric_weight,chord_weight):
        self.scene=scene;self.param=FullParameters(scene,C,P)
        self.W=self.param.W;self.H=self.param.H;self.N=self.param.N
        self.nt=len(scene.tau)
        ds=np.ones(len(scene.v));ds[[0,-1]]=.5
        weights=np.broadcast_to(ds[:,None],(len(scene.v),len(scene.theta)))
        self.metric=QuarticCommonMetric(self.W,weights,metric_weight)
        self.geos=[];parts=[self.metric.residual()]
        for t in range(self.nt):
            wg={k:float(v)/self.nt for k,v in geo_weights.items()}
            initial=abs(scene.tau[t])<1e-14
            wg["diameter"]=float(geo_weights["diameter"]) if initial else 0.
            G=CompleteGeometryResidual(self.W[t],scene.guide,self.H[t],self.N[t],
                 radius=scene.radius,diameter_limit=scene.limit if initial else None,
                 outward_sign=1,weights=wg)
            self.geos.append(G);parts.append(G.residual())
        self.samples=self.sample_positions(self.W,self.H)
        self.chord=ActualTemporalChordResidual(self.samples,radius=scene.radius,weight=chord_weight)
        parts.append(self.chord.residual())
        self.parts=parts;self.offset=np.r_[0,np.cumsum([len(x) for x in parts])]
        self._residual=np.concatenate(parts)

    def sample_positions(self,W,H):
        S=self.scene
        return np.stack([np.vstack([W[t].reshape(-1,6,3)[S.free_ids,0],
             H[t,S.up_ids],H[t,S.nup+S.low_ids]]) for t in range(self.nt)])

    def residual(self):
        return self._residual

    def value(self):
        return .5*float(self._residual@self._residual)

    def jvp(self,x):
        dW,dH,dN=self.param.full_forward(x)
        pieces=[self.metric.jvp(dW)]
        pieces.extend(G.jvp(dW[t],dH[t],dN[t]) for t,G in enumerate(self.geos))
        pieces.append(self.chord.jvp(self.sample_positions(dW,dH)))
        return np.concatenate(pieces)

    def vjp(self,v):
        v=np.asarray(v,float).ravel()
        if v.shape!=self._residual.shape:raise ValueError("Whole rectangular residual load differs")
        L=self.metric.vjp(v[self.offset[0]:self.offset[1]])
        HP=np.zeros_like(self.H);HN=np.zeros_like(self.N)
        for t,G in enumerate(self.geos):
            l,h,n=G.vjp(v[self.offset[t+1]:self.offset[t+2]])
            L[t]+=l;HP[t]+=h;HN[t]+=n
        cl=self.chord.vjp(v[self.offset[-2]:self.offset[-1]])
        nf,nu,nl=self.scene.sample_counts
        for t in range(self.nt):
            np.add.at(L[t].reshape(-1,6,3)[:,0],self.scene.free_ids,cl[t,:nf])
            np.add.at(HP[t],self.scene.up_ids,cl[t,nf:nf+nu])
            np.add.at(HP[t],self.scene.nup+self.scene.low_ids,cl[t,nf+nu:])
        return self.param.full_transpose(L,HP,HN)

    def operator(self):
        return LinearOperator((len(self._residual),self.param.size),
               matvec=self.jvp,rmatvec=self.vjp,dtype=np.dtype(float))


def audit(scene,C,P,gw,mw,cw,out):
    rng=np.random.default_rng(661284)
    base=FullParameters(scene,C,P)
    shift=rng.normal(size=base.size)*1.1e-5
    dC,dP=base.unpack(shift)
    state=JointResidual(scene,C+dC,P+dP,gw,mw,cw)
    actual=scene.objective(C+dC,P+dP,gw,mw,cw,diagnostics=True)
    oldgradient=state.param.pack_load(actual[1],actual[2])
    gradient=state.vjp(state.residual())
    relative=float(np.linalg.norm(gradient-oldgradient)/max(1e-30,np.linalg.norm(oldgradient)))
    comparison=dict(actual_nonzero_objective=state.value(),existing_objective=float(actual[0]),
        absolute_value_difference=abs(state.value()-actual[0]),
        gradient_relative_l2=relative,
        gradient_max_difference=float(np.max(abs(gradient-oldgradient))))
    if relative>3e-8 or comparison["absolute_value_difference"]>3e-9*max(1.,abs(actual[0])):
        raise ArithmeticError(("The full constraint vector and existing physical cost disagree",comparison))
    rows=[]
    for i in range(2):
        direction=rng.normal(size=state.param.size);direction/=np.linalg.norm(direction)
        v=rng.normal(size=len(state.residual()))
        lhs=float(v@state.jvp(direction));rhs=float(direction@state.vjp(v))
        rel=abs(lhs-rhs)/max(1e-18,abs(lhs),abs(rhs))
        if rel>2e-8:raise ArithmeticError(("Full physical transpose failed",lhs,rhs,rel))
        expected=float(gradient@direction);fd=[]
        for h in (2e-4,2e-5,2e-6):
            dc,dp=state.param.unpack(h*direction)
            plus=JointResidual(scene,C+dC+dc,P+dP+dp,gw,mw,cw).value()
            minus=JointResidual(scene,C+dC-dc,P+dP-dp,gw,mw,cw).value()
            got=(plus-minus)/(2*h)
            fd.append(dict(step=h,finite_difference=got,adjoint=expected,
                absolute_error=abs(got-expected),relative_error=abs(got-expected)/max(1e-14,abs(got),abs(expected))))
        rows.append(dict(direction=i,rectangular_left=lhs,rectangular_right=rhs,
                         rectangular_relative_error=rel,actual_full_objective_differences=fd))
    result=dict(comparison=comparison,directions=rows,
          scope="Actual final family with nonzero all-coordinate and all-pose perturbation; active changes are retained in finite differences.")
    save(out/"actual-full-geometry-and-time-metric-rectangular-audit.json",result)
    print("ACTUAL_FULL_GEOMETRY_METRIC_RECTANGULAR_AUDIT",json.dumps(result),flush=True)
    return result


def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    original=cfg["retained_configuration"];stage=original["stages"][-1]
    z=np.load(whole_time.named(root,cfg["restart_member"]))
    C=np.asarray(z["coeff"]);P=np.asarray(z["poses"]);nodes=np.asarray(z["tau"])
    factory=whole_time.RetainedFactory(root,original)
    scene=whole_time.Scene(factory,nodes,nodes,stage["radial"],stage["angular"],
        int(z["spans"]),int(z["modes"]),original["radius"],original["initial_diameter_limit"],
        stage["chord_stride"])
    actual=scene.actual(C,P)
    restoration=float(np.max(abs(actual[0]-z["six"])))
    if restoration>3e-10:raise ArithmeticError(("Saved actual restart differs",restoration))
    gw=stage["geometry_weights"];mw=stage["metric_weight"];cw=stage["chord_weight"]
    verified=audit(scene,C,P,gw,mw,cw,out)
    initial=scene.objective(C,P,gw,mw,cw,diagnostics=True)
    history=[];last=initial
    for iteration in range(int(cfg["outer_iterations"])):
        joint=JointResidual(scene,C,P,gw,mw,cw)
        r=joint.residual();J=joint.operator()
        ans=lsmr(J,-r,damp=float(cfg["damping"]),atol=float(cfg["krylov_tolerance"]),
                 btol=float(cfg["krylov_tolerance"]),maxiter=int(cfg["krylov_iterations"]))
        step=ans[0]
        dW,dH,dN=joint.param.full_forward(step)
        movement=max(float(np.max(np.linalg.norm(dW[...,0,:],axis=-1))),
                     float(np.max(np.linalg.norm(dH,axis=-1))))
        trust=min(1.,float(cfg["maximum_linearized_world_step"])/max(1e-30,movement))
        step*=trust;predicted=r+J.matvec(step)
        record=dict(iteration=iteration,krylov_iterations=int(ans[2]),stop_code=int(ans[1]),
              initial_objective=joint.value(),linearized_objective=.5*float(predicted@predicted),
              world_step_before_trust=movement,trust_scale=trust,
              directional_derivative=float(r@J.matvec(step)),trials=[])
        selected=None
        for fraction in cfg["line_steps"]:
            dc,dp=joint.param.unpack(float(fraction)*step)
            try:
                trial=scene.objective(C+dc,P+dp,gw,mw,cw,diagnostics=True)
                record["trials"].append(dict(fraction=float(fraction),**concise(trial[3])))
            except (ArithmeticError,np.linalg.LinAlgError,ValueError) as error:
                record["trials"].append(dict(fraction=float(fraction),rejected_exception=repr(error)))
                continue
            if min(z["min_area_scaled"] for z in trial[3]["geometry"])>1e-12 and trial[0]<joint.value()-1e-11*max(1.,joint.value()):
                selected=(float(fraction),C+dc,P+dp,trial)
                break
        if selected is None:
            record["accepted_fraction"]=0.;history.append(record)
            print("ACTUAL_JOINT_CONSTRAINT_STEP",json.dumps(record),flush=True)
            break
        fraction,C,P,last=selected
        record["accepted_fraction"]=fraction;history.append(record)
        np.savez_compressed(out/"latest-actual-full-constraint-family.npz",coeff=C,poses=P,tau=nodes,
             v=scene.v,u=scene.theta,six=last[4],hardX=last[5],hardN=last[6],
             L=whole_time.L,spans=scene.B.spans,modes=scene.B.modes)
        save(out/"progress.json",dict(steps=history,seconds=time.perf_counter()-began))
        print("ACTUAL_JOINT_CONSTRAINT_STEP",json.dumps(record),flush=True)

    tau=np.linspace(0,float(original["phase_end"]),2*len(nodes)-1)
    held=whole_time.Scene(factory,nodes,tau,2*stage["radial"]-1,2*stage["angular"],
         scene.B.spans,scene.B.modes,original["radius"],original["initial_diameter_limit"],
         2*stage["chord_stride"])
    tested=held.objective(C,P,gw,mw,cw,diagnostics=True,triangles=True)
    rec=concise(tested[3]);rec["triangles"]=tested[3]["triangles"]
    picked=np.array([0,len(tau)//2,len(tau)-1])
    np.savez_compressed(out/"held-real-complete-constraint-family.npz",tau=tau[picked],
         v=held.v,u=held.theta,six=tested[4][picked],hardX=tested[5][picked],
         hardN=tested[6][picked],coeff=C,poses=P,train_tau=nodes,L=whole_time.L,
         spans=scene.B.spans,modes=scene.B.modes)
    report=dict(seconds=time.perf_counter()-began,retained_actual_six_error=restoration,
        full_rectangular_audit=verified,initial=concise(initial[3]),steps=history,
        last_work=concise(last[3]),independent_held=rec,
        original_430_step_optimization_repeated=0,original_geometry_solves_repeated=0,
        fixed_metric_selected=False,whole_closed_completion_claimed=False)
    save(out/"summary.json",report)
    print("ACTUAL_FULL_CONSTRAINT_NEWTON_FINAL",json.dumps(report),flush=True)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
