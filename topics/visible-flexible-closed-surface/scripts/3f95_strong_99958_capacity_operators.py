"""Correct the geometric annulus capacity and area by nonzero smooth physical XYZ controls."""
import argparse,importlib.util,json,os
from pathlib import Path
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
from scipy.optimize import linprog
from scipy.interpolate import BSpline
S=Path(__file__).resolve().parent
def mod(n):
 sp=importlib.util.spec_from_file_location(n,S/(n+".py"));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
N=mod("native_project2");G=mod("normal_shape");P=N.P
def dot(a,b):return np.sum(a*b,axis=-1)
class Factor:
 def __init__(self,D,n,m,t,u):
  self.t,self.u=t,u;cap=D.wide[0][1];x=np.clip(t/cap,0,1)
  self.R=[D.br.radial(x,n,a)/(D.L*cap)**a for a in range(3)]
  for r in self.R:r[t>cap]=0
  self.A=[D.br.angular(N.dsc(m),u,a) for a in range(3)]
 def delta(self,C,keys=((1,0),(0,1))):
  rc=[r@C for r in self.R];return [np.einsum("tk,uck->tuc",rc[a],self.A[b],optimize=True) for a,b in keys]
 def rows(self,i,j,keys,ps):
  return sum(self.R[a][i,:,None]*np.einsum("jc,jck->jk",p,self.A[b][j])[:,None,:] for (a,b),p in zip(keys,ps)).reshape(len(i),-1)
 def adjoint(self,p,keys):
  return sum(self.R[a].T@np.einsum("tuc,uck->tk",z,self.A[b],optimize=True) for (a,b),z in zip(keys,p))
class Metric:
 def __init__(self,D,n,m,t,u):
  self.o=N.Grid(D,t,u,n);self.b=Factor(D,n,m,t,u);self.t,self.u=t,u;self.V,self.U=self.o.V,self.o.U
 def q(self,C):
  d,e=self.b.delta(C);return N.components(self.V+d,self.U+e,self.o.g)
 def peak(self,q):return float(N.spectral(q).max())
 def cuts(self,sites,C):
  d,e=self.b.delta(C);V=self.V+d;U=self.U+e
  i,j,sg,th=map(np.array,zip(*sites));c=np.cos(th)/np.sqrt(self.o.g[i,0]);s=np.sin(th)/np.sqrt(self.o.g[i,1])
  v=c[:,None]*V[i,j]+s[:,None]*U[i,j];z=self.b.rows(i,j,[(1,0),(0,1)],[(2*sg*c)[:,None]*v,(2*sg*s)[:,None]*v])
  return z,sg*(dot(v,v)-1)
class Cap:
 def __init__(self,D,n,m):
  knots=[0.,.0001/3,.0001,1-.0001,1-.0001/3,1.]
  for z in (D.frozen,D.seed):knots.extend(np.linspace(0,1,z[1]+1))
  for x in (D.core,D.wide):knots.extend(np.linspace(*x[0],len(x[2])+2))
  z=np.unique(knots);p,w=np.polynomial.legendre.leggauss(4);dh=np.diff(z)
  t=(z[:-1,None]+dh[:,None]*(p+1)/2).ravel();w=(dh[:,None]*w/2).ravel()
  u=(np.arange(217)+.5)*np.pi/(3*217);self.b=Factor(D,n,m,t,u);self.w=w[:,None,None]/len(u)
  gg=np.concatenate([P.chart.fixed_metric(D.ref,D.frozen,t[i:i+8]) for i in range(0,len(t),8)]);self.h=(gg[:,0]/gg[:,1])[:,None,None]
  self.area_target=float(w@np.sqrt(gg.prod(axis=1)));self.extent=float(w@np.sqrt(gg[:,0]/gg[:,1]))
  v=D.old(t,u,((1,0),(0,1)));self.V,self.U=v[1,0],v[0,1]
 def measure(self,C,jets=False):
  d,e=self.b.delta(C);V=self.V+d;U=self.U+e
  hh,ff,gg=[dot(a,b)[:,:,None] for a,b in ((V,V),(V,U),(U,U))];area=np.linalg.norm(np.cross(V,U),axis=-1)[:,:,None]
  l=float(np.sum(self.w*hh/area));ar=float(np.sum(self.w*area)/self.area_target-1)
  low=self.extent/l-1;up=float(np.sum(self.w*self.h*gg/area)/self.extent-1)
  if not jets:return [ar,low,up]
  av=(gg*V-ff*U)/area;au=(hh*U-ff*V)/area
  rows=[]
  for pv,pu in ((av/self.area_target,au/self.area_target),(-self.h*gg/area**2*av/self.extent,self.h*(2*U/area-gg/area**2*au)/self.extent)):
   rows.append(self.b.adjoint((self.w*pv,self.w*pu),((1,0),(0,1))).ravel())
  return np.array(rows),np.array([ar,up]),[ar,low,up]
def lift(D,C,n,m):
 old=len(C)+1;big=len(D.wide[2])+1
 if big%old:raise ValueError("Only nested exact knot lists")
 k=lambda nn:np.r_[np.zeros(5),np.linspace(0,1,nn+1),np.ones(5)]
 b=BSpline(k(old),np.pad(C,((3,3),(0,0))),5)
 for a in np.linspace(0,1,big+1)[1:-1]:
  if not np.any(b.t==a):b=b.insert_knot(a)
 if not np.array_equal(k(big),b.t):raise ValueError("Spline mesh differs")
 dc=np.zeros_like(D.wide[2]);dc[:,:C.shape[1]]=b.c[3:-3];return dc
