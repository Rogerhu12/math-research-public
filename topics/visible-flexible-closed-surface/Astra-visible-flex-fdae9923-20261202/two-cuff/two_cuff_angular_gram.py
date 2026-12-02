"""Separated exact identities for the five intrinsic radial moments of a fifth-order shell."""
import argparse
import numpy as np
from numpy.polynomial import Polynomial, Legendre
from two_cuff_physical import BI,keys,inner,trace,rot,meridian
from two_arc_outer_cuff import cuff
from two_cuff_moments import quadrature,curv,moments
from two_cuff_fifth import FifthShell

class AngularGram:
    def __init__(self,layout,length,width,b,order=20):
        self.j,self.m=layout;self.length=length;self.width=width
        self.channels=[(m,c) for j,m,c in keys(1,self.m)]
        self.nc=len(self.channels)
        u,weights=quadrature(order);R=meridian(np.array([1.]),length,width)[0][0]
        native=[];native1=[]
        for m,c in self.channels:
            v=np.zeros((len(u),3));du=v.copy()
            if c==1:v[:,c]=np.sin(2*m*u);du[:,c]=2*m*np.cos(2*m*u)
            else:v[:,c]=np.cos(2*m*u);du[:,c]=-2*m*np.sin(2*m*u)
            native.append(v);native1.append(du)
        source=(inner(u),cuff(R,b,u,order=96,mirror=True)[:3])
        q=Polynomial([1,0,0,-10,15,-6]);yi=Polynomial([0,1]);yo=Polynomial([1,-1])
        self.extra=[q,Polynomial([1])-q]
        for src in source:native.append(src[0]);native1.append(src[1])
        k2=np.pi*(-1 if width else 3)
        for side in (0,1):
            a=trace(u,bool(side),b if side else BI)
            sig=1 if side==0 else -1
            l3=sig*length*k2/3;l4=-sig*length*np.pi/2
            d3=[];d4=[];d5=[]
            v0=1-(a[0]*a[0]).sum(1);v1=-2*(a[0]*a[1]).sum(1)
            for k,z in enumerate((v0,v1)):
                unit=np.zeros_like(a[k])
                if k==0:unit[:,0]=1
                diff=source[side][k]-source[1-side][k]
                c3=l3*(a[k]-unit)+10*diff
                c4=l4*(a[k]-unit)-15*diff+8*c3
                c5=6*diff-28*c3+8*c4;c5[:,2]+=length*k2*k2*z/10
                d3.append(c3);d4.append(c4);d5.append(c5)
            t,other=(yi,yo) if side==0 else (yo,yi)
            for degree,d in zip((3,4,5),(d3,d4,d5)):
                native.append(d[0]);native1.append(d[1]);self.extra.append(t**degree*other**8)
        angular=np.stack(native,axis=-1)
        deriv=np.stack([v1+rot(v) for v1,v in zip(native1,native)],axis=-1)
        self.H=[]
        for matrix in (angular,deriv):
            self.H.append(np.einsum('u,uci,ucj->ij',weights,matrix,matrix,optimize=True))
    def radial(self,y,x,jac=False):
        r,z,ry,zy,ryy,zyy=meridian(y,self.length,self.width)
        p=y*(1-y);pd=1-2*y
        w=(4*p)**6;w1=24*(4*p)**5*pd;w2=480*(4*p)**4*pd**2-48*(4*p)**5
        rs=[[],[],[]]
        for j in range(self.j):
            poly=Legendre.basis(j);v=poly(2*y-1);v1=2*poly.deriv()(2*y-1);v2=4*poly.deriv(2)(2*y-1)
            for row,value in zip(rs,(w*v,w1*v+w*v1,w2*v+2*w1*v1+w*v2)):row.append(value)
        rs=[np.stack(row,axis=1) for row in rs]
        ax=[]
        for d,(baseR,baseZ) in enumerate(((r,z),(ry,zy),(ryy,zyy))):
            c=rs[d]@x.reshape(self.j,self.nc)
            c[:,self.channels.index((0,0))]+=baseR
            c[:,self.channels.index((0,2))]+=baseZ
            ax.append(np.c_[c,np.column_stack([f.deriv(d)(y) for f in self.extra])])
        a,a1,a2=ax;H0,H1=self.H
        v0=a1@H0;v1=a2@H0;w0=a@H1;w1=a1@H1;w2=a2@H1
        dot=lambda l,r:np.sum(l*r,axis=1,keepdims=True)
        ret=[dot(a1,v0),dot(a,w0),2*dot(a2,v0),2*dot(a1,w0),2*(dot(a1,w1)+dot(a2,w0))]
        if not jac:return ret,None
        def derivative(rad,v):
            return (rad[:,:,None]*v[:,None,:self.nc]).reshape(len(y),1,-1)
        p0,p1,p2=rs
        grad=[2*derivative(p1,v0),2*derivative(p0,w0),2*(derivative(p2,v0)+derivative(p1,v1)),
            2*(derivative(p1,w0)+derivative(p0,w1)),
            2*(2*derivative(p1,w1)+derivative(p2,w0)+derivative(p0,w2))]
        return ret,grad

def audit(path):
    raw=np.load(path);j,m=raw['keys'][:,:2].max(0);layout=(int(j+1),int(m));x=raw['coeff']
    L,w,b=[float(raw[k]) for k in ('length','width','b')]
    y=np.array([0,.001,.047,.092,.207,.491,.633333333,.751,.917,.959,1.])
    old=moments(FifthShell,layout,y,x,L,w,b,32,True,chunk=20)
    for order in (8,12,20,32):
        obj=AngularGram(layout,L,w,b,order)
        trial=obj.radial(y,x,True)
        err0=max(float(np.max(abs(a-z))) for a,z in zip(trial[0],old[0]))
        err1=max(float(np.max(abs(a-z))) for a,z in zip(trial[1],old[1]))
        print('rule',order,'channel_count',obj.H[0].shape[0],'max_moment_diff',err0,'max_derivative_diff',err1,
              'max_Kg_diff',float(np.max(abs(curv(old)-curv(trial)))),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path');audit(p.parse_args().path)
