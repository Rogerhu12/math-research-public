"""Advance the doubly refined physical field by accepted positions.
Project on the active generalized eigenvectors for the two strain and
two focal inequalities. Recompute each proposed position and the two
differentials from its coefficients at the actual material arguments."""
from r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target import (
 np,sys,time,start,json,hashlib,Path,report,Files,input_poses,refined_graph,
 stretch,velocity,physical,memory,common_tensor,transport,dot,norm,sym_frame,sp)
from r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target import Domain,basis as geometry_basis,calibrated
from r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls import physical as seed
import r940_correct_both_material_signs_and_both_true_principal_curvatures_by_the_same_compact_position as first
from scipy.optimize import minimize
from scipy.ndimage import maximum_filter

clocks=[0,60,70]
R=.29871
amp=5.e-10
nr,na=1440,720
size=3*(nr+1)*(na+1)
goal=62.
radius_goal=90.
curvature_weight=.006

def basis(x):
 y=1.-x
 def mat(*a):return np.stack(a,axis=1)/6.
 return [mat(y**3,4.-6.*x*x+3.*x**3,4.-6.*y*y+3.*y**3,x**3),
         mat(-3.*y*y,-12.*x+9.*x*x,12.*y-9.*y*y,3.*x*x),
         mat(6.*y,-12.+18.*x,-12.+18.*y,6.*x)]

def domains(r,p):
 u=np.clip(r*nr,0.,nr)
 v=np.clip(p*na*(2./np.pi),0.,na)
 i=np.minimum(nr-1,u.astype(np.int32));j=np.minimum(na-1,v.astype(np.int32))
 return i,j,u-i,v-j

def position(Q):
 # Columns of the true position field with exact parity. At the
 # pole keep two zero jets. The material chart stays fixed.
 r,p,L,M=Q[:4]
 i,j,u,v=domains(r,p)
 wr=basis(u);wa=basis(v)
 a=i[:,None]+np.arange(-1,3);b=j[:,None]+np.arange(-1,3)
 c=abs(a);d=np.minimum(abs(b),2*na-b)
 interior=(c<=nr-2)[:,:,None]
 away=((c>1)[:,:,None]|((d>1)&(d<na-1))[:,None,:])
 signs=np.stack([
       np.broadcast_to(np.sign(na-b)[:,None,:],(len(r),4,4)),
       np.broadcast_to(np.sign(b)[:,None,:],(len(r),4,4)),
       np.broadcast_to(np.sign(a)[:,:,None],(len(r),4,4))],axis=3)
 signs=signs*((interior&away)[:,:,:,None])
 ids=(np.minimum(nr,c)[:,:,None]*(na+1)+d[:,None,:])*3
 ids=ids[:,:,:,None]+np.arange(3)
 V=[]
 for x,y in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
  h=wr[x]*(nr/L)[:,None]**x
  k=wa[y]*(2.*na/(np.pi*M))[:,None]**y
  V.append((amp*(h[:,:,None]*k[:,None,:]))[:,:,:,None]*signs)
 return ids.reshape(len(r),16,3),np.array(V).reshape(6,len(r),16,3)

def dot3(a,b):return np.sum(a*b,axis=1)

def inspect(Q,control=None):
 r,p,L,M=Q[:4];J=Q[4:7]
 Y=Q[7:].reshape(6,3,-1).transpose(0,2,1)
 if control is not None:
  ids,B=position(Q)
  Y=Y+np.sum(B*control[ids][None,:,:,:],axis=2)
 X,Z,A,C,D=Y[1:]
 g=dot3(X,X),dot3(X,Z),dot3(Z,Z)
 N=np.cross(X,Z);N/=np.sqrt(dot3(N,N))[:,None]
 sec=dot3(A,N),dot3(C,N),dot3(D,N)
 error=sym_frame(J,np.asarray(g)-J)*1.e6
 curvature=sym_frame(g,sec)
 price=norm(error);gap=1.e6*(1.-R*norm(curvature))
 if control is None:return price,gap
 return price,gap,J,Y,g,N,error,curvature,ids,B

