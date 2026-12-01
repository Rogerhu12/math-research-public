"""Exact coefficient comparison for a C2 integral companion of the initial helical side."""
from fractions import Fraction as Q
from math import factorial
from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import primitive_data,N0

def atan_bounds(x,n):
    s=sum(((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n)),Q(0))
    r=(-1)**n*x**(2*n+1)/(2*n+1)
    return min(s,s+r),max(s,s+r)

def phase(x):
    re=sum(((-1)**k*x**(2*k)/factorial(2*k) for k in range(51)),Q(0))
    im=sum(((-1)**k*x**(2*k+1)/factorial(2*k+1) for k in range(50)),Q(0))
    return re,im

def times_i(a,k):
    x,y=a
    return [(x,y),(-y,x),(-x,-y),(y,-x)][k%4]

def upper(x):
    # Compact outward decimal numerator, with enough resolution for the current input.
    den=10**22
    return Q(-((-x.numerator*den)//x.denominator),den)

def reference_bounds():
    a,b=atan_bounds(Q(1,5),38);c,d=atan_bounds(Q(1,239),13)
    pi0,pi1=16*a-4*d,16*b-4*c
    z0=13*(pi0+pi1)/60;dz=13*(pi1-pi0)/60
    vmax=Q(7,5)
    if not 0<z0-dz<=z0+dz<vmax:raise ArithmeticError('invalid angular bounds')
    rows=[]
    for j,(poly,_) in enumerate(primitive_data(float(N0))[0]):
        val=phase(j*z0)
        phase_error=(j*z0)**101/factorial(101)+j*dz
        if len(poly.coef)!=25:raise ArithmeticError('unexpected helical polynomial')
        effects=[Q(0),Q(0)]
        for k,co in enumerate(poly.coef):
            real,imag=times_i(val,k)
            amp=z0**k/factorial(k)
            diff=(abs(Q.from_float(float(co.real))-amp*real)+
                  abs(Q.from_float(float(co.imag))-amp*imag))
            # The exact reference coefficient is exp(ijz)(iz)^k/k!.
            # On the real z interval its derivative and phase error are bounded separately.
            err=diff+phase_error*amp
            if k:err+=dz*vmax**(k-1)/factorial(k-1)
            effects[0]+=err;effects[1]+=k*err
        rem=2*vmax**25/factorial(25)
        value=effects[0]+rem
        deriv=effects[1]+25*rem
        sewn=2*value+deriv/3
        rows.append(dict(sector=j,raw_speed_error=str(upper(value)),raw_parameter_derivative_error=str(upper(deriv)),
            C1_sewn_speed_error=str(upper(sewn))))
    err=max(Q(r['C1_sewn_speed_error']) for r in rows)
    hmin=1-Q(105,212)
    return dict(sectors=rows,uniform_C1_sewn_speed_error=str(err),
        relative_length_factor_error=str(upper(err/hmin)),
        scope='Exact rational guide with six received dyadic polynomials, sewn at both endpoints by their analytic values and first derivatives. Center is the integral of the sewn tangent and directors are its specified analytic helical reference directors. The first Gram comparison uses the speed field. It does not differentiate native Gauss-Legendre positions.')
