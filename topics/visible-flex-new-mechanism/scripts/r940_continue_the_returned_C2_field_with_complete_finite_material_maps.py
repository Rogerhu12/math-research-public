"""Continue one returned physical C2 disk with genuine finite material maps.

No physical coefficient, true waist, diameter or normal changes. Every
accepted target is evaluated as an actual composed C2 function on the
same retained material points, plus resolved support layers of each new
map. A finite descent is not a continuous common-metric certificate.
"""
from pathlib import Path
import json,sys,time
import numpy as np
import coupled_disk_metric as D
import disk_material_chart as C
import finite_material_maps as K

P=D.P
emit,save=P.emit,P.save

PARAMETER="latest-actual-C2-disks-with-composed-material-maps-and-one-radial-metric.npz"
WHOLE="complete-actual-C2-disks-with-composed-material-maps-and-one-radial-metric.npz"

def same_scalar(actual,expected,tolerance,name):
    error=abs(float(actual)-float(expected))
    if error>tolerance*max(1.,abs(float(expected))):
        raise ArithmeticError(("The exact returned parent changed",name,error))

class ActualPointBank:
    def __init__(self,model,z):
        self.model=model;self.z=np.zeros(0,complex);self.W=np.zeros((0,6,3))
        self.local_geometry_score=np.zeros(0);self.add(z)
    def add(self,z):
        z=np.asarray(z,complex).reshape(-1)
        if not np.all(np.isfinite(z)) or np.max(abs(z),initial=0)>1+5e-14:
            raise ArithmeticError("An actual material check point leaves the disk")
        fresh=np.setdiff1d(np.unique(z),self.z,assume_unique=False)
        if not len(fresh):return 0
        W=self.model.carrier.evaluate(fresh)
        N=self.model.carrier.outward_sign*P.unit(np.cross(W[:,1],W[:,2]))
        curvature,eigen=P.intrinsic_geometry(W,N)
        center=W[:,0]-self.model.r*N
        projection=np.zeros_like(center)
        projection[:,1]=np.clip(center[:,1],-self.model.cfg["capsule_half_length"],self.model.cfg["capsule_half_length"])
        support=P.dot(center-projection,N)
        score=np.maximum.reduce((self.model.r*np.max(abs(curvature),axis=1)-1,
            (2*np.linalg.norm(W[:,0],axis=1)-self.model.d)/self.model.d,
            (2*np.linalg.norm(center,axis=1)+2*self.model.r-self.model.d)/self.model.d,
            (self.model.cfg["support_floor"]-support)/self.model.r))
        self.z=np.r_[self.z,fresh];self.W=np.concatenate((self.W,W))
        self.local_geometry_score=np.r_[self.local_geometry_score,score]
        return len(fresh)

def price(model,bank):
    target=C.target_fields(model,bank.z)
    relative=C.actual_relative_gram(bank.W,target)
    chart=model.material_chart.finite_report(bank.z,target["Q"])
    peak=relative["pointwise_log_peak"]
    report=dict(actual_material_stations=len(bank.z),
        maximum_absolute_log_gram_error=float(peak.max()),
        maximum_relative_gram_error=float(relative["pointwise_relative_gram_peak"].max()),
        minimum_relative_gram_eigenvalue=float(relative["eigenvalues"].min()),
        maximum_relative_gram_eigenvalue=float(relative["eigenvalues"].max()),
        minimum_chart_jacobian=chart["minimum_material_jacobian_determinant"],
        maximum_chart_radius=chart["maximum_material_image_radius"],
        actual_compact_maps=len(model.material_chart.maps),
        newly_priced_physical_local_geometry_violation=max(0.,float(bank.local_geometry_score.max())),
        all_physical_fields_are_the_identical_returned_parent=True,
        continuous_metric_or_reach_certificate=False)
    return dict(report=report,peak=peak,target=target,relative=relative)

def valid_chart(report,cfg):
    return (report["minimum_chart_jacobian"]>=cfg["minimum_material_chart_jacobian"]
        and report["maximum_chart_radius"]<=1+cfg["material_chart_domain_roundoff"])

def canonical(z):
    z=np.asarray(z,complex).reshape(-1)
    x=abs(z.real);y=abs(z.imag)
    x[x<1e-14]=0.;y[y<1e-14]=0.
    return np.unique(x+1j*y)

