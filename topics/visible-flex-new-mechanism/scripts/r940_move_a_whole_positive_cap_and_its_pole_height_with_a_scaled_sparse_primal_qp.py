"""A new complete closed-cap input for a macroscopic rotational-metric search.

All fields are true C2 world-coordinate displacements of one explicitly
closed sphere. Three reflections and both axial material marks are retained.
The positive nonumbilic polar disk is retained up to a constant vertical shift. A fixed small
outward quadratic waist perturbation supplies a genuinely nonconvex input.
The two rotational mean coefficients are free; no fixed-metric motion or
full-domain reach certificate is asserted by this exploratory calculation.
"""
import time,sys,json,hashlib,resource
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.sparse import csr_matrix,diags,hstack,vstack,kron,eye,triu
import osqp
import r940_bend_the_whole_flat_cap_into_a_positive_cap_with_an_exact_rotational_pole as positive_cap
from scipy.sparse.linalg import splu
from scipy.optimize import minimize,brentq
import r940_explicit_closed_caps_with_both_flat_poles_and_fractional_parallel_arclength as caps
import r940_separate_the_full_frozen_covariant_second_form_on_the_linearized_unit_circle as covariant
def dot(a,b):return np.sum(a*b,axis=0)
def cross(a,b):return np.cross(a,b,axisa=0,axisb=0,axisc=0)
def factor(A):return splu(A).solve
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


def radial_grid(n):
 # Include every explicit profile transition and the narrow central cylinder.
 v=np.linspace(0.,.9,n+1)
 p=caps.ClosedCap(0.)
 def arc(v):
  y=min(v,p.top);f=p.total/p.top-p.advance
  return p.advance*v+f*(y+p.top*np.sin(np.pi*y/p.top)/np.pi)
 targets=[p.height,p.height+p.arc*p.tau,p.height+p.arc*(1.-p.tau),p.total]
 transitions=[brentq(lambda z:arc(z)-u,0.,.9,xtol=2.e-15) for u in targets]
 more=[]
 for t in transitions:
  more.extend([max(0.,min(.999,t+d)) for d in (0.,-1.e-7,1.e-7,-1.e-5,1.e-5,-.0001,.0001,-.001,.001)])
 return np.unique(np.r_[v,np.linspace(.9,.999,17),more,0.,.06,.78,.9])

def seeded_cap(v,phi,cfg):
 return positive_cap.whole_input(0.,v[:,None],phi[None,:],
   a=cfg['pole_a'],b=cfg['pole_b'])

def pole_height_mode(v):
 # Reflection-odd vertical displacement through the waist, constant at poles.
 # It is zero near the waist and changes neither metric nor II on the polar disk.
 cut,d,dd=smooth_cut(v,.15,.80)
 zero=np.zeros_like(v)
 return np.asarray([1.-cut,-d,zero,-dd,zero,zero])

