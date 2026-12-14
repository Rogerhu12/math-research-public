"""Solve the actual thick initial sphere against one fixed repaired middle.

The input initial position includes the certified .299-reach displacement.
The target is the induced metric of the original physical clock 71 plus
one specified 594e-9 displacement, not a pointwise matrix average.
The first solve is a static numerical construction, not a whole motion.
"""
import resource,time,sys,json,hashlib
import r940_separate_the_full_frozen_covariant_second_form_on_the_linearized_unit_circle as covariant
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.sparse import csr_matrix,diags,hstack,vstack,kron,eye
import r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates as original
import r940_the_initial_physical_displacement_and_both_angular_halves_after_all_74_75_ppm_updates as improved_initial
actual_initial_extra=None
from r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates import Files,Domain,basis,dot,cross,factor

def angular(phi,n,signs):
 scale=2*n/np.pi;t=phi*scale;out=[np.zeros((len(t),n+1)) for i in range(3)]
 for k in range(-2,n+3):
  d=t-k;a=abs(d);sg=np.sign(d);b=np.maximum(2-a,0.)
  val=np.where(a<=1,2./3.-d*d+.5*a**3,b**3/6)
  der=np.where(a<=1,-2*d+1.5*d*a,-.5*sg*b*b)*scale
  dd=np.where(a<=1,-2+3*a,b)*scale**2
  j=k;factor=1
  if j<0:j=-j;factor*=signs[0]
  if j>n:j=2*n-j;factor*=signs[1]
  if (j==0 and signs[0]<0) or (j==n and signs[1]<0):continue
  for ar,v in zip(out,(val,der,dd)):ar[:,j]+=factor*v
 good=np.any(abs(out[0])+abs(out[1])+abs(out[2])>1.e-13,axis=0)
 return [csr_matrix(v[:,good]) for v in out]

def mul(A,v):return A.multiply(np.asarray(v).ravel()[:,None]).tocsr()
def smooth_cut(v,lo,hi):
 u=np.clip((v-lo)/(hi-lo),0.,1.);h=hi-lo
 return 1-u**3*(10-15*u+6*u*u),-30*u*u*(1-u)**2/h,-60*u*(1-u)*(1-2*u)/h**2

def waist_columns(D,m):
 vv=D.N.v[:,None];W=D.lam;L=D.N.L;ph=D.N.phi;nc=len(ph)
 c,dc,dd=smooth_cut(vv,.075,.30);N=len(vv)*len(ph)
 comb=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2));result=[]
 for comp,signs in enumerate(((1,-1),(-1,1),(1,1))):
  angles=angular(ph,m,signs)
  if comp==0:q,dq,ddq=np.sin(ph)**2,np.sin(2*ph),2*np.cos(2*ph);q[0]=0.
  else:q,dq,ddq=np.cos(ph)**2,-np.sin(2*ph),-2*np.cos(2*ph);q[-1]=0.
  E,F,H=angles;b0=[mul(E,q),mul(F,q)+mul(E,dq),mul(H,q)+mul(F,2*dq)+mul(E,ddq)]
  fields=[]
  for p in ((0,2) if comp<2 else (1,)):
   v0=vv**p/.3**p;v1=p*vv**(p-1)/.3**p if p else 0.*vv
   v2=p*(p-1)*vv**(p-2)/.3**p if p>1 else 0.*vv
   R=[v0*c,v1*c+v0*dc,v2*c+2*v1*dc+v0*dd]
   az=b0 if p==0 else angles
   fields.append([mul(kron(csr_matrix(R[a]),az[b],format='csr'),np.repeat((1/(L**a*W**b)).ravel(),nc)) for a,b in comb])
  result.append([hstack([s[i] for s in fields],format='csr') for i in range(6)])
 return result

def maxabs(A):
 return float(np.max(abs(A.data))) if hasattr(A,'data') and A.nnz else 0.


def profile(x,w):
 u=x/w
 t=np.maximum(0.,1.-u**2)
 return t**4,-8.*u*t**3/w,8.*(7.*u**2-1.)*t**2/(w*w)

def patch(P):
 v,p,L,M=P.T
 a,b,c=profile(v-.07319,.00276)
 X=np.zeros((len(v),6,3))
 for flip in (0,1):
  z=-p if flip else p-np.pi/2
  f,g,h=profile(z,np.pi/480.)
  D=np.stack([.67*.1916496287*z,np.full_like(z,-.9795842459),np.full_like(z,.2010340898)],axis=1)
  D1=np.array([.67*.1916496287,0.,0.])
  if flip:
   D=D[:,[1,0,2]]
   D1=D1[[1,0,2]]
   g=-g
   D1=-D1
  K=lambda t:t[:,None]*D
  J=lambda t:t[:,None]*D1
  X+=np.stack([K(a*f),K(b*f/L),K(a*g/M)+J(a*f/M),
     K(c*f/(L*L)),K(b*g/(L*M))+J(b*f/(L*M)),K(a*h/(M*M))+2.*J(a*g/(M*M))],axis=1)
 return 594.e-9*X


def middle_patch(D):
 v,p,L,M=np.broadcast_arrays(D.N.v[:,None],D.N.phi[None,:],D.N.L,D.lam)
 P=np.column_stack((v.ravel(),p.ravel(),L.ravel(),np.where(M.ravel()==0.,1.,M.ravel())))
 return patch(P).transpose(1,2,0).reshape((6,3)+v.shape)

def actual_initial(D,old,plan,x):
 G=basis(D,old,False)
 first=np.asarray(next(iter(original.corrected(D,G,plan,x,2)))[2])
 first+=improved_initial.evaluate(actual_initial_extra,D.N.v[:,None],D.N.phi[None,:],D.N.L,D.lam)
 return first

def fixed_actual_middle(D,old,plan,x,repairs):
 G=basis(D,old,False);count=0;last=None
 for _,_,Y,_ in original.corrected(D,G,plan,x,2):last=Y;count+=1
 assert count==143
 target=last+middle_patch(D);U,V=target[1:3]
 a,b,c=dot(U,U),dot(U,V),dot(V,V);det=a*c-b*b
 assert det.min()>0
 r=1/np.sqrt(a);s=-b/np.sqrt(a*det);z=np.sqrt(a/det)
 print("FIXED_ACTUAL_TARGET",json.dumps(dict(physical_clock=71,normal_change=594.e-9,
  min_determinant=float(det.min()),initial_extra_sha256='010f8716d8e63694a14cad2042855ec50c8aded259cdf73b7b29f93761cc9ccf',
  target="Gram of the original true physical middle plus the fixed two-patch displacement")),flush=True)
 return r,s,z

