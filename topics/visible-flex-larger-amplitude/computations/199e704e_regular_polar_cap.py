"""Regular Darboux core and its Dirichlet-to-Neumann derivative at radius a."""
import numpy as np
from scipy.linalg import lstsq
class Core:
 def __init__(self,R,W,a,M,P=6):
  self.a=a;self.M=M;self.P=P;self.R=R;self.W=W
  t,wt=np.polynomial.legendre.leggauss(P+3);ang=(np.arange(3*P+7)+.5)*np.pi/(2*(3*P+7));rad,angle=np.meshgrid(np.sqrt((1+t)/2),ang,indexing='ij')
  self.core=self.basis(rad.ravel(),angle.ravel())
  self.weight=np.sqrt(np.repeat(wt,len(ang)))
  self.edge=self.basis(np.ones(8*M+64),np.arange(8*M+64)*np.pi/(8*M+64))
  self.proj=np.cos(self.edge[1][:,None]*2*np.arange(M+1)).T/(8*M+64);self.proj[1:]*=2
 def basis(self,r,theta):
  x=r*np.cos(theta);y=r*np.sin(theta);cx=x+1j*y
  def v(p,q):return x**p*y**q if min(p,q)>=0 else np.zeros_like(x)
  def mono(p,q):
   return np.array([v(p,q),p*v(p-1,q),q*v(p,q-1),p*(p-1)*v(p-2,q),p*q*v(p-1,q-1),q*(q-1)*v(p,q-2)])
  h=[];b=[]
  for k in range(self.M+1):
   m=2*k;v0=cx**m;v1=m*cx**max(0,m-1);v2=m*(m-1)*cx**max(0,m-2);h.append(np.array([v0.real,v1.real,-v1.imag,v2.real,-v2.imag,-v2.real]))
  for j in range(self.P):
   for d in range(j+1):
    p,q=2*d,2*(j-d);b.append(mono(p,q)-mono(p+2,q)-mono(p,q+2))
  D=np.concatenate([h,b],axis=0).transpose(1,2,0)
  c=np.cos(theta)[:,None];s=np.sin(theta)[:,None];dx,dy,xx,xy,yy=D[1:]
  Dr=self.a*(dx*c+dy*s);Dt=self.a*(-dx*s+dy*c);H=xx*c*c+2*xy*c*s+yy*s*s;I=xx*s*s-2*xy*c*s+yy*c*c;J=(yy-xx)*c*s+xy*(c*c-s*s)
  rr=r*self.a;k=15*self.W/(8*self.R);u=rr/self.R;wr=k*rr*(1-2*u*u/3+u**4/5);wp=k*(1-u*u)**2;E=1+wr**2;K=wr*wp/(rr*E)
  return r,theta,Dr,Dt,H,I,J,H-(wr*wp/E)[:,None]*Dr,I-(wr**2/(rr*E))[:,None]*Dr,E,K
 def solve(self,words):
  n=self.M+1;h=np.array(words)/self.a**2;h[0]=0.;r,theta,dr,dt,H,I,J,A,B,E,k=self.core;r0=len(h);hess=15*self.W/(8*self.R);c=np.zeros(A.shape[1]-n);c[0]=-hess/2
  def residual(coeff):
   v=np.r_[h,coeff];aa,bb,j,ar,at=A@v,B@v,J@v,dr@v,dt@v;F=aa*bb-j*j-k*(1-ar*ar/E-at*at)
   jac=aa[:,None]*B+bb[:,None]*A-2*j[:,None]*J+2*k[:,None]*(ar[:,None]*dr/E[:,None]+at[:,None]*dt)
   return self.weight*F,self.weight[:,None]*jac
  for it in range(12):
   f,jac=residual(c);norm=np.linalg.norm(f);d=lstsq(jac[:,n:],-f,lapack_driver='gelsy')[0]
   if np.linalg.norm(d)<1e-11:break
   for alpha in 2.**(-np.arange(9)):
    if np.linalg.norm(residual(c+alpha*d)[0])<norm:c+=alpha*d;break
   else:break
  f,jac=residual(c);Z=-lstsq(jac[:,n:],jac[:,:n],lapack_driver='gelsy')[0]
  dr=self.edge[2];zs=self.proj@(dr@np.r_[h,c]);T=(self.proj@(dr[:,:n]+dr[:,n:]@Z))/self.a**2;T[:,0]=0
  return zs,T,dict(degree=2*self.P,weighted_residual=float(np.max(abs(f))),coefficients=c.tolist())


"""Cartesian regular polynomial immersion of the computed disk graph."""
import argparse,json,math
from pathlib import Path
from collections import defaultdict
import numpy as np
def add(*p):
 d=defaultdict(float)
 for poly in p:
  for k,v in poly.items():d[k]+=v
 return {k:v for k,v in d.items() if v}
def times(a,b):
 d=defaultdict(float)
 for (i,j),v in a.items():
  for (p,q),w in b.items():d[i+p,j+q]+=v*w
 return dict(d)
