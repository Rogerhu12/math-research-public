"""One rounded closed material sphere, its base turn and the actual Cartesian second jet."""
from functools import lru_cache
from math import factorial
import numpy as np
from scipy.special import roots_legendre
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import constant,compose,prod
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import S,IS

L=.78
W=.02
R=.105
TURN=.212
RAMP=.016
SIGMA=2.**-30
START=.03
EDGE=(np.pi*TURN+RAMP)/2
BREAKS=np.array([-L/2,-EDGE,-EDGE+RAMP,EDGE-RAMP,EDGE,L/2])

def hinge(x):
    x=np.asarray(x)
    z=np.clip(x/SIGMA,0.,1.)
    inside=(x>0)&(x<SIGMA)
    tail=x>=SIGMA
    p=np.where(inside,SIGMA**2*z**5*(1-z+2*z*z/7),np.where(tail,x*x-SIGMA*x+2*SIGMA**2/7,0.))
    d=np.where(inside,SIGMA*z**4*(5-6*z+2*z*z),np.where(tail,2*x-SIGMA,0.))
    dd=np.where(inside,z**3*(20-30*z+12*z*z),np.where(tail,2.,0.))
    return p,d,dd

def clipped_square(x,cut):
    v=x[:,0]
    f,d,dd=hinge(abs(v)-cut)
    return compose(x,f,d*np.sign(v),dd)

def radial(direction):
    # direction has a fixed cubed-sphere face component, so its radial derivative never vanishes on the level.
    U,Y,H=direction
    u,y,h=U[:,0],Y[:,0],H[:,0]
    lo=np.zeros(len(u));hi=np.full(len(u),2.)
    def values(z):return (z*h)**2+hinge(abs(z*u)-L/2)[0]+hinge(abs(z*y)-W)[0]
    if np.any(values(hi)<R*R):raise ArithmeticError('radial graph exceeds its actual upper bracket')
    for _ in range(56):
        m=(lo+hi)/2;inside=values(m)<R*R
        lo=np.where(inside,m,lo);hi=np.where(inside,hi,m)
    z=constant((lo+hi)/2)
    den=2*z[:,0]*h*h+hinge(abs(z[:,0]*u)-L/2)[1]*abs(u)+hinge(abs(z[:,0]*y)-W)[1]*abs(y)
    def residual():
        v,k,t=[prod(z,x) for x in direction]
        return prod(t,t)+clipped_square(v,L/2)+clipped_square(k,W)-constant(R**2)
    if np.any(den<=0):raise ArithmeticError('nonpositive radial derivative')
    z[:,1:3]-=residual()[:,1:3]/den[:,None]
    z[:,3:]-=residual()[:,3:]/den[:,None]
    return np.stack([prod(z,x) for x in direction],axis=-1)

def theta(u):
    a=(u+EDGE)/RAMP;b=(u-EDGE+RAMP)/RAMP
    x=np.where(u<=-EDGE,0.,np.where(u>=EDGE,np.pi,
                                      RAMP*(IS(a)-IS(b))/TURN))
    def dS(v):
        v=np.clip(v,0.,1.)
        return 30*v*v*(1-v)**2
    return x,(S(a)-S(b))/TURN,(dS(a)-dS(b))/(RAMP*TURN)

@lru_cache(maxsize=64)
def velocity(a):
    # Degree 40 on the polynomial angle, anchored at both constant tails.
    from numpy.polynomial import Polynomial
    P=Polynomial([(-1j*a*np.pi)**j/factorial(j) for j in range(41)])
    P=P+Polynomial([0.,np.exp(-1j*a*np.pi)-P(1.)])
    return P,P.deriv(),P.deriv(2)

@lru_cache(maxsize=1)
def rule():return roots_legendre(128)

def integrate_velocity(u,a):
    # Each span has degree at most 240; a 128-point rule integrates it in exact arithmetic.
    P=velocity(a)[0];x,w=rule()
    out=(np.minimum(u,-L/2)+L/2).astype(complex)
    for left,right in zip(BREAKS[:-1],BREAKS[1:]):
        width=np.clip(u-left,0.,right-left)
        ids=np.where(width>0)[0]
        if not len(ids):continue
        xx=left+width[ids,None]*(x+1.)/2
        v=P(theta(xx)[0]/np.pi)
        out[ids]+=(width[ids]/2)*(v@w)
    out+=np.maximum(u-L/2,0.)*P(1.)
    return out

