"""Addressed true initial Gram rows, signed curvatures and response of both nonplanar lips."""
import numpy as np
import strong_end_affine_shoulder_torus as field
from expanded_annulus_exact_coefficient_bounds import certify
from fractions import Fraction as F
from prescribed_exit_torus_facts import radial
import strong_end_actual_three_label_metrics as labelled
from types import SimpleNamespace
from null_interval_three_site_metric import dwell_bounds
from continuous_dwell_material_jets import Jet
import prescribed_exit_torus_facts as original
import consistent_prefix_true_section_metrics as true_metrics
from prescribed_exit_torus_facts import independent_prefix_and_collars,whole_angular,donor_bound,identity,measure_flow,material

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
              baseline_four_dwell_floor=".0002",actual_four_positive_dwell_lengths=".000020",true_continuous_length_covariance="8.4e-9"),
        conditional_scope="R987 exchanges only the two true axial endpoint lengths; all four anchors are above .000020 and their unscaled physical covariance is above 8.4e-9 on the original protected core domain. The fixed donor and both full affine shoulders are checked independently.")



def whole_shoulder_domain(w,phases,nq):
    q=np.unique(np.r_[2*np.pi*(np.arange(nq)+.219)/nq,.003,.009,.013,w.donor.center,w.donor.center+w.donor.shift])
    result={}
    for side,name in ((0,"outer"),(1,"inner")):
        ref=w.collar(side,0.);depth=3+min(2,int(w.sp["level"])//2)
        base=radial.polynomials(ref,q)
        data=dict(requested_phases=len(phases),returned_phases=0,angles=len(q),complete_cells=0,
                  unresolved_cells=0,certified_gram_cells=0,certified_curvature_cells_at_fixed_radius=0,
                  finite_extrema={},whole_joins={},failures=[])
        for t in phases:
            try:
                shoulder=w.collar(side,float(t))
                part=radial.whole(shoulder,ref,q,base,depth,w.sp["matching_curvature_reference_radius"])
                joins=shoulder.native_constraints()
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                data["failures"].append(dict(phase=float(t),type=type(err).__name__,message=str(err)))
                continue
            for key,value in part.items():
                if isinstance(value,dict) and "value" in value:
                    old=data["finite_extrema"].get(key)
                    if old is None or value["value"]>old["value"]:
                        data["finite_extrema"][key]=dict(phase=float(t),**value)
            for key in ("mouth","radial_clock_start","central_rim"):
                old=data["whole_joins"].setdefault(key,[None]*6)
                for j,value in enumerate(joins[key]["maximum"]):
                    if old[j] is None or value>old[j]["value"]:
                        old[j]=dict(value=value,phase=float(t),q=joins[key]["angle"][j])
            data["returned_phases"]+=1
            for target,source in (("complete_cells","addressed_cell_count"),("unresolved_cells","unresolved_immersion_or_arithmetic_cells"),
                        ("certified_gram_cells","cells_certified_relative_gram_below_1e_minus6"),
                        ("certified_curvature_cells_at_fixed_radius","cells_certified_both_curvatures_below_fixed_radius_threshold")):
                data[target]+=part[source]
        result[name]=data
    try:bound=certify(w.donor.divisions)
    except (ArithmeticError,ValueError) as err:bound=dict(error=dict(type=type(err).__name__,message=str(err)))
    return dict(**result,fixed_director_whole_annulus=bound,all_phase_four_central_physical_dwell_lower=.000020,
                all_phase_central_physical_covariance_lower=8.4e-9,fixed_radius_scope="Finite radial cells use the declared fixed radius. The all-angles statement uses the separate exact polynomial enclosure.")

def local_angular_fit(Fl,Fq,target,columns):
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


def addressed_gram(w,side,item):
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


def measure(w,phases,nx,nq):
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
    data["physical_sections"]["names"]=["upper_affine","upper_radial_clock","actual_central_connector","lower_radial_clock","lower_affine"]
    data["shoulder_model"]="Both full shoulders are the affine continuation of the same actual fixed core, with its original material clock on the widened strip."
    try:
        data["curved_interval_three_material_labels"]=three_sites(w,phases,nq)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
        data["curved_interval_three_material_labels"]=dict(error=dict(type=type(err).__name__,message=str(err)))
    return data


def certificate(w):
    def box(a):
        return dict(value=float(a),numerator=str(a.numerator),denominator=str(a.denominator))
    data=material.core_enclosure(w.donor.divisions)
    bound=certify(w.donor.divisions)
    ref=w.collar(0,0.)
    expanded=F.from_float(ref.w)+F.from_float(ref.d)
    c0=F.from_float(data["periodic_primitive_C0_C1_C2"][0])
    length=F.from_float(w.central)
    diameter=2*(2+expanded+length/2+c0)
    return dict(scope="R987 strong paired ends and four affine continuations on the actual common R991 polynomial director.",
                D_upper=box(diameter),grip_lower=box(1+2*expanded),grip_ratio_lower=box((1+2*expanded)/diameter),
                held_lower=None,held_ratio_lower=None,held_target_on_entire_closed_image=None,
                allocated_transverse_radius=.17,conditional_continuous_length_covariance_lower="8.4e-9",
                central_endpoint_dwell_fraction_retained_lower="6/7 of each pre-strong post-R974 endpoint length",
                finite_polynomial_core=data,all_expanded_annuli=bound,
                diameter_scope="The unit-speed central meridians stay within half their physical length of the midpoint of their endpoints; the fixed skew C0 bound is enclosed independently.",
                actual_continuous_reach_verified=False,all_phases_embedding_verified=False,
                actual_mixed_and_longitudinal_second_form_verified=False)

def straight_comparison(w,phases,q):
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

def three_sites(w,phases,nq):
    q=np.unique(np.r_[2*np.pi*(np.arange(nq)+.17)/nq,.003,.009,.013,
                      3.174972075534185,w.donor.center,w.donor.center+w.donor.shift,
                      [r["psi"] for r in w.sp["additional_actual_material_sites"]],
                      [r["psi"] for r in w.sp["observed_three_material_labels"]]])
    actual=labelled.summarize(w,phases,q)
    try:
        alternative=straight_comparison(w,phases,q)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
        alternative=dict(error=dict(type=type(err).__name__,message=str(err)))
    actual["straight_comparison_same_old_words"]=alternative
    actual["scope"]="The two physical lips use their own initial metric. The comparison removes the six R974 curves and the two further R987 strong end profiles and uses that separate straight field's own initial metric. Its constant mixed row and quadratic angular contrast apply only to the straight comparison."
    return actual
