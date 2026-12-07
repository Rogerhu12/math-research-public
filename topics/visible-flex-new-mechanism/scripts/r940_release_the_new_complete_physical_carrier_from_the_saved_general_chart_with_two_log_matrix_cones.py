"""Release the actual new whole physical carrier using two full log-matrix cones.

The completed 59-step coordinate field is restored as a genuine six-jet
baseline. No coordinate initialization or prior shape update is repeated.
Every accepted nonlinear trial checks the complete 498434-point spectrum and
sphere chart before the expensive complete physical normal-ball query.
"""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.spatial import cKDTree
import joint_carrier_solve as S
from joint_rotational_metric import FlatCollarRadialDensity
from joint_log_metric import JointRotationalMetric,audit
from log_matrix_cones import direction
from reference_build import named
S.JointRotationalMetric=JointRotationalMetric

def view_of(model,ids):
    ids=np.asarray(ids,int);v=model.view(ids)
    owner=cKDTree(model.W[ids,0]).query(model.W[:,0],k=1)[1]
    v.weights=np.bincount(owner,weights=model.weights,minlength=len(ids))
    return v

def chart(metric,faces,area0,cfg):
    q=metric.Q
    jac=np.einsum("ni,ni->n",q[:,0],np.cross(q[:,1],q[:,2]))
    a=S.sphere_area(q[:,0],faces)
    report=dict(minimum_relative_sphere_area=float((jac/area0).min()),
                minimum_coordinate_normalizer=float(metric.length.min()),
                nonpositive_faces=int(np.sum(a<=0)),degree=float(a.sum()/(4*np.pi)))
    okay=(report["minimum_relative_sphere_area"]>cfg["sphere_area_fraction_floor"] and
          report["minimum_coordinate_normalizer"]>cfg["coordinate_normalizer_floor"] and
          report["nonpositive_faces"]==0 and abs(report["degree"]-1)<1e-8)
    bad=np.flatnonzero((jac/area0<=cfg["sphere_area_fraction_floor"])|
                      (metric.length<=cfg["coordinate_normalizer_floor"]))
    return okay,report,bad