class Shape:
 def __init__(self,cfg,az,rad,full=False):
  self.cfg=cfg;v=radial_grid(rad);phi=np.linspace(0.,np.pi/2,az+1)
  self.D=SimpleNamespace(N=SimpleNamespace(v=v,phi=phi))
  self.nr=len(v);self.nt=len(phi);self.N=self.nr*self.nt
  self.base=seeded_cap(v,phi,cfg);self.factors=[];self.widths=[]
  cut,c1,c2=smooth_cut(v,.78,.90)
  for c,signs in enumerate(((1,-1),(-1,1),(1,1))):
   B=angular(v*(np.pi/2)/.9,cfg['radial_basis'],(1 if c<2 else -1,1))
   B=[P*((np.pi/2)/.9)**d for d,P in enumerate(B)]
   R=[mul(B[0],cut),mul(B[1],cut)+mul(B[0],c1),
      mul(B[2],cut)+mul(B[1],2*c1)+mul(B[0],c2)]
   A=angular(phi,cfg['angular_basis'],signs)
   self.factors.append(([P.toarray() for P in R],[P.toarray() for P in A]))
   self.widths.append(R[0].shape[1]*A[0].shape[1])
  self.n=sum(self.widths)+1;self.offsets=np.r_[0,np.cumsum(self.widths)]
  self.pole_mode=pole_height_mode(v)
  self.w=np.ones(self.nt)/(self.nt-1);self.w[[0,-1]]*=.5
  self.mean=kron(eye(self.nr,format='csr'),csr_matrix(self.w[None,:]),format='csr')
  self.rep=kron(eye(self.nr,format='csr'),csr_matrix(np.ones((self.nt,1))),format='csr')
  self.comb=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
  self.reg=None;self.cache={}
  if full:
   self.M=[]
   for a,b in self.comb:
    row=[]
    for c,(R,A) in enumerate(self.factors):
     P=kron(csr_matrix(R[a]),csr_matrix(A[b]),format='csr')
     raw=hstack([P if j==c else csr_matrix((self.N,w)) for j,w in enumerate(self.widths)],format='csr')
     extra=np.repeat(self.pole_mode[len(self.M)],self.nt) if c==2 else np.zeros(self.N)
     row.append(hstack((raw,csr_matrix(extra[:,None])),format='csr'))
    self.M.append(row)
  marks=self.maps_at((np.array([0,0]),np.array([0,self.nt-1])))
  self.mark=vstack([marks[0][0][0],marks[0][1][1]],format='csr')
  print('EXPLICIT_CAP_SPACE',json.dumps(dict(az=az,rad=rad,radial=self.nr,angular=self.nt,unknowns=self.n,
        memory=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)),flush=True)
 def apply(self,z):
  out=np.zeros((6,3,self.nr,self.nt))
  for c,(R,A) in enumerate(self.factors):
   Z=z[self.offsets[c]:self.offsets[c+1]].reshape(R[0].shape[1],A[0].shape[1])
   for d,(a,b) in enumerate(self.comb):out[d,c]=R[a]@Z@A[b].T
  out[:,2]+=z[-1]*self.pole_mode[:,:,None]
  return out
 def maps_at(self,ids):
  i,j=[np.asarray(a).ravel() for a in ids];key=(i.tobytes(),j.tobytes())
  if key in self.cache:return self.cache[key]
  out=[]
  for a,b in self.comb:
   row=[]
   for c,(R,A) in enumerate(self.factors):
    P=paired_tensor(R[a],A[b],i,j)
    raw=hstack([P if k==c else csr_matrix((len(i),w)) for k,w in enumerate(self.widths)],format='csr')
    extra=self.pole_mode[len(out),i] if c==2 else np.zeros(len(i))
    row.append(hstack((raw,csr_matrix(extra[:,None])),format='csr'))
   out.append(row)
  self.cache[key]=out;return out
 def matrix(self,ids,rows):
  M=self.maps_at(ids);out=csr_matrix((len(ids[0]),self.n))
  for d,W in rows.items():
   for c in range(3):out+=mul(M[d][c],W[c])
  return out.tocsr()
 def regularizer(self):
  if self.reg is None:
   H=eye(self.n,format='csr')*1.e-10
   for d,w in enumerate((1.e-4,1.,1.,1.e-4,2.e-4,1.e-4)):
    for P in self.M[d]:H+=w*(P.T@P)/self.N
   self.reg=H.tocsc()
  return self.reg
 def clear_cache(self):self.cache.clear()

def verify_position_fields(S):
 rng=np.random.default_rng(202614);u=rng.normal(size=S.n)*1.e-7
 exact=S.apply(u)
 grid=np.asarray([[(P@u).reshape(S.nr,S.nt) for P in row] for row in S.M])
 i=rng.integers(0,S.nr,83);j=rng.integers(0,S.nt,83);M=S.maps_at((i,j))
 point=np.asarray([[P@u for P in row] for row in M])
 errors=np.max(abs(grid-exact),axis=(1,2,3))
 pe=np.max(abs(point-exact[:,:,i,j]),axis=(1,2))
 # On the polar disk only one constant vertical translation remains.
 mask=S.D.N.v>=.9
 polar=max(float(np.max(abs(exact[1:,:,mask]))),float(np.max(abs(exact[0,:2,mask]))),
    float(np.max(abs(exact[0,2,mask]-u[-1]))))
 report=dict(grid_errors=errors.tolist(),paired_row_errors=pe.tolist(),polar_zero=polar)
 print('EXPLICIT_CAP_POSITION_CHECK',json.dumps(report),flush=True)
 assert max(float(errors.max()),float(pe.max()),polar)<1.e-9
 return report
