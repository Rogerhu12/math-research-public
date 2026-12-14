"""Three mirror traces against the frozen induced metric at clock 71.
Measure the full change of the mean tangent over adjacent arcs using
the signed curvature interval. Independent sampled diagnostics only.
"""
from r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target import (
 np,sys,time,start,json,hashlib,Path,report,Files,input_poses,refined_graph,
 stretch,velocity,physical,memory,common_tensor,transport,dot,norm,sym_frame,sp)
from r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target import Domain,basis as geometry_basis,calibrated
from r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls import physical as seed

from scipy.ndimage import maximum_filter
from scipy.optimize import minimize
import gc

times=[0,30,35,71]
R=.29881
fweight=.0015
margin=60.
tolerance=79.
stretch_unit=1.e-7
width=.012
frac=.42
base=np.arcsinh(1./width)
def geodesic(r):
 t=1./np.hypot(r,width)
 return (1.-frac)*r+frac/base*np.arcsinh(r/width),1.-frac+frac/base*t,-frac/base*r*t**3

def grid(radial,angular,L,C,fixed):
 global nr,na,block,size,symmetry,amplitude,lock
 nr=radial;na=angular
 block=3*(nr+1)*(na+1)+3
 size=block*(3 if fixed else 4)
 lock=fixed
 # Physical coefficient amplitudes depend only on their own indices.
 x=np.linspace(0.,1.,50001)
 r=np.interp(np.arange(nr+1)/nr,geodesic(x)[0],x)
 amplitude=1.7e-6/np.hypot(nr*geodesic(r)[1]/L,2.*na/(np.pi*C*np.maximum(1.-r,1./nr)))
 # A single independent jet across the quarter turn of the middle.
 ids=np.arange(block)
 q=ids[:-3].reshape(nr+1,na+1,3)
 q[:,:,1]=q[:,::-1,0].copy()
 q[:,:,2]=np.minimum(q[:,:,2],q[:,::-1,2])
 ids[-2]=ids[-3]
 symmetry=ids

def basis(x):
 y=1.-x
 def mat(*a):return np.stack(a,axis=1)/6.
 return [mat(y**3,4.-6.*x*x+3.*x**3,4.-6.*y*y+3.*y**3,x**3),
         mat(-3.*y*y,-12.*x+9.*x*x,12.*y-9.*y*y,3.*x*x),
         mat(6.*y,-12.+18.*x,-12.+18.*y,6.*x)]


def design(P):
 r,p,L,M=P.T
 y,g,d2=geodesic(r)
 u=np.clip(y*nr,0.,nr)
 v=np.clip(p*na*(2./np.pi),0.,na)
 i=np.minimum(nr-1,u.astype(np.int32));j=np.minimum(na-1,v.astype(np.int32))
 wr=basis(u-i);wa=basis(v-j)
 a=i[:,None]+np.arange(-1,3);b=j[:,None]+np.arange(-1,3)
 c=abs(a);d=np.minimum(abs(b),2*na-b)
 interior=(c<=nr-2)[:,:,None]
 signs=np.stack([np.broadcast_to(np.sign(na-b)[:,None,:],(len(r),4,4)),
                 np.broadcast_to(np.sign(b)[:,None,:],(len(r),4,4)),
                 np.broadcast_to(np.sign(a)[:,:,None],(len(r),4,4))],axis=3)*interior[:,:,:,None]
 c=np.minimum(nr,c)
 ids=(c[:,:,None]*(na+1)+d[:,None,:])*3
 ids=ids[:,:,:,None]+np.arange(3)
 H=[]
 for x,y in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
  h=wr[x]*(nr*g/L)[:,None]**x
  if x==2:h+=wr[1]*(nr*d2/(L*L))[:,None]
  k=wa[y]*(2.*na/(np.pi*M))[:,None]**y
  H.append(((amplitude[c]*h)[:,:,None]*k[:,None,:])[:,:,:,None]*signs)
 return ids.reshape(len(r),16,3),np.stack(H,axis=1).reshape(len(r),6,16,3)

def offset(s,ids):
 if s==3:return symmetry[ids]+s*block
 return ids+s*block

