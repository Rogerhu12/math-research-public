"""Physical complete windowed resonant shell including the balanced mean and third harmonics."""
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.interpolate import BSpline
from accurate_shell import AccurateShell
from paired_shell import PairedShell
from phase_kinematics import MaterialRing
from reference_audit import rot
from third_transport import zero_profile

class FullThird(AccurateShell):
    checkpoint=None
    def __init__(self,source,path,order=768):
        super().__init__(source,path,order);table=np.load(self.checkpoint);self.third=BSpline(table['knots'],table['coeff'],5);self.mean=table['zero'];self.stage=getattr(self,'stage',1.)
    def physical(self,y,u):return ThirdPairs(self,u).at(y)
    @lru_cache(maxsize=160)
    def ring(self,y):
        u=self.uniform;pair=ThirdPairs(self,u);j=pair.at(y);wv=self.field.jets(np.array([y]),u)[6][0]+pair.add_yyu(y)
        return MaterialRing(tuple(b[None,:,:] for b in (*j,wv)),self.order)

class ThirdPairs(PairedShell):
    def __init__(self,f,u):
        super().__init__(f,u);self.wav=[]
        for a in range(3):
            self.wav.append(np.stack([np.stack((np.cos(m*u+a*np.pi/2),np.sin(m*u+a*np.pi/2),np.cos(m*u+a*np.pi/2)),axis=1)*m**a for m in (3,9)],axis=1))
    def add_yyu(self,y):
        f=self.f;y=np.broadcast_to(np.asarray(y),(len(self.u),));s=np.clip(y/.4,0,1);w=1-(1-s)**3*(1+3*s+6*s*s);w1=30*s*s*(1-s)**2/.4;w2=60*s*(1-s)*(1-2*s)/.4**2
        cf=[f.third(y,nu=i).reshape(len(y),2,3) for i in range(3)];cyy=w[:,None,None]*cf[2]+2*w1[:,None,None]*cf[1]+w2[:,None,None]*cf[0]
        n=np.sum(cyy*self.wav[0],axis=1);n[:,0]+=zero_profile(y,f.mean)[2][:,0]
        return f.stage*(np.sum(cyy*self.wav[1],axis=1)+rot(n))
    def at(self,y):
        f=self.f;u=self.u;y=np.broadcast_to(np.asarray(y),(len(u),));out=super().at(y)
        # Undo all 2533 interior controls. The 9009 physical window and base remain present.
        for i,(d,a) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):out[i]-=np.einsum('uk,ukc->uc',f.spline(y,nu=d),self.ang[a])
        if f.stage==0:return out
        cf=[f.third(y,nu=i).reshape(len(y),2,3) for i in range(3)]
        # Protect the two true inner windows by retaining the published shoulder cutoff.
        s=np.clip(y/.4,0.,1.);w=1-(1-s)**3*(1+3*s+6*s*s);w1=30*s*s*(1-s)**2/.4;w2=60*s*(1-s)*(1-2*s)/.4**2
        K=lambda q:q[:,None,None]
        adv=[K(w)*cf[0],K(w)*cf[1]+K(w1)*cf[0],K(w)*cf[2]+2*K(w1)*cf[1]+K(w2)*cf[0]]
        mean=zero_profile(y,f.mean)
        def plain(d,a):
            v=np.sum(adv[d]*self.wav[a],axis=1)
            if a==0:v[:,0]+=mean[d][:,0];v[:,2]+=mean[d][:,1]
            return v
        x,v,b=plain(0,0),plain(1,0),plain(2,0);p=plain(0,1)
        ds=(x,v,p+rot(x),b,plain(1,1)+rot(v),plain(0,2)+2*rot(p)+rot(rot(x)))
        return [a+f.stage*b for a,b in zip(out,ds)]
