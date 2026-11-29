"""Endpoint cone measurements on the actual finite CK geometry, including a whole-angular bound at each returned time."""
from fractions import Fraction
from functools import lru_cache
from types import SimpleNamespace
import numpy as np
import protected_anchor_material_torus as field
import reserved_five_arc_endpoint_cone as cone
import protected_anchor_moment_density as weight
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


def high(x):return np.nextafter(x,np.inf)
def low(x):return np.nextafter(x,-np.inf)

def whole_angular(collar):
    ref=donor_bound()["certified_horizontal_lower"]
    spl=collar.elements[-1];coef=spl.c
    # The terminal radial derivative equals sign*u plus this cubic. Bound its
    # three coordinates over every entire material interval of the stored spline.
    # The program's physical radial divisor is knots[1], identical to the one
    # in native_pairs and edge_data. Signed coefficient sums round outwards.
    bot=np.zeros(coef.shape[:2]+(3,));top=bot.copy()
    for i in range(1,6):
        bot=low(bot+low(i*coef[:,:,i,:]));top=high(top+high(i*coef[:,:,i,:]))
    bot=low(bot/collar.knots[1]);top=high(top/collar.knots[1])
    abscoef=high(np.maximum(abs(bot),abs(top)))
    dx=high(np.diff(spl.x))[:,None]
    size=np.zeros_like(abscoef[0])
    for term in abscoef:size=high(high(size*dx)+term)
    square=high(size*size)
    total=high(high(square[:,0]+square[:,1])+square[:,2])
    maximum=float(high(np.sqrt(np.max(total))))
    lower=None if ref is None else float(low(low(ref-maximum)/high(1+maximum)))
    return dict(real_angular_cells=len(dx),maximum_norm_of_CK_velocity_perturbation_upper=maximum,
                whole_material_horizontal_lower=lower,p_at_least_point72_for_this_entire_angle=bool(lower is not None and lower>=.72))

def addressed(world,side,t,q):
    collar=world.collar(side,float(t));current=whole_angular(collar)
    _,T=collar.edge_data(q);T=T[0];z=T[:,2];p=np.sqrt(np.maximum(0,1-z*z))
    H=field.control.H;D=np.stack((-H*z,H*p,0*p),axis=-1)
    mode={"short-gc":"material-harmonics","middle-gc":"moving-harmonics","long-gc":"warped-harmonics"}[world.family]
    previous=field.original.previous
    A=previous.angular(q,t,SimpleNamespace(donor=world.donor,sp=world.sp,family=mode))
    B=previous.temporal(t,world.sp["time_modes"])
    word=np.einsum("rktc,qk,t->qrc",world.z[side],A,B,optimize=True)
    params,base,last,active=cone.safe_words(word[:,:field.control.NC,0],world,D)
    s,w=world.quadrature(world.sp,world.level)
    curve=cone.Trace(params);tangent,_,speed,_,_=curve.eval(s[:,None])
    rb=field.control.radial(s[:,None],world.sp["radial_modes"])
    W=field.original.Beam.evaluate(rb,word[:,field.control.NC:])[...,0]
    current.update(physical_sample_count=len(q),minimum_sampled_horizontal=float(min(p)),
             sampled_horizontal_witness=float(q[np.argmin(p)]),minimum_sampled_four_base_mass=float(np.min(base)),
             minimum_sampled_transformed_four_mass=float(np.min(last)),four_corner_count=int(sum(active)),
             full_six_corner_count=int(sum(~active)),maximum_actual_yaw_motion=float(np.max(abs(params[:,3:]))),
             prescribed_yaw_range=list(world.yaw_range),central_physical_length=world.central,
             actual_yaw_range=[float(min(params[:,0])),float(max(params[:,0]))],
             maximum_edge_unit_error=float(np.max(abs(np.linalg.norm(T,axis=1)-1))))
    if np.any(active):
        native=base[active]
        transformed=last[active]
        current["minimum_retained_mass_ratio"]=float(np.min(transformed/native))
        current["minimum_absolute_mass_above_quarter"]=float(np.min(transformed-cone.RETAINED_FRACTION*native))
    try:
        d=weight.Density(s,w,tangent,W,speed,D,params,world.central,world.theta,active)
        if d.data is not None:
            prefree=d.data["u"]
            current["minimum_broadened_mass_before_free_density"]=float(np.min(prefree))
            current["minimum_broadened_to_transformed_mass_ratio"]=float(np.min(prefree/last[active]))
            current["minimum_final_free_window_coefficient"]=float(np.min(d.data["corner_mass"]))
        if d.data is not None:
            try:
                current.update(weight.anchor_covariance(d,tangent,w,D,curve,world.central,q))
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                current["anchor_covariance_error"]={"type":type(err).__name__,"message":str(err)}
            try:
                current.update(weight.original_word_derivatives(d,s,w,tangent,W,D,params,word[:,:field.control.NC,0],world,q))
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                current["density_gradient_check_error"]={"type":type(err).__name__,"message":str(err)}
        current.update(actual_endpoint_error=d.error,actual_full_six_hull_minimum=float(np.min(d.remaining_margin)),
             minimum_returned_residual_density=float(np.min(d.residual_density)),minimum_broadened_corner_mass=d.minimum_window_mass,
             minimum_actual_broadening=d.minimum_window_scale,minimum_free_positive_fraction=d.minimum_free_fraction,
             minimum_true_residual_covariance_eigenvalue=d.physical_minimum_singular)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
        current["true_density_failure"]={"type":type(err).__name__,"message":str(err)}
    return current

