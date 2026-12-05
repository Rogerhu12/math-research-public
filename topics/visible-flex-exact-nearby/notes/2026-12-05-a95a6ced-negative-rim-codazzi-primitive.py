"""Uniform true-primitive cost from the zeroth-order conservative Codazzi law."""
import math
import numpy as np

def primitive_cost(rows,header,nu,maximum_scaled_error):
    M,J,N,d=map(int,header[:4]);dt=abs(header[4])*(1+3e-12)
    if list(rows[:,0].astype(int))!=list(range(J)):raise ValueError('incomplete primitive input')
    # The supplied nu encloses the true weight. Subtract .002 to cover both
    # one-sided dyadic states at every restart using the .001 bootstrap.
    v=np.asarray(nu,dtype=np.longdouble)-.002
    if min(v)<=0:raise ArithmeticError('primitive denominator')
    up=lambda x:np.abs(x)*(1+5e-12)+1e-280
    e=up(maximum_scaled_error)
    a2=1.323
    n0,n,A=rows[:,1],rows[:,2],rows[:,5]
    hu=rows[:,14];ru,rv=rows[:,8],rows[:,11]
    ju,jv=rows[:,22],rows[:,25]
    cut=J//2
    integrand=np.zeros(J,dtype=np.longdouble)
    early=A*((2*hu+n*e)*n/v+n*n+hu**2/v**2)
    ratio=np.full(J,2.,dtype=np.longdouble)
    positive=n0>0
    ratio[positive]=np.minimum(2.,up(A[positive]/n0[positive]))
    late=A*(2*hu+e)/v+A*n+ratio*(hu/v)**2
    integrand[:cut]=early[:cut];integrand[cut:]=late[cut:]
    radial=up(2*a2*dt*e*np.sum(integrand,dtype=np.longdouble))
    residual=up(math.pi/2*a2*dt*np.sum((ru+hu/v*rv)/v,dtype=np.longdouble))
    jump=up(math.pi/2*a2*np.sum((ju+hu/v*jv)/v,dtype=np.longdouble))
    return dict(oscillation=float(up(radial+residual+jump)),radial=float(radial),
                continuousResidual=float(residual),dyadicJumps=float(jump))
