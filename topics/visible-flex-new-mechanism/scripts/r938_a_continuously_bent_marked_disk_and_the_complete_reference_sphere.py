"""Two material derivatives of the complete marked disk, rounded return, and actual Enneper cap."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BPoly
from r859_material_two_jets_with_variations import Jet,lift,variable,bernstein
from math import pi

HARD_SCALE=1.

def configure(scale):
    global HARD_SCALE
    HARD_SCALE=float(scale)
    if HARD_SCALE<1:raise ValueError("invalid physical Enneper scale")

EXT=.505
R=1.005
Z=-1.
START=-.1
RAD=.34
EPS=1/256
MAXANGLE=pi/2-1/1024
MUMIN=1/512
WALLRAD=.30
MARKS=((-0.54,0.,1/64,1/4,2.**-41),(-.43,.09,1/80,1/3,2.**-42),(-.52,.17,1/96,2/5,2.**-43))
ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

def S(x):
    t=np.clip(x,0,1)
    return t**3*(10+t*(-15+6*t))

def IS(x):
    t=np.clip(x,0.,1.)
    return t**4*(2.5+t*(-3+t))+np.maximum(x-1.,0.)

def compose(j,v,d,dd):return lift(j).series(v,d,dd/2,0.,0.,0.)

def flat_weight(y):
    a=y.value;t=np.clip((-.28-a)/.72,0.,1.);mask=(a> -1)&(a<-.28)
    return compose(y,S(t),np.where(mask,-30*t*t*(1-t)**2/.72,0.),
                   np.where(mask,60*t*(1-t)*(1-2*t)/.72**2,0.))

@lru_cache(maxsize=128)
def profile(radius,angle,mult):
    ell=radius*angle+EPS
    joins=np.array([0.,EPS,ell-EPS,ell])
    knots=np.unique(np.concatenate([np.linspace(u,v,17) for u,v in zip(joins[:-1],joins[1:])]))
    a=mult*(EPS*IS(knots/EPS)-EPS*IS((knots-(ell-EPS))/EPS))/radius
    d=mult*(S(knots/EPS)-S((knots-ell+EPS)/EPS))/radius
    def dS(x):
        t=np.clip(x,0.,1.);return 30*t*t*(1-t)**2
    dd=mult*(dS(knots/EPS)-dS((knots-ell+EPS)/EPS))/(radius*EPS)
    a[[0,-1]]=[0.,mult*angle];d[[0,-1]]=0.;dd[[0,-1]]=0.
    ca,sa=np.cos(a),np.sin(a)
    if angle==pi/2 and mult==1.:ca[-1]=0.;sa[-1]=1.
    jets=([ca,-sa*d,-ca*d*d-sa*dd],[sa,ca*d,-sa*d*d+ca*dd])
    primitives=[]
    for values in jets:
        poly=BPoly.from_derivatives(knots,np.transpose(values))
        primitives.append(poly.antiderivative())
    return ell,primitives

def integral(j,radius,angle,mult):
    ell,raw=profile(radius,angle,mult);x=j.value;t=np.clip(x,0.,ell);out=[]
    for i,pol in enumerate(raw):
        pre=(1.,0.)[i];post=(np.cos(mult*angle),np.sin(mult*angle))[i]
        if angle==pi/2 and mult==1.:post=(0.,1.)[i]
        value=pol(t)-pol(0.)+np.minimum(x,0.)*pre+np.maximum(x-ell,0.)*post
        d=np.where(x<0,pre,np.where(x>ell,post,pol.derivative()(t)))
        dd=np.where((x>0)&(x<ell),pol.derivative(2)(t),0.)
        out.append(compose(j,value,d,dd))
    return out

def vertical_fraction(t):
    e=1/32;y=t.value
    v=(e*IS(y/e)-e*IS((y-1+e)/e))/(1-e)
    d=(S(y/e)-S((y-1+e)/e))/(1-e)
    q=np.clip(y/e,0.,1.);p=np.clip((y-1+e)/e,0.,1.)
    dd=30*(q*q*(1-q)**2-p*p*(1-p)**2)/(e*(1-e))
    return compose(t,v,d,dd)

def choose(mask,a,b):return tuple(lift(x).where(mask,y) for x,y in zip(a,b,strict=True))

@lru_cache(maxsize=1)
def layout():
    ell,pol=profile(WALLRAD,pi/2,1.)
    h=float(pol[1](ell)-pol[1](0.));l=1-2*h
    return (R,R+ell,R+ell+l,R+2*ell+l,R+2*ell+l+R)

def glyph(u,v):
    result=Jet(0.)
    for x,y,r,g,h in MARKS:
        xx=(u-x)/r;yy=(v-y)/r;l=xx*xx+yy*yy;a=l.value
        inside=a<1.;f=np.clip(a,0.,1.);ex=1+g/2
        # l**(ex-2) diverges at the mark center. Its second-order chain
        # factor Dl tensor Dl vanishes there, and the spatial limit is zero.
        safe=np.where(f>0,f,1.);val=f**ex
        q=compose(l,val,ex*f**(ex-1),np.where(f>0,ex*(ex-1)*safe**(ex-2),0.))
        mark=-h*(1-l)**4*(1+q);result=result+mark.where(inside,0.)
    return result

def base(s,p):
    t=s.value;k0,k1,k2,k3,end=layout();sn,cs=p.sincos();sn3,cs3=(3*p).sincos()
    cv=(2*p).sincos()[1];w=R-EXT;v=(s-EXT)/w
    # Evaluate each polynomial only on its own closed interval.
    v=v.where((t>=EXT)&(t<=R),0.)
    a0=EXT**3/3;a1=a0+w*EXT**2/8;a2=2*a1-a0+w*w*2*EXT/56
    z0=EXT**2;z1=z0+w*2*EXT/8;z2=2*z1-z0+w*w*2/56
    a=bernstein([a0,a1,a2,.076,.055,.025,0.,0.,0.],v)
    height=bernstein([z0,z1,z2,.375,.355,.34,.34,.34,.34],v)
    a=(s**3/3).where(t<=EXT,a);height=(s*s).where(t<=EXT,height)
    a=a/HARD_SCALE**2;height=height/HARD_SCALE;edge_height=.34/HARD_SCALE
    top=(s*cs-a*cs3,s*sn+a*sn3,height*cv)
    h=profile(WALLRAD,pi/2,1.)[1][1]
    ell=k1-k0;jend=float(h(ell)-h(0.))
    ru,zu=integral(s-k0,WALLRAD,pi/2,1.);rad=R+ru
    y=(s-k1)/(k2-k1);fr=vertical_fraction(y)
    xend=float(profile(WALLRAD,pi/2,1.)[1][0](ell)-profile(WALLRAD,pi/2,1.)[1][0](0.))
    side=((R+xend)*cs,(R+xend)*sn,edge_height*cv*(1-fr)-jend-(s-k1))
    ra,za=integral(k3-s,WALLRAD,pi/2,1.)
    bottom=((end-s)*cs,(end-s)*sn,Jet(Z))
    pieces=choose(t<=k3,((R+ra)*cs,(R+ra)*sn,Z+za),bottom)
    pieces=choose(t<=k2,side,pieces)
    pieces=choose(t<=k1,(rad*cs,rad*sn,edge_height*cv-zu),pieces)
    return choose(t<=k0,top,pieces)

def field(radius,phi,time):
    s=variable(np.asarray(radius,float)[:,None],(1,0,0))
    p=variable(np.asarray(phi,float)[None,:],(0,1,0))
    x,y,z=base(s,p);mu=MUMIN+(1-MUMIN)*time
    c,j=integral(x-START,RAD,MAXANGLE,mu)
    low=z-flat_weight(z)*j
    result=(x+flat_weight(low)*(START+c-x),y,low)
    mark=glyph(x,y).where(s.value>=layout()[3],0.)
    result=(result[0],y,result[2]+mark)
    shape=(len(radius),len(phi));return np.stack([np.stack([np.broadcast_to(w.at(a,b),shape) for w in result],axis=-1)
                                                 for a,b in ORD],axis=2)

def poles(time):
    mu=MUMIN+(1-MUMIN)*time;c,j=integral(Jet(-START),RAD,MAXANGLE,mu)
    dx=variable(np.asarray(-START),(1,0,0));cx,jx=integral(dx,RAD,MAXANGLE,mu)
    C=float(cx.at(1,0));J=float(jx.at(1,0));n=np.array([-J,0.,-C])/np.hypot(C,J)
    return np.array([[0.,0.,0.],[START+float(c.value),0.,Z-float(j.value)]]),np.array([[0.,0.,1.],n])
