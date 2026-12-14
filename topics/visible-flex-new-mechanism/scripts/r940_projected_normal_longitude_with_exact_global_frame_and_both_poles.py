"""A global physical sphere, with the generating constraints imposed analytically.

Normal-longitude basis, exact moment projection and two free anisotropic polar
tensors. Evaluations on a working grid and a separate refined grid. This is a
floating point experiment, with no continuum enclosures or global reach test.
"""
import sys,time,json,hashlib
import numpy as np
from math import pi
from scipy.linalg import solve
from r940_independent_hemispheres_with_a_mixed_waist_in_normal_longitude import Pair
start=time.monotonic()
def report(tag,**kw):print(tag,json.dumps(kw,default=float),flush=True)

def cosmodes(t,n):return np.cos(np.outer(t,np.arange(n)))
def diagweights(n):
 w=np.ones(n+1)*(2/n)
 w[[0,-1]]*=.5
 return w
def primitive(k,t):
 k=np.asarray(k)
 return (1-np.cos(k*t))/np.where(k==0,1,k)
def coeffs(m,r):
 # p is cos t plus m endpoint-preserving cosine differences.
 # The raw B is a polar blend plus r interior cosine differences.
 A=np.zeros((m+1,m+3));A[0,1]=1.
 H=np.zeros((r+2,r+2));H[0,:2]=.5;H[1,:2]=[.5,-.5]
 for j in range(1,m+1):A[j,j]=1.;A[j,j+2]=-1.
 for j in range(r):H[j+2,j]=1.;H[j+2,j+2]=-1.
 return A,H

