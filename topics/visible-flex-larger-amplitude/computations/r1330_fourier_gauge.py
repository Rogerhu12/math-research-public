"""Recover high angular material-chart harmonics on the fixed signed R1330 image.

A single reflected chart chi(v,q)=(v+a,q+b) is used for the entire material
clock. The metric is one radial profile in the new chart. The optimizer
compares all three physical rows with its complete pullback, including mixed
quadratic terms and evaluation of the profile at the new radius v+a.
"""
import argparse,json
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.fft import dct,dst
from scipy.linalg import lstsq
from scipy.interpolate import BSpline,CubicHermiteSpline
from scipy.optimize import linprog
from r1330_packet_movie import cap_rad,metric,spectra,diagnostic_grid
from r1330_packet_points import Points
from fractions import Fraction as F
import hashlib
def knots(n,end=.998):
 m=[0,.001,.003,.006,.011,.018,.027,.038,.051,.066,.084,.105,.13,.156,.185,.217,.253,.293,.338,.389,.445,.507,.572,.64,.71,.78,.85,.90,.942,.963,.978,.992,end];b=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(m)),m);return np.r_[np.zeros(3),b,np.full(3,end)]
def basis(kn,kind):
 sp,ind=cap_rad(kn,kind)
 if kind=='odd':sp=BSpline(kn,sp.c[:,1:],3)
 return sp
def curve(sp,v,d=0):
 return sp(np.clip(v,0,sp.t[-1]),d)*(v<=sp.t[-1])[:,None]
class Raw:
 def __init__(self,f):
  z=np.load(f);self.v=z['v'];self.q=z['q'];self.nv,self.nq=len(self.v),len(self.q);self.m=self.nv*self.nq;ar=z['AR'][:,0];self.A,self.R,self.Av,self.Rv=ar.T;X=z['X'];T=X[:,:,1]/self.A[:,None,None];Q=X[:,:,2]/self.R[:,None,None];self.I=metric(T.reshape(-1,3),Q.reshape(-1,3)).reshape(self.nv,self.nq,2,2);E,F,G=self.I[:,:,[0,0,1],[0,1,1]].transpose(2,0,1);n=self.nq-1
  self.modes=np.stack((dct(E-1,type=1,axis=1)/n,np.pad(dst(F[:,1:-1],type=1,axis=1)/n,((0,0),(1,1))),dct(G-1,type=1,axis=1)/n),axis=2)
def fit(grids,nr,modes,weights):
 kn=knots(nr);sa=basis(kn,'odd');sb=basis(kn,'even');nc=sa.c.shape[1];banks=[]
 for h in range(1,modes+1):
  if h>=min(g.nq-1 for g in grids):raise ValueError('angular resolution below requested harmonic')
  f=2*h;block=[];target=[]
  for g in grids:
   va,vb=curve(sa,g.v),curve(sb,g.v);dav,dav2=curve(sa,g.v,1),curve(sa,g.v,2);dbv,dbv2=curve(sb,g.v,1),curve(sb,g.v,2);z=np.zeros_like(vb)
   block.append((np.c_[2*(dav+(g.Av/g.A)[:,None]*va),z],np.c_[-f*(g.A/g.R)[:,None]*va,(g.R/g.A)[:,None]*dbv],np.c_[2*(g.Rv/g.R)[:,None]*va,2*f*vb],np.c_[dav2,z],np.c_[np.zeros_like(va),dbv2]));target.append(g.modes[:,h])
  for w in weights:
   stack=[];rhs=[]
   for B,Y in zip(block,target):
    for j in range(5):stack.append(B[j]*(w[j] if j<3 else .00004));rhs.append(w[j]*Y[:,j] if j<3 else np.zeros(len(Y)))
   cp=lstsq(np.vstack(stack),np.concatenate(rhs),cond=1e-10,lapack_driver='gelsy')[0];banks.append((h,cp[:nc],cp[nc:]))
 return sa,sb,banks
