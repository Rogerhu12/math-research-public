"""Retain the actual angular chart factor in continuous metric bounds.

On a constant chart rho=1-e*cos(2*psi), expand rho^-2 as a finite
Laurent polynomial and pay the complete analytic tail.  All coefficients
are rational combinations of the fixed binary64 e.  This changes only
the bound, never the Cartesian map or its reference metric.
"""
from fractions import Fraction as Q
import numpy as np
from interval_prefix_metric import rational_float,pmul

def inverse_chart_square(e,degree=96):
    e=Q(e);x=abs(e)
    assert x<1 and degree>=0
    powers={0:Q(1)}
    coefficients={}
    for n in range(degree+1):
        for k,v in powers.items():
            coefficients[k]=coefficients.get(k,Q(0))+(n+1)*v
        if n<degree:
            nxt={}
            for k,v in powers.items():
                for j in (k-1,k+1):
                    nxt[j]=nxt.get(j,Q(0))+v*e/2
            powers=nxt
    coeff=np.empty((2,1,2*degree+1))
    for k in range(-degree,degree+1):
        coeff[:,0,k+degree]=rational_float(coefficients.get(k,Q(0)))
    tail=x**(degree+1)*((degree+2)-(degree+1)*x)/(1-x)**2
    # The complete finite value at angle zero is independently identical
    # to the exact scalar Taylor partial sum, including negative e.
    assert sum(coefficients.values())==sum((n+1)*e**n for n in range(degree+1))
    return (coeff[0],coeff[1]),tail

def weighted_numerators(A,B,C,e,degree=96):
    weight,tail=inverse_chart_square(e,degree)
    return tuple(pmul(p,weight) for p in (A,B,C)),tail