class Grid:
 def __init__(self,m,r,J,n,M):
  self.m=m;self.r=r;self.J=J
  self.n=n;self.M=M
  self.t=t=(np.arange(n)+.5)*pi/n
  self.v=v=np.arange(M+1)*(pi/2/M)
  A,H=coeffs(m,r)
  k=np.arange(m+3);l=np.arange(r+2)
  self.p=cosmodes(t,m+3)@A.T
  self.pt=(-np.sin(np.outer(t,k))*k)@A.T
  self.P=(np.sin(np.outer(t,k))/np.maximum(1,k))@A.T
  self.terminal=(-np.cos(np.outer([0,pi],k))*k**2)@A.T
  self.B=cosmodes(t,r+2)@H.T
  self.Bt=(-np.sin(np.outer(t,l))*l)@H.T
  self.lam=np.sin(t[:,None])**3*cosmodes(t,6)
  # h_i(t) = integral of (d/dt)p times the raw radial shape of mode i.
  X=k[:,None];Y=l[None,:]
  h=np.array([A@(-X*.5*(primitive(X+Y,x)+primitive(X-Y,x)))@H.T for x in np.r_[t,pi]])
  self.h=h.transpose(1,0,2).reshape(m+1,-1)
  self.s=np.sin(2*v);self.c=np.cos(2*v)
  f=np.arange(2,2*J+1,2)[:,None]
  self.b=np.sin(f*v)/f;self.bv=np.cos(f*v);self.bvv=-f*np.sin(f*v)
  # Trigonometric integral matrices in real variables. Angular fields have
  # two mirrors. At the poles the radial sine basis is used for odd fields.
  self.wt=diagweights(M)
  even=np.arange(2,2*M,2)[:,None];odd=np.arange(1,2*M,2)[:,None]
  F=(np.sin(even*v)*self.wt).T
  self.iz=F@(np.cos(even*v)/even)
  self.fx=F@(.5*(np.cos((even+1)*v)/(even+1)+np.cos((even-1)*v)/(even-1)))
  self.fy=F@(.5*(np.sin((even+1)*v)/(even+1)-np.sin((even-1)*v)/(even-1)))
  self.dv=(np.cos(even*v)*self.wt).T@(-even*np.sin(even*v))
  self.ix=(np.sin(odd*v)*self.wt).T@(np.cos(odd*v)/odd)
  self.iy=(np.cos(odd*v)*self.wt).T@(np.sin(odd*v)/odd)
  modes=np.arange(1,n+1)[:,None]
  sr=np.sin(modes*t)*(2/n);sr[-1]*=.5
  self.ds=(np.cos(modes*t)*modes).T@sr
  self.zs=((1-np.cos(modes*np.r_[t,pi]))/modes).T@sr
 def seed(self,k,tn,ts,b,size):
  # Interpolate a linear regular mode from the two independent end problems.
  g=Pair(k,tn,ts,b,56,max(4,self.J),size)
  a=g.n.initial;u=g.s.initial
  def length(q):return np.r_[0,np.cumsum(np.repeat(q[-1][:,0]/2,2))]
  Ln=length(a);Ls=length(u);L=Ln[-1]+Ls[-1]
  t=np.r_[Ln,L-Ls[-2::-1]]*pi/L
  p=np.r_[a[1][:,0],-u[1][-2::-1,0]]
  c1=np.r_[a[4][:,0],u[4][-2::-1,0]]
  ends=np.array([-a[2][0,0],u[2][0,0]])*(L/pi)**2
  par=np.linalg.lstsq(np.vstack([self.p[:,1:],self.terminal[:,1:]]),
      np.r_[np.interp(self.t,t,p)-self.p[:,0],ends-self.terminal[:,0]],rcond=None)[0]
  amp=np.zeros((self.r,self.J))
  d0,d1=c1[0]*.5,c1[-1]*.5
  amp[:,0]=np.linalg.lstsq(self.B[:,2:],np.interp(self.t,t,c1)-self.B[:,:2]@np.array([2*d0,2*d1]),rcond=None)[0]
  return np.r_[L/pi,.5*(a[8][0,0]+u[8][0,0]),d0,d1,par,amp.ravel(),np.zeros(6)]
 def evaluate(self,X,target,detail=False):
  x=np.atleast_2d(X)
  n=self.n;M=self.M;m=self.m;r=self.r;v=self.v
  count=x.shape[0]
  ell=x[:,0,None,None]
  par=np.c_[np.ones(count),x[:,4:4+m]]
  amp=x[:,4+m:-6].reshape(count,r,self.J)
  d=x[:,2:4,None]
  den=1-2*d*self.c+d*d
  b0=np.arctan(d*self.s/(1-d*self.c).clip(.01))
  b1=(1-d*d)/den.clip(1.e-6)-1
  b2=-4*d*(1-d*d)*self.s/(den*den).clip(1.e-9)
  b=np.concatenate((b0,amp@self.b),axis=1)
  bv=np.concatenate((b1,amp@self.bv),axis=1)
  bvv=np.concatenate((b2,amp@self.bvv),axis=1)
  p=(par@self.p.T)[:,:,None]
  P=ell*(par@self.P.T)[:,:,None]
  pt=(par@self.pt.T)[:,:,None]
  both=(par@self.h).reshape(count,n+1,r+2)
  moment=both[:,-1:,:]
  B=self.B+.75*(1-p*p)*moment
  Bt=self.Bt-1.5*p*pt*moment
  H=both[:,:-1,:]+.75*(p-p**3/3-2/3)*moment
  # b_s, j and gamma use the projected coefficients, without a derivative fit.
  J=1+B@bv
  bs=(Bt@b)/ell
  j=p+H@bv;C=H@bvv;gamma=(p*B-H)@b
  W2=1-j*j
  Pc=np.maximum(P,.004);Jc=np.maximum(J,.03)
  w=np.sqrt(np.maximum(W2,.00025*Pc*Pc))
  cg=np.cos(gamma);sg=np.sin(gamma)
  F=P*(pt/ell)*J*J*sg+C*cg-w*w*sg-P*bs*(C*sg+w*w*cg)
  lam=(x[:,-6:]@self.lam.T)[:,:,None]
  ex=F@self.fx;ey=F@self.fy;ez=(F*j/w)@self.iz+lam
  er=ex*np.cos(v)+ey*np.sin(v)
  et=ey*np.cos(v)-ex*np.sin(v)
  ea=j*er-w*ez
  z1=ea*cg+et*sg
  z2=et*cg-ea*sg
  z3=w*er+j*ez
  aa=2*z1+ex*ex+ey*ey+ez*ez
  # True oriented frame and second derivative of the reconstructed immersion.
  om=np.arctan2(z3,1+z1)
  gn=np.hypot(1+z1,z3)
  ov=om@self.dv
  os=(self.ds@om)/ell-bs*ov/Jc
  e2=(C*sg+w*w*cg)/(Jc*w)
  e1=(-C*cg+w*w*sg)/(Jc*w)
  a=(np.cos(om)*e2-p*np.sin(om))/Pc
  mix=(e1-ov/Jc)/Pc
  mer=(-pt/ell*J*cg/w-bs*e1-os-z2*mix)/np.maximum(.2,gn)
  spec=.5*(np.abs(a+mer)+np.hypot(a-mer,2*mix))
  # Positions by integrating every parallel, with free vertical scalar mean.
  xx=P*((J*(j*sg*np.cos(v)+cg*np.sin(v)))@self.ix)
  yy=P*((J*(cg*np.cos(v)-j*sg*np.sin(v)))@self.iy)
  Uz=-w*cg+P*bs*w*sg
  Zmean=ell*(self.zs@(Uz@(self.wt*.5)[:,None]+lam))+x[:,1,None,None]
  zz=Zmean[:,:-1,:]-P*((J*w*sg)@self.iz)
  nx=np.cos(om)*w*np.cos(v)-np.sin(om)*(j*cg*np.cos(v)-sg*np.sin(v))
  ny=np.cos(om)*w*np.sin(v)-np.sin(om)*(j*cg*np.sin(v)+sg*np.cos(v))
  nz=np.cos(om)*j+np.sin(om)*w*cg
  rad=np.sqrt((xx-nx)**2+(yy-ny)**2+(zz-nz)**2)
  support=xx*nx+yy*ny+zz*nz
  # Axial marks at any one latitude and the two poles. The two lower bounds
  # use a common vertical translation for the whole two-disk construction.
  Xs=xx[:,:,0];Xl=yy[:,:,-1];delta=zz[:,:,0]-zz[:,:,-1]
  prod=Xs*Xl;L=(Xs-Xl)**2
  sep=x[:,1]-Zmean[:,-1,0]
  H2=(sep[:,None]/2)**2
  K=prod+delta**2/2
  proper=L+np.minimum(2*prod,delta**2)
  improper=np.maximum(L,2*H2*(L+2*K)/np.maximum(1.e-5,2*H2+K))
  score=np.sqrt(np.maximum(1.e-17,np.minimum(proper,improper)))
  idx=np.argmax(score,axis=1)
  gap=score.max(axis=1)
  polar=(par@self.terminal.T)*np.array([-1.,1.])/ell[:,0]**2
  dd=np.maximum(.02,1-np.abs(x[:,2:4]))
  polar_peak=np.sqrt(np.maximum(0,polar)*(1+np.abs(x[:,2:4]))/dd)
  err=[]
  def add(value,weight):
   err.append(weight*value.reshape(count,-1))
  def hinge(value,weight):add(np.maximum(0,value),weight)
  fac=1/np.sqrt(n*(M+1))
  add(aa,5*fac);add(z2,8*fac)
  add(gap-target,2.5)
  hinge(spec-.993,5*fac);hinge(rad-3.985,7*fac)
  hinge(.06-support,1*fac)
  hinge(polar_peak-.993,1.5)
  hinge(.015-polar,3)
  hinge(np.abs(x[:,2:4])-.87,1)
  hinge(.08-J,3*fac);hinge(.002-W2/Pc**2,4*fac)
  hinge(.5-gn,3*fac)
  hinge(.02-P,1/np.sqrt(n))
  hinge(.5-ell,1.)
  hinge(np.abs(x[:,1])-4.98,1.)
  hinge(np.abs(Zmean[:,-1,0])-4.98,1.)
  # Damping of unintegrated oscillation is deliberately weak.
  add(F/w,.003*fac)
  add(amp*np.arange(1,self.J+1)[None,None,:]**2,2.e-6)
  add(par[:,1:]*np.arange(1,m+1)[None,:]**2,1.e-6)
  vec=np.hstack(err)
  if not detail:return vec
  i=idx[0]
  obs=dict(gap=gap[0],mark=self.t[i],r=[Xs[0,i],Xl[0,i]],height=delta[0,i],
           poles=[x[0,1],Zmean[0,-1,0]],ell=ell[0,0,0],
           slope=p[0,i,0],peak=max(spec[0].max(),polar_peak[0].max()),
           center=rad[0].max(),support=support[0].min(),
           chart=[J[0].min(),(W2/Pc**2)[0].min(),polar[0].min(),gn[0].min()],
           ppm=5.e5*(np.abs(aa[0])+np.hypot(aa[0],2*z2[0])).max(),
           amplitude=gap[0]/(2*np.sqrt(xx[0]**2+yy[0]**2+zz[0]**2).max()))
  return vec,obs

