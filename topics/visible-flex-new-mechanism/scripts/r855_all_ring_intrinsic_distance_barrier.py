"""All crossing-latitude reach inequalities for the actual chosen radial metric and its finite near-pair observations."""
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss
from r855_outer_positive_meridian_material import T0,RATE_END
from r855_intrinsic_length_design import design_tables,reference
from r855_deep_marked_closed_shell import RB,RIM,ZTOP,BOTTOM,WALL_RADIUS,WALL_BOTTOM,WALL_TOP,rim

ETA=1e-6
def material(grid,q):
    t=grid.t;design=q[grid.nfield:].reshape(2,-1)[0]
    xp,w=leggauss(8);dt=np.diff(t);mid=(t[:-1]+t[1:])/2
    # A fixed positive 8-point Gauss rule integrates the degree-6 reference m exactly
    # on each central interval. The outer true lower mass is the physical radial increment.
    z=(mid[:,None]+dt[:,None]*xp/2).ravel()
    from r855_outer_positive_meridian_material import CUT,leaf_edges
    blank=np.zeros((len(z),9))
    m0=reference(z,blank,grid.net['reference_length'])[0][0].reshape(len(dt),-1)
    basis=design_tables(z,grid.design_degree)[0].reshape(len(dt),len(w),-1)
    sample=basis@design
    weighted=dt[:,None]*w[None,:]/2
    base=weighted*m0;central=mid<T0
    midb=design_tables(mid,grid.design_degree)[0]@design
    orders=np.arange(len(design))
    lip=float(.30*np.sum(np.abs(design)*(12+1.875/T0+2*orders**2)))
    lower=base.sum(axis=1)*np.exp(midb-.5*dt*lip)
    upper=base.sum(axis=1)*np.exp(midb+.5*dt*lip)
    lower[~central]=dt[~central]*RATE_END
    d=(1-t[:-1][~central])/(1-T0)*CUT
    upper[~central]=lower[~central]*np.hypot(1.,8*d**3)
    wm=base*np.exp(sample)
    actual=wm.sum(axis=1);actual[~central]=(upper[~central]+lower[~central])/2
    deriv=np.einsum('tr,trj->tj',wm,basis);deriv[~central]=0.
    pref=lambda a:np.r_[0.,np.cumsum(a)]
    return dict(lower=pref(lower),upper=pref(upper),central_observation=pref(actual),
                derivative=np.vstack((np.zeros(len(design)),np.cumsum(deriv,axis=0))))
def label_row(label,n):
    first=int(np.flatnonzero(label==1)[0]);nt=np.count_nonzero(label==1)//n
    idx=np.zeros(len(label),int);idx[label>=2]=nt-1
    allrows=np.flatnonzero(label==1)
    idx[allrows]=(allrows-first)//n
    return idx
def chord(length,tau):
    return 2*tau*np.sin(np.minimum(np.sqrt(1-ETA)*np.abs(length)/(2*tau),np.pi/2))
def pair_margin(P,pair,row,law,tau):
    if not len(pair):return dict(margin=None,violations=0,witness=None)
    i,j=pair.T;gap=np.linalg.norm(P[i]-P[j],axis=1)
    need=chord(law['lower'][row[i]]-law['lower'][row[j]],tau)
    x=gap-need;k=int(np.argmin(x))
    return dict(margin=float(x[k]),violations=int(np.sum(x < -2.e-10)),witness=[int(i[k]),int(j[k])])
def all_static(P,row,law,tau,t,order):
    r,z=rim(t,order)
    rho=np.linalg.norm(P[:,:2],axis=1);h=P[:,2]
    rings=np.hypot(rho[:,None]-r,h[:,None]-z)
    upper=np.hypot(rho-np.clip(rho,RB,RIM),h-ZTOP)
    lower=np.hypot(rho-np.clip(rho,0.,RIM),h-BOTTOM)
    wall=np.hypot(rho-WALL_RADIUS,h-np.clip(h,WALL_BOTTOM,WALL_TOP))
    all_dist=np.column_stack((rings,upper,lower,wall))
    required=chord(law['lower'][-1]-law['lower'][row],tau)
    gap=all_dist-required[:,None];ix=np.unravel_index(int(np.argmin(gap)),gap.shape)
    return dict(margin=float(gap[ix]),violations=int(np.sum(gap < -2.e-10)),
                witness=[int(ix[0]),int(ix[1])],generator_count=len(r))
