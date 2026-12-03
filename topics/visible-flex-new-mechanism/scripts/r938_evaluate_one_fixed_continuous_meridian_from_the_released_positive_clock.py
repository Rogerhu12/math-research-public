"""Evaluate one fixed C2 meridian by definite integrals, in the original waist units.

Each quadrature order evaluates the same implicit mathematical root and coordinates.
No geometry fields enter the clock definition.
"""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import brentq
from scipy.special import roots_legendre


class FixedMeridian:
    def __init__(self, original, clock, beta_count, order):
        self.R,self.P,self.S=2.56/np.pi,21/100,7/20
        self.end_rate=np.sqrt(1-(self.P/self.S)**2)
        full=original['controls'];self.length_factor=float(full[0])
        self.extra=float(original['zeta'])
        bc=full[1:1+beta_count]
        self.knots=np.linspace(0,1,beta_count+2)
        k=np.r_[np.zeros(5),self.knots,np.ones(5)]
        self.bs=BSpline(k,np.r_[np.zeros(3),bc,np.zeros(3)],5)
        x=clock['normalized_old_x'];ds=clock['full_new_d']
        sel=(x>0)&(x<1)
        if np.any(np.diff(x)<=0) or np.any(ds<=0):raise ValueError('Clock samples must be sorted and positive')
        self.x=np.r_[0.,x[sel],1.]
        self.logd=np.log(np.r_[self.length_factor/self.R,ds[sel],self.length_factor/self.P])
        self.edges=np.unique(np.r_[self.x,self.knots,.10,.84,.86,.98])
        self.a,self.b=self.edges[:-1],self.edges[1:]
        self.t,self.w=roots_legendre(order)
        nodes=self.nodes(self.a,self.b);weights=self.weights(self.a,self.b)
        v,d,f=self.integrands(nodes)
        def residual(z):return np.sum(weights*v*d*np.exp(z*f))-np.log(self.R/self.P)
        lo,hi=-1.,1.
        for _ in range(30):
            if residual(lo)<=0:break
            lo*=2
        for _ in range(30):
            if residual(hi)>=0:break
            hi*=2
        self.z=brentq(residual,lo,hi,xtol=1.e-14,rtol=9.e-16)
        self.logprefix=np.r_[0.,np.cumsum(np.sum(weights*v*d*np.exp(self.z*f),axis=-1))]
        p=self.p_at(nodes)
        self.sprefix=np.r_[0.,np.cumsum(np.sum(weights*p*d*np.exp(self.z*f),axis=-1))]
        self.L=float(self.sprefix[-1])
        self.root_residual=residual(self.z)

    def nodes(self,a,b):return a[...,None]+(b-a)[...,None]*((self.t+1)/2)
    def weights(self,a,b):return (b-a)[...,None]*self.w/2

    def slope(self,x,derivative=False):
        def cutoff(z):
            w=np.clip(z,0,1)
            return w**3*(10+w*(-15+6*w)),30*(w*(1-w))**2
        s,sd=cutoff((x-.10)/.74);e,ed=cutoff((x-.86)/.12)
        a=np.arctanh(self.end_rate)
        b=a*s+self.length_factor*(x-1)*e/self.P+self.bs(x)+self.extra*64*(x*(1-x))**3
        v=np.tanh(b)
        if not derivative:return v
        bx=a*sd/.74+self.length_factor*(e+(x-1)*ed/.12)/self.P+self.bs(x,1)+self.extra*192*(x*(1-x))**2*(1-2*x)
        return v,(1-v*v)*bx

    def integrands(self,x):
        v=self.slope(x);d=np.exp(np.interp(x,self.x,self.logd))
        return v,d,v*(4*x*(1-x))**2

    def p_at(self,x):
        ix=np.clip(np.searchsorted(self.edges,x,side='right')-1,0,len(self.a)-1)
        points=self.nodes(self.a[ix],x);v,d,f=self.integrands(points)
        part=np.sum(self.weights(self.a[ix],x)*v*d*np.exp(self.z*f),axis=-1)
        return self.R*np.exp(-self.logprefix[ix]-part)

    def __call__(self,x):
        x=np.asarray(x);ix=np.clip(np.searchsorted(self.edges,x,side='right')-1,0,len(self.a)-1)
        nodes=self.nodes(self.a[ix],x);_,d0,f0=self.integrands(nodes)
        p=self.p_at(x);s=self.sprefix[ix]+np.sum(self.weights(self.a[ix],x)*self.p_at(nodes)*d0*np.exp(self.z*f0),axis=-1)
        v,vx=self.slope(x,True);_,d,f=self.integrands(x)
        return v,vx,p,d*np.exp(self.z*f),s
