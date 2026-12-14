"""R851 whole-period unit tangents, fixed tetrahedral directions, and curvature-reserve controls."""
import numpy as np
from numpy.polynomial import chebyshev as cheb
import periodic_tail_lip_field as periodic

L=.72
H=.40
YMAX=.35


def size(sp):
    return periodic.size(sp)


def lift(z,sp):
    return periodic.lift(z,sp)


def gate(s):
    # Four transverse reserves, including true end neighborhoods. There is
    # no reserved angular interval on either lip.
    size=np.asarray(s).shape
    value=np.ones(size)
    deriv=np.zeros(size)
    for center in (0.,.38,.62,1.):
        d=s-center
        a=np.clip((abs(d)-.002)/.026,0.,1.)
        h=a**3*(10+a*(-15+6*a))
        hp=30*a**2*(1-a)**2*np.sign(d)/.026
        deriv=deriv*h+value*hp
        value*=h
    return value,deriv


def radial(s,n):
    g,dg=gate(s)
    v=cheb.chebvander(2*s-1,n-1)
    dv=np.zeros_like(v)
    for i in range(1,n):
        k=np.zeros(i+1);k[-1]=1.
        dv[...,i]=2*cheb.chebval(2*s-1,cheb.chebder(k))
    return g[...,None]*v,dg[...,None]*v+g[...,None]*dv


def smoothstep(a):
    a=np.clip(a,0.,1.)
    return a**4*(35+a*(-84+a*(70-20*a))),140*a**3*(1-a)**3


def base_angles(s,theta):
    def turn(t):
        t=np.clip(t,0.,1.)
        return (1-(1-t)**5*(1+5*t)),30*t*(1-t)**4
    left=s<=.38;right=s>=.62
    f,df=turn(np.where(left,s/.38,(1-s)/.38))
    phi=np.where(left,np.pi/2*f,np.where(right,np.pi-np.pi/2*f,np.pi/2))
    phis=np.where(left|right,np.pi/2*df/.38,0.)
    h,dh=smoothstep((s-.38)/.24)
    eta=theta*(1-2*h)
    etas=-2*theta*dh/.24
    return phi,phis,eta,etas


class Angles:
    def __init__(self,s,theta,word,derivative):
        phi,phis,eta,etas=base_angles(s,theta)
        u,v,q=np.moveaxis(word,-1,0)
        us,vs,_=np.moveaxis(derivative,-1,0)
        a=np.tanh(u);ap=1-a*a
        b=np.tanh(np.arctanh(eta/YMAX)+v);bp=1-b*b
        self.log_base=2.4*np.tanh(q)
        self.log_der=2.4*(1-np.tanh(q)**2)
        self.phi=phi+np.sin(phi)*a
        self.eta=YMAX*b
        self.phis=phis*(1+np.cos(phi)*a)+np.sin(phi)*ap*us
        speed=etas/(YMAX*(1-(eta/YMAX)**2))+vs
        self.etas=YMAX*bp*speed
        self.pu=np.sin(phi)*ap
        self.psu=phis*np.cos(phi)*ap-2*np.sin(phi)*a*ap*us
        self.ev=YMAX*bp
        self.esv=-2*YMAX*b*bp*speed
        P=self.phi;E=self.eta
        self.T=np.stack((np.cos(P),np.sin(P)*np.cos(E),np.sin(P)*np.sin(E)),axis=-1)
        self.tp=np.stack((-np.sin(P),np.cos(P)*np.cos(E),np.cos(P)*np.sin(E)),axis=-1)
        self.te=np.stack((0*P,-np.sin(P)*np.sin(E),np.sin(P)*np.cos(E)),axis=-1)
        self.ts=self.tp*self.phis[...,None]+self.te*self.etas[...,None]
        self.speed=np.sqrt(self.phis**2+(np.sin(P)*self.etas)**2+1e-10)
        self.kp=np.sin(P)*np.cos(P)*self.etas**2/self.speed
        self.kps=self.phis/self.speed
        self.kes=np.sin(P)**2*self.etas/self.speed

    def forward(self,x,xs):
        u,v,q=np.moveaxis(x,-1,0);us,vs,_=np.moveaxis(xs,-1,0)
        dp=self.pu*u;de=self.ev*v
        ds=self.psu*u+self.pu*us;es=self.esv*v+self.ev*vs
        return self.tp*dp[...,None]+self.te*de[...,None],self.log_der*q,self.kp*dp+self.kps*ds+self.kes*es

    def transpose(self,t,log,speed):
        p=(t*self.tp).sum(axis=-1)+speed*self.kp
        e=(t*self.te).sum(axis=-1)
        ps=speed*self.kps;es=speed*self.kes
        x=np.stack((self.pu*p+self.psu*ps,self.ev*e+self.esv*es,self.log_der*log),axis=-1)
        xs=np.stack((self.pu*ps,self.ev*es,0*ps),axis=-1)
        return x,xs


