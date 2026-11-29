"""Positive tensor density, exact piecewise primitives, and both marked cumulative cylinder coordinates."""
import numpy as np
from math import factorial
from scipy.interpolate import BSpline
from numpy.polynomial import Polynomial
from harmonic_lip_coordinates import TAU
import area_lip_map_jets as jets

def multiply(a,b):
    z=np.zeros((len(a)+len(b)-1,a.shape[-1]))
    for j,value in enumerate(b):z[j:j+len(a)]+=value*a
    return z

class Grid:
    def __init__(self,n,m,band):
        self.band=band
        self.breaks=np.unique(np.r_[np.linspace(0.,1.,n+1),band,2*band,1-2*band,1-band])
        ex=self.breaks
        t=np.r_[np.zeros(3),ex,np.ones(3)];nc=len(t)-4
        self.radial=BSpline(t,np.eye(nc),3,axis=0)
        self.x=np.array([np.mean(t[i+1:i+4]) for i in range(nc)])
        self.q=TAU*np.arange(m)/m;self.h=TAU/m
        at=np.arange(-3,m+4)*self.h
        self.angular=BSpline(at,np.eye(m)[(np.arange(m+3)-1)%m],3,axis=0)
        self.angular_integral=self.angular.antiderivative()
        self.rmat=self.radial(self.x);self.amat=self.angular(self.q)
        self.raw=np.zeros((len(ex)-1,9,nc));self.xi=np.zeros_like(self.raw)
        for j,(a,b) in enumerate(zip(ex[:-1],ex[1:])):
            h=b-a;mid=(a+b)/2
            co=np.stack([self.radial(a,nu=k)*h**k/factorial(k) for k in range(4)])
            self.raw[j,:4]=co
            xp=Polynomial([a,h]);p=xp if mid<.5 else 1-xp;d=min(mid,1-mid)
            if d<=band:cut=Polynomial([1.])
            elif d>=2*band:cut=Polynomial([0.])
            else:
                z=(p-band)/band;cut=1-z**3*(10-15*z+6*z**2)
            y=multiply(co,cut.coef);self.xi[j,:len(y)]=y
        self.free=self.raw-self.xi
        self.length=np.diff(ex)
        self.full_integral=np.einsum("j,jki,k->i",self.length,self.raw,1/np.arange(1,10))
        self.free_integral=np.einsum("j,jki,k->i",self.length,self.free,1/np.arange(1,10))
    def fit(self,values):
        if not np.all(np.isfinite(values)) or np.min(values)<=0:raise ArithmeticError("nonpositive physical density in proxy fit")
        c=np.linalg.solve(self.amat,np.linalg.solve(self.rmat,values).T).T
        diff=values-c;down=diff>0
        a=min(1.,float(np.min((values[down]-.25*np.min(values))/diff[down]))) if np.any(down) else 1.
        control=values+a*(c-values)
        if np.min(control)<=0:raise ArithmeticError("positive tensor density controls were lost")
        return control,dict(positive_interpolant_fraction=a,minimum_positive_control=float(np.min(control)),
             maximum_positive_control=float(np.max(control)),maximum_control_change_from_Greville_data=float(np.max(abs(control-values))),
             maximum_radial_support_width=float(np.max(self.radial.t[4:]-self.radial.t[:-4])),
             angular_support_half_width=2*self.h,rigorous_input_density_modulus=None,
             relative_true_proxy_error_all_material_points=None)
    def densities(self,prior,current):
        weighted=lambda c:float(self.h*np.sum(self.free_integral@c))
        c=weighted(current)/weighted(prior)
        P=Density(self,np.einsum("jki,im->jkm",self.raw,current))
        Q=Density(self,np.einsum("jki,im->jkm",self.xi,current)+c*np.einsum("jki,im->jkm",self.free,prior))
        return P,Q,c

class Density:
    def __init__(self,grid,co):
        self.G=grid;self.co=co
        self.dx=co[:,1:]*np.arange(1,co.shape[1])[None,:,None]/grid.length[:,None,None]
        primitive=co*grid.length[:,None,None]/np.arange(1,co.shape[1]+1)[None,:,None]
        end=np.sum(primitive,axis=1)
        pref=np.vstack((np.zeros(end.shape[1]),np.cumsum(end,axis=0)))
        self.int=np.concatenate((pref[:-1,None,:],primitive),axis=1)
        self.m=pref[-1];self.B=grid.h*np.sum(self.m)
        if np.min(self.m)<=0 or not self.B>0:raise ArithmeticError("proxy angular column has nonpositive total mass")
        self.a0=grid.angular_integral(0.)
    def rows(self,x,tensor):
        b=self.G.breaks;ind=np.clip(np.searchsorted(b,x,side="right")-1,0,len(b)-2)
        u=(x-b[ind])/self.G.length[ind]
        return np.einsum("nk,nkj->nj",u[:,None]**np.arange(tensor.shape[1]),tensor[ind])
    def angular(self,q):
        qr=np.mod(q,TAU);cycle=np.floor(q/TAU)
        A=self.G.angular
        c=TAU/self.B
        return (c*((self.G.angular_integral(qr)-self.a0)@self.m)+TAU*cycle,
                c*(A(qr)@self.m),c*(A(qr,nu=1)@self.m),c*(A(qr,nu=2)@self.m))
    def radial_values(self,x,q):
        A=self.G.angular;qq=np.mod(q,TAU)
        w=A(qq);dw=A(qq,nu=1);ddw=A(qq,nu=2)
        K=self.rows(x,self.int);R=self.rows(x,self.co);Rx=self.rows(x,self.dx)
        dot=lambda a,b:np.sum(a*b,axis=1)
        m=w@self.m;mp=dw@self.m;mpp=ddw@self.m
        y=dot(K,w)/m;yx=dot(R,w)/m;yq=(dot(K,dw)-y*mp)/m
        return y,yx,yq,dot(Rx,w)/m,(dot(R,dw)-yx*mp)/m,(dot(K,ddw)-2*yq*mp-y*mpp)/m
    def radial_quick(self,x,qw):
        w,m=qw
        a=lambda co:np.sum(self.rows(x,co)*w,axis=1)/m
        return a(self.int),a(self.co)
    def forward(self,x,q):
        return jets.binary(self.radial_values(x[0],q[0]),x,q),jets.unary(self.angular(q[0])[:3],q)
    def inverse_angle(self,angle):
        q=angle[0];t=np.mod(q,TAU)
        a=jets.increasing(lambda z:self.angular(z)[:2],t,0.,TAU)+TAU*np.floor(q/TAU)
        _,d,dd,ddd=self.angular(a)
        return a,1/d,-dd/d**3,3*dd**2/d**5-ddd/d**4
    def inverse(self,y,angle):
        q=jets.unary(self.inverse_angle(angle)[:3],angle)
        w=self.G.angular(np.mod(q[0],TAU));qw=(w,w@self.m)
        x=jets.increasing(lambda a:self.radial_quick(a,qw),y[0],0.,1.)
        return jets.implicit(self.radial_values(x,q[0]),x,y,q),q
