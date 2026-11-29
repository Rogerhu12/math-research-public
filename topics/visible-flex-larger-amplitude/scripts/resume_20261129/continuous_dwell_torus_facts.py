"""Endpoint cone measurements on the actual finite CK geometry, including a whole-angular bound at each returned time."""
from fractions import Fraction
from functools import lru_cache
from types import SimpleNamespace
import numpy as np
import continuous_dwell_material_torus as field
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
             physical_covariance_phases=0,compared_full_density_gradient_phases=0)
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
        whole_continuous_phase_horizontal_bound=None,conditional_minima=dict(base_four=".0032",deformed_four=".0008",
              actual_four_positive_dwell_lengths=".0002",true_continuous_length_covariance="1.59e-7"),
        conditional_scope="R905 requires whole actual p at least .72, theta at most .04, and central length at least .908. A finite set of enclosed angles at individual times does not enclose all times. Direct normal chords, metric and curvature of the whole torus are separate measurements.")


def measure(w,phases,nx,nq):
    w.minimum_dwell_moment_singular=np.inf
    data=true_metrics.measure(w,phases,nx,nq)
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
       full_cauchy_cone_over_all_phases_verified=False,actual_continuous_reach_verified=False,
       scope="The physical R905 rotating arcs and dwells are integrated continuously and jointly with two actual Cartesian Cauchy collars. The reserve controls their transverse curvature. Full two-dimensional principal curvatures, normal balls, true relative Gram and image motion remain separate.")
    return out
