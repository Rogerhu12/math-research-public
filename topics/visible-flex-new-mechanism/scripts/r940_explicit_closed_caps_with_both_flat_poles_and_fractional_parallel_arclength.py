"""Cartesian C2 caps and a closed positive waist, in one upper quadrant.

This is the explicit *cylindrical* starting surface, before the local
hyperbolic replacement. No equality of the two cap metrics is assumed.
The default L is the decimal 1.5343981. To apply the exact local band
theorem use the exact reference length and its arclength parameter.

evaluate(t,v,phi) returns shape (6,3)+broadcast(v,phi).shape, with
rows position, v, phi, vv, vphi, phiphi. Here t is scalar in [0,1],
v in [0,1] from waist to pole and phi in [0,pi/2] from x to y axis.
The cap for v>=.9 is the ordinary plane polar chart. Its angle column
vanishes at v=1 by design. There use the smooth Cartesian chart
((1-v) cos(phi), (1-v) sin(phi)), in which the embedding is affine.
"""
import numpy as np

HALF=np.pi/2.
QUAD,WEIGHT=np.polynomial.legendre.leggauss(12)
QUAD=(1.+QUAD)/2.
WEIGHT=WEIGHT/2.

class ClosedCap:
 def __init__(self,t,L=1.5343981):
  assert 0.<=t<=1. and 1.53439<L<1.53441
  self.L=L
  self.start=1./.320
  self.stop=.190
  self.cut=(HALF-self.stop*L)/(self.start-self.stop)
  self.width=.020
  self.reverse=t>.5
  self.amount=np.cos(np.pi*t)**2 if t!=.5 else 0.
  self.split=(0.,self.cut-self.width,self.cut+self.width,L)
  self.parts=[self.integrate(i,np.array(self.split[i+1])) for i in range(3)]
  self.waist_x=sum(x[0] for x in self.parts)
  self.waist_y=sum(x[1] for x in self.parts)
  self.height=.001
  self.radius=.303
  self.tau=.01
  self.arc=HALF*self.radius/(1.-self.tau)
  self.top=.60
  self.flat=.90
  self.advance=.01
  self.final=.066
  self.total=self.height+self.arc
  self.foot=self.first_arc(np.array(self.tau))
  self.stop_angle=HALF*self.tau/(2*(1.-self.tau))
  self.span=sum(self.foot)+self.radius*(np.cos(self.stop_angle)-np.sin(self.stop_angle))
  assert self.span+self.advance*(1.-self.top)<.312

 def early(self,s):
  # Rate decreases linearly on [cut-width,cut+width].
  w=self.width
  z=np.clip(s-self.cut+w,0.,2.*w)
  H=np.minimum(s,self.cut-w)+z-z*z/(4.*w)
  turn=self.stop*s+(self.start-self.stop)*H
  k=self.start-(self.start-self.stop)*z/(2.*w)
  a=self.amount
  return a*turn+(1.-a)*(HALF/self.L)*s,a*k+(1.-a)*(HALF/self.L)

 def angle(self,s):
  s=np.asarray(s,dtype=float)
  if not self.reverse:return self.early(s)
  a,k=self.early(self.L-s)
  return HALF-a,k

 def integrate(self,i,s):
  a=self.split[i]
  w=s-a
  if i==1:
   t=self.early(a+w[...,None]*QUAD)[0]
   return w*np.sum(WEIGHT*np.sin(t),axis=-1),w*np.sum(WEIGHT*np.cos(t),axis=-1)
  t,k=self.early(np.asarray(a))
  return (w*np.sin(t+k*w*.5)*np.sinc(k*w/(2*np.pi)),
          w*np.cos(t+k*w*.5)*np.sinc(k*w/(2*np.pi)))

 def waist(self,s):
  """Return x,y,theta,k on the waist at arclength s.
  The unit tangent and inward normal are (-sin,cos), (-cos,-sin).
  """
  s=np.asarray(s,dtype=float)
  r=self.L-s if self.reverse else s
  x=np.zeros_like(r);y=np.zeros_like(r)
  for i in range(3):
   u,v=self.integrate(i,np.clip(r,self.split[i],self.split[i+1]))
   x+=u;y+=v
  x=self.waist_x-x
  if self.reverse:x,y=y,x
  th,k=self.angle(s)
  return x,y,th,k

 def first_arc(self,t):
  # Integrals of sin(eta), cos(eta) over the first end transition.
  a=HALF*(t[...,None]*QUAD)**2/(2.*self.tau*(1.-self.tau))
  return (self.arc*t*np.sum(WEIGHT*np.sin(a),axis=-1),
          self.arc*t*np.sum(WEIGHT*np.cos(a),axis=-1))

 def profile(self,v):
  # Arc speed starts even at zero and is constant at the flat end.
  y=np.minimum(v,self.top)
  q=np.pi*y/self.top
  f=(self.total/self.top-self.advance)
  u=self.advance*v+f*(y+self.top*np.sin(q)/np.pi)
  du=self.advance+f*(1.+np.cos(q))
  ddu=-f*np.pi/self.top*np.sin(q)
  t=np.clip((u-self.height)/self.arc,0.,1.)
  h=self.tau
  p=HALF/(1.-h)
  t0=np.minimum(t,1.-t)
  w=np.minimum(t0,h)
  eta0=p*(w*w/(2*h)+np.maximum(0.,t0-h))
  eta=np.where(t<=.5,eta0,HALF-eta0)
  k=w/(h*self.radius)
  f0,f1=self.first_arc(w)
  b0=f0+self.radius*(np.cos(self.stop_angle)-np.cos(eta0))*(t0>=h)
  z0=f1+self.radius*(np.sin(eta0)-np.sin(self.stop_angle))*(t0>=h)
  beta=np.where(t<=.5,b0,self.span-z0)+np.maximum(u-self.total,0.)
  z=np.minimum(u,self.height)+np.where(t<=.5,z0,self.span-b0)
  sn=np.sin(eta);cs=np.where(t==1.,0.,np.cos(eta))
  return beta,z,du*sn,du*cs,ddu*sn+du**2*k*cs,ddu*cs-du**2*k*sn

 def parallel(self,beta,ell):
  B=self.L-HALF*beta
  goal=B*ell
  # The inverse is piecewise quadratic on the transition and affine
  # on the other pieces. Safeguard Newton by the monotone bracket.
  s=ell*self.L
  lo=np.zeros_like(s);hi=lo+self.L
  for _ in range(12):
   th,k=self.angle(s)
   r=s-beta*th-goal
   if np.max(np.abs(r),initial=0.)<1.e-14:break
   lo=np.where(r<0,s,lo);hi=np.where(r>0,s,hi)
   a=s-r/(1.-beta*k)
   s=np.where((a<lo)|(a>hi),(lo+hi)/2.,a)
  th,k=self.angle(s)
  bad=np.abs(s-beta*th-goal)>1.e-13
  if bad.any():
   x=lo[bad];y=hi[bad]
   for i in range(48):
    m=(x+y)/2.
    positive=m-beta[bad]*self.angle(m)[0]>goal[bad]
    x=np.where(positive,x,m);y=np.where(positive,m,y)
   s=np.array(s);s[bad]=(x+y)/2.
  x,y,th,k=self.waist(s)
  assert np.max(np.abs(s-beta*th-goal),initial=0.)<2.e-13
  sn=np.sin(th);cs=np.cos(th)
  T=np.stack((-sn,cs));N=np.stack((-cs,-sn))
  P=np.stack((x,y))+beta*N
  r=th-HALF*ell
  K=k/(1.-beta*k)
  d=B/HALF
  return (P,N+r*T,d*T,K*r*r*N,-T+d*r*K*N,d*d*K*N)

 def evaluate(self,v,phi):
  v,phi=np.broadcast_arrays(np.asarray(v,dtype=float),np.asarray(phi,dtype=float))
  assert np.all((v>=-1.e-14)&(v<=1.+1.e-14)&(phi>=-1.e-14)&(phi<=HALF+1.e-14))
  beta,z,db,dz,ddb,ddz=self.profile(v)
  P,Q,S,A,B,C=self.parallel(beta,phi/HALF)
  g=self.flat-self.top
  x=np.clip((v-self.top)/g,0.,1.)
  w=x**3*(10.-15.*x+6.*x*x)
  dw=30.*x*x*(1.-x)**2/g
  ddw=60.*x*(1.-x)*(1.-2.*x)/g**2
  U=np.stack((np.cos(phi),np.sin(phi)))
  V=np.stack((-np.sin(phi),np.cos(phi)))
  b=self.final*(1.-v)/(1.-self.top)
  a=-self.final/(1.-self.top)
  out=np.zeros((6,3)+v.shape)
  out[0,:2]=(1.-w)*P+w*b*U
  out[1,:2]=(1.-w)*db*Q+dw*(b*U-P)+w*a*U
  out[2,:2]=(1.-w)*S+w*b*V
  out[3,:2]=(1.-w)*(ddb*Q+db*db*A)+2.*dw*(a*U-db*Q)+ddw*(b*U-P)
  out[4,:2]=(1.-w)*db*B+dw*(b*V-S)+w*a*V
  out[5,:2]=(1.-w)*C-w*b*U
  out[0,2]=z;out[1,2]=dz;out[3,2]=ddz
  return out

