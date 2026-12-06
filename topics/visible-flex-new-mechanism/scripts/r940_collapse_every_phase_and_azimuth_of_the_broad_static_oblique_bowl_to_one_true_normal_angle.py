"""One-dimensional exact meridian reduction of all rotational phase checks against the lower shell."""
import numpy as np
from r940_evaluate_both_physical_two_jets_of_the_saddle_cap_and_broad_oblique_elliptic_cut_at_the_actual_static_spherical_waist import smooth_positive


def gauss_meridian(beta, signed_offset=0.):
    """Return (axial coordinate, nonnegative transverse radius) about n*=(.6,0,-.8)."""
    c=np.cos(beta);w=np.sin(beta)
    lo=np.full_like(c,-.8,dtype=float);hi=np.full_like(c,.59,dtype=float)
    for _ in range(54):
        s=(lo+hi)/2
        v,d,_,_=smooth_positive(6*s-3.2481)
        b2=np.maximum(0.,.64-s*s-v)
        t=s+3*d
        left=t<c*np.sqrt(t*t+b2)
        lo=np.where(left,s,lo);hi=np.where(left,hi,s)
    s=(lo+hi)/2
    v=smooth_positive(6*s-3.2481)[0]
    b=np.sqrt(np.maximum(0.,.64-s*s-v))
    # At the two genuine smooth poles the transverse core coordinate vanishes exactly.
    b=np.where((beta==0)|(beta==np.pi),0.,b)
    return s+(.5+signed_offset)*c,b+(.5+signed_offset)*w


def arc_table(beta,signed_offset=0.,southern_padding=0.):
    a,b=gauss_meridian(np.asarray(beta),signed_offset)
    zlo=-.8*a-.6*b
    zhi=np.minimum(southern_padding,-.8*a+.6*b)
    keep=zlo<=zhi
    return dict(beta=np.asarray(beta)[keep],length=np.hypot(a,b)[keep],zlo=zlo[keep],zhi=zhi[keep])


def extremal_distances(points,table,farthest=False,chunk=64):
    """Distance, winning beta and source gradient for finite meridians; both angles are continuous."""
    shape=points.shape[:-1];P=np.asarray(points).reshape(-1,3)
    dist=np.empty(len(P));where=np.empty(len(P));grad=np.empty_like(P,dtype=float)
    length=table['length'][None,:]
    for i in range(0,len(P),chunk):
        x=P[i:i+chunk];rho=np.hypot(x[:,0],x[:,1]);norm=np.linalg.norm(x,axis=1)
        zl=np.divide(x[:,2],norm,out=np.zeros_like(norm),where=norm>0)[:,None]*length
        if farthest:zl=-zl
        z=np.clip(zl,table['zlo'],table['zhi'])
        other_r=np.sqrt(np.maximum(0.,length*length-z*z))
        d1=rho[:,None]+other_r if farthest else rho[:,None]-other_r
        d2=x[:,2,None]-z
        dd=d1*d1+d2*d2
        win=np.argmax(dd,axis=1) if farthest else np.argmin(dd,axis=1)
        sel=np.arange(len(x));D=np.sqrt(dd[sel,win])
        vr=np.divide(d1[sel,win],D,out=np.zeros_like(D),where=D>0)
        unit=np.divide(x[:,:2],rho[:,None],out=np.zeros_like(x[:,:2]),where=rho[:,None]>0)
        dist[i:i+len(x)]=D;where[i:i+len(x)]=table['beta'][win]
        grad[i:i+len(x),:2]=unit*vr[:,None]
        grad[i:i+len(x),2]=np.divide(d2[sel,win],D,out=np.zeros_like(D),where=D>0)
    return dist.reshape(shape),where.reshape(shape),grad.reshape((*shape,3))


def uniform_cell_table(count,signed_offset=0.):
    """Geometric cell inflation before floating evaluation. A strict read also encloses node arithmetic."""
    step=np.pi/count
    # Hess F >= 2 I; |grad F| <= 2(.8+3) gives core radii <=3.8.
    cover=(3.8+.5+signed_offset)*step/2
    beta=(np.arange(count)+.5)*step
    return arc_table(beta,signed_offset,cover),cover