def quadrature(sp,level):
    n=max(24,round(sp["radial_quadrature"]*level)*4)
    points=[0.,1.]
    for x in (0.,.38,.62,1.):
        points.extend(np.clip(x+np.array([-.028,-.002,0.,.002,.028]),0.,1.).tolist())
    s=np.unique(np.round(np.r_[np.linspace(0.,1.,n+1),points],14))
    ds=np.diff(s)
    w=np.zeros_like(s);w[:-1]+=ds/2;w[1:]+=ds/2
    return s,w


def clock(t):
    old,oldp,oldpp=periodic.core.clock(t)
    factor=(L-1)/(periodic.core.L-1)
    return t+factor*(old-t),1+factor*(oldp-1),factor*oldpp


# Shared formulas receive the calling model and its original dependencies.
def shared_stop(comb, x):
    z=np.clip(x,0.,1.);d=np.minimum(z,1-z)
    # Integral of t^6(1-t)^6, symmetric evaluation at the two ends.
    f=np.zeros_like(d)
    for k in range(7):
        f+=((-1)**k*comb(6,k)/(7+k))*d**(7+k)
    return np.where(z<=.5,12012*f,1-12012*f),12012*(z*(1-z))**6


def shared_central_angles(stop, s, theta):
    # Quadratic physical turn at the two new true rims, with high-order
    # complete stops where a surface-normal cubic jump must be absent.
    first=s<=.38;last=s>=.62
    y=np.clip(np.where(first,s/.38,(1-s)/.38),0,1)
    f=1-(1-y)**8*(1+8*y);df=72*y*(1-y)**7
    b,bp=stop((s-.38)/.24)
    phi=np.where(first,np.pi/2*f,np.where(last,np.pi-np.pi/2*f,np.pi/2))
    return phi,np.where(first|last,np.pi/2*df/.38,0.),theta*(1-2*b),-2*theta*bp/.24


def shared_extra_local(L, SLEEVE, clock):
    ar=np.unique(np.r_[SLEEVE*np.array([0.,.125,.25,.50,.75,.875,1.,1.05]),
                       L-SLEEVE*np.array([0.,.125,.25,.50,.75,.875,1.,1.05])])
    lo=np.zeros_like(ar);hi=np.ones_like(ar)
    for _ in range(50):
        m=(lo+hi)/2;v=clock(m)[0]
        lo=np.where(v<ar,m,lo);hi=np.where(v<ar,hi,m)
    return (lo+hi)/2


def shared_trace(central_angles, s, theta):
    phi,ps,eta,es=central_angles(s,theta)
    p=np.cos(phi);q=np.sin(phi);c=np.cos(eta);h=np.sin(eta)
    T=np.stack(np.broadcast_arrays(p,q*c,q*h),axis=-1)
    ts=np.stack(np.broadcast_arrays(-q*ps,p*c*ps-q*h*es,p*h*ps+q*c*es),axis=-1)
    return T,ts,np.hypot(ps,q*es)


def shared_primitive(R, central_angles, s, theta):
    phi,_,eta,_=central_angles(s,theta)
    c=np.cos(theta);v=np.sin(theta)
    left=s<=.38;right=s>=.62
    mass=np.where(left,phi,np.where(right,phi+2*theta,np.pi/2+theta-eta))
    x=np.where(left|right,np.sin(phi),1.)
    y=np.where(left,(1-np.cos(phi))*c,np.where(right,c+2*v-c*np.cos(phi),c+v-np.sin(eta)))
    z=np.where(left,(1-np.cos(phi))*v,np.where(right,v+v*np.cos(phi),v+np.cos(eta)-c))
    return R*mass,R*np.stack(np.broadcast_arrays(x,y,z),axis=-1)


