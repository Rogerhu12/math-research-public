"""Single moving outer sheet with genuine open static collars and four shape fiducials."""
from pathlib import Path
import importlib.util, argparse, json
import numpy as np
from scipy.interpolate import BPoly
from scipy.spatial import cKDTree

def mod(n):
    spec=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj
H=mod('3f95_short_waist_held_positions')
class Outer:
    def __init__(self,eps=1/400):
        self.width=.045;self.flat=.12;self.eps=eps;self.rf=1.12;self.ri=1.02;self.h=H.C*H.F(1.,self.width)[0]
        self.bs=[float(H.brentq(lambda b:H.interval(b,1,self.rf,self.width),-.389,-.387,xtol=1e-13)),.2]
        self.sol=H.interval(self.bs[0],1,self.rf,self.width,True);self.pout=self.rf**4
        self.sheet=BPoly.from_derivatives([self.ri,self.rf],[[0,0,0],[self.pout*self.rf/3,3*self.pout,3*8*.8*self.pout/self.rf]])
    def base(self,j,t):
        t=np.asarray(t,float);upper=j<3
        if j in (1,4):
            rr=self.rf-self.flat*t if upper else 1+self.flat*t
            sgn=-1 if upper else 1
            C=np.where(rr>=self.ri,self.sheet(rr),0)
            out=[rr,rr*0+self.h,rr*0,rr*0,C,rr*0+sgn*self.flat,rr*0,rr*0,rr*0,
                  np.where(rr>=self.ri,self.sheet(rr,1)*sgn*self.flat,0)]
        else:
            outer=j in (0,5);side=1 if outer else -1;sgn=1 if j in (2,5) else -1
            R=self.rf if outer else 1;v=t if sgn==1 else 1-t
            rr,rv,rvv,f,fp,fpp=H.terms(v,self.bs[int(not outer)],side,R,self.width)
            z=self.h-H.C*f
            if outer:
                p,q=self.sol.sol(v);p*=self.pout;q*=self.pout
                B=-H.C*f*q;C=(rr*p+8*rv*np.divide(f,fp,out=np.zeros_like(f),where=fp>0)*q)/3
                Bp=-H.C*fp*p*sgn;Cp=3*rv*p*sgn
            else:B=C=Bp=Cp=rr*0
            out=[rr,z,-3*B,B,C,sgn*rv,-sgn*H.C*fp,-3*Bp,Bp,Cp]
        if not upper:
            for k in (1,4,6,9):out[k]=-out[k]
        return out
    def target(self,j,t):
        r,z,A,B,C,rs,zs,As,Bs,Cs=self.base(j,t)
        return rs*rs+zs*zs+(self.eps**2/2)*(As**2+Bs**2+Cs**2),r*r+(self.eps**2/2)*((8*B)**2+9*C*C)
    def chart(self,j,t,u,theta=0,mark=True):
        r,z,A,B,C,*_=self.base(j,t)
        u=np.asarray(u);cc=np.cos(3*(u-theta))[None,:];ss=np.sin(3*(u-theta))[None,:]
        zz=z[:,None]+self.eps*C[:,None]*cc
        R=r[:,None]+self.eps*A[:,None]*cc;T=self.eps*B[:,None]*ss
        x=R*np.cos(u)-T*np.sin(u);y=R*np.sin(u)+T*np.cos(u)
        if j in (1,4) and mark:
            # Different isolated C^{2,alpha} germs at four affinely independent material points.
            for ch,angle,k in [(1,0,1),(1,2*np.pi/3,2),(1,4*np.pi/3,3),(4,0,4)]:
                if ch!=j:continue
                dx=x-1.01*np.cos(angle);dy=y-1.01*np.sin(angle);rad=.003
                rr=(dx*dx+dy*dy)/rad**2
                zz=zz+1.e-7*rr**(1+k/12)*np.maximum(0,1-rr)**6
        return np.stack([x,y,zz+np.zeros_like(x)],axis=-1)
    def mesh(self,ns,nu,theta):
        return np.concatenate([self.chart(j,np.arange(ns)/ns,2*np.pi*np.arange(nu)/nu,theta) for j in range(6)])
def main():
    a=argparse.ArgumentParser();a.add_argument('--radial',type=int,default=80);a.add_argument('--angles',type=int,default=240);o=a.parse_args()
    f=Outer();p=f.mesh(o.radial,o.angles,0).reshape(-1,3);q=f.mesh(o.radial,o.angles,np.pi/3).reshape(-1,3)
    print(json.dumps(dict(roots=f.bs,D_sample=2*np.max(np.linalg.norm(p,axis=-1)),held_sample=max(cKDTree(p).query(q)[0].max(),cKDTree(q).query(p)[0].max()),cap=f.pout,epsilon=f.eps)))
if __name__=='__main__':main()
