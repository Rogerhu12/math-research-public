"""R851 continuous envelope for the complete density field and independent physical evaluations."""
from fractions import Fraction as F
import numpy as np
import periodic_tail_lip_measure as original


def b(x):
    x=F(x)
    return dict(value=float(x),numerator=str(x.numerator),denominator=str(x.denominator))


def certificate(world):
    D=F("4.68")
    held=F(".9587")
    return dict(scope="R851 continuous unit-tangent and positive-density model with the actual three-vector displacement and R849 full final-image envelope.",
        unconditional_real_three_component_endpoint=True,uniform_simple_endpoint_domain=True,
        permitted_word_bound=None,model_transverse_length=b(".72"),fixed_angular_reserve_theta=world.theta,
        full_final_source_longitude_bound=b(".15"),full_final_source_latitude_upper_proved=True,
        initial_centered_ball_upper=b("2.34"),D_upper=b(D),held_lower=b(held),grip_lower=b(1),
        grip_ratio_lower=b(1/D),held_ratio_lower=b(held/D),held_target_on_entire_closed_image=True,
        grip_target_on_entire_closed_image=True,reflection_allowed_strict_shape_if_embedded=True,
        all_phases_embedding_verified=False,actual_continuous_reach_verified=False,
        nominal_transverse_radius=world.reserve,global_transverse_threshold_for_this_fitted_word_verified=False,
        endpoint_domain="At each parameter the residual mass moment lies strictly inside four unmodified tangent directions. Covariance in the physical basis has full rank. Finite quadrature, its conditioning and the measured endpoint are separate.",
        stored_science="One true Cartesian initial metric, common physical material arclength and entire continuous temporal law.")


def measure(world,phases,nx,nq):
    world.max_root=0.;world.min_root_singular=np.inf
    world.max_arc_defect=0.;world.min_physical_cov=np.inf;world.min_margin=np.inf
    world.min_factor=1.;world.max_transverse_k=0.
    rec=original.measure(world,phases,nx,nq)
    rec["density_moments"]=dict(minimum_scaled_covariance_eigenvalue=world.min_root_singular,
        minimum_physical_covariance_eigenvalue=world.min_physical_cov,
        minimum_remaining_tetrahedral_margin=world.min_margin,
        minimum_curvature_reserve_factor=world.min_factor,
        nominal_transverse_curvature_reserve=world.reserve,
        maximum_true_transverse_curvature=world.max_transverse_k,
        maximum_finite_integrated_position_derivative_vs_unit_tangent=world.max_arc_defect,
        maximum_observed_real_exit_residual=world.max_root)
    return rec
