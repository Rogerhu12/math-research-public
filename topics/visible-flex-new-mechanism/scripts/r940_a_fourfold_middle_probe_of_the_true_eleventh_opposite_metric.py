"""Fit the exact opposite metric of reference eleven to a fourfold middle sphere.
Arguments: command index, radial spans, horizontal half-order, focal weight.
The endpoint perturbation b is set to zero in this symmetry test.
"""
import sys, json, hashlib,time
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solveh_banded
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from math import pi
start=time.monotonic()
def log(tag,**kw):
 print(sys.argv[1],tag,json.dumps(kw,separators=(',',':')),flush=True)


def dot(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def cross(a,b):return np.array([a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]])
def curvature(v):
 X,T,Q,TT,TQ,QQ=v
 E,F,G=dot(T,T),dot(T,Q),dot(Q,Q)
 N=cross(T,Q)
 D=dot(N,N)
 N=N/np.sqrt(D)
 a=-dot(TT,N);b=-dot(TQ,N);c=-dot(QQ,N)
 h=(a*G+c*E-2*b*F)/D
 K=(a*c-b*b)/D
 d=np.sqrt(h*h-4*K+1.e-12)
 return (h+d)/2,(h-d)/2


def geometry():
 p=np.array([119545566,490295726,-375171822,-60945177,-66190138,12811262,37033701,-25656526,2712898,-837687,7023323,15258895,-1051320,2197108,-1313145,577146,5193393,-1960491,541795,-1457898,74021,1283683,-533323,716037])*1.e-9
 freq=2.*np.arange(1,len(p)+1)
 def shoot(x,dense=False):
  p[0]=x
  def rhs(t,y):
   r,h,u,f=y
   a=t+p@np.sin(freq*t)
   k=1+(p*freq)@np.cos(freq*t)
   s,c=np.sin(a),np.cos(a)
   return [c,s,s*f,3*k*u/(r*s*s)]
  k=1+freq@p
  t=1.e-7
  y=[t-k*k*t**3/6,k*t*t/2,2*k*t**3/3,2*t]
  sol=solve_ivp(rhs,(t,pi/2),y,method="DOP853",atol=1.e-24,rtol=4.e-13,max_step=.004,dense_output=dense)
  assert sol.success
  return sol if dense else sol.y[2,-1]
 x=brentq(shoot,.11954556,.11954558,xtol=1.e-15)
 sol=shoot(x,True)
 H=sol.y[1,-1]
 assert .119545566272<x<.119545566278
 log("PROFILE",p1=x,r=sol.y[0,-1],H=H,u=sol.y[2,-1],f=sol.y[3,-1],gain=sol.sol(.942)[2])
 def at(t,q):
  r,h,u,f=sol.sol(t)
  a=t+np.sin(t[:,None]*freq)@p
  k=1+np.cos(t[:,None]*freq)@(freq*p)
  s,c=np.sin(a),np.cos(a)
  w=(r*f+3*c*u/s)/4
  b=(1.5*u*s+2*w*c)/r
  d=s*f/2
  C,S=np.cos(2*q)[None,:],np.sin(2*q)[None,:]
  b,d,f=b[:,None],d[:,None],f[:,None]
  gram=(f*f*C*C+d*d*S*S,-f*b*C*S,(d*d+b*b)*S*S)
  shape=np.zeros((6,3,len(t),len(q)))
  E=np.array([np.cos(q),np.sin(q)])
  F=np.array([-np.sin(q),np.cos(q)])
  for j,(v,B) in enumerate(((r,E),(c,E),(r,F),(-k*s,E),(c,F),(-r,E))):
   shape[j,:2]=B[:,None,:]*v[:,None]
  shape[0,2]=(H-h)[:,None]
  shape[1,2]=-s[:,None]
  shape[3,2]=-(k*c)[:,None]
  return shape,np.array(gram),r[:,None]
 return at