def position(material,a):
    u,y,h=np.moveaxis(material,-1,0)
    theta0,k,ks=theta(u[:,0])
    p,dp,_=velocity(float(a));v=p(theta0/np.pi);dv=dp(theta0/np.pi)*k/np.pi
    center=compose(u,integrate_velocity(u[:,0],float(a)),v,dv)
    angle=compose(u,a*theta0,a*k,a*ks)
    e=np.exp(-1j*angle[:,0]);normal=1j*compose(angle,e,-1j*e,-e)
    plane=center+prod(h,normal)
    return np.stack((plane.real,y,plane.imag),axis=-1)

def ideal_metric(material,a):
    u,y,h=np.moveaxis(material,-1,0)
    s=1+h[:,0]*a*theta(u[:,0])[1]
    A=np.stack((u[:,1:3]*s[:,None],y[:,1:3],h[:,1:3]),axis=-1)
    return A@A.transpose(0,2,1)

def tip_labels():
    d=SIGMA/2+np.sqrt(R**2-SIGMA**2/28)
    half=SIGMA/2+np.sqrt(R**2/2-SIGMA**2/28)
    return [(v*(L/2+d),0.,0.) for v in (1,-1)]+[(v*(L/2+half),0.,-R/np.sqrt(2.)) for v in (1,-1)]

SCALE=np.array([L/2+R,W+R,R])
def canonical(coords):
    a=np.asarray(coords)/SCALE
    i=int(np.argmax(abs(a)))
    s=int(np.sign(a[i]));others=[k for k in range(3) if k!=i]
    # Decimal face coordinates define these finite labels, independently of every time-dependent position.
    return (i,s,*[round(float(a[j]/abs(a[i])),15) for j in others])

def chart(labels):
    n=len(labels);d=np.zeros((3,n,6))
    for j,(axis,side,x,y) in enumerate(labels):
        i,k=[v for v in range(3) if v!=axis]
        d[axis,j,0]=side*SCALE[axis];d[i,j,0]=x*SCALE[i];d[k,j,0]=y*SCALE[k]
        d[i,j,1]=SCALE[i];d[k,j,2]=SCALE[k]
    return radial(d)

def material_grid(size,independent=False):
    labels=set()
    for axis in range(3):
        other=[v for v in range(3) if v!=axis]
        for sign in (-1,1):
            for j in range(size+1):
                for k in range(size+1):
                    a=np.zeros(3);a[axis]=sign;a[other[0]]=(2*j-size)/size;a[other[1]]=(2*k-size)/size
                    labels.add(canonical(a*SCALE))
    tips=[canonical(x) for x in tip_labels()]
    labels.update(tips)
    # Sample both smoothed hinges at distinct transverse labels, without differencing nearly equal physical endpoints.
    ss=[0.,.125,.375,.625,.875,1.] if independent else [0.,.25,.5,.75,1.]
    for i,b in enumerate(ss):
        y0=(i/(len(ss)+1)-.43)*W
        for sign in (-1.,1.):
            u=sign*(L/2+b*SIGMA);h=np.sqrt(R*R-hinge(np.array(b*SIGMA))[0])
            labels.add(canonical([u,y0,h]));labels.add(canonical([u,y0,-h]))
            y=sign*(W+b*SIGMA);xx=(i/(len(ss)+1)-.4)*.48
            labels.add(canonical([xx,y,h]));labels.add(canonical([xx,y,-h]))
    starts=np.r_[BREAKS,-EDGE+RAMP/2,EDGE-RAMP/2,0.]
    for i,u in enumerate(starts):
        for t in ((.14,.61,.93) if independent else (.06,.42,.77)):
            for v in (-1,1):labels.add(canonical([u,v*(W+R*np.sin(t)),R*np.cos(t)]))
    labels=sorted(labels)
    return labels,chart(labels),[labels.index(k) for k in tips]