class Gauge:
 def __init__(self,raw,sa,sb,banks,bands):
  self.g=raw;self.sa,self.sb,self.bank=sa,sb,banks;self.m=raw.m;self.nk=len(banks);self.h=np.array([x[0] for x in banks]);f=self.h*2;self.f=f
  self.va,self.av=[curve(sa,raw.v,i)@np.stack([c[1] for c in banks]).T for i in (0,1)];self.vb,self.bv=[curve(sb,raw.v,i)@np.stack([c[2] for c in banks]).T for i in (0,1)];self.co=np.cos(raw.q[:,None]*f);self.si=np.sin(raw.q[:,None]*f)
  if bands==1:self.band=np.ones((raw.nv,1));self.bandv=self.band*0
  else:
   t=np.r_[np.zeros(3),np.linspace(0,1,bands),np.ones(3)];sp=BSpline(t,np.eye(len(t)-4),3);self.band=sp(raw.v);self.bandv=sp(raw.v,1)
  self.nb=self.band.shape[1];self.goal=basis(knots(25),'even');self.ng=self.goal.c.shape[1];self.nvar=self.nk*self.nb+2*self.ng
 def vals(self,p):
  g=self.g;c=p[:self.nk*self.nb].reshape(self.nb,self.nk);z=self.band@c;dz=self.bandv@c;A=(self.va*z)@self.co.T;Av=(self.av*z+self.va*dz)@self.co.T;Aq=(-self.va*z*self.f)@self.si.T;B=(self.vb*z)@self.si.T;Bv=(self.bv*z+self.vb*dz)@self.si.T;Bq=(self.vb*z*self.f)@self.co.T;return A,Av,Aq,B,Bv,Bq
 def coeffs(self,ids):
  i,j=ids//self.g.nq,ids%self.g.nq;C,S=self.co[j],self.si[j];w=self.band[i];d=self.bandv[i];mul=lambda a,b:np.einsum('nb,nk->nbk',a,b).reshape(len(i),-1);aa=self.va[i];bb=self.vb[i];return [mul(w,aa*C),mul(w,self.av[i]*C)+mul(d,aa*C),mul(w,-aa*self.f*S),mul(w,bb*S),mul(w,self.bv[i]*S)+mul(d,bb*S),mul(w,bb*self.f*C)]
 def at(self,p,profile,full=False):
  g=self.g;a,av,aq,b,bv,bq=self.vals(p);V=g.v[:,None]+a;X,Y=profile(V)[...,:2].transpose(2,0,1);Ad,Rd=profile(V,1)[...,:2].transpose(2,0,1);va=self.goal(V.ravel().clip(0,.998))*(V.ravel()<=.998)[:,None];vd=self.goal(V.ravel().clip(0,.998),1)*(V.ravel()<=.998)[:,None];n=self.nk*self.nb;e0,g0=p[n:n+self.ng]*.0038,p[n+self.ng:]*.0038;e=1+(va@e0).reshape(V.shape);gg=1+(va@g0).reshape(V.shape);de=(vd@e0).reshape(V.shape);dg=(vd@g0).reshape(V.shape);s=X/g.A[:,None]*(1+av);t=X/g.R[:,None]*aq;u=Y/g.A[:,None]*bv;w=Y/g.R[:,None]*(1+bq);M=np.stack((e*s*s+gg*u*u,e*s*t+gg*u*w,e*s*t+gg*u*w,e*t*t+gg*w*w),axis=-1).reshape(-1,2,2);I=g.I.reshape(-1,2,2);ev,W=spectra(I-M,M);err=np.abs(ev).max(1);j=err.argmax();out=dict(peak=float(err[j]),rms=float(np.mean(err*err)**.5),where=[float(g.v[j//g.nq]),float(g.q[j%g.nq])],J=float(((1+av)*(1+bq)-aq*bv).min()),warp=float(np.hypot(a,b).max()));S=[z.ravel() for z in (X,Y,Ad,Rd,e,gg,de,dg,s,t,u,w)]
  return (out,err,(S,ev,W,va)) if full else (out,err)
 def jac(self,ids,p,data,branch):
  S,ev,W,va=data;X,Y,Ad,Rd,e,g,de,dg,s,t,u,w=[z[ids] for z in S];i=ids//self.g.nq;A,R=self.g.A[i],self.g.R[i];a,b=W[ids,:,branch].T;lam=ev[ids,branch];x=s*a+t*b;y=u*a+w*b;sv=2*e*x;sy=2*g*y;val=sv*x*Ad/X+sy*y*Rd/Y+de*x*x+dg*y*y;ww=(val,sv*X*a/A,sv*X*b/R,0.,sy*Y*a/A,sy*Y*b/R);B=self.coeffs(ids);D=sum(v[:,None]*b for v,b in zip(ww,B) if not np.isscalar(v));return -(1+lam[:,None])*np.c_[D,va[ids]*(.0038*x*x)[:,None],va[ids]*(.0038*y*y)[:,None]]
def chosen(y,n,nv,nq):
 r=[np.argpartition(y,-min(n,len(y)))[-min(n,len(y)):]];V=y.reshape(nv,nq)
 for a in np.array_split(np.arange(nv),9):
  for b in np.array_split(np.arange(nq),7):
   i,j=np.unravel_index(V[np.ix_(a,b)].argmax(),(len(a),len(b)));r.append([a[i]*nq+b[j]])
 return np.unique(np.concatenate(r))
def solve(grids,prof,p,steps,trust,cut):
 n=len(p);old=[[] for g in grids];audit=lambda p:[g.at(p,prof) for g in grids]
 for it in range(steps):
  rs=[g.at(p,prof,True) for g in grids];start=max(a[0]['peak'] for a in rs);M=[];z=[]
  for j,(g,(q,er,data)) in enumerate(zip(grids,rs)):
   seen=old[j][-4:];ind=np.unique(np.concatenate([chosen(er,cut,g.g.nv,g.g.nq),*seen]));ev=data[1]
   for a in (0,1):
    J=g.jac(ind,p,data,a)*trust/start;v=ev[ind,a]/start;M.extend((np.c_[J,-np.ones(len(J))],np.c_[-J,-np.ones(len(J))]));z.extend((-v,v))
  M=np.vstack(M);t=sparse.csr_matrix((M.shape[0],n));I=sparse.eye(n,format='csr');zero=sparse.csr_matrix((n,1));A=sparse.vstack((sparse.hstack((sparse.csr_matrix(M),t)),sparse.hstack((I,zero,-I)),sparse.hstack((-I,zero,-I))),format='csr');res=linprog(np.r_[np.zeros(n),1.,np.full(n,.04/n)],A_ub=A,b_ub=np.r_[np.concatenate(z),np.zeros(2*n)],bounds=[(-1,1)]*n+[(0,2)]+[(0,1)]*n,method='highs-ds',options={'threads':1,'parallel':False,'time_limit':60})
  if not res.success:print('LP',res.message,flush=True);break
  d=trust*res.x[:n];rows=[]
  for frac in (1,.65,.4,.23,.13,.07,.035,.016,.007,0):
   a=audit(p+frac*d);ep=max(x[0]['peak'] for x in a);rms=np.mean([x[0]['rms'] for x in a]);rows.append((ep+.04*rms,frac,[r[0] for r in a]))
   if frac==1:
    for j,(g,(_,er)) in enumerate(zip(grids,a)):old[j].append(chosen(er,cut,g.g.nv,g.g.nq))
  _,f,rr=min(rows,key=lambda t:t[0]);p+=f*d;print('step',it,f,rr,flush=True)
 return p

class Map:
 def __init__(self,path):
  d=np.load(path);self.opt=o=json.loads(str(d['options']));self.f=2*d['modes'];self.p=d['p']
  sa=basis(knots(o['nr']),'odd');sb=basis(knots(o['nr']),'even')
  self.x=BSpline(sa.t,sa.c@d['ac'].T,3);self.y=BSpline(sb.t,sb.c@d['bc'].T,3)
  self.z=BSpline(np.r_[np.zeros(3),np.linspace(0,1,o['bands']),np.ones(3)],np.eye(o['bands']+2),3) if o['bands']!=1 else None
  self.nk=len(self.f);self.nb=self.z.c.shape[1] if self.z else 1;sg=basis(knots(25),'even');P=self.p
  self.c=P[:self.nk*self.nb].reshape(self.nb,self.nk)
  self.goal=BSpline(sg.t,.0038*sg.c@P[self.nk*self.nb:].reshape(2,-1).T,3)
 def __call__(self,v,q):
  keep=(v<=.998)[:,None];w=v.clip(0,.998);x=self.x(w)*keep;xp=self.x(w,1)*keep;y=self.y(w)*keep;yp=self.y(w,1)*keep;z=self.z(v)@self.c if self.z else self.c;zp=self.z(v,1)@self.c if self.z else 0;phase=q[:,None]*self.f;co,si=np.cos(phase),np.sin(phase);A=(x*z*co).sum(1);Av=((xp*z+x*zp)*co).sum(1);Aq=(-x*z*self.f*si).sum(1);B=(y*z*si).sum(1);Bv=((yp*z+y*zp)*si).sum(1);Bq=(y*z*self.f*co).sum(1);V=v+A
  eg=1+self.goal(V.clip(0,.998))*(V<=.998)[:,None];return V,B,1+Av,Aq,Bv,1+Bq,eg
def run(pp,chart,nt,nq,shift):
 t=np.unique(np.r_[0,1,(np.arange(nt)+shift)/nt,.99,.992,.995,.9965,.9971,.998]);u=np.unique(np.r_[0,np.pi/2,(np.arange(nq)+1-shift)*np.pi/(2*nq)]);stats=np.zeros(3);where=[None,None];jm=np.inf;wmax=0.;minpr=1.;n=0
 for j in range(0,len(t),max(1,3200//len(u))):
  tt,uu=np.broadcast_arrays(t[j:j+max(1,3200//len(u)),None],u[None,:]);X,P,R=pp(tt,uu);ij=P[...,1:3,:].swapaxes(-1,-2).reshape(-1,2,2);D=X[...,1:3,:].swapaxes(-1,-2).reshape(-1,3,2)@np.linalg.inv(ij);v,q=P[...,0,:].reshape(-1,2).T;ar=R[...,:2].reshape(-1,2);D/=ar[:,None,:];I=D.swapaxes(-1,-2)@D;eye=np.tile(np.eye(2),(len(v),1,1));V,B,av,aq,bv,bq,eg=chart(v,q);AR=pp.metric(V)[:,:2];K=np.stack((av,aq,bv,bq),axis=-1).reshape(-1,2,2)*AR[:,:,None]/ar[:,None,:]
  M=K.swapaxes(-1,-2)@(eg[:,:,None]*K);base=spectra(I-eye,eye)[0];ev=spectra(I-M,M)[0];JM=av*bq-aq*bv;jm=min(jm,JM.min());wmax=max(wmax,np.hypot(V-v,B).max());minpr=min(minpr,eg.min());err=np.abs(ev).max(1);ow=np.abs(base).max(1)
  for k,y in enumerate((ow,err)):
   z=int(y.argmax())
   if stats[k]<y[z]:stats[k]=y[z];where[k]=(float(tt.ravel()[z]),float(uu.ravel()[z]),float(v[z]),float(q[z]))
  n+=len(v);stats[2]+=err@err
 print(json.dumps(dict(samples=n,base=stats[0],peak=stats[1],rms=np.sqrt(stats[2]/n),where=where,minJac=jm,warp=wmax,min_target= minpr)),flush=True)

def q(x):return F.from_float(float(x))
def split(k,c):
 return k[1:-1],[[3*(b-a)/(k[j+4]-k[j+1]) if k[j+4]>k[j+1] else F(0) for a,b in zip(c[j],c[j+1])] for j in range(len(c)-1)]
def bound(av):return float(np.nextafter(float(av),np.inf))
def select(k,c,l,r,d):
 rows=[a for i,a in enumerate(c) if k[i]<r and k[i+d+1]>l]
 return list(map(lambda z:max(map(abs,z)),zip(*rows))) if rows else [F(0) for _ in c[0]]
def certify(path):
 d=np.load(path);o=json.loads(str(d['options']));Hs=d['modes'];nr=o['nr'];bb=o['bands'];kn=list(map(q,knots(nr)));nf=len(Hs);n=len(kn)-4;ac=[[F(0)]*nf for i in range(n)];bc=[[F(0)]*nf for i in range(n)]
 for i,row in enumerate(d['ac'].T):ac[i+3]=list(map(q,row))
 for i,row in enumerate(d['bc'].T):bc[i+2]=list(map(q,row))
 k1,ad=split(kn,ac);_,bd=split(kn,bc)
 if bb==1:kz=list(map(F,[0,1]));zc=[list(map(q,d['p'][:nf]))];zdeg=0;nb=1
 else:
  kz=list(map(q,np.r_[np.zeros(3),np.linspace(0,1,bb),np.ones(3)]));nb=bb+2;zc=[list(map(q,z)) for z in d['p'][:nb*nf].reshape(nb,nf)];zdeg=3
  kz1,zd=split(kz,zc)
 br=sorted(set(kn+kz));sups=[F(0)]*6
 for l,r in zip(br,br[1:]):
  a,b=select(kn,ac,l,r,3),select(kn,bc,l,r,3);da,db=select(k1,ad,l,r,2),select(k1,bd,l,r,2);z=select(kz,zc,l,r,zdeg);dz=select(kz1,zd,l,r,2) if bb!=1 else [F(0)]*nf
  vals=[sum(z[i]*a[i] for i in range(nf)),sum(z[i]*b[i] for i in range(nf)),sum(z[i]*da[i]+dz[i]*a[i] for i in range(nf)),sum(2*int(Hs[i])*z[i]*a[i] for i in range(nf)),sum(z[i]*db[i]+dz[i]*b[i] for i in range(nf)),sum(2*int(Hs[i])*z[i]*b[i] for i in range(nf))];sups=list(map(max,sups,vals))
 _,_,va,aq,bv,bq=sups;J=(1-va)*(1-bq)-aq*bv;P=d['p'][nb*nf:].reshape(2,-1);A,G=[1+q(.0038)*min(F(0),min(map(q,p))) for p in P];assert J>0 and va<1 and bq<1 and min(A,G)>0
 print(json.dumps(dict(state=hashlib.sha256(open(path,'rb').read()).hexdigest(),sup=dict(zip(('eta','zeta','eta_v','eta_q','zeta_v','zeta_q'),map(bound,sups))),det_lower=-bound(-J),Efac_lower=-bound(-A),Gfac_lower=-bound(-G)),indent=2))

def physical_payload(path):
 d=np.load(path);h=hashlib.sha256()
 for k in ('p','ac','bc','modes'):
  h.update(k.encode()+b'\0');h.update(np.ascontiguousarray(d[k].astype('<i8' if k=='modes' else '<f8')).tobytes())
 return h.hexdigest()

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 for k in ('so','body','material','out'):ap.add_argument(k,type=Path)
 ap.add_argument('--audit-state',type=Path);ap.add_argument('--smoke',action='store_true')
 o=ap.parse_args()
 for f,want in ((o.body,'d84ba30358da84240c11ca7b5afc31a6d7479325e881fde3dbe5f46a7e8747a1'),(o.material,'03eed60fe7cdffa2c74337872e568d25c65c1749c585430724dadceba470c07e')):
  if hashlib.sha256(f.read_bytes()).hexdigest()!=want:raise ValueError(f'wrong packet {f}')
 pp=Points(o.so,o.body,o.material);o.out.mkdir(parents=True,exist_ok=True)
 if o.audit_state is not None:state=o.audit_state
 else:
  v=np.linspace(0,1,8193);ar=pp.metric(v);prof=CubicHermiteSpline(v,ar[:,:2],ar[:,2:],axis=0)
  t=np.unique(np.r_[np.linspace(0,1,259),.992,.995,.9965,.9971,.998]);u=np.linspace(0,np.pi/2,65)
  P=pp(t[:,None],u[None,:],world=False,profile=False)[1][...,0,:]
  specs=((101,97,23,.411),(149,145,25,.673),(191,193,26,.271))
  nr,hp,steps,cut,trust=63,84,6,200,.45
  if o.smoke:specs=((17,17,9,.411),(23,25,10,.673),(29,33,11,.271));nr,hp,steps,cut=13,12,1,16
  names=('fine','confirm','independent')
  grids=[diagnostic_grid(pp,(P,t,u),o.out,n,s) for n,s in zip(names,specs)]
  raw=[Raw(f) for f in grids[:2]];sa,sb,bank=fit(raw,nr,hp,[(1,1,1)])
  train=[Gauge(g,sa,sb,bank,2) for g in raw];p=np.zeros(train[0].nvar)
  print('zero',[g.at(p,prof)[0] for g in train],flush=True);p=solve(train,prof,p,steps,trust,cut)
  state=o.out/'state.npz';np.savez_compressed(state,p=p,ac=np.stack([c[1] for c in bank]),bc=np.stack([c[2] for c in bank]),modes=[c[0] for c in bank],options=json.dumps(dict(nr=nr,bands=2,modes=hp)))
  test=Gauge(Raw(grids[-1]),sa,sb,bank,2);print('independent',test.at(0*p,prof)[0],test.at(p,prof)[0],flush=True)
 print('payload',physical_payload(state),flush=True);certify(state)
 nt,nq=(49,41) if o.smoke else (577,233)
 run(pp,Map(state),nt,nq,.417)
if __name__=='__main__':main()