def metric(S,Y,full=False):
 U,V=Y[1],Y[2];E=dot(U,U);B=dot(U,V);G=dot(V,V)
 q=E@S.w;Q=G@S.w
 if np.any(q<=0) or np.any(Q<=0):raise ValueError("nonpositive mean metric")
 qq=q[:,None];QQ=Q[:,None];root=np.sqrt(qq*QQ)
 a=E/qq-1.;b=B/root;c=G/QQ-1.
 err=.5*abs(a+c)+np.sqrt(.25*(a-c)**2+b*b)
 residual=np.r_[a.ravel(),(np.sqrt(2)*b).ravel(),c.ravel()]
 idx=np.unravel_index(np.argmax(err),err.shape)
 stats=dict(peak=float(err[idx]),rms=float(np.sqrt(np.mean(residual**2))),
  site=[float(S.D.N.v[idx[0]]),float(S.D.N.phi[idx[1]])],
  mean_meridian=[float(q.min()),float(q.max())],mean_angular=[float(Q.min()),float(Q.max())])
 return (residual,stats,(E,B,G,qq,QQ,root,err)) if full else (residual,stats)

def assembly(S,Y):
 r,stats,(E,B,G,q,Q,root,err)=metric(S,Y,True);U,V=Y[1],Y[2]
 AD=sum(S.M[1][c].multiply((2*U[c]).ravel()[:,None]) for c in range(3)).tocsr()
 CD=sum(S.M[2][c].multiply((2*V[c]).ravel()[:,None]) for c in range(3)).tocsr()
 BD=sum(S.M[1][c].multiply(V[c].ravel()[:,None])+S.M[2][c].multiply(U[c].ravel()[:,None]) for c in range(3)).tocsr()
 qfull=np.broadcast_to(q,E.shape).ravel();Qfull=np.broadcast_to(Q,E.shape).ravel();rootfull=np.broadcast_to(root,E.shape).ravel()
 J=vstack((AD.multiply((1/qfull)[:,None]),BD.multiply((np.sqrt(2)/rootfull)[:,None]),CD.multiply((1/Qfull)[:,None])),format='csr')
 D=vstack((S.mean@AD,S.mean@CD),format='csr');Z=csr_matrix((S.N,S.nr));P=S.rep
 W=vstack((hstack((P.multiply((-E/q**2).ravel()[:,None]),Z)),
  hstack((P.multiply((-np.sqrt(2)*B/(2*q*root)).ravel()[:,None]),P.multiply((-np.sqrt(2)*B/(2*Q*root)).ravel()[:,None]))),
  hstack((Z,P.multiply((-G/Q**2).ravel()[:,None])))),format='csr')
 weights=np.sqrt(1+8*(err/max(stats['peak'],1.e-15))**6).ravel()
 weight=np.tile(weights,3);J=J.multiply(weight[:,None]).tocsr();W=W.multiply(weight[:,None]).tocsr();r=r*weight
 T=J.T@W;K=(T@D).tocsc()
 H=(J.T@J+K+K.T+D.T@(W.T@W)@D)/S.N
 gradient=(np.asarray(J.T@r).ravel()+np.asarray(D.T@(W.T@r)).ravel())/S.N
 return H.tocsc(),gradient,r,weight,(J,W,D),stats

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
  chord=float(P[0,0,0]-P[1,0,-1]),
  gauss_range=[float((top*bottom/R**2).min()),float((top*bottom/R**2).max())])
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
  value=sign*g[key];ids=selected(value,cfg['focus_cap']-.02,480)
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
 value=g['radius']/cfg['radius_cap'];ids=selected(value,.999,240)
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
   print("MACRO_ROTATION_FACTOR_RETRY",json.dumps(dict(mu=actual,error=str(e))),flush=True)
   continue
  def inv(rhs):
   rhs=np.asarray(rhs);b=rhs*scale if rhs.ndim==1 else rhs*scale[:,None]
   ans=np.asarray(solve(b)).reshape(rhs.shape)
   return ans*scale if rhs.ndim==1 else ans*scale[:,None]
  return inv,actual
 raise RuntimeError("regularized normal factorization failed")

