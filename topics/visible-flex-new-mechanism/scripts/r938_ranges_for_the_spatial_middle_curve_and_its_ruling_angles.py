"""Full angular strips for the discriminant and lift of a proposed spatial center curve."""
from functools import lru_cache
import numpy as np
from r938_nonplanar_spatial_center_curve_and_two_true_material_wings import components,density_params,tangent,density,W,R0,RL,RR

class Range:
    def __init__(self,lo,hi=None):
        self.lo=np.asarray(lo);self.hi=np.asarray(lo if hi is None else hi)
    def __neg__(self):return Range(-self.hi,-self.lo)
    def __add__(self,b):
        b=asrange(b);return Range(self.lo+b.lo,self.hi+b.hi)
    __radd__=__add__
    def __sub__(self,b):return self+-asrange(b)
    def __rsub__(self,b):return asrange(b)+-self
    def __mul__(self,b):
        b=asrange(b);v=(self.lo*b.lo,self.lo*b.hi,self.hi*b.lo,self.hi*b.hi)
        return Range(np.minimum.reduce(v),np.maximum.reduce(v))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=asrange(b)
        if np.any(b.lo*b.hi<=0):raise ValueError('unresolved finite range denominator')
        return self*Range(1/b.hi,1/b.lo)
    def sq(self):return Range(np.where(self.lo*self.hi<=0,0,np.minimum(self.lo**2,self.hi**2)),self.mag()**2)
    def mag(self):return np.maximum(abs(self.lo),abs(self.hi))
    def sqrt(self):
        if np.any(self.lo<=0):raise ValueError('nonpositive transverse spatial frame on an angular cell')
        return Range(np.sqrt(self.lo),np.sqrt(self.hi))

def asrange(v):return v if isinstance(v,Range) else Range(v)
def inner(x,y):return sum([a*b for a,b in zip(x,y,strict=True)],Range(0.))
def cross(x,y):return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]

def family_bounds(q,ncells):
    p=(np.arange(ncells)+.5)*(2*np.pi/ncells);gap=np.pi/ncells
    co,si,psi,sig=density_params(q);A=np.sin(sig/2)**2;B=np.cos(sig/2)**2
    def box(v,slope):
        rad=gap*slope+8.e-13*(1+abs(v)+slope)
        return Range(v-rad,v+rad)
    aa=np.hypot(co,si);modes=np.arange(2,5)
    L,va,va1,va2=density(p,q)
    a,ap,app=[box(v,aa@(modes**(i+1))) for i,v in enumerate((va,va1,va2))]
    if np.min(a.lo)<=.01:raise ValueError('spatial center curve lost its positive angular density')
    terms=[]
    for i in range(4):
        v=tangent(p,psi,sig,i)
        high=(B+A*5**(i+1),B+A*5**(i+1),abs(np.sin(sig))*2**(i+1))
        terms.append([box(v[:,j],high[j]) for j in range(3)])
    V,V1,V2,V3=terms
    # The exact squared speed has a single fourth harmonic.
    angle=4*p+2*psi;C=18*A*B
    g2=box(B*B+25*A*A+8*A*B-C*np.cos(angle),4*C)
    g2p=box(4*C*np.sin(angle),16*C);g2pp=box(16*C*np.cos(angle),64*C)
    g=g2.sqrt();gp=g2p/(2*g);gpp=(g2pp-2*gp.sq())/(2*g)
    outer=cross(V,V1);tor=inner(outer,V2)/g2
    torp=inner(outer,V3)/g2-2*tor*gp/g
    h=W*a/g;hp=(W*ap-h*gp)/g;hpp=(W*app-2*hp*gp-h*gpp)/g
    z=(Range(1.)-h.sq()).sqrt();zp=-h*hp/z
    k=hp/(g*z.sq())-tor/(g*z)
    kt=(hpp-hp*(gp/g+2*zp/z))/(g*z.sq())-(torp-tor*(gp/g+zp/z))/(g*z)
    x=R0/(RR-.125);y=R0/(RL+.125)
    K=k.mag();Kt=kt.mag();frac=K*K/(1+K*K)
    discr=1-x*x*frac
    if np.any(discr<=0):raise ValueError('a ruling misses the extended radial interval')
    # Derivative with respect to k of atan(k)-asin((R0/r)sin(atan(k))).
    loss=max(abs(1-x*x),abs(1-y*y))/(np.sqrt(discr)*(np.sqrt(discr)+y/np.sqrt(1+K*K)))
    dp=float(np.min(a.lo-Kt*loss/W))
    if not np.isfinite(dp) or dp<.025:raise ValueError('no positive full angular inverse margin')
    return dict(radial_discriminant_ratio=float(np.min(discr)),angular_derivative_lower=dp,
                absolute_ruling_turn=float(max(K)),checked_angular_strips=ncells,
                extended_radii=[RR-.125,RL+.125],interval_scope='finite outward-padded binary computation')

@lru_cache(maxsize=256)
def cached(q):
    q=np.asarray(q)
    if q[-1]==0:
        from r938_nonconical_oval_and_two_implicit_material_derivatives import safe as old_safe
        co,si,_,_=density_params(q)
        return dict(old_safe(np.r_[co,si]),checked_angular_strips=0,
                    interval_scope='inherited complete planar bound on the exact zero-tilt branch')
    for nc in (128,512,2048):
        try:return family_bounds(q,nc)
        except ValueError:
            if nc==2048:raise
def safe(q):return cached(tuple(np.asarray(q).real))
