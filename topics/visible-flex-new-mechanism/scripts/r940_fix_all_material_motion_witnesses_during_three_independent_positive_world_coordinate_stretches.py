"""Three coordinate primitives fix every registered witness and every selected grid plane exactly."""
from functools import lru_cache

import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss as raw_leggauss

leggauss=lru_cache(maxsize=8)(raw_leggauss)

THETA=.08
COMPENSATION=.01


def templates(u):
    eta=16*u**2*(1-u)**2
    de=32*u*(1-u)*(1-2*u)
    smooth=u**3*(10-15*u+6*u**2)
    ds=30*u**2*(1-u)**2
    z=2*u-1
    f=np.stack((1-smooth-15*eta/16,smooth-15*eta/16,eta*z,eta*(z*z-1/7)),axis=-1)
    df=np.stack((-ds-15*de/16,ds-15*de/16,de*z+2*eta,de*(z*z-1/7)+4*z*eta),axis=-1)
    return f,df,eta,de


class Coordinate:
    def __init__(self,marks,diameter):
        count=4+int(np.ceil(4*(np.max(marks)-np.min(marks))/diameter))
        regular=np.linspace(np.min(marks)-diameter/2,np.max(marks)+diameter/2,count+1)
        self.edges=np.unique(np.r_[regular,marks]);self.h=np.diff(self.edges)
        if not self.h.max()<=diameter/4+1e-12:raise ArithmeticError('a witness interval is too wide')
        self.ng=len(self.h)
        # Very short gaps keep both the position and the derivative fixed. Adjacent long gaps meet them with zero slope change.
        live=self.h>diameter/90
        k=0;vertices=np.full(self.ng+1,-1,dtype=int)
        for j in range(1,self.ng):
            if live[j-1] and live[j]:vertices[j]=k;k+=1
        self.dofs=np.full((self.ng,4),-1,dtype=int)
        for j in np.flatnonzero(live):
            self.dofs[j,:2]=vertices[j:j+2]
            self.dofs[j,2:]=[k,k+1];k+=2
        self.count=k

    def locate(self,z):
        j=np.searchsorted(self.edges,z,side='right')-1
        inside=(j>=0)&(j<self.ng);j=np.clip(j,0,self.ng-1)
        return j,np.clip((z-self.edges[j])/self.h[j],0.,1.),inside

    def design(self,z):
        j,u,on=self.locate(z);f,df,_,_=templates(u)
        m=np.zeros((len(z),self.count));v=np.zeros_like(m);idx=np.arange(len(z))
        for k in range(4):
            ids=self.dofs[j,k];use=on&(ids>=0)
            m[idx[use],ids[use]]=f[use,k]
            v[idx[use],ids[use]]=df[use,k]/self.h[j[use]]
        return m,v


    def linearization(self,z,trust):
        m,B=self.design(z);j,u,on=self.locate(z);_,_,eta,de=templates(u)
        c=np.zeros_like(m);cp=np.zeros_like(m)
        for k in range(4):
            ix=self.dofs[j,k];use=on&(ix>=0)
            c[np.flatnonzero(use),ix[use]]+=.65*4*trust*eta[use]
            cp[np.flatnonzero(use),ix[use]]+=.65*4*trust*np.abs(de[use])/self.h[j[use]]
        return m,B,c,cp

    def chord(self,a,b,trust):
        # Return true linear averages and coefficientwise upper estimates for the absolute remainders.
        delta=b-a
        xs=np.zeros(self.count);ds=xs.copy();xx=xs.copy();dx=xs.copy();uc=xs.copy();dc=xs.copy()
        if delta==0:return xs,ds,xx,dx,uc,dc
        breaks=np.r_[0.,np.sort((self.edges[(self.edges>min(a,b))&(self.edges<max(a,b))]-a)/delta),1.]
        gp,w=leggauss(4);gp=(gp+1)/2;w=w/2
        for lo,hi in zip(breaks[:-1],breaks[1:]):
            u=lo+(hi-lo)*gp;z=a+u*delta;j,f,on=self.locate(z)
            if not np.all(on):continue
            if np.any(j!=j[0]):raise ArithmeticError('coordinate interval not split')
            gap=j[0];K,DK,_,_=templates(f);weight=w*(hi-lo);slopeweight=weight*(1-u)/self.h[gap]
            for k,ix in enumerate(self.dofs[gap]):
                if ix<0:continue
                xs[ix]+=weight@K[:,k];ds[ix]+=slopeweight@DK[:,k]
                xx[ix]+=hi-lo;dx[ix]+=10*slopeweight.sum()
                uc[ix]+=.65*4*trust*(hi-lo);dc[ix]+=.65*4*trust*4*slopeweight.sum()
        return xs,ds,xx,dx,uc,dc

    def controls(self,a,order=24):
        if np.max(np.abs(a),initial=0)>.0200000001:raise ArithmeticError('invalid positive world trust box')
        c=np.pad(a,(0,1))[self.dofs]
        z,w=leggauss(order);v=(z+1)/2;w=w/2;f,_,eta,_=templates(v)
        h=[]
        for row in c:
            x=f@row
            def err(b):
                # Rationalization keeps the integral defect reliable at near-identity rows.
                y=x+b*eta
                return float(w@(y/(np.sqrt(1+y)+1)))
            if abs(err(0.))<3e-16:b=0.
            else:
                if err(0.)>0 or err(COMPENSATION)<=0:raise ArithmeticError('failed to enclose the unique exact interval compensation')
                b=brentq(err,0.,COMPENSATION,xtol=7e-16)
            h.append(b)
        return c,np.array(h)

    def apply(self,z,data,order=20):
        c,b=data;j,u,on=self.locate(z);f,df,eta,de=templates(u)
        x=np.sum(f*c[j],axis=-1)+b[j]*eta
        xp=(np.sum(df*c[j],axis=-1)+b[j]*de)/self.h[j]
        z0,w=leggauss(order);part=u[:,None]*(z0+1)/2
        g,_,v,_=templates(part)
        xi=np.sum(g*c[j,None,:],axis=-1)+b[j,None]*v
        motion=self.h[j]*u/2*((xi/(1+np.sqrt(1+xi)))@w)
        root=np.sqrt(1+x)
        return z+np.where(on,motion,0.),np.where(on,root,1.),np.where(on,xp/(2*root),0.)


class Atlas:
    def __init__(self,marks,D):
        self.axes=[Coordinate(q,D) for q in marks.T];self.D=D
        self.sizes=np.cumsum([a.count for a in self.axes])
        self.total=int(self.sizes[-1])

    def controls(self,a,order=24):
        parts=np.split(a,self.sizes[:-1]);return [k.controls(p,order) for k,p in zip(self.axes,parts)]

    def apply(self,X,data,order=20):
        return tuple(np.column_stack(v) for v in zip(*(a.apply(X[:,i],data[i],order) for i,a in enumerate(self.axes))))