def direction(S,H,gradient,A,rhs,mu):
 start=time.monotonic();cache=getattr(S,'primal_cache',None)
 if cache is None or cache['H'] is not H or cache['mu']!=mu:
  P=(H+mu*S.regularizer()).tocsc();P=(P+P.T)*.5
  scales=1./np.sqrt(np.maximum(P.diagonal(),1.e-18))
  T=diags(scales,format='csc')
  P=(T@P@T+1.e-10*eye(S.n,format='csc')).tocsc()
  cache=dict(H=H,mu=mu,P=triu(P,format='csc'),scales=scales,x=np.zeros(S.n))
  S.primal_cache=cache
 scales=cache['scales'];mark=S.mark.tocsr()
 K=vstack((A,mark),format='csr');K=K.multiply(scales[None,:]).tocsr()
 rownorm=np.sqrt(np.asarray(K.multiply(K).sum(axis=1)).ravel())
 rownorm=np.maximum(rownorm,1.e-15)
 M=K.multiply((1./rownorm)[:,None]).tocsc()
 lower=np.r_[np.full(len(rhs),-np.inf),np.zeros(mark.shape[0])]
 upper=np.r_[rhs,np.zeros(mark.shape[0])]/rownorm
 q=gradient*scales
 solver=osqp.OSQP()
 solver.setup(P=cache['P'],q=q,A=M,l=lower,u=upper,verbose=False,
   scaling=20,polishing=True,polish_refine_iter=10,
   eps_abs=2.e-11,eps_rel=2.e-10,eps_prim_inf=1.e-12,eps_dual_inf=1.e-12,
   scaled_termination=False,max_iter=30000,time_limit=90.,
   adaptive_rho=True,adaptive_rho_interval=100,check_termination=50,
   sigma=1.e-8,warm_starting=True)
 solver.warm_start(x=cache['x'])
 result=solver.solve(raise_error=False)
 if result.x is None or not np.all(np.isfinite(result.x)) or result.info.status_val in (3,4,5,6,9):
  raise RuntimeError('primal QP failed: '+str(result.info.status))
 cache['x']=result.x.copy()
 d=scales*result.x
 # Retain the two material marks to roundoff independently of QP stopping.
 if mark.nnz:
  mm=mark.toarray();d-=mm.T@(np.linalg.pinv(mm@mm.T,rcond=1.e-13)@(mm@d))
 violation=float(np.max(A@d-rhs,initial=0.))
 relative=float(np.max((A@d-rhs)/rownorm[:len(rhs)],initial=0.))
 info=dict(mu=mu,active=len(rhs),primal_iterations=int(result.info.iter),
   primal_status=str(result.info.status),primal_residual=float(result.info.prim_res),
   dual_residual=float(result.info.dual_res),polish_status=int(result.info.status_polish),
   linear_violation=violation,scaled_linear_violation=relative,
   mark=float(np.max(abs(mark@d),initial=0.)),
   variable_scale_range=[float(scales.min()),float(scales.max())],
   row_scale_range=[float(rownorm.min()),float(rownorm.max())],
   qp_seconds=time.monotonic()-start)
 print('EXPLICIT_CAP_PRIMAL_QP',json.dumps(info),flush=True)
 return d,info


def verify_derivatives(S,Y,F,Yf,H,gradient,r,weight,parts,A,desc,cfg):
 rng=np.random.default_rng(98147);u=rng.normal(size=S.n)
 dy=S.apply(u);u/=max(1.,float(np.max(abs(dy[1:]))));dy=S.apply(u)
 eps=1.e-6
 jp=(metric(S,Y+eps*dy)[0]-metric(S,Y-eps*dy)[0])/(2*eps)*weight
 J,W,D=parts;jv=np.asarray(J@u+W@(D@u)).ravel()
 den=max(1.e-12,float(np.max(abs(jv))))
 err=float(np.max(abs(jp-jv)))/den
 norm=float(u@(H@u));expected=float(jv@jv)/S.N
 grad=float(u@gradient);expected_grad=float(jv@r)/S.N
 normal_error=abs(norm-expected)/max(1.e-20,abs(expected))
 gradient_error=abs(grad-expected_grad)/max(1.e-20,abs(expected_grad))
 df=F.apply(u)
 fd=(selected_values(geom(Yf+eps*df,cfg),desc,cfg)-selected_values(geom(Yf-eps*df,cfg),desc,cfg))/(2*eps)
 av=np.asarray(A@u).ravel();gerr=float(np.max(abs(fd-av)))/max(1.e-12,float(np.max(abs(av)))) if len(av) else 0.
 rec=dict(metric_relative=err,normal_relative=normal_error,gradient_relative=gradient_error,geometry_relative=gerr,epsilon=eps)
 print("MACRO_ROTATION_DERIVATIVES",json.dumps(rec),flush=True)
 assert err<2.e-5 and normal_error<2.e-6 and gradient_error<2.e-6 and gerr<2.e-4
 return rec

