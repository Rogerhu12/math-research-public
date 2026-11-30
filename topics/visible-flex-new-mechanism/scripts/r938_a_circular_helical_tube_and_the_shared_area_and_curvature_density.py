"""A circular rounded capsule, the helical frame and one finite common Cartesian primitive."""
from functools import lru_cache
from math import factorial
import numpy as np
from numpy.polynomial import Polynomial
from scipy.special import roots_legendre
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import (
    L,R,TURN,RAMP,EDGE,BREAKS,SIGMA,hinge,clipped_square,theta,tip_labels,S,constant,compose,prod)
N0=12/5
SCALE=np.array([L/2+R,R,R])

def radial(direction):
    # direction has a fixed cubed-sphere face component, so its radial derivative never vanishes on the level.
    U,Y,H=direction
    u,y,h=U[:,0],Y[:,0],H[:,0]
    lo=np.zeros(len(u));hi=np.full(len(u),2.)
    def values(z):return (z*h)**2+hinge(abs(z*u)-L/2)[0]+(z*y)**2
    if np.any(values(hi)<R*R):raise ArithmeticError('radial graph exceeds its actual upper bracket')
    for _ in range(56):
        m=(lo+hi)/2;inside=values(m)<R*R
        lo=np.where(inside,m,lo);hi=np.where(inside,hi,m)
    z=constant((lo+hi)/2)
    den=2*z[:,0]*h*h+hinge(abs(z[:,0]*u)-L/2)[1]*abs(u)+2*z[:,0]*y*y
    def residual():
        v,k,t=[prod(z,x) for x in direction]
        return prod(t,t)+clipped_square(v,L/2)+prod(k,k)-constant(R**2)
    if np.any(den<=0):raise ArithmeticError('nonpositive radial derivative')
    z[:,1:3]-=residual()[:,1:3]/den[:,None]
    z[:,3:]-=residual()[:,3:]/den[:,None]
    return np.stack([prod(z,x) for x in direction],axis=-1)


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


def grid(size,independent):
    labels=set()
    for axis in range(3):
        ii,jj=[k for k in range(3) if k!=axis]
        for sign in (-1,1):
            for x in np.linspace(-1.,1.,size+1):
                for y in np.linspace(-1.,1.,size+1):
                    v=np.zeros(3);v[axis]=sign;v[ii]=x;v[jj]=y
                    labels.add(canonical(v*SCALE))
    tips=[canonical(x) for x in tip_labels()]
    labels.update(tips)
    for u in np.r_[np.linspace(-EDGE,EDGE,11 if independent else 9),
                   BREAKS, -EDGE+RAMP*np.array([.13,.5,.88]),EDGE-RAMP*np.array([.13,.5,.88])]:
        for p in 2*np.pi*(np.arange(12)+(.37 if independent else .12))/12:
            labels.add(canonical((u,R*np.cos(p),R*np.sin(p))))
    for b in ([0.,.19,.49,.76,1.] if independent else [0.,.28,.63,1.]):
        for sign in (-1,1):
            for p in (np.arange(6)+.23)*2*np.pi/6:
                rr=np.sqrt(R**2-hinge(np.array(b*SIGMA))[0])
                labels.add(canonical((sign*(L/2+b*SIGMA),rr*np.cos(p),rr*np.sin(p))))
    lab=sorted(labels)
    return lab,chart(lab),[lab.index(i) for i in tips]

@lru_cache(maxsize=96)
def primitive_data(n):
    w=np.hypot(1.,n)
    # Use local Taylor polynomials on the six equal angle spans. Branch joins have their
    # zeroth, first and second derivatives matched by a quintic endpoint correction.
    poly=[];cuts=1/6
    for j in range(6):
        z=1j*w*np.pi*cuts
        P=Polynomial([np.exp(1j*w*np.pi*j/6)*z**k/factorial(k) for k in range(25)])
        target=np.exp(1j*w*np.pi*(j+1)/6)
        d0=target-P(1.);d1=z*target-P.deriv()(1.);d2=z*z*target-P.deriv(2)(1.)
        P+=Polynomial([0,0,0,10*d0-4*d1+d2/2,-15*d0+7*d1-d2,6*d0-3*d1+d2/2])
        poly.append((P,P.deriv()))
    breaks=list(BREAKS)
    for j in range(1,6):
        lo=-EDGE;hi=EDGE
        for _ in range(55):
            m=(lo+hi)/2
            if theta(np.array(m))[0]<np.pi*j/6:lo=m
            else:hi=m
        breaks.append((lo+hi)/2)
    return tuple(poly),tuple(sorted(set(breaks)))

