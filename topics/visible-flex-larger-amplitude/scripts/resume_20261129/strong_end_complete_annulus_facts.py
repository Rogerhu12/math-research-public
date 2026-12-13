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
    return original._check_tile_derivatives(field, w, side, t, q)


def addressed(w,side,t,q,check=True):
    return original._measure_addressed_point(derivatives, whole_angular, w, side, t, q, check)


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
    return original._fit_angular_columns(Fl, Fq, target, columns)


def addressed_gram(w,side,item):
    return original._project_annulus_gram(Jet, field, local_angular_fit, w, side, item)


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
    return original._straight_dwell_reference(SimpleNamespace, dwell_bounds, w, phases, q)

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
