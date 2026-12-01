"""Complete six-chart position attached at both R464 boundary circles."""
import hashlib
import json
import importlib.util
from pathlib import Path
from functools import lru_cache

import numpy as np
from scipy.interpolate import BSpline
from scipy.integrate import solve_ivp

def module(n):
    spec=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

Ref=module('3f95_strong_waist_four_frenet_marked_positions')
END=16/25
JETS=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]

def fourier(u,k,d):
    a=np.arange(1,k+1);p=u[:,None]*a+d*np.pi/2
    f=np.zeros((len(u),2*k+1));f[:,0]=d==0
    f[:,1::2]=np.cos(p)*a**d;f[:,2::2]=np.sin(p)*a**d
    return f

def hpoly(u,der):
    a=[[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]]
    return np.stack([np.polynomial.polynomial.polyval(u,np.polynomial.polynomial.polyder(v,der)) for v in a])

def power(x,k):
    r,v,a=x
    return np.stack((r**k,k*r**(k-1)*v,k*r**(k-1)*a+k*(k-1)*r**(k-2)*v*v))

def product(a,b):
    return np.stack((a[0]*b[0],a[0]*b[1]+a[1]*b[0],
                     a[0]*b[2]+2*a[1]*b[1]+a[2]*b[0]))

class Family:
    def __init__(self,manifest):
        p=Path(manifest);self.ref=Ref.Family()
        self.original=self.ref.original;self.m=self.ref.m
        spec=json.loads(p.read_text())
        if spec['shape']!=[66,17,3,3,207] or spec['metric']!=self.original.metric_id:
            raise ValueError('unknown collar basis or target')
        self.z={}
        for sign,digest in zip((-1,1),spec['ids']):
            file=p.with_name('trace-'+str(sign)+'.bin')
            with file.open('rb') as fp:actual=hashlib.file_digest(fp,'sha256').hexdigest()
            if digest!=actual:raise ValueError('wrong collar bytes')
            self.z[sign]=np.memmap(file,dtype='<f8',mode='r',shape=spec['shape'])
        self.identity=dict(traces=spec['ids'],reference=self.original.metric_id,marks=self.ref.identity,
                           function='paired-powers-2-1',seam='common signed meridian arclength 800/391',
                           source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
        self.physical=hashlib.sha256(json.dumps(self.identity,sort_keys=True).encode()).hexdigest()
        self.r0,self.z0=self.profile(0,np.array([1-END]))[0,:,0]
        self.arcs=[];self.edges=[0.]
        for j in range(6):
            l=1-END if j==0 else 0.;r=END if j==5 else 1.
            def speed(x,y,k=j):
                return np.hypot(*self.profile(k,np.array([x]))[1,:,0])
            sol=solve_ivp(speed,(l,r),[0.],rtol=3e-12,atol=2e-13,method='DOP853',max_step=.025,dense_output=True)
            self.arcs.append(sol.sol);self.edges.append(self.edges[-1]+sol.y[0,-1])
    def profile(self,j,x):
        v=self.original.old._data(j,x)
        return np.stack((np.stack(v[:2]),np.stack(v[4:6]),np.stack(v[8:10])))
    @lru_cache(maxsize=2)
    def coefficients(self,sg,t):
        weights=np.polynomial.chebyshev.chebvander(1-2*t,16).ravel()
        a=np.einsum('l,ildck->idck',weights,self.z[sg],optimize=False)
        if sg==1:
            a[0,2]=np.einsum('l,lck->ck',weights,self.z[-1][0,:,2],optimize=False)+(800/391)*a[0,1]
        return a
    def native(self,sg,v,t):
        h=(END-1)/65
        i=np.clip(np.floor((v-1)/h).astype(int),0,64)
        x=((v-1)/h-i)[:,None,None];c=self.coefficients(sg,t)
        p,d,a=np.moveaxis(c[i],1,0)
        q,w,b=np.moveaxis(c[i+1],1,0)
        coef=[p,h*d,.5*h*h*a,10*(q-p)-(6*d+4*w)*h+(b-3*a)*h*h/2,
              -15*(q-p)+(8*d+7*w)*h+(3*a-2*b)*h*h/2,6*(q-p)-3*(d+w)*h+(b-a)*h*h/2]
        out=[]
        for der in range(3):
            val=np.zeros_like(p)
            for k in range(5,der-1,-1):
                fac=1 if der==0 else k if der==1 else k*(k-1)
                val=val*x+fac*coef[k]
            out.append(val/h**der)
        return np.stack(out)
    def transported(self,j,x,t):
        top=self.coefficients(-1,t)[-1,0];bottom=self.coefficients(1,t)[-1,0]
        er=np.zeros_like(top);er[0,1]=er[1,2]=1
        ez=np.zeros_like(top);ez[2,0]=1
        middle=(top+bottom)/2-self.r0*er
        vertical=(top-bottom)/(2*self.z0)-ez
        r,z=np.moveaxis(self.profile(j,x),1,0)
        return (r[...,None,None]*er+z[...,None,None]*ez+
                power(r/self.r0,2)[...,None,None]*middle+
                product(z,r/self.r0)[...,None,None]*vertical)
    def rows(self,j,x,t):
        out=self.transported(j,x,t)
        if j not in (0,5):return out
        sign=-1 if j==0 else 1
        v=1-x if j==0 else x
        scale=np.array([1,sign,1]);fac=scale[:,None,None,None]
        xe=1-END if j==0 else END
        delta=self.coefficients(sign,t)[-1]-self.transported(j,np.array([xe]),t)[:,0]*scale[:,None,None]
        inside=v<END
        if inside.any():
            for d in range(3):
                poly=hpoly(v[inside]/END,d)*np.array([END**(k-d)*sign**d for k in range(3)])[:,None]
                out[d,inside]+=np.einsum('ix,ick->xck',poly,delta)
        if (~inside).any():out[:,~inside]=self.native(sign,v[~inside],t)*fac
        return out
    def six(self,j,x,u,h=0.):
        x=np.atleast_1d(x).astype(float);u=np.atleast_1d(u).astype(float)
        a=self.rows(j,x,float(h)/(np.pi/3))
        out=np.stack([a[k]@fourier(u,103,l).T for k,l in JETS]).swapaxes(-2,-1)
        if j in (1,4):
            out+=self.ref.six(j,x,u,0.)-self.ref.exterior(j,x,u,0.)
        return out
    def basis(self,j,x,u,spans,modes):
        a=self.profile(j,x);speed=np.hypot(*a[1]);L=self.edges[-1]
        l=1-END if j==0 else 0.;r=END if j==5 else 1.
        q=(self.edges[j]+self.arcs[j](np.clip(x,l,r))[0])/L
        qd=speed/L;qdd=np.sum(a[1]*a[2],axis=0)/(speed*L)
        knots=np.r_[np.zeros(5),np.linspace(0,1,spans+1),np.ones(5)]
        spline=BSpline(knots,np.eye(len(knots)-6),5)
        z=np.clip(q,0,1);b=[spline(z)[:,3:-3],spline(z,1)[:,3:-3]*qd[:,None],
             spline(z,2)[:,3:-3]*qd[:,None]**2+spline(z,1)[:,3:-3]*qdd[:,None]]
        for y in b:y[(x<l)|(x>r)]=0.
        return b,[fourier(u,modes,d) for d in range(3)]

def load_family(manifest):
    return Family(manifest)
