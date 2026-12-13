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
    return _check_tile_derivatives(field, w, side, t, q)


def addressed(w,side,t,q,check=True):
    return _measure_addressed_point(derivatives, whole_angular, w, side, t, q, check)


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


# Dwell models share these measurements. The caller supplies its own physical
# field, angle fit and comparison functions at the time of evaluation.
def _check_tile_derivatives(field, w,side,t,q):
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


def _measure_addressed_point(derivatives, whole_angular, w,side,t,q,check=True):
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


def _fit_angular_columns(Fl,Fq,target,columns):
    """Free physical slopes at this one material site, holding position and tangent fixed."""
    B=np.asarray(columns,dtype=float).T
    a=Fl@B
    c=float(target[0,1]-Fl@Fq)
    _,sv,vh=np.linalg.svd(a[None,:],full_matrices=True)
    nonzero=bool(sv[0]>64*np.finfo(float).eps*max(1.,np.linalg.norm(B)))
    if not nonzero and abs(c)>64*np.finfo(float).eps*max(1.,abs(target[0,1])):
        return dict(mixed_constraint_resolved=False,singular_values_of_mixed_row=sv.tolist())
    initial=(a*c/(a@a)) if nonzero else np.zeros(B.shape[1])
    ker=vh[1:].T if nonzero else vh.T
    H=B@ker
    z,_,rank,singular=np.linalg.lstsq(H,-(Fq+B@initial),rcond=None)
    slopes=initial+ker@z
    qq=Fq+B@slopes
    minimum=float(qq@qq)
    return dict(mixed_constraint_resolved=True,mixed_residual=float(Fl@qq-target[0,1]),
                minimum_angular_squared_norm=minimum,target_initial_angular_squared_norm=float(target[1,1]),
                target_minus_minimum=float(target[1,1]-minimum),required_free_slope_at_minimum=slopes.tolist(),
                remaining_position_rank=int(rank),remaining_position_singular_values=singular.tolist(),
                local_angular_squared_norm_unbounded_above=bool(rank))


def _measure_three_sites(addressed_gram, original, three_sites, w,phases,nx,nq):
    data=original.measure(w,phases,nx,nq)
    addr={}
    for side,name in enumerate(("outer","inner")):
        row=data["physical_sections"]["worst_operator"][side][2]
        try:
            addr[name]=addressed_gram(w,side,row)
            addr[name]["componentwise_section_maxima"]=data["physical_sections"]["maxima"][side][2]
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
            addr[name]=dict(original_address=row,error=dict(type=type(e).__name__,message=str(e)))
    data["central_nonplanar_gram_addresses"]=addr
    try:
        data["straight_interval_three_site_bounds"]=three_sites(w,phases,nq)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
        data["straight_interval_three_site_bounds"]=dict(error=dict(type=type(err).__name__,message=str(err)))
    return data


def _compare_dwell_sites(dwell_bounds, w,phases,nq):
    q=np.unique(np.r_[2*np.pi*(np.arange(nq)+.17)/nq,.003,.009,.013,
                3.174972075534185,w.donor.center,w.donor.center+w.donor.shift,
                [r["psi"] for r in w.sp["additional_actual_material_sites"]]])
    out={}
    for side,name in ((0,"outer"),(1,"inner")):
        report=dict(requested_phases=len(phases),returned_phases=0,angles=len(q),
                    evaluated_dwell_longitudes=0,zero_width=0,
                    positive_but_three_distinct_labels_unrepresentable=0,worst={},errors=[])
        out[name]=report
        try:
            base=w.shell(side,0.).model(q)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            report["initial_error"]=dict(type=type(e).__name__,message=str(e))
            continue
        for t in phases:
            try:
                data=dwell_bounds(w,side,q,float(t),base)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                report["errors"].append(dict(phase=float(t),type=type(e).__name__,message=str(e)))
                continue
            report["returned_phases"]+=1
            for key in ("evaluated_dwell_longitudes","zero_width","positive_but_three_distinct_labels_unrepresentable"):
                report[key]+=data[key]
            for key,row in data["worst"].items():
                old=report["worst"].get(key)
                if old is None or row["value"]>old["value"]:
                    report["worst"][key]=row
    return out


