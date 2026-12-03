"""Cubic-onset rotational metric and a curvature-dependent C2 world layer at a true developable cap."""
import numpy as np
from bbc97128_fixed_clock import Metric
from bbc97128_arclength_clock import clock
from bbc97128_free_polar_audit import Raw
from bbc97128_weak_cylindrical import SLOTS

def product(a,b):
    return np.stack((a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
                     a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],
                     a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
                     a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]))
def reciprocal(a):
    f=1/a[0]
    return np.stack((f,-a[1]*f**2,-a[2]*f**2,2*a[1]**2*f**3-a[3]*f**2,
                     2*a[1]*a[2]*f**3-a[4]*f**2,2*a[2]**2*f**3-a[5]*f**2))
def quint(q):
    return q**3*(10-15*q+6*q*q),30*q*q*(1-q)**2,60*q*(1-q)*(1-2*q)
def split_jet(a,one):
    return np.stack([v*one for v in a])

def compose(z,f,df,ddf):
    return np.stack((f,df*z[1],df*z[2],df*z[3]+ddf*z[1]**2,df*z[4]+ddf*z[1]*z[2],df*z[5]+ddf*z[2]**2))
def scalar(x):return np.array([x,0.,0.,0.,0.,0.])
def theta_frame(cap,Z):
    z=Z[0];_,_,_,a,k=cap.values(z);q=np.clip((abs(z)-cap.eta)/cap.ramp,0,1)
    kp=-cap.c*quint(q)[1]*np.sign(z)/cap.ramp
    A=compose(Z,a,k,kp);sa,ca=np.sin(a),np.cos(a)
    return compose(A,sa,ca,-sa),compose(A,ca,-sa,-ca)
def d3jet(d):return np.array([d**3,-3*d*d,0.,6*d,0.,0.])
def modes3(raw,u):
    t=[1.]
    blocks=[-Raw.at(raw,t,u,3,j)[:,0]/raw.l**3 for j in (0,1,2)]
    zero=np.zeros_like(blocks[0])
    return np.stack((blocks[0],zero,blocks[1],zero,zero,blocks[2]))
