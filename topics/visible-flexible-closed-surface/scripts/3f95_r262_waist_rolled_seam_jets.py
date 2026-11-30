"""Analytic P, first and second material jets on the actual R395 flat rolled collar.

The integration and scalar root solves numerically evaluate the quadratures defining
the curve. The sibling rational checker supplies the strict all-angle shape bounds.
"""
import argparse
import json
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

A0 = 1/64
R0 = 51/50
TWOPI = 2*np.pi

def sphere(x):
    l=A0*np.sin(3*x)
    d=3*A0*np.cos(3*x)
    h,c=np.sin(l),np.cos(l)
    er=np.stack([np.cos(x),np.sin(x),np.zeros_like(x)],axis=-1)
    et=np.stack([-np.sin(x),np.cos(x),np.zeros_like(x)],axis=-1)
    ez=np.array([0.,0.,1.])
    T=c[...,None]*et+h[...,None]*ez
    w=np.hypot(c,d)
    N=(-c[...,None]*er+d[...,None]*(-h[...,None]*et+c[...,None]*ez))/w[...,None]
    U=(c*c+2*d*d)*h-9*c*l
    return T,N,np.cross(T,N),w,U

class Rolled:
    def __init__(self):
        w=lambda x: float(np.hypot(np.cos(A0*np.sin(3*x)),3*A0*np.cos(3*x)))
        self.k=6*quad(w,0,np.pi/3,epsabs=1e-14,epsrel=1e-14)[0]/TWOPI
        self.lam=np.sqrt((self.k-1)*(self.k+1))
        def rhs(x,_):
            t,_,_,w,_=sphere(np.asarray(x))
            return np.r_[1,R0*t]*w/self.k
        self.ode=solve_ivp(rhs,[0,TWOPI],np.zeros(4),method="DOP853",dense_output=True,atol=2e-14,rtol=1e-13,max_step=.06)
        if not self.ode.success:raise RuntimeError(self.ode.message)
        # Integrate the exact reflection/rotation symmetry to choose a D3 center.
        inc=self.ode.sol(TWOPI/3)[1:3]
        a=TWOPI/3
        rot=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
        self.center=np.r_[np.linalg.solve(np.eye(2)-rot,inc),self.ode.sol(np.pi)[3]/2]
    def xi(self,u):
        t=float(u%TWOPI)
        if t<1e-15:return 0.
        return brentq(lambda x:self.ode.sol(x)[0]-t,0,TWOPI,xtol=1e-14)
    def frame(self,u):
        x=self.xi(u);t,N,B,w,U=sphere(np.asarray(x))
        e=(-N+self.lam*B)/self.k;n=np.cross(e,t)
        om=self.k*U/w**3
        l=A0*np.sin(3*x);d=3*A0*np.cos(3*x);h,c=np.sin(l),np.cos(l)
        Up=c*d*(c*c-2*h*h+2*d*d-9)-27*h*d*l
        logw=(-c*h*d-9*d*l)/w**2
        bp=-(self.k/w)**2*(Up-3*U*logw)/w**2/self.lam
        return self.ode.sol(x)[1:]-self.center,e,t,n,-om/self.lam,bp
    def jets(self,r,angle):
        if not 1.014-1e-13<=r<=1.0200000000001:raise ValueError('outside original unmarked Euclidean collar')
        def ruling(u):
            _,_,_,_,b,_=self.frame(u)
            v=(r-R0)*(r+R0)/(R0+np.sqrt(R0**2+(1+b*b)*(r-R0)*(r+R0)))
            return v,np.arctan2(-v*b,R0+v)
        u=angle if r==R0 else brentq(lambda u:u+ruling(u)[1]-angle,angle-.16,angle+.16,xtol=1e-14)
        v,_=ruling(u);g,e,t,n,b,bp=self.frame(u)
        delta=angle-u;cd,sd=np.cos(delta),np.sin(delta)
        er,et=cd*e+sd*t,-sd*e+cd*t
        gr=b*cd+sd;gu=r*(-b*sd+cd)
        K=self.lam/(R0+v*(1-bp+b*b))
        return np.array([g+v*(e-b*t),er,r*et,K*gr*gr*n,et+K*gr*gu*n,-r*er+K*gu*gu*n])
    def seam(self,u):
        g,e,t,n,b,_=self.frame(u);c=self.lam/R0
        return g,e,t,n,np.array([c*b*b,c*b,c])

def fixture():
    a=Rolled();E=G=F=fd=0.
    for r in [1.0145,1.017,1.0197]:
        for u in np.linspace(-.4,TWOPI,19):
            p,v,w,rr,ru,uu=a.jets(r,u);h=1e-5
            v1=a.jets(r+h,u);v0=a.jets(r-h,u);u1=a.jets(r,u+h);u0=a.jets(r,u-h)
            jac=np.array([(v1[0]-v0[0]),(u1[0]-u0[0]),(v1[1]-v0[1]),(u1[1]-u0[1]),(u1[2]-u0[2])])/(2*h)
            fd=max(fd,float(np.max(np.abs(jac-np.array([v,w,rr,ru,uu])))))
            E=max(E,abs(v@v-1));F=max(F,abs(v@w));G=max(G,abs(w@w-r*r))
    if fd>1e-6 or max(E,F,G)>1e-12:raise ValueError((fd,E,F,G))
    return dict(k=a.k,closure=a.ode.sol(TWOPI)[1:].tolist(),edge_curvature=a.lam/R0,e=E,f=F,g=G,fd=fd)

if __name__=="__main__":
    print(json.dumps(fixture()))
