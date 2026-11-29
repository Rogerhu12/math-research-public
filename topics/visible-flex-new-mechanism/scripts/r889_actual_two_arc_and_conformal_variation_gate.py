"""Certify the two protected-material comparisons using the actual four R880 budgets."""
from fractions import Fraction as Q
from r860_enclosed_material_metric_and_hard_traces import exppoint,sqrtI
from r889_protected_radius_and_full_material_design import T,JOIN,START,WIDTH,MATERIAL


def protected_family(report):
    a=report['actual'];tags={'analytic_turn_antipodes','common_actual_and_analytic_nodes',
                            'fixed_radius','hard_outer_circle'}
    if (report['kind']!='completed' or report['new_paid']!=578 or report['next'] is not None
        or report['error'] is not None or len(a['source_inputs'])!=4 or len(a['distinct_materials'])!=2
        or set(a['reference_curvature_bounds'])!=tags
        or not all(set(row['budgets'])==tags and all(q['strict_rejection'] for q in row['budgets'].values())
                   for row in a['distinct_materials'].values())):
        raise ValueError('the actual four original rejection budgets are missing')
    M={k:Q(v) for k,v in a['reference_curvature_bounds'].items()}
    if min(M.values())<Q(250,17) or min(M.values())*JOIN<=Q(355,226):
        raise ArithmeticError('a positive latitude could lie in a tested hemisphere')
    r_end=T+JOIN/(1+T*T)
    curvature_floor=4*r_end/(1+r_end*r_end)**3-Q(2,5)
    slope_floor=(1+3*T*T)/(1+T*T)-Q(2,5)*JOIN
    point=Q(1,50);r_point=T+point/(1+T*T)
    lower_D=T*(1+T*T);upper_D=r_point*(1+r_point*r_point)
    slope_deriv_ceiling=4*T/(1+T*T)**3-Q(2,5)
    rho_hi=T*exppoint(point/lower_D)[1]
    k_hi=(upper_D/T)**2*sqrtI(slope_deriv_ceiling/lower_D)[1]
    if not (point>=START+WIDTH and point<JOIN and curvature_floor>Q(28,100) and
            slope_floor>1 and rho_hi<Q(764,1000) and Q(2)-k_hi>Q(1,2)):
        raise ArithmeticError('protected negative curvature or conformal variation margin unresolved')
    return dict(material=MATERIAL,old_rejected_materials=sorted(a['distinct_materials']),
              all_retained_operands=report['identity'],curvature_budgets={k:str(v) for k,v in M.items()},
              negative_band_length=str(JOIN),lower_D_s=str(slope_floor),lower_D_ss=str(curvature_floor),
              later_M_times_length_lower=str(min(M.values())*JOIN),half_pi_upper='355/226',
              true_conformal_radius_upper_at_one_fiftieth=str(rho_hi),actual_k_upper_at_one_fiftieth=str(k_hi),
              total_variation_lower=str(2-k_hi),inner_k='2',exact_family_gate=True,
              original_normalized_columns_used=0,valid_for_all_real_protected_designs=True,
              continuous_physical_shell_certified=False)
