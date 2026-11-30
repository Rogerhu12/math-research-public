"""Vectorized six physical jets of the common-metric sleeve problem, on its single upper shoulder."""
import hashlib
import importlib.util
from pathlib import Path

import numpy as np

p=Path(__file__).with_name('3f95_r262_thick_capsule_sleeves.py')
if hashlib.sha256(p.read_bytes()).hexdigest()!='c34c243d030aa85ca3d67c14d53e088d0000e88c38b5ee344a658c360fba0011':
    raise ValueError('Different closed capsule and material registration')
spec=importlib.util.spec_from_file_location('sleeves',p);S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)

class UpperShoulder:
    def __init__(self):
        self.body=S.Capsule()
        self.knots=self.body.planar.knots
        self.polys=np.stack(self.body.planar.data)
        # Primitive constants at the actual support-polynomial break angles.
        self.offset=np.array([self.body.planar.prefix[j]-self.body.planar.integral(p,l)
                  for j,(p,l) in enumerate(zip(self.body.planar.data,self.knots[:-1]))])
        self.xg,self.wg=np.polynomial.legendre.leggauss(24)

    def angular_data(self,theta):
        idx=np.clip(np.searchsorted(self.knots,theta,side='right')-1,0,len(self.offset)-1)
        c,ss=np.cos(theta),np.sin(theta)
        prim=[theta,ss]
        for k in range(2,5):prim.append((ss*c**(k-1)+(k-1)*prim[k-2])/k)
        integral=self.offset[idx].copy()
        for j in range(5):integral+=self.polys[idx,j]*prim[j]
        f,fp,rad=S.spine.curve_functions(theta)
        return f,fp,rad,integral+fp

    @staticmethod
    def curvature(y):
        e=float(S.E);v=np.minimum(y,1-y)/e;x=np.clip(v,0,1)
        return np.pi*x**3*(10-15*x+6*x*x)/(1-e)

    @staticmethod
    def cap_angle(y):
        e=float(S.E);z=np.minimum(y,1-y)
        v=np.clip(z/e,0,1);integral=np.where(z<e,e*v**4*(2.5-3*v+v*v),z-e/2)
        a=np.pi*integral/(1-e)
        return np.where(y>.5,np.pi-a,a)

    def profile(self,s):
        s=np.asarray(s,dtype=float)
        if np.any((s<0)|(s>1)):raise ValueError('The upper shoulder has true length one')
        z=np.full(s.shape,float(S.C));q=np.full(s.shape,self.body.width)
        # Separate the two short polynomial ramps, independent of the caller's radial partition.
        for l,r in zip((0,float(S.E),1-float(S.E)),(float(S.E),1-float(S.E),1)):
            h=np.clip(s-l,0,r-l)/2
            a=self.cap_angle(l+h[...,None]*(1+self.xg))
            q-=h*(np.sin(a)@self.wg);z+=h*(np.cos(a)@self.wg)
        angle=self.cap_angle(s);qs,zs=-np.sin(angle),np.cos(angle);k=self.curvature(s)
        qss,zss=-k*zs,k*qs
        # Exact two germs, robust to floating representations of pi and quadrature cancellation.
        q=np.where(s==1,-self.body.width,q);z=np.where((s==0)|(s==1),float(S.C),z)
        qs=np.where((s==0)|(s==1),0,qs)
        return q,z,qs,zs,qss,zss

    def jets(self,t,s,u):
        if not 0<=t<=1:raise ValueError('Phase outside the physical family')
        s=np.atleast_1d(np.asarray(s,float));u=np.atleast_1d(np.asarray(u,float))%(2*np.pi)
        q,z,qs,zs,qss,zss=[v[:,None] for v in self.profile(s)]
        f0=1+q;d=t*float(S.D);origin=np.pi/2
        th=np.broadcast_to(origin+u,(len(s),len(u))).copy();lo=np.full_like(th,origin);hi=np.full_like(th,origin+2*np.pi)
        for it in range(35):
            f,fp,rad,B=self.angular_data(th);r=1+d*rad
            diff=f0*(th-origin-u)+d*B
            if np.max(abs(diff))<1.5e-14:break
            hi=np.where(diff>0,th,hi);lo=np.where(diff<0,th,lo)
            new=th-diff/(r+q)
            th=np.where(abs(diff)<=3e-15,th,np.where((lo<=new)&(new<=hi),new,(lo+hi)/2))
        else:raise RuntimeError(('Physical inverse failed',float(np.max(abs(diff)))))
        N=np.stack((np.cos(th),np.sin(th),np.zeros_like(th)),axis=-1)
        T=np.stack((-N[...,1],N[...,0],N[...,2]),axis=-1);ez=np.array([0.,0.,1.])
        delta=u-(th-origin);den=r+q
        def vec(x,v):return np.asarray(x)[...,None]*v
        return dict(P=vec(1+d*f+q,N)+vec(d*fp,T)+vec(z,ez),
            U=vec(f0,T),V=vec(qs,N)+vec(zs,ez)+vec(qs*delta,T),D=vec(-f0*f0/den,N),
            B=vec(qs,T)-vec(f0*qs*delta/den,N),A=vec(qss-qs*qs*delta**2/den,N)+vec(qss*delta,T)+vec(zss,ez),
            phase=vec(float(S.D)*f,N)+vec(float(S.D)*(fp-B),T),
            target_E=np.ones(len(s)),target_G=f0[:,0]**2,analytic_shear=qs*delta)

def verify():
    a=UpperShoulder();s=np.array([.009,.03,.17,.31,.5,.73,.97,.991]);u=np.array([.005,.11,.74,2.22,4.007,5.5])
    t=.811;h=2e-6;x=a.jets(t,s,u)
    single=np.array([[a.body.position(g,.6+y,t)[0] for g in u] for y in s])
    error=float(np.max(abs(x['P']-single)));mx=0.
    for direction,k1,k2 in [('s','P','V'),('s','V','A'),('s','U','B'),('u','P','U'),('u','V','B'),('u','U','D'),('t','P','phase')]:
        vals=[]
        for step in (h,-h):vals.append(a.jets(t+(step if direction=='t' else 0),s+(step if direction=='s' else 0),u+(step if direction=='u' else 0))[k1])
        mx=max(mx,float(np.max(abs((vals[0]-vals[1])/(2*h)-x[k2]))))
    y=a.jets(1.,[0,1],u);boundary=max(float(np.max(abs(y[k]))) for k in ('A','B','analytic_shear'))
    if error>3e-14 or mx>3e-8 or boundary>1e-14:raise ArithmeticError((error,mx,boundary))
    print('independent true physical positions, seven jet finite differences, exact boundary zeros',error,mx,boundary)

if __name__=='__main__':verify()
