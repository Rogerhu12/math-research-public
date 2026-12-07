"""R1330 exact scalar radial-space graph plus a genuine two-coordinate material change and designed common metric.
All world rows are computed on the original Cartesian six-jet. Independent grids are separate runtime inputs.
"""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline,CubicHermiteSpline
from scipy import sparse
from scipy.optimize import linprog
import clarabel
class Modes:
 def __init__(self,radial,angle,cuts,modes,sin=False,fixed=True):
  knots=np.r_[np.repeat(cuts[0],3),cuts,np.repeat(cuts[-1],3)];self.sp=sp=BSpline(knots,np.eye(len(knots)-4)[:,3:-3] if fixed else np.eye(len(knots)-4)[:,:-3],3,extrapolate=False);self.s=s=np.clip(radial,cuts[0],cuts[-1]);self.ok=(radial>=cuts[0])&(radial<=cuts[-1]);self.q=angle;self.k=2*np.arange(1 if sin else 0,modes+1);self.sin=sin;self.n=sp.c.shape[1]*len(self.k)
 def forms(self,idx,orders):
  s,q=self.s[idx],self.q[idx];res=[];z=np.zeros((len(s),self.sp.c.shape[1]));rd={};ar={}
  for i,j in orders:
   if i not in rd:rd[i]=sparse.csr_matrix(self.sp(s,i)*self.ok[idx,None])
   if j not in ar:ar[j]=(np.sin if self.sin else np.cos)(q[:,None]*self.k+j*np.pi/2)*self.k**j
   res.append(sparse.hstack([rd[i].multiply(a[:,None]) for a in ar[j].T],format='csr'))
  return res
