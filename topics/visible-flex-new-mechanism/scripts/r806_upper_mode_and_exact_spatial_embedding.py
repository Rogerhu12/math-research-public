"""R806. Embed every old physical latitude exactly and enforce the two top Gram identities in the new chart."""
import numpy as np


def mat_product(a,b):
    x,xr,xrr=a
    y,yr,yrr=b
    return x@y,xr@y+x@yr,xrr@y+2*xr@yr+x@yrr


def adj(a):
    return np.swapaxes(a.conj(),-1,-2)


def spin_axis(theta,tr,trr,axis):
    """A column spin matrix induces the source physical right-handed SO(3) axis rotation."""
    theta,tr,trr=map(np.asarray,(theta,tr,trr))
    B=np.array([[[0,1],[1,0]],[[0,1j],[-1j,0]],[[1,0],[0,-1]]],complex)[axis]
    g=.5j*B
    value=np.cos(theta/2)[...,None,None]*np.eye(2)+1j*np.sin(theta/2)[...,None,None]*B
    rate=tr[...,None,None]*g
    return value,value@rate,value@(rate@rate+trr[...,None,None]*g)


def phase_scalar(q):
    a,ap,app=q
    s,c=np.sin(a),np.cos(a)
    return (s,ap*c,app*c-ap*ap*s),(c,-ap*s,-app*s-ap*ap*c)


def column_product(q,f):
    a,ap,app=q
    b,bp,bpp=(x[:,None] for x in f)
    return a*b,ap*b+a*bp,app*b+2*ap*bp+a*bpp


def centered_extension(old,proper_lift,alpha,beta):
    """All old columns are carried. alpha,beta and their first two radial jets vanish on both true cuts.

    The supplied proper_lift is an actual smooth column spin lift of Q_star^T Q_old.
    Use spin_axis + mat_product on the already known physical rotation factors, including
    their first and second radial derivatives. A separately chosen principal matrix
    square root at each radius does not supply this input.
    """
    spin_rows=tuple(np.swapaxes(m,-1,-2) for m in proper_lift)
    x=mat_product(old,spin_rows)
    a,ca=phase_scalar(alpha);b,cb=phase_scalar(beta)
    first=column_product(tuple(m[:,:,0] for m in x),ca)
    second=column_product(tuple(m[:,:,1] for m in x),cb)
    result=[]
    for i,m in enumerate(x):
        more=np.zeros((m.shape[0],m.shape[1]+2,2),dtype=complex)
        more[:,0,1]=b[i]
        more[:,-1,0]=a[i]
        more[:,1:-1,0]=first[i];more[:,1:-1,1]=second[i]
        result.append(more)
    return tuple(result)


def highest_material_observations(r,E,omega,spin_state,RA,RB):
    """Full-complex identities at a given real state. All quantities use the source Fourier convention."""
    d=spin_state['degree']
    j,jr,_=spin_state['J']
    v,vr,_=spin_state['V']
    n=j.shape[1]
    if n%2==0 or n<4*d+1:raise ValueError('Missing upper angular modes.')
    cf=lambda arr,k:np.fft.fft(arr,axis=1)[:,k]/n
    J=cf(j,d);Jr=cf(jr,d);V=cf(v,d)
    der=cf(vr,d)+np.einsum('rij,rj->ri',omega,V)
    dot=lambda a,b:np.sum(a*b,axis=-1)
    A=cf(RA,2*d);B=cf(RB,2*d)
    u=J**2+2*r*J*Jr+r*r*(dot(der,der)-Jr*Jr)
    return dict(radial_second_highest=cf(RA,2*d-1),mixed_second_highest=cf(RB,2*d-1),
                upper_radial_actual=A,upper_mixed_actual=B,J_high=J,
                literal_upper_identity_gaps=np.stack((-d*d*A-u,1j*d*B-J*J),axis=1),
                implied_metric_lower=abs(J)**2/(d*np.sqrt(E)))
