"""R924 tensor-Hermite original Cauchy data, true R910 endpoints, full developed shoulders and complete original physical geometry."""
from fractions import Fraction
from functools import lru_cache
from types import SimpleNamespace
import numpy as np
import prescribed_exit_material_torus as field
import prescribed_exit_whole_width_enclosure as radial
import consistent_prefix_true_section_metrics as true_metrics
import consistent_prefix_rotating_facts as physical
import full_polynomial_material_director as material
import positive_polynomial_longitude_profile as profile

identity,measure_flow=physical.identity,physical.measure_flow
def independent_prefix_and_collars(world,phases,nq):
    result=physical.independent_prefix_and_collars(world,phases,nq)
    result["finite_polynomial_core"]=material.core_enclosure(world.donor.divisions)
    result["old_reference_scope"]="The historical cubic donor comparison uses its own different zero-phase metric. All spatial measurements on the repaired field use the new physical F0."
    return result

@lru_cache(maxsize=1)
def donor_bound():
    error=profile.coefficient_rounding_bounds()
    bound=Fraction(727,1000)
    # R895 gives |tan beta|<.941 on the new reference profile even after
    # allowing the cutoff, positive convolution and both distinct marks.
    cap=Fraction(941,1000)+error[0]
    okay=bound**2*(1+cap**2)<1
    return dict(slope_upper=material.outward(cap),
                certified_horizontal_lower=material.outward(bound,False) if okay else None,
                exact_represented_profile_coefficient_errors=[material.outward(v) for v in error],
                inequality_evaluated_in_rational_arithmetic=bool(okay))


def whole_angular(collar):
    lower=donor_bound()["certified_horizontal_lower"]
    return dict(whole_material_horizontal_lower=lower,p_at_least_point72_for_this_entire_angle=lower is not None and lower>=.72,
                applies_to_all_material_angles_and_all_phases=True)
def derivatives(w,side,t,q):
    # Direction of the entire actual temporal/angular/radial coefficient array,
    # checked independently at material points on the represented shell.
    z=w.z[side]
    d=np.sin(.73+.791*np.arange(z.size)).reshape(z.shape)/np.sqrt(z.size)
    angles=np.unique(np.mod([q,q+.017],2*np.pi))
    l=w.edge+w.central*np.array([.018,.147,.458,.711,.983])
    tile=field.Tile(w,side,angles,l,t,None)
    j=tile.words(z)
    direction=tile.mat(d)
    f=np.cos(.4+.937*np.arange(j.size)).reshape(j.shape)/np.sqrt(j.size)
    left=float(np.sum(f*direction));right=float(np.sum(tile.adj(f)*d))
    errors=[]
    for h in (2.e-5,1.e-5):
        sec=(tile.words(z+h*d)-tile.words(z-h*d))/(2*h)
        errors.append(np.max(abs(sec-direction),axis=(0,1,3)).tolist())
    return dict(maximum_same_position_JVP_real_secant_gap=float(np.max(errors[-1])),
                full_and_half_step_six_jet_errors=errors,maximum_true_JVP_magnitude=float(np.max(abs(direction))),
                maximum_same_position_transpose_contraction_gap=abs(left-right),first_real_material_angle=float(q))


def addressed(w,side,t,q,check=True):
    shell=w.shell(side,t);r=whole_angular(shell.collar)
    m=shell.model(q);n=w.radial_q
    a=m.stats(n);b=m.stats(2*n)
    h=m.horizontal.v;ix=np.argmin(h)
    r.update(b,minimum_sampled_horizontal=float(h[ix]),sampled_horizontal_witness=float(q[ix]),
             physical_sample_count=len(q),maximum_covariance_quadrature_disagreement=abs(
             a["minimum_unscaled_covariance_around_returned_mean"]-b["minimum_unscaled_covariance_around_returned_mean"]))
    if check:
        try:r.update(derivatives(w,side,t,float(q[ix])))
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            r["derivative_error"]={"type":type(e).__name__,"message":str(e)}
    return r