def scale(p,v):return {k:a*v for k,a in p.items()}
def deriv(p,x):
 d={}
 for (i,j),v in p.items():
  if x==0 and i:d[i-1,j]=v*i
  if x==1 and j:d[i,j-1]=v*j
 return d
def primitive(p,x,degree):
 d={}
 for (i,j),v in p.items():
  if i+j!=degree:continue
  if x==0:d[i+1,j]=v/(2*i+2)
  else:d[i,j+1]=v/(2*j+2)
 return d
def product(f,i,j):return add(*[times(deriv(v,i),deriv(v,j)) for v in f])
def poly(w,R,W,d=20):
 a=w['radial'][0][0]/w['radial'][0][1];r2={(2,0):1,(0,2):1};U={(0,0):1};u=add(U,scale(r2,-2*(a/R)**2/3),scale(times(r2,r2),(a/R)**4/5));g=scale(times(u,u),(a*15*W/(8*R))**2)
 G=[add(U,times({(2,0):1},g)),times({(1,1):1},g),add(U,times({(0,2):1},g))];p=w['regular_polar'];P=p['degree']//2;cc=iter(p['coefficients']);b={(2*j,2*(i-j)):next(cc) for i in range(P) for j in range(i+1)}
 z=scale(times(add(U,scale(r2,-1)),b),-a)
 for k,h in enumerate(w['jets'][0][0][1:P+1],1):
  for j in range(0,2*k+1,2):z[2*k-j,j]=z.get((2*k-j,j),0.)+h/a*math.comb(2*k,j)*(-1)**(j//2)
 X={(1,0):1.};Y={(0,1):1.};f=[X,Y,z]
 for s in range(2,d+1,2):
  rx=add(G[0],scale(product(f,0,0),-1));ry=add(G[2],scale(product(f,1,1),-1));f=[add(f[0],primitive(rx,0,s)),add(f[1],primitive(ry,1,s)),z]
 err=[add(product(f,i,j),scale(gij,-1)) for i,j,gij in [(0,0,G[0]),(0,1,G[1]),(1,1,G[2])]];bound=[sum(map(abs,e.values())) for e in err];terms=[[[i,j,c*a**(1-i-j)] for (i,j),c in P.items()] for P in f];terms[2].append([0,0,w['base']]);return terms,bound

def regular_answer(parent,source,outdir):
 from hashlib import sha256
 from pathlib import Path
 import json
 source=Path(source);outdir=Path(outdir);outdir.mkdir(parents=True,exist_ok=True)
 original=Path(__file__).with_name('199e704e_full_rim_newton.py').read_bytes()
 if sha256(original).hexdigest()!='cec2d8289aa6fa6733b452baf01403e8688e1a160837ca0d601dd047b5a8b97b':raise ValueError('Unknown R1347 native Darboux system')
 code=original.decode().split('import argparse,copy,contextlib,json')[0]
 def replace(a,b):
  nonlocal code
  if code.count(a)!=1:raise RuntimeError('Unrecognized inherited radial equation')
  code=code.replace(a,b)
 replace(' def evaluate(y,jac=False):',' polar=Core(R,W,r[0],M,6)\n def evaluate(y,jac=False):')
 replace('  peak=0;whole=0;minB=1e6;D=3*Q','  slope,dt,_=polar.solve(y[0,0]);gap=y[0,1]-scale*slope\n  peak=float(max(abs(gap))/(scale*r[0]));whole=0;minB=1e6;D=3*Q')
 replace('      if zero_turn and i==0:\n       va,gz,gv=spin(y,True);mid[0,:Q]=gz;mid[0,Q:2*Q]=gv;rhs[0]=-va','      if i==0:\n       mid[sl,:Q]=-scale*dt;mid[sl,Q:2*Q]=np.eye(Q);rhs[sl]=-gap')
 replace('step[0,0,1 if zero_turn else 0:]=0;step[-1,0]=0','step[-1,0]=0')
 replace("w['base']=base;w['inner'][0][0]=oldinner+shift;","slope,_,core=polar.solve(y[0,0]);w['regular_polar']=core;w['previous_inner']=w.get('previous_inner',w['inner']);w['inner']=[a[0,0].tolist(),(-slope).tolist(),a[0,2].tolist()];w['inner'][0][0]=base;w['base']=base;")
 g={'Core':Core};exec(compile(code,str(Path(__file__).with_name('199e704e_full_rim_newton.py')),'exec'),g);w=json.loads(Path(parent).read_bytes());raw=json.loads((source/'parameters/keep-shared-cap/raw-100.json').read_bytes());geo=json.loads((source/'parameters/null-original-returns/keep/annulus-final.json').read_bytes());g['full_newton'](w,raw,geo,256,12,32,outdir/'field.json',False)
 if w['block_history'][-1]['projected']>2e-10 or w['block_history'][-1]['B']<=0:raise ValueError('Unresolved regular Darboux return')
 terms,_=poly(w,float.fromhex(raw['R_hex']),float.fromhex(raw['W_hex']));(outdir/'terms.json').write_text(json.dumps(terms,separators=(',',':'))+'\n')
if __name__=='__main__':
 import sys
 regular_answer(*sys.argv[1:])
