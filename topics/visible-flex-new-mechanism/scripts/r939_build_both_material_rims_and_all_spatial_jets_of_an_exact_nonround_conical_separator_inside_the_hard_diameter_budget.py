"""A homothetic spherical oval with an exact material arclength registration and a changing latitude radius."""
from fractions import Fraction as F
import numpy as np
from flint import arb
from numpy.polynomial.legendre import leggauss
import r938_test_all_rotational_metrics_against_two_direct_short_hard_rim_routes_through_the_prescribed_nonround_cylinder as original
gate=original.gate
a=gate.a
TAU=2*np.pi


class Cone:
    def __init__(self,center,matrix,quaternion,params,s0,s1):
        self.center=np.array(center);self.matrix=matrix;self.R=np.array(matrix,dtype=float);self.Q=quaternion
        self.lo,self.hi,self.theta,self.e,self.f,self.phase=map(float,params)
        self.s0,self.s1=s0,s1;self.mid=(s0+s1)/2
        if not 0<self.lo<self.hi or not 0<s0<s1:raise ValueError('Invalid conical radii or meridian interval')
        self.v=(self.hi-self.lo)/(s1-s0)
        self.depth=(self.hi+self.lo)/2*np.cos(self.theta)
        self.apex=self.center+self.depth*self.R[:,2]
        # Small physical-band parameter in the diameter certificate is dyadic by definition.
        self.apex=np.rint(self.apex*2**33)/2**33
        self.xg,self.wg=leggauss(12);self.wg*=.5;self.xg=(1+self.xg)/2
        self.step=TAU/192
        knots=np.arange(192)*self.step
        integ=self.step*np.sum(self.speed(knots[:,None]+self.step*self.xg)*self.wg,axis=1)
        self.pr=np.r_[0.,np.cumsum(integ)]
        self.a=self.pr[-1]/TAU

    def theta_jets(self,t):
        x=2*t+self.phase;y=4*t-self.phase
        return (self.theta+self.e*np.cos(x)+self.f*np.cos(y),
                -2*self.e*np.sin(x)-4*self.f*np.sin(y),-4*self.e*np.cos(x)-16*self.f*np.cos(y))

    def speed(self,t):
        th,p,_=self.theta_jets(t)
        return np.hypot(np.sin(th),p)

    def angle(self,u):
        uq=np.remainder(u,TAU);target=self.a*uq;idx=np.clip(np.searchsorted(self.pr,target,side='right')-1,0,191)
        first=self.step*idx
        t=first+self.step*(target-self.pr[idx])/(self.pr[idx+1]-self.pr[idx])
        for _ in range(4):
            x=t-first
            value=self.pr[idx]+x*np.sum(self.speed(first[...,None]+x[...,None]*self.xg)*self.wg,axis=-1)
            t=t-(value-target)/self.speed(t)
        return t

    def raw(self,t):
        th,p,pp=self.theta_jets(t);s=np.sin(th);c=np.cos(th);ct=np.cos(t);st=np.sin(t)
        er=np.stack((ct,st,np.zeros_like(t)),axis=-1);ep=np.stack((-st,ct,np.zeros_like(t)),axis=-1)
        ga=er*s[...,None];ga[...,2]=-c
        et=er*c[...,None];et[...,2]=s
        v=p[...,None]*et+s[...,None]*ep
        vv=pp[...,None]*et-(p*p)[...,None]*ga+(2*p*c)[...,None]*ep-s[...,None]*er
        speed=np.hypot(s,p)
        normal=(s[...,None]*et-p[...,None]*ep)/speed[...,None]
        return ga,v,vv,normal

    def jets(self,s,u):
        t=self.angle(u);G,T,A,_=self.raw(t);speed=np.linalg.norm(T,axis=-1)
        dt=self.a/speed;ddt=-self.a**2*np.sum(T*A,axis=-1)/speed**4
        U=T*dt[...,None];U2=A*(dt**2)[...,None]+T*ddt[...,None]
        rho=self.hi-self.v*(s-self.s0)
        w=np.stack((rho[...,None]*G,-self.v*G,rho[...,None]*U,
                    np.zeros_like(G),-self.v*U,rho[...,None]*U2))@self.R.T
        w[0]+=self.apex
        return w

    def true_raw(self,t):
        x=2*t+a(self.phase);y=4*t-a(self.phase)
        th=a(self.theta)+a(self.e)*x.cos()+a(self.f)*y.cos()
        p=-2*a(self.e)*x.sin()-4*a(self.f)*y.sin()
        s,c=th.sin(),th.cos();vx=(p*p+s*s).sqrt()
        er=[t.cos(),t.sin(),arb(0)];ep=[-er[1],er[0],arb(0)]
        ga=[s*er[0],s*er[1],-c];et=[c*er[0],c*er[1],s]
        return ga,[(s*z-p*w)/vx for z,w in zip(et,ep)],vx

    def true_point(self,t,rho,offset=arb(0)):
        ga,normal,_=self.true_raw(t)
        return [a(float(p))+sum(a(m)*(rho*z+offset*w) for m,z,w in zip(row,ga,normal))
                for p,row in zip(self.apex,self.matrix)]

    def arc_bound(self,n,sub):
        # Range quadrature on complete native angular cells includes the entire exact arclength.
        row=[]
        for i in range(n):
            v=arb(0)
            for j in range(sub):
                lo=2*arb.pi()*(sub*i+j)/(n*sub);hi=2*arb.pi()*(sub*i+j+1)/(n*sub)
                t=lo.lower().union(hi.upper());v+=self.true_raw(t)[2]
            row.append(2*arb.pi()*v/(n*sub))
        return row

    def certificate(self,poly,r,n):
        d=a(abs(self.e))+a(abs(self.f));mn=(a(self.theta)-d).sin().lower()
        mx=(a(self.theta)+d).sin().upper();cc=(a(self.theta)-d).cos().upper()
        if not (0<a(self.theta)-d and a(self.theta)+d<arb.pi()/2):raise ValueError('Conical spherical graph leaves its chart')
        e1=2*a(abs(self.e))+4*a(abs(self.f));e2=4*a(abs(self.e))+16*a(abs(self.f))
        K=(mx*cc+e2+2*e1**2/mn+2*e1**3/3)/mn**2
        vmax=(mx**2+e1**2).sqrt().upper();ls=a(self.lo)
        cover=a(self.hi)*vmax*arb.pi()/n
        X=[]
        for rho in (a(self.lo),a(self.hi)):
            X.extend(self.true_point(2*arb.pi()*j/n,rho) for j in range(n))
        S=gate.SCALE;pts,rad=gate.covered(X,[cover]*len(X))
        q=np.rint(poly.q*S).astype(np.int64)
        if np.max(abs(q))>2*S or np.max(abs(pts))>=4*S:raise ArithmeticError('Integer support range')
        # Every individual complete radial chord is contained in the hull of its two ends.
        support=(pts@q.T).max(axis=0);error=F(2*int(rad.max())+12,S)
        slack=None
        for i,(vec,bound,w) in enumerate(zip(poly.q,poly.u,poly.b)):
            h=[F(float(v)) for v in vec]
            if sum(v*v for v in h)>4 or any(abs(v-F(int(t),S))>F(1,S) for v,t in zip(h,q[i])):
                raise ArithmeticError('The rounded normal enclosure is insufficient')
            m=F(float(bound))-F(float(w))-F(int(support[i]),S*S)-error
            if slack is None or m<slack:slack=m
        rho=ls/K;arcs=self.arc_bound(n,3);speed=sum(arcs)/(2*arb.pi())
        return dict(center=self.center.tolist(),apex=self.apex.tolist(),quaternion=self.Q,
                    parameters=[self.lo,self.hi,self.theta,self.e,self.f,self.phase],s=[self.s0,self.s1],
                    all_slabs_inactive=slack>0,minimum_slab_slack=str(slack),cap_only_required_radius=float(r),
                    whole_internal_normal_radius_lower=str(rho.lower()),all_internal_balls=bool(rho>a(float(r))),
                    curvature_upper=str((K/ls).upper()),spherical_speed_range=str(speed),
                    numerical_speed=self.a,lower_length_factor=str(a(self.hi)*speed),upper_length_factor=str(ls*speed),
                    angular_velocity_upper=str(vmax))
