"""Five oriented pieces of the thin-lid lobe, with a single material chart for sewing."""
import json
import numpy as np
from numpy.polynomial import Polynomial
import r940_build_the_complete_inward_core_as_a_true_graph_and_round_its_actual_saddle_rim_before_fitting_the_whole_ball_conditions as base
import r940_build_a_raised_radial_core_with_two_actual_normal_fans_and_a_complete_vertical_curtain as floor

J=base.J
STEP=Polynomial([0.,0.,0.,0.,0.,126.,-420.,540.,-315.,70.])
def smooth(z,n=0):
    v=np.asarray(z);w=np.clip(v,0.,1.)
    ans=STEP.deriv(n)(w)
    return np.where((v>0.)&(v<1.),ans, (v>=1.).astype(float) if n==0 else 0.)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def unit(a):
    d=base.sqrt(dot(a,a));return [x/d for x in a]
def six(a):return base.true_derivatives(a)[:6].transpose(1,0,2)
def ang(a,b):
    f,g=a.a[0],b.a[0];f1,g1=a.a[2],b.a[2];f2,g2=2*a.a[5],2*b.a[5]
    den=f*f+g*g
    d=(f*g1-g*f1)/den
    v=J.const(np.mod(np.arctan2(g,f),2*np.pi));v.a[2]=d;v.a[5]=((f*g2-g*f2)-2*d*(f*f1+g*g1))/(2*den)
    return v
def prog(x,func):
    a,b,c=func(x.a[0])
    return base.compose(x,lambda z:(a,b,c,0.))
def low_norm(rho,xx,yy,c):
    v=floor.raised_values(rho.a[0],c)
    p=base.compose(rho,lambda z:(v[1],v[2],v[3],0.))
    return unit([p*xx/rho,p*yy/rho,J.const(-np.ones_like(p.a[0]))])
def cap(s,u,c):
    q=c['rho'];w=q+q**3/3+s;p=np.array(w,copy=True)
    for _ in range(8):p-=(p+p**3/3-w)/(1+p*p)
    pj=J.var(p,1);pj.a[1]=1/(1+p*p);pj.a[3]=-p/(1+p*p)**3
    uj=J.var(u,2)
    return six([pj*base.cos(uj)-pj**3/3*base.cos(3*uj),pj*base.sin(uj)+pj**3/3*base.sin(3*uj),
                c['height']+pj**2*base.cos(2*uj)])
def locate(c,r):
    lo=0.;hi=np.pi*c['roll']/2+c['ramp']
    for _ in range(54):
        m=(lo+hi)/2;w,d,a,*_=base.quarter(np.array([m]),c['roll'],c['ramp'])
        if c['hole']-w[0]-c['offset_radius']*np.sin(a[0])>r:lo=m
        else:hi=m
    return (lo+hi)/2
def pull(y,p,u):
    P,T,A,M,Q=(y[:,j] for j in range(1,6))
    p0,p1,p2,p3,p4,p5=p.a[:6];u0,u1,u2,u3,u4,u5=u.a[:6]
    def h(a,b,c,d,i,j):
        return a[:,None]*c[:,None]*A+(a*d+b*c)[:,None]*M+(b*d)[:,None]*Q+i[:,None]*P+j[:,None]*T
    return np.stack([y[:,0],p1[:,None]*P+u1[:,None]*T,p2[:,None]*P+u2[:,None]*T,
        h(p1,u1,p1,u1,2*p3,2*u3),h(p1,u1,p2,u2,p4,u4),h(p2,u2,p2,u2,2*p5,2*u5)],axis=1)