def shared_arc_init(R, primitive, trace, self, s, p, l, theta):
    self.s=s;self.dx=np.diff(s)[:,None];self.q=q=np.arange(p.shape[1])[None,:]
    previous=primitive(s[:,None],theta)[0]
    seg=self.dx*(p[:-1]+p[1:])/2
    cum=np.vstack((np.zeros((1,p.shape[1])),np.cumsum(seg,axis=0)))+previous
    ix=np.stack([np.searchsorted(cum[:,k],l,side="right")-1 for k in range(p.shape[1])],axis=1)
    self.i=i=np.clip(ix,0,len(s)-2);step=self.dx[i,0];node=s[i]
    a=p[i,q];b=p[i+1,q];goal=l[:,None]-cum[i,q]
    t=np.clip(goal/np.maximum(cum[i+1,q]-cum[i,q],1e-300),0,1)
    lo=np.zeros_like(t);hi=np.ones_like(t)
    for _ in range(30):
        sq=node+step*t;pre=primitive(sq,theta)[0]-previous[i,q]
        v=pre+step*t*(a+(b-a)*t/2)-goal
        if np.max(abs(v))<3e-14:break
        speed=R*trace(sq,theta)[2]+a+(b-a)*t
        lo=np.where(v<0,t,lo);hi=np.where(v>0,t,hi)
        cand=t-v/np.maximum(step*speed,1e-300)
        t=np.where(abs(v)<1e-14,t,np.where((cand>lo)&(cand<hi),cand,(lo+hi)/2))
    self.t=t;self.sq=node+step*t
    T,ts,speed=trace(self.sq,theta)
    self.true=T;self.ts=ts;self.pre_speed=R*speed
    P,self.pre_pos=primitive(self.sq,theta)
    self.pq=self.pre_speed+a+(b-a)*t
    self.inverse_error=float(np.max(abs(P-previous[i,q]+step*t*(a+(b-a)*t/2)-goal)))
    self.left=step*t*(1-t/2);self.right=step*t*t/2


def shared_arc_init_feedback(R, primitive, trace, self, s, p, l, theta):
    self.s=s;self.dx=np.diff(s)[:,None];self.q=q=np.arange(p.shape[1])[None,:]
    previous=primitive(s,theta)[0]
    seg=self.dx*(p[:-1]+p[1:])/2
    cum=np.vstack((np.zeros((1,p.shape[1])),np.cumsum(seg,axis=0)))+previous[:,None]
    ix=np.stack([np.searchsorted(cum[:,k],l,side="right")-1 for k in range(p.shape[1])],axis=1)
    self.i=i=np.clip(ix,0,len(s)-2);step=self.dx[i,0];node=s[i]
    a=p[i,q];b=p[i+1,q];goal=l[:,None]-cum[i,q]
    t=np.clip(goal/np.maximum(cum[i+1,q]-cum[i,q],1e-300),0,1)
    lo=np.zeros_like(t);hi=np.ones_like(t)
    for _ in range(30):
        sq=node+step*t;pre=primitive(sq,theta)[0]-previous[i]
        v=pre+step*t*(a+(b-a)*t/2)-goal
        if np.max(abs(v))<3e-14:break
        speed=R*trace(sq,theta)[2]+a+(b-a)*t
        lo=np.where(v<0,t,lo);hi=np.where(v>0,t,hi)
        cand=t-v/np.maximum(step*speed,1e-300)
        t=np.where(abs(v)<1e-14,t,np.where((cand>lo)&(cand<hi),cand,(lo+hi)/2))
    self.t=t;self.sq=node+step*t
    T,ts,speed=trace(self.sq,theta)
    self.true=T;self.ts=ts;self.pre_speed=R*speed
    P,self.pre_pos=primitive(self.sq,theta)
    self.pq=self.pre_speed+a+(b-a)*t
    self.inverse_error=float(np.max(abs(P-previous[i]+step*t*(a+(b-a)*t/2)-goal)))
    self.left=step*t*(1-t/2);self.right=step*t*t/2


def shared_beam_directional(self, z):
    angular=self.angular_word(z)
    angle=angular[:,0,0]*self.yaw_sensitivity
    W=self.evaluate(self.rb,angular[:,1:])[...,0]
    dp=self.d.forward(None,W,None)
    ds=-self.arc.integral(dp[...,None])[...,0]/self.arc.pq
    dx=self.arc.integral(self.A.T*dp[...,None])+self.vel*ds[...,None]
    mask=self.active[:,None,None]
    return (self.localize(dx)+self.yaw_x*angle[None,:,None])*mask,(self.localize(self.arc.ts*ds[...,None])+self.yaw_u*angle[None,:,None])*mask


def shared_beam_pull(self, position, tangent):
    mask=self.active[:,None,None]
    x=self.pull_local(position)*mask;t=self.pull_local(tangent)*mask
    h=(np.sum(x*self.vel,axis=-1)+np.sum(t*self.arc.ts,axis=-1))/self.arc.pq
    fp=np.sum(self.arc.adjoint(x)*self.A.T,axis=-1)-self.arc.adjoint(h[...,None])[...,0]
    w=self.pull_word(self.rb,self.d.transpose(fp)[1][...,None])
    g=self.yaw_sensitivity*np.sum((position*self.yaw_x+tangent*self.yaw_u)*mask,axis=(0,2))
    extra=np.einsum("q,qk->k",g,self.ab,optimize=True)[None,:,None,None]*self.tb[None,None,:,None]
    return np.concatenate((extra,w),axis=0)