def splines(n,m,d):
 # Independent controls. Equatorial order two imposed on the vertical field.
 p=4
 grid=np.linspace(0,1,n+1)
 grid=(grid+.08*np.sin(pi*grid))*pi/2
 knots=np.r_[[0.]*p,grid,[pi/2]*p]
 N=n+p
 coef=[]
 mode=[]
 def put(j,h,k,vert,c=None):
  mode.append((h,k,int(vert)))
  v=np.zeros(N);v[j]=1.
  if c is not None:v[j+1]=c
  coef.append(v)
 for k in range(0,d+1,2):put(0,0,k,True,1.)
 for k in range(d+1):put(2,k%2,k,True)
 ratio=(grid[-2]-grid[-3])/(grid[-1]-grid[-2])
 for j in range(3,N-1):
  for i in range(m+1):
   for k in range(d+1):
    put(j,i,k,False,1. if j==N-2 else None)
    if (i+k)%2==0 and j<N-2:
     put(j,i,k,True,1./(2+ratio) if j==N-3 else None)
 return grid,BSpline(knots,np.array(coef).T,p),np.array(mode)


class Cell:
 def __init__(self,model,t):
  self.t,self.q=t,model.q
  self.base,self.extra,self.r=model.at(t,self.q)
  sx=model.bs(t)
  self.cols=np.flatnonzero(np.max(np.abs(sx),axis=0)>0.)
  ix=self.cols
  hf,k,vert=model.mode[ix].T
  self.M=np.zeros((6,3,len(t),len(self.q),len(ix)))
  for u in range(3):
   mask=vert==(u==2)
   jx=np.flatnonzero(mask); h=2*hf[jx]+int(u!=2)
   z=self.q[:,None]*h
   sig=(-1.)**(hf[jx]+k[jx]) if u==1 else 1.
   ah=np.sin(z) if u==1 else np.cos(z)
   bh=(np.cos(z) if u==1 else -np.sin(z))*h
   for a,(l,w) in enumerate(((0,ah),(1,ah),(0,bh),(2,ah),(1,bh),(0,-ah*h*h))):
    self.M[a,u][...,jx]=(model.bs(t,l)[:,ix[jx]][:,None,:]*(sig*w)[None,:,:])

 def compute(self,x):
  return self.base+self.M@x[self.cols]
 def target(self,e):
  E,F,G=e**2*self.extra
  E=1+E;G=1+G
  self.metric=(E,F/E,G-F*F/E)
 def eval(self,x,full,weight,pressure,probe=False):
  v=self.compute(x)
  X,T,Q=v[:3]
  U=Q/self.r
  E,L,H=self.metric
  D=(U-L*T)/np.sqrt(H)
  P=T/np.sqrt(E)
  A=dot(P,P)-1
  B=np.sqrt(2)*dot(P,D)
  C=dot(D,D)-1
  S=np.sqrt(1+pressure*(A*A+B*B+C*C))
  if probe:
   k,l=curvature(v)
   norm=.5*(np.abs(A+C)+np.sqrt((A-C)**2+2*B**2))
   pos=np.unravel_index(norm.argmax(),norm.shape)
   N=cross(T,Q)
   return np.array([norm[pos],self.t[pos[0]],self.q[pos[1]],max(k.max(),-l.min()),np.sqrt(dot(X,X).max()),np.min(dot(X,N)/np.sqrt(dot(N,N))),np.min(np.sqrt(dot(N,N))/self.r)])
  values=[A*S,B*S,C*S];jac=[]
  if full:
   E,L,H=E[...,None],L[...,None],H[...,None]
   P,D=P[...,None],D[...,None]
   dP=self.M[1]/np.sqrt(E)
   dD=(self.M[2]/self.r[...,None]-L*self.M[1])/np.sqrt(H)
   dA=2*dot(P,dP)
   dB=np.sqrt(2)*(dot(dP,D)+dot(P,dD))
   dC=2*dot(D,dD)
   S=S[...,None];A=A[...,None];B=B[...,None];C=C[...,None]
   ds=pressure*(A*dA+B*dB+C*dC)/S
   jac.extend([S*dA+A*ds,S*dB+B*ds,S*dC+C*ds])
  if weight:
   k,l=curvature(v)
   for sign,rate in [(1.,k),(-1.,l)]:
    active=sign*rate>4.64
    if not active.any():continue
    values.append(weight*(sign*rate[active]-4.64)/5)
    if full:
     W=v[:,:,active][...,None]+1.e-25j*self.M[:,:,active]
     dr=curvature(W)[int(sign<0)].imag/1.e-25
     jac.append(weight*sign*dr/5)
  y=np.concatenate([a.ravel() for a in values])
  if full:return y,np.vstack([a.reshape(-1,len(self.cols)) for a in jac])
  return y

