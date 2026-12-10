"""True tangent and normal data for three independent increasing world coordinates."""
import numpy as np


def move(X,T,n,N,position,derivative,second):
    """The three component arrays are psi(x), psi'(x), and psi''(x) at the physical points."""
    if np.any(derivative<=0):raise ArithmeticError('the global coordinate correspondence must be increasing')
    U=T*derivative[:,None,:]
    v=n/derivative
    length=np.linalg.norm(v,axis=1)
    normal=v/length[:,None]
    dv=N/derivative[:,None,:]-T*((second*n/derivative**2)[:,None,:])
    Z=(dv-normal[:,None,:]*np.einsum('nia,na->ni',dv,normal)[:,:,None])/length[:,None,None]
    return position,U,normal,Z


def finite_focal_lower(T,n,N,x,slope,theta,r):
    """The two matrices are lower bounds on q(G' +/- r b') for |x_i|<=theta<1."""
    if not 0<=theta<1 or np.max(np.abs(x))>theta+2e-13:raise ValueError('world derivative trust box violated')
    G=T@T.swapaxes(1,2)
    b=-(T@N.swapaxes(1,2)+N@T.swapaxes(1,2))/2
    tau=np.sum(n*n*x,axis=1)
    def gram(w):return (T*w[:,None,:])@T.swapaxes(1,2)
    low=G+gram(x)-((tau+theta*np.abs(tau))/2)[:,None,None]*G
    change=n*slope
    err=.5*theta/(1-theta)*gram(np.abs(change))
    center=b+.5*gram(change)
    return np.stack((low+r*center-r*err,low-r*center-r*err))


def ordinary_chord_lower(d,n,xp,xbar,abs_xbar,slope_weighted,abs_slope_weighted,theta,r):
    """Lower bound on q_p |Y_q-Y_p|^2 +/- 2r q_p n'_p.(Y_q-Y_p).
    xbar and abs_xbar are coordinatewise uniform segment averages. slope_weighted uses integral (1-u)x'(p+u d)du.
    """
    d2=d*d;length=d2.sum(-1);tau=(n*n*xp).sum(-1)
    qchord=length+(d2*(xbar-theta*abs_xbar/(4*(1-theta)))).sum(-1)-.5*(tau+theta*np.abs(tau))*length
    center=(n*d).sum(-1)+.5*(n*d2*slope_weighted).sum(-1)
    rem=.5*theta/(1-theta)*(np.abs(n)*d2*abs_slope_weighted).sum(-1)
    return np.stack((qchord+2*r*(center-rem),qchord-2*r*(center+rem)))