class Shape:
 def __init__(self,setup,old,move,plan,x,repairs,az,rad,waist,metric_maps=True):
  self.D=Domain(setup,setup.sites,az,rad);self.nr=len(self.D.N.v);self.nt=len(self.D.N.phi);self.N=self.nr*self.nt
  self.base=actual_initial(self.D,old,plan,x)
  self.target=fixed_actual_middle(self.D,old,plan,x,repairs)
  G=basis(self.D,move,True);extra=waist_columns(self.D,waist)
  widths=[e[0].shape[1] for e in extra]
  self.M=[]
  for d in range(6):
   row=[]
   for c in range(3):
    row.append(hstack([G.maps[d][c]]+[extra[j][d] if c==j else csr_matrix((self.N,widths[j])) for j in range(3)],format='csr'))
   self.M.append(row)
  self.n=self.M[0][0].shape[1];self.move=move
  self.mark=vstack([self.M[0][0][0],self.M[0][1][self.nt-1]],format='csr')
  w=np.ones(self.nt)/(self.nt-1);w[[0,-1]]*=.5
  self.w=w;self.mean=kron(eye(self.nr,format='csr'),csr_matrix(w[None,:]),format='csr')
  self.rep=kron(eye(self.nr,format='csr'),csr_matrix(np.ones((self.nt,1))),format='csr')
  r,s,z=self.target
  if metric_maps:
   self.T1=[mul(P,r) for P in self.M[1]]
   self.T2=[mul(P,s)+mul(Q,z) for P,Q in zip(self.M[1],self.M[2])]
  self.reg=None
  print("FIXED_INITIAL_SPACE",json.dumps(dict(az=az,rad=rad,radial=self.nr,unknowns=self.n,memory=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)),flush=True)
 def apply(self,z):
  return np.asarray([[(P@z).reshape(self.nr,self.nt) for P in row] for row in self.M])
 def matrix(self,ids,rows):
  idx=ids[0]*self.nt+ids[1];out=csr_matrix((len(idx),self.n))
  for d,W in rows.items():
   for c in range(3):out+=self.M[d][c][idx].multiply(np.asarray(W[c])[:,None])
  return out.tocsr()
 def regularizer(self):
  if self.reg is None:
   H=eye(self.n,format='csr')*1.e-10
   for d,w in enumerate((1.e-4,1.,1.,1.e-4,2.e-4,1.e-4)):
    for P in self.M[d]:H+=w*(P.T@P)/self.N
   self.reg=H.tocsc()
  return self.reg

def compact_rows(A):
 ind=np.argsort(-abs(A),axis=1)[:,:4]
 values=np.take_along_axis(A,ind,axis=1)
 assert np.max(abs(np.sum(A*A,axis=1)-np.sum(values*values,axis=1)))<1.e-8*(1+float(np.max(A*A)))
 return ind,values

def paired_tensor(U,V,i,j):
 si,x=compact_rows(U);sj,y=compact_rows(V);n=len(i)
 index=(si[i,:,None]*V.shape[1]+sj[j,None,:]).reshape(-1)
 val=(x[i,:,None]*y[j,None,:]).reshape(-1)
 out=csr_matrix((val,index,np.arange(0,16*n+1,16)),shape=(n,U.shape[1]*V.shape[1]))
 out.eliminate_zeros();return out

def waist_factorization(D,m):
 vv=D.N.v;W=D.lam.ravel();L=D.N.L;ph=D.N.phi
 c,dc,dd=smooth_cut(vv,.075,.30);comb=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2));result=[]
 for comp,signs in enumerate(((1,-1),(-1,1),(1,1))):
  angles=angular(ph,m,signs)
  if comp==0:q,dq,ddq=np.sin(ph)**2,np.sin(2*ph),2*np.cos(2*ph);q[0]=0.
  else:q,dq,ddq=np.cos(ph)**2,-np.sin(2*ph),-2*np.cos(2*ph);q[-1]=0.
  E,F,H=angles;b0=[mul(E,q),mul(F,q)+mul(E,dq),mul(H,q)+mul(F,2*dq)+mul(E,ddq)]
  fields=[]
  for p in ((0,2) if comp<2 else (1,)):
   v0=vv**p/.3**p;v1=p*vv**(p-1)/.3**p if p else 0.*vv
   v2=p*(p-1)*vv**(p-2)/.3**p if p>1 else 0.*vv
   R=[v0*c,v1*c+v0*dc,v2*c+2*v1*dc+v0*dd];az=b0 if p==0 else angles
   fields.append([(R[a]/(L**a*W**b),az[b]) for a,b in comb])
  result.append(fields)
 return result