def direction(G,E):
 a,b,c=G
 sign=np.where(E[0]<0.,-1.,1.)
 t=.5*np.arctan2(sign*E[2],sign*E[1])
 y=np.sin(t)*np.sqrt(a/(a*c-b*b))
 x=np.cos(t)/np.sqrt(a)-b/a*y
 return x,y,sign

def material_rows(Q,z,focal=False):
 cost,gap,J,Y,g,N,E,K,ids,B=inspect(Q,z)
 X,Z,A,C,D=Y[1:]
 x,y,s=direction(g if focal else J,K if focal else E)
 t=lambda h:h[:,None]
 u=lambda h:h[:,None,None]
 V=t(x)*X+t(y)*Z
 B1=u(x)*B[1]+u(y)*B[2]
 if focal:
  # Differentiate the Rayleigh quotient of the shape operator,
  # including the variation of its true unit normal.
  H=t(x*x)*A+t(2.*x*y)*C+t(y*y)*D
  a,b,c=g
  det=a*c-b*b
  v=dot3(H,X);w=dot3(H,Z)
  B2=u(x*x)*B[3]+u(2.*x*y)*B[4]+u(y*y)*B[5]
  B2-=u((v*c-w*b)/det)*B[1]+u((w*a-v*b)/det)*B[2]
  grad=1.e6*(2.*u(1.-gap*1.e-6)*V[:,None,:]*B1-R*u(s)*N[:,None,:]*B2)
  grad*=curvature_weight
  right=(radius_goal-gap)*curvature_weight
 else:
  grad=-2.e6*u(s)*V[:,None,:]*B1
  right=cost
 W=sp.csr_matrix((grad.ravel(),ids.ravel(),np.arange(0,48*len(cost)+1,48)),shape=(len(cost),size))
 W.sum_duplicates();W.eliminate_zeros()
 return W,right+W@z

def cover(Q,z):
 mask=maximum_filter(np.any(z.reshape(nr+1,na+1,3)!=0.,axis=2),size=5,mode='nearest')
 i,j,_,_=domains(*Q[:2])
 return np.flatnonzero(mask[i,j])

def update(Q,S,z):
 a,b=S.copy()
 ids=cover(Q,z)
 large=0.
 for l in range(0,len(ids),10000):
  d=ids[l:l+10000]
  r=inspect(Q[:,d],z)
  a[d],b[d]=r[:2]
  shift=r[3][0]-Q[7:10,d].T
  large=max(large,float(np.sqrt(dot3(shift,shift).max())))
  del r
 return a,b,len(ids),large

def indices(y,limit,count):
 chosen=np.flatnonzero(y>limit)
 if len(chosen)<=count:return chosen
 return chosen[np.argpartition(y[chosen],-count)[-count:]]