def endpoint_moment_domain(world,phases,angular_count):
    q=np.arange(angular_count)*2*np.pi/angular_count
    out={}
    for name,side in (("outer",0),("inner",1)):
        counts=dict(requested_phases=len(phases),returned_phases=0,whole_angular_point72_count=0,
                all_finite_moments_returned=0,sampled_four_corner_count=0,sampled_six_corner_count=0)
        extrema={};fail={};diagnostic_errors={}
        counts["physical_covariance_phases"]=0
        counts["compared_full_density_gradient_phases"]=0
        def error(t,e):
            key=e["type"],e["message"]
            if key not in fail:fail[key]=dict(first_phase=float(t),last_phase=float(t),phases=0)
            fail[key]["last_phase"]=float(t);fail[key]["phases"]+=1
        for phase in phases:
            try:r=addressed(world,side,float(phase),q)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                error(phase,dict(type=type(exc).__name__,message=str(exc)));continue
            counts["returned_phases"]+=1
            counts["whole_angular_point72_count"]+=int(r["p_at_least_point72_for_this_entire_angle"])
            counts["sampled_four_corner_count"]+=r["four_corner_count"];counts["sampled_six_corner_count"]+=r["full_six_corner_count"]
            if "true_density_failure" in r:error(phase,r["true_density_failure"])
            else:counts["all_finite_moments_returned"]+=1
            counts["physical_covariance_phases"]+=int("minimum_unscaled_covariance_around_returned_mean" in r)
            counts["compared_full_density_gradient_phases"]+=int("maximum_weight_JVP_real_secant_gap" in r)
            for kind in ("anchor_covariance_error","density_gradient_check_error"):
                if kind not in r:continue
                ex=r[kind];key=(kind,ex["type"],ex["message"])
                item=diagnostic_errors.setdefault(key,dict(count=0,first_phase=float(phase)))
                item["count"]+=1;item["last_phase"]=float(phase)
            fields=("whole_material_horizontal_lower","maximum_norm_of_CK_velocity_perturbation_upper",
                "minimum_sampled_horizontal","minimum_sampled_four_base_mass","minimum_sampled_transformed_four_mass",
                "maximum_actual_yaw_motion","maximum_edge_unit_error","actual_endpoint_error","actual_full_six_hull_minimum",
                "minimum_returned_residual_density","minimum_broadened_corner_mass","minimum_actual_broadening",
                "minimum_free_positive_fraction","minimum_true_residual_covariance_eigenvalue",
                "minimum_retained_mass_ratio","minimum_absolute_mass_above_quarter","minimum_broadened_mass_before_free_density",
                "minimum_broadened_to_transformed_mass_ratio","minimum_final_free_window_coefficient",
                "minimum_actual_corner_to_prefree_ratio","minimum_after_free_physical_corner","minimum_true_unnormalized_nodal_anchor_mass",
                "minimum_measured_physical_anchor_scatter","minimum_unscaled_covariance_around_returned_mean",
                "minimum_computed_four_anchor_covariance_lower","minimum_eigenvalue_minus_its_same_point_bound",
                "maximum_physical_residual_mass_error","maximum_physical_residual_true_vector_error",
                "maximum_weight_JVP_real_secant_gap","maximum_weight_JVP_magnitude","maximum_full_waypoint_JVP_real_secant_gap",
                "maximum_full_waypoint_JVP_magnitude","maximum_weight_transpose_contraction_gap")
            for k in fields:
                value=r.get(k)
                if value is None:continue
                largest=k.startswith("maximum_") or k=="actual_endpoint_error"
                if k not in extrema or (value>extrema[k]["value"] if largest else value<extrema[k]["value"]):
                    extrema[k]=dict(value=value,phase=float(phase))
                    if k=="minimum_sampled_horizontal":extrema[k]["material_psi"]=r["sampled_horizontal_witness"]
                    if k=="minimum_unscaled_covariance_around_returned_mean":extrema[k]["material_psi"]=r["minimum_unscaled_covariance_material_psi"]
                    if k=="minimum_computed_four_anchor_covariance_lower":extrema[k]["material_psi"]=r["minimum_anchor_lower_material_psi"]
        out[name]={**counts,"extrema":extrema,"independent_derivative_and_covariance_errors":[dict(kind=k[0],type=k[1],message=k[2],**v) for k,v in diagnostic_errors.items()],"original_failures":[dict(type=k[0],message=k[1],**v) for k,v in fail.items()]}
    return dict(**out,donor_material_bound=donor_bound(),locus="Entire material angle for each explicitly returned physical phase. Values between the reported physical phases require their own CK enclosure.",
            whole_continuous_phase_horizontal_bound=None,allocated_transverse_radius=cone.R,central_length=world.central,
            permitted_theta_interval=list(world.yaw_range),original_corner_mass_fraction=cone.RETAINED_FRACTION,protected_after_free_fraction=1-weight.FREE_SHARE,
            conditional_minima=dict(base_four=".0032",deformed_four=".0008",broadened_four_before_free_density=".0008/3",scaled_six_hull=".000714",postfree_physical_corner="1/15000",true_anchor_nodal_mass="1/75000",unscaled_physical_covariance="1.06e-8"),
            conditional_scope="p>=.72, both yaw parameters bounded by .04 as in R901, central length >=.908, and the physical five-arc data of this run. The continuous-phase hypothesis is unproved. All displayed residuals and numerical failures use the actual finite fields.",uniform_base_if_p_at_least_point72_and_theta_at_most_point04_and_length_at_least_point908=True)

def measure(world,phases,nx,nq):
    out=physical.measure(world,phases,nx,nq)
    result=getattr(world,"stored_endpoint_domain",None)
    out["positive_endpoint_domain"]=endpoint_moment_domain(world,phases,nq) if result is None else result
    return out

def certificate(world):
    note=physical.certificate(world)
    facts=material.core_enclosure(world.donor.divisions)
    note.update(scope="R895 polynomial position, common physical endpoint jets and its own phase-zero metric on the complete two-lip field.",
                finite_polynomial_core=facts,continuous_finite_core_reach_lower=facts["core_reach_lower"],
                new_angular_and_phase_continuum_threshold=None,actual_continuous_reach_verified=False)
    return note