def velocity(u,n):
    poly,_=primitive_data(float(n))
    a,da,_=theta(u);s=6*a/np.pi;idx=np.clip(np.floor(s).astype(int),0,5)
    val=np.empty_like(a,dtype=complex);der=np.empty_like(a,dtype=complex)
    for j,(p,dp) in enumerate(poly):
        active=idx==j
        if np.any(active):
            val[active]=p(s[active]-j)
            der[active]=dp(s[active]-j)*(6/np.pi)*da[active]
    return val,der

@lru_cache(maxsize=1)
def rule():return roots_legendre(80)

def primitive(u,n):
    # On each explicit knot span vel has degree <=24*6; GL80 is exact for this
    # position primitive in exact arithmetic. The finite jets use the same vel.
    _,breaks=primitive_data(float(n))
    x,w=rule()
    val=(np.minimum(u,-L/2)+L/2).astype(complex)
    for left,right in zip(breaks[:-1],breaks[1:]):
        widths=np.clip(u-left,0.,right-left)
        ids=np.flatnonzero(widths>0)
        if len(ids):
            samples=left+widths[ids,None]*(x+1)/2
            val[ids]+=(widths[ids]/2)*(velocity(samples,n)[0]@w)
    val+=np.maximum(u-L/2,0.)*velocity(np.array([L/2]),n)[0][0]
    v,vd=velocity(u,n)
    return val,v,vd

def rotation_components(j,waxis,angle):
    basis=np.eye(3)[j];parallel=waxis[j]*waxis
    co=basis-parallel;si=np.cross(waxis,basis)
    e=np.exp(1j*angle[:,0]);ej=compose(angle,e,1j*e,-e)
    return constant(np.ones(len(angle)))[:,:,None]*parallel+ej.real[:,:,None]*co+ej.imag[:,:,None]*si

def smooth(x):
    a=np.clip(x[:,0],0.,1.)
    return compose(x,S(a),30*a*a*(1-a)**2,60*a*(1-a)*(1-2*a))

def field(material,t,phase_seed=(0.,0)):
    u,y,h=np.moveaxis(material,-1,0)
    n=N0*(1-S(t));w=np.hypot(n,1.);axis=np.array([n,1.,0.])/w
    a=compose(u,*theta(u[:,0]));angle=w*a
    center=compose(u,*primitive(u[:,0],n))
    parallel=axis[0]*axis
    c=(u+constant(L/2))[:,:,None]*parallel+center.real[:,:,None]*(np.eye(3)[0]-parallel)+center.imag[:,:,None]*np.cross(axis,np.eye(3)[0])
    k,wind=phase_seed
    phi=(N0-n)*(k*a+np.pi*(wind/N0*2-k)*smooth((u+constant(L/2))/L))
    e=np.exp(1j*phi[:,0]);ej=compose(phi,e,1j*e,-e)
    yz=prod(y+1j*h,ej)
    E=rotation_components(1,axis,angle);N=rotation_components(2,axis,angle)
    return c+np.stack([prod(yz.real,E[:,:,j])+prod(yz.imag,N[:,:,j]) for j in range(3)],axis=-1)

def analytic_initial_gram(material):
    u,y,h=np.moveaxis(material,-1,0);k=theta(u[:,0])[1][:,None];du=u[:,1:3]
    frame=np.stack(((1+k*h[:,0,None])*du,y[:,1:3]-N0*k*h[:,0,None]*du,
                    h[:,1:3]+N0*k*y[:,0,None]*du),axis=-1)
    return frame@frame.transpose(0,2,1)