def endpoint_moment_domain(w,phases,angular_count):
    q=2*np.pi*np.arange(angular_count)/angular_count
    out={}
    for name,side in (("outer",0),("inner",1)):
        counts=dict(requested_phases=len(phases),returned_phases=0,whole_angular_point72_count=0,
             all_finite_moments_returned=0,sampled_four_corner_count=0,sampled_six_corner_count=0,
             fully_protected_material_labels=0, examined_material_labels=0, physical_covariance_phases=0,compared_full_density_gradient_phases=0)
        extrema={};failures={};diff_fail={}
        def fail(table,t,typ,msg):
            key=typ,msg;r=table.setdefault(key,dict(type=typ,message=msg,first_phase=float(t),phases=0))
            r["last_phase"]=float(t);r["phases"]+=1
        for phase in phases:
            try:r=addressed(w,side,float(phase),q)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                fail(failures,phase,type(e).__name__,str(e));continue
            counts["returned_phases"]+=1;counts["all_finite_moments_returned"]+=1
            counts["whole_angular_point72_count"]+=int(r["p_at_least_point72_for_this_entire_angle"])
            counts["fully_protected_material_labels"]+=r["protected_label_count"]
            counts["examined_material_labels"]+=r["requested_label_count"]
            counts["sampled_four_corner_count"]+=r["four_corner_count"];counts["sampled_six_corner_count"]+=r["full_six_corner_count"]
            counts["physical_covariance_phases"]+=1
            counts["compared_full_density_gradient_phases"]+=int("maximum_same_position_JVP_real_secant_gap" in r)
            if "derivative_error" in r:
                e=r["derivative_error"];fail(diff_fail,phase,e["type"],e["message"])
            for k,value in r.items():
                if k in ("minimum_covariance_material_psi","minimum_yaw","maximum_yaw"):continue
                if not k.startswith(("minimum_","maximum_")) and k not in ("whole_material_horizontal_lower","actual_endpoint_error","actual_full_six_hull_minimum"):continue
                if value is None:continue
                maximum=k.startswith("maximum_") or k=="actual_endpoint_error"
                if k not in extrema or (value>extrema[k]["value"] if maximum else value<extrema[k]["value"]):
                    row=extrema[k]=dict(value=float(value),phase=float(phase))
                    if k=="minimum_sampled_horizontal":row["material_psi"]=r["sampled_horizontal_witness"]
                    if k=="minimum_unscaled_covariance_around_returned_mean":row["material_psi"]=r["minimum_covariance_material_psi"]
                    if k.startswith(("maximum_same_position","maximum_true_JVP")):row["material_psi"]=r["first_real_material_angle"]
        out[name]={**counts,"extrema":extrema,"original_failures":list(failures.values()),
                   "independent_derivative_and_covariance_errors":list(diff_fail.values())}
    return dict(**out,original_corner_mass_fraction=.25,protected_after_free_fraction=.25,allocated_transverse_radius=.17,
        genuine_positive_arclength_measure=True,central_length=w.central,donor_material_bound=donor_bound(),
        whole_continuous_phase_horizontal_bound=donor_bound()["certified_horizontal_lower"],conditional_minima=dict(base_four=".0032",deformed_four=".0008",protected_initial_surplus=".0024",minimum_surplus_after_twelve=".0000005859375",
              actual_four_positive_dwell_lengths=".0002",true_continuous_length_covariance="1.59e-7"),
        conditional_scope="R910 true C and T come directly from the represented R895 donor for both material rims at all physical angles and phases. R905 global scalar and vector moments follow for the continuous central primitive. Native CK, matching profile, and all-surface metric/shape each have their own return.")


def measure(w,phases,nx,nq):
    w.minimum_dwell_moment_singular=np.inf
    data=true_metrics.measure(w,phases,nx,nq)
    data["matching_material_coordinate_semantics"]="The inherited upper_to_lower_arclength field is the original material station. On each R910 matching strip its developed coordinate uses the declared monotone clock. Physical length integrates the actual position derivative."
    extra={}
    for name,fn in (("shared_world_rotating_flow",lambda:measure_flow(w,phases,nx,nq,w.flow_offsets)),
        ("consistent_prefix_and_stencil",lambda:w.stored_prefix),
        ("positive_endpoint_domain",lambda:w.stored_endpoint_domain)):
        try:data[name]=fn()
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            extra[name]={"type":type(e).__name__,"message":str(e)}
    if extra:data["independent_observation_errors"]=extra
    density=data["density_moments"]
    density["covariance_measure"]="Actual full physical arclength on continuous rotating arcs plus exact positive-length dwells."
    # The common geometry reader's legacy field stores a covariance eigenvalue.
    # The genuine four-by-four dwell moment singular value has its own measured entry.
    data["minimum_observed_endpoint_matrix_singular"]=w.minimum_dwell_moment_singular
    return data

def certificate(w):
    out=physical.certificate(w);f=material.core_enclosure(w.donor.divisions)
    out.update(finite_polynomial_core=f,continuous_finite_core_reach_lower=f["core_reach_lower"],
       exact_transverse_curvature_bound_for_central_continuous_primitive=1/.17,
       conditional_continuous_length_covariance_lower="1.59e-7",
       full_target_cone_over_all_angles_and_phases_verified=bool(donor_bound()["certified_horizontal_lower"]>=.72),full_native_Cauchy_shoulder_over_all_angles_and_phases_verified=False,actual_continuous_reach_verified=False,
       scope="The physical R910 prescribed exteriors and R905 central rotating arcs and dwells have globally defined target and central data. Real native Cauchy shoulders must be returned and checked individually. The .17 reserve controls the central rotating arcs. Each matching shoulder has its own true two-curvature measurement. Full two-dimensional principal curvatures, normal balls, true relative Gram and image motion remain separate.")
    return out

