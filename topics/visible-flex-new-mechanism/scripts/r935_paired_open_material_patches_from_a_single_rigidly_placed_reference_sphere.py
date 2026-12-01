"""Restore an entire reference two-jet on each of two open material patches using one recorded rigid placement."""
import numpy as np
from scipy.spatial.transform import Rotation
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import unary
from r935_positive_material_time_denominator_and_true_projective_spatial_jets import product
from r935_the_bounded_high_order_response_of_the_two_actual_secondary_bodies import Piece


def rotation(q):
    """Homogeneous quaternion matrix, before float evaluation or over exact Fractions."""
    x,y,z,w=q
    den=x*x+y*y+z*z+w*w
    if den<=0:raise ValueError('the recorded placement quaternion vanished')
    return [[u/den for u in row] for row in (
        [den-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],
        [2*(x*y+w*z),den-2*(x*x+z*z),2*(y*z-w*x)],
        [2*(x*z-w*y),2*(y*z+w*x),den-2*(x*x+y*y)])]


def step(s):
    return s**3*(10+s*(-15+6*s))


def time_weight(p,t):
    """Use the same arithmetic formula with Fractions in the end enclosure."""
    d=(t-p['load'])**2
    hi=p['time_width']**2;lo=hi/16
    if d<=lo:return 1
    if d>=hi:return 0
    return 1-step((d-lo)/(hi-lo))


def spherical_six(c):
    if hasattr(c,'patch_material_six'):return c.patch_material_six
    n=c.labels
    u=np.eye(3)[np.argmin(abs(n),axis=1)]
    u-=np.sum(u*n,axis=1)[:,None]*n
    u/=np.linalg.norm(u,axis=1)[:,None]
    c.patch_material_six=np.stack((n,u,np.cross(n,u),-n,np.zeros_like(n),-n),axis=1)
    return c.patch_material_six


def weights(c,p,t):
    n=spherical_six(c);one=np.zeros(n.shape[:2]);one[:,0]=1.
    v=time_weight(p,t)
    if not v:return 0*one
    remain=one
    hi=p['width']**2;lo=hi/16
    for z in p['sites']:
        z=np.asarray(z)
        d=(1+z@z)*one-2*(n@z)
        s=(d-lo*one)/(hi-lo);a=np.clip(s[:,0],0.,1.)
        b=unary(s,step(a),30*a*a*(1-a)**2,60*a*(1-a)*(1-2*a))
        remain=product(remain,b)
    return v*(one-remain)


def placement(c,baseline,indices,sites,t,width,time_width):
    x=c.X[indices];y=baseline[indices]
    mx=x[:,0].mean(axis=0);my=y[:,0].mean(axis=0)
    dx=c.L[indices]@x[:,1:3];dy=c.L[indices]@y[:,1:3]
    # Compare directions with bounded leverage even at a swollen or nearly folded tangent.
    dy/=np.maximum(1.e-10,np.linalg.norm(dy,axis=2))[:,:,None]
    xx=np.concatenate((x[:,0]-mx,.3*dx.reshape(-1,3)))
    yy=np.concatenate((y[:,0]-my,.3*dy.reshape(-1,3)))
    U,_,V=np.linalg.svd(yy.T@xx)
    if np.linalg.det(U@V)<0:U[:,-1]*=-1
    q=Rotation.from_matrix(U@V).as_quat()
    R=np.asarray(rotation(q));shift=my-R@mx
    return dict(sites=[list(v) for v in sites],load=float(t),width=float(width),
                time_width=float(time_width),quaternion=q.tolist(),shift=shift.tolist())


def field(c,powers,controls,spec,t,order,indices,patches,cache=None):
    side=c.patch_leg
    if order is None and cache is not None:
        from copy import copy
        key=id(c),float(t)
        if key not in cache:cache[key]=Piece(c,powers,controls[side],spec,t,None,None)
        state=copy(cache[key]);state.X=state.X.copy()
    else:state=Piece(c,powers,controls[side],spec,t,order,indices)
    for p in patches[side]:
        if time_weight(p,t)==0:continue
        g=weights(c,p,t);R=np.asarray(rotation(p['quaternion']))
        dest=c.X@R.T;dest[:,0]+=p['shift']
        state.X+=product(g,dest-state.X)
        if order is not None:
            one=0*g;one[:,0]=1.
            state.V=product(one-g,state.V);state.P=product(one-g,state.P)
    if order is not None:
        blank=np.zeros_like(state.P)
        state.P=np.concatenate((state.P,blank) if side==0 else (blank,state.P),axis=2)
        state.dim=1+3*state.P.shape[2]
    return state