def evaluate(t,v,phi,L=1.5343981):
 return ClosedCap(t,L).evaluate(v,phi)

def diagnostics():
 import json
 for t in [0.,.14,.32,.5,.75,1.]:
  shape=ClosedCap(t)
  data=[]
  scalar=shape.evaluate(0.,0.)
  assert scalar.shape==(6,3)
  for a in range(0,1024,32):
   v=(a+np.arange(32)[:,None])/1024.
   p=np.linspace(0.,HALF,241)[None,:]
   X,U,V,A,B,C=shape.evaluate(v,p)
   n=np.moveaxis(np.cross(U,V,axisa=0,axisb=0),-1,0)
   length=np.sqrt(np.sum(n*n,axis=0))
   def dot(x,y):return np.sum(x*y,axis=0)
   n/=length
   g,h,j=dot(U,U),dot(U,V),dot(V,V)
   m,w,s=dot(n,A),dot(n,B),dot(n,C)
   d=g*j-h*h
   trace=(g*s+j*m-2*h*w)/d
   curv=np.abs(trace)/2.+np.sqrt(np.maximum(0.,trace**2/4.-(m*s-w*w)/d))
   data.append([np.min(length),np.max(curv),np.max(np.sqrt(dot(X,X))),np.min(abs(dot(n,X)))])
  v=np.array([.00007,.002,.15,.32,.57,.602,.68,.77,.86,.935])
  p=np.array([.12,.845,1.35,.36,.874,1.11,.73,.789,.017,.261])
  e=1.e-6
  G=shape.evaluate(v,p)
  a=(shape.evaluate(v+e,p)-shape.evaluate(v-e,p))/(2.*e)
  b=(shape.evaluate(v,p+e)-shape.evaluate(v,p-e))/(2.*e)
  err=max(np.max(abs(a[:3]-G[[1,3,4]])),np.max(abs(b[:3]-G[[2,4,5]])))
  Z=np.array(data)
  print('SHAPE',json.dumps(dict(clock=t,waist=list(shape.waist(np.array([0.,shape.L]))[i][i] for i in range(2)),
    top=shape.height+shape.span,min_area=Z[:,0].min(),curvature=Z[:,1].max(),radius=Z[:,2].max(),
    support=Z[:,3].min(),differential=err)),flush=True)
  assert Z[:,0].min()>0. and Z[:,1].max()<3.32 and err<.0001
if __name__=='__main__':diagnostics()