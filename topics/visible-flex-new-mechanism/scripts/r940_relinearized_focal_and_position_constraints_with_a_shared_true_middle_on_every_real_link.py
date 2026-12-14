"""All 142 physical links with relinearization of actual signed curvature,
the absolute position change, and the strain relative to the true middle.
The contact rows use the same full Cartesian spline space in all tests.
Only a sampled search. Check nonlinear values independently.
"""
from r940_freeze_the_recovered_physical_middle_and_refine_all_71_displacements import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,
 symmetric,validate,Cart,dot,factor,joint_rows,contact,positions)
import r940_freeze_the_recovered_physical_middle_and_refine_all_71_displacements as trial
from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import (
 cross,pencil)

def distinct(values,threshold,n,limit):
 flat=values.ravel()
 hit=np.flatnonzero(flat>threshold)
 if not len(hit):return
 order=hit[np.argsort(-flat[hit])]
 i,j=np.unravel_index(order,values.shape)
 group=241*(i//n)+240*j//(values.shape[1]-1)
 first=np.unique(group,return_index=True)[1]
 ids=np.sort(first)[:limit]
 return i[ids],j[ids]

def material(V,idx,row):
 i,j=idx
 indices=sorted(row)
 Z={q:joint_rows(V.maps[q][0],i,j) for q in indices}
 mat=0
 for h in range(3):
  W=sum(Z[q].multiply(row[q][h][:,None]) for q in indices)
  mat+=W@V.maps[0][h][2]
 P=sum(V.pol[q,i,j]*row[q][2][:,None] for q in indices)
 return sp.hstack([mat,sp.csr_matrix(P)],format='csr')

def focal(V,Y,R,n,threshold,limit,w,hits):
 _,A,B,P,Q,D=Y
 a=dot(A,A);b=dot(A,B);c=dot(B,B)
 det=a*c-b*b
 N=cross(B,A)/np.sqrt(det)
 h,k,l,top,bottom=pencil((a,b,c),[-R*dot(N,U) for U in (P,Q,D)])
 for sign,principal in ((1.,top),(-1.,bottom)):
  hits[0]=max(hits[0],np.max(sign*principal))
  idx=distinct(sign*principal,threshold,n,limit)
  if idx is None:continue
  i,j=idx
  theta=.5*np.arctan2(np.sqrt(2.)*k[idx],(h-l)[idx])
  if sign<0:theta+=.5*np.pi
  aa=a[idx];bb=b[idx];cc=c[idx];dd=det[idx]
  y=np.sin(theta)*np.sqrt(aa/dd)
  x=(np.cos(theta)-np.sin(theta)*bb/np.sqrt(dd))/np.sqrt(aa)
  z=x*x*P[:,i,j]+2*x*y*Q[:,i,j]+y*y*D[:,i,j]
  normal=N[:,i,j];e=A[:,i,j];f=B[:,i,j]
  s=dot(e,z);t=dot(f,z)
  d1=(cc*s-bb*t)/dd;d2=(aa*t-bb*s)/dd
  tang=x*e+y*f;cur=principal[idx]
  r={1:R*d1*normal-2.*x*cur*tang,2:R*d2*normal-2.*y*cur*tang,
     3:-R*x*x*normal,4:-2.*R*x*y*normal,5:-R*y*y*normal}
  yield w*(sign*cur-.99835),w*sign*material(V,idx,r)

def movement(V,Y,n,hits):
 norm=np.sqrt(dot(Y,Y))
 hits[1]=max(hits[1],float(norm.max()))
 idx=distinct(norm,.000082,n,160)
 if idx is not None:
  i,j=idx
  dx=Y[:,i,j]/norm[idx]
  yield norm[idx]-.000094,material(V,idx,{0:dx})

def assemble(setup,grid,plan,groups,batches,x,az,n,steps,threshold,limit,goal,early):
 D=Domain(setup,setup.sites,az,n)
 masks=prepare(setup,D,plan);V=Cart(D,grid,False)
 C=symmetric(grid)
 if x is not None:
  V.X=V.X+V.apply(x[-1])
  V.mult=create(None,V.X)
  old=V.apply(x[0])
 initial=done=sum(len(r) for r in batches)
 peaks=[0.,0.];where=[0.,0.];hits=[0.,0.]
 focal_count=0;motion_count=0
 def append(e,l,t,P,Q=None):
  nonlocal done
  idx=np.arange(done,done+len(e))
  groups[l].append((idx,1.-t,P))
  if t:groups[l+1].append((idx,t,P@C if l==70 else P))
  if Q is not None:groups[71].append((idx,-1.,Q@C))
  if x is not None:
   e=e-P@((1.-t)*x[l]+t*x[l+1])
   if Q is not None:e=e+Q@x[-1]
  batches.append(e)
  done+=len(e)
 for group,k,t,Y,X,B in D.visit(steps):
  if t==1.:continue
  l=k+43*int(group=='cubic')
  if group=='affine':
   X=update(X,masks,l);B=update(B,masks,l+1);Y=(1.-t)*X+t*B
  Z=D.current[0]
  if x is not None:
   if not t:next_delta=V.apply(x[l+1])
   delta=(1.-t)*old+t*next_delta
   Y=Y+delta;Z=Z+delta[0]
   if abs(t-1.+1./steps)<1.e-9:old=next_delta
  z=contact(V,Y,threshold,limit,n)
  if z is not None:
   e,P,Q=z
   q=int(group=='cubic')
   if e.max()>peaks[q]:peaks[q]=float(e.max());where[q]=float(l+t)
   append(e,l,t,P,Q)
  if not t:
   for e,P in movement(V,Z,n,hits):
    append(e+goal,l,t,P);motion_count+=len(e)
  if not t or x is not None:
   cut=.9967 if early and not t else .99855
   budget=260 if not t else 100
   for e,P in focal(V,Y,setup.cfg['R'],n,cut,budget,.0026,hits):
    append(e+goal,l,t,P);focal_count+=len(e)
 report('SCAN',az=az,n=n,steps=steps,peak=[p*1.e6 for p in peaks],at=where,
        focus=float(hits[0]),movement=float(hits[1]),focal_rows=focal_count,position_rows=motion_count,
        rows=done,added=done-initial,memory=memory(),elapsed=time.monotonic()-start)
 return max(max(peaks),goal+.0026*(hits[0]-.9985),goal+hits[1]-.0001)

def fit(setup,grid,plan,groups,E,cycles,goal,mu):
 D=Domain(setup,setup.sites,60,1)
 mask=prepare(setup,D,plan)
 G=Cart(D,grid,True)
 C=symmetric(grid)
 parts=[]
 denom=np.zeros_like(E)
 for i,Y in enumerate(positions(D,mask)):
  rows=groups[i]
  if not rows:continue
  idx=np.concatenate([p[0] for p in rows])
  coeff=np.concatenate([np.full(len(u),w) for u,w,P in rows])
  B=sp.vstack([P for u,w,P in rows],format='csr')
  groups[i]=[]
  H,_,_,W,limit,w=G.normal(1,Y)
  M=G.maps[0]
  Z=H+.00015*G.reg+.17*sum(A.T@A for A in M)
  if i==71:Z=C.T@(Z@C);W=W@C
  # Each pose has its own response. Every occurrence of the
  # repeated physical middle is fitted by the same coefficients.
  reg=mu*(28. if i==71 else 1.)
  solve=factor(B.T@B+reg*Z+W.T@W)
  parts.append((i,idx,coeff,B,W,limit,w,solve,np.zeros(len(idx)),limit.copy()))
  np.add.at(denom,idx,coeff*coeff)
 assert denom.min()>0.
 x=np.zeros((72,G.n))
 for it in range(cycles):
  residual=E-goal
  motion=E.copy()
  actual=[]
  for i,idx,h,B,W,L,w,solve,a,b in parts:
   r=solve(B.T@a+W.T@(b-L))
   x[i]=C@r if i==71 else r
   u=B@r;v=L+W@r
   np.add.at(residual,idx,h*(2.*u-a))
   np.add.at(motion,idx,h*u)
   actual.append((u,v))
  adjust=np.maximum(residual,0.)/denom
  for part,(u,v) in zip(parts,actual):
   i,idx,h,B,W,L,w,solve,a,b=part
   a+=1.6*(u-a-h*adjust[idx])
   b+=1.6*(np.minimum(2.*v-b,.9985*w)-v)
  if it==0 or (it+1)%20==0:
   report('ROUND',it=it+1,peak=float(motion.max()*1.e6),above=int((motion>goal).sum()),
          memory=memory(),elapsed=time.monotonic()-start)
 return x

def main():
 
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 cycles=int(sys.argv[6]);goal=float(sys.argv[7]);mu=float(sys.argv[8])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 trial.previous=dict(knots=[setup.sites[i] for i in ids],angular=20)
 oldx=trial.oldx=np.load('joint-iterated.npz',allow_pickle=False)['x']
 assert hashlib.sha256(oldx.astype('<f8').tobytes()).hexdigest()=='fceb54d289d63a558c3a6ac30af589452b2ce3ca805dfa27776fbe0c055ddf85'

 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
 report('GRID',moving=True,knots=len(fine),angular=40)
 groups=[[] for _ in range(72)];batches=[];x=None;best=1.e9;saved=None
 phases=[(720,6,2,goal-3.,4500),(600,5,2,goal-1.,2500),(720,7,2,goal-1.,2200),
         (720,6,3,goal-.5,1900),(840,7,3,goal-.25,1600),(960,8,4,goal,1400),
         (960,9,4,goal,1200),(960,10,4,goal,1200)]
 for it,(az,n,steps,cut,limit) in enumerate(phases):
  peak=assemble(setup,grid,plan,groups,batches,x,az,n,steps,cut*1.e-6,limit,goal*1.e-6,it==0)
  if x is not None and peak<best:best=peak;saved=x.copy()
  if it+1==len(phases):break
  E=np.concatenate(batches)
  x=fit(setup,grid,plan,[g[:] for g in groups],E,cycles,goal*1.e-6,mu)
  report('UPDATE',it=it+1,count=len(E),sha256=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest())

 out=Path('curvature-positions.npz')
 np.savez(out,x=saved)
 report('DISPLACEMENT',sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
        controls=hashlib.sha256(saved.astype('<f8').tobytes()).hexdigest())
 del groups,batches
 digest=validate(setup,grid,plan,saved,1080,11,5,[.5,.75,1.])
 report('DONE',sha256=digest,elapsed=time.monotonic()-start)
if __name__=='__main__':main()
