"""Exact pullback formulas for the frozen R9009 material coordinate and R9011 field."""
from functools import lru_cache
import hashlib
import numpy as np
from scipy.interpolate import BSpline
from window_fixed_fit import angular
from fast_window import FastWindowField
from reference_audit import dot

EXPECTED='253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630'

def spin(x,a):
    c=np.cos(a);s=np.sin(a)
    return np.stack((c*x[...,0]-s*x[...,1],s*x[...,0]+c*x[...,1],x[...,2]),axis=-1)

class MaterialRing:
    def __init__(self,jets,N):
        _,_,w,_,b,_,d=jets
        w,b,d=w[0],b[0],d[0]
        speed=np.sqrt(dot(w,w));sy=dot(w,b)/speed;syy=(dot(b,b)+dot(w,d)-sy*sy)/speed
        a,aa,aaa=[q.mean() for q in (speed,sy,syy)]
        f=speed/a
        fy=sy/a-speed*aa/a**2
        fyy=syy/a-2*sy*aa/a**2-speed*aaa/a**2+2*speed*aa**2/a**3
        self.k=np.arange(1,N//2+1);w=np.full(len(self.k),2.);w[-1]=1.
        self.co=np.fft.rfft(np.stack((f,fy,fyy)),axis=-1)[:,1:]*w/N
        self.prim=self.co/(1j*self.k)
    def evaluate(self,u,full=True):
        e=np.exp(1j*self.k[:,None]*u);S=self.co[0]@e;P=self.prim[0]@(e-1)
        if not full:return u+P.real,1+S.real
        pr=(self.prim@(e-1)).real;v=(self.co@e).real
        return u+pr[0],1+v[0],pr[1],pr[2],v[1],((1j*self.k*self.co[0])@e).real
    def shift(self,u,h):
        a=self.evaluate(u)
        if h==0:return u.copy(),np.zeros_like(u),np.ones_like(u),np.zeros_like(u),np.zeros_like(u),np.zeros_like(u),0.
        t=a[0]+h;q=u+h
        for i in range(6):
            v,d=self.evaluate(q,False);res=v-t;q-=res/d
            if np.abs(res).max()<3e-15:break
        b=self.evaluate(q);qy=(a[2]-b[2])/b[1];qu=a[1]/b[1]
        qyy=(a[3]-b[3]-2*b[4]*qy-b[5]*qy*qy)/b[1]
        qyu=(a[4]-(b[4]+b[5]*qy)*qu)/b[1];quu=(a[5]-b[5]*qu*qu)/b[1]
        return q,qy,qu,qyy,qyu,quu,float(np.abs(b[0]-t).max())

class FrozenShell:
    def __init__(self,source,path,order=768):
        self.field=FastWindowField(source);self.order=order;self.uniform=2*np.pi*np.arange(order)/order
        raw=np.load(path);self.co=raw['coeff'];assert hashlib.sha256(self.co.astype('<f8').tobytes()).hexdigest()==EXPECTED
        self.desc=[tuple(k) for k in raw['desc']];self.modes=int(max(k[0] for k in self.desc)//3)
        self.spline=BSpline(raw['knots'],np.pad(self.co,((3,3),(0,0))),5)
    def physical(self,y,u):
        jets=self.field.jets(np.array([y]),u)[:6];desc,ang=angular(u,self.modes);assert desc==self.desc
        cf=[self.spline(y,nu=i) for i in range(3)]
        return [s[0]+np.einsum('k,ukc->uc',cf[dy],ang[du],optimize=True)
                for s,(dy,du) in zip(jets,((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)))]
    @lru_cache(maxsize=768)
    def ring(self,y):
        return MaterialRing(self.field.jets(np.array([y]),self.uniform),self.order)
    def material_jets(self,y,u,h,ring):
        q,qy,qu,qyy,qyu,quu,err=ring.shift(u,h)
        if h==0:return self.physical(y,u),err
        x,v,w,a,b,c=self.physical(y,q);l=lambda z:z[:,None]
        out=[x,v+w*l(qy),w*l(qu),a+2*b*l(qy)+c*l(qy*qy)+w*l(qyy),
             (b+c*l(qy))*l(qu)+w*l(qyu),c*l(qu*qu)+w*l(quu)]
        return [spin(z,q-u) for z in out],err
