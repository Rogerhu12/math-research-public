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
from scipy.sparse import lil_matrix,coo_matrix,issparse
from scipy.sparse.linalg import spsolve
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
class CompactMetric:
 def __init__(self,path,R,p,K):
  import importlib.util
  from functools import lru_cache
  raw=Path(path).read_bytes();identity=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
  if identity!='3d62c0507c0b7f733b08778c6bb824baa473d5a9':raise ValueError('compact polar source hash')
  spec=importlib.util.spec_from_file_location('compact_polar',path);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
  self.raw=module.PositiveCap(R,p,K);self.R=R;self.p=p
  # Keep every rotation-profile formula switch and resolve both smooth transition intervals.
  cuts=self.raw.cuts;angles=[.085,.088,.091,.094,.097,.1,.3,.7,1.1,1.55,cuts[2],cuts[2]+.0005,cuts[2]+.001,cuts[2]+.0015,cuts[3]]
  self.breaks=[0.]+[float(np.exp(2*(self.raw.state(a)[3]-self.raw.log_scale))) for a in angles]+[1.]
  @lru_cache(25000)
  def point(t):
   x=np.sqrt(t);d=self.raw.at_x(x);angle=d['angle'];lam=d['conformal_lambda'];p=d['slope'];K=d['K'];l=d['k_meridian'];n=d['k_parallel']
   pm=-2*np.exp(2*self.raw.log_scale) if t==0 else -2*np.sin(angle/2)**2/t
   b0=0 if angle<=.085 else (l-n)/(2*t)
   return lam,p,pm,K,(l+n)/2,b0
  self.point=point
 def at(self,t):
  t=np.asarray(t);vals=np.array([self.point(float(z)) for z in t.ravel()]).T
  return vals.reshape((6,)+t.shape)