class Profile(Metric):
    def __init__(self,raw,nu):
        super().__init__(raw,nu);self.l=raw.l;self.cap=raw.endcap;self.h=raw.rho;self.jet_cache={};self.remainders={}
        self.third_u=modes3(raw,self.u)[2];self.local=min(raw.rho/8,self.cap.width/4,raw.l/raw.j)
        self.nodes,self.weights=np.polynomial.legendre.leggauss(8)
    def remainder(self,t):
        if t not in self.remainders:
            d=self.l*(1-t);u=self.u;s,c=np.sin(u),np.cos(u);R0=np.array([self.h+d,-1.,0.,0.,0.,0.])
            Z=R0[:,None]*c;S,C=theta_frame(self.cap,Z);ju=self.third_u
            tangent_dot=-S*s*ju[0]-C*s*ju[2];tangent_dot[0]-=c*ju[1]
            alpha=product(d3jet(d)/6,reciprocal(R0));P=2*tangent_dot+alpha[:,None]*np.sum(ju*ju,axis=0)
            z=product(alpha[:,None],P);z[0]+=1.;root=np.sqrt(z[0]);v=compose(z,root,.5/root,-.25/root**3);v[0]+=1.
            H=product(P,reciprocal(v)).mean(axis=1)/6;H[[2,4,5]]=0.;self.remainders[t]=H
        return self.remainders[t]
    def local_base(self,t,u,p):
        d=self.l*(1-t);R0=np.array([self.h+d,-1.,0.,0.,0.,0.]);H=self.remainder(t);delta=product(d3jet(d),H)
        s,c=np.sin(u),np.cos(u);sn=np.stack((s,0*s,c,0*s,0*s,-s));cs=np.stack((c,0*c,-s,0*c,0*c,-c))
        avg=np.zeros((6,3,len(u)))
        for node,w in zip(self.nodes,self.weights):
            Z=product((R0+(.5+.5*node)*delta)[:,None],cs);S,C=theta_frame(self.cap,Z)
            avg+=.5*w*np.stack((product(S,cs),-sn,product(C,cs)),axis=1)
        base=self.world_radius(self.h+d,-1.,0.,u,p);g=self.weight(t,u);neg=-g.copy();neg[0]+=1.
        # No subtraction of two nearly identical positions or jets at the rim.
        rest=product(product(d3jet(d),H)[:,None,None],product(neg[:,None,:],avg))
        third=product(d3jet(d)[:,None]/6,g)
        return base+rest,third
    def radial(self,t):
        if t not in self.jet_cache:
            raw=self.raw;u=self.u
            if t==1.:self.jet_cache[t]=(raw.rho,-1.,0.,1.);return self.jet_cache[t]
            S,V,SS,SV,VV=[raw.at([t],u,a,b)[:,0]/raw.l**a for a,b in SLOTS[1:]]
            w=np.linalg.norm(V,axis=0);dot=lambda x,y:np.einsum('ij,ij->j',x,y)
            wl=dot(V,SV)/w
            # Integrate the absent mixed third derivative by parts around the actual ring.
            rll=np.mean((dot(SV,SV)-wl*wl)/w-dot(VV/w-V*(dot(V,VV)/w**3),SS))
            _,_,E,r=clock(S,V,SV,1,len(u));d=self.l*(1-t)
            if 0<d<self.local:
                delta=product(d3jet(d),self.remainder(t))
                self.jet_cache[t]=(self.h+d+delta[0],-1+delta[1],delta[3],np.sqrt(E[0]))
            else:self.jet_cache[t]=(r[0],wl.mean(),rll,np.sqrt(E[0]))
        return self.jet_cache[t]
    def at(self,t):
        d=self.l*(1-t)
        if d>=self.h:return super().at(t)
        R,rl,_,a=self.radial(t);x=min(1.,max(0.,d/self.h));q=x*x*(6-8*x+3*x*x)
        anew=-rl+q*(a+rl)
        if anew<=0:raise ArithmeticError('non-positive new meridian speed')
        return anew**2,R
    def world(self,t,u,p):
        R,rs,rss,_=self.radial(t)
        return self.world_radius(R,rs,rss,u,p)
    def world_radius(self,R,rs,rss,u,p):
        c=np.cos(u);s=np.sin(u);z=R*c;one=np.ones_like(c);zero=0*c
        J,D,DD,_,_=self.cap.values(z);Z=[z,rs*c,-R*s,rss*c,-rs*s,-R*c]
        base=[np.stack(v) for v in [(p*one,-R*s,R*c),(zero,-rs*s,rs*c),(zero,-R*c,-R*s),
                                    (zero,-rss*s,rss*c),(zero,-rs*c,-rs*s),(zero,R*s,-R*c)]]
        y=np.array(base);y[0]+=J;y[1]+=D*Z[1];y[2]+=D*Z[2];y[3]+=D*Z[3]+DD*Z[1]**2
        y[4]+=D*Z[4]+DD*Z[1]*Z[2];y[5]+=D*Z[5]+DD*Z[2]**2
        return y
    def weight(self,t,u):
        d=self.l*(1-t);h=self.h;x=d/h;s=np.sin(u);c=np.cos(u);one=np.ones_like(c);zero=0*c
        if d<=0 or d>=h:return split_jet((1,0,0,0,0,0),one)
        z=self.cap.rho*c
        a=np.clip((abs(z)-self.cap.eta)/self.cap.ramp,0,1);v,vp,vpp=quint(a)
        # vp=vpp=0 at both transition endpoints, so these chain rules hold across the clipping.
        zu=-self.cap.rho*s*np.sign(z)/self.cap.ramp;zuu=-abs(z)/self.cap.ramp
        b=s*s*v;bu=2*s*c*v+s*s*vp*zu
        buu=2*(c*c-s*s)*v+4*s*c*vp*zu+s*s*(vpp*zu**2+vp*zuu)
        B=np.stack((b,zero,bu,zero,zero,buu))
        D=B+split_jet((x*x,-2*x/h,0,2/h**2,0,0),one)
        q,qp,qpp=quint(x);taper=split_jet((1-q,qp/h,0,-qpp/h**2,0,0),one)
        return split_jet((1,0,0,0,0,0),one)-product(taper,product(B,reciprocal(D)))

class LayerRaw:
    def __init__(self,raw,profile):
        self.raw,self.profile=raw,profile;self.cache={}
    def __getattr__(self,name):return getattr(self.raw,name)
    def at(self,t,u,ds=0,du=0):
        tt=np.atleast_1d(t);z=self.raw.at(tt,u,ds,du)
        for j in np.flatnonzero((self.l*(1-tt)>0)&(self.l*(1-tt)<self.profile.h)):
            v=float(tt[j]);key=(v,len(u),float(u[0]),float(u[-1]))
            # Non-uniform callers do not reuse world stations.
            uniform=len(u)<3 or np.max(abs(np.diff(u)-np.diff(u)[0]))<1e-12
            if not uniform or key not in self.cache:
                if self.l*(1-v)<min(self.profile.local,self.l/self.j):
                    Y,g=self.profile.local_base(v,u,self.p)
                    yy=Y+product(g[:,None,:],modes3(self.raw,u))
                else:
                    P=np.stack([self.raw.at([v],u,a,b)[:,0]/self.l**a for a,b in SLOTS])
                    Y=self.profile.world(v,u,self.p);G=self.profile.weight(v,u)
                    yy=Y+product(G[:,None,:],P-Y)
                if uniform:self.cache[key]=yy
            else:yy=self.cache[key]
            z[:,j]=yy[SLOTS.index((ds,du))]*self.l**ds
        return z
