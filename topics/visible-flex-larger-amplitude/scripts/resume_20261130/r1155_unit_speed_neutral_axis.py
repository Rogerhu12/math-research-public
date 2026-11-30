"""R1155. Unit-speed neutral axis on the actual R1152 zero sphere.

The direction polynomial has degree 64. Its norm and both Cartesian components
are polynomials, so its arc-length map and all coordinate primitives are
finite piecewise polynomials. The regular material clock is inverted in one
dimension. All six outputs are derivatives of this single Cartesian map.
"""
from functools import lru_cache
from math import comb
import numpy as np
from numpy.polynomial import polynomial as pp
import r1148_curvature_reserve_capped_mount as jet
import r1152_moving_parallel_thick_sphere as original

B = 3.125
RAMP = .060
W = 2.*B-RAMP
C = 1.188
DEGREE = 64
ANGLE = .575
LOW_CLOCK = (RAMP/W)*np.array([0.,0.,0.,0.,2.5,-3.,1.])


def composition(outer, inner):
    result=np.zeros(1)
    for c in reversed(outer):
        result=pp.polymul(result,inner)
        result[0]+=c
    return result


def eval_poly(x, coefficients):
    if isinstance(x,jet.Jet):
        return jet.poly(x,coefficients)
    return pp.polyval(x,coefficients)


def clamp(x):
    if isinstance(x,jet.Jet):
        return jet.clamp01(x)
    return np.clip(x,0.,1.)


def choose(test,yes,no):
    if isinstance(yes,jet.Jet) or isinstance(no,jet.Jet):
        return jet.select(test,yes,no)
    return np.where(test,yes,no)


class Primitive:
    def __init__(self,coefficients):
        self.clock_integral=pp.polyint(coefficients)
        self.ramp_integral=RAMP*pp.polyint(composition(coefficients,LOW_CLOCK))
        edge=RAMP/(2.*W)
        self.left=pp.polyval(1.,self.ramp_integral)
        self.middle_origin=pp.polyval(edge,self.clock_integral)
        self.middle=W*(pp.polyval(1.-edge,self.clock_integral)-self.middle_origin)

    def prefix(self,s,total,reflected):
        left=(s+B)/RAMP;right=(B-s)/RAMP
        values=s.v if isinstance(s,jet.Jet) else s
        middle=(s+B-RAMP/2.)/W
        return choose(values< -B+RAMP,
                      eval_poly(clamp(left),self.ramp_integral),
                      choose(values>B-RAMP,total-reflected,
                             self.left+W*(eval_poly(clamp(middle),self.clock_integral)-self.middle_origin)))


@lru_cache(maxsize=16)
def axis_data(t):
    theta=ANGLE*t*t
    delta=theta/DEGREE
    x=complex(-2*np.sin(delta/2.)**2,np.sin(delta))
    coeff=np.array([comb(DEGREE,j)*x**j for j in range(DEGREE+1)])
    v=4.*np.sin(delta/2.)**2
    length=pp.polypow([1.,-v,v],DEGREE//2)
    cos_p,sin_p,len_p=(Primitive(a) for a in (coeff.real,coeff.imag,length))
    cos_t,sin_t=np.cos(theta),np.sin(theta)
    full_c=cos_p.left+cos_p.middle+cos_t*cos_p.left+sin_t*sin_p.left
    full_s=sin_p.left+sin_p.middle+sin_t*cos_p.left-cos_t*sin_p.left
    full_l=2.*len_p.left+len_p.middle
    return cos_p,sin_p,len_p,full_c,full_s,full_l,(2.*B)/full_l,cos_t,sin_t,delta


def clock(s):
    v=s.v if isinstance(s,jet.Jet) else s
    return choose(v < -B+RAMP,eval_poly(clamp((s+B)/RAMP),LOW_CLOCK),
                  choose(v>B-RAMP,1.-eval_poly(clamp((B-s)/RAMP),LOW_CLOCK),
                         (s+B-RAMP/2.)/W))


def axial_parameters(z,t):
    cos_p,sin_p,len_p,fc,fs,fl,scale,ct,st,delta=axis_data(t)
    z0=np.clip(z.v,-B,B)
    def arc(s):
        u=clamp((B-s)/RAMP)
        return -B+scale*len_p.prefix(s,fl,eval_poly(u,len_p.ramp_integral))
    def rate(s):
        w=clock(s)
        return scale*(1.-4.*np.sin(delta/2.)**2*w*(1.-w))**(DEGREE//2)
    s=np.array(z0,copy=True)
    for _ in range(5):
        s=np.clip(s-(arc(s)-z0)/rate(s),-B,B)
    # Machine-scale bracket backup if the nominal nearly-affine Newton clock stalls.
    if np.any(np.abs(arc(s)-z0)>3e-13):
        lo=np.full_like(z0,-B);hi=np.full_like(z0,B)
        for _ in range(55):
            mid=(lo+hi)/2.;below=arc(mid)<z0
            lo=np.where(below,mid,lo);hi=np.where(below,hi,mid)
        s=(lo+hi)/2.
    unit=jet.Jet(s,a=1.)
    w=clock(unit)
    v=1.-4.*np.sin(delta/2.)**2*w*(1.-w)
    rate_value=scale*v.v**(DEGREE//2)
    rate_prime=scale*(DEGREE//2)*v.v**(DEGREE//2-1)*v.a
    ss=z.chain(s,1./rate_value,-rate_prime/rate_value**3)
    ss=jet.select(z.v< -B,-B,jet.select(z.v>B,B,ss))
    w=clock(ss)
    c0=1.-2.*np.sin(delta/2.)**2*w
    s0=np.sin(delta)*w
    # Six squarings give the real and imaginary parts of the same degree-64 polynomial.
    for _ in range(6):
        c0,s0=c0*c0-s0*s0,2.*c0*s0
    norm=jet.root(c0*c0+s0*s0)
    ctan,stan=c0/norm,s0/norm
    u=clamp((B-ss)/RAMP)
    lc=eval_poly(u,cos_p.ramp_integral);ls=eval_poly(u,sin_p.ramp_integral)
    jc=cos_p.prefix(ss,fc,ct*lc+st*ls)
    js=sin_p.prefix(ss,fs,st*lc-ct*ls)
    ny=scale*js;nz=-B+scale*jc
    ny=jet.select(z.v< -B,0.,jet.select(z.v>B,scale*fs+(z-B)*st,ny))
    nz=jet.select(z.v< -B,z,jet.select(z.v>B,-B+scale*fc+(z-B)*ct,nz))
    ctan=jet.select(z.v< -B,1.,jet.select(z.v>B,ct,ctan))
    stan=jet.select(z.v< -B,0.,jet.select(z.v>B,st,stan))
    return ny,nz,ctan,stan


def evaluate(chart,a,u,t):
    if not 0.<=t<=1.:
        raise ValueError('phase outside the material path')
    ref=original.evaluate(chart,a,u,0.)
    if t==0.:
        return ref
    old=np.stack([ref[k] for k in original.JET],axis=-2)
    x,y,z=(jet.Jet(*(old[...,i,j] for i in range(6))) for j in range(3))
    ny,nz,c,s=axial_parameters(z,float(t))
    xyz=(x,ny+(y+C)*c-C,nz-(y+C)*s)
    return {key:np.stack([np.broadcast_to(item.parts()[i],np.shape(x.v)) for item in xyz],axis=-1)
            for i,key in enumerate(original.JET)}