def evaluate(P,A,z):
 # P point rows, A coordinates (point,pose,jet,axis).
 Y=A.copy()
 if not np.any(z):return Y
 for i in range(0,len(P),18000):
  t=slice(i,i+18000)
  ids,H=design(P[t])
  for s in range(3 if lock else 4):
   w=z[offset(s,ids)]
   u=z[offset(s,np.arange(block-3,block))]
   Y[t,s]+=np.einsum("plba,pba->pla",H,w)+A[t,s]*(stretch_unit*u)
 return Y

def dot3(a,b):return np.sum(a*b,axis=-1)

def geom(Y):
 Z,X,W,A,B,C=np.moveaxis(Y,2,0)
 g=np.stack([dot3(X,X),dot3(X,W),dot3(W,W)],axis=1)
 N=np.cross(X,W);N/=np.sqrt(dot3(N,N))[:,:,None]
 sec=np.stack([dot3(A,N),dot3(B,N),dot3(C,N)],axis=1)
 return g,N,sec

def facts(Y):
 g,N,sec=geom(Y)
 curv=np.stack([np.asarray(sym_frame(g[:, :,i].T,sec[:,:,i].T)).T for i in range(4)],axis=1)
 err=np.stack([np.asarray(sym_frame(g[:,:,3].T,(g[:,:,i]-g[:,:,3]).T)).T for i in range(3)],axis=1)*1.e6
 def norm(T):return abs(T[:,:,0])+np.hypot(T[:,:,1],T[:,:,2])
 return norm(err),(R*norm(curv)-1.)*1.e6,g,N,err,curv

