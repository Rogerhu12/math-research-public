"""A smooth waist chart obtained from actual normal geodesics of a saved sphere.

This changes the material chart of one existing image. It supplies an input
for a subsequent physical rotational-metric search, not an image-changing
motion. Every reported position derivative is a true chain-rule derivative.
"""
import sys,json,time,hashlib,resource
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,kron,hstack
from scipy.interpolate import PchipInterpolator
from scipy.integrate import cumulative_trapezoid,solve_ivp
import r940_evaluate_all_six_true_position_jets_on_an_arbitrary_material_waist_chart as query
import r940_the_initial_physical_displacement_and_both_angular_halves_after_all_74_75_ppm_updates as improved_initial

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


def dot(a,b):return np.sum(a*b,axis=0)

class NativeShape:
 def __init__(self,setup,old,plan,table,extra):
  self.setup,self.old,self.plan,self.table,self.extra=setup,old,plan,table,extra
  self.calls=0;self.points=0;self.start=time.monotonic()
 def block(self,v,theta):
  v=np.asarray(v).ravel();theta=np.asarray(theta).ravel()
  if np.min(v)<-1.e-12 or np.max(v)>=1 or np.min(theta)<-1.e-10 or np.max(theta)>np.pi/2+1.e-10:raise ValueError('actual query left the material chart')
  v=np.maximum(v,0.);theta=np.clip(theta,0.,np.pi/2)
  D,ir,ia=query.paired_domain(self.setup,v,theta)
  base=next(query.position_stream(D,query.basis(D,self.old,False),self.plan,self.table,None,4))[2]
  result=base[:,:,ir,ia].copy()
  lam=D.N.C*(1.-v);L=D.N.L
  scales=np.stack(np.broadcast_arrays(1.,L,lam,L*L,L*lam,lam*lam))
  result=result*scales[:,None,:]+improved_initial.evaluate(self.extra,v,theta)
  self.calls+=1;self.points+=len(v)
  if self.calls%40==0:
   print('FERMI_ACTUAL_QUERIES',json.dumps(dict(calls=self.calls,points=self.points,seconds=time.monotonic()-self.start)),flush=True)
  return result
 def evaluate(self,v,theta,batch=32,product=False):
  v,theta=np.broadcast_arrays(v,theta);shape=v.shape
  if product:return self.block(v,theta).reshape((6,3)+shape)
  out=np.empty((6,3,v.size))
  for first in range(0,v.size,batch):
   sl=slice(first,first+batch);out[:,:,sl]=self.block(v.ravel()[sl],theta.ravel()[sl])
  return out.reshape((6,3)+shape)

def measure(Y,v,p,R,band):
 U,V=Y[1:3];E=dot(U,U);B=dot(U,V);G=dot(V,V)
 weights=np.ones(len(p))/(len(p)-1);weights[[0,-1]]*=.5
 q=E@weights;Q=G@weights
 a=E/q[:,None]-1.;b=B/np.sqrt(q[:,None]*Q[:,None]);c=G/Q[:,None]-1.
 err=.5*abs(a+c)+np.hypot(.5*(a-c),b)
 i,j=np.unravel_index(np.argmax(err),err.shape)
 normal=np.cross(V,U,axisa=0,axisb=0,axisc=0)/np.sqrt(E*G-B*B)
 support=dot(normal,np.array([1.,1.,.0491648])[:,None,None]*(Y[0]-R*normal))
 return dict(peak=float(err.max()),rms=float(np.sqrt(np.mean(np.asarray([a,np.sqrt(2)*b,c])**2))),
  band_peak=float(err[v<band].max()),site=[float(v[i]),float(p[j])],
  focus=float(R*np.max(abs(query.principal(Y)))),support=float(support.min()),
  radius=float(np.sqrt(dot(Y[0],Y[0])).max()),chord=float(Y[0,0,0,0]-Y[0,1,0,-1]))