def improve(k,Q,S,base):
 # All iterates include the previously fitted fine resolution.
 # The centre of the quadratic penalty follows accepted physical
 # positions. Add rejected contact cuts before shortening the step.
 chosen=base.copy()
 rows=[];values=[];kinds=[];dual=np.empty(0)
 def read(z):
  a,b,touch,move=update(Q,S,z)
  peak=float(a.max());gap=float(b.min())
  loss=peak+max(0.,50.-gap)*.045+1.e8*max(0.,move-2.e-7)
  return loss,a,b,move
 def add(z,a,b,gate,count):
  ids=indices(a,gate,count)
  curv=indices(-b,-radius_goal,1300)
  for focal,ii in [(False,ids),(True,curv)]:
   if not len(ii):continue
   W,y=material_rows(Q[:,ii],z,focal)
   rows.append(W);values.append(y);kinds.append(np.full(len(y),0. if focal else 1.))
 best,a,b,move=read(chosen)
 stalls=0
 eta=.00014
 for it in range(46):
  peak=float(a.max());gap=float(b.min())
  stage=max(goal,peak-max(.16,.85-.045*stalls))
  row=int(a.argmax());r=int(b.argmin())
  report('STEP',clock=.5*k,it=it,peak=peak,margin=gap,loss=best,
         where=Q[:2,row].tolist(),focal=Q[:2,r].tolist(),move=move,
         stalls=stalls,memory=memory(),elapsed=time.monotonic()-start)
  if (peak<goal+.02 and gap>=50.) or stalls>=6:break
  add(chosen,a,b,stage-.38,4700)
  if not rows:break
  H=sp.vstack(rows,format='csr')
  used,rev=np.unique(H.indices,return_inverse=True)
  B=sp.csr_matrix((H.data,rev,H.indptr),shape=(H.shape[0],len(used)))
  w=np.concatenate(values)-stage*np.concatenate(kinds)-B@chosen[used]
  eta=max(.0000018,min(.0008,eta*(1.65 if stalls else .76)))
  def objective(x):
   u=B.T@x
   return .5*(u@u+eta*(x@x))-w@x,B@u+eta*x-w
  result=minimize(objective,np.pad(dual,(0,len(w)-len(dual))),jac=True,
                  method='L-BFGS-B',bounds=[(0.,None)]*len(w),options=dict(ftol=1.e-11,maxiter=155))
  dual=result.x
  trial=H.T@dual
  cap=min(1.,45./max(1.e-12,float(abs(trial).max())))
  value=[];passed=False
  for alpha in [1.,.42,.16,.06,.018,.004]:
   z=chosen+(cap*alpha)*trial
   loss,c,d,dx=read(z)
   value.append([cap*alpha,loss])
   if loss<best-.0001:
    best=loss;a=c;b=d;move=dx;chosen=z
    stalls=0;passed=True
    break
   if alpha in (1.,.16):add(z,c,d,peak-.12,1800)
  report('LINESEARCH',clock=.5*k,it=it,trial=value,accepted=passed,
          terms=len(w),variables=len(used),reg=eta,elapsed=time.monotonic()-start)
  if not passed:stalls+=1
 return chosen

def material(D,T,N,w,A,ref,coef,second):
 V,P,i,j,k,l=transport(D,T,w[:-N[0].shape[1]])
 h,b,c=[q.ev(V,P) for q in ref]
 J=h*i*i+2.*b*i*k+c*k*k,h*i*j+b*(i*l+j*k)+c*k*l,h*j*j+2.*b*j*l+c*l*l
 v,p=np.meshgrid(D.N.v,D.N.phi,indexing='ij')
 Q=np.empty((25,v.size))
 Q[:4]=np.stack([np.broadcast_to(q,v.shape).ravel() for q in (v,p,D.N.L,D.lam)])
 Q[4:7]=np.array(J).reshape(3,-1)
 Q[7:]=A.reshape(18,-1)
 old=first.cover(Q,coef)
 for j in range(0,len(old),8000):
  t=old[j:j+8000]
  I,U=first.position(Q[:,t])
  Q[7:,t]+=np.sum(U*coef[I][None],axis=2).transpose(0,2,1).reshape(18,-1)
  del I,U
 panel=prior.cover(Q,second)
 for j in range(0,len(panel),8000):
  t=panel[j:j+8000]
  I,U=prior.position(Q[:,t])
  Q[7:,t]+=np.sum(U*second[I][None],axis=2).transpose(0,2,1).reshape(18,-1)
  del I,U
 S=np.empty((2,v.size))
 for l in range(0,v.size,60000):
  ids=slice(l,l+60000);S[:,ids]=inspect(Q[:,ids])
 return Q,S