class Family:
 def __init__(self,filename,prof,nr,nm,L,M,ts=1,us=1):
  d=np.load(filename);self.t=d['t'][::ts];self.u=d['u'][::us];self.i,self.j=np.indices((len(self.t),len(self.u))).reshape(2,-1);self.X=d['X'][:,::ts,::us].reshape(6,-1,3);self.W=d['W'][::ts,::us].reshape(-1,2,2);P=d['P'][::ts,::us].reshape(-1,4);self.v,self.q,self.A,self.R=P.T;self.hi=self.v>.973
  pc=np.load(prof);self.PA=CubicHermiteSpline(pc['v'],pc['a'],pc['av']);self.PR=CubicHermiteSpline(pc['v'],pc['r'],pc['rv'])
  b=np.array([0,.0015,.004,.009,.018,.032,.05,.074,.1,.129,.16,.2,.25,.31,.38,.46,.55,.65,.76,.86,.94,.97]);cuts=np.interp(np.linspace(0,1,nr),np.linspace(0,1,len(b)),b);self.shape=Modes(self.t[self.i],self.u[self.j],cuts,L);self.rad=Modes(self.v,self.q,cuts,M);self.ang=Modes(self.v,self.q,cuts,M,True);k=np.r_[np.zeros(3),np.linspace(0,.97,nm),np.full(3,.97)];self.goal=BSpline(k,np.eye(len(k)-4)[:,3:-3],3,extrapolate=False);self.ng=self.goal.c.shape[1];self.sizes=[self.shape.n,self.rad.n,self.ang.n,self.ng,self.ng];self.n=sum(self.sizes);self.cuts=cuts
 def values(self,p,idx,der=False):
  fp,ap,bp,ep,gp=np.split(p,np.cumsum(self.sizes)[:-1]);fm=self.shape.forms(idx,[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]);am=self.rad.forms(idx,[(0,0),(1,0),(0,1)]);bm=self.ang.forms(idx,[(0,0),(1,0),(0,1)]);pars=np.array([F@fp for F in fm]+[F@ap for F in am]+[F@bp for F in bm]);s=self.v[idx]+pars[6];low=(s<=.97)&(s>=0);Ss=np.clip(s,0,.97);E=self.goal(Ss)*low[:,None];F=np.zeros_like(s);e=1+E@ep;g=1+E@gp;Q=self.goal(Ss,1)*low[:,None];ev=Q@ep;gv=Q@gp;z=self.local(pars,self.X[:,idx],self.W[idx],self.v[idx],self.A[idx],self.R[idx],e,g);I,T,k,r,rank=z;cl=np.linalg.inv(np.linalg.cholesky(T));vals,U=np.linalg.eigh(cl@I@cl.swapaxes(-1,-2));err=np.max(abs(vals-1),axis=1)
  if not der:return err,np.max(abs(k),axis=1),r,rank,pars
  # Central differences of fourteen local physical/target slots, with current whitening fixed.
  n=len(idx);delta=2e-6;Jg=[[],[],[]];Jc=[[],[]];Jr=[];normed=cl@(I-T)@cl.swapaxes(-1,-2);groups=[fm,am,bm,[sparse.csr_matrix(E)],[sparse.csr_matrix(E)]];slots=list(range(14))
  hdir=np.zeros_like(e);var=[]
  for l in slots:
   x=pars.copy();y=pars.copy();ea=e.copy();eb=e.copy();ga=g.copy();gb=g.copy()
   if l<12:x[l]+=delta;y[l]-=delta
   if l==6:ea+=delta*ev;eb-=delta*ev;ga+=delta*gv;gb-=delta*gv
   if l==12:ea+=delta;eb-=delta
   if l==13:ga+=delta;gb-=delta
   aa=self.local(x,self.X[:,idx],self.W[idx],self.v[idx],self.A[idx],self.R[idx],ea,ga);bb=self.local(y,self.X[:,idx],self.W[idx],self.v[idx],self.A[idx],self.R[idx],eb,gb);L=cl@((aa[0]-aa[1])-(bb[0]-bb[1]))@cl.swapaxes(-1,-2)/(2*delta);var.append(np.stack((L[:,0,0],L[:,0,1],L[:,1,1],(aa[2][:,0]-bb[2][:,0])/(2*delta),(aa[2][:,1]-bb[2][:,1])/(2*delta),(aa[3]-bb[3])/(2*delta))))
  var=np.array(var);JJ=[];divide=[0,6,9,12,13,14]
  for row in range(6):
   J=[]
   for j,mats in enumerate(groups):J.append(sum(m.multiply(a[:,None]) for m,a in zip(mats,var[divide[j]:divide[j+1],row])))
   JJ.append(sparse.hstack(J,format='csr'))
  return normed,k,r,JJ
 def local(self,pars,X,W,v,A,R,e,g):
  f,ft,fq,ftt,ftq,fqq,a,av,aq,b,bv,bq=pars;x,t,q,tt,tq,qq=X;s=(1+f)[:,None];r0=s*x;st=s*t+ft[:,None]*x;sq=s*q+fq[:,None]*x;V=[s*tt+2*ft[:,None]*t+ftt[:,None]*x,s*tq+ft[:,None]*q+fq[:,None]*t+ftq[:,None]*x,s*qq+2*fq[:,None]*q+fqq[:,None]*x];U=np.stack((st,sq),axis=-1)@W;I=U.swapaxes(-1,-2)@U;nu=np.cross(st,sq);nu/=np.linalg.norm(nu,axis=1)[:,None];ii=np.array([np.sum(z*nu,axis=1) for z in V]);B=np.stack((ii[0],ii[1],ii[1],ii[2]),axis=-1).reshape(-1,2,2);B=W.swapaxes(-1,-2)@B@W;cc=np.linalg.inv(np.linalg.cholesky(I));K=np.linalg.eigvalsh(cc@B@cc.swapaxes(-1,-2));aa,rr=self.PA(v+a),self.PR(v+a);far=v>.97;aa[far]=A[far];rr[far]=R[far];ha=aa*(1+av)/A;hb=aa*aq/R;hc=rr*bv/A;hd=rr*(1+bq)/R;T=np.stack((e*ha*ha+g*hc*hc,e*ha*hb+g*hc*hd,e*ha*hb+g*hc*hd,e*hb*hb+g*hd*hd),axis=-1).reshape(-1,2,2);return I,T,K,np.linalg.norm(r0,axis=-1),(1+av)*(1+bq)-aq*bv
 def audit(self,p,ck=800):
  rs=[self.values(p,np.arange(i,min(len(self.i),i+ck))) for i in range(0,len(self.i),ck)];e,k,r,jac=[np.concatenate([a[o] for a in rs]) for o in range(4)];ii=int(e.argmax());return e,k,r,dict(peak=float(e.max()),rms=float(np.mean(e**2)**.5),D=float(2*r.max()),C=float(k.max()),CD=float(2*r.max()*k.max()),jac=float(jac.min()),loc=[float(self.t[self.i[ii]]),float(self.u[self.j[ii]])])

