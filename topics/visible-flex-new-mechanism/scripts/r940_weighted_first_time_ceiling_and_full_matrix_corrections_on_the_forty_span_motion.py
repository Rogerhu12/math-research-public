"""A single metric with pose-dependent allowances.
An independent full matrix correction at the first and other hard
nodes, including two-sided focal rows. This is a numerical search.
"""
import r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates as fixed
from r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,corrected,
 symmetric,dot,factor,lift,cross,contact,focal,limits,basis,freeze,proposal,project,pack)
import ctypes

def weighted():
 s=fixed.cpp
 helper="""
double bias=0.;
double adjust(int i){return (i%143<9?-1.:1.)*bias;}
extern "C" void priority(double amount){bias=amount;}
"""
 s=s.replace('struct P{',helper+'struct P{')
 s=s.replace('double ap=1.+q*1.e-6,am=1.-q*1.e-6;','')
 s=s.replace('auto r=a[k];','''auto r=a[k];
  double q0=q+adjust(k),ap=1.+q0*1.e-6,am=1.-q0*1.e-6;''')
 s=s.replace('r.a-q)/ap','r.a-q0)/ap').replace('r.a-q)/am','r.a-q0)/am')
 s=s.replace('double t=sign+eps*1.e-6;','')
 s=s.replace('double a=eps+t*z.a-sign*p[j].a;', '''double bound=eps+adjust(j),t=sign+bound*1.e-6;
   double a=bound+t*z.a-sign*p[j].a;''')
 s=s.replace('double q=eps-.015;','double q=eps-.015;double used=eps;')
 s=s.replace('if(!feasible(p,n,q,z))return i;', '''if(!feasible(p,n,q,z)){
   double lo=q,hi=q+bias;
   if(!feasible(p,n,hi,z))return i;
   for(int it=0;it<12;it++){
    P v;double mid=.5*(lo+hi);
    if(feasible(p,n,mid,v)){hi=mid;z=v;}
    else lo=mid;
   }
   q=hi;used=hi+.015;
  }''')
 s=s.replace('u=std::max(u,(p[k].a-q)/g','''double q0=q+adjust(k);g=1.+q0*1.e-6;h=1.-q0*1.e-6;
   u=std::max(u,(p[k].a-q0)/g''')
 s=s.replace('p[k].a+q)/h','p[k].a+q0)/h')
 s=s.replace('p,n,eps,true','p,n,used,true').replace('p,n,eps,false','p,n,used,false')
 s=s.replace('o[5]=it;','o[5]=used;')
 s=s.replace('.01*(d.a*','.32*(d.a*').replace('it<40','it<150').replace('norm<1.e-8','norm<2.e-8')
 for key in ('r.a-q0)/am','r.a-q0)/ap','p[k].a-q0','p[k].a+q0','used,true','used,false'):
  assert key in s,key
 fixed.cpp=s
 fun=fixed.compile_kernel()
 assign=ctypes.CDLL('./centers.so').priority
 assign.argtypes=[ctypes.c_double]
 assign.restype=None
 return fun,assign

def metrics(D,old,plan,x,choices,engine):
 G=basis(D,old,False)
 m,n=G.shape;h=n//2+1
 t=np.empty((m,h,286,3))
 for i,(_,_,F,_) in enumerate(corrected(D,G,plan,x,2)):
  t[:,:,i],t[:,:,i+143]=pack(F,G.mult)
 assert i==142
 solve,assign=engine
 metrics=[]
 for beta in choices:
  assign(beta)
  c=np.empty((m,h,6))
  index=solve(t.ctypes.data,m*h,286,80.,c.ctypes.data)
  assert index==-1,index
  report('CENTER',bias=beta,allowance=c[:,:,5].max(),relaxed=int((c[:,:,5]>80.).sum()),margin=c[:,:,3].min(),step=c[:,:,4].max(),time=time.monotonic()-start,memory=memory())
  C=np.concatenate([c[:,:,:3],c[:,-2::-1,:3]*np.array([1.,-1.,1.])],axis=1)
  C[:,h-1,1]=0.
  a,b,d=np.moveaxis(C*1.e-6,2,0)
  a=a+1.;d=d+1.
  l=np.sqrt(a*(a*d-b*b));r,s,z=G.mult
  metrics.append((r/np.sqrt(a),(a*s-b*r)/l,a*z/l))
 return metrics