class SeparableShape:
 def __init__(self,setup,old,move,plan,x,repairs,az,rad,waist,metric_maps=False,existing=None):
  self.D=existing.D if existing is not None else Domain(setup,setup.sites,az,rad)
  self.nr=len(self.D.N.v);self.nt=len(self.D.N.phi);self.N=self.nr*self.nt;self.move=move
  self.base=existing.base if existing is not None else actual_initial(self.D,old,plan,x)
  self.target=existing.target if existing is not None else fixed_actual_middle(self.D,old,plan,x,repairs)
  self.G=basis(self.D,move,False);self.prefix=self.G.maps[0][0][2].shape[1]+3
  self.extra=waist_factorization(self.D,waist)
  self.widths=[sum(field[0][1].shape[1] for field in fields) for fields in self.extra]
  self.n=self.prefix+sum(self.widths);self.cache={}
  if existing is None:
   self.D.base.clear();self.D.older.clear();self.D.maps=[];self.D.test.base=[];self.D.test.maps=[]
   self.G.X=None;self.G.mult=None
  print("FIXED_SEPARABLE_SPACE",json.dumps(dict(radial=self.nr,angular=self.nt,unknowns=self.n,
   memory=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)),flush=True)
 def apply(self,z):
  out=self.G.apply(z[:self.prefix]);offset=self.prefix
  for c,fields in enumerate(self.extra):
   for field in fields:
    width=field[0][1].shape[1];a=z[offset:offset+width]
    for d,(R,A) in enumerate(field):out[d,c]+=R[:,None]*(A@a)[None,:]
    offset+=width
  assert offset==len(z);return out
 def maps_at(self,ids):
  i,j=ids;i=np.asarray(i).ravel();j=np.asarray(j).ravel()
  key=(i.tobytes(),j.tobytes())
  if key in self.cache:return self.cache[key]
  n=len(i);allmaps=[]
  for d,row in enumerate(self.G.maps):
   U,V,_=row[0];B=paired_tensor(U,V,i,j);cur=[]
   extra=[hstack([mul(A[j],R[i]) for R,A in [field[d] for field in fields]],format='csr') for fields in self.extra]
   tail=self.G.pol[d,i,j]
   for c,(_,_,P) in enumerate(row):
    base=hstack([B@P,csr_matrix(tail) if c==2 else csr_matrix((n,3))],format='csr')
    cur.append(hstack([base]+[extra[a] if a==c else csr_matrix((n,self.widths[a])) for a in range(3)],format='csr'))
   allmaps.append(cur)
  self.cache[key]=allmaps
  return allmaps
 def matrix(self,ids,rows):
  maps=self.maps_at(ids);out=csr_matrix((len(ids[0]),self.n))
  for d,W in rows.items():
   for c in range(3):out+=mul(maps[d][c],W[c])
  return out.tocsr()
 def tangent_at(self,ids):
  i,j=ids;maps=self.maps_at(ids);r,s,z=[t[i,j] for t in self.target]
  return [mul(P,r) for P in maps[1]],[mul(P,s)+mul(Q,z) for P,Q in zip(maps[1],maps[2])]
 def clear_cache(self):self.cache.clear()

def verify_separable(S,z,setup,old,move,plan,x,repairs,cfg):
 V=SeparableShape(setup,old,move,plan,x,repairs,cfg['work_az'],cfg['work_rad'],cfg['waist'],existing=S)
 rng=np.random.default_rng(1984);u=rng.normal(size=S.n)*1.e-7
 errors=np.max(abs(V.apply(z)-S.apply(z)),axis=(1,2,3))
 random_error=np.max(abs(V.apply(u)-S.apply(u)),axis=(1,2,3))
 i=rng.integers(0,S.nr,73);j=rng.integers(0,S.nt,73)
 M=V.maps_at((i,j));true=S.apply(u)[:,:,i,j]
 sampled=np.asarray([[P@u for P in row] for row in M])
 sample_error=np.max(abs(sampled-true),axis=(1,2))
 report=dict(saved_six_jet_errors=errors.tolist(),random_six_jet_errors=random_error.tolist(),paired_matrix_errors=sample_error.tolist())
 print("FIXED_SEPARABLE_CHECK",json.dumps(report),flush=True)
 assert max(np.max(errors),np.max(random_error),np.max(sample_error))<2.e-9
 return report


def metric(S,Y,full=False):
 r,s,z=S.target
 U=r*Y[1];V=s*Y[1]+z*Y[2]
 a=dot(U,U)-1.;b=dot(U,V);c=dot(V,V)-1.
 err=.5*abs(a+c)+np.sqrt(.25*(a-c)**2+b*b)
 residual=np.r_[a.ravel(),(np.sqrt(2)*b).ravel(),c.ravel()]
 idx=np.unravel_index(np.argmax(err),err.shape)
 stats=dict(peak=float(err[idx]),rms=float(np.sqrt(np.mean(residual**2))),site=[float(S.D.N.v[idx[0]]),float(S.D.N.phi[idx[1]])])
 return (residual,stats,(U,V,err)) if full else (residual,stats)

def combined_residual(S,Y,F,Yf):
 r=metric(S,Y)[0].reshape(3,S.N)
 if len(S.extra_indices):
  rf=metric(F,Yf)[0].reshape(3,F.N)[:,S.extra_indices]
  r=np.concatenate((r,rf),axis=1)
 return r.ravel()

def assembly(S,Y,F,Yf):
 r,stats,(U,V,err)=metric(S,Y,True)
 rf,fstats,(Uf,Vf,ef)=metric(F,Yf,True)
 take=selected(ef,S.options.get('exchange_threshold',.94)*min(stats['peak'],fstats['peak']),S.options['exchange_points'])
 added=np.array([],dtype=int) if take is None else take[0]*F.nt+take[1]
 allids=np.unique(np.r_[getattr(S,'extra_indices',np.array([],dtype=int)),added])
 if len(allids)>S.options['maximum_exchange_points']:
  allids=np.sort(allids[np.argsort(-ef.ravel()[allids])[:S.options['maximum_exchange_points']]])
 S.extra_indices=allids
 def blocks(A,U,V,ids=None):
  if isinstance(A,SeparableShape):
   assert ids is not None
   P,Q=A.tangent_at(np.unravel_index(ids,(A.nr,A.nt)))
  else:
   P=A.T1;Q=A.T2
   if ids is not None:P=[a[ids] for a in P];Q=[a[ids] for a in Q]
  if ids is not None:
   U=U.reshape(3,A.N)[:,ids];V=V.reshape(3,A.N)[:,ids]
  AD=sum(mul(P[c],2*U[c]) for c in range(3)).tocsr()
  CD=sum(mul(Q[c],2*V[c]) for c in range(3)).tocsr()
  BD=sum(mul(P[c],V[c])+mul(Q[c],U[c]) for c in range(3)).tocsr()
  return [AD,np.sqrt(2)*BD,CD]
 core=blocks(S,U,V)
 if len(allids):
  extra=blocks(F,Uf,Vf,allids)
  core=[vstack((a,b),format='csr') for a,b in zip(core,extra)]
  r=np.concatenate((r.reshape(3,S.N),rf.reshape(3,F.N)[:,allids]),axis=1).ravel()
 J=vstack(core,format='csr');S.linear_N=S.N+len(allids)
 weight=np.ones(3*S.linear_N);S.linear=J;S.linear_residual=r.copy()
 H=(J.T@J)/S.linear_N;gradient=np.asarray(J.T@r).ravel()/S.linear_N
 print("FIXED_INITIAL_EXCHANGED_POINTS",json.dumps(dict(points=len(allids),training=S.linear_N,
  work=stats['peak'],dense=fstats['peak'],combined=spectral_peak(r,S.linear_N))),flush=True)
 return H.tocsc(),gradient,r,weight,(J,csr_matrix((3*S.linear_N,0)),csr_matrix((0,S.n))),stats