def fields(inputs,n,az):
 setup,old,plan,x=inputs
 width=1 if n==1 else max(1,225000//(n*(az+1)))
 for first in range(0,102,width):
  last=min(first+width,102)
  D=Domain(setup,setup.sites[first:last+1],az,n)
  G=geometry_basis(D,old,False)
  data=[]
  for k,t,F in seed(D,plan,1):
   if k+t not in times:continue
   i=len(data)
   assert times[i]==k+t
   data.append(F+G.apply(x[times[i]]))
  assert len(data)==4
  del G,F
  r,p=np.meshgrid(D.N.v,D.N.phi,indexing='ij')
  P=np.stack([np.broadcast_to(a,r.shape).ravel() for a in (r,p,D.N.L,D.lam)],axis=-1)
  A=np.array(data).reshape(4,6,3,-1).transpose(3,0,1,2).copy()
  del data,D,r,p
  if first==0:
   err=np.max(abs(A[:az+1,3,0]-A[az::-1,3,0][:,[1,0,2]]))
   report('BASE',n=n,az=az,exchange=err,delta=A[0,0,0,0]-A[az,0,0,1],L=P[0,2],M=P[0,3])
   assert err<1.e-8
  yield P,A
  del A,P

R=.298645
def cumsum(x,y):
 return np.r_[0.,np.cumsum(.5*np.diff(x)*(y[:-1]+y[1:]))]
def trace(rows,i,res):
 from scipy.interpolate import CubicSpline
 letter=['xy','xz','yz'][i]
 P=np.concatenate([p for p,F in rows]);Y=np.concatenate([F for p,F in rows])
 pos=Y[:,:,0];g,n,H=geom(Y)
 flag=(i==0)
 a,b=((2,0) if flag else (0,2));f=2 if flag else 1
 k=H[:,a]/g[:,a]
 cross=H[:,b]/g[:,b]
 K=k*cross
 ratio=np.max(abs(g[:,1])/np.sqrt(g[:,0]*g[:,2]))
 sec=np.max(abs(H[:,1])/np.sqrt(g[:,0]*g[:,2]))
 labels=P[:,1 if flag else 0]
 arclength=[0,1] if i==0 else [i-1,2]
 tangent=Y[:,:,f][:,:,arclength]
 alpha=np.unwrap(np.arctan2(-tangent[:,:,0],tangent[:,:,1]),axis=0)
 # P columns store the true derivative scale factors.
 speed=np.sqrt(g[:,a])*P[:,3 if flag else 2,None]
 arc=cumsum(labels,speed[:,3])
 total=arc[-1]
 signed=np.sign(k[:,3])
 lo=np.where(signed>0.,R*abs(K[:,3]),-1./R)
 hi=np.where(signed<0.,-R*abs(K[:,3]),1./R)
 alpha0=cumsum(arc,lo);alpha1=cumsum(arc,hi)
 lo2=cumsum(arc,alpha0);hi2=cumsum(arc,alpha1)
 def angle_error(h):
  # For the average angle and chord direction on an interval of length h.
  return np.arctan((h/R)**3/(144.*(1.-(h/R)**2/24.)))
 def norm2(y):return np.sqrt(dot3(y,y))
 stations=24576
 ss=np.linspace(0.,total,stations+1)
 f0=CubicSpline(arc,lo2)(ss);f1=CubicSpline(arc,hi2)(ss)
 rec=[]
 for m in range(4):
  y=CubicSpline(arc,pos[:,m][:,arclength],axis=0)(ss)
  peak=0.;best=None
  for step in [10,13,16,21,27,36,47,61,80,105,138,180,236,310,405,530,690,904,1152,1456,1800,2210]:
   h=step*total/stations
   if h>R*.89:continue
   z=y[step:]-y[:-step];p=z[:-step];q=z[step:]
   shift=np.arctan2(p[:,0]*q[:,1]-p[:,1]*q[:,0],dot3(p,q))
   shortest=np.minimum(norm2(p),norm2(q))
   def diff(f):return (f[2*step:]-2.*f[step:-step]+f[:-2*step])/h
   low=diff(f0);high=diff(f1)
   miss=np.maximum(0.,np.maximum(low-shift,shift-high))
   cut=shortest*.5*np.sin(.5*np.maximum(miss-2.*angle_error(h),0.))
   at=cut.argmax()
   if best is None or cut[at]>peak:
    peak=cut[at];t=ss[at+step]
    best=[float(q) for q in [h,t,*np.interp([t-h,t,t+h],arc,labels),low[at],shift[at],high[at],angle_error(h)]]
  d0=np.maximum(lo-k[:,m],k[:,m]-hi)
  violation=d0.clip(min=0.)
  mismatch=cumsum(arc,(signed*k[:,m]<0.).astype(float))[-1]
  L=cumsum(labels,speed[:,m])[-1]
  rec.append(dict(clock=times[m],length=L,delta=L-total,lower=peak,where=best,integral=cumsum(arc,violation)[-1],
    mismatch=mismatch,violation=violation.max(),foot=labels[violation.argmax()],end=alpha[-1,m],
    turn=abs(cumsum(labels,k[:,m]*speed[:,m])-(alpha[:,m]-alpha[0,m])).max()))
 details=dict(plane=letter,grid=res,points=len(labels),last=labels[-1],length=total,orient=alpha[0,3],
  lower=alpha0[-1],upper=alpha1[-1],mixed=ratio,mixed_second=sec,
  zeros=labels[:-1][signed[:-1]*signed[1:]<=0.].tolist(),curvature=[k[:,3].min(),k[:,3].max()],
  Gauss=[K[:,3].min(),K[:,3].max()],poses=rec)
 report('ARCS',**details)
 return details
def analyze(inputs,stages,coef,n,az):
 waist=[];side=[[],[]]
 for res in [(1,az),(n,12)]:
  for P,A in fields(inputs,*res):
   if P[0,0]==0.:scale=P[0,3]
   if res[0]==1:
    cuts=[(P[:,0]==0.,waist)]
   else:
    cuts=[(P[:,1]==0.,side[0]),(P[:,1]==np.pi/2,side[1])]
   for sl,save in cuts:
    if not sl.any():continue
    Q=P[sl];F=A[sl]
    for stage,z in zip(stages,coef):
     grid(stage[0],stage[1],Q[0,2],scale,stage[2])
     F=evaluate(Q,F,z)
    save.append((Q,F))
   if res[0]==1:break
 return [trace(data,i,(n,az)) for i,data in enumerate([waist,*side])]
def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 base=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'

 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in fine],angular=40)

 inputs=setup,old,plan,base

 records=[]
 stages=[(180,80,False),(420,200,True),(800,360,True)]
 src=Path('four-poses.npz')
 assert hashlib.sha256(src.read_bytes()).hexdigest()=='4eab65b6a04e6480dba0492c0d99ab4f77ec4dd591123932fa8247f6e1e82468'
 with np.load(src,allow_pickle=False) as f:
  assert np.array_equal(f['stages'],np.array(stages))
  coef=[f['level%d'%i] for i in range(3)]
 for n,az in [(96,3840),(192,7680)]:
  records.extend(analyze(inputs,stages,coef,n,az))
 data=json.dumps(records,sort_keys=True,default=float).encode()
 Path('summary.json').write_bytes(data)
 report('SAVE',json=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()