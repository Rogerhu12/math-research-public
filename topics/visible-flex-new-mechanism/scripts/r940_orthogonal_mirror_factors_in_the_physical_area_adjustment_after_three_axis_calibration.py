"""Adjust physical area by world fields that fix all three mirrors.
The diagnostic solves the sampled arc equations first and then the
scalar area equation on each geometry. An independent grid checks
all six jets and the full physical area by new quadrature.
"""
from r940_equivariant_world_cubic_deformations_of_the_forty_span_positions_and_the_independent_focal_retest import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,whiten,corrected,dot,factor,basis,pack,ambient,witness,ThreadPoolExecutor)
from r940_signed_quadratic_midpoint_weights_in_the_coupled_physical_pressure_solve import kernel,blend


def compute(setup,grid,plan,controls,n,az,steps):
 D=Domain(setup,setup.sites,az,n)
 V=basis(D,grid,False)
 # Open radial end at the polar chart. Integrate each radial
 # interpolation polynomial on the left n labels of the fine span.
 m,p=V.shape
 a=np.arange(n,dtype=float)
 wt=np.linalg.solve((a[None,:]/n)**a[:,None],1./(a+1.))
 dr=np.kron(np.diff(setup.sites),wt)*D.N.L
 # Each original angular span uses a full closed Newton-Cotes
 # rule. Combine endpoint weights at the common knots.
 div=az//240
 assert div*240==az
 a=np.arange(div+1,dtype=float)
 co=np.linalg.solve((a[None,:]/div)**a[:,None],1./(a+1.))
 da=np.zeros(az+1)
 for j in range(240):da[j*div:j*div+div+1]+=co
 da*=D.N.C*np.pi/480.
 edges=[(np.arange(m),np.zeros(m,dtype=int),1,dr),
        (np.arange(m),np.full(m,p-1),1,dr),
        (np.zeros(p,dtype=int),np.arange(p),2,da)]

 out=[];height=[];maximum=0.;init=0.
 dr=np.asarray(dr)*D.N.radial[:,0]
 for k,(l,t,F,Z) in enumerate(corrected(D,V,plan,controls,steps)):
  speeds=[(F[q][:,i,j]**2,w) for i,j,q,w in edges]
  if k==0:
   target=np.array([2.286706,2.286706,da@np.sqrt(speeds[2][0].sum(axis=0))])
  z=np.zeros(3)
  for rep in range(4):
   rows=[];error=[]
   scales=np.exp(2.*z)
   for goal,(P,w) in zip(target,speeds):
    A=scales[:,None]*P;v=np.sqrt(A.sum(axis=0))
    length=w@v
    rows.append(A@(w/v)/length)
    error.append(np.log(goal/length))
   z+=np.linalg.solve(np.array(rows),error)
  maximum=max(maximum,float(np.max(abs(error))))
  out.append(z)

  yield k,z,F,D,V,dr,da

def profile(U,width,radial,jets):
 # u_i = x_i b_j b_k or x_i times the product of all three
 # factors.  Use exact first and second differentials of the map.
 X=U[0];p=X*X;d=width**2
 B=p/(p+d);G=2.*d*X/(p+d)**2
 R=[B,G*U[1],G*U[2]]
 if jets:
  K=2.*d*(d-3.*p)/(p+d)**3
  for j,(a,b) in enumerate([(1,1),(1,2),(2,2)],3):
   R.append(K*U[a]*U[b]+G*U[j])
 else:U=U[:3]
 def multiply(P,Q):
  T=[P[0]*Q[0]]
  for i in (1,2):T.append(P[0]*Q[i]+P[i]*Q[0])
  if jets:
   for j,(a,b) in enumerate([(1,1),(1,2),(2,2)],3):
    T.append(P[0]*Q[j]+P[j]*Q[0]+P[a]*Q[b]+P[b]*Q[a])
  return np.asarray(T)
 F=np.asarray(R)
 W=multiply(np.roll(F,1,axis=1),np.roll(F,2,axis=1))
 if radial:W=multiply(W,F)
 return multiply(U,W)

