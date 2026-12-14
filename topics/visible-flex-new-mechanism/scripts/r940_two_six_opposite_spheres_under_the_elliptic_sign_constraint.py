"""Two simultaneous regular modes on a free rotational midpoint.
Diagnostic only. Units before diameter normalization.
"""
import hashlib, json, sys, time
from math import pi
import numpy as np
from scipy.optimize import least_squares, root
start=time.monotonic()
def log(tag,**kw):
 print(sys.argv[1],tag,json.dumps(kw,separators=(',',':')),flush=True)
P=np.array([.0872805356,.4544995757,-.3123267,.029824113,.072338215,-.062663286,-.006385951,-.004426797,-.011337792])
def pos(x):return np.where(x.real>0,x,0.)
class Problem:
 def __init__(self,n,m,j,t):
  a=[.0001]
  while a[-1]<pi/2:
   a.append(min(pi/2,a[-1]+min(.06*a[-1],pi/(2*n))))
  x=np.array(a)
  self.h=np.diff(x)[:,None]
  self.x=x
  y=np.r_[x,(x[:-1]+x[1:])/2]
  self.y=y[:,None]
  f=2*np.arange(1,m+1)
  self.C=f*np.cos(f*self.y)
  self.S=np.sin(f*self.y)
  self.t=np.argmin(abs(x-t))
  self.q=np.linspace(0.,pi/2,j+1)[None,:,None]
  self.dim=m+3
  self.mask=np.r_[True,x[1:]>=.025]
  self.scale=np.r_[.07/(np.arange(m)+1)**1.15,.1,.004,.1]
  self.calls=0
 def fields(self,p):
  a=self.y+self.S@p
  s,c=np.sin(a),np.cos(a)
  k=1+self.C@p
  h,n=self.h,len(self.h)
  t=self.x[0]
  k0=k[:1]
  def integrate(y,v):
   dy=h*(y[:n]+4*y[n+1:]+y[1:n+1])/6
   return np.vstack([v,v+np.cumsum(dy,axis=0)])
  r=integrate(c,t-k0*k0*t**3/6)
  z=integrate(s,k0*t**2/2)
  z=z[-1]-z
  mid=r[:-1]+h*(5*c[:n]+8*c[n+1:]-c[1:n+1])/24
  b=k/(s*s*np.vstack([r,mid]))
  # Propagate the linear two by two systems with explicit RK4 transfers.
  def modes(m):
   j=m*m-1
   sa=h*s[:n]
   sb=h*s[n+1:]
   sc=h*s[1:n+1]
   ka=j*h*b[:n]
   kb=j*h*b[n+1:]
   kc=j*h*b[1:n+1]
   ab=sb*ka*.5
   ba=kb*sa*.5
   bb=kb*sb*.25
   a11=1+(2*ab+2*bb+sc*kb*(1+ab*.5))/6
   a12=(sa+4*sb+sb*ba+sc*(1+2*bb))/6
   a21=(ka+4*kb+kb*ab+kc*(1+2*bb))/6
   a22=1+(2*ba+2*bb+kc*sb*(1+ba*.5))/6
   u=np.empty_like(r)
   f=np.empty_like(r)
   u[0]=m/(m+1)*k0*t**(m+1)
   f[0]=m*t**(m-1)
   for i in range(n):
    u[i+1]=a11[i]*u[i]+a12[i]*f[i]
    f[i+1]=a21[i]*u[i]+a22[i]*f[i]
   return u,f
  u,f=modes(2)
  v,g=modes(6)
  return r,z,k[:n+1],s[:n+1],c[:n+1],u,f,v,g
 def resonance(self,p):
  *_,u,f,v,g=self.fields(p[:,None])
  return np.array([u[-1,0],v[-1,0]])
 def restore(self,p):
  q=p.copy()
  def fun(a):
   q[:2]=a
   return self.resonance(q[:-3])
  sol=root(fun,p[:2],tol=1.e-11)
  return q,np.linalg.norm(fun(sol.x))
 def eval(self,x,wr=1.,sg=1.,probe=False):
  p=x[:-3]
  e,l,R=x[-3:]
  r,z,k,s,c,u,f,v,g=self.fields(p)
  a=s/r
  e2,e6=u[-1],v[-1]
  w=(r*f+3*u*c/s)/4
  h=(r*g+35*v*c/s)/36
  U=e*u+l*v
  W=e*w+l*h
  G=np.sqrt(U*U+W*W+1.e-30)
  i=self.t
  gate=pos(.3006-G[i]/R)
  radial=pos(np.sign(U[i].real)*U[i]-r[i]+.002)
  vertical=pos(np.sign(W[i].real)*W[i]-z[i]+.002)
  def col(y):return y[self.mask,None,:]
  b2=(1.5*u*s+2*w*c)/r
  b6=(35*v*s/6+6*h*c)/r
  q=self.q
  co,si=np.cos(2*q),np.sin(2*q)
  C,S=np.cos(6*q),np.sin(6*q)
  b=col(e*b2)*si+col(l*b6)*S
  d=col(e*s*f/2)*si+col(l*s*g/6)*S
  F=col(e*f)*co+col(l*g)*C
  A=col(3*e*u/(r*r*s))*co+col(35*l*v/(r*r*s))*C
  M=col(6*e*(u*c/s-w)/(r*r))*si+col(210*l*(v*c/s-h)/(r*r))*S
  N=-col(k/a)*A
  X=col(r)+col(e*u)*co+col(l*v)*C
  Y=-col(e*u/2)*si-col(l*v/6)*S
  Z=col(z)+col(e*w)*co+col(l*h)*C
  length=np.sqrt(X*X+Y*Y+Z*Z)
  L=1+d*d
  T1=L+F*F
  T2=L+b*b
  zeta=np.sqrt((T2+F*F)/L)
  det=L*(T2+F*F)
  tr=(zeta*(col(k)*T2+col(a)*T1)+(N*T2+A*T1-2*M*b*F)/zeta)/det
  kg=(zeta*zeta*col(k*a)+(N*A-M*M)/(zeta*zeta))/det
  rate=(np.sqrt(tr*tr+1.e-16)+np.sqrt(tr*tr-4*kg+1.e-15))/2
  # A smooth pressure in and just next to the saddle belt.
  kg0=col(k*a)
  sep=pos(.18-kg0)/(.18+pos(-kg0))
  chi=sep*A*A/(col(a)**2*(zeta**4+M*M/(pos(-kg0)+.05)))
  if probe:
   def peak(y):
    t,j,_=np.unravel_index(y.argmax(),y.shape)
    return [float(y[t,j,0]),float(self.x[self.mask][t]),float(self.q[0,j,0])]
   rev=np.where(kg0<0,kg,0.)
   return dict(r=peak(length),focus=peak(rate),ratio=float(G[i,0]/length.max()),
    top=float(np.max(G/length.max())),sign=peak(rev),chi=peak(chi),
    mark=[float(y[i,0]) for y in [r,z,U,W]],res=[float(e2[0]),float(e6[0])])
  nm=np.sqrt(length.shape[0]*length.shape[1])
  def row(a):return a.reshape(-1,x.shape[-1])
  j=(2*np.arange(1,len(p)+1))[:,None]
  return np.vstack([
   wr*e2,wr*.05*e6,4*gate,radial,vertical,2*pos(.95-R),2*pos(R-1.6),
   .003*pos(1.0-k[0]),.02*pos(.4-k[0]),pos(.08-s[10:]/r[10:])*.2,
   j**3*p*1.e-6,
   row(7*pos(length-R))/nm,row(pos(R*rate-4.94))/nm,
   row(sg*pos(chi-.965))/nm])
 def fit(self,p,steps,wr,sg):
  last=None
  def calc(x):
   nonlocal last
   if last is not None and np.array_equal(x,last[0]):return last
   self.calls+=1
   h=1.e-24
   y=self.eval(x[:,None]+1j*h*np.eye(len(x)),wr,sg)
   last=(x.copy(),np.ascontiguousarray(y[:,0].real),np.ascontiguousarray(y.imag/h))
   return last
  sol=least_squares(lambda x:calc(x)[1],p,jac=lambda x:calc(x)[2],
    x_scale=self.scale,max_nfev=steps,ftol=1.e-11,xtol=1.e-11,gtol=1.e-11)
  return sol.x,sol.cost
