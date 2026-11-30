"""The same registered R924 central trajectory and directed hard-collar frames for the balanced angular worlds."""
from functools import lru_cache
from math import comb
import numpy as np
from scipy.spatial.transform import Rotation
from r859_material_two_jets_with_variations import Jet,variable
from r938_registered_darboux_shooting_and_true_enneper_frames import L,EPS,SCALE,C0,D0,hard,gram_radius
from r938_periodic_spatial_pose_blend_and_cartesian_six_jets import six as axis_six,columns
PHI=np.pi/2
TILT=np.array([[C0,0.,D0],[0.,1.,0.],[-D0,0.,C0]])
ZERO_Q=np.zeros(36)


def radial_jet(value,first,second):
    return Jet(coefficients={(0,0,0):np.asarray(value)[:,None],(1,0,0):np.asarray(first)[:,None],
                            (2,0,0):.5*np.asarray(second)[:,None]})


def component(j,part):
    return Jet(coefficients={k:part(v) for k,v in j.c.items()})


def clamped(x):
    return (x.where(x.value>0.,0.)).where(x.value<1.,1.)


def radii(s):
    def radius(right):
        r=hard(s,right);l=SCALE if right else 1.;v=1/(l*(1+r*r))
        return radial_jet(r,v,-2*r/(l*l*(1+r*r)**3))
    a=radius(False);b=radius(True)
    y=clamped((variable(s[:,None],(1,0,0))-.25*L)/(.5*L))
    t=y**4*(35+y*(-84+y*(70-20*y)))
    return a+t*(b-a)


def normalize(v):
    d=np.linalg.norm(v,axis=-1)
    if not np.isfinite(d).all() or min(d)<1.e-9:raise ValueError('degenerate measured central frame')
    return v/d[:,None]


@lru_cache(maxsize=1)
def anchor_quaternions():
    e=np.unique(np.r_[np.linspace(0.,L,65),EPS,2*EPS,L-2*EPS,L-EPS])
    yy=axis_six(e,np.array([PHI]),ZERO_Q)[:,:,0];t=normalize(yy[1])
    b=normalize(yy[2]-np.sum(t*yy[2],axis=1)[:,None]*t)
    frame=np.stack((t,b,np.cross(t,b)),axis=2)
    r=radii(e).value[:,0]
    base_t=np.column_stack((np.zeros(len(e)),1-r*r,-2*r))/(1+r*r)[:,None]
    base_b=np.tile([-1.,0.,0.],(len(e),1));base=np.stack((base_t,base_b,np.cross(base_t,base_b)),axis=2)
    M=frame@base.swapaxes(1,2);M[e<=EPS]=np.eye(3);M[e>=L-EPS]=TILT
    knots=Rotation.from_matrix(M).as_quat()
    for j in range(1,len(e)):
        if knots[j]@knots[j-1]<0:knots[j]*=-1.
    ds=np.diff(e);d=np.zeros_like(knots)
    d[1:-1]=(knots[2:]-knots[:-2])/(e[2:]-e[:-2])[:,None]
    d-=np.einsum('ij,ij->i',d,knots)[:,None]*knots
    limit=.5/np.maximum(np.r_[ds[0],ds],np.r_[ds,ds[-1]])
    d*=np.minimum(1.,limit/np.maximum(np.linalg.norm(d,axis=1),1.e-30))[:,None]
    d[(e<=EPS)|(e>=L-EPS)]=0.
    return e,knots,d


def qframe(s):
    e,q,d=anchor_quaternions();i=np.clip(np.searchsorted(e,s,side='right')-1,0,len(e)-2)
    h=e[i+1]-e[i];u=(s-e[i])/h
    out=[]
    for j in range(4):
        l,r=q[i,j],q[i+1,j];v,w=h*d[i,j],h*d[i+1,j]
        z=r-l-v;dv=w-v;a=10*z-4*dv;b=-15*z+7*dv;c=6*z-3*dv
        out.append(radial_jet(l+u*(v+u*u*(a+u*(b+u*c))),
                    (v+u**2*(3*a+u*(4*b+u*5*c)))/h,
                    u*(6*a+u*(12*b+u*20*c))/h**2))
    n=sum(v*v for v in out).sqrt();x,y,z,w=[v/n for v in out]
    return [[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],
            [2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],
            [2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]


@lru_cache(maxsize=64)
def base(key):
    s=np.frombuffer(key,'<f8');yy=axis_six(s,np.array([PHI]),ZERO_Q)[:,:,0]
    gamma=[radial_jet(yy[0,:,j],yy[1,:,j],yy[3,:,j]) for j in range(3)]
    D,U,A,_=gram_radius(s);x=clamped((variable(s[:,None],(1,0,0))-EPS)/(L-2*EPS))
    bump=64*x**3*(1.-x)**3
    radial=[bump*comb(8,i)*x**i*(1.-x)**(8-i) for i in range(9)]
    return gamma,radial_jet(D,U,A),qframe(s),radii(s),radial,bump


