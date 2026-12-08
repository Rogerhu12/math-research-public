"""Refine the actual cubic cardinal chart without solving a fitting problem.

All subdivision sums are evaluated as exact rational numbers before one
conversion to binary64. The saved coefficient error bounds that final
conversion over the entire domain by positivity of the cardinal basis.
"""
from fractions import Fraction
import math
import numpy as np
from flint import arb,ctx
from bernstein_control_tools import float_above

def weights(index):
    j=index//2
    if index%2==0:return ((j,Fraction(1,2)),(j+1,Fraction(1,2)))
    return ((j,Fraction(1,8)),(j+1,Fraction(3,4)),(j+2,Fraction(1,8)))

def refine_coefficients(coefficients,cells,precision=192):
    cells=int(cells);side=cells+3
    array=np.asarray(coefficients,dtype=float)
    if cells<=0 or cells&(cells-1) or array.shape!=(side*side,2) or not np.isfinite(array).all():
        raise ArithmeticError("The declared actual dyadic chart coefficients did not restore")
    old=array.reshape(side,side,2)
    rational=np.empty(old.shape,dtype=object)
    for index in np.ndindex(old.shape):rational[index]=Fraction.from_float(float(old[index]))
    fine_cells=2*cells;fine_side=fine_cells+3
    fine=np.empty((fine_side,fine_side,2),dtype=float)
    max_error_squared=Fraction(0)
    for i in range(fine_side):
        for j in range(fine_side):
            error_squared=Fraction(0)
            for k in range(2):
                exact=sum((wi*wj*rational[a,b,k]
                    for a,wi in weights(i) for b,wj in weights(j)),Fraction(0))
                rounded=float(exact);fine[i,j,k]=rounded
                error=Fraction.from_float(rounded)-exact
                error_squared+=error*error
            max_error_squared=max(max_error_squared,error_squared)
    previous=ctx.prec;ctx.prec=max(previous,int(precision))
    try:
        e=(arb(max_error_squared.numerator)/arb(max_error_squared.denominator)).sqrt()
        value=float_above(e)
        first=float_above(arb(2).sqrt()*fine_cells*e)
        second=float_above(2*fine_cells*fine_cells*e)
    finally:ctx.prec=previous
    report=dict(old_chart_cells=cells,new_chart_cells=fine_cells,
        old_coefficient_count=old.shape[0]*old.shape[1]*2,
        new_coefficient_count=fine_side*fine_side*2,
        dyadic_even_weights=[1,1],dyadic_even_denominator=2,
        dyadic_odd_weights=[1,6,1],dyadic_odd_denominator=8,
        all_tensor_subdivision_sums_computed_as_exact_rationals=True,
        exact_arithmetic_subdivision_preserves_the_entire_old_cardinal_function=True,
        final_binary_rounding_is_the_only_representation_change=True,
        maximum_cardinal_vector_coefficient_rounding_error_upper=value,
        whole_raw_displacement_value_error_upper=value,
        whole_raw_displacement_first_operator_error_upper=first,
        whole_raw_displacement_second_operator_error_upper=second,
        cutoff_product_derivatives_are_separate_from_these_raw_cardinal_bounds=True,
        no_least_squares_fit_or_old_PDE_or_old_physical_step=True)
    return fine.reshape(-1,2),report
