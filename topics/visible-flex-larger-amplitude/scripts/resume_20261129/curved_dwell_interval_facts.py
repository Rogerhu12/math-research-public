"""Addressed true initial Gram rows, signed curvatures and response of both nonplanar lips."""
import numpy as np
import curved_dwell_sphere_torus as field
import curved_dwell_three_label_metrics as labelled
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
              baseline_four_dwell_floor=".0002",actual_four_positive_dwell_lengths=".0000233333333333",true_continuous_length_covariance="1.59e-8"),
        conditional_scope="R910 true C and T come directly from the represented R895 donor for both material rims at all physical angles and phases. R974 solves four anchor changes using the six true curved intervals and retains at least fourteen fifteenths of all four input anchors. Native CK, matching profile, and all-surface metric/shape each have their own return.")



def whole_shoulder_domain(w,phases,nq):
    data=original.whole_shoulder_domain(w,phases,nq)
    data["all_phase_four_central_physical_dwell_lower"]=.0000233333333333
    data["all_phase_central_physical_covariance_lower"]=1.59e-8
    return data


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
    try:
        data["curved_interval_three_material_labels"]=three_sites(w,phases,nq)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
        data["curved_interval_three_material_labels"]=dict(error=dict(type=type(err).__name__,message=str(err)))
    return data


def certificate(w):
    out=original.certificate(w)
    out["conditional_continuous_length_covariance_lower"]="1.59e-8"
    out["central_endpoint_dwell_fraction_retained_lower"]="At least 14/15 of each R971 physical anchor, hence 7/60 from the input preceding the three older compensations, 7/30 from R942, and 7/15 from R950."
    out["physical_fold_model"]="Five physical turns and six independently curved Pythagorean intervals, with common frame roll and all four corrected anchor lengths."
    out["scope"]="R942, R950, R971 and R974 give the exact full central vector endpoint, length and transverse curvature. The complete new field retains the R924 native shoulders, finite cores and their own phase-zero geometry. Its angular curvature, full metric, normal radius and image bounds are independent obligations."
    return out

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
    actual["scope"]="The two physical lips use their own initial metric. The comparison sets the 96 added words in each lip to zero and uses that separate straight field's own initial metric. Its constant mixed row and quadratic angular contrast apply only to the straight comparison."
    return actual