def geom(Y,cfg):
 P,U,V,UU,UV,VV=Y;a=dot(U,U);b=dot(U,V);c=dot(V,V);det=a*c-b*b
 if np.any(det<=0):raise ValueError("nonimmersed position")
 n=cross(V,U)/np.sqrt(det)
 R=cfg['reach'];A=-R*dot(n,UU);B=-R*dot(n,UV);C=-R*dot(n,VV)
 h=A/a;k=(B-b*A/a)/np.sqrt(det);l=(a*C-2*b*B+b*b*A/a)/det
 mid=(h+l)/2;gap=np.sqrt(((h-l)/2)**2+k*k)
 top=mid+gap;bottom=mid-gap;theta=.5*np.arctan2(2*k,h-l)
 L=np.asarray(cfg['support_matrix'])[:,None,None]
 support=dot(n,L*P)-R*dot(n,L*n)
 radius=np.sqrt(dot(P,P))
 stats=dict(focus=float(np.maximum(top,-bottom).max()),support=float(support.min()),
  radius=float(radius.max()),min_determinant=float(det.min()),
  chord=float(P[0,0,0]-P[1,0,-1]),focus_index=list(map(int,np.unravel_index(np.argmax(np.maximum(top,-bottom)),top.shape))))
 return dict(a=a,b=b,c=c,det=det,n=n,top=top,bottom=bottom,theta=theta,
  support=support,radius=radius,stats=stats)

