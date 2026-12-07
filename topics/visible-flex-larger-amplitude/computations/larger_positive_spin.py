"""D2 positive rotational disks, including cuts beyond their equator.
Inputs are the cosine modes 4,6,... of the R371 Cartesian-component curvature.
The outward radial frame uses m=S(U,E). Write a=(l-n)/2+i*m and H=(l+n)/2.
The smooth spin coefficients a_k=x^|k+2| b_k(t), H_k=x^|k| h_|k|(t), t=x^2,
are kept regular at the pole before evaluating Fourier products or derivatives.
"""
import argparse,json,hashlib,subprocess
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import solve
from scipy.interpolate import BarycentricInterpolator
class Metric:
 def __init__(self,R,p,edgeK=None):
  self.R=R;self.p=p;self.edgeK=edgeK
  if not R>0 or not -1<p<1 or edgeK is not None and edgeK<=0:raise ValueError('cap metric range')
 def at(self,t):
  t=np.asarray(t);R=self.R;p=self.p
  if self.edgeK is None:
   a=(1-p)/(1+p);lam=R*(1+a)/(1+a*t);u=-2*a/(1+a*t);K=np.ones_like(t)*(1-p*p)/R**2
   return lam,1+t*u,u,K,np.sqrt(K),np.zeros_like(t)
  u0=1-p;v=.5*self.edgeK*R*R;b=v-u0;a=2*u0-v
  if min(a,a+2*b)<=0:raise ValueError('nonpositive curvature in polynomial metric')
  z=a+b*t;u=-z;lam=R*np.exp(a*(1-t)/2+b*(1-t*t)/4);K=2*(a+2*b*t)/lam**2;num=np.sqrt(z*(2-z*t));n=num/lam;l=K/n
  b0=(2*b+z*z)/(2*lam*num)
  return lam,1+t*u,u,K,(l+n)/2,b0