def hotspot_report(metric,W,limit=12):
    error=np.max(abs(metric.common.loge),axis=1)
    ids=np.argsort(error)[-limit:]
    return [dict(vertex=int(i),world=W[i,0].tolist(),sphere=metric.Q[i,0].tolist(),
                 relative_eigenvalues=metric.common.ce[i].tolist(),
                 target_eigenvalues=metric.common.he[i].tolist(),
                 logarithmic_eigenvalues=metric.common.loge[i].tolist()) for i in ids]

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    saved=np.load(named(root,cfg["complete_coordinate_member"]))
    W=np.asarray(saved["physical_six"]);Q=np.asarray(saved["coordinate_six"])
    mask=np.asarray(saved["mask_six"]);weights=np.asarray(saved["full_material_area_weights"])
    faces=np.asarray(saved["faces"],int);orbits=np.asarray(saved["basis_orbit_centers"])
    radius=float(saved["basis_radius"]);period=float(saved["period"])
    basis=S.SymmetricMaskedBasis(W,mask,orbits,radius)
    radial=FlatCollarRadialDensity(period,cfg["hard_halfwidth"],len(saved["radial_coefficients"]))
    a0=np.asarray(saved["radial_coefficients"])
    model=S.Model(W,Q,mask,basis,radial,a0,weights,cfg);z=np.zeros(model.size)
    fullmetric=JointRotationalMetric(W,Q,radial,a0,weights)
    fullreport=fullmetric.diagnostics()
    if abs(fullreport["relative_error_to_actual_radial_target"]-cfg["restored_expected_relative_error"])>1e-7:
        raise ArithmeticError(("The completed 59-step field did not restore",fullreport))
    okay,fullchart,_=chart(fullmetric,faces,model.baseline_sphere_area,cfg)
    if not okay:raise ArithmeticError(("The actual saved sphere chart is invalid",fullchart))
    angles=cfg["material_angles"];rows=(len(W)-2)//angles
    if rows*angles+2!=len(W):raise ArithmeticError("The true material topology changed")
    grid=np.arange(rows*angles).reshape(rows,angles)
    hot=np.argsort(np.max(abs(fullmetric.common.loge),axis=1))[-cfg["initial_hot_points"]:]
    ids=np.unique(np.r_[grid[::cfg["work_row_stride"],::cfg["work_angle_stride"]].ravel(),
        grid[::cfg["axis_row_stride"]][:,[0,1,angles//4-1,angles//4,angles//2,3*angles//4]].ravel(),
        len(W)-2,len(W)-1,hot])
    view=view_of(model,ids);state=S.State(view,z)
    full,bad,_=S.full_finite_geometry(W,Q,model.baseline_sphere_area,cfg)
    if full["maximum_actual_inequality_violation"]>cfg["actual_geometry_tolerance"]:
        raise ArithmeticError(("The unmodified certified input fails its finite geometry",full))
    if len(bad):
        ids=np.unique(np.r_[ids,bad]);view=view_of(model,ids);state=S.State(view,z)
    pick=np.linspace(0,len(ids)-1,min(127,len(ids)),dtype=int)
    chain=audit(state.F[pick],state.Y[pick],radial,a0,view.weights[pick])
    parameter=S.audit_state(state)
    initial=dict(vertices=len(W),faces=len(faces),work_points=len(ids),physical_parameters=model.nf,
        coordinate_parameters=model.nf,radial_parameters=radial.count,restored_coordinate_steps=59,
        previous_coordinate_steps_repeated=0,previous_physical_steps_repeated=0,
        original_geometry=full,full_metric=fullreport,full_chart=fullchart,
        hot_material_sites=hotspot_report(fullmetric,W),chain_audit=chain,parameter_audit=parameter)
    S.save(out/"actual-full-log-cone-joint-initial.json",initial)
    S.emit("ACTUAL_FULL_LOG_CONE_JOINT_INITIAL",initial)
    history=[];accepted=0;stop="configured new joint step limit";allF=W;allY=Q
    def checkpoint(label):
        C,D,a=model.split(z)
        np.savez_compressed(out/"latest-actual-two-sided-log-cone-complete-carrier.npz",
            parameters=z,physical_coefficients=C,coordinate_coefficients=D,radial_coefficients=a,
            basis_orbit_centers=orbits,basis_radius=radius,basis_parameter_scales=model.scales,
            coordinate_parameter_scale=cfg["coordinate_parameter_scale"],work_ids=ids,
            actual_work_physical_six=state.F,actual_work_coordinate_six=state.Y,
            period=period,source_chart_transform=saved["source_chart_transform"],faces=faces,
            previous_coordinate_steps_restored=59,new_physical_steps_accepted=accepted)
        S.save(out/"actual-two-sided-log-cone-joint-history.json",history)
        S.save(out/"latest-actual-two-sided-log-cone-joint-summary.json",
               dict(label=label,full_geometry=full,full_metric=fullreport,full_chart=fullchart))
    checkpoint("the actual completed new 59-step sphere chart restored with unchanged physical field")
    for outer in range(cfg["outer_iterations"]):
        if time.perf_counter()-began>cfg["seconds_budget"]:
            stop="configured finite native construction budget";break
        step,info=direction(state,cfg)
        if step is None:
            history.append(dict(outer=outer,linear_solve=info,accepted=False))
            stop="The actual finite cone solver returned no checked direction";checkpoint(stop);break
        trust,changes=model.trust(step,view);step*=trust
        attempts=[];used=None;extra=[]
        for j in range(cfg["line_search_steps"]):
            factor=2.**(-j)
            try:
                candidate=z+factor*step
                trial=S.State(view,candidate)
                if trial.report()["maximum_actual_inequality_violation"]>cfg["actual_geometry_tolerance"]:
                    attempts.append(dict(scale=factor,work_geometry_feasible=False));continue
                C,D,a=model.split(candidate);F=W+basis.eval(C);Y=Q+basis.eval(D)
                whole=JointRotationalMetric(F,Y,radial,a,weights);mr=whole.diagnostics()
                goodmap,cr,qbad=chart(whole,faces,model.baseline_sphere_area,cfg)
                before=fullreport["maximum_absolute_log_eigenvalue"]
                decrease=mr["maximum_absolute_log_eigenvalue"]<before-cfg["minimum_peak_log_decrease"]*factor
                noregression=mr["relative_error_to_actual_radial_target"]<=fullreport["relative_error_to_actual_radial_target"]*(1+1e-10)+1e-12
                row=dict(scale=factor,full_peak_log_decreasing=bool(decrease),
                    full_relative_peak_nonincreasing=bool(noregression),full_sphere_chart_feasible=bool(goodmap),
                    full_log_peak=mr["maximum_absolute_log_eigenvalue"],
                    full_relative_peak=mr["relative_error_to_actual_radial_target"],
                    full_area_log_objective=mr["objective"],chart=cr)
                attempts.append(row)
                if not (decrease and noregression and goodmap):
                    if not (decrease and noregression):
                        error=np.max(abs(whole.common.loge),axis=1)
                        extra.extend(np.argsort(error)[-cfg["maximum_new_active_points"]:].tolist())
                        extra.extend(np.argsort(np.max(abs(whole.common.ce-1),axis=1))[-cfg["maximum_new_active_points"]:].tolist())
                    extra.extend(qbad[:cfg["maximum_new_active_points"]].tolist())
                    continue
                # Only an actual whole-metric improvement reaches this costlier
                # complete physical check. No nearby or averaged metric can
                # bypass either acceptance gate.
                geo,bad,_=S.full_finite_geometry(F,Y,model.baseline_sphere_area,cfg)
                row["full_physical_geometry"]=geo
                if geo["maximum_actual_inequality_violation"]>cfg["actual_geometry_tolerance"]:
                    extra.extend(bad.tolist());continue
                z=candidate;view=view_of(model,ids);state=S.State(view,z)
                allF=F;allY=Y;fullmetric=whole;fullreport=mr;fullchart=cr;full=geo
                accepted+=1;used=factor;break
            except (ArithmeticError,np.linalg.LinAlgError,ValueError,FloatingPointError) as error:
                attempts.append(dict(scale=factor,error=repr(error)))
        rec=dict(outer=outer,accepted_new_physical_steps=accepted,accepted_scale=used,
            trust=trust,actual_unscaled_changes=changes,linear_solve=info,trials=attempts,
            full_metric=fullreport,full_geometry=full,full_chart=fullchart)
        history.append(rec);checkpoint("accepted" if used is not None else "not accepted")
        S.emit("ACTUAL_FULL_LOG_CONE_JOINT_UPDATE",rec)
        if used is None:
            new=np.setdiff1d(np.asarray(extra,int),ids)[:cfg["maximum_new_work_points"]]
            if len(new):
                ids=np.unique(np.r_[ids,new]);view=view_of(model,ids);state=S.State(view,z)
                rec["new_actual_work_points"]=new.tolist();checkpoint("added actual full-field obstructions")
                continue
            stop="No checked full-spectrum and full-geometry step in this finite direction";break
    C,D,a=model.split(z)
    np.savez_compressed(out/"complete-actual-log-cone-physical-and-spherical-six-jets.npz",
        physical_six=allF,raw_coordinate_six=allY,coordinate_six=fullmetric.Q,
        original_physical_six=W,original_coordinate_six=Q,mask_six=mask,faces=faces,
        source_chart_transform=saved["source_chart_transform"],full_material_area_weights=weights,
        physical_coefficients=C,coordinate_coefficients=D,radial_coefficients=a,
        basis_orbit_centers=orbits,basis_radius=radius,period=period)
    result=dict(seconds=time.perf_counter()-began,accepted_new_physical_steps=accepted,stop=stop,
        original=initial,final_full_metric=fullreport,final_full_geometry=full,final_full_chart=fullchart,
        final_hot_material_sites=hotspot_report(fullmetric,allF),
        continuous_reach_certified_for_changed_shape=False,common_metric_proved=False,
        metric_parameters_not_frozen=True,completion_claimed=False)
    S.save(out/"summary.json",result);S.emit("ACTUAL_FULL_LOG_CONE_JOINT_RESULT",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