def selected(values,threshold,limit):
 ids=np.flatnonzero(values.ravel()>threshold)
 if len(ids)==0:return None
 ids=ids[np.argsort(-values.ravel()[ids])]
 i,j=np.unravel_index(ids,values.shape)
 group=(i//2)*(values.shape[1]//2+1)+j//2
 take=np.sort(np.unique(group,return_index=True)[1])[:limit]
 return i[take],j[take]

def constraints(S,Y,cfg):
 g=geom(Y,cfg);R=cfg['reach'];P,U,V,UU,UV,VV=Y
 rows=[];bounds=[];kinds=[];hits=[];n=g['n'];a=g['a'];b=g['b'];c=g['c'];det=g['det']
 for kind,sign,key in ((0,1.,'top'),(1,-1.,'bottom')):
  value=sign*g[key];ids=selected(value,cfg['focus_cap']-.02,300)
  if ids is None:continue
  i,j=ids;theta=g['theta'][ids]+(np.pi/2 if sign<0 else 0)
  aa=a[ids];bb=b[ids];cc=c[ids];dd=det[ids]
  y=np.sin(theta)*np.sqrt(aa/dd);x=(np.cos(theta)-np.sin(theta)*bb/np.sqrt(dd))/np.sqrt(aa)
  z=x*x*UU[:,i,j]+2*x*y*UV[:,i,j]+y*y*VV[:,i,j]
  normal=n[:,i,j];e=U[:,i,j];f=V[:,i,j]
  ss=dot(e,z);tt=dot(f,z);d1=(cc*ss-bb*tt)/dd;d2=(aa*tt-bb*ss)/dd
  tangent=x*e+y*f;cur=g[key][ids]
  rr={1:sign*(R*d1*normal-2*x*cur*tangent),2:sign*(R*d2*normal-2*y*cur*tangent),
      3:-sign*R*x*x*normal,4:-2*sign*R*x*y*normal,5:-sign*R*y*y*normal}
  rows.append(S.matrix(ids,rr));bounds.append(cfg['focus_cap']-value[ids]);kinds.append(kind);hits.append(ids)
 value=-g['support']/R;cap=-cfg['support_floor']/R;ids=selected(value,cap-.05,240)
 if ids is not None:
  i,j=ids;nn=n[:,i,j];L=np.asarray(cfg['support_matrix'])[:,None];w=L*P[:,i,j]-2*R*L*nn
  ee=dot(U[:,i,j],w);ff=dot(V[:,i,j],w)
  aa=(c[ids]*ee-b[ids]*ff)/det[ids];bb=(a[ids]*ff-b[ids]*ee)/det[ids]
  rows.append(S.matrix(ids,{0:-L*nn/R,1:aa*nn/R,2:bb*nn/R}));bounds.append(cap-value[ids]);kinds.append(2);hits.append(ids)
 value=g['radius']/cfg['radius_cap'];ids=selected(value,.999,120)
 if ids is not None:
  i,j=ids
  rows.append(S.matrix(ids,{0:P[:,i,j]/g['radius'][ids]/cfg['radius_cap']}));bounds.append(1-value[ids]);kinds.append(3);hits.append(ids)
 A=vstack(rows,format='csr') if rows else csr_matrix((0,S.n))
 rhs=np.concatenate(bounds) if bounds else np.empty(0)
 return A,rhs,(kinds,hits),g

def selected_values(g,desc,cfg):
 out=[]
 for kind,ids in zip(*desc):
  field=(g['top'] if kind==0 else -g['bottom'] if kind==1 else -g['support']/cfg['reach'] if kind==2 else g['radius']/cfg['radius_cap'])
  out.append(field[ids])
 return np.concatenate(out) if out else np.empty(0)


def scaled_solve(H,reg,mu):
 for trial in range(7):
  actual=mu*10.**trial
  A=(H+actual*reg).tocsc()
  scale=1/np.sqrt(np.maximum(A.diagonal(),1.e-18))
  T=diags(scale,format='csc')
  A=(T@A@T+1.e-12*eye(A.shape[0],format='csc')).tocsc()
  try:solve=factor(A)
  except Exception as e:
   print("FIXED_INITIAL_FACTOR_RETRY",json.dumps(dict(mu=actual,error=str(e))),flush=True)
   continue
  def inv(rhs):
   rhs=np.asarray(rhs);b=rhs*scale if rhs.ndim==1 else rhs*scale[:,None]
   ans=np.asarray(solve(b)).reshape(rhs.shape)
   return ans*scale if rhs.ndim==1 else ans*scale[:,None]
  return inv,actual
 raise RuntimeError("regularized normal factorization failed")

def spectral_peak(r,N):
 a,b,c=r.reshape(3,N);b=b/np.sqrt(2)
 return float(np.max(.5*abs(a+c)+np.sqrt(.25*(a-c)**2+b*b)))

def spectral_projection(r,N,tol):
 a,b,c=r.reshape(3,N);b=b/np.sqrt(2);mean=.5*(a+c);dif=.5*(a-c);rad=np.hypot(dif,b)
 hi=np.clip(mean+rad,-tol,tol);lo=np.clip(mean-rad,-tol,tol)
 newmean=.5*(hi+lo);newrad=.5*(hi-lo)
 scale=np.divide(newrad,rad,out=np.zeros_like(rad),where=rad>0)
 return np.r_[newmean+scale*dif,np.sqrt(2)*scale*b,newmean-scale*dif]

def positive_linear_form(X,Y):
 a=dot(X[1],X[1]);b=dot(X[1],X[2]);c=dot(X[2],X[2])
 l=2*dot(X[1],Y[1])-a;m=dot(X[1],Y[2])+dot(X[2],Y[1])-b;n=2*dot(X[2],Y[2])-c
 return bool(np.all(l>1.e-10*a) and np.all(l*n-m*m>1.e-10*(a*c-b*b)))

def full_cone_price(F,X,Y,cfg):
 if not positive_linear_form(X,Y):return float('inf')
 cut=cfg['focus_cap']-.005
 out=covariant.evaluate(F.cone_kernel,X,Y,radius=cfg['reach'],cut=cut)
 return max(cut,float(out[...,0].max()))

def cone_rows(F,X,cfg,candidate=None):
 g=geom(X,cfg);requests=[]
 if candidate is None:
  for sign,key in ((1.,'top'),(-1.,'bottom')):
   ids=selected(sign*g[key],cfg['focus_cap']-.035,cfg['cone_initial_sites'])
   if ids is None:continue
   aa=g['a'][ids];bb=g['b'][ids];dd=g['det'][ids]
   theta=g['theta'][ids]+(np.pi/2 if sign<0 else 0.)
   y=np.sin(theta)*np.sqrt(aa/dd);x=(np.cos(theta)-np.sin(theta)*bb/np.sqrt(dd))/np.sqrt(aa)
   requests.append((ids,x,y))
 else:
  if not positive_linear_form(X,candidate):return []
  out=covariant.evaluate(F.cone_kernel,X,candidate,radius=cfg['reach'],cut=cfg['focus_cap']-.002)
  ids=selected(out[...,0],cfg['focus_cap']-.0001,cfg['cone_exchange_sites'])
  if ids is not None:requests.append((ids,out[ids][:,1],out[ids][:,2]))
 groups=[]
 for (i,j),x,y in requests:
  U=X[1][:,i,j];V=X[2][:,i,j]
  Z=x*x*X[3][:,i,j]+2*x*y*X[4][:,i,j]+y*y*X[5][:,i,j]
  a,b,c,det=[g[t][i,j] for t in ('a','b','c','det')]
  s=dot(U,Z);t=dot(V,Z);d1=(c*s-b*t)/det;d2=(a*t-b*s)/det
  T=x*U+y*V;normal=Z-d1*U-d2*V
  maps=F.maps_at((i,j));scalar=F.matrix((i,j),{1:2*x*T,2:2*y*T});factor=cfg['reach']/cfg['linear_focus_cap']
  vector=[factor*(mul(maps[3][h],x*x)+mul(maps[4][h],2*x*y)+mul(maps[5][h],y*y)-mul(maps[1][h],d1)-mul(maps[2][h],d2)) for h in range(3)]
  B=vstack([scalar]+vector,format='csr');f=np.r_[dot(T,T),factor*normal.ravel()]
  assert len(f)==4*len(i)
  groups.append((B,f,len(i)))
 return groups

def project_lorentz(v,n):
 q=v.reshape(4,n);t=q[0];z=q[1:];r=np.linalg.norm(z,axis=0)
 s=np.maximum(0.,.5*(t+r));inside=r<=t
 s[inside]=t[inside]
 factor=np.divide(s,r,out=np.zeros_like(s),where=r>0);factor[inside]=1.
 return np.r_[s,(z*factor).ravel()]

def direction(S,H,gradient,A,rhs,mu):
 J=S.linear;r=S.linear_residual;cfg=S.options;weights=S.geometric_weights
 pieces=[A.multiply(weights[:,None]).tocsr()];offsets=[-weights*rhs]
 sizes=[len(rhs)];cw=cfg['curvature_weight']
 for B,f,n in S.cones:
  pieces.append(cw*B);offsets.append(cw*f);sizes.append(4*n)
 K=vstack(pieces,format='csr');b=np.concatenate(offsets);f=np.r_[r,b];m=len(r)
 inverse,used=scaled_solve(H+(K.T@K)/S.linear_N,S.regularizer(),mu)
 mark=S.mark.toarray();mark[abs(mark)<1.e-12]=0.
 if np.max(abs(mark))>0:
  Zm=inverse(mark.T);small=np.linalg.pinv(mark@Zm,rcond=1.e-12)
  def inv(b):
   d=inverse(b);return d-Zm@(small@(mark@d))
 else:inv=inverse
 def project_geometry(v):
  projected=[np.minimum(v[:sizes[0]],0.)];offset=sizes[0]
  for _,_,n in S.cones:
   projected.append(project_lorentz(v[offset:offset+4*n],n));offset+=4*n
  return np.concatenate(projected)
 def violations(v,d):
  raw=float(np.max(A@d-rhs)) if len(rhs) else -1.
  weighted=float(np.max(np.maximum(v[:sizes[0]],0.))) if sizes[0] else 0.
  offset=sizes[0]
  for _,_,n in S.cones:
   q=v[offset:offset+4*n].reshape(4,n);violation=float(np.max(np.linalg.norm(q[1:],axis=0)-q[0]))
   raw=max(raw,violation/cw);weighted=max(weighted,violation);offset+=4*n
  return raw,weighted
 best=np.zeros(S.n);peak0=spectral_peak(r,S.linear_N);history=[];last=None;count=0
 bestcost=float('inf')
 fractions=[cfg['guide_phase_limit']/max(peak0,1.e-30)] if getattr(S,'guide_phase',False) else cfg['goal_fractions']
 for fraction in fractions:
  goal=max(.2*cfg['target'],fraction*peak0);y=f.copy()
  for it in range(cfg['inner_iterations']):
   d=inv((J.T@(y[:m]-r)+K.T@(y[m:]-b))/S.linear_N)
   actual=np.r_[r+J@d,b+K@d];reflected=2*actual-y
   projected=np.r_[spectral_projection(reflected[:m],S.linear_N,goal),project_geometry(reflected[m:])]
   y+=1.55*(projected-actual);count+=1
   if it%20==0 or it+1==cfg['inner_iterations']:
    peak=spectral_peak(actual[:m],S.linear_N);raw,weighted=violations(actual[m:],d)
    score=max(peak,goal+weighted)
    if score<bestcost:bestcost=score;best=d.copy();last=(fraction,it)
    history.append(dict(fraction=fraction,iteration=it,peak=peak,geometry_violation=raw,weighted_violation=weighted))
    if peak<goal*1.0005 and raw<1.e-9:break
  if bestcost<.985*peak0:break
 violation,weighted=violations(b+K@best,best)
 print("FIXED_CONE_PROJECTION",json.dumps(dict(mu=used,selected=last,history=history)),flush=True)
 return best,dict(mu=used,active=len(rhs),cone_directions=sum(n for _,_,n in S.cones),projection_iterations=count,
  selected=last,linear_peak=spectral_peak(r+J@best,S.linear_N),linear_violation=violation,
  mark=float(np.max(abs(mark@best))))

def verify_derivatives(S,Y,F,Yf,H,gradient,r,weight,parts,A,desc,cfg):
 rng=np.random.default_rng(98147);u=rng.normal(size=S.n)
 dy=S.apply(u);u/=max(1.,float(np.max(abs(dy[1:]))));dy=S.apply(u)
 eps=1.e-6
 df=F.apply(u)
 jp=(combined_residual(S,Y+eps*dy,F,Yf+eps*df)-combined_residual(S,Y-eps*dy,F,Yf-eps*df))/(2*eps)*weight
 J,W,D=parts;jv=np.asarray(J@u+W@(D@u)).ravel()
 den=max(1.e-12,float(np.max(abs(jv))))
 err=float(np.max(abs(jp-jv)))/den
 norm=float(u@(H@u));expected=float(jv@jv)/S.linear_N
 grad=float(u@gradient);expected_grad=float(jv@r)/S.linear_N
 normal_error=abs(norm-expected)/max(1.e-20,abs(expected))
 gradient_error=abs(grad-expected_grad)/max(1.e-20,abs(expected_grad))
 df=F.apply(u)
 fd=(selected_values(geom(Yf+eps*df,cfg),desc,cfg)-selected_values(geom(Yf-eps*df,cfg),desc,cfg))/(2*eps)
 av=np.asarray(A@u).ravel();gerr=float(np.max(abs(fd-av)))/max(1.e-12,float(np.max(abs(av)))) if len(av) else 0.
 rec=dict(metric_relative=err,normal_relative=normal_error,gradient_relative=gradient_error,geometry_relative=gerr,epsilon=eps)
 print("FIXED_INITIAL_DERIVATIVES",json.dumps(rec),flush=True)
 assert err<2.e-5 and normal_error<2.e-6 and gradient_error<2.e-6 and gerr<2.e-4
 return rec

def admissible(S,Y,cfg,det0,marks):
 try:g=geom(Y,cfg)
 except ValueError:return False,{}
 s=g['stats'];mark=np.asarray([Y[0,0,0,0],Y[0,1,0,-1]])
 s['mark_error']=float(np.max(abs(mark-marks)))
 s['relative_determinant']=float(np.min(g['det']/det0))
 good=(s['focus']<=cfg['focus_cap'] and s['support']>=cfg['support_floor'] and
  s['radius']<=cfg['radius_cap'] and s['mark_error']<1.e-8 and s['relative_determinant']>.05)
 return good,s

def prolong_saved_position(S,saved,old,cfg):
 from r940_anisotropic_transfer_windows_for_joint_four_direction_refinement_with_endpoint_witnesses import lift
 previous=json.loads(str(saved['move_basis']));oldcfg=json.loads(str(saved['configuration']))
 assert json.loads(str(saved['old_basis']))==old
 oldwaist=int(oldcfg['waist']);newwaist=int(cfg['waist'])
 raw=saved['z'];G=basis(S.D,previous,True);E=waist_columns(S.D,oldwaist)
 width=G.maps[0][0].shape[1];parts=[lift(np.asarray([raw[:width]]),previous,S.move)[0]]
 source=np.asarray([[(P@raw[:width]).reshape(S.nr,S.nt) for P in row] for row in G.maps])
 offset=width;checks=[]
 phi=np.linspace(0.,np.pi/2,4*max(oldwaist,newwaist)+1)
 for c,signs in enumerate(((1,-1),(-1,1),(1,1))):
  before=angular(phi,oldwaist,signs);after=angular(phi,newwaist,signs)
  T=np.linalg.lstsq(after[0].toarray(),before[0].toarray(),rcond=1.e-13)[0]
  checks.append([float(np.max(abs(after[d]@T-before[d].toarray()))) for d in range(3)])
  blocks=2 if c<2 else 1;n=before[0].shape[1]
  assert E[c][0].shape[1]==blocks*n
  values=raw[offset:offset+blocks*n].reshape(blocks,n)
  parts.append((T@values.T).T.ravel())
  for d in range(6):source[d,c]+=(E[c][d]@raw[offset:offset+blocks*n]).reshape(S.nr,S.nt)
  offset+=blocks*n
 assert offset==raw.size
 z=np.concatenate(parts);assert z.shape==(S.n,)
 difference=S.apply(z)-source
 errors=np.max(abs(difference),axis=(1,2,3))
 report=dict(previous_unknowns=int(raw.size),unknowns=S.n,previous_angular=previous['angular'],
  new_angular=S.move['angular'],previous_waist=oldwaist,new_waist=newwaist,
  angular_basis_errors=checks,actual_six_jet_errors=errors.tolist())
 print("FIXED_INITIAL_PROLONG",json.dumps(report),flush=True)
 assert max(errors)<5.e-10
 return z

def waist_guide(F,Y,cfg):
 phi=198.*np.pi/480.
 j=int(np.argmin(abs(F.D.N.phi-phi)))
 assert abs(F.D.N.phi[j]-phi)<2.e-14 and abs(F.D.N.v[0])<2.e-14
 old=float(F.base[0,1,0,j]);target=old-cfg['minimum_waist_y_loss']
 actual=float(Y[0,1,0,j]);gap=actual-target
 A=F.matrix((np.array([0]),np.array([j])),{0:np.array([[0.],[1.],[0.]])})
 info=dict(phi=phi,original_y=old,target_y=target,actual_y=actual,
  actual_y_loss=old-actual,remaining_gap=gap)
 return A,np.array([-gap]),info

def main():
 global actual_initial_extra
 start=time.monotonic()
 cf,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 cfg=json.loads(Path(sys.argv[6]).read_text());setup=Files(cf,af)
 kernel=covariant.compile_kernel();covariant.sanity(kernel)
 path=Path('initial-extra.npz');assert hashlib.sha256(path.read_bytes()).hexdigest()=='010f8716d8e63694a14cad2042855ec50c8aded259cdf73b7b29f93761cc9ccf'
 with np.load(path,allow_pickle=False) as data:actual_initial_extra=dict(data)
 plan=[]
 for name in sys.argv[3:6]:plan.extend(json.loads(Path(name).read_text()))
 raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 x=np.zeros((143,raw.shape[1]));x[::2]=raw;x[1::2]=.5*(raw[:-1]+raw[1:])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 knots=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in knots],angular=40)
 move_ids=sorted(set(knots+list(range(0,17))+list(range(69,81))))
 move=dict(knots=[setup.sites[i] for i in move_ids],angular=cfg['move_angular'])
 repairs=None
 if len(sys.argv)>7 and sys.argv[7]=='verify':
  V=SeparableShape(setup,old,move,plan,x,repairs,cfg['verify_az'],cfg['verify_rad'],cfg['waist'])
  saved=Path('repaired-middle-guided.npz')
  z=np.load(saved,allow_pickle=False)['z'];assert z.shape==(V.n,)
  Yv=V.base+V.apply(z);okay,geometry=admissible(V,Yv,cfg,geom(V.base,cfg)['det'],
   np.asarray([V.base[0,0,0,0],V.base[0,1,0,-1]]))
  report=dict(az=cfg['verify_az'],rad=cfg['verify_rad'],radial=V.nr,angular=V.nt,
   initial=metric(V,V.base)[1],actual=metric(V,Yv)[1],geometry=geometry,
   sampled_geometry_pass=bool(okay),waist_guide=waist_guide(V,Yv,cfg)[2],position_change=float(np.max(np.sqrt(dot(Yv[0]-V.base[0],Yv[0]-V.base[0])))),
   fixed_metric=True,full_domain_certified=False,sha256=hashlib.sha256(saved.read_bytes()).hexdigest(),
   seconds=time.monotonic()-start,memory=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
  Path('repaired-middle-guided-holdout.json').write_text(json.dumps(report))
  print("FIXED_INITIAL_HOLDOUT",json.dumps(report),flush=True);return
 S=Shape(setup,old,move,plan,x,repairs,cfg['work_az'],cfg['work_rad'],cfg['waist'])
 S.options=cfg
 state=Path(cfg['initial_state']);assert hashlib.sha256(state.read_bytes()).hexdigest()==cfg['initial_sha256']
 saved=np.load(state,allow_pickle=False)
 assert json.loads(str(saved['old_basis']))==old and json.loads(str(saved['move_basis']))==move
 z=saved['z'].copy();assert z.shape==(S.n,)
 separable_check=verify_separable(S,z,setup,old,move,plan,x,repairs,cfg)
 # Keep the already constructed actual base and position matrices. These
 # historical caches are no longer used in either derivative or metric solve.
 S.D.base.clear();S.D.older.clear();S.D.maps=[];S.D.test.base=[];S.D.test.maps=[]
 import gc
 gc.collect()
 F=SeparableShape(setup,old,move,plan,x,repairs,cfg['fine_az'],cfg['fine_rad'],cfg['waist'])
 F.cone_kernel=kernel
 assert S.n==F.n
 Y=S.base+S.apply(z);Yf=F.base+F.apply(z)
 g0=geom(Yf,cfg);det0=g0['det'];marks=np.asarray([Yf[0,0,0,0],Yf[0,1,0,-1]])
 okay,gs=admissible(F,Yf,cfg,det0,marks)
 rows=[dict(iteration=-1,work=metric(S,Y)[1],fine=metric(F,Yf)[1],geometry=gs,
  accepted=bool(okay),waist_guide=waist_guide(F,Yf,cfg)[2],elapsed=time.monotonic()-start)]
 print("FIXED_INITIAL_INITIAL",json.dumps(rows[-1]),flush=True)
 print("FIXED_CONE_INITIAL_GEOMETRY",json.dumps(dict(admissible=bool(okay),repair_required=not okay,geometry=gs)),flush=True)
 mu=cfg['mu'];checks=None;stop='iterations'
 for it in range(cfg['iterations']):
  if time.monotonic()-start>cfg['seconds']:stop='time_budget';break
  F.clear_cache();H,grad,r,weight,parts,stats=assembly(S,Y,F,Yf)
  linear_cfg=dict(cfg,focus_cap=cfg['linear_focus_cap'])
  A,rhs,desc,g=constraints(F,Yf,linear_cfg)
  if checks is None:checks=verify_derivatives(S,Y,F,Yf,H,grad,r,weight,parts,A,desc,linear_cfg)
  keep=np.concatenate([np.full(len(ids[0]),kind>=2,dtype=bool) for kind,ids in zip(*desc)])
  weights=np.concatenate([np.full(len(ids[0]),cfg['curvature_weight'] if kind<2 else cfg['support_weight'] if kind==2 else cfg['radius_weight']) for kind,ids in zip(*desc)])
  A=A[keep];rhs=rhs[keep];S.geometric_weights=weights[keep]
  guided,guided_rhs,guide_info=waist_guide(F,Yf,cfg)
  S.guide_phase=guide_info['remaining_gap']>cfg['guide_tolerance']
  A=vstack((A,guided),format='csr');rhs=np.r_[rhs,guided_rhs]
  S.geometric_weights=np.r_[S.geometric_weights,cfg['guide_weight']]
  print("H1_WAIST_GUIDE",json.dumps(dict(iteration=it,phase_one=bool(S.guide_phase),**guide_info)),flush=True)
  S.cones=cone_rows(F,Yf,cfg)
  print("FIXED_INITIAL_NORMAL",json.dumps(dict(iteration=it,unknowns=S.n,nnz=int(H.nnz),
    active=len(rhs),cone_directions=sum(n for _,_,n in S.cones),
    memory=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,elapsed=time.monotonic()-start)),flush=True)
  exchanges=[]
  for ex in range(cfg['cone_exchanges']+1):
   d,info=direction(S,H,grad,A,rhs,mu)
   dy=S.apply(d);df=F.apply(d);motion=float(np.max(np.sqrt(dot(df[0],df[0]))))
   alpha=min(1.,cfg['step_position']/max(motion,1.e-30))
   for safe in range(28):
    if positive_linear_form(Yf,Yf+alpha*df):break
    alpha*=.5
   good,geo=admissible(F,Yf+alpha*df,cfg,det0,marks)
   cone_peak=full_cone_price(F,Yf,Yf+alpha*df,cfg)
   exchanges.append(dict(round=ex,alpha=alpha,geometry=geo,covariant_peak=cone_peak,direction=info))
   if (good and cone_peak<=cfg['focus_cap']) or ex==cfg['cone_exchanges']:break
   extra=cone_rows(F,Yf,linear_cfg,Yf+alpha*df)
   if not extra:break
   S.cones.extend(extra)
  print("FIXED_CONE_EXCHANGE",json.dumps(dict(iteration=it,rounds=exchanges)),flush=True)
  cost=.5*float(r@r)/S.linear_N;slope=float(grad@d)
  oldfine=metric(F,Yf)[1];accepted=False;trials=[]
  repairing=not admissible(F,Yf,cfg,det0,marks)[0]
  for j in range(27):
   Yn=Y+alpha*dy;Fn=Yf+alpha*df
   good,geo=admissible(F,Fn,cfg,det0,marks)
   cone_peak=full_cone_price(F,Yf,Fn,cfg);geo['covariant_focus']=cone_peak
   rn,work=metric(S,Yn);rc=combined_residual(S,Yn,F,Fn)
   costn=.5*float(rc@rc)/S.linear_N
   fine=metric(F,Fn)[1]
   lowers=fine['peak']<oldfine['peak']-max(1.e-14,1.e-5*alpha*oldfine['peak'])
   repairs=repairing and fine['peak']<=1.002*oldfine['peak']
   new_guide=waist_guide(F,Fn,cfg)[2]
   if S.guide_phase:
    guide_ok=(new_guide['remaining_gap']<=cfg['guide_tolerance'] or
      new_guide['remaining_gap']<guide_info['remaining_gap']-max(1.e-10,.002*alpha*guide_info['remaining_gap']))
    metric_ok=max(fine['peak'],work['peak'])<=cfg['guide_phase_limit']*(1.+1.e-4)
   else:
    guide_ok=new_guide['remaining_gap']<=cfg['guide_tolerance']
    metric_ok=(lowers or repairs) and work['peak']<=(1.005 if repairing else 1.0001)*stats['peak']
   accept=good and cone_peak<=cfg['focus_cap'] and guide_ok and metric_ok
   if j<4 or accept or j==26:trials.append(dict(alpha=alpha,geometry=geo,work=work,fine=fine,cost=costn,good=bool(good),waist_guide=new_guide))
   if accept:
    z+=alpha*d;Y=Yn;Yf=Fn;accepted=True
    mu=max(cfg['minimum_mu'],info['mu']*(.55 if alpha>.7 else 1. if alpha>.15 else 2.))
    break
   alpha*=.5
  rec=dict(iteration=it,accepted=bool(accepted),geometry_repair=bool(repairing),guided_phase_one=bool(S.guide_phase),waist_guide=waist_guide(F,Yf,cfg)[2],alpha=alpha,direction=info,
   work=metric(S,Y)[1],fine=metric(F,Yf)[1],geometry=geom(Yf,cfg)['stats'],
   position_change=float(np.max(np.sqrt(dot(Yf[0]-F.base[0],Yf[0]-F.base[0])))),
   trials=trials,elapsed=time.monotonic()-start,memory=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
  rows.append(rec);print("FIXED_INITIAL_STEP",json.dumps(rec),flush=True)
  if not accepted:
   stop='no_admissible_descent';break
  if rec['fine']['peak']<cfg['target']:
   stop='sampled_target';break
 path=Path('repaired-middle-guided.npz')
 np.savez(path,z=z,old_basis=json.dumps(old),move_basis=json.dumps(move),configuration=json.dumps(cfg))
 out=dict(configuration=cfg,old_basis=old,move_basis=move,rows=rows,derivative_checks=checks,separable_check=separable_check,stop=stop,
  fixed_metric=True,full_domain_certified=False,target_source='cee8686e2fffbf7deb2844d67478b1df3cdf5ee8',target_kind='Gram of the actual physical middle with the fixed two-patch displacement',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
  coefficient_sha256=hashlib.sha256(z.astype('<f8').tobytes()).hexdigest(),
  seconds=time.monotonic()-start,memory=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
 Path('repaired-middle-guided.json').write_text(json.dumps(out))
 print("FIXED_INITIAL_DONE",json.dumps({k:v for k,v in out.items() if k not in ('rows','old_basis','move_basis')}),flush=True)
if __name__=='__main__':main()
