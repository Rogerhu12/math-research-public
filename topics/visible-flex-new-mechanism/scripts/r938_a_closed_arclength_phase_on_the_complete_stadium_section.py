"""Positive circulation of the full closed meridian, including both material derivatives."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BPoly
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import constant,prod,compose
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import S
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import L,R,W,SIGMA,START,theta,hinge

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

def inverse_length(l,g,a):
    c,k,P=arclength_constants()
    l=l-constant(P*np.floor(l[:,0]/P))
    shift=g*(a*R*np.pi)
    m=l[:,0];s=shift[:,0]
    top=(m>=c)&(m<2*k-c+s);bottom=(m>=2*k+c+s)&(m<P-c)
    u=constant(np.zeros(len(m)));h=u.copy()
    for side,use in ((1,top),(-1,bottom)):
        if not use.any():continue
        ell=l[use];gg=g[use]*(a*R)
        target=constant(k)+np.pi*gg-ell if side==1 else ell-constant(3*k)-np.pi*gg
        lo=np.full(len(ell),-L/2);hi=np.full(len(ell),L/2)
        for _ in range(54):
            x=(lo+hi)/2;mask=x+side*gg[:,0]*theta(x)[0]<target[:,0]
            lo=np.where(mask,x,lo);hi=np.where(mask,hi,x)
        xx=constant((lo+hi)/2);ang,d,dd=theta(xx[:,0]);den=1+side*gg[:,0]*d
        def res():return xx+side*prod(gg,compose(xx,ang,d,dd))-target
        xx[:,1:3]-=res()[:,1:3]/den[:,None]
        xx[:,3:]-=res()[:,3:]/den[:,None]
        u[use]=xx;h[use]=constant(np.full(len(xx),side*R))
    for mask,su,sh,b,sg,sub in (
        (m<c,1,1,0.,1,False),
        ((m>=2*k-c+s)&(m<2*k+s),-1,1,2*k,-1,True),
        ((m>=2*k+s)&(m<2*k+c+s),-1,-1,2*k,1,True),
        (m>=P-c,1,-1,P,-1,False)):
        if not mask.any():continue
        x=sg*(l[mask]-constant(b)-(shift[mask] if sub else 0.))
        tt,hh=cap_point(x)
        u[mask]=su*(constant(L/2)+tt);h[mask]=sh*hh
    return u,h

def registered_material(material,t,a1):
    y=material[:,:,1];ids=np.flatnonzero(abs(y[:,0])<.018)
    if not len(ids):return material.copy()
    u,y,h=np.moveaxis(material[ids],-1,0)
    v=timesign(y,np.where(y[:,0]>=0.,1.,-1.))
    x=(constant(.018)-v)/.010;q=np.clip(x[:,0],0.,1.)
    g=compose(x,S(q),30*q*q*(1-q)**2,60*q*(1-q)*(1-2*q))
    a=START+(a1-START)*S(t)
    ang,d,dd=theta(u[:,0]);theta0=compose(u,ang,d,dd)
    c,k,P=arclength_constants()
    l=unbent_length(u,h)+prod(g,START*R*(constant(np.pi)-theta0)+constant(S(t)*(k+a1*R*np.pi/2)))
    U,H=inverse_length(l,g,a)
    out=material.copy();out[ids]=np.stack((U,y,H),axis=-1)
    return out