def assembly(setup,old,plan,x,params,ref,weights,scales,warm,second,n,az,left,right):
 D=Domain(setup,setup.sites[left:right+1],az,n)
 G=geometry_basis(D,old,False)
 data=[]
 # For the three integer clocks below no interpolation of the
 # position control array or of the affine links is necessary.
 for k,t,F in seed(D,plan,2):
  if t>0. or 2*k not in clocks:continue
  i=len(data)
  assert clocks[i]==2*k
  data.append(calibrated(F+G.apply(x[2*k]),params[i]))
  if i+1==len(clocks):break
 assert len(data)==3
 del G,F
 T=velocity(D,80,D.f.sites);N=refined_graph(D,old)
 for i,Y in enumerate(data):
  A=calibrated_graph(N,weights[i,-N[0].shape[1]:],Y,scales[i])
  yield material(D,T,N,weights[i],A,ref,warm[i],second[i])
  del A

from r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target import profile
import r940_external_grid_storage_for_twelve_nested_pressure_grids_and_a_single_physical_trajectory as prior

def calibrated_graph(N,coeff,F,fixed):
 # Evaluation with the already fixed four calibration parameters.
 # No new quadrature over individual strips is made.
 Z,X,Y,J,K,H=F
 w,u,v,t,r,z=[(M@coeff).reshape(X.shape[1:])*1.e-6 for M in N]
 Q=Z+stretch(w*Z)
 U=X+stretch(w*X+u*Z)
 V=Y+stretch(w*Y+v*Z)
 R=J+stretch(w*J+2.*u*X+t*Z)
 S=K+stretch(w*K+v*X+u*Y+r*Z)
 W=H+stretch(w*H+2.*v*Y+z*Z)
 Y=np.array([Q,U,V,R,S,W])*np.exp(fixed[:3])[None,:,None,None]
 return Y+fixed[3]*profile(Y)