class Lobe:
    def __init__(self,c,nf=512):
        self.c=c=dict(c);rs=c['roll'];self.end=np.pi*rs/2+c['ramp']
        c['g']=float(base.quarter(np.array([self.end]),rs,c['ramp'])[0][0]);c['core_neck']=c['hole']-c['g']-c['offset_radius']
        self.ps=c['core_neck']+.001
        self.cut=locate(c,self.ps)
        self.W=np.array([0.,.85,.58,.76,1.28,2*self.end-self.cut]);self.X=np.r_[0.,np.cumsum(self.W[1:])]
        self.coef=[None];self.hr=[0.];self.rates=[]
        for i in range(1,6):
            u=2*np.pi*np.arange(nf)/nf
            l=self.raw(i-1, np.full(nf,self.W[i-1]),u)
            r=self.raw(i,np.zeros(nf),u);col=r[:,1:3];rhs=(col@l[:,1,:,None])
            ab=np.linalg.solve(col@col.transpose(0,2,1),rhs)[:,:,0]
            if not np.all(np.isfinite(ab)) or ab[:,0].min()<=0:raise ValueError(('invalid common coframe',i,ab[:,0].min()))
            coef=np.fft.rfft(ab,axis=0)/nf;coef[1:-1]*=2
            self.coef.append(coef)
            m=np.arange(len(coef))
            maxa=np.sum(abs(coef[:,0]));db=np.sum(m*abs(coef[:,1]))
            self.hr.append(min(.004*self.W[i],.008*self.W[i]/max(1.,maxa),.008/max(1.,db)))
            self.rates.append([i,float(ab[:,0].min()),float(ab[:,0].max()),float(db),float(self.hr[-1]),
                               float(np.max(abs(l[:,0]-r[:,0]))),float(np.max(abs(l[:,1]-np.einsum('ni,nij->nj',ab,col))))])
    def raw(self,i,x,u):
        c=self.c;x=np.asarray(x);u=np.asarray(u);W=self.W[i]
        if i==0:return cap(x,u,c)
        if i in (1,2,3):
            angs,inv=np.unique(u,return_inverse=True);uj=J.var(angs,2);P,N=base.rim_j(uj,c)
            xx,yy=P[:2];rho=base.sqrt(xx*xx+yy*yy);C=[xx,yy,floor.raised_j(rho,c)]
            du=[floor.derivative_u_j(y) for y in P]
            zero=J.const(np.zeros_like(angs));wall=unit([du[1],-du[0],zero])
            V=J.var(x,1)/W
            def expand(a):return J(a.a[:,inv])
            if i==2:
                return six([expand(y)+V*expand(z-y)+c['offset_radius']*expand(w) for y,z,w in zip(P,C,wall)])
            if i==1:cen,start,end=P,N,wall
            else:cen,start,end=C,wall,low_norm(rho,xx,yy,c)
            tangent=unit([floor.derivative_u_j(y) for y in cen])
            along=cross(tangent,start);psi=ang(dot(start,end),dot(along,end));turn=V*expand(psi)
            return six([expand(z)+c['offset_radius']*(base.cos(turn)*expand(n)+base.sin(turn)*expand(t))
                        for z,n,t in zip(cen,start,along)])
        if i==4:
            v=J.var(x,1);uj=J.var(u,2);p=c['rho']+(self.ps-c['rho'])*v/W
            A,_=base.amplitude_j(p,c);B=p**3/3*base.smooth((p-c['core_neck'])/c['planar_ramp'])
            # Restore an exactly round chart inside .003 of the original core neck.
            taper=base.smooth((p-self.ps)/.002)
            xx=(p+taper*A)*base.cos(uj)-taper*B*base.cos(3*uj)
            yy=(p-taper*A)*base.sin(uj)+taper*B*base.sin(3*uj)
            rho=base.sqrt(xx*xx+yy*yy);C=[xx,yy,floor.raised_j(rho,c)]
            N=low_norm(rho,xx,yy,c)
            return six([a+c['offset_radius']*n for a,n in zip(C,N)])
        hi=x<=self.end-self.cut;l=np.where(hi,self.cut+x,2*self.end-self.cut-x)
        w,d,g,k,kp=base.quarter(l,c['roll'],c['ramp']);v=np.where(hi,1.,-1.)
        co,si=np.cos(u),np.sin(u);sn,cs=np.sin(g),np.cos(g);r=c['hole']-w
        B=lambda a,b,d:np.stack([a,b,d],axis=1)
        q=0.*x
        return np.stack([B(r*co,r*si,np.where(hi,2*c['g']-d,d)),
            B(-v*cs*co,-v*cs*si,-sn),B(-r*si,r*co,q),B(k*sn*co,k*sn*si,-v*k*cs),
            B(v*cs*si,-v*cs*co,q),B(-r*co,-r*si,q)],axis=1)
    def weight(self,x,i):
        h=self.hr[i];W=self.W[i];v=np.clip(x/h,0,1)
        prim=STEP.integ();d=h*(v-prim(v));d1=1-smooth(x/h);d2=-smooth(x/h,1)/h
        y=(x-.12*W)/(.16*W);a=1-smooth(y);a1=-smooth(y,1)/(.16*W);a2=-smooth(y,2)/(.16*W)**2
        return a*d,a1*d+a*d1,a2*d+2*a1*d1+a*d2
    def wave(self,u,i,j):
        cs=self.coef[i][:,j];m=np.arange(len(cs));ids=abs(cs)>2.e-16
        cs=cs[ids];m=m[ids]
        v,inv=np.unique(np.mod(u.a[0],2*np.pi),return_inverse=True);vals=[np.empty(len(v)) for _ in range(3)]
        for lo in range(0,len(v),512):
            sl=slice(lo,lo+512);phase=np.exp(1j*v[sl,None]*m)
            for n in range(3):vals[n][sl]=(phase@(cs*(1j*m)**n)).real
        return base.compose(u,lambda z:tuple(a[inv] for a in vals)+(0.,))
    def mapped(self,i,x,u):
        if i==0:return self.raw(i,x,u)
        from_gate=x<.28*self.W[i]
        if not np.any(from_gate):return self.raw(i,x,u)
        y=np.empty((len(x),6,3))
        if np.any(~from_gate):y[~from_gate]=self.raw(i,x[~from_gate],u[~from_gate])
        z=J.var(x[from_gate],1);j=J.var(u[from_gate],2);g=prog(z,lambda xx:self.weight(xx,i))
        a=j+self.wave(j,i,1)*g;v=z+(self.wave(a,i,0)-1)*g
        jac=v.a[1]*a.a[2]-v.a[2]*a.a[1]
        if float(jac.min())<=0:raise ArithmeticError(('material clock',i,float(jac.min())))
        y[from_gate]=pull(self.raw(i,v.a[0],a.a[0]),v,a)
        return y