class SpinDisk:
 def __init__(self,g,J,nr,breaks=None):
  self.g=g;self.J=J;self.k=np.arange(-J,J+1)*2;self.hs=np.arange(J+1)*2
  self.local=nr;self.breaks=np.asarray([0.,1.] if breaks is None else breaks);self.nr=nr*(len(self.breaks)-1);self.nf=3*J+2;self.size=self.nf*self.nr
  t=(1-np.cos(np.arange(nr)*np.pi/(nr-1)))/2
  w=(-1.)**np.arange(nr);w[[0,-1]]*=.5
  d=t[:,None]-t[None,:];np.fill_diagonal(d,1)
  D=w[None,:]/w[:,None]/d;np.fill_diagonal(D,0);np.fill_diagonal(D,-D.sum(axis=1))
  self.local_t=t;self.local_D=D;parts=[(a+(b-a)*t,D/(b-a)) for a,b in zip(self.breaks,self.breaks[1:])];from scipy.linalg import block_diag
  t=np.concatenate([v for v,_ in parts]);D=block_diag(*[v for _,v in parts]);nr=self.nr
  self.t=t;self.D=D;self.lam,self.p,self.pm,self.K,h0,b0=g.at(t)
  self.base=np.zeros((self.nf,nr));self.base[J]=b0;self.base[2*J+1]=h0
  self.L=lil_matrix((self.size,self.size)) if self.size>900 else np.zeros((self.size,self.size));self.idx=np.arange(self.size).reshape(self.nf,nr)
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
  for i,k in enumerate(self.k):
   for ci in range(1,len(self.breaks)-1):
    right=ci*self.local;left=right-1;row=self.idx[i,right if k>=0 else left];self.L[row,:]=0.;self.L[row,self.idx[i,left]]=1.;self.L[row,self.idx[i,right]]=-1.
  if issparse(self.L):self.L=self.L.tocsr()
  self.magL=abs(self.L)
  self.pairs=[]
  for m in self.hs:
   row=2*J+1+m//2
   for k in self.k:
    j=m-k
    if -2*J<=j<=2*J:self.pairs.append((row,2*J+1+abs(k)//2,2*J+1+abs(j)//2,t**((abs(k)+abs(j)-m)//2)))
    j=k-m
    if -2*J<=j<=2*J:self.pairs.append((row,J+k//2,J+j//2,-t**((abs(k+2)+abs(j+2)-m)//2)))
 def res(self,y,data,jac=False):
  J=self.J;Y=y.reshape(self.nf,self.nr);r=(self.L@(y.ravel()-self.base.ravel())).reshape(self.nf,-1);r[2*J+1]-=self.K
  for i,k in enumerate(self.k[:J]):r[i,-1]-=data[-k//2-1]
  sparse=issparse(self.L);mat=self.L.copy() if jac and not sparse else None;ii=[];jj=[];vv=[]
  for i,a,b,v in self.pairs:
   r[i]+=v*Y[a]*Y[b]
   if jac:
    if sparse:ii.extend([self.idx[i],self.idx[i]]);jj.extend([self.idx[a],self.idx[b]]);vv.extend([v*Y[b],v*Y[a]])
    else:mat[self.idx[i],self.idx[a]]+=v*Y[b];mat[self.idx[i],self.idx[b]]+=v*Y[a]
  if jac and sparse:mat=self.L+coo_matrix((np.concatenate(vv),(np.concatenate(ii),np.concatenate(jj))),shape=self.L.shape).tocsr()
  return r.ravel(),mat
 def fit(self,data,y=None):
  d=np.zeros(self.J);d[:min(self.J,len(data))]=data[:self.J];self.data=d;y=self.base.ravel().copy() if y is None else y.ravel().copy()
  for it in range(25):
   f,A=self.res(y,d,True);scale=1+self.magL@np.abs(y-self.base.ravel());old=max(abs(f)/scale)
   if old<2e-11:break
   delta=spsolve(A,-f) if issparse(A) else solve(A,-f,check_finite=False)
   for h in 2.**-np.arange(13):
    z=y+h*delta
    if max(abs(self.res(z,d)[0])/scale)<old:break
   else:raise ArithmeticError(('Newton stalled',it,old))
   y=z
  final=self.res(y,d)[0];self.absoluteError=max(abs(final));self.error=max(abs(final)/(1+self.magL@np.abs(y-self.base.ravel())));self.iter=it
  if self.error>3e-9:raise ArithmeticError(('incomplete Newton iterate',self.error))
  self.val=y.reshape(self.nf,-1);self.inter=[]
  for i in range(len(self.breaks)-1):
   block=slice(i*self.local,(i+1)*self.local)
   self.inter.append(BarycentricInterpolator(self.t[block],(self.val-self.base)[:,block],axis=1))
  return self
 def interp(self,t,der=0):
  i=int(np.clip(np.searchsorted(self.breaks,t,side='right')-1,0,len(self.inter)-1))
  return self.inter[i].derivative(t) if der else self.inter[i](t)
 def fields(self,x,q):
  x=float(x);q=np.asarray(q);u=np.asarray(self.interp(x*x)).reshape(-1).copy();base=self.g.at(x*x);u[self.J]+=base[5];u[2*self.J+1]+=base[4]
  b=(u[:len(self.k)]*x**np.abs(self.k+2));h=u[len(self.k):]*x**self.hs
  angle=q[:,None]*self.k;re=np.cos(angle)@b;im=np.sin(angle)@b;H=np.cos(q[:,None]*self.hs)@(h*np.r_[1,np.full(self.J,2)])
  return np.array([H+re,im,H-re])
 def boundary(self,count=None):
  M=self.J+1 if count is None else count
  q=np.arange(4*max(M,self.J)+12)*2*np.pi/(4*max(M,self.J)+12)
  l,m,n=self.fields(1.,q);H=(l+n)/2;a=(l-n)/2+1j*m;rot=np.exp(2j*q)*np.conj(a);C=H-rot.real;B=-rot.imag;coeff=lambda z,k,sin=False:float((1 if k==0 else 2)*np.mean(z*(np.sin(k*q) if sin else np.cos(k*q))))
  return dict(l=[coeff(l,2*j) for j in range(M+1)],n=[coeff(n,2*j) for j in range(M+1)],outwardMixed=[coeff(m,2*j,True) for j in range(1,M+1)],C=[coeff(C,2*j) for j in range(M+1)],B=[coeff(B,2*j,True) for j in range(1,M+1)])
 def check(self,nq=160,ns=36):
  angle=np.arange(nq)*2*np.pi/nq;freq=np.fft.fftfreq(nq,1/nq)
  def dq(z,order):return np.fft.ifft(np.fft.fft(z,axis=0)*(1j*freq[:,None])**order,axis=0).real
  initial=np.zeros((nq,4,3));initial[:,1,:2]=np.column_stack([np.cos(angle),np.sin(angle)]);initial[:,2,:2]=np.column_stack([-np.sin(angle),np.cos(angle)]);initial[:,3,2]=1
  def rhs(x,y):
   l,m,n=self.fields(x,angle);lam=self.g.at(x*x)[0];z=y.reshape(nq,4,3);u,e,normal=z[:,1],z[:,2],z[:,3]
   return (lam*np.stack([u,l[:,None]*normal,m[:,None]*normal,-l[:,None]*u-m[:,None]*e],axis=1)).ravel()
  edge=np.sqrt(self.breaks);extra=np.concatenate([np.sqrt(a+(b-a)*np.linspace(0,1,max(8,self.local+2))) for a,b in zip(self.breaks,self.breaks[1:])]);radii=np.unique(np.r_[np.linspace(0,1,ns+1),edge,extra]);y=initial.ravel();worlds=[initial.copy()]
  for xa,xb in zip(edge,edge[1:]):
   nodes=radii[(radii>xa)&(radii<=xb)];sol=solve_ivp(rhs,(xa,xb),y,t_eval=nodes,method='DOP853',rtol=2e-11,atol=2e-13)
   if not sol.success:raise ArithmeticError(sol.message)
   worlds.extend(sol.y.T.reshape(-1,nq,4,3));y=sol.y[:,-1].copy()
  worlds=np.asarray(worlds);peaks={'gram':0.,'gauss':0.,'angularGaussL1':0.,'curvature':0.,'fieldCurvature':0.,'codazzi':0.,'angularCodazziL1':0.};minimum=100.;lam,p,_,K,*_=self.g.at(radii**2)
  for i,x in enumerate(radii):
   l,m,n=self.fields(x,angle);err=l*n-m*m-K[i];peaks['gauss']=max(peaks['gauss'],max(abs(err)));peaks['angularGaussL1']=max(peaks['angularGaussL1'],sum(abs(np.fft.fft(err)))/nq);peaks['fieldCurvature']=max(peaks['fieldCurvature'],max(abs(l+n)/2+np.hypot((l-n)/2,m)));minimum=min(minimum,min((l+n)/2-np.hypot((l-n)/2,m)))
   if x==0:continue
   w=worlds[i];r=x*lam[i];U=w[:,1];Xq=dq(w[:,0],1);Xqq=dq(w[:,0],2);Uq=dq(U,1);N=np.cross(U,Xq);area=np.linalg.norm(N,axis=1);N/=area[:,None];dot=lambda a,b:np.einsum('ij,ij->i',a,b)
   E=dot(U,U);F=dot(U,Xq);G=dot(Xq,Xq);delta=(E-1+G/r**2-1)/2;peaks['gram']=max(peaks['gram'],max(abs(delta)+np.hypot((E-G/r**2)/2,F/r)))
   A=dot(N,w[:,3])*l;B=dot(N,Uq);C=dot(N,Xqq);det=area**2;tr=(G*A-2*F*B+E*C)/(2*det);Gau=(A*C-B**2)/det
   peaks['curvature']=max(peaks['curvature'],max(abs(tr)+np.sqrt(np.maximum(0,tr*tr-Gau))))
   # Independent physical Codazzi residual from the continuous interpolant, incl. omitted modes.
   Y=self.interp(x*x);Yt=self.interp(x*x,1);b=Y[:2*self.J+1];bt=Yt[:2*self.J+1];h=Y[2*self.J+1:];ht=Yt[2*self.J+1:];deg=np.abs(self.k+2);ka=self.k
   z=np.exp(1j*np.outer(angle,ka))@(x**deg*((deg+ka+2*p[i])*b+2*x*x*bt))
   for k in ka:z-=np.exp(1j*k*angle)*x**abs(k)*((abs(k)-k)*h[abs(k)//2]+2*x*x*ht[abs(k)//2])
   peaks['codazzi']=max(peaks['codazzi'],max(abs(z)));peaks['angularCodazziL1']=max(peaks['angularCodazziL1'],sum(abs(np.fft.fft(z)))/nq)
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
 a=argparse.ArgumentParser();a.add_argument('--case',choices=['sphere','reference','polynomial','compact'],default='reference');a.add_argument('--ref');a.add_argument('--compact');a.add_argument('--j',type=int,default=6);a.add_argument('--nr',type=int,default=13);a.add_argument('--R',type=float,default=.9901817704162154);a.add_argument('--p',type=float,default=-.45005292169285915);a.add_argument('--K',type=float,default=.06391903369362416);a.add_argument('--f',type=float,nargs='*',default=[]);a.add_argument('--continuation',type=int,default=1);a.add_argument('--out');c=a.parse_args()
 ref=reference(c.ref) if c.case=='reference' else None;g=Metric(.8716684,.17139786) if ref is not None else Metric(c.R,c.p,c.K if c.case=='polynomial' else None);f=reference_data(ref,c.j) if ref is not None else np.asarray(c.f)
 if c.case=='compact':g=CompactMetric(c.compact,c.R,c.p,c.K)
 d=SpinDisk(g,c.j,c.nr,getattr(g,'breaks',None));y=None
 for h in range(1,c.continuation+1):d.fit(np.asarray(f)*h/c.continuation,y=y);y=d.val.copy()
 obs,W=d.check(nq=max(96,8*c.j+8));out=dict(case=c.case,j=c.j,nr=c.nr,iterations=d.iter,scaledCollocationMax=d.error,rawCollocationMax=d.absoluteError,**obs)
 if ref is not None:
  q=np.arange(128)*np.pi/64;out['referenceShapeDifference']=float(max(np.max(abs(d.fields(x,q)-real_trace(ref[i],q,2*np.arange(ref.shape[1])))) for i,x in enumerate(np.linspace(0,1,len(ref)))))
 if c.out:np.savez(c.out,frames=W,t=d.t,values=d.val,target=f);Path(c.out+'.json').write_text(json.dumps(d.boundary())+'\n')
 print(json.dumps(out,default=float),flush=True)