def boxes(args,n,az,small):
 knots=np.asarray(args[0].sites)
 if small:
  first=max(0,np.searchsorted(knots,.578875)-2)
  last=min(102,first+3)
 else:first=0;last=102
 width=max(1,850000//(n*(az+1)))
 for l in range(first,last,width):
  for i,(Q,S) in enumerate(assembly(*args,n,az,l,min(l+width,last))):
   yield l,i,Q,S

def local(a,shape):
 b=a.reshape(shape)
 return (b>=maximum_filter(b,size=(3,3),mode='nearest')).ravel()

def solve(args):
 import gc
 training=[(16,960,False),(24,1440,False),(36,1440,False),(19,1680,False),(192,1440,True)]
 tests=[(23,1920,False),(41,1440,False),(64,1200,False),(313,1920,True),(16,960,False)]
 def visit(plan,w,fit):
  tab=[]
  data=[[] for j in clocks]
  for n,az,small in plan:
   rows=[[] for j in clocks]
   for l,i,Q,S in boxes(args,n,az,small):
    old,margin=S
    if fit:
     shape=(-1,az+1)
     ids=np.flatnonzero((old>68.)|(margin<160.)|((old>58.)&local(old,shape))|
                        ((margin<1800.)&local(-margin,shape)))
     data[i].append(np.vstack((Q[:,ids],S[:,ids])))
     a,b,move=old,margin,0.
    else:
     a,b,touch,move=update(Q,S,w[i])
    assert np.isfinite(a).all() and np.isfinite(b).all()
    rows[i].append([old.max(),a.max(),margin.min(),b.min(),move,*Q[:2,a.argmax()],*Q[:2,b.argmin()],Q.shape[1]])
    del a,b,Q,S,old,margin
   for i,r in enumerate(rows):
    mat=np.array(r);top=mat[mat[:,1].argmax()];foc=mat[mat[:,3].argmin()]
    rec=[clocks[i]*.5,n,az,int(small),mat[:,0].max(),top[1],mat[:,2].min(),foc[3],
         mat[:,4].max(),*top[5:7],*foc[7:9],mat[:,9].sum()]
    report('TRAIN' if fit else 'RETEST',clock=rec[0],n=n,az=az,small=small,
           before=rec[4],error=rec[5],before_focus=rec[6],margin=rec[7],move=rec[8],
           location=rec[9:11],focal=rec[11:13],total=rec[13],memory=memory(),elapsed=time.monotonic()-start)
    if n==16 and az==960:
     assert abs(rec[4]-[70.52594478927536,73.5922924471915,73.53980218782398][i])<2.e-5
    tab.append(rec)
  return np.asarray(tab),data
 entry,data=visit(training,None,True)
 weights=[]
 for i,k in enumerate(clocks):
  z=np.concatenate(data[i],axis=1);data[i]=[]
  Q=z[:25];S=z[25:]
  report('SIZE',clock=k*.5,rows=Q.shape[1],memory=memory(),elapsed=time.monotonic()-start)
  test(Q,S)
  weights.append(improve(k,Q,S,np.zeros(size)))
  np.savez_compressed('retained.npz',clocks=clocks[:len(weights)],controls=weights)
  del z,Q,S
  gc.collect()
 result,_=visit(tests,weights,False)
 path=Path('retested.npz')
 np.savez(path,entry=entry,tests=result)
 report('SAVE',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        weights=hashlib.sha256(Path('retained.npz').read_bytes()).hexdigest(),
        tests=hashlib.sha256(result.astype('<f8').tobytes()).hexdigest(),elapsed=time.monotonic()-start)

def test(Q,S):
 chosen=np.unique(np.r_[np.argsort(-S[0])[:8],np.argsort(S[1])[:8]])
 P=Q[:,chosen]
 r=np.random.default_rng(957)
 z=r.normal(size=size)
 dt=.0005
 a,b=inspect(P,z*dt)[:2]
 c,d=inspect(P,-z*dt)[:2]
 errors=[]
 for focal,change in [(False,c-a),(True,(b-d)*curvature_weight)]:
  W,y=material_rows(P,np.zeros(size),focal)
  e=np.abs((W@z)-change/(2.*dt))
  errors.append([float(e.max()),float(np.max(np.abs(W@z)))])
 report('DIFFERENTIAL',errors=errors)

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 base=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 x=np.zeros((143,base.shape[1]));x[::2]=base;x[1::2]=.5*(base[1:]+base[:-1])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in fine],angular=40)
 which=[0,6,8,18,44,48,75,90,142]

 path=Path('quarter-interior.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='16cf664b47df1e58d266de9fb1d26fc4e7bd5f01694d8a5889398518d7cb0811'
 with np.load(path,allow_pickle=False) as P:
  params=P['params'];weights=P['controls'];assert list(P['which'])==which

 path=Path('hermite-center.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='793af97adad1875fbb03fd5829981c45737b1ed36eb614ec668116d006c7f4a2'
 D,data=input_poses(setup,old,plan,x,[142],7,1200,params[-1:])
 with np.load(path,allow_pickle=False) as P:ref,common=common_tensor(D,data[-1],P)
 del D,data

 path=Path('all-times.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='5a037bf487232f6568c56db2b4f056385299cbb68d6f64b441579e033275cd95'
 with np.load(path,allow_pickle=False) as P:
  params=P['retained']
 params=params[clocks]
 path=Path('radial.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='57cc3e6dfda3e704fd097f18eb07a5e3892cd70d909ee99065a1d05b5738cef3'
 with np.load(path,allow_pickle=False) as P:
  assert np.array_equal(P['params'][:3],params) and list(P['clocks'][:3])==clocks
  weights=P['controls'][:3]
  scales=P['calibration'][:3]
 path=Path('earlier.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='436b439fcb749d585a576012d6b68d1cf45c6d3a0881066aab341f3fb4651b07'
 with np.load(path,allow_pickle=False) as P:
  assert list(P['clocks'])==clocks
  warm=P['controls']
 path=Path('accepted-dense.npz')
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='31466a74e595592c991ebee94c64c3e14143067281bf4c387b841a36742b4675'
 with np.load(path,allow_pickle=False) as P:
  assert list(P['clocks'])==clocks
  second=P['controls']
 solve((setup,old,plan,x,params,ref,weights,scales,warm,second))
if __name__=='__main__':main()