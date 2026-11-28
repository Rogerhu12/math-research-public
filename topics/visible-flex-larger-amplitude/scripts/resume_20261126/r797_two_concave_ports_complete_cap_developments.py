#!/usr/bin/env python3
"""R797. One nonzero-pitch strip through both complete pre-roll/turn/lips and two entire cambered cap developments."""
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly
import r787_preloaded_two_complete_caps_and_four_returning_meridians as g
from r742_tilted_disk_two_jets import J,unary,trig,cap_s7,gather
import r792_full_width_rectifying_center_shooting as rib
R=.26*.875*2/np.pi
Q=.0003
Y=np.array([0.,1.,0.]);BETA=.1425
def params(ph,maximum):
    delta=maximum*g.old.prior.smooth(ph/.90);return np.cos(delta),np.sin(delta),Q*np.sin(delta)
@lru_cache(maxsize=128)
def label(beta,order):
    a,b=.30,.56
    for _ in range(54):
        m=(a+b)/2
        if g.m.old.disk.beta(np.asarray(m))<beta:a=m
        else:b=m
    P=rib.domain(order)[0]
    return P-float(g.m.flat_material_s(np.array([(a+b)/2]),order=order)[0])
@lru_cache(maxsize=32)
def center(order):
    q,n=g.wall.parts(J(np.array([label(BETA,order)])),order)
    return np.array([q[0].v[0]+R*n[0].v[0],0.,q[1].v[0]+R*n[1].v[0]])
def material(s,order):
    return BETA-(s-label(BETA,order))/R
def gate(s,order):
    b=material(s,order)
    return cap_s7((b-.14210)/.00005)*cap_s7((.14290-b)/.00005)
def scalar_r(w,o):
    # w is distance outwards after reaching the physical cylinder's + or - axial end.
    w=np.asarray(w);k=np.clip(w,0.,g.T)
    al,ap,_,_=g.angles(k,0.)
    d=g.integrate(k,g.RANGES,lambda x:np.stack((np.zeros_like(x),np.sin(g.angles(x,0.)[0])),
                                                axis=-1),o)[...,1]
    act=w>0
    return R+d,np.where(act,np.sin(al),0.),np.where(act,np.cos(al)*ap,0.),np.where(act,np.cos(al),1.)
def speeds(r,co,c,a,p):
    zv=np.sqrt(np.maximum(0.,c*c*co*co+a*a*(1-Q*Q/r**2)))
    return -p*zv/(c*(r*r-p*p)),zv
def radial_jet(v,ph,maximum,o):
    c,a,p=params(ph,maximum);av=np.abs(v.v);side=np.sign(v.v);r,d,dd,co=scalar_r(av-g.B,o)
    rr=unary(v,r,side*d,dd)
    av0=np.minimum(av,g.B);ip,iz=speeds(np.asarray(R),1.,c,a,p)
    def integr(x):
        rr,dd,_,initial=scalar_r(x,o);vp,vz=speeds(rr,initial,c,a,p)
        return np.stack((vp,vz-initial),axis=-1)
    arr=g.integrate(np.maximum(av-g.B,0.),g.RANGES,integr,o)
    pv,zv=speeds(r,co,c,a,p)
    initial=g.meridians(J(np.clip(av-g.B,0.,g.T)),0.,o)[0].v
    if not ph:
        al,ap,_,_=g.angles(np.clip(av-g.B,0,g.T),0.);zvv=np.where(av>g.B,-np.sin(al)*ap*side,0.)
    else:
        zvv=(p*p*(side*d)/r**3-c*c*(side*d)*dd)/zv
    pvv=-p/c*(zvv/(r*r-p*p)-zv*2*r*(side*d)/(r*r-p*p)**2)
    psi=unary(v,side*(av0*ip+arr[...,0]),pv,pvv);z=unary(v,side*(av0*iz+initial+arr[...,1]),zv,zvv)
    radius=c*g.sqrtj(rr*rr-p*p)
    return radius,psi,z
def strip(s,v,ph,maximum,o):
    c,a,p=params(ph,maximum);radius,psi,z=radial_jet(v,ph,maximum,o)
    phi=material(s,o)-np.pi/2;cc,ss=trig(phi/c+psi);O=center(o)
    return O[0]+radius*cc,p*phi+z,O[2]-radius*ss
def atanjet(x,y):
    n=x.v*x.v+y.v*y.v;v=np.arctan2(y.v,x.v);ps=(x.v*y.s-y.v*x.s)/n;pa=(x.v*y.a-y.v*x.a)/n
    ns=2*(x.v*x.s+y.v*y.s);na=2*(x.v*x.a+y.v*y.a)
    return J(v,ps,pa,(x.v*y.ss-y.v*x.ss-ps*ns)/n,
             (x.a*y.s+x.v*y.sa-y.a*x.s-y.v*x.sa-ps*na)/n,(x.v*y.aa-y.v*x.aa-pa*na)/n)
def er(x):return np.array([np.cos(x),0.,-np.sin(x)])
def et(x):return np.array([-np.sin(x),0.,-np.cos(x)])
def smooth16(j):
    from math import comb
    from scipy.special import betainc
    x=np.clip(j.v,0.,1.);C=31*comb(30,15)
    return unary(j,betainc(16,16,x),C*(x*(1-x))**15,15*C*(x*(1-x))**14*(1-2*x))

def spherical_gate(theta):
    z=theta+np.pi
    return smooth16((z-.139)/.002)*smooth16((.146-z)/.002)
@lru_cache(maxsize=120)
def capframe(sign,ph,maximum,o):
    c,a,p=params(ph,maximum);q=sign*Q;az=sign*a;base=g.B+float(g.meridians(J(np.asarray(g.T)),0.,o)[0].v)
    endv=J(np.asarray(sign*(g.B+g.T)),s=1.);r,psi,h=radial_jet(endv,ph,maximum,o)
    rt=R+float(g.meridians(J(np.asarray(g.T)),0.,o)[1].v);v=np.sqrt(rt*rt-q*q);beta=np.arctan2(v,q)
    azimuth=psi.v+beta/c-np.arctan2(v,q*c);yz=h.v+p*beta-az*v
    th=BETA-np.pi;w=th/c+azimuth
    T=c*et(w)+az*Y;V=-er(w);N=np.cross(T,V)
    gamma=q*c*c*er(w)+(yz+p*th)*Y
    def rhs(th,z):
        dT,dV,dN,dG=z.reshape(4,3);k=az/c*spherical_gate(J(np.asarray(th))).v
        return np.r_[dV,-dT+k*(Y+dN),-k*(-er(th)+dV),q*dT]
    def pieces(start,end,init):
        # Include all compact transition boundaries in both directed integrations.
        inner=[z-np.pi for z in (.139,.141,.144,.146) if min(start,end)<z-np.pi<max(start,end)]
        points=[start,*sorted(inner,reverse=end<start),end];state=init;nodes=[];values=[]
        for l,r in zip(points,points[1:]):
            xx=np.linspace(l,r,max(5,int(np.ceil(abs(l-r)*o*3))+1))
            res=solve_ivp(rhs,(l,r),state,t_eval=xx,method="DOP853",atol=7e-14,rtol=5e-13,max_step=.07)
            if not res.success:raise ArithmeticError(res.message)
            nodes.extend(xx[:-1]);values.extend(res.y.T[:-1]);state=res.y[:,-1]
        return np.r_[nodes,end],np.vstack([*values,state])
    tip=np.r_[T-et(th),V+er(th),N-Y,gamma-q*er(th)-sign*base*Y];l,vl=pieces(th,-2*np.pi,tip);r,vr=pieces(th,np.pi,tip)
    nodes=np.r_[l[::-1],r[1:]];values=np.concatenate((vl[::-1],vr[1:])).reshape(-1,4,3)
    words=[[],[],[]]
    for th,(dT,dV,dN,dG) in zip(nodes,values):
        T=et(th)+dT;V=-er(th)+dV;N=Y+dN
        gate=spherical_gate(J(np.asarray(th),s=1.));k=az/c*gate.v;kp=az/c*gate.s
        words[0].append([dG,q*dT,q*dV])
        words[1].append([dT,dV,-dT+k*N])
        words[2].append([dN,-k*V,-kp*V+k*T-k*k*N])
    return tuple(BPoly.from_derivatives(nodes,ls) for ls in words)
def sample(p,j):
    a,b,c=(p(j.v,i) for i in range(3))
    return [unary(j,x,y,z) for x,y,z in zip(a.T,b.T,c.T)]
def full_cap(x,z,mark,sign,ph,maximum,o):
    O=center(o);X=x-O[0];Z=z-O[2];r=g.sqrtj(X*X+Z*Z);q=sign*Q
    v=g.sqrtj(r*r-q*q);d=q/(r.v*v.v)
    beta=unary(r,np.arctan2(v.v,q),d,-q*(2*r.v*r.v-q*q)/(r.v*r.v*v.v**3))
    th=atanjet(X,-Z)-beta
    D,T,N=(sample(s,th) for s in capframe(sign,ph,maximum,o))
    base=sign*(g.B+float(g.meridians(J(np.asarray(g.T)),0.,o)[0].v))
    return tuple(j+D[i]+v*T[i]+sign*mark*N[i] for i,j in enumerate((x,base+sign*mark,z)))