class SpinDisk:
 def __init__(self,g,J,nr):
  self.g=g;self.J=J;self.k=np.arange(-J,J+1)*2;self.hs=np.arange(J+1)*2
  self.nr=nr;self.nf=3*J+2;self.size=self.nf*nr
  t=(1-np.cos(np.arange(nr)*np.pi/(nr-1)))/2
  w=(-1.)**np.arange(nr);w[[0,-1]]*=.5
  d=t[:,None]-t[None,:];np.fill_diagonal(d,1)
  D=w[None,:]/w[:,None]/d;np.fill_diagonal(D,0);np.fill_diagonal(D,-D.sum(axis=1))
  self.t=t;self.D=D;self.lam,self.p,self.pm,self.K,h0,b0=g.at(t)
  self.base=np.zeros((self.nf,nr));self.base[J]=b0;self.base[2*J+1]=h0
  self.L=np.zeros((self.size,self.size));self.idx=np.arange(self.size).reshape(self.nf,nr)
  I=np.eye(nr)
  def add(row,col,block):self.L[np.ix_(self.idx[row],self.idx[col])]+=block
  for i,k in enumerate(self.k):
   hi=2*J+1+abs(k)//2
   if k>=0:
    add(i,i,2*t[:,None]*D+np.diag(2*k+2+2*self.p));add(i,hi,-2*D)
   else:
    add(i,i,D+np.diag(self.pm));add(i,hi,k*I-t[:,None]*D)
    last=self.idx[i,-1];self.L[last,:]=0
    # For data f_c = cos(c*q) coeff[H-Re(exp(2iq)conj(a))], c=2-k>=4.
    c=2-k
    self.L[last,self.idx[i,-1]]=-1
    if c<=2*J:self.L[last,self.idx[2*J+1+c//2,-1]]=2
    if 2+c<=2*J:self.L[last,self.idx[J+(2+c)//2,-1]]=-1
  self.pairs=[]
  for m in self.hs:
   row=2*J+1+m//2
   for k in self.k:
    j=m-k
    if -2*J<=j<=2*J:self.pairs.append((row,2*J+1+abs(k)//2,2*J+1+abs(j)//2,t**((abs(k)+abs(j)-m)//2)))
    j=k-m
    if -2*J<=j<=2*J:self.pairs.append((row,J+k//2,J+j//2,-t**((abs(k+2)+abs(j+2)-m)//2)))
 def res(self,y,data,jac=False):
  J=self.J;Y=y.reshape(self.nf,self.nr);r=(self.L@y.ravel()).reshape(self.nf,-1);r[2*J+1]-=self.K
  for i,k in enumerate(self.k[:J]):r[i,-1]-=data[-k//2-1]
  mat=self.L.copy() if jac else None
  for i,a,b,v in self.pairs:
   r[i]+=v*Y[a]*Y[b]
   if jac:
    mat[self.idx[i],self.idx[a]]+=v*Y[b];mat[self.idx[i],self.idx[b]]+=v*Y[a]
  return r.ravel(),mat
 def fit(self,data,y=None):
  d=np.zeros(self.J);d[:min(self.J,len(data))]=data[:self.J];self.data=d;y=self.base.ravel().copy() if y is None else y.ravel().copy()
  for it in range(25):
   f,A=self.res(y,d,True);old=max(abs(f))
   if old<2e-11:break
   delta=solve(A,-f,check_finite=False)
   for h in 2.**-np.arange(13):
    z=y+h*delta
    if max(abs(self.res(z,d)[0]))<old:break
   else:raise ArithmeticError(('Newton stalled',it,old))
   y=z
  self.error=max(abs(self.res(y,d)[0]));self.iter=it
  if self.error>3e-9:raise ArithmeticError(('incomplete Newton iterate',self.error))
  self.val=y.reshape(self.nf,-1);self.inter=BarycentricInterpolator(self.t,self.val,axis=1);return self
 def fields(self,x,q):
  x=float(x);q=np.asarray(q);u=np.asarray(self.inter(x*x)).reshape(-1)
  b=(u[:len(self.k)]*x**np.abs(self.k+2));h=u[len(self.k):]*x**self.hs
  angle=q[:,None]*self.k;re=np.cos(angle)@b;im=np.sin(angle)@b;H=np.cos(q[:,None]*self.hs)@(h*np.r_[1,np.full(self.J,2)])
  return np.array([H+re,im,H-re])
 def check(self,nq=160,ns=36):
  angle=np.arange(nq)*2*np.pi/nq;freq=np.fft.fftfreq(nq,1/nq)
  def dq(z,order):return np.fft.ifft(np.fft.fft(z,axis=0)*(1j*freq[:,None])**order,axis=0).real
  initial=np.zeros((nq,4,3));initial[:,1,:2]=np.column_stack([np.cos(angle),np.sin(angle)]);initial[:,2,:2]=np.column_stack([-np.sin(angle),np.cos(angle)]);initial[:,3,2]=1
  def rhs(x,y):
   l,m,n=self.fields(x,angle);lam=self.g.at(x*x)[0];z=y.reshape(nq,4,3);u,e,normal=z[:,1],z[:,2],z[:,3]
   return (lam*np.stack([u,l[:,None]*normal,m[:,None]*normal,-l[:,None]*u-m[:,None]*e],axis=1)).ravel()
  radii=np.linspace(0,1,ns+1);sol=solve_ivp(rhs,(0,1),initial.ravel(),t_eval=radii,method='DOP853',rtol=2e-11,atol=2e-13)
  if not sol.success:raise ArithmeticError(sol.message)
  worlds=sol.y.T.reshape(ns+1,nq,4,3);peaks={'gram':0.,'gauss':0.,'curvature':0.,'fieldCurvature':0.,'codazzi':0.};minimum=100.;lam,p,_,K,*_=self.g.at(radii**2)
  for i,x in enumerate(radii):
   l,m,n=self.fields(x,angle);peaks['gauss']=max(peaks['gauss'],max(abs(l*n-m*m-K[i])));peaks['fieldCurvature']=max(peaks['fieldCurvature'],max(abs(l+n)/2+np.hypot((l-n)/2,m)));minimum=min(minimum,min((l+n)/2-np.hypot((l-n)/2,m)))
   if x==0:continue
   w=worlds[i];r=x*lam[i];U=w[:,1];Xq=dq(w[:,0],1);Xqq=dq(w[:,0],2);Uq=dq(U,1);N=np.cross(U,Xq);area=np.linalg.norm(N,axis=1);N/=area[:,None];dot=lambda a,b:np.einsum('ij,ij->i',a,b)
   E=dot(U,U);F=dot(U,Xq);G=dot(Xq,Xq);delta=(E-1+G/r**2-1)/2;peaks['gram']=max(peaks['gram'],max(abs(delta)+np.hypot((E-G/r**2)/2,F/r)))
   A=dot(N,w[:,3])*l;B=dot(N,Uq);C=dot(N,Xqq);det=area**2;tr=(G*A-2*F*B+E*C)/(2*det);Gau=(A*C-B**2)/det
   peaks['curvature']=max(peaks['curvature'],max(abs(tr)+np.sqrt(np.maximum(0,tr*tr-Gau))))
   # Independent physical Codazzi residual from the continuous interpolant, incl. omitted modes.
   Y=self.inter(x*x);Yt=self.inter.derivative(x*x);b=Y[:2*self.J+1];bt=Yt[:2*self.J+1];h=Y[2*self.J+1:];ht=Yt[2*self.J+1:];deg=np.abs(self.k+2);ka=self.k
   z=np.exp(1j*np.outer(angle,ka))@(x**deg*((deg+ka+2*p[i])*b+2*x*x*bt))
   for k in ka:z-=np.exp(1j*k*angle)*x**abs(k)*((abs(k)-k)*h[abs(k)//2]+2*x*x*ht[abs(k)//2])
   peaks['codazzi']=max(peaks['codazzi'],max(abs(z)))
  capl,capm,capn=self.fields(1,angle);H=(capl+capn)/2;a=(capl-capn)/2+1j*capm;rot=np.exp(2j*angle)*np.conj(a);cc=H-rot.real;bb=-rot.imag
  return dict(**peaks,minPrincipal=minimum,rimRadius=self.g.R,pOut=self.g.p,capMeanC=float(cc.mean()),capC2=float(2*np.mean(cc*np.cos(2*angle))),maxRimB=float(max(abs(bb)))),worlds
def reference(path):
 src=Path(path).read_bytes();key=hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()
 if key!='d430031dcdd1614f21db819d7e774a791b27ba7e':raise ValueError('reference positive-cap identity')
 js="""const a=require(process.argv[1]).mixedSphere(.8716684,.17139786,[-.20477403,-.0628507,0,0,0,0,0,0,0],12);console.log(JSON.stringify(Array.from({length:21},(_,i)=>a.coeff(i/20))));"""
 return np.asarray(json.loads(subprocess.check_output(['node','-e',js,str(Path(path).resolve())])))
def reference_data(c,J):
 co=np.linspace(0,2*np.pi,256,endpoint=False);k=np.arange(c.shape[1])*2;l,m,n=real_trace(c[-1],co,k);f=(l+n)/2-(np.exp(2j*co)*((l-n)/2-1j*m)).real;return np.array([2*np.mean(f*np.cos((2*j+4)*co)) for j in range(J)])
def real_trace(c,q,k):
 t=q[:,None]*k;return np.array([np.cos(t)@c[:,0],np.sin(t)@c[:,1],np.cos(t)@c[:,2]])
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--case',choices=['sphere','reference','polynomial'],default='reference');a.add_argument('--ref');a.add_argument('--j',type=int,default=6);a.add_argument('--nr',type=int,default=13);a.add_argument('--R',type=float,default=.9901817704162154);a.add_argument('--p',type=float,default=-.45005292169285915);a.add_argument('--K',type=float,default=.06391903369362416);a.add_argument('--f',type=float,nargs='*',default=[]);a.add_argument('--out');c=a.parse_args()
 ref=reference(c.ref) if c.case=='reference' else None;g=Metric(.8716684,.17139786) if ref is not None else Metric(c.R,c.p,c.K if c.case=='polynomial' else None);f=reference_data(ref,c.j) if ref is not None else np.asarray(c.f)
 d=SpinDisk(g,c.j,c.nr).fit(f);obs,W=d.check(nq=max(96,8*c.j+8));out=dict(case=c.case,j=c.j,nr=c.nr,iterations=d.iter,collocationMax=d.error,**obs)
 if ref is not None:
  q=np.arange(128)*np.pi/64;out['referenceShapeDifference']=float(max(np.max(abs(d.fields(x,q)-real_trace(ref[i],q,2*np.arange(ref.shape[1])))) for i,x in enumerate(np.linspace(0,1,len(ref)))))
 if c.out:np.savez(c.out,frames=W,t=d.t,values=d.val,target=f)
 print(json.dumps(out,default=float),flush=True)