def geodesics(native,cfg):
 p=np.linspace(0.,np.pi/2,cfg['waist_samples']+1)
 waist=native.evaluate(np.zeros_like(p),p,product=True)
 speed=np.sqrt(dot(waist[2],waist[2]))
 arc=cumulative_trapezoid(speed,p,initial=0.)
 labels=np.linspace(0.,np.pi/2,cfg['rays'])
 theta=PchipInterpolator(arc,p)(arc[-1]*labels/(np.pi/2));theta[[0,-1]]=[0.,np.pi/2]
 start=native.evaluate(np.zeros_like(theta),theta,product=True)
 E=dot(start[1],start[1]);B=dot(start[1],start[2]);G=dot(start[2],start[2])
 L=float(np.mean(np.sqrt(E-B*B/G)))
 initial=np.asarray([np.zeros_like(theta),theta,1./np.sqrt(E-B*B/G),-B/G/np.sqrt(E-B*B/G)])
 vmax=min(cfg['chart_cutoff'],cfg['geodesic_length']/L);distance=L*vmax
 samples=np.linspace(0.,distance,cfg['geodesic_nodes'])
 def rhs(s,z):
  state=z.reshape(4,-1);raw=native.evaluate(state[0],state[1],batch=cfg['batch'])
  U,V=raw[1:3];a=dot(U,U);b=dot(U,V);c=dot(V,V);det=a*c-b*b
  acc=state[2]**2*raw[3]+2*state[2]*state[3]*raw[4]+state[3]**2*raw[5]
  eu=dot(U,acc);ev=dot(V,acc)
  return np.asarray([state[2],state[3],-(c*eu-b*ev)/det,-(a*ev-b*eu)/det]).ravel()
 solution=solve_ivp(rhs,[0.,distance],initial.ravel(),method='DOP853',
  t_eval=samples,rtol=cfg['geodesic_rtol'],atol=cfg['geodesic_atol'],max_step=distance/24)
 assert solution.success,solution.message
 state=solution.y.reshape(4,cfg['rays'],-1).transpose(0,2,1)
 v=samples/L
 av=np.empty_like(state[0]);av[0]=L*initial[2]-1.
 av[1:]=(state[0,1:]-v[1:,None])/v[1:,None]
 bv=state[1]-labels
 degree=cfg['radial_degree'];modes=cfg['angular_modes']
 radial=np.polynomial.chebyshev.chebvander(2*(v/vmax)**2-1,degree)
 ca=np.cos(2*np.outer(labels,np.arange(modes+1)))
 sa=np.sin(2*np.outer(labels,np.arange(1,modes+1)))
 A=np.linalg.lstsq(radial,av,rcond=1.e-13)[0]@np.linalg.pinv(ca.T,rcond=1.e-13)
 C=np.linalg.lstsq(radial,bv,rcond=1.e-13)[0]@np.linalg.pinv(sa.T,rcond=1.e-13)
 report=dict(length=distance,chart_cutoff=vmax,radial_scale=L,quarter_waist_length=float(arc[-1]),
  evaluations=int(solution.nfev),actual_latitude_range=[float(state[0].min()),float(state[0].max())],
  radial_coefficient_fit=float(np.max(abs(radial@A@ca.T-av))),
  angular_coordinate_fit=float(np.max(abs(radial@C@sa.T-bv))))
 print('FERMI_CHART_FIT',json.dumps(report),flush=True)
 return A,C,vmax,L,report

def material_chart(v,p,A,C,vmax,strength):
 v,p=np.broadcast_arrays(v,p);shape=v.shape;flat=v.ravel();angles=p.ravel()
 small=np.minimum(flat,vmax);degree=A.shape[0]-1
 argument=np.polynomial.Polynomial([-1.,0.,2./vmax**2])
 polys=[np.polynomial.Chebyshev.basis(k).convert(kind=np.polynomial.Polynomial)(argument) for k in range(degree+1)]
 radial=[np.column_stack([z.deriv(d)(small) for z in polys]) for d in range(3)]
 def trig(m,sine,d):
  freq=2*np.arange(1 if sine else 0,m+(1 if sine else 0))
  return (freq[None,:]**d)*np.cos(angles[:,None]*freq[None,:]+(d-int(sine))*np.pi/2)
 def component(coeff,sine,dv,dt):
  return np.sum((radial[dv]@coeff)*trig(coeff.shape[1],sine,dt),axis=1)
 a,a1,a2,at,a1t,att=[component(A,False,i,j) for i,j in ((0,0),(1,0),(2,0),(0,1),(1,1),(0,2))]
 b,b1,b2,bt,b1t,btt=[component(C,True,i,j) for i,j in ((0,0),(1,0),(2,0),(0,1),(1,1),(0,2))]
 cut,dc,dd=smooth_cut(flat,.04*vmax/.25,vmax)
 outer,outer1,outer2=smooth_cut(flat,.40,.90)
 zero=((-1.)**np.arange(C.shape[0]))@C
 b0=trig(C.shape[1],True,0)@zero;b0t=trig(C.shape[1],True,1)@zero;b0tt=trig(C.shape[1],True,2)@zero
 q=flat*cut;q1=cut+flat*dc;q2=2*dc+flat*dd
 delta=np.asarray([q*a,outer*b0+cut*(b-b0)])
 J=np.asarray([[q1*a+q*a1,q*at],[outer1*b0+dc*(b-b0)+cut*b1,outer*b0t+cut*(bt-b0t)]])*strength
 J[0,0]+=1.;J[1,1]+=1.
 H=np.asarray([[q2*a+2*q1*a1+q*a2,q1*at+q*a1t,q*att],
  [outer2*b0+dd*(b-b0)+2*dc*b1+cut*b2,outer1*b0t+dc*(bt-b0t)+cut*b1t,outer*b0tt+cut*(btt-b0tt)]])*strength
 foot=np.asarray([flat,angles])+strength*delta
 return foot.reshape((2,)+shape),J.reshape((2,2)+shape),H.reshape((2,3)+shape)

