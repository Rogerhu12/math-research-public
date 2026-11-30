"""One spatial section from a single closed position primitive. Its projected lifting term breaks half-period central symmetry."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BPoly
from r938_the_complete_translating_turn_and_its_longitudinal_material_inverse import (
    W,R,SIGMA,hinge,constant,prod,compose)

L=2*W
RC=np.sqrt(R*R-SIGMA*SIGMA/28)
HEIGHT=np.sqrt(R*R-hinge(np.array(SIGMA))[0])
ROUND_ARC=RC*np.arctan2(HEIGHT,SIGMA/2)

@lru_cache(maxsize=1)
def span():
    # Only this width-sigma arclength uses a finite speed. Its two endpoint speed germs agree.
    x=SIGMA/2
    speed=RC/HEIGHT
    first=RC*x/HEIGHT**3
    second=RC/HEIGHT**3+3*RC*x*x/HEIGHT**5
    return BPoly.from_derivatives([0.,1.],[[1.,0.,0.],[speed,SIGMA*first,SIGMA**2*second]]).antiderivative()

def arclength_constants():
    V=span();c=ROUND_ARC+SIGMA*(V(1.)-V(0.));k=c+L/2
    return float(c),float(k),float(4*k)

def timesign(x,s):return x*np.asarray(s)[:,None]

def cap_arc(t,h):
    vals=t[:,0];out=constant(np.zeros(len(t)))
    circle=vals>=SIGMA
    if circle.any():
        z=(t[circle]-constant(SIGMA/2))+1j*h[circle]
        # The right closed quadrant is unwrapped at the tip. Both one-sided formulas have the same two-jet.
        val=z[:,0]
        out[circle]=RC*compose(z,np.log(val),1/val,-1/val**2).imag
    if (~circle).any():
        x=t[~circle]/SIGMA;s=np.clip(x[:,0],0.,1.);V=span()
        out[~circle]=compose(x,ROUND_ARC+SIGMA*(V(1.)-V(s)),-SIGMA*V(s,1),-SIGMA*V(s,2))
    return out

def unbent_length(u,h):
    c,k,P=arclength_constants();su=np.where(u[:,0]>=0.,1.,-1.);sh=np.where(h[:,0]>=0.,1.,-1.)
    t=timesign(u,su)-constant(L/2)
    up=sh>0;right=su>0;cap=t[:,0]>=0
    res=np.where(up[:,None],constant(k)-u,constant(3*k)+u)
    if cap.any():
        xx=cap_arc(t[cap],timesign(h[cap],sh[cap]))
        offset=np.where(up[cap],np.where(right[cap],0.,2*k),np.where(right[cap],P,2*k))
        sign=np.where(up[cap]==right[cap],1.,-1.)
        res[cap]=constant(offset)+timesign(xx,sign)
    return res

def cap_point(x):
    val=x[:,0];circle=val<=ROUND_ARC
    t=constant(np.zeros(len(x)));h=t.copy()
    if circle.any():
        ph=x[circle]/RC;v=ph[:,0];cs=np.cos(v);sn=np.sin(v)
        t[circle]=constant(SIGMA/2)+RC*compose(ph,cs,-sn,-cs)
        h[circle]=RC*compose(ph,sn,cs,-sn)
    if (~circle).any():
        xx=x[~circle];V=span();xx0=(xx[:,0]-ROUND_ARC)/SIGMA
        low=np.zeros(len(xx));high=np.ones(len(xx))
        for _ in range(52):
            m=(low+high)/2
            hit=V(1.)-V(m)>xx0
            low=np.where(hit,m,low);high=np.where(hit,high,m)
        v=(low+high)/2
        speed=V(v,1)
        tt=compose(xx,SIGMA*v,-1/speed,-V(v,2)/(SIGMA*speed**3))
        f,dp,dd=hinge(tt[:,0]);hh=np.sqrt(R*R-f)
        t[~circle]=tt;h[~circle]=compose(tt,hh,-dp/(2*hh),-dd/(2*hh)-dp**2/(4*hh**3))
    return t,h


def section_coordinates(p):
    c,k,period=arclength_constants();p=p-constant(period*np.floor(p[:,0]/period))
    v=p[:,0]
    y=constant(np.zeros(len(v)));h=y.copy()
    inside=(v>=c)&(v<2*k-c)
    y[inside]=constant(k)-p[inside];h[inside]=constant(R)
    inside=(v>=2*k+c)&(v<period-c)
    y[inside]=p[inside]-constant(3*k);h[inside]=constant(-R)
    for ids,yy,zz,at,orient in ((v<c,1,1,0.,1),((v>=2*k-c)&(v<2*k),-1,1,2*k,-1),
                                ((v>=2*k)&(v<2*k+c),-1,-1,2*k,1),(v>=period-c,1,-1,period,-1)):
        if ids.any():
            t,j=cap_point(orient*(p[ids]-constant(at)))
            y[ids]=yy*(constant(W)+t);h[ids]=zz*j
    return y,h

@lru_cache(maxsize=12)
def correction_profiles(amplitude):
    # On the opposite half-period the true two transverse components change sign.
    c,k,period=arclength_constants();half=period/2;om=2*np.pi/period
    knots=np.unique(np.r_[np.linspace(0.,half,257),ROUND_ARC,c,half-c,half-ROUND_ARC])
    p=constant(knots);p[:,1]=1.
    y,h=section_coordinates(p)
    v=amplitude*np.cos(2*om*knots);vp=-2*om*amplitude*np.sin(2*om*knots)
    scale=np.sqrt(1-v*v);mult=-v*v/(1+scale);der=-v*vp/scale
    # Tabulate the small plane correction only; the true meridian and its tiny hinge stay in the original field.
    curves=[]
    for x in (y,h):
        ys=np.column_stack((mult*x[:,1],mult*x[:,3]+der*x[:,1]))
        curves.append(BPoly.from_derivatives(knots,ys).antiderivative())
    return tuple(curves)

def profile(p,amplitude):
    c,k,period=arclength_constants();om=2*np.pi/period
    turns=np.floor(p[:,0]/period);l=p-constant(turns*period);second=l[:,0]>=2*k
    a=l-constant(np.where(second,2*k,0.));res=[]
    for primitive in correction_profiles(float(amplitude)):
        x=a[:,0]
        v=compose(a,primitive(x)-primitive(0.),primitive(x,1),primitive(x,2))
        v[second]=constant(primitive(2*k)-primitive(0.))-v[second]
        res.append(v)
    a=2*om*l;v=a[:,0]
    axial=amplitude/(2*om)*compose(a,np.sin(v),np.cos(v),-np.sin(v))
    return *res,axial