def admissible(S,Y,cfg,det0,marks):
 try:g=geom(Y,cfg)
 except ValueError:return False,{}
 s=g['stats'];mark=np.asarray([Y[0,0,0,0],Y[0,1,0,-1]])
 s['mark_error']=float(np.max(abs(mark-marks)))
 s['relative_determinant']=float(np.min(g['det']/det0))
 good=(s['focus']<=cfg['focus_cap']+cfg.get('roundoff_focus_tolerance',0.) and s['support']>=cfg['support_floor'] and
  s['radius']<=cfg['radius_cap'] and s['mark_error']<1.e-8 and s['relative_determinant']>.05)
 return good,s


def positive_linear_form(X,Y):
 a=dot(X[1],X[1]);b=dot(X[1],X[2]);c=dot(X[2],X[2])
 l=2*dot(X[1],Y[1])-a
 m=dot(X[1],Y[2])+dot(X[2],Y[1])-b
 n=2*dot(X[2],Y[2])-c
 return bool(np.all(l>1.e-10*a) and np.all(l*n-m*m>1.e-10*(a*c-b*b)))

def cone_data(S,X,Y,cfg):
 if not positive_linear_form(X,Y):return None,float('inf')
 cut=cfg['focus_cap']-.005
 out=covariant.evaluate(S.cone_kernel,X,Y,radius=cfg['reach'],cut=cut)
 return out,max(cut,float(out[...,0].max()))

def new_curvature_rows(S,Y,candidate,cfg):
 out,price=cone_data(S,Y,candidate,cfg)
 if out is None:raise ValueError("nonpositive linearized first form")
 ids=selected(out[...,0],cfg['focus_cap']-.0004,2*cfg['exchange_sites'])
 if ids is None:return csr_matrix((0,S.n)),np.empty(0),[]
 i,j=ids;values=out[i,j].T
 x,y,d1,d2=values[1:5];normal=values[5:8]
 e=Y[1][:,i,j];f=Y[2][:,i,j]
 tangent=x*e+y*f
 z=x*x*Y[3][:,i,j]+2*x*y*Y[4][:,i,j]+y*y*Y[5][:,i,j]
 value=z-d1*e-d2*f;R=cfg['reach'];cap=cfg['focus_cap']
 rr={1:-R*d1*normal-2*cap*x*tangent,2:-R*d2*normal-2*cap*y*tangent,
  3:R*x*x*normal,4:2*R*x*y*normal,5:R*y*y*normal}
 A=S.matrix(ids,rr);rhs=cap*dot(tangent,tangent)-R*dot(normal,value)
 rays=[(ids,x,y,d1,d2,normal,tangent,dot(tangent,tangent))]
 return A,rhs,rays

def rayleigh_values(Y,rays,cfg):
 out=[]
 for (i,j),x,y,d1,d2,normal,tangent,square in rays:
  U=Y[1][:,i,j];V=Y[2][:,i,j]
  z=x*x*Y[3][:,i,j]+2*x*y*Y[4][:,i,j]+y*y*Y[5][:,i,j]-d1*U-d2*V
  out.append(cfg['reach']*dot(normal,z)-cfg['focus_cap']*(2*dot(tangent,x*U+y*V)-square))
 return np.concatenate(out) if out else np.empty(0)

def new_radius_rows(S,Y,candidate,cfg,step):
 radius=np.sqrt(dot(candidate[0],candidate[0]));cap=cfg['radius_cap']
 ids=selected(radius/cap,.99998,cfg['radius_exchange_sites'])
 if ids is None:return csr_matrix((0,S.n)),np.empty(0),0.
 i,j=ids;normal=candidate[0][:,i,j]/radius[ids]
 A=S.matrix(ids,{0:normal/cap});rhs=1.-dot(normal,Y[0][:,i,j])/cap
 direct=dot(normal,(candidate[0]-Y[0])[:,i,j])/cap
 error=float(np.max(abs(A@step-direct)))
 assert error<2.e-10
 return A,rhs,error