class FastFamily(Family):
 def __init__(self,*a):
  super().__init__(*a);self.cache=[]
  for mod,orders in [(self.shape,[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]),(self.rad,[(0,0),(1,0),(0,1)]),(self.ang,[(0,0),(1,0),(0,1)])]:
   rr={i:mod.sp(mod.s,i)*mod.ok[:,None] for i,j in orders};aa={j:(np.sin if mod.sin else np.cos)(mod.q[:,None]*mod.k+j*np.pi/2)*mod.k**j for i,j in orders}
   self.cache.append([(rr[i],aa[j]) for i,j in orders])
 def audit(self,p,ck=2400):
  fp,ap,bp,ep,gp=np.split(p,np.cumsum(self.sizes)[:-1]);pars=np.stack([np.einsum('ik,ik->i',w@pp.reshape(a.shape[1],w.shape[1]).T,a) for group,pp in zip(self.cache,(fp,ap,bp)) for w,a in group]);e0=[];k0=[];r0=[];j0=[]
  for i in range(0,len(self.i),ck):
   z=slice(i,i+ck);v=self.v[z]+pars[6,z];mask=(v<=.97)&(v>=0);E=self.goal(np.clip(v,0,.97))*mask[:,None];I,T,K,R,j=self.local(pars[:,z],self.X[:,z],self.W[z],self.v[z],self.A[z],self.R[z],1+E@ep,1+E@gp);dd=T[:,0,0]*T[:,1,1]-T[:,1,0]**2;D=I-T;tr=(T[:,0,0]*D[:,1,1]+T[:,1,1]*D[:,0,0]-2*T[:,0,1]*D[:,0,1])/dd;det=(D[:,0,0]*D[:,1,1]-D[:,0,1]**2)/dd;e0.append(abs(tr)/2+np.sqrt(np.maximum(0,tr*tr/4-det)));k0.append(np.max(abs(K),axis=1));r0.append(R);j0.append(j)
  e,k,r,jac=map(np.concatenate,(e0,k0,r0,j0));i=int(e.argmax());return e,k,r,dict(peak=float(e.max()),rms=float(np.mean(e**2)**.5),D=float(2*r.max()),C=float(k.max()),CD=float(2*r.max()*k.max()),jac=float(jac.min()),loc=[float(self.t[self.i[i]]),float(self.u[self.j[i]])])

def select(x,g,n,group=12):
 ids=list(np.argpartition(x,-min(len(x),n))[-min(len(x),n):]);z=x.reshape(len(g.t),len(g.u))
 for a in np.array_split(np.arange(len(g.t)),group):
  for b in np.array_split(np.arange(len(g.u)),8):
   i,j=np.unravel_index(np.argmax(z[np.ix_(a,b)]),(len(a),len(b)));ids.append(int(a[i]*len(g.u)+b[j]))
 return np.unique(ids)