def run(j,t,b):
 p=np.r_[P,np.zeros(12-len(P)),.191,b,1.09]
 for step,(n,m,l,it,wr,sg) in enumerate([(96,12,12,120,.55,.4),(132,12,16,140,1.,.7),(180,18,20,180,3.,1.),(240,18,24,180,16.,1.)]):
  a=Problem(n,m,l,t)
  p=np.r_[p[:-3],np.zeros(m+3-len(p)),p[-3:]]
  q,err=a.restore(p)
  if err<1.e-7:p=q
  if not step:
   x=p[:,None]
   d=np.cos(np.arange(len(p)))[:,None]*a.scale[:,None]
   v=a.eval(x+1.e-23j*d,wr,sg).imag/1.e-23
   z=(a.eval(x+1.e-7*d,wr,sg)-a.eval(x-1.e-7*d,wr,sg))/2.e-7
   log('DERIV',rel=np.linalg.norm(z-v)/np.linalg.norm(v))
  p,cost=a.fit(p,it,wr,sg)
  test=Problem(720,m,80,t)
  q,err=test.restore(p)
  log('STEP',step=step,src=p.tolist(),nfev=a.calls,cost=cost,restored=err,
      result=test.eval(q[:,None],probe=True),
      digest=hashlib.sha256(p.astype('<f8').tobytes()).hexdigest(),
      seconds=time.monotonic()-start)
if __name__=='__main__':run(int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]))
