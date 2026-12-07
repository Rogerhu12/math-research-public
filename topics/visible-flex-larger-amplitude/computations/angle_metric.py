"""Smooth compact polar metric variations, retaining the same cut (r,p,K).
All parameters below specify the radial function rho=ds/dalpha, with positive curvature.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.integrate import quad
from scipy.optimize import brentq
from functools import lru_cache
class AngledMetric:
 def __init__(self,R,p,K,d=.45,pose=.20,polend=.40,tail=.85,ts=1.55,te=1.97,ds=.025,de=.001):
  self.R=R;self.p=p;self.edgeK=K;self.A=A=np.arccos(p);self.d=d;self.poleStart=pose;self.end=polend;self.tail=tail;self.ts=ts;self.te=te;self.rs=A-ds;self.re=A-de;self.redge=np.sin(A)/(R*K)
  def smooth(v):
   if v<=0:return 0.
   if v>=1:return 1.
   t=1/v-1/(1-v);return np.exp(-t) if t>38 else 1/(1+np.exp(t))
  if not (R>0 and -1<p<1 and K>0 and d>0 and tail>0 and 0<pose<polend<A and pose<=ts<te<A and pose<=self.rs<self.re<A):raise ValueError("all range switches must lie in the cap, outside its spherical pole neighborhood")
  self.P=lambda a:1-smooth((a-pose)/(polend-pose));self.rbase=lambda a:d+(tail-d)*smooth((a-ts)/(te-ts))+(self.redge-tail)*smooth((a-self.rs)/(self.re-self.rs))
  self.cuts=np.array(sorted(set([0.,pose,polend,ts,te,self.rs,self.re,A])));bi=quad(lambda a:self.rbase(a)*np.cos(a),0,A,points=self.cuts,epsabs=2e-13)[0];pi=quad(lambda a:self.P(a)*np.cos(a),0,polend,points=[pose],epsabs=1e-13)[0];c=(R-bi)/pi;self.rho=lambda a:self.rbase(a)+c*self.P(a);self.pole=self.rho(0.);self.pieces=[]
  if c<0 or min(d,tail,self.redge)<=0:raise ValueError('inadmissible polar metric')
  def ode(a,y):
   rho=self.rho(a);return [rho*np.cos(a),rho*np.sin(a),rho,rho/y[0]]
  state=self.sph(pose)
  for a,b in zip(self.cuts[1:],self.cuts[2:]):
   sol=solve_ivp(ode,(a,b),state,method='DOP853',rtol=1e-12,atol=1e-14,dense_output=True,max_step=(b-a)/12)
   if not sol.success:raise ArithmeticError(sol.message)
   self.pieces.append(sol.sol);state=sol.y[:,-1]
  self.logs=state[-1];self.depth=state[1];self.len=state[2];self.xc=np.tan(pose/2)*np.exp(-self.logs)
  cc=np.unique(np.r_[self.cuts,np.linspace(pose,polend,5),np.linspace(ts,te,4),np.linspace(self.rs,self.re,5)])
  self.breaks=[0.]+[float(np.exp(2*(self.state(a)[3]-self.logs))) for a in cc if 0<a<A]+[1.]
  self.point=lru_cache(50000)(self._point)
 def sph(self,a):return np.array([self.pole*np.sin(a),2*self.pole*np.sin(a/2)**2,self.pole*a,np.log(np.tan(a/2))])
 def state(self,a):
  if a<=self.poleStart:return self.sph(a)
  i=int(np.clip(np.searchsorted(self.cuts[2:],a),0,len(self.pieces)-1));return self.pieces[i](a)
 def _point(self,t):
  if t==0:return 2*self.pole*np.exp(self.logs),1.,-2*np.exp(2*self.logs),1/self.pole**2,1/self.pole,0.
  x=np.sqrt(t)
  if x<self.xc:a=2*np.arctan(x*np.exp(self.logs))
  elif x==1:a=self.A
  else:a=brentq(lambda a:self.state(a)[3]-self.logs-np.log(x),self.poleStart,self.A,xtol=5e-15,rtol=1e-14)
  r=self.state(a)[0];L=1/self.rho(a);N=np.sin(a)/r
  return r/x,np.cos(a),-2*np.sin(a/2)**2/t,L*N,(L+N)/2,0 if a<=self.poleStart else (L-N)/(2*t)
 def at(self,t):
  t=np.asarray(t);return np.array([self.point(float(v)) for v in t.ravel()]).T.reshape((6,)+t.shape)