def verify_exchange(S,Y,A,rays,cfg):
 rng=np.random.default_rng(1967);u=rng.normal(size=S.n);dy=S.apply(u)
 u/=max(1.,float(np.max(abs(dy[1:]))));dy=S.apply(u);eps=1.e-5
 fd=(rayleigh_values(Y+eps*dy,rays,cfg)-rayleigh_values(Y-eps*dy,rays,cfg))/(2*eps)
 j=A@u;error=float(np.max(abs(fd-j)))/max(1.e-12,float(np.max(abs(j))))
 print("MACRO_ROTATION_NEW_RAYLEIGH_CHECK",json.dumps(dict(relative=error,epsilon=eps)),flush=True)
 assert error<1.e-4
 return error



def main():
 start=time.monotonic();cfg=json.loads(Path(sys.argv[1]).read_text())
 kernel=covariant.compile_kernel();covariant.sanity(kernel)
 if len(sys.argv)>2 and sys.argv[2]=='verify':
  V=Shape(cfg,cfg['verify_az'],cfg['verify_rad'])
  path=Path('whole-positive-cap-scaled-qp.npz');saved=np.load(path,allow_pickle=False);z=saved['z']
  assert z.shape==(V.n,)
  Y=V.base+V.apply(z);okay,geometry=admissible(V,Y,cfg,geom(V.base,cfg)['det'],
      np.asarray([V.base[0,0,0,0],V.base[0,1,0,-1]]))
  out=dict(configuration=cfg,radial=V.nr,angular=V.nt,original=metric(V,V.base)[1],actual=metric(V,Y)[1],
   geometry=geometry,sampled_geometry_pass=bool(okay),fixed_metric=False,full_domain_certified=False,
   position_change=float(np.max(np.sqrt(dot(Y[0]-V.base[0],Y[0]-V.base[0])))),
   sha256=hashlib.sha256(path.read_bytes()).hexdigest(),seconds=time.monotonic()-start,
   memory=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
  Path('whole-positive-cap-scaled-qp-holdout.json').write_text(json.dumps(out))
  print('EXPLICIT_CAP_HOLDOUT',json.dumps(out),flush=True);return
 S=Shape(cfg,cfg['work_az'],cfg['work_rad'],True)
 F=Shape(cfg,cfg['fine_az'],cfg['fine_rad']);S.cone_kernel=F.cone_kernel=kernel
 z=np.zeros(S.n);position_check=verify_position_fields(S)
 Y=S.base.copy();Yf=F.base.copy()
 g0=geom(Yf,cfg);det0=g0['det'];marks=np.asarray([Yf[0,0,0,0],Yf[0,1,0,-1]])
 okay,gs=admissible(F,Yf,cfg,det0,marks)
 rows=[dict(iteration=-1,work=metric(S,Y)[1],fine=metric(F,Yf)[1],geometry=gs,
  accepted=bool(okay),elapsed=time.monotonic()-start)]
 print('EXPLICIT_CAP_INITIAL',json.dumps(rows[-1]),flush=True)
 assert okay,'the actual nonconvex starting sphere failed the prescribed sampled geometry gate'
 mu=cfg['mu'];checks=None;exchange_check=None;radius_check=0.;stop='iterations'
 for it in range(cfg['iterations']):
  if time.monotonic()-start>cfg['seconds']:stop='time_budget';break
  F.clear_cache();H,grad,r,weight,parts,stats=assembly(S,Y)
  linear_cfg=dict(cfg,focus_cap=cfg['linear_focus_cap'],radius_cap=cfg['linear_radius_cap'])
  A,rhs,desc,g=constraints(F,Yf,linear_cfg)
  if checks is None:checks=verify_derivatives(S,Y,F,Yf,H,grad,r,weight,parts,A,desc,linear_cfg)
  exchange=[]
  for ex in range(cfg['exchanges']+1):
   d,info=direction(S,H,grad,A,rhs,mu)
   dy=S.apply(d);df=F.apply(d);motion=float(np.max(np.sqrt(dot(df[0],df[0]))))
   alpha=min(1.,cfg['step_position']/max(motion,1.e-30))
   for safe in range(28):
    if positive_linear_form(Yf,Yf+alpha*df):break
    alpha*=.5
   good,trial=admissible(F,Yf+alpha*df,cfg,det0,marks)
   _,cone_peak=cone_data(F,Yf,Yf+alpha*df,cfg)
   exchange.append(dict(round=ex,rows=len(rhs),alpha=alpha,trial=trial,direction=info,covariant_peak=cone_peak))
   if (good and cone_peak<=cfg['focus_cap']) or ex==cfg['exchanges']:break
   extra,bound,rays=new_curvature_rows(F,Yf,Yf+alpha*df,linear_cfg)
   if len(bound) and exchange_check is None:exchange_check=verify_exchange(F,Yf,extra,rays,linear_cfg)
   sphere,limits,err=new_radius_rows(F,Yf,Yf+alpha*df,linear_cfg,alpha*d);radius_check=max(radius_check,err)
   if not len(bound) and not len(limits):break
   A=vstack((A,extra,sphere),format='csr');rhs=np.r_[rhs,bound,limits]
  print('EXPLICIT_CAP_EXCHANGE',json.dumps(dict(iteration=it,rounds=exchange)),flush=True)
  cost=.5*float(r@r)/S.N;slope=float(grad@d);oldfine=metric(F,Yf)[1];accepted=False;trials=[]
  for j in range(27):
   Yn=Y+alpha*dy;Fn=Yf+alpha*df
   good,geo=admissible(F,Fn,cfg,det0,marks);_,cone_peak=cone_data(F,Yf,Fn,cfg)
   geo['covariant_focus']=cone_peak
   rn,work=metric(S,Yn);costn=.5*float((rn*weight)@(rn*weight))/S.N;fine=metric(F,Fn)[1]
   accept=(good and cone_peak<=cfg['focus_cap'] and costn<=cost+min(0.,1.e-4*alpha*slope) and
     fine['rms']<oldfine['rms']-max(1.e-13,1.e-8*alpha*oldfine['rms']) and fine['peak']<=1.015*oldfine['peak'])
   if j<4 or accept or j==26:trials.append(dict(alpha=alpha,geometry=geo,work=work,fine=fine,cost=costn,good=bool(good)))
   if accept:
    z+=alpha*d;Y=Yn;Yf=Fn;accepted=True
    mu=max(cfg['minimum_mu'],info['mu']*(.55 if alpha>.7 else 1. if alpha>.15 else 2.))
    break
   alpha*=.5
  rec=dict(iteration=it,accepted=bool(accepted),alpha=alpha,direction=info,work=metric(S,Y)[1],
   fine=metric(F,Yf)[1],geometry=geom(Yf,cfg)['stats'],
   position_change=float(np.max(np.sqrt(dot(Yf[0]-F.base[0],Yf[0]-F.base[0])))),trials=trials,
   elapsed=time.monotonic()-start,memory=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
  rows.append(rec);print('EXPLICIT_CAP_STEP',json.dumps(rec),flush=True)
  if not accepted:stop='no_admissible_descent';break
  if rec['fine']['peak']<cfg['target']:stop='sampled_target';break
 path=Path('whole-positive-cap-scaled-qp.npz')
 np.savez(path,z=z,configuration=json.dumps(cfg))
 assert path.stat().st_size<5_000_000
 out=dict(configuration=cfg,rows=rows,position_check=position_check,derivative_checks=checks,
  exchange_check=exchange_check,radius_support_check=radius_check,stop=stop,fixed_metric=False,
  full_domain_certified=False,whole_direction_circle_at_each_sample=True,
  sha256=hashlib.sha256(path.read_bytes()).hexdigest(),coefficient_sha256=hashlib.sha256(z.astype('<f8').tobytes()).hexdigest(),
  seconds=time.monotonic()-start,memory=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
 Path('whole-positive-cap-scaled-qp.json').write_text(json.dumps(out))
 print('EXPLICIT_CAP_DONE',json.dumps({k:v for k,v in out.items() if k!='rows'}),flush=True)
if __name__=='__main__':main()
