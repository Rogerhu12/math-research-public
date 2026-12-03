"""Upper bounds for the four published material marker profiles and a raw FFT-rotated unit field."""
from math import comb, pi, sqrt
from numpy.polynomial import Polynomial
import numpy as np


def extrema(p,k,tangential=False):
    # d^k/dr^k [v^p(1-v^2)^4] = v^(p-k) P_k(v^2).
    powers=p+2*np.arange(5)
    coeff=np.array([(-1.)**i*comb(4,i) for i in range(5)])
    for j in range(k):
        coeff*=powers-j
    power=p-k-int(tangential)
    P=Polynomial(coeff)
    stationary=power*P+2*Polynomial([0,1])*P.deriv()
    roots=[float(t.real) for t in stationary.roots() if abs(t.imag)<1e-7 and 0<t.real<1]
    x=np.r_[0.,1.,roots]
    vals=x**(power/2)*P(x)
    i=int(np.argmax(abs(vals)))
    return float(abs(vals[i])),float(np.sqrt(x[i]))


def bounds(scale,h,measured=None):
    radius=1.e-9/16
    amp=2.**-17
    rows=[]
    for j in range(1,5):
        p=2+j/5
        obs=[extrema(p,0),extrema(p,1),extrema(p,2),extrema(p,1,True)]
        rows.append(dict(j=j,p=p,max_abs=[x[0] for x in obs],at_r_over_radius=[x[1] for x in obs]))
    # Outward-rounded upper values above all polynomial stationary points.
    M0,M1,M2=.070011,.246357,1.82174
    require=all(r['max_abs'][0]<=M0 and r['max_abs'][1]<=M1 and max(r['max_abs'][2:])<=M2 for r in rows)
    if not require:
        raise ArithmeticError('Marker polynomial extrema exceed the hard upper hull')
    area=2*pi*(scale*1.e-9)**2
    single=[scale*amp*radius**2*M0,amp*radius*M1,amp*M2/scale]
    E,nu=1300.,.38
    cases={}
    for name,factor in [('aligned_direct_versus_direct',2.),('any_angle_256_real_FFT_versus_direct',17.)]:
        height,slope,curv=(factor*x for x in single)
        membrane=.5*(1+(factor-1.)**2)*single[1]**2
        # In this disk unmarked analytic phases are plane graphs. In local polar
        # orthonormal coordinates the graph Hessian has eigenvalues f'' and f'/r.
        # Uniform trig cardinal interpolation has L1 <= sqrt(256) by Parseval/Cauchy.
        # Combine the two graph metrics/curvatures relative to the marked natural chart.
        curvature=curv*(1+128*np.finfo(float).eps)
        em=membrane
        es=em+.5*h*curvature
        um=E*h/(1-nu)*area*em**2/1000
        ub=E*h**3/(12*(1-nu))*area*curvature**2/1000
        rec=dict(height_difference_mm=height,slope_difference=slope,curvature_difference_per_mm=curvature,
            membrane_strain_difference=em,maximum_surface_strain_difference=es,
            standalone_membrane_J=um,standalone_bending_J=ub)
        if measured is not None:
            rec['fraction_of_observed_maximum_surface']=es/max(measured['quadrature_exterior_abs'],measured['quadrature_interior_abs'])
        cases[name]=rec
    return dict(source_model_height=150/scale,mm_per_model=scale,h_mm=h,profiles=rows,
        two_whole_disks_area_upper_mm2=area,unit_height_slope_curvature=single,unit_field_bounds=cases,
        scope='Analytic snapshots of unit displacement amplitude over the planar polar marker support. These are not bounds for arbitrary coefficients, perturbed tilted shells or their local principal strain maxima.')
