"""Inspect the registered pressure-36 scale without claiming recovered old floating point arrays.

The original numerical P, lift and eigenvectors are unavailable. The ideal
norm expression, present solve error and missing old arithmetic terms are separated.
Neither is a stationarity decision. All actual linear residuals below belong
to this invocation and are never labelled as old solve measurements.
"""
from hashlib import sha256
import math

import numpy as np
from scipy.linalg import cho_factor, cho_solve, solve_triangular

SCHEMA='q151-H080-pressure36-original-scale-diagnostics-v1'


def require(ok,message):
    if not ok:
        raise ValueError(message)


def raw(value):
    return sha256(np.ascontiguousarray(value).tobytes()).hexdigest()


def gamma(count):
    # eps, rather than eps/2, deliberately overestimates unit roundoff.
    product=int(count)*np.finfo(np.float64).eps
    require(0<=product<1,'Unusable floating point accumulation length')
    return product/(1-product)


def original_constants(reference):
    info=reference['info']
    values=np.asarray(info['native_schur_eigenvalues'],dtype=np.float64)
    require(info['common_native_metric'] is True and values.shape==(36,) and
            np.isfinite(values).all() and np.all(values>0) and
            np.all(values[1:]>=values[:-1]),'Different resolved original pressure metric')
    resolution=float(info['native_resolution'])
    require(math.isfinite(resolution) and resolution>0,'Missing original resolution')
    maximum=resolution/(np.finfo(np.float64).eps*36*32)
    require(maximum>=1,'Different original resolution formula')
    return dict(original_resolution=resolution,
        original_formula='eps*36*32*max(1,norm(small,2),norm(P.T@lift,2))',
        original_lambda_min=float(values[0]),original_lambda_max=float(values[-1]),
        maximum_derived_from_stored_resolution=maximum,original_eigenvalues_raw=raw(values),
        original_spectral_norm_upper=None,
        resolution_interpretation='The stored ratio is not an upper certificate for the unrounded spectral norm.',
        local_length_ideal=1/math.sqrt(float(values[0])),
        coupling_coefficient_ideal=math.sqrt(maximum/float(values[0])),
        no_eigenvalue_ratio_in_resolution=True)