class Model:
 def __init__(self,n,m,check):
  self.at=curve
  self.q=np.linspace(0,pi/4,(3*m+5 if check else 2*m+2))
  grid,self.bs,self.mode=splines(n,m,0)
  self.dim=len(self.mode)
  self.cells=[]
  self.width=1
  points=(np.arange(11)+.5)/11 if check else np.array([.08,.31,.57,.84,1.])
  for j in range(n):
   t=grid[j]+points*(grid[j+1]-grid[j])
   if j==n-1 and check:t=np.r_[t,grid[j+1]]
   if not check:t[-1]=grid[j+1]
   cell=Cell(self,t)
   i=cell.cols
   if not check:
    a,b=np.tril_indices(len(i))
    cell.tril=(a,b)
    cell.band=(i[a]-i[b],i[b])
   self.width=max(self.width,1+i[-1]-i[0])
   self.cells.append(cell)
  self.reg=(1+self.mode[:,0]**2)*np.sqrt(n*len(points)*len(self.q))
 def target(self,e):
  for c in self.cells:c.target(e)
 def eval(self,x,full,mu,wt,press):
  reg=(mu*self.reg)**2
  cost=x@(reg*x)
  if full:
   g=reg*x
   A=np.zeros((self.width,self.dim));A[0]=reg
  for c in self.cells:
   a=c.eval(x,full,wt,press)
   if full:
    a,J=a
    A[c.band]+=(J.T@J)[c.tril]
    g[c.cols]+=J.T@a
   cost+=a@a
  return (cost,A,g) if full else cost
 def fit(self,x,mu,wt,press,steps):
  damp=1.e-5
  for j in range(steps):
   old,A,g=self.eval(x,True,mu,wt,press)
   diag=np.maximum(1.e-9,A[0])
   while damp<1.e8:
    B=A.copy();B[0]+=damp*diag
    dx=solveh_banded(B,-g,lower=True,overwrite_ab=True)
    new=x+dx
    err=self.eval(new,False,mu,wt,press)
    if err<old:
     quality=(old-err)/max(1.e-35,-dx@(g-damp*diag*dx))
     damp=max(1.e-14,damp*(.25 if quality>.75 else 1 if quality>.25 else 3))
     x=new
     break
    damp*=6.
   if damp>=1.e8 or old-err<old*1.e-10 or np.linalg.norm(dx)<1.e-13:break
  return x
 def inspect(self,x):
  data=np.array([c.eval(x,False,0.,0.,True) for c in self.cells])
  p=data[data[:,0].argmax()]
  return dict(ppm=p[0]*1.e6,t=p[1],q=p[2],rate=data[:,3].max(),radius=data[:,4].max(),support=data[:,5].min(),area=data[:,6].min())

def run(n,m,weight):
 g=Model(n,m,False);test=Model(n,m,True)
 log("STRUCT",n=n,m=m,dim=g.dim,band=int(g.width),weight=weight)
 x=np.zeros(g.dim)
 direction=np.cos(np.arange(len(x)))
 g.target(.07)
 def fun(v,full=False):return g.eval(x+v*direction,full,1.e-6,.25,4.)
 h=5.e-10
 _,A,grad=fun(0,True)
 val=(fun(h)-fun(-h))/(4*h)
 log("JAC",rel=abs(val-direction@grad)/max(1.e-12,abs(val)))
 sec=x.copy();last=0.;sha=hashlib.sha256()
 for e in [.04,.08,.12,.16,.20,.235,.265,.29,.31,.325,.34,.35,.36,.369]:
  g.target(e);test.target(e)
  prev=x
  x=g.fit(x+.9*sec*(e*e-last),1.e-6,weight,0.,15)
  x=g.fit(x,1.e-8,weight,0.,20)
  sec=.85*(x-prev)/(e*e-last)+.15*sec
  last=e*e
  sha.update(x.astype('<f8').tobytes())
  log("STEP",e=e,time=time.monotonic()-start,**test.inspect(x))
 for press in [1.e4,1.e6,1.e8]:
  x=g.fit(x,1.e-8,weight,press,22)
  sha.update(x.astype('<f8').tobytes())
  log("MAX",press=press,time=time.monotonic()-start,**test.inspect(x))
 log("DONE",digest=sha.hexdigest(),time=time.monotonic()-start)

if __name__=='__main__':
 curve=geometry()
 run(int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]))
