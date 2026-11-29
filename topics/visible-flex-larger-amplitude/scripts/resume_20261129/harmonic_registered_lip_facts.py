"""Marked-boundary, full-domain and fixed-initial-metric measurements for the registered shell."""
import numpy as np
import consistent_prefix_rotating_facts as physical
from harmonic_lip_material_flow import identity as identity_map

identity=physical.identity
measure_flow=physical.measure_flow

def independent_prefix_and_collars(world, phases, nq):
    return physical.independent_prefix_and_collars(world.base,phases,nq)

def certificate(world):
    report=physical.certificate(world.base)
    report.update(
        scope="Run98 physical C2 shell with a smooth material map of each complete lip and fixed open collars.",
        material_relabeling_scope="For each successfully represented phase, exact rational control bounds make the stored material lift a contraction perturbation of the identity with constant at most 49/50. Its global inverse preserves the entire physical image, the cores, both open collar jets, the physical diameter and reach. The physical shell itself still requires its own embedding, reach and Gram bounds.",
        achieved_three_Gram_verified=None,achieved_whole_reach_verified=None)
    return report

def seam_data(w,r,q,phase):
    piece=r.piece
    stations=np.array([0.,w.harmonic.band*.5,1.-w.harmonic.band*.5,1.])
    x,a=np.meshgrid(stations,q,indexing="ij")
    known=identity_map(x.ravel(),a.ravel());p=r.mapping(x.ravel(),a.ravel())
    dif=[float(np.max(np.abs(t-u))) for t,u in zip(p,known)]
    matched=[]
    for i in (0,1):
        local=np.full_like(q,i)
        lip=w.chart(piece,local,q,phase)
        native=w.base.chart(piece,local,q,phase)
        neighbour=w.chart((piece+2*i-1)%4,1-local,q,phase)
        each=lambda j:np.max(np.linalg.norm(j,axis=-1),axis=0).tolist()
        matched.append(dict(boundary=i,material_radial_station=float(i),
            full_boundary_twojet_to_physical_lip=each(lip-native),
            full_boundary_twojet_to_adjoining_core=each(lip-neighbour)))
    xl=np.linspace(0.,1.,len(q))
    a=w.chart(piece,xl,np.zeros_like(xl),phase)
    b=w.chart(piece,xl,np.full_like(xl,2*np.pi),phase)
    return dict(verified_material_open_collar_in_evaluation=[0.,w.harmonic.band],
        marker_welding_twojet=matched,
        sampled_twojet_period=np.max(np.linalg.norm(a-b,axis=-1),axis=0).tolist(),
        maximum_open_collar_material_position_first_second_identity_errors=dif)

def summarize(world,phases):
    phases=np.asarray(phases)
    records={}
    for label,side in (("outer",0),("inner",1)):
        done=[];failed=[]
        q=world.harmonic.rimq
        for phase in phases:
            try:
                r=world.registration(side,phase)
                seam=seam_data(world,r,q,float(phase))
                facts=dict(r.facts)
                facts["minimum_sampled_material_jacobian"]=float(r.minimum_material_det)
                facts["maximum_material_ode_evaluation_refinement"]=r.maximum_ode_refinement
                done.append(dict(**facts,marked_rim_and_angular_period=seam))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as error:
                failed.append(dict(phase=float(phase),type=type(error).__name__,message=str(error)))
        extrema={}
        def put(key,value,phase,mode):
            if value is None:return
            old=extrema.get(key)
            if old is None or (value>old["value"] if mode=="max" else value<old["value"]):
                extrema[key]=dict(value=float(value),phase=float(phase))
        for f in done:
            t=f["real_phase"]
            for key in ("full_collocation_gram_before_registration","full_collocation_gram_after_registration",
                        "maximum_Gaussian_change_at_same_physical_point"):
                put(key,f[key],t,"max")
            put("minimum_material_jacobian",f["minimum_sampled_material_jacobian"],t,"min")
            put("relative_period_error",abs(f["true_period_reconstruction_energy_ratio"]-1),t,"max")
            put("relative_lower_twist_magnitude",abs(f["relative_lower_boundary_angle"]),t,"max")
            for i,where in enumerate(("x0","x1")):
                put("marked_flux_"+where,f["boundary_flux_profile_difference"][i],t,"max")
                put("marked_angle_"+where,f["both_marked_boundary_angle_profile_difference"][i],t,"max")
            fm=f["frozen_material_map"]
            put("minimum_actual_material_scale",fm["evaluated_material_scale"],t,"min")
            put("maximum_characteristic_second_jet_interpolation_change",fm["maximum_characteristic_second_difference"],t,"max")
            for e in f["actual_registered_regions"]:
                put("registered_"+e["name"]+"_Gram",e["true_initial_gram"],t,"max")
            for e in f["homotopy"]:
                put("minimum_harmonic_chart_jacobian",e["minimum_chart_determinant"],t,"min")
                put("maximum_closed_form_mismatch",e["maximum_closed_form_mismatch"],t,"max")
            green=f["true_curvature_green_reconstruction"]
            for key in ("maximum_fixed_period_signed_curvature_green_potential","maximum_modulus_only_potential_difference",
                        "maximum_actual_boundary_harmonic_extension_difference","maximum_predicted_log_scale_difference"):
                put(key,green[key],t,"max")
            for seam in f["marked_rim_and_angular_period"]["marker_welding_twojet"]:
                put("physical_core_lip_seam_sixjet",max(seam["full_boundary_twojet_to_adjoining_core"]),t,"max")
            put("material_angular_period_sixjet",max(f["marked_rim_and_angular_period"]["sampled_twojet_period"]),t,"max")
        records[label]=dict(requested_phase_count=len(phases),returned_phase_count=len(done),
                comparison_extrema=extrema,certified_continuous_annular_diffeomorphism_count=sum(bool(v["frozen_material_map"]["continuous_material_diffeomorphism_certified"]) for v in done),failures=failed,whole_phase_records=done)
    return dict(regularity="The finite physical surface and its own phase zero are shared with Run96. Compactly supported angular-periodic material flows use their full lifted position, Jacobian and Cartesian Hessian.",
            physical_material_open_collar=world.harmonic.band,evaluation_multiplier=world.material_level,
            outer=records["outer"],inner=records["inner"])

def measure(world,phases,nx,nq):
    report=physical.measure(world,phases,nx,nq)
    cached=getattr(world,"stored_registration",None)
    report["harmonic_two_rim_registration"]=cached if cached is not None else summarize(world,phases)
    return report