def evaluate_chart(native,A,C,vmax,strength,cfg,level):
 nv,nt=cfg[level+'_radial'],cfg[level+'_angular']
 v=np.unique(np.r_[np.linspace(0.,vmax,2*nv//3+1),np.linspace(vmax,.999,nv//3+1)])
 p=np.linspace(0.,np.pi/2,nt+1);vv,pp=np.meshgrid(v,p,indexing='ij')
 base=native.evaluate(vv,pp,product=True)
 foot,J,H=material_chart(vv,pp,A,C,vmax,strength)
 det=J[0,0]*J[1,1]-J[0,1]*J[1,0]
 report=dict(level=level,radial=len(v),angular=len(p),strength=strength,
  minimum_jacobian=float(det.min()),coordinate_minimum=foot.reshape(2,-1).min(axis=1).tolist(),
  coordinate_maximum=foot.reshape(2,-1).max(axis=1).tolist(),
  original=measure(base,v,p,cfg['reach'],vmax))
 valid=(det.min()>.08 and foot[0].min()>-1.e-12 and foot[0].max()<1. and foot[1].min()>-1.e-10 and foot[1].max()<np.pi/2+1.e-10)
 report['sampled_chart_valid']=bool(valid)
 if not valid:
  print('FERMI_CHART_TRIAL',json.dumps(report),flush=True);return report
 raw=base.copy();inside=(vv<.90)
 if strength:raw[:,:,inside]=native.evaluate(foot[0][inside],foot[1][inside],batch=cfg['batch'])
 composed=query.compose_physical_jets(raw,J,H)
 difference=float(np.max(abs(query.principal(raw)-query.principal(composed))))
 report.update(actual=measure(composed,v,p,cfg['reach'],vmax),curvature_chain_disagreement=difference,
  label_position_change=float(np.sqrt(dot(composed[0]-base[0],composed[0]-base[0])).max()))
 assert difference<2.e-8 and abs(report['actual']['chord']-report['original']['chord'])<2.e-10
 print('FERMI_CHART_TRIAL',json.dumps(report),flush=True)
 return report

def main():
 start=time.monotonic();cf,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 cfg=json.loads(Path(sys.argv[6]).read_text());setup=query.Files(cf,af);plan=[]
 for name in sys.argv[3:6]:plan.extend(json.loads(Path(name).read_text()))
 path=Path('initial-extra.npz');assert hashlib.sha256(path.read_bytes()).hexdigest()==cfg['initial_sha256']
 with np.load(path,allow_pickle=False) as data:extra=dict(data)
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 knots=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in knots],angular=40)
 raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 table=np.zeros((143,raw.shape[1]));table[::2]=raw;table[1::2]=.5*(raw[:-1]+raw[1:])
 native=NativeShape(setup,old,plan,table,extra)
 assert cfg['geodesic_length']<np.pi*.299/2
 A,C,vmax,L,fit=geodesics(native,cfg)
 trials=[evaluate_chart(native,A,C,vmax,h,cfg,'coarse') for h in cfg['strengths']]
 usable=[r for r in trials if r['sampled_chart_valid']]
 assert usable,'no sampled regular chart'
 winner=min(usable,key=lambda r:r['actual']['peak']);strength=winner['strength']
 final=evaluate_chart(native,A,C,vmax,strength,cfg,'fine')
 file=Path('actual-299-fermi-chart.npz')
 np.savez(file,A=A,C=C,cutoff=vmax,scale=L,strength=strength,configuration=json.dumps(cfg))
 report=dict(configuration=cfg,fit=fit,trials=trials,selected=strength,fine=final,
  fixed_image=True,image_displacement=0.,fixed_rotational_metric=False,full_domain_certified=False,geodesic_length_below_certified_focal_collar=True,
  sha256=hashlib.sha256(file.read_bytes()).hexdigest(),seconds=time.monotonic()-start,
  memory=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
 Path('actual-299-fermi-chart.json').write_text(json.dumps(report))
 print('FERMI_CHART_DONE',json.dumps({k:v for k,v in report.items() if k!='trials'}),flush=True)
if __name__=='__main__':main()