def diagnose(W,H,physical_total,reference,saved_projected=None):
    require(W.shape==(3555,3548) and H.shape==(3555,3555) and
            physical_total.shape==(3606,) and
            all(v.dtype==np.dtype('float64') and np.isfinite(v).all()
                for v in (W,H,physical_total)),'Different original M24 or actual TOTAL arrays')
    require(raw(W)==reference['info']['original_W'] and
            raw(H)==reference['info']['original_H0'],
            'The retained M24 matrices are not the original inputs')
    constants=original_constants(reference)
    n,m,r=3555,3548,36
    gb=physical_total[:n]
    gp=physical_total[n:n+r]
    projected=W.T@gb
    product=H@W
    G=W.T@product
    G=(G+G.T)/2
    require(np.isfinite(G).all(),'Nonfinite actual M24 allowed Gram')
    out=dict(schema=SCHEMA,constants=constants,
        retained_W_raw=raw(W),retained_H0_raw=raw(H),actual_TOTAL_raw=raw(physical_total),
        actual_G_raw=raw(G),actual_base_projection_raw=raw(projected),
        actual_base_projection_inf=float(np.max(np.abs(projected))),
        actual_pressure_physical_l2=float(np.linalg.norm(gp)),
        actual_pressure_physical_inf=float(np.max(np.abs(gp))),
        original_missing_arrays=['P','lift','V','cross','small','local','top'],
        old_linear_solve_residual=None,old_eigenvector_orthogonality_error=None,
        original_36_direct_projection_from_replayed_physical_TOTAL=None,source_bounds_supported=False,
        original_stationarity_criterion=2e-5,original_stationarity_decision=None,
        result_kind='Same-point numerical diagnostics, not original-array recovery or an acceptance decision')
    if saved_projected is not None:
        require(saved_projected.shape==(3599,) and np.isfinite(saved_projected).all(),
                'Different stored original projected TOTAL')
        out['saved_original_projection']=dict(raw=raw(saved_projected),
            base_inf=float(np.max(np.abs(saved_projected[:3548]))),
            pressure_inf=float(np.max(np.abs(saved_projected[3548:3584]))),
            known_twelve_inf=float(np.max(np.abs(saved_projected[3584:3596]))),
            known_three_inf=float(np.max(np.abs(saved_projected[3596:3599]))),
            whole_inf=float(np.max(np.abs(saved_projected))),
            current_base_difference_inf=float(np.max(np.abs(projected-saved_projected[:3548]))))
    # T, eta and delta_C concern the original 36 right hand sides; this
    # observer solves only the different current single force right hand side.
    # Each missing bound remains null; no assumed implementation-specific
    # backward error constants or new numerical acceptance gates are used.
    gamma_top=gamma(r)+gamma(m)+gamma(r)*gamma(m)
    out['required_original_arithmetic']=dict(
        original_evaluation='local=V/sqrt(e); top=-W0@(lift@local); final dot uses 3606 physical entries',
        G_old_positive_lower_bound=None,eta_old_lift_solve=None,
        M_plus_including_norm_and_resolution_roundoff=None,
        delta_C_old_dot_product=None,c_max_actual_local_column_norm=None,
        old_numerical_pressure_upper=None,source_bounds_supported=False,
        gamma_top_36_then_3548=gamma_top,gamma_final_3606=gamma(3606),
        definitions=[
          'h=W0.T@gb, rE_old=norm(G_old^(-1/2) h,2), L=old lift, T=norm(G_old^(1/2) L,2)',
          'E=G_old L-P_old; norm(G_old^(-1/2) E,2)<=eta*T with eta<1',
          'M_plus bounds norm(fl(P_old.T L),2), including norm estimation and resolution roundoff',
          'delta_C bounds norm(fl(P_old.T L)-P_old.T L,2)',
          'T^2 <= M_plus+delta_C+eta*T^2; T <= sqrt((M_plus+delta_C)/(1-eta))',
          'c bounds the norm of an actually stored old local column, including eigenvector, square root and division errors',
          'mu>0 bounds lambda_min(G_old) from below; s=sqrt(36)*T/sqrt(mu); u=norm(abs(W0).T@abs(gb),2)',
          'top and projection rounding <= c*(gamma_top*s*u+gamma_3606*((1+gamma_top)*s*u+norm(gp,2)))',
          'old pressure projection <= c*(norm(gp,2)+T*rE_old)+top and projection rounding'],
        scientific_use='Formula only: unknown historical terms have no numerical substitution')
    try:
        factor=cho_factor(G,lower=True,check_finite=False)
        lower=np.tril(factor[0])
        normalized=solve_triangular(lower,projected,lower=True,check_finite=False)
        z=cho_solve(factor,projected,check_finite=False)
        action=G@z
        residual=projected-action
        current_rE=float(np.linalg.norm(normalized))
        pressure_term=constants['local_length_ideal']*out['actual_pressure_physical_l2']
        coupling_term=constants['coupling_coefficient_ideal']*current_rE
        out['current_gram_solve']=dict(method='Cholesky of this invocation G',
            normalized_rhs_l2=current_rE,solution_raw=raw(z),
            residual_raw=raw(residual),residual_l2=float(np.linalg.norm(residual)),
            residual_inf=float(np.max(np.abs(residual))),
            residual_is_an_old_measurement=False)
        out['ideal_expression']=dict(pressure_term=pressure_term,coupling_term=coupling_term,
            total=pressure_term+coupling_term,
            assumptions=['The old G equals this G','The old lift solves G*lift=P exactly',
                         'The old V columns have unit Euclidean norm',
                         'The old P.T@lift spectral norm does not exceed the ratio inferred from the stored resolution'],
            is_a_verified_bound_for_the_old_numerical_W=False)
    except np.linalg.LinAlgError as error:
        out['current_gram_solve']=dict(available=False,error=str(error))
        return out

    # Bound row sums of |W|.T |H| |W| by matrix-vector operations, not a third
    # dense Gram product. The symmetric-input property is measured explicitly.
    absolute_W=np.abs(W)
    absolute_H=np.abs(H)
    absolute_G=np.abs(G)
    row_W=absolute_W.sum(axis=1)
    f_rows=absolute_W.T@(absolute_H@row_W)
    f_columns=absolute_W.T@(absolute_H.T@row_W)
    absolute_product_bound=float(max(np.max(f_rows),np.max(f_columns)))/(1-gamma(n))**3
    g_n,g_m=gamma(n),gamma(m)
    formation_coefficient=g_n*(2+g_n)+gamma(1)*(1+g_n)**2
    one_formation_error=formation_coefficient*absolute_product_bound
    old_current_formation_difference=2*one_formation_error
    row_sums=absolute_G.sum(axis=1)
    gershgorin=float(np.min(np.diag(G)-(row_sums-np.abs(np.diag(G)))))
    summation_margin=2*g_m*float(np.max(row_sums))
    mu_current=gershgorin-summation_margin
    mu_old=mu_current-old_current_formation_difference
    out['gram_roundoff_diagnostics']=dict(
        floating_point_model='Finite binary64 operations with no overflow or harmful underflow; conservative gamma uses eps',
        H_symmetry_inf=float(np.max(np.abs(H-H.T))),absolute_product_row_bound=absolute_product_bound,
        one_Gram_formation_error_estimate=one_formation_error,
        old_to_current_Gram_difference_estimate=old_current_formation_difference,
        gershgorin_lower=gershgorin,row_sum_roundoff_margin=summation_margin,
        current_lower_estimate=mu_current,old_lower_estimate=mu_old,
        full_spectrum_computed=False,old_Gram_bytes_recovered=False)
    if not all(math.isfinite(v) for v in (absolute_product_bound,mu_current,mu_old)) or mu_old<=0:
        out['conditional_roundoff_model']=dict(available=False,
            reason='The inexpensive current Gram lower estimate does not resolve the perturbation')
        return out

    weighted_force=absolute_W.T@np.abs(gb)
    h_error=g_n*float(np.linalg.norm(weighted_force))/(1-g_n)
    absolute_action=absolute_G@np.abs(z)
    q=float(z@action)
    q_error=g_m*(2+g_m)*float(np.abs(z)@absolute_action)
    residual_error=h_error+g_m*float(np.linalg.norm(absolute_action)) \
                   +gamma(1)*float(np.linalg.norm(np.abs(projected)+np.abs(action)))
    rE_current_upper=math.sqrt(max(0.,q+q_error)) \
                     +(float(np.linalg.norm(residual))+residual_error)/math.sqrt(mu_current)
    transfer=1/math.sqrt(1-old_current_formation_difference/mu_current)
    rE_old_model=rE_current_upper*transfer
    out['conditional_roundoff_model']=dict(
        available=True,source_bounds_supported=False,
        assumptions=['Both versions use the stated binary64 Gram operation sequence',
                     'No overflow, harmful underflow, or nonstandard arithmetic is present',
                     'Nominal gamma estimates are finite-precision diagnostics, not interval enclosures'],
        current_projection_roundoff_estimate=h_error,current_quadratic_estimate=q,
        current_quadratic_roundoff_estimate=q_error,current_residual_roundoff_estimate=residual_error,
        weighted_force_norm_model=float(np.linalg.norm(weighted_force))/(1-g_n),
        rE_current_upper_estimate=rE_current_upper,
        rE_old_upper_under_formation_model=rE_old_model,
        old_lift_residual_measured=False,old_pressure_upper=None,
        original_stationarity_decision=None)
    return out