def volume(X,dr,da):
 W=np.cross(X[1],X[2],axis=0)
 Q=np.sqrt(dot(W,W))
 return 8.*dr@Q@da

def price(X,V,dr,da):
 W=np.cross(X[1],X[2],axis=0)
 Z=np.cross(V[1],X[2],axis=0)+np.cross(X[1],V[2],axis=0)
 Q=np.sqrt(dot(W,W))
 return float(8.*dr@(dot(W,Z)/Q)@da)

def reach(Y):
 _,a,b,p,q,s=Y
 A=dot(a,a);B=dot(a,b);C=dot(b,b)
 D=A*C-B*B;N=np.cross(a,b,axis=0)/np.sqrt(D)
 P=dot(N,p);Q=dot(N,q);R=dot(N,s)
 h=.5*(A*R+C*P-2.*B*Q)/D
 k=(P*R-Q*Q)/D
 return float(1./(abs(h)+np.sqrt(np.maximum(0.,h*h-k))).max())

def trial(setup,grid,plan,controls,n,az,steps,solutions=None):
 build=solutions is None
 options=[(w,b) for w in [.18,.27,.40,.60] for b in (False,True)]
 base=[];slope=[];focus=[];times=[]
 for k,z,F,D,V,dr,da in compute(setup,grid,plan,controls,n,az,steps):
  Y=F*np.exp(z)[None,:,None,None]
  a=volume(Y,dr,da)
  current=k/steps
  base.append(a);times.append(current)
  if build:
   slope.append([price(Y,profile(Y,w,b,False),dr,da) for w,b in options])
  else:
   sel=solutions['choice'];d=solutions['raw']
   g=solutions['gain']
   h=solutions['target']
   P=profile(Y,*options[sel],True)
   m=price(Y,P,dr,da)
   v=(h-a)/m
   X=Y+v*P
   tail=volume(X,dr,da)
   u=v+(h-tail)/price(X,P,dr,da)
   X=Y+u*P
   d.append((float(a),float(m),float(v),float(u)))
   g.append((float(volume(X,dr,da)/h-1.),float(reach(X)),float(np.sqrt(dot(X[0],X[0])).max())))
 if build:
  s=np.array(slope)
  B=np.asarray(base)
  target=B[0]
  x=(target-B[:,None])/s
  report('RAW',n=n,az=az,steps=steps,initial=B[0],low=B.min(),high=B.max(),
         times=[times[B.argmin()],times[B.argmax()]],ppm=1.e6*(B.max()-B.min())/(B.max()+B.min()),
         elapsed=time.monotonic()-start,memory=memory())
  cost=[]
  for i,(w,b) in enumerate(options):
   # Penalize rapid derivatives at small widths.
   amp=float(abs(x[:,i]).max())
   q=amp*(1.+.19/w+.04/w**2)
   if s[:,i].min()<=0.:q=1.e10
   report('PROFILE',choice=i,width=w,radial=b,derivative_min=float(s[:,i].min()/target),
          derivative_max=float(s[:,i].max()/target),amplitude=amp,cost=q)
   cost.append(q)
  return dict(choice=int(np.argmin(cost)),target=float(target),raw=[],gain=[])
 info=np.asarray(solutions['raw'])
 result=np.asarray(solutions['gain'])
 report('FITTED',n=n,az=az,steps=steps,choice=solutions['choice'],target=solutions['target'],
        peak=float(abs(result[:,0]).max()),radius=float(result[:,1].min()),
        time=times[result[:,1].argmin()],size=float(result[0,2]),all=float(result[:,2].max()),
        amplitude=float(abs(info[:,3]).max()),low=float(info[:,0].min()),high=float(info[:,0].max()),
        sha256=hashlib.sha256(np.column_stack((times,info,result)).astype('<f8').tobytes()).hexdigest(),
        elapsed=time.monotonic()-start,memory=memory())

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
 settings=trial(setup,old,plan,x,5,480,2)
 trial(setup,old,plan,x,6,720,4,settings)

if __name__=='__main__':main()