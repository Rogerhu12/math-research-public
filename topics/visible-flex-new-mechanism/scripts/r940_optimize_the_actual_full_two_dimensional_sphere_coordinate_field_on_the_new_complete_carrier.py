"""Optimize the actual two-dimensional sphere chart on the new complete carrier.

This stage holds the newly certified physical image exactly fixed. It changes
only a true C2 ambient coordinate field and a free construction radial metric.
It does not repeat any prior shape update or the six initializer comparisons.
"""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse.linalg import LinearOperator,lsmr
import joint_carrier_solve as S
from ambient_basis import farthest_indices
from joint_rotational_metric import FlatCollarRadialDensity,sphere_six
from joint_log_metric import JointRotationalMetric,audit
from reference_build import named

class Coordinates:
    def __init__(self,W,Q,mask,weights,faces,orbits,cfg,period,a):
        self.W=W;self.Q=Q;self.weights=weights;self.faces=faces;self.cfg=cfg
        self.B=S.SymmetricMaskedBasis(W,mask,orbits,cfg["basis_radius"])
        self.scale=self.B.scales()*cfg["coordinate_parameter_scale"]
        self.radial=FlatCollarRadialDensity(period,1.08,len(a));self.a=a
        self.rs=.35/(1+(self.radial.degrees/6)**2)
        self.nq=int(np.prod(self.B.shape));self.size=self.nq+len(a)
        self.area0=np.einsum("ni,ni->n",Q[:,0],np.cross(Q[:,1],Q[:,2]))
        if self.area0.min()<=0:raise ArithmeticError("The pinned baseline sphere chart is not positive")
    def split(self,z):return z[:self.nq].reshape(self.B.shape)*self.scale,self.a+z[self.nq:]*self.rs
    def view(self,ids):
        ids=np.asarray(ids,int);B=self.B.subset(ids)
        owners=cKDTree(self.W[ids,0]).query(self.W[:,0],k=1)[1]
        weight=np.bincount(owners,weights=self.weights,minlength=len(ids))
        return dict(ids=ids,B=B,W=self.W[ids],Q=self.Q[ids],weights=weight)
    def state(self,z,view):
        D,a=self.split(z)
        return JointRotationalMetric(view["W"],view["Q"]+view["B"].eval(D),self.radial,a,view["weights"])
    def jvp(self,z,view,state,d):
        dD=d[:self.nq].reshape(self.B.shape)*self.scale
        return state.jvp(np.zeros_like(state.F),view["B"].eval(dD),d[self.nq:]*self.rs).ravel()
    def vjp(self,view,state,l):
        _,Y,a=state.vjp(l.reshape(state.residual().shape))
        return np.r_[(view["B"].transpose(Y)*self.scale).ravel(),a*self.rs]
    def full(self,z):
        D,a=self.split(z);Y=self.Q+self.B.eval(D)
        state=JointRotationalMetric(self.W,Y,self.radial,a,self.weights)
        jac=np.einsum("ni,ni->n",state.Q[:,0],np.cross(state.Q[:,1],state.Q[:,2]))
        area=S.sphere_area(state.Q[:,0],self.faces)
        report=dict(metric=state.diagnostics(),minimum_relative_jacobian=float((jac/self.area0).min()),
            minimum_coordinate_normalizer=float(state.length.min()),nonpositive_faces=int(np.sum(area<=0)),
            degree=float(area.sum()/(4*np.pi)))
        feasible=report["minimum_relative_jacobian"]>self.cfg["sphere_area_fraction_floor"] and report["minimum_coordinate_normalizer"]>self.cfg["coordinate_normalizer_floor"] and not report["nonpositive_faces"] and abs(report["degree"]-1)<1e-8
        return state,report,feasible

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    d=np.load(named(root,cfg["coordinate_checkpoint_member"]))
    W=np.asarray(d["physical_six"]);Q=np.asarray(d["coordinate_six"]);mask=np.asarray(d["mask_six"])
    weights=np.asarray(d["full_material_area_weights"]);faces=np.asarray(d["faces"],int)
    V=W[:,0]
    candidates=V[(mask[:,0,0]>.01)&np.all(V>=-1e-10,axis=1)]
    _,keep=np.unique(np.floor(candidates/cfg["orbit_grid"]).astype(int),axis=0,return_index=True)
    candidates=candidates[keep]
    orbits=candidates[farthest_indices(candidates,min(len(candidates),cfg["maximum_orbits"]))]
    model=Coordinates(W,Q,mask,weights,faces,orbits,cfg,float(d["period"]),np.asarray(d["radial_coefficients"]))
    z=np.zeros(model.size);angles=cfg["material_angles"];rows=(len(V)-2)//angles
    if rows*angles+2!=len(V):raise ArithmeticError("Pinned physical topology changed")
    grid=np.arange(rows*angles).reshape(rows,angles)
    ids=np.unique(np.r_[grid[::cfg["work_row_stride"],::cfg["work_angle_stride"]].ravel(),
        grid[::cfg["axis_row_stride"]][:,[0,1,angles//4-1,angles//4,angles//2,3*angles//4]].ravel(),len(V)-2,len(V)-1])
    view=model.view(ids);state=model.state(z,view)
    full,report,ok=model.full(z)
    if not ok:raise ArithmeticError(("The restored new chart is not feasible",report))
    pick=np.linspace(0,len(ids)-1,min(len(ids),127),dtype=int)
    local=audit(state.F[pick],state.Y[pick],model.radial,state.coeff,view["weights"][pick])
    rng=np.random.default_rng(202612071440);direction=rng.normal(size=model.size)*.01
    load=rng.normal(size=state.residual().size)
    left=float(load@model.jvp(z,view,state,direction))
    right=float(direction@model.vjp(view,state,load))
    error=abs(left-right)/max(1.,abs(left),abs(right))
    if error>2e-9:raise ArithmeticError(("Coordinate parameter transpose audit failed",error))
    initial=dict(vertices=len(W),faces=len(faces),optimization_points=len(ids),orbits=len(orbits),
        coordinate_parameters=model.nq,radial_parameters=len(model.a),chain_audit=local,
        parameter_adjoint_error=error,full=report,physical_shape_changed=False)
    S.save(out/"actual-two-dimensional-coordinate-initial.json",initial)
    S.emit("ACTUAL_NEW_FULL_COORDINATE_INITIAL",initial)
    history=[];accepted=0;stop="configured outer iteration budget"
    def checkpoint(label):
        D,a=model.split(z)
        np.savez_compressed(out/"latest-actual-two-dimensional-coordinate-field-on-the-new-carrier.npz",
            parameters=z,coordinate_coefficients=D,radial_coefficients=a,basis_orbit_centers=orbits,
            basis_radius=cfg["basis_radius"],basis_scales=model.scale,actual_work_coordinate_six=state.Y,
            work_ids=ids,period=float(d["period"]),physical_shape_changed=False)
        S.save(out/"actual-two-dimensional-coordinate-history.json",history)
        S.save(out/"latest-actual-two-dimensional-coordinate-summary.json",dict(label=label,full=report))
    checkpoint("original delayed chart, physical image unchanged")
    for outer in range(cfg["outer_iterations"]):
        if time.perf_counter()-began>cfg["seconds_budget"]:stop="configured true coordinate solve budget";break
        residual=state.residual().ravel()
        J=LinearOperator((len(residual),model.size),
            matvec=lambda x:model.jvp(z,view,state,x),
            rmatvec=lambda y:model.vjp(view,state,y),dtype=float)
        ans=lsmr(J,-residual,damp=cfg["damping"],atol=cfg["krylov_tolerance"],
                 btol=cfg["krylov_tolerance"],maxiter=cfg["krylov_iterations"])
        dz=ans[0];dD=dz[:model.nq].reshape(model.B.shape)*model.scale
        world=float(np.linalg.norm(view["B"].eval(dD)[:,0],axis=1).max())
        radial=float(np.linalg.norm(dz[model.nq:]*model.rs))
        trust=min(1.,cfg["coordinate_trust"]/max(world,1e-30),cfg["radial_trust"]/max(radial,1e-30))
        dz*=trust;attempts=[];used=None;metric_hot=[]
        for j in range(cfg["line_search_steps"]):
            scale=2.**(-j)
            try:
                trial=model.state(z+scale*dz,view)
                if trial.value()>=state.value()-cfg["minimum_decrease"]*scale:
                    attempts.append(dict(scale=scale,work_decreasing=False));continue
                whole,new,feasible=model.full(z+scale*dz)
                better=new["metric"]["objective"]<report["metric"]["objective"]-cfg["minimum_decrease"]*scale
                attempts.append(dict(scale=scale,whole_chart_feasible=bool(feasible),whole_area_decreasing=bool(better),
                    full_objective=new["metric"]["objective"],actual_relative_error=new["metric"]["relative_error_to_actual_radial_target"],
                    minimum_relative_jacobian=new["minimum_relative_jacobian"],nonpositive_faces=new["nonpositive_faces"]))
                if not better:
                    localerr=np.sum(whole.common.loge**2,axis=1)
                    metric_hot.extend(np.argsort(localerr)[-cfg["maximum_new_points"]:].tolist())
                if feasible and better:
                    z+=scale*dz;state=model.state(z,view);full=whole;report=new
                    accepted+=1;used=scale;break
            except (ArithmeticError,np.linalg.LinAlgError,ValueError,FloatingPointError) as e:
                attempts.append(dict(scale=scale,error=repr(e)))
        row=dict(outer=outer,accepted_coordinate_updates=accepted,krylov_iterations=int(ans[2]),trust=trust,
            raw_coordinate_step=world,raw_radial_step=radial,trials=attempts,accepted_scale=used,full=report)
        history.append(row);checkpoint("accepted" if used is not None else "rejected")
        S.emit("ACTUAL_NEW_FULL_COORDINATE_UPDATE",row)
        if used is None:
            extra=np.setdiff1d(np.asarray(metric_hot,int),ids)
            if len(extra):
                ids=np.unique(np.r_[ids,extra]);view=model.view(ids);state=model.state(z,view)
                row["new_actual_quadrature_points"]=extra.tolist();continue
            stop="No actual full-area decreasing positive coordinate trial";break
    D,a=model.split(z)
    np.savez_compressed(out/"complete-actual-two-dimensional-coordinate-jets-on-the-new-carrier.npz",
        raw_coordinate_six=full.Y,coordinate_six=full.Q,physical_six=W,mask_six=mask,
        faces=faces,source_chart_transform=d["source_chart_transform"],full_material_area_weights=weights,
        coordinate_coefficients=D,radial_coefficients=a,basis_orbit_centers=orbits,
        basis_radius=cfg["basis_radius"],period=float(d["period"]))
    result=dict(seconds=time.perf_counter()-began,accepted_coordinate_updates=accepted,stop=stop,
        initial=initial,final_full=report,actual_physical_updates=0,common_metric_proved=False,
        coordinates_are_construction_variables=True,completion_claimed=False)
    S.save(out/"summary.json",result);S.emit("ACTUAL_NEW_FULL_COORDINATE_RESULT",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
