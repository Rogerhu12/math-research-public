"""Positive meridian density transport. Both ends are unchanged on neighborhoods at every amplitude."""
from math import comb
import numpy as np
from scipy.interpolate import BPoly,BSpline

PER=2*np.pi

def circle(u,n):
    y=(u%PER)*n/PER;j=np.floor(y).astype(int);x=y-j;a=1-x
    v=np.stack((a**3,3*x**3-6*x*x+4,-3*x**3+3*x*x+3*x+1,x**3),axis=1)/6
    d=np.stack((-a*a/2,1.5*x*x-2*x,-1.5*x*x+x+.5,x*x/2),axis=1)*n/PER
    dd=np.stack((a,3*x-2,1-3*x,x),axis=1)*(n/PER)**2
    return (j[:,None]+np.arange(-1,3))%n,v,d,dd

class Basis:
    def __init__(self,internal,cut):
        self.cuts=np.array(cut);self.knots=np.r_[np.zeros(4),internal,np.ones(4)]
        self.count=len(self.knots)-4;self.spline=BSpline(self.knots,np.eye(self.count),3)
        self.greville=np.mean([self.knots[i:i+self.count] for i in (1,2,3)],axis=0)
        self.breakpoints=np.unique(np.r_[self.knots,self.cuts])
        self.A=self.spline.antiderivative()
        # The quintic window times a cubic basis has degree at most eight on each cell.
        t=np.arange(9)/8;V=np.stack([comb(8,j)*t**j*(1-t)**(8-j) for j in range(9)],axis=1)
        q=self.breakpoints;z=q[:-1,None]+np.diff(q)[:,None]*t
        w=self.weight(z)[0];values=self.spline(z)*w[:,:,None]
        C=np.linalg.solve(V,np.moveaxis(values,1,0).reshape(9,-1)).reshape(9,len(q)-1,self.count)
        self.W=BPoly(C,q).antiderivative()
    def weight(self,x):
        c=self.cuts;l,r=c[1]-c[0],c[3]-c[2]
        def step(v,L):
            t=np.clip(v,0,1)
            return t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2/L
        a,da=step((x-c[0])/l,l);b,db=step((c[3]-x)/r,r)
        return a*b,da*b-a*db
    def table(self,x,weighted):
        V=self.spline(x);D=self.spline(x,nu=1)
        if weighted:
            w,d=self.weight(x);return self.W(x)-self.W(0.),w[:,None]*V,w[:,None]*D+d[:,None]*V
        return self.A(x)-self.A(0.),V,D

class Density:
    def __init__(self,base,c):
        self.b=base;self.c=np.asarray(c)
        if np.min(c)<=0:raise ValueError('A positive spline coefficient is required')
    @classmethod
    def restore(cls,b,speed,angular,fraction):
        u=PER*np.arange(angular)/angular;xx,uu=np.meshgrid(b.greville,u,indexing='ij')
        vals=speed(xx.ravel(),uu.ravel()).reshape(xx.shape)
        if vals.min()<=0:raise ValueError('The original sampled meridian has zero speed')
        idx,weights,_,_=circle(u,angular);A=np.zeros((angular,angular))
        np.add.at(A,(np.arange(angular)[:,None],idx),weights)
        x=np.linalg.solve(b.spline(b.greville),vals)
        full=np.linalg.solve(A,x.T).T
        lower=fraction*vals.min();diff=vals-full;beta=1.
        if np.any(diff>0):beta=min(1.,np.min((vals[diff>0]-lower)/diff[diff>0]))
        C=vals+min(1.,.999999*beta)*(full-vals)
        return cls(b,C),dict(minimum_raw=vals.min(),maximum_raw=vals.max(),minimum_control=C.min(),
                         interpolation_fraction=beta,greville_error=np.max(abs(b.spline(b.greville)@C@A.T-vals)))
    def angular(self,u):
        ii,v,d,dd=circle(u,self.c.shape[1]);Y=self.c.T[ii]
        return [np.einsum('np,npi->ni',q,Y) for q in (v,d,dd)]
    def primitive(self,x,ang,weighted=False):
        A,S,D=self.b.table(x,weighted);C,Cu,Cuu=ang
        dot=lambda l,r:np.einsum('ni,ni->n',l,r)
        return np.stack((dot(A,C),dot(S,C),dot(A,Cu),dot(D,C),dot(S,Cu),dot(A,Cuu)))

class Transport:
    def __init__(self,base,moving,amplitude):
        self.ref=base;self.cur=moving;self.a=float(amplitude)
        if not 0<=self.a<=1:raise ValueError('The positive transport amplitude must lie in [0,1]')
    def read(self,x,u):
        x,u=np.broadcast_arrays(x,u);d=self.cur;cut=d.b.cuts
        result=np.stack((x,np.ones_like(x),0*x,0*x,0*x,0*x))
        live=(x>cut[0])&(x<cut[-1])
        if self.a==0 or not live.any():return result
        y=x[live];v=u[live];q0=self.ref.angular(v);qi=d.angular(v)
        # C_i/C_0 is differentiated as a periodic scalar of the original angular label.
        R=self.ref.primitive(np.ones_like(y),q0,True);I=d.primitive(np.ones_like(y),qi,True)
        c=I[0]/R[0];cu=(I[2]-c*R[2])/R[0];cuu=(I[5]-c*R[5]-2*cu*R[2])/R[0]
        A=d.primitive(y,qi);B=self.ref.primitive(y,q0,True);E=d.primitive(y,qi,True)
        aug=c[None,:]*B;aug[2]+=cu*B[0];aug[4]+=cu*B[1];aug[5]+=2*cu*B[2]+cuu*B[0]
        T=A+self.a*(aug-E)
        if T[1].min()<=0:raise ArithmeticError('The target cumulative speed lost positivity')
        lo=np.full_like(y,cut[0]);hi=np.full_like(y,cut[-1]);z=y.copy()
        for _ in range(35):
            S=d.primitive(z,qi);err=S[0]-T[0]
            if abs(err).max()<4e-14:break
            left=err<0;lo=np.where(left,z,lo);hi=np.where(left,hi,z)
            trial=z-err/S[1];nxt=np.where((trial>lo)&(trial<hi),trial,(lo+hi)/2)
            z=np.where(abs(err)<2e-15,z,nxt)
        S=d.primitive(z,qi);err=abs(S[0]-T[0])
        if err.max()>4e-11:raise ArithmeticError(f'Material cumulative residual {err.max()}')
        ux=T[1]/S[1];ua=(T[2]-S[2])/S[1]
        uxx=(T[3]-S[3]*ux**2)/S[1]
        uxa=(T[4]-S[3]*ux*ua-S[4]*ux)/S[1]
        uaa=(T[5]-S[3]*ua**2-2*S[4]*ua-S[5])/S[1]
        result[:,live]=np.stack((z,ux,ua,uxx,uxa,uaa))
        return result