def choose_contacts(bank,priced,hard_radius,count,separation):
    order=np.argsort(priced["peak"])[::-1]
    chosen=[];best=float(priced["peak"].max())
    for i in order:
        if priced["peak"][i]<.65*best and len(chosen)>=min(4,count):break
        c=canonical([bank.z[i]])[0]
        if abs(c)>=hard_radius-2e-6:continue
        if any(abs(c-old)<separation for old in chosen):continue
        chosen.append(c)
        if len(chosen)>=count:break
    return np.asarray(chosen,complex)

def support_points(maps,radial_levels,angles):
    all_points=[]
    a=(np.arange(angles)+.371)*(2*np.pi/angles)
    for mapping in maps:
        # The exact center, core boundary, transition and outer boundary
        # all belong to this function, rather than a lattice interpolant.
        u=np.linspace(0.,1.,radial_levels)
        radii=mapping.radius*np.exp(-mapping.width*u)
        radii=np.r_[0.,radii,.5*radii[-1]]
        point=mapping.center[0]+1j*mapping.center[1]+radii[:,None]*np.exp(1j*a)[None,:]
        all_points.append(point.ravel())
    return np.unique(np.concatenate(all_points)) if all_points else np.zeros(0,complex)

def audit_true_map_and_chart(model,old_chart,new_chart,centers,maps,strength,cfg):
    model.material_chart=old_chart
    W=model.carrier.evaluate(centers)
    old_target=C.target_fields(model,centers)
    old_eigen=C.actual_relative_gram(W,old_target)["eigenvalues"]
    model.material_chart=new_chart
    new_eigen=C.actual_relative_gram(W,C.target_fields(model,centers))["eigenvalues"]
    algebra=float(np.max(abs(np.log(new_eigen)-(1-strength)*np.log(old_eigen))))
    if algebra>cfg["material_map_center_identity_tolerance"]:
        raise ArithmeticError(("A finite contact contraction has the wrong actual metric",algebra))
    mapping=maps[0]
    angle=np.array([.37,1.19,2.41,3.08,4.31,5.67])
    radii=mapping.radius*np.exp(-mapping.width*np.array([.13,.29,.47,.61,.79,.91]))
    points=mapping.center[0]+1j*mapping.center[1]+radii*np.exp(1j*angle)
    exact=new_chart.six(points);audits=[]
    for ratio in (3e-4,1e-4,3e-5):
        h=ratio*mapping.radius
        dx=(new_chart.six(points+h)-new_chart.six(points-h))/(2*h)
        dy=(new_chart.six(points+1j*h)-new_chart.six(points-1j*h))/(2*h)
        errors=[]
        for actual,expected in ((dx[:,0],exact[:,1]),(dy[:,0],exact[:,2]),
            (dx[:,1],exact[:,3]),(dy[:,1],exact[:,4]),
            (dx[:,2],exact[:,4]),(dy[:,2],exact[:,5])):
            errors.append(float(np.max(abs(actual-expected)/np.maximum(1.,abs(expected)))))
        audits.append(dict(step=h,maximum_actual_composed_two_jet_error=max(errors)))
    if min(x["maximum_actual_composed_two_jet_error"] for x in audits)>cfg["material_map_two_jet_tolerance"]:
        raise ArithmeticError(("Actual composed map derivatives failed",audits))
    # An unrelated coefficient direction also uses the full new chain.
    vector=np.sin(np.arange(new_chart.size)+.413)*1e-5
    analytic=new_chart.direction_six(points,vector)
    before=new_chart.coefficients.copy();inc=new_chart.coefficient_increment(vector)
    try:
        new_chart.coefficients=before+inc
        plus=new_chart.six(points)
        new_chart.coefficients=before-inc
        minus=new_chart.six(points)
    finally:new_chart.coefficients=before
    err=float(np.max(abs((plus-minus)/2-analytic)/np.maximum(1.,abs(analytic))))
    if err>cfg["material_map_coefficient_direction_tolerance"]:
        raise ArithmeticError(("Actual composed chart coefficient direction failed",err))
    report=dict(center_exact_finite_log_contraction_error=algebra,
        complete_composed_two_jet_finite_differences=audits,
        complete_composed_coefficient_direction_error=err,
        new_maps_are_global_disk_diffeomorphisms=True,
        physical_six_jets_unchanged=True,old_PDE_or_cone_replayed=False)
    return report