def _project_annulus_gram(Jet, field, local_angular_fit, w,side,item):
    chart=side*2+1
    x=np.asarray([item["material_x"]-chart])
    q=np.asarray([item["psi"]])
    alpha=item["phase"]
    same=w.chart(chart,x,q,alpha).reshape(6,3)
    base=w.chart(chart,x,q,0.).reshape(6,3)
    F=same[1:3]
    B=base[1:3]
    gram=F@F.T
    gram0=B@B.T
    lower=np.linalg.cholesky(gram0)
    fac=np.linalg.solve(lower,gram-gram0)
    relative=np.linalg.solve(lower,fac.T).T
    roots=np.linalg.eigvalsh(relative)
    N=np.cross(F[0],F[1])
    area=np.linalg.norm(N)
    if not area>0:
        raise ArithmeticError("singular physical field at reported central Gram maximum")
    N=N/area
    second=same[3:]@N
    signed_clock=field.control.clock(x if side==0 else 1-x)[1][0]*(1 if side==0 else -1)
    material_F=np.stack((F[0]/signed_clock,F[1]))
    material_B=np.stack((B[0]/signed_clock,B[1]))
    g_material=material_F@material_F.T
    g0_material=material_B@material_B.T
    physical_difference=g_material-g0_material
    ll=float(item["upper_to_lower_arclength"])
    shell=w.shell(side,alpha)
    model=shell.model(q)
    local=ll-w.edge
    n=next((j for j,(s,_,m,_,_) in enumerate(model.segments) if local<float((s+m).v[0])),10)
    start,_,mass,arc,_=model.segments[n]
    diagnostics={"endpoint_dwell_ratios":[float(a.v[0]) for a in model.end_ratios],
                 "R950_actual_four_moment_fibre":model.fibre_at(0),
                 "R950_two_true_dwell_slope_directions":model.arclength_site_response(0,local)}
    response=diagnostics["R950_two_true_dwell_slope_directions"]["R971_common_rotation_and_two_physical_lengths"]
    columns=response["actual_physical_response_columns"]
    diagnostics["two_length_slope_local_angular_fit"]=local_angular_fit(*material_F,g0_material,columns[:2])
    diagnostics["two_lengths_and_roll_local_angular_fit"]=local_angular_fit(*material_F,g0_material,columns)
    if n%2:
        v,inverse_error=arc.inverse_lift_clock(Jet(np.array([local]))-start,np.array([0]))
        at=np.array([0])
        diagnostics.update(
            normalized_new_turn_parameter=float(v.v[0]),actual_added_word_scale=float(arc.gamma.v[0]),
            old_word_scale=float(arc.beta.v[0]),squared_slope_room=float(arc.squared_room.v[0]),
            signed_cross_integral=float(arc.cross_integral.v[0]),added_squared_integral=float(arc.added_square.v[0]),
            four_scale_denominator_terms=[float(a[0]) for a in arc.response_terms],
            signed_total_out_of_plane_height=float((2*arc.c*arc.J(v,at)).v[0]),
            material_inverse_residual=inverse_error)
    else:
        at=np.array([0]);s=arc.scale.v[0]
        diagnostics["R974_curved_interval"]=dict(actual_integral_B=float(arc.B.v[0]),
            direction_retention=float(arc.k.v[0]),true_length=float(mass.v[0]),
            normalized_inverse=(float(arc.normalized_inverse(np.array([(local-start.v[0])/s]),at)[0]) if s>0 else None),
            transverse_curvature_bound=float(arc.analytic_curvature_bound.v[0]))
    return dict(**item,symmetric_response_at_this_material_site=diagnostics,original_physical_interval=n,segment_kind="turn" if n%2 else "curved_dwell",
           turn_or_dwell_index=n//2,material_distance_from_segment_start=local-float(start.v[0]),
           segment_length=float(mass.v[0]),initial_gram_xx_xq_qq=[float(gram0[0,0]),float(gram0[0,1]),float(gram0[1,1])],
           signed_gram_change_xx_xq_qq=[float(gram[0,0]-gram0[0,0]),float(gram[0,1]-gram0[0,1]),float(gram[1,1]-gram0[1,1])],
           signed_physical_gram_change_ll_lq_qq=[float(physical_difference[0,0]),float(physical_difference[0,1]),float(physical_difference[1,1])],
           signed_own_initial_orthonormal_change=[float(relative[0,0]),float(relative[0,1]),float(relative[1,1])],
           signed_relative_eigenvalues=roots.tolist(),signed_coordinate_second_form=second.tolist(),
           coordinate_scope="xx,xq,qq above are evaluated in true chart x,psi; upper_to_lower_arclength is the actual lip material label")


def _straight_dwell_reference(SimpleNamespace, dwell_bounds, w,phases,q):
    actual=w
    def shell(side,t):
        parent=actual.shell(side,t)
        return SimpleNamespace(model=lambda angle:parent.model(angle).straight)
    w=SimpleNamespace(shell=shell,edge=actual.edge)
    out={}
    for side,name in ((0,"outer"),(1,"inner")):
        report=dict(requested_phases=len(phases),returned_phases=0,angles=len(q),
                    evaluated_dwell_longitudes=0,zero_width=0,
                    positive_but_three_distinct_labels_unrepresentable=0,worst={},errors=[])
        out[name]=report
        try:
            base=w.shell(side,0.).model(q)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            report["initial_error"]=dict(type=type(e).__name__,message=str(e))
            continue
        for t in phases:
            try:
                data=dwell_bounds(w,side,q,float(t),base)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                report["errors"].append(dict(phase=float(t),type=type(e).__name__,message=str(e)))
                continue
            report["returned_phases"]+=1
            for key in ("evaluated_dwell_longitudes","zero_width","positive_but_three_distinct_labels_unrepresentable"):
                report[key]+=data[key]
            for key,row in data["worst"].items():
                old=report["worst"].get(key)
                if old is None or row["value"]>old["value"]:
                    report["worst"][key]=row
    return out


def _measure_tail_gram(addressed_gram, original, w,phases,nx,nq):
    data=original.measure(w,phases,nx,nq)
    addr={}
    for side,name in enumerate(("outer","inner")):
        row=data["physical_sections"]["worst_operator"][side][2]
        try:
            addr[name]=addressed_gram(w,side,row)
            addr[name]["componentwise_section_maxima"]=data["physical_sections"]["maxima"][side][2]
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
            addr[name]=dict(original_address=row,error=dict(type=type(e).__name__,message=str(e)))
    data["central_nonplanar_gram_addresses"]=addr
    return data
