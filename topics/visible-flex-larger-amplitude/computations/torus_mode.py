"""High-accuracy complete S4 m2 Jacobi displacement on the selected meridian."""
import argparse,json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root
from pathlib import Path

class Mode2:
 def __init__(self,v):
  self.v=np.asarray(v).copy();c=self.v[:-1];self.Z=self.v[-1];k=np.arange(1,len(c)+1);self.br=[]
  for sign in (-1,1):
   def prof(w,sg=sign):
    t=np.pi/2+sg*np.asarray(w)
    T=np.expand_dims(t,-1)*k
    return 1+np.cos(T)@c,-sg*np.sin(T)@(k*c),-np.cos(T)@(k*k*c)
   rr,rw,_=prof(0.);p1=1.5*rw/rr
   w0=2e-5;y0=[-w0*w0/2-p1*w0**3/3,1+p1*w0]
   def eq(w,y,pf=prof):
    r,d,a=pf(w);si=np.sin(w);co=np.cos(w);return (-si*y[1],3*(a*si-d*co)*y[0]/(r*si*si))
   sol=solve_ivp(eq,(w0,np.pi/2),y0,method='DOP853',dense_output=True,rtol=3e-12,atol=3e-14)
   if not sol.success:raise RuntimeError(sol.message)
   self.br.append((prof,sol,p1,w0))
 def residual(self):return np.array([sol.y[0,-1] for _,sol,_,_ in self.br])
 def fields(self,s):
  s=np.asarray(s,dtype=float)%(2*np.pi);g=np.where(s>np.pi,2*np.pi-s,s);mirror=np.where(s>np.pi,-1.,1.);u=np.zeros(s.shape);W=np.zeros(s.shape)
  for i,mask in enumerate([g<=np.pi/2,g>np.pi/2]):
   w=np.abs(g[mask]-np.pi/2);prof,sol,p1,w0=self.br[i];a,p=sol.sol(np.maximum(w,w0));near=w<w0;a=np.where(near,-w*w/2-p1*w**3/3,a);p=np.where(near,1+p1*w,p)
   r,dr,_=prof(w);cross=np.divide(-dr*a,np.sin(w),out=np.zeros_like(w),where=w!=0)
   u[mask]=a*mirror[mask];W[mask]=-(r*p+3*cross)/(4*self.Z)
  return u,W
 def cartesian(self,s,q):
  s,q=np.broadcast_arrays(s,q);U,W=self.fields(s.ravel());U=U.reshape(s.shape);W=W.reshape(s.shape);c2=np.cos(2*q);s2=np.sin(2*q)
  return np.stack([U*(c2*np.cos(q)+.5*s2*np.sin(q)),U*(c2*np.sin(q)-.5*s2*np.cos(q)),W*c2],axis=-1)
def tighten(v,indices=(0,1)):
 v=np.array(v,copy=True);idx=list(indices)
 def func(x):
  w=v.copy();w[idx]=x;return Mode2(w).residual()
 out=root(func,v[idx],tol=1e-10)
 if np.max(abs(out.fun))>3e-10:raise RuntimeError(str(out))
 v[idx]=out.x;return v
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('--out');o=p.parse_args();v=np.load(o.input);b=Mode2(v)
 print('adaptive prior',b.residual());v=tighten(v);b=Mode2(v);print('adaptive tightened',b.residual(),'first two',v[:2])
 if o.out:np.save(o.out,v)
 s=np.arange(4096)*2*np.pi/4096;U,W=b.fields(s);print('max|U|,|W|, 2-gain',np.max(abs(U)),np.max(abs(W)),2*np.max(np.hypot(U,W)))