def export(model,original,full,bank,work,accepted,history,out,initial,cfg):
    current=price(model,bank)
    hot=np.argsort(current["peak"])[-cfg["material_saved_hot_points"]:]
    geom=np.argsort(bank.local_geometry_score)[-cfg["material_saved_geometry_hot_points"]:]
    work=P.canonical_points(np.r_[work,bank.z[hot],bank.z[geom]])
    values=dict(original)
    full_target=C.target_fields(model,model.z)
    encoded=json.dumps([m.saved() for m in model.material_chart.maps],separators=(",",":"),allow_nan=False)
    values.update(working_disk_points=work,
        radial_log_density_coefficients=model.radial.coefficients,
        material_chart_coefficients=model.material_chart.base.coefficients,
        material_chart_cells=model.material_chart.base.cells,
        material_map_composition_json=np.asarray(encoded),
        requires_exact_material_map_composition_restoration=True,
        material_metric_check_points=bank.z,
        material_only_steps_accepted=accepted,
        prior_material_only_steps=int(original.get("material_only_steps_accepted",0)),
        total_material_only_steps=int(original.get("total_material_only_steps",0))+accepted,
        original_physical_joint_count_not_incremented_by_a_material_only_step=True,
        full_north_disk_log_density=full_target["h"],
        full_north_disk_material_chart_six=full_target["Q"],
        full_north_disk_pulled_back_common_metric=full_target["target"])
    np.savez_compressed(out/PARAMETER,**values)
    np.savez_compressed(out/WHOLE,**values,z=model.z,north_six=full["W"],
        south_six=full["W"]*np.array([1.,-1.,1.]),all_world_positions=full["X"],
        all_outward_normals=full["N"],finite_samples_are_not_a_continuous_reach_certificate=True,
        common_metric_not_yet_frozen=True)
    np.savez_compressed(out/"new-actual-material-metric-and-physical-hotpoints.npz",
        metric_points=bank.z[hot],metric_log_peak=current["peak"][hot],
        physical_points=bank.z[geom],physical_local_geometry_score=bank.local_geometry_score[geom])
    summary=dict(initial=initial,final=current["report"],material_only_steps=accepted,
        total_joint_steps=int(original["total_joint_steps"]),
        total_geometry_steps=int(original["total_geometry_steps"]),
        actual_material_maps=len(model.material_chart.maps),
        original_physical_geometry=full["report"],
        complete_material_chart_continuously_certified=bool(model.base_material_chart_certified),
        continuous_chart_proof_is_base_coefficient_certificate_plus_all_saved_global_map_proofs=True,
        original_physical_geometry_and_all_pair_rows_unchanged=True,
        all_original_finite_physical_gates_rechecked_at_restoration=True,
        all_original_metric_and_working_points_retained=True,
        new_nonlocal_geometry_not_certified_from_new_local_points=True,
        retained_contact_pairs=len(model.retained_ball_pair_keys),
        working_stations=len(work),actual_material_check_stations=len(bank.z),
        new_physical_steps=0,new_old_parent_PDE_solves=0,new_physical_cones=0,
        common_metric_not_yet_frozen=True,continuous_global_reach_certified=False,
        completion_claimed=False)
    save(out/"latest-material-only-summary.json",summary)
    save(out/"actual-material-only-trials.json",history)
    return summary,work

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True);cfg=dict(cfg)
    path=next(root.rglob(cfg["parent_member"]))
    with np.load(path) as saved:original={k:np.array(saved[k]) for k in saved.files}
    if int(original["total_joint_steps"])!=cfg["expected_prior_joint_steps"]:
        raise ArithmeticError("The returned material parent count changed")
    if not np.array_equal(original["waist_parameters"],np.asarray(cfg["waist_parameters"])):
        raise ArithmeticError("The true returned waist changed")
    same_scalar(original["diameter_bound"],cfg["diameter_bound"],cfg["parent_geometry_restore_tolerance"],"D")
    cfg["_retained_radial_snapshot"]=str(path)
    model=P.DiskModel(root,cfg);model.physical_size=model.size
    model.prior_joint_steps=int(original["total_joint_steps"]);model.native_out=out
    D.restore_remembered_contacts(model,path,cfg)
    if len(model.retained_ball_pair_keys)!=cfg["expected_retained_contact_pairs"]:
        raise ArithmeticError("A returned actual contact was lost")
    full=model.complete()
    for name,value in cfg["expected_parent_geometry"].items():
        same_scalar(full["report"][name],value,cfg["parent_geometry_restore_tolerance"],name)
    if full["report"]["maximum_actual_dimensionless_geometry_violation"]>cfg["actual_geometry_tolerance"] or full["report"]["nonpositive_actual_disk_faces"]:
        raise ArithmeticError(("The exact physical parent failed its original gate",full["report"]))
    base_certificate=json.loads((root/cfg["material_base_certificate_member"]).read_text())
    if not cfg["material_base_certificate_verified_for_exact_upstream"]:
        raise ArithmeticError("The base certificate was not tied to the actual parameter bytes")
    model.base_material_chart_certified=bool(base_certificate["full_disk_C2_diffeomorphism_certified"])
    model.radial=D.RadialMetric(model,full,cfg)
    base=C.C2DiskMaterialChart(model,int(original["material_chart_cells"]),original["material_chart_coefficients"])
    old_maps=json.loads(str(original["material_map_composition_json"])) if "material_map_composition_json" in original else []
    model.material_chart=K.ComposedDiskChart(base,[K.CompactDiskMap.restore(x) for x in old_maps])
    original_check=C.actual_relative_gram(full["W"],C.target_fields(model,model.z))
    same_scalar(original_check["pointwise_log_peak"].max(),cfg["expected_parent_log_peak"],
        cfg["parent_geometry_restore_tolerance"],"complete original pulled-back log peak")
    work=P.canonical_points(model.retained_working_disk_points)
    if len(work)<cfg["expected_retained_working_stations"]:
        raise ArithmeticError("A true original working point was lost")
    bank=ActualPointBank(model,np.r_[model.z,work,original.get("material_metric_check_points",np.zeros(0,complex))])
    initial=price(model,bank)["report"]
    hard_radius=float(np.nextafter(np.exp(-model.carrier.sigma*model.carrier.extension),0.))
    emit("ACTUAL_COMPOSED_DISK_MATERIAL_INITIAL",
        original_joint_steps=model.prior_joint_steps,protected_collar_radius=hard_radius,**initial)
    physical_before=model.field.coefficients.copy()
    waist_before=model.waist_parameters.copy();diameter_before=model.d
    accepted=0;history=[];stop="Configured finite material-step count reached"
    final,work=export(model,original,full,bank,work,accepted,history,out,initial,cfg)
    for outer in range(cfg["material_outer_iterations"]):
        if time.perf_counter()-began>cfg["material_seconds_budget"]:
            stop="Native budget; the complete actual material composition is retained";break
        baseline=price(model,bank);old_chart=model.material_chart;old_density=model.radial.coefficients.copy()
        changed=False
        fit,report=K.radial_minimax_on_actual_points(model,bank.W,bank.z,
            cfg["radial_coefficient_step_trust"],cfg["material_radial_raw_tolerance"])
        record=dict(outer=outer,kind="exact fixed-chart radial minimax",linear_program=report,accepted=False)
        if fit is not None:
            model.radial.coefficients=fit
            trial=price(model,bank)
            good=valid_chart(trial["report"],cfg) and trial["report"]["maximum_absolute_log_gram_error"]<baseline["report"]["maximum_absolute_log_gram_error"]-cfg["material_minimum_decrease"]
            record.update(before=baseline["report"],after=trial["report"],accepted=bool(good))
            if good:accepted+=1;changed=True;baseline=trial;old_density=fit.copy()
            else:model.radial.coefficients=old_density
        history.append(record);emit("ACTUAL_COMPOSED_DISK_MATERIAL_TRIAL",**record)
        if changed:
            final,work=export(model,original,full,bank,work,accepted,history,out,initial,cfg)
        if baseline["report"]["maximum_absolute_log_gram_error"]<cfg["joint_construction_goal"]:
            stop="Finite target reached; continuous metric and fixed-input refinement still required";break
        map_accepted=False
        for level in cfg["material_contact_levels"]:
            if time.perf_counter()-began>cfg["material_seconds_budget"]:break
            centers=choose_contacts(bank,baseline,hard_radius,int(level["contacts"]),float(level["separation"]))
            if not len(centers):continue
            W=model.carrier.evaluate(centers)
            H=C.target_fields(model,centers)["target"]
            G=W[:,1:3]@W[:,1:3].swapaxes(1,2)
            for strength in cfg["material_map_strengths"]:
                if time.perf_counter()-began>cfg["material_seconds_budget"]:break
                model.material_chart=old_chart;model.radial.coefficients=old_density.copy()
                maps,map_reports=K.reflected_contraction_maps(
                    np.column_stack((centers.real,centers.imag)),G,H,strength,
                    level["maximum_radius"],hard_radius)
                if not maps:continue
                if len(old_chart.maps)+len(maps)>cfg["material_maximum_maps"]:
                    stop="Retained map-count budget; change the next input instead of discarding maps";break
                candidate=old_chart.prepended(maps)
                rec=dict(outer=outer,kind="actual finite metric contraction",
                    contacts=len(centers),new_full_orbit_maps=len(maps),strength=float(strength),
                    map_reports=map_reports,accepted=False)
                try:
                    used_centers=np.asarray([z for z,r in zip(centers,map_reports) if r["used"]],complex)
                    audit=audit_true_map_and_chart(model,old_chart,candidate,used_centers,maps,strength,cfg)
                    rec["new_actual_map_audit"]=audit
                    bank.add(support_points(maps,cfg["material_support_radial_levels"],cfg["material_support_angles"]))
                    model.material_chart=old_chart;model.radial.coefficients=old_density.copy()
                    before=price(model,bank)
                    model.material_chart=candidate
                    fit,lp=K.radial_minimax_on_actual_points(model,bank.W,bank.z,
                        cfg["radial_coefficient_step_trust"],cfg["material_radial_raw_tolerance"])
                    rec["radial_minimax"]=lp
                    if fit is not None:model.radial.coefficients=fit
                    trial=price(model,bank)
                    good=valid_chart(trial["report"],cfg) and trial["report"]["maximum_absolute_log_gram_error"]<before["report"]["maximum_absolute_log_gram_error"]-cfg["material_minimum_decrease"]
                    if good:
                        # New transition layers can contain a sharper peak.
                        # Price both the unchanged old target and candidate
                        # on the same additional, offset support points.
                        added=bank.add(support_points(maps,cfg["material_support_refined_radial_levels"],cfg["material_support_refined_angles"]))
                        model.material_chart=old_chart;model.radial.coefficients=old_density.copy()
                        before=price(model,bank)
                        model.material_chart=candidate
                        fit,lp=K.radial_minimax_on_actual_points(model,bank.W,bank.z,
                            cfg["radial_coefficient_step_trust"],cfg["material_radial_raw_tolerance"])
                        if fit is not None:model.radial.coefficients=fit
                        trial=price(model,bank)
                        good=valid_chart(trial["report"],cfg) and trial["report"]["maximum_absolute_log_gram_error"]<before["report"]["maximum_absolute_log_gram_error"]-cfg["material_minimum_decrease"]
                        rec.update(additional_resolved_transition_points=added,refined_radial_minimax=lp)
                    rec.update(before=before["report"],after=trial["report"],accepted=bool(good),
                        both_actual_targets_priced_on_identical_complete_retained_points=True)
                    if good:
                        accepted+=1;map_accepted=True;changed=True
                        old_chart=candidate;old_density=model.radial.coefficients.copy()
                except (ArithmeticError,ValueError,np.linalg.LinAlgError,FloatingPointError) as error:
                    rec["error"]=repr(error)
                history.append(rec);emit("ACTUAL_COMPOSED_DISK_MATERIAL_TRIAL",**rec)
                model.material_chart=old_chart;model.radial.coefficients=old_density.copy()
                baseline=price(model,bank)
                if map_accepted:break
            if map_accepted:break
        if not np.array_equal(model.field.coefficients,physical_before) or not np.array_equal(model.waist_parameters,waist_before) or model.d!=diameter_before:
            raise ArithmeticError("A material-only update changed the physical parent")
        final,work=export(model,original,full,bank,work,accepted,history,out,initial,cfg)
        if not changed:
            stop="No resolved strict finite material decrease; preserve all failed contacts for a changed physical or material input";break
    final,work=export(model,original,full,bank,work,accepted,history,out,initial,cfg)
    final.update(seconds=time.perf_counter()-began,stop=stop,
        physical_coefficients_and_waist_and_diameter_preserved_bitwise=True,
        compact_map_base_inverse_certificate_run=cfg["material_base_certificate_native_run"])
    save(out/"summary.json",final);emit("ACTUAL_COMPOSED_DISK_MATERIAL_RESULT",**final)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
