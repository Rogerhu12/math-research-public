"""Evaluate the actual triangular area coordinates of the equal-area world family and two orientations of their material shear."""
from pathlib import Path
from types import SimpleNamespace
import json
import numpy as np
from scipy.ndimage import spline_filter,spline_filter1d
import geometry as E
from joint_all import signed_witness
import center

def pos(x):
    b=E.Basis(x,8,10,1);return SimpleNamespace(y=x,small=b,b=b.b)
def asgrid(n,m,shift):
    return np.stack(np.meshgrid((np.arange(n)+shift)/n,(np.arange(m)+shift)/m,indexing='ij'),axis=-1).reshape(-1,2)
def uni(c,x,der=0):
    i,w=E.axis(x,len(c),der);return (c[i]*w[der]).sum(1)
class Area:
    def __init__(self,rho):
        self.n,self.m=rho.shape;self.avg=rho.mean()
        ky=np.fft.fftfreq(self.m,d=1/self.m);kx=np.fft.fftfreq(self.n,d=1/self.n)
        ay=np.zeros_like(ky,dtype=complex);ay[1:]=1/(2j*np.pi*ky[1:])
        ax=np.zeros_like(kx,dtype=complex);ax[1:]=1/(2j*np.pi*kx[1:])
        v=np.fft.ifft2(np.fft.fft2(rho)*ay[None,:]).real
        h=np.fft.ifft(np.fft.fft(rho.mean(1))*ax).real/self.avg
        self.v=spline_filter(v,order=5,mode='grid-wrap');self.h=spline_filter1d(h,order=5,mode='grid-wrap')
        self.h0=uni(self.h,np.array([0.]))[0]
    def alpha(self,x,second=False):
        a=x+uni(self.h,x)-self.h0;b=1+uni(self.h,x,1)
        return (a,b,uni(self.h,x,2)) if second else (a,b)
    def values(self,t,w,order=1):
        return E.Basis(np.column_stack([t,w]),self.n,self.m,order).jets(self.v)[...,0]
    @staticmethod
    def invert(u,measure):
        base=np.floor(u);u=u-base;z=u.copy();lo=np.zeros_like(z);hi=np.ones_like(z)
        for it in range(28):
            val,der=measure(z);err=val-u
            if np.abs(err).max()<3e-13:return z+base
            if np.min(der)<=0:raise ArithmeticError('primitive interpolant lost monotonicity')
            lo=np.where(err<0,z,lo);hi=np.where(err>0,z,hi)
            new=z-err/der;move=np.abs(err)>1e-13
            z=np.where(move,np.where((new>lo)&(new<hi),new,(lo+hi)/2),z)
        if abs(measure(z)[0]-u).max()>1e-10:raise ArithmeticError('primitive inverse tolerance')
        return z+base
    def inverse(self,z):
        x=self.invert(z[:,0],self.alpha)
        _,b,bx=self.alpha(x,True);b*=self.avg;bx*=self.avg
        zero=self.values(x,np.zeros_like(x))
        def beta(y):
            v=self.values(x,y)
            return y+(v[:,0]-zero[:,0])/b,1+v[:,2]/b
        y=self.invert(z[:,1],beta);v=self.values(x,y)
        db=(v[:,1]-zero[:,1])/b-(v[:,0]-zero[:,0])*bx/b**2;dy=1+v[:,2]/b
        J=np.zeros((len(x),2,2));J[:,0,0]=self.avg/b;J[:,1,1]=1/dy;J[:,1,0]=-db*J[:,0,0]/dy
        return np.column_stack([x,y]),J

class Material:
    def __init__(self,world,C,t,n,m):
        self.world,self.t,self.c=world,t,E.hats(t)@C
        base=E.Registered(world,t,self.c,E.grid(n,m,0.))
        rho=np.sqrt(np.linalg.det(base.G)).reshape(n,m);self.maps=[Area(rho),Area(rho.T)]
        self.area=rho.mean()
    def evaluate(self,z,rev,A0):
        m=self.maps[rev]
        if rev:z=z[:,::-1]
        y,J=m.inverse(z)
        if rev:
            y=y[:,::-1].copy();J=J[:,::-1,::-1].copy()
        q=E.Registered(self.world,self.t,self.c,pos(y));scale=np.sqrt(A0/self.area)
        T=scale*J.swapaxes(1,2)@q.Ty;G=T@T.swapaxes(1,2)
        return q.Y*scale,G,float(np.max(abs(np.sqrt(np.linalg.det(G))/A0-1)))
def center_stats(G):
    from itertools import islice
    data=G.swapaxes(0,1);targets=[];lower=upper=0.
    for a in range(0,len(data),80):
        h,v=center.solve(data[a:a+80],stages=((24.,.012),(96.,.0025),(450.,.0005),(1400.,.00015)))
        upper=max(upper,v['log_upper'].max());lower=max(lower,v['unrestricted_log_lower'].max())
        targets.append(np.cosh(v['log_upper'])[:,None,None]*h)
    return dict(upper=float(np.tanh(upper)),lower=float(np.tanh(lower))),np.concatenate(targets)
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    C=np.load(p/'actual-diameter-torus-shape-registration-and-target.npz')['controls']
    w=E.World(p);t=np.linspace(0,1,17);work=asgrid(37,43,.191);records=[];bank={}
    for n,m in ((81,89),(127,137)):
        info=[[],[]];GG=[[],[]];coords=[[],[]];A0=None
        for j,tt in enumerate(t):
            obj=Material(w,C,tt,n,m)
            if j==0:A0=obj.area
            for rev in (0,1):
                x,g,e=obj.evaluate(work,rev,A0)
                info[rev].append(e);GG[rev].append(g);coords[rev].append(x)
        z=[]
        for rev in (0,1):
            data=np.stack(GG[rev]);positions=np.stack(coords[rev]);v,target=center_stats(data)
            v.update(order=rev,area_form_relative=float(max(info[rev])),signed_marks=[float(signed_witness(positions[0],positions[-1],k)['lower']/2.66478) for k in (1,-1)])
            z.append(v)
            if n==127:
                bank['world_order_'+str(rev)]=positions;bank['metric_order_'+str(rev)]=data;bank['fixed_target_order_'+str(rev)]=target
        records.append(dict(n=n,m=m,initial_area=A0,results=z))
        print('actual nested full area coordinates, free common metric and signed motion',records[-1],flush=True)
    np.savez_compressed(o/'actual-area-registered-bour-torus-two-whole-coordinate-orders.npz',material=work,times=t,**bank)
    (o/'whole-area-material-registration-and-determinant-refinement.json').write_text(json.dumps(records,indent=1))
if __name__=='__main__':main()
