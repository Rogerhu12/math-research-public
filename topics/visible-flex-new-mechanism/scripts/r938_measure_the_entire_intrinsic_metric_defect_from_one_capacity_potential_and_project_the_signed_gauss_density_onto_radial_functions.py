"""A one-potential physical residual controlling the full canonical angular metric when evaluated exactly."""
import numpy as np
from scipy.linalg import cho_solve
from numpy.polynomial.chebyshev import chebvander,chebval,chebder
import r938_measure_the_signed_gauss_area_in_intrinsic_capacity_coordinates_and_differentiate_its_complete_shape_and_trial_fields as signed


def resolvent_upper(T,M=160):
    """An explicit upper estimate of the Neumann L² to supremum constant on the flat T by 2pi cylinder."""
    if T<=0 or M<2:raise ValueError('Positive modulus and at least two frequency layers are required')
    # Include the two radial cosine weights by summing a full signed lattice.
    k=np.arange(-M,M+1,dtype=float)
    exact=np.sum((1+k[:,None]**2+(np.pi*k[None,:]/T)**2)**-2)
    # The sup-norm lattice shell j contains exactly 8j points. For j>M the denominator
    # is at least min(1,pi/T)^4 j^4, and sum_{j>M} j^-3 <= 1/(2 M^2).
    tail=4/(min(1.,np.pi/T)**4*M**2)
    return float(np.sqrt((exact+tail)/(2*np.pi*T)))


def measure(sol,geo,degree=14):
    v=sol['capacity_trial'];grad=sol['gradient_high'][:,:,0];mass=sol['measure']
    iv=np.einsum('nij,nj->ni',sol['inverse'],grad)
    b=np.einsum('ni,ni->n',iv,grad)
    if not np.isfinite(b).all() or b.min()<=0:raise ValueError('The physical capacity trial has zero speed at a measured point')
    K=geo['density']/geo['area'];capacity=float(sol['high'][0,0])
    if capacity<=0:raise ValueError('Nonpositive capacity trial energy')
    T=signed.TAU/capacity
    B=chebvander(2*v-1,degree);weights=np.sqrt(mass*b)
    coeff,res,rank,sigma=np.linalg.lstsq(weights[:,None]*B,weights*(K/b),rcond=1e-13)
    if rank!=degree+1:raise ArithmeticError('The weighted radial polynomial projection is rank deficient')
    g=B@coeff
    gp=2*chebval(2*v-1,chebder(coeff))
    delta=K/b-g
    J=float(np.dot(mass*b,delta**2));R=J/T**2
    CT=resolvent_upper(T)
    log_bound=float(2*np.sqrt(2)*CT*np.sqrt(R))
    data=dict(J=J,R=R,capacity=capacity,T=T,v=v,iv=iv,b=b,K=K,g=g,gp=gp,coeff=coeff,delta=delta)
    info=dict(degree=degree,radial_coefficients=coeff.tolist(),minmax_trial=v[[v.argmin(),v.argmax()]].tolist(),
              capacity=capacity,conformal_length=T,minimum_squared_speed=float(b.min()),
              maximum_squared_speed=float(b.max()),root_mean_residual=float(np.sqrt(R)),signed_square_residual=R,
              conditional_log_factor_upper=log_bound,finite_trial_and_quadrature_only=True,
              projected_normal_equations_error=float(abs(B.T@(mass*b*delta)).max()),
              capacity_energy_consistency=abs(float(mass@b)-capacity))
    return info,data


def variation_parts(sol,geo,d):
    """Return (value-load, gradient-load, explicit five-jet stress) for any physical Galerkin basis.
    The two loads give delta J's Dirichlet adjoint; they already contain quadrature weights.
    The explicit stress is delta(R) with that response omitted.
    """
    b=d['b'];g=d['g'];K=d['K'];delta=d['delta'];mass=sol['measure'];grad=sol['gradient_high'][:,:,0]
    HK=2*delta;Hb=g*g-(K/b)**2;Hv=-2*b*delta*d['gp'];H=b*delta**2
    weights=mass[:,None]*2*Hb[:,None]*d['iv']
    T=sol['tangent'];frame=geo['frame'];velocity=np.einsum('ni,nic->nc',d['iv'],T)
    D=np.concatenate((geo['first'],geo['second']),axis=1)*(geo['weights']*HK)[:,None,None]
    D[:,:2]+=(mass*(H-K*HK))[:,None,None]*frame
    D[:,:2]-=2*(mass*Hb)[:,None,None]*d['iv'][:,:,None]*velocity[:,None,:]
    D[:,:2]+=2*d['J']/d['capacity']*signed.metric_pair(sol,grad,grad)
    return mass*Hv,weights,D/d['T']**2


def finish_variation(sol,d,explicit_stress,adjoint_gradient):
    """Add the response of the free Dirichlet coefficients to the complete derivative."""
    result=explicit_stress.copy()
    result[:,:2]-=signed.metric_pair(sol,sol['gradient_high'][:,:,0],adjoint_gradient)/d['T']**2
    return result


def linear(form,sol,geo,d):
    """One Dirichlet adjoint and the exact physical five-jet stress, including the changing capacity."""
    load,weighted,explicit=variation_parts(sol,geo,d)
    rhs=form.capacity_basis.T@load
    for i in (0,1):rhs+=form.G[i][:,form.ii].T@weighted[:,i]
    zv=cho_solve(sol['stiffness_factor'],rhs)
    gz=np.stack([v[:,form.ii]@zv for v in form.G],axis=1)
    return finish_variation(sol,d,explicit,gz)