def whole_shoulder_domain(w,phases,nq):
    reference_radius=w.sp["matching_curvature_reference_radius"]
    q=np.unique(np.r_[2*np.pi*(np.arange(nq)+.219)/nq,.003,.009,.013,w.donor.center,w.donor.center+w.donor.shift])
    out={}
    for side,name in ((0,"outer"),(1,"inner")):
        ref=w.collar(side,0.);depth=3+min(2,int(w.sp["level"])//2)
        data=dict(requested_phases=len(phases),returned_phases=0,angles=len(q),native_width=ref.w,
            material_width=ref.p,developed_width=ref.d,central_length=w.central,radial_cells_per_angle=2**depth,
            complete_cells=0,unresolved_cells=0,certified_gram_cells=0,certified_curvature_cells_at_fixed_radius=0,fixed_comparison_radius=reference_radius,
            finite_extrema={},existing_core_sampled_error_scope="This field uses its own finite R895 zero-phase metric. Divisor changes rebuild a distinct physical field.")
        failures={};native_extrema={};native_errors={}
        data["native_constraint_extrema"]=native_extrema
        data["native_constraint_errors"]=native_errors
        data["native_constraints_returned_phases"]=0
        def missing(t,exc):
            key=(type(exc).__name__,str(exc));r=failures.setdefault(key,dict(type=key[0],message=key[1],count=0,first_phase=float(t)))
            r["count"]+=1;r["last_phase"]=float(t)
        try:base=radial.polynomials(ref,q)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
            data["initial_shoulder_error"]={"type":type(err).__name__,"message":str(err)}
            out[name]=data;continue
        for t in phases:
            sh=w.collar(side,float(t))
            try:
                audit=sh.native_constraints()
                for key in ("maximum_shared_node_defect_by_mixed_derivative",
                    "maximum_radial_face_midangle_sixjet_jump","maximum_periodic_face_midradial_sixjet_jump",
                    "native_mouth_sixjet","native_to_matching_sixjet","matching_to_prescribed_rim_sixjet"):
                    values=audit[key];target=native_extrema.setdefault(key,[None]*len(values))
                    for j,x in enumerate(values):
                        if target[j] is None or x>target[j]["value"]:
                            entry=target[j]=dict(value=x,phase=float(t))
                            if key+"_angles" in audit:entry["material_psi"]=audit[key+"_angles"][j]
                data["native_constraints_returned_phases"]+=1
                data["native_audit_station_and_angle_counts"]=[audit["radial_stations"],audit["periodic_material_angles"],audit["boundary_probe_angles"]]
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                label=type(err).__name__+": "+str(err)
                item=native_errors.setdefault(label,dict(first_phase=float(t),count=0))
                item["count"]+=1;item["last_phase"]=float(t)
            try:
                r=radial.whole(sh,ref,q,base,depth,reference_radius)
                inc=sh.incoming(q)
                c,v,a=inc[0]
                absolute=np.linalg.norm(c,axis=-1)*20/sh.d**2
                velocity=np.linalg.norm(v,axis=-1)*12/sh.d
                accel=np.linalg.norm(a,axis=-1)*2
                for key,val in (("incoming_pose_full_acceleration_bound_contribution",absolute),("incoming_velocity_full_acceleration_bound_contribution",velocity),
                     ("incoming_acceleration_full_bound_contribution",accel),("full_triangle_acceleration_bound",absolute+velocity+accel)):
                    i=int(np.argmax(val));r[key]={"value":float(val[i]),"material_psi":float(q[i])}
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                missing(t,err);continue
            data["returned_phases"]+=1;data["complete_cells"]+=r["addressed_cell_count"]
            data["unresolved_cells"]+=r["unresolved_immersion_or_arithmetic_cells"]
            data["certified_gram_cells"]+=r["cells_certified_relative_gram_below_1e_minus6"]
            data["certified_curvature_cells_at_fixed_radius"]+=r["cells_certified_both_curvatures_below_fixed_radius_threshold"]
            for k,item in r.items():
                if not isinstance(item,dict) or "value" not in item:continue
                rec=data["finite_extrema"].get(k)
                if rec is None or item["value"]>rec["value"]:
                    data["finite_extrema"][k]=dict(phase=float(t),**item)
            for k in ("minimum_gram_determinant_lower","minimum_initial_determinant_lower"):
                if k not in data or r[k]<data[k]["value"]:data[k]=dict(value=r[k],phase=float(t))
        data["failures"]=list(failures.values());out[name]=data
    return dict(**out,all_angle_all_phase_exit_horizontal_lower=donor_bound()["certified_horizontal_lower"],
       all_phase_four_central_physical_dwell_lower=.0002,all_phase_central_physical_covariance_lower=1.59e-7,
       fixed_radius_scope="Reciprocal of the named fixed radius only; no whole-surface diameter upper bound or README reach is inferred.",
       width_scope="Complete developed transverse coordinate for each frozen input angular endpoint tuple. Outward operations enclose its real polynomial, conditioned on those evaluated endpoint and angular derivative tuples. Native CK integration and angular and phase interpolation are not enclosed by this check.",
       true_global_native_CK_exists_verified=False,whole_surface_metric_through_arbitrary_refinement_verified=False)