def step(g,p,trust,waves,cd,rreg):
 er,k,r,base=g.audit(p);im=select(er,g,180);ic=select(k,g,75);ir=select(r,g,30);scale=np.r_[np.full(g.sizes[0],trust),np.full(g.sizes[1],trust*.75),np.full(g.sizes[2],trust*1.5),np.full(2*g.ng,trust*4)];S=sparse.diags(scale);n=g.n;ep=base['peak'];rad=base['D']/2;cur=cd/(2*rad);dr=.004;eye=sparse.eye(n,format='csr')
 for i in range(waves):
  ids=np.unique(np.r_[im,ic,ir]);tot=[];ks=[];rv=[];columns=[[] for _ in range(6)]
  for a in np.array_split(ids,max(1,len(ids)//230)):
   G,K,R,J=g.values(p,a,True);tot.append(G);ks.append(K);rv.append(R)
   for c,j in zip(columns,J):c.append(j)
  G=np.concatenate(tot);K=np.concatenate(ks);R=np.concatenate(rv);J=[sparse.vstack(c,format='csr')@S for c in columns];gi,ci,ri=[np.searchsorted(ids,x) for x in (im,ic,ir)];A=[];b=[]
  def row(j,x,y,v=0):
   c=lambda w:sparse.csr_matrix(np.broadcast_to(w,(j.shape[0],))[:,None]);A.append(sparse.hstack((j,c(x),c(v)),format='csr'));b.append(np.broadcast_to(y,(j.shape[0],)))
  row(eye,0,1);row(-eye,0,1)
  for angle in (0.,np.pi/2,np.pi/4,3*np.pi/4):
   eigvec=np.linalg.eigh(G[gi])[1][:,:,0];angle=angle+np.arctan2(eigvec[:,1],eigvec[:,0]);a,b0=np.cos(angle),np.sin(angle);M0=(J[0][gi].multiply((a*a)[:,None])+J[1][gi].multiply((2*a*b0)[:,None])+J[2][gi].multiply((b0*b0)[:,None]))/ep;err=(a*a*G[gi,0,0]+2*a*b0*G[gi,0,1]+b0*b0*G[gi,1,1])/ep
   for sg in (1.,-1.):row(sg*M0,-1,-sg*err)
  for j in (0,1):
   for sg in (1.,-1.):row(sg*J[3+j][ci],0,cur-sg*K[ci,j],cur/rad*dr)
  row(J[5][ri],0,rad-R[ri],-dr);row(sparse.csr_matrix((2,n)),0,1,np.array([1.,-1.]))
  d=np.r_[np.zeros(n),1.,0.,np.full(n,rreg/n)];M=sparse.vstack(A,format='csr');eye=sparse.eye(n,format='csr');Z=sparse.csr_matrix((n,2));M=sparse.vstack((sparse.hstack((M,sparse.csr_matrix((M.shape[0],n)))),sparse.hstack((eye,Z,-eye)),sparse.hstack((-eye,Z,-eye))),format='csr');print('linear_program',i,M.shape,M.nnz,flush=True);sol=linprog(d,A_ub=M,b_ub=np.r_[np.concatenate(b),np.zeros(2*n)],bounds=(None,None),method='highs-ds',options={'time_limit':45,'threads':1,'parallel':False})
  if not sol.success:return None,None,sol.message
  x=sol.x;delta=x[:n]*scale;ee,kk,rr,met=g.audit(p+delta);goal=x[n]*ep;limr=rad+dr*x[n+1];limk=cd/(2*limr);new=[]
  for current,arr,bound,count in ((im,ee,goal+5e-6,200),(ic,kk,limk+1e-4,100),(ir,rr,limr+1e-6,50)):
   j=select(arr,g,count);new.append(np.union1d(current,j[arr[j]>bound]))
  ct=sum(map(len,new))-len(im)-len(ic)-len(ir);im,ic,ir=new
  if ct==0:break
 return delta,goal,[i+1,len(im),len(ic),met]
def main():
 a=argparse.ArgumentParser();a.add_argument('train');a.add_argument('test');a.add_argument('profile');a.add_argument('--nr',type=int,default=17);a.add_argument('--ng',type=int,default=16);a.add_argument('--shape',type=int,default=5);a.add_argument('--chart',type=int,default=7);a.add_argument('--T',type=int,default=1);a.add_argument('--Q',type=int,default=1);a.add_argument('--testT',type=int,default=1);a.add_argument('--testQ',type=int,default=1);a.add_argument('--trust',type=float,default=.00014);a.add_argument('--cd',type=float,default=10.00015);a.add_argument('--ridge',type=float,default=.0008);a.add_argument('--waves',type=int,default=3);a.add_argument('--steps',type=int,default=4);a.add_argument('--prior');a.add_argument('--out',default='full.npz');o=a.parse_args();sh=(o.nr,o.ng,o.shape,o.chart);g=FastFamily(o.train,o.profile,*sh,o.T,o.Q);h=FastFamily(o.test,o.profile,*sh,o.testT,o.testQ);p=np.load(o.prior)['p'] if o.prior else np.zeros(g.n);rows=[];base=h.audit(p)[-1];base['peak']=max(base['peak'],g.audit(p)[-1]['peak']);t=o.trust;print('base',base,flush=True)
 for i in range(o.steps):
  d,goal,r=step(g,p,t,o.waves,o.cd,o.ridge);print('proposal',i,goal,r,flush=True)
  if d is None:t/=2;continue
  ans=[]
  for al in (1,.68,.4,.22,.1,.045,.018,.007,0):
   m=h.audit(p+al*d)[-1];m0=g.audit(p+al*d)[-1];m['peak']=max(m['peak'],m0['peak']);m['CD']=max(m['CD'],m0['CD']);merit=m['peak']+.4*max(0,m['CD']-max(o.cd,base['CD']));ans.append((merit,al,m))
  _,al,base=min(ans,key=lambda z:z[0]);p+=al*d;t=min(3*o.trust,t*(1.25 if al>.35 else .72));rows.append(dict(frac=al,goal=goal,obs=base,exchange=r));print('accepted',i,al,base,flush=True);np.savez_compressed(o.out,p=p,design=sh,audit=json.dumps(rows))
if __name__=='__main__':main()