def assess(V,F,Z,i):
 e=normop(err(*whiten(F,V.mult)))
 a=V.N.residual(V.X,F,False,False,True)['focus']
 peak=float(e.max()*1.e6)
 dist=float(np.sqrt(dot(Z[0],Z[0])).max())
 focus=float(a[0])
 penalty=max(0.,.08*(focus-.9988),dist-.001)
 radius=gap=0.
 if i==0:
  radius=float(np.sqrt(dot(F[0],F[0])).max())
  gap=float(F[0,0,0,0]-F[0,1,0,-1])
  penalty=max(penalty,radius-1.49328,.8964-gap)
 return peak+1.e6*penalty,[peak,focus,dist,radius,gap]

def project_full(G,Y,i,mu,target,steps):
 # The Gram residual is the full 2 by 2 matrix at each sample.
 # Retain the exact quadratic part at each step.
 H,B,e,W,k,w=G.normal(0 if not i else 1,Y)
 reg=G.reg+.1*sum(A.T@A for A in G.maps[0])
 solve=factor(H+mu*reg)
 WT=W.T.tocsr();BT=[P.T.tocsr() for P in B]
 def adjoint(z):return sum(P@r.ravel() for P,r in zip(BT,z))
 z=e.copy();q=k.copy();s=np.zeros_like(z)
 best=1.e9;winner=np.zeros(G.n)
 for it in range(steps):
  p=project(z,target)
  r=np.minimum(q,w*.9980)
  dx=solve(adjoint(2*p-z-e-s)+WT@(2*r-q-k))
  s=G.squared(dx)
  if np.max(s)>.00036:break
  actual=e+np.asarray([(P@dx).reshape(G.shape) for P in B])+s
  guard=k+W@dx
  z+=1.62*(actual-p);q+=1.62*(guard-r)
  merit=float(normop(actual).max()+max(0.,guard.max(initial=0.)-w*.9982)*4.)
  if merit<best:best=merit;winner=dx
 return winner,it+1,best*1.e6

def solve(i,G,V,Y,F,Z,beta):
 x=np.zeros(G.n)
 old,info=assess(V,F,Z,i)
 report('START',i=i,bias=beta,metric=info)
 for k,(mu,target,steps) in enumerate(((.000025,55.,88),(.0000045,48.,132),(.0000012,43.,165))):
  dx,iterations,merit=project_full(G,Y+G.apply(x),i,mu,target*1.e-6,steps)
  P=V.apply(x);D=V.apply(dx)
  step=0.;trial=None
  for h in (1.,.75,.5,.25,.125,.0625,.03125,.015625):
   B=P+h*D
   cost,meas=assess(V,F+B,Z+B,i)
   if trial is None:trial=meas
   if cost<old:step=h;old=cost;info=meas
   elif step:break
  if step:x=x+step*dx
  report('FIT',i=i,bias=beta,level=k,iterations=iterations,linear=merit,
         step=step,trial=trial,saved=info,elapsed=time.monotonic()-start,memory=memory())
 return x,info

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 engine=weighted()
 base=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 x=np.zeros((143,base.shape[1]));x[::2]=base;x[1::2]=.5*(base[1:]+base[:-1])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in fine],angular=40)
 finer=sorted(set(fine+list(range(0,17))+list(range(69,81))))
 grid=dict(knots=[setup.sites[i] for i in finer],angular=80)
 choices=(0.,12.)
 D=Domain(setup,setup.sites,240,2)
 H=metrics(D,old,plan,x,choices,engine)
 G=basis(D,grid,True)
 A=Domain(setup,setup.sites,480,4)
 K=metrics(A,old,plan,x,choices,engine)
 V=basis(A,grid,False)
 keys=(0,4,8,9,18,30,75,78,90,116)
 records=[];outputs=[]
 for i,((k,t,Y,_),(l,s,F,Z)) in enumerate(zip(
        corrected(D,basis(D,old,False),plan,x,2),
        corrected(A,basis(A,old,False),plan,x,2))):
  assert k==l and t==s
  if i not in keys:continue
  for beta,M,N in zip(choices,H,K):
   G.mult=M;V.mult=N
   u,res=solve(i,G,V,Y,F,Z,beta)
   records.append((i,beta,res));outputs.append(u)
  if i==keys[-1]:break
 file=Path('matrix-node.npz')
 np.savez(file,x=np.asarray(outputs),keys=np.asarray(keys),bias=np.asarray(choices))
 report('SUMMARY',results=records,sha256=hashlib.sha256(file.read_bytes()).hexdigest(),elapsed=time.monotonic()-start)

if __name__=='__main__':main()