"""Cartesian positions and their two material derivatives for a single weakly bent initial metric."""
from functools import lru_cache
from math import comb,pi
import numpy as np
from numpy.polynomial import polynomial as pol
from scipy.interpolate import BPoly
from r859_material_two_jets_with_variations import variable
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import (
    base,glyph,layout,S,ORD)
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import (
    constant,compose,prod)
LEFT=-.4
RADIUS=.28
RAMP=1/256
RIGHT=LEFT+pi*RADIUS+RAMP
WEAK=1/4096
KNOTS=np.array([LEFT,LEFT+RAMP,RIGHT-RAMP,RIGHT])
PSI=([0.,1.,-1.],[0.,-1.,3.,-2.],[0.,1.,-7.,12.,-6.])

def template(s,p):
    """The unbent sphere including all three marks; special tangent charts at both poles."""
    sr=variable(s[:-2],(1,0,0));pr=variable(p[:-2],(0,1,0))
    x,y,z=base(sr,pr);z=z+glyph(x,y).where(sr.value>=layout()[3],0.)
    F=np.stack([np.stack([np.broadcast_to(v.at(i,j),sr.value.shape) for v in (x,y,z)],axis=-1)
                for i,j in ORD],axis=1)
    poles=np.zeros((2,6,3))
    poles[0,1,0]=poles[0,2,1]=1.;poles[0,3,2]=.5;poles[0,5,2]=-.5
    poles[1,0,2]=-1.;poles[1,1,1]=poles[1,2,0]=1.
    return np.concatenate((F,poles))

@lru_cache(maxsize=1)
def angle_polynomial():
    edge=np.array([0.,0.,0.,0.,1.,2.,3.])*RAMP/(6*RADIUS*pi)
    return BPoly(np.column_stack((edge,np.linspace(edge[-1],1.-edge[-1],7),1.-edge[::-1])),KNOTS)

def clock_jet(U):
    P=angle_polynomial();u=U[:,0];v=np.clip(u,LEFT,RIGHT)
    inside=(u>LEFT)&(u<RIGHT)
    return compose(U,P(v),P(v,1)*inside,P(v,2)*inside),P(v,1)*inside

def velocity(a):
    V=a*pi
    c=np.ones(39,dtype=complex)
    for j in range(1,len(c)):c[j]=c[j-1]*(-1j*V/j)
    far=(complex(-1.,0.) if a==1. else np.exp(-1j*V))
    c[1]+=far-c.sum()
    return c,far

@lru_cache(maxsize=1)
def quadrature():
    # The largest polynomial is degree 6*(38+4)=252 on each ramp.
    # 128 nodes integrate all these full and partial cells in exact arithmetic.
    x,w=np.polynomial.legendre.leggauss(128)
    return (x+1.)/2,w/2

def planar_primitives(U,poly,far,integrate_mode):
    """Definite integral of one position polynomial, derivative, second derivative. Both tails are affine."""
    u=U[:,0];x,dx=clock_jet(U);low=float(poly[0].real) if not integrate_mode else 0.
    plane=(u-LEFT).clip(max=0.)*low+np.maximum(u-RIGHT,0.)*far+0j
    if not integrate_mode:plane+=LEFT-1j
    g,w=quadrature();clock=angle_polynomial()
    for left,right in zip(KNOTS[:-1],KNOTS[1:]):
        whole=u>=right;partial=(u>left)&(u<right)
        if whole.any():
            plane[whole]+=(right-left)*(pol.polyval(clock(left+(right-left)*g),poly)@w)
        if partial.any():
            width=u[partial]-left
            abscissae=left+width[:,None]*g
            plane[partial]+=width*(pol.polyval(clock(abscissae),poly)@w)
    val=pol.polyval(x[:,0],poly)
    val=np.where(u<=LEFT,low,np.where(u>=RIGHT,far,val))
    dd=pol.polyval(x[:,0],pol.polyder(poly))*dx
    return compose(U,plane,val,dd)

def surface(F,t,with_fields=True):
    U,Y,Z=np.moveaxis(F,-1,0);H=Z+constant(1.);x,dx=clock_jet(U)
    a=WEAK+(1.-WEAK)*S(t);V=pi*a;c,far=velocity(a)
    E=np.exp(-1j*V*x[:,0]);N=compose(x,1j*E,V*E,-1j*V**2*E)
    z=planar_primitives(U,c,far,False)+prod(H,N)
    actual=np.stack((z.real,Y,z.imag),axis=-1)
    stretch=1+H[:,0]*V*dx
    T=F[:,1:3].copy();T[:,:,0]*=stretch[:,None]
    ideal=T@T.transpose(0,2,1)
    if not with_fields:return actual,ideal
    curves=[]
    for psi in PSI:
        slope=-1j*pol.polymul(c,np.asarray(psi))
        P=compose(x,pol.polyval(x[:,0],psi),pol.polyval(x[:,0],pol.polyder(psi)),
                  pol.polyval(x[:,0],pol.polyder(psi,2)))
        tangent=compose(x,E,-1j*V*E,-V**2*E)
        v=planar_primitives(U,slope,0j,True)+prod(H,prod(P,tangent))
        curves.extend((v.real,v.imag))
    return actual,ideal,curves