def solve_path(g,check,x,steps):
 mu=.01
 for target in [.085,.25,.5,.75,1.,1.3,1.6,1.9,2.2,2.5,2.8,3.01]:
  accepted=0
  for i in range(steps):
   h=2.e-7
   batch=np.vstack((x,x+np.eye(len(x))*h))
   val=g.evaluate(batch,target)
   r=val[0];A=(val[1:]-r)/h
   lhs=A@A.T;rhs=-A@r
   loss=r@r;ok=False
   for k in range(13):
    dx=solve(lhs+mu*np.eye(len(x)),rhs,assume_a='pos')
    if np.linalg.norm(dx)>1.2:
     mu*=4;continue
    v=g.evaluate(x+dx,target)[0]
    if v@v<loss:
     q=(loss-v@v)/max(1.e-22,2*dx@rhs-dx@lhs@dx)
     x+=dx;mu=max(1.e-10,mu*(.34 if q>.7 else .91 if q>.2 else 1.6))
     ok=True;accepted+=1;break
    mu*=4
   if not ok or mu>1.e10:break
   if time.monotonic()-start>960:break
  r,obs=g.evaluate(x,target,True)
  _,fine=check.evaluate(x,target,True)
  report('CHECK',target=target,accepted=accepted,elapsed=time.monotonic()-start,loss=r[0]@r[0],obs=obs,fine=fine,
         sha256=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())
  if time.monotonic()-start>960:break

if __name__=='__main__':
 tn,ts,b,size,M,R,J,steps=map(float,sys.argv[1:])
 m,r,j=int(M),int(R),int(J)
 g=Grid(m,r,j,2*max(m,r)+3,2*j+5)
 fine=Grid(m,r,j,6*max(m,r)+7,6*j+11)
 x=g.seed(1,tn,ts,b,size)
 report('INITIAL',pars=len(x),data=g.evaluate(x,.08,True)[1])
 solve_path(g,fine,x,int(steps))
