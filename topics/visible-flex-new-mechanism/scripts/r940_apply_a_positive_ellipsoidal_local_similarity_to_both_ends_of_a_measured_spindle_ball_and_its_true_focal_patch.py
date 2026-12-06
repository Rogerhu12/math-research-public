"""Positive compact local similarities with independently configurable fixed point and support center."""
from fractions import Fraction as Q
from math import isqrt
import numpy as np


def sqrt_up(q):
    n=1<<80;k=isqrt((q.numerator*n*n)//q.denominator)
    return Q(k+int(k*k*q.denominator<q.numerator*n*n),n)


class Similarity:
    def __init__(self,anchor,center,width,core,scale):
        self.A=np.asarray(anchor,float);self.C=np.asarray(center,float);self.r=np.asarray(width,float)
        self.core=float(core);self.scale=float(scale)
        if np.any(self.r<=0) or not 0<self.core<1 or self.scale<0:raise ValueError("Invalid local similarity")
        self.E=1/self.r**2
        a=list(map(lambda t:Q(float(t)),self.A));c=list(map(lambda t:Q(float(t)),self.C));r=list(map(lambda t:Q(float(t)),self.r))
        self.off=sqrt_up(sum(((a0-b)/rr)**2 for a0,b,rr in zip(a,c,r)))
        self.margin=Q(1)-Q(self.scale)*Q(15,4)*(1+self.off)/(1-Q(self.core)**2)
        self.lower=c[2]-r[2];self.upper=c[2]+r[2]
        if self.margin<=0:raise ValueError("The exact directed speed lower bound is not positive")

    def window(self,P):
        delta=P-self.C;z=delta*self.E
        s=np.sum(delta*z,axis=1);d=1-self.core**2
        v=np.clip((s-self.core**2)/d,0.,1.)
        h=1-v**3*(10-15*v+6*v**2)
        hs=-30*v**2*(1-v)**2/d
        hss=-60*v*(1-v)*(1-2*v)/d**2
        return h,2*hs[:,None]*z,4*hss[:,None,None]*z[:,:,None]*z[:,None,:]+2*hs[:,None,None]*np.diag(self.E)

    def apply(self,W):
        P=W[0];Y=W.copy();ids=np.flatnonzero(np.sum((P-self.C)**2*self.E,axis=1)<1)
        if not len(ids) or self.scale==0:return Y
        X=P[ids];D=X-self.A;h,g,H=self.window(X);k=1+self.scale*h;c=self.scale
        Y[0,ids]=X+(c*h)[:,None]*D
        tx,tu=W[1,ids],W[2,ids];x=np.sum(tx*g,axis=1);u=np.sum(tu*g,axis=1)
        Y[1,ids]=k[:,None]*tx+(c*x)[:,None]*D
        Y[2,ids]=k[:,None]*tu+(c*u)[:,None]*D
        for z,(V,U,a,b) in enumerate(((tx,tx,x,x),(tx,tu,x,u),(tu,tu,u,u)),3):
            W2=W[z,ids];t=np.einsum('ni,nij,nj->n',V,H,U)+np.sum(W2*g,axis=1)
            Y[z,ids]=k[:,None]*W2+c*(D*t[:,None]+V*b[:,None]+U*a[:,None])
        return Y

    def move(self,X,N):
        h,g,_=self.window(X);k=1+self.scale*h;D=X-self.A
        den=k+self.scale*np.sum(D*g,axis=1)
        if den.min()<=0:raise ValueError("Finite local similarity lost positive speed")
        n=N-g*(self.scale*np.sum(D*N,axis=1)/den)[:,None]
        return X+(self.scale*h)[:,None]*D,n/np.linalg.norm(n,axis=1)[:,None]


def fixture():
    f=Similarity([.17,-.27,.18],[.16,-.24,.19],[.23,.21,.11],.69,.025)
    P=np.array([[.16,-.24,.20],[.31,-.28,.25],[.41,-.29,.19]])
    t=np.array([[.3,.8,.4],[-.6,.25,.1],[1.,.1,-.2]]);u=np.roll(t,1,axis=1)
    a,b,d=.35*t,.16*(t+u),.34*u
    def raw(x,y):
        return P+t*x+u*y+(x*x/2)*a+x*y*b+(y*y/2)*d
    def value(x,y):
        X=raw(x,y);h=f.window(X)[0];return X+f.scale*h[:,None]*(X-f.A)
    W=f.apply(np.array([P,t,u,a,b,d]));err=[]
    n=np.cross(t,u);n=n/np.linalg.norm(n,axis=1)[:,None]
    Y,N=f.move(P,n);nn=np.cross(W[1],W[2]);nn/=np.linalg.norm(nn,axis=1)[:,None]
    for h in (9e-5,3e-5):
        e0=float(abs(W[0]-Y).max());e1=float(abs((value(h,0)-value(-h,0))/(2*h)-W[1]).max());en=float(abs(nn-N).max())
        e2=float(abs((value(h,h)-value(-h,h)-value(h,-h)+value(-h,-h))/(4*h*h)-W[4]).max())
        err.append([e0,e1,e2,en])
    win,grad,H=f.window(P);k=1+f.scale*win;D=P-f.A;Dperp=np.sum(D*n,axis=1)
    speed=k+f.scale*np.sum(D*grad,axis=1)
    un=n-(f.scale*Dperp/speed)[:,None]*grad;norm=np.linalg.norm(un,axis=1)
    I,T,U=np.array([np.sum(t*t,axis=1),np.sum(t*u,axis=1),np.sum(u*u,axis=1)]),[t,t,u],[t,u,u]
    metric_error=0.;bend_error=0.
    for j,(v,w,vi,wi) in enumerate(zip(T,U,(1,1,2),(1,2,2))):
        gamma=np.sum(grad*v,axis=1);delta=np.sum(grad*w,axis=1)
        predicted=k*k*I[j]+k*f.scale*(np.sum(v*D,axis=1)*delta+np.sum(w*D,axis=1)*gamma)+f.scale**2*np.sum(D*D,axis=1)*gamma*delta
        metric_error=max(metric_error,float(abs(predicted-np.sum(W[vi]*W[wi],axis=1)).max()))
        first=-np.sum(n*(a,b,d)[j],axis=1);Hvw=np.einsum('ni,nij,nj->n',v,H,w)
        predicted=(k*first-f.scale*k*Dperp*Hvw/speed+2*f.scale**2*Dperp*gamma*delta/speed)/norm
        bend_error=max(bend_error,float(abs(predicted+np.sum(N*W[j+3],axis=1)).max()))
    ratio=np.linalg.norm(np.cross(W[1],W[2]),axis=1)/np.linalg.norm(np.cross(t,u),axis=1)
    area_error=float(abs(ratio-k*np.linalg.norm(speed[:,None]*n-(f.scale*Dperp)[:,None]*grad,axis=1)).max())
    if max(err[-1])>2e-6 or max(area_error,metric_error,bend_error)>2e-10:raise ArithmeticError(("Local similarity differential or fundamental forms failed",err,area_error,metric_error,bend_error))
    return dict(finite_differences=err,gram=metric_error,normal_bending=bend_error,area=area_error)
