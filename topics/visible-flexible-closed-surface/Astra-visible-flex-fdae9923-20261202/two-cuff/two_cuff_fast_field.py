"""Separated 25-channel physical evaluator; dense parameter Jacobians only when requested."""
from functools import lru_cache
import numpy as np
from numpy.polynomial import Legendre,Polynomial
from two_cuff_physical import BI,inner,trace,meridian,rot,keys
from two_arc_outer_cuff import cuff

@lru_cache(maxsize=64)
def angular_factory(mmax,length,width,b,angle_tuple):
    u=np.array(angle_tuple)
    R=meridian(np.array([1.]),length,width)[0][0]
    native=[[],[],[]]
    def add(p): 
        for dst,v in zip(native,p):dst.append(v)
    for _,m,c in keys(1,mmax):
        a=np.zeros((len(u),3));ad=a.copy()
        if c==1:a[:,c]=np.sin(2*m*u);ad[:,c]=2*m*np.cos(2*m*u)
        else:a[:,c]=np.cos(2*m*u);ad[:,c]=-2*m*np.sin(2*m*u)
        add((a,ad,-(2*m)**2*a))
    src=(inner(u),cuff(R,b,u,order=96,mirror=True)[:3]);add(src[0]);add(src[1])
    k2=np.pi*(-1 if width else 3)
    for side in (0,1):
        a=trace(u,bool(side),b if side else BI)
        sign=1 if not side else -1;l3=sign*length*k2/3;l4=-sign*length*np.pi/2
        z0=1-(a[0]*a[0]).sum(1);z1=-2*(a[0]*a[1]).sum(1);z2=-2*((a[1]*a[1]).sum(1)+(a[0]*a[2]).sum(1))
        d3=[];d4=[];d5=[]
        for j,z in enumerate((z0,z1,z2)):
            unit=np.zeros_like(a[j])
            if j==0:unit[:,0]=1.
            delta=src[side][j]-src[1-side][j]
            t3=l3*(a[j]-unit)+10*delta
            t4=l4*(a[j]-unit)-15*delta+8*t3
            t5=6*delta-28*t3+8*t4;t5[:,2]+=length*k2**2*z/10
            d3.append(t3);d4.append(t4);d5.append(t5)
        add(d3);add(d4);add(d5)
    w=np.stack(native[0],axis=-1)
    w1=np.stack([p+rot(q) for p,q in zip(native[1],native[0])],axis=-1)
    w2=np.stack([s+2*rot(p)+rot(rot(q)) for s,p,q in zip(native[2],native[1],native[0])],axis=-1)
    return w,w1,w2

@lru_cache(maxsize=384)
def radial_factory(jmax,mmax,length,width,y_tuple):
    y=np.array(y_tuple)
    t=y*(1-y);td=1-2*y
    w=(4*t)**6;w1=24*(4*t)**5*td;w2=480*(4*t)**4*td**2-48*(4*t)**5
    rows=[[],[],[]]
    for j in range(jmax):
        p=Legendre.basis(j);a=p(2*y-1);ad=2*p.deriv()(2*y-1);add=4*p.deriv(2)(2*y-1)
        for v,z in zip(rows,(w*a,w1*a+w*ad,w2*a+2*w1*ad+w*add)):v.append(z)
    rs=[np.stack(v,axis=1) for v in rows]
    nc=len(keys(1,mmax))
    r,z,ry,zy,ryy,zyy=meridian(y,length,width)
    t=Polynomial([0,1]);o=Polynomial([1,-1]);q=Polynomial([1,0,0,-10,15,-6])
    extra=[q,Polynomial([1])-q]+[s**k*e**8 for s,e in ((t,o),(o,t)) for k in (3,4,5)]
    base=[]
    for d,(a,c) in enumerate(((r,z),(ry,zy),(ryy,zyy))):
        mat=np.zeros((len(y),nc+8));mat[:,0]=a;mat[:,1]=c
        for n,g in enumerate(extra):mat[:,nc+n]=g.deriv(d)(y)
        base.append(mat)
    return rs,base,nc

class FastFifth:
    def __init__(self,j,m,y,u,length,width,b):
        self.y,self.u=y,u;self.keys=keys(j,m)
        self.rs,self.base,self.nc=radial_factory(j,m,length,width,tuple(y))
        self.ang=angular_factory(m,length,width,b,tuple(u))
        self.J=None
    def fields(self,x):
        c=x.reshape(-1,self.nc);a=[]
        for r,v in zip(self.rs,self.base):
            g=v.copy();g[:,:self.nc]+=r@c;a.append(g)
        out=[]
        for n,k in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            w=self.ang[k];out.append((a[n]@w.reshape(-1,w.shape[-1]).T).reshape(len(self.y),len(self.u),3))
        return out
    def jacobian(self):
        out=[]
        for n,k in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            w=self.ang[k][:,:,:self.nc]
            out.append((self.rs[n][:,None,None,:,None]*w[None,:,:,None,:]).reshape(len(self.y),len(self.u),3,-1))
        self.J=out

if __name__=='__main__':
    import sys
    from two_cuff_fifth import FifthShell
    d=np.load(sys.argv[1]);x=d['coeff'];j,m=d['keys'][:,:2].max(0)
    y=np.array([.00,.01,.05,.2,.455,.6333333,.874,.991,1.]);u=(np.arange(73)+.29)*np.pi/73
    args=(j+1,m,y,u,float(d['length']),float(d['width']),float(d['b']))
    fast=FastFifth(*args);old=FifthShell(*args);fast.jacobian()
    print('jets',max(np.max(abs(a-b)) for a,b in zip(fast.fields(x),old.fields(x))))
    print('all_columns',max(np.max(abs(a-b)) for a,b in zip(fast.J,old.J)))
