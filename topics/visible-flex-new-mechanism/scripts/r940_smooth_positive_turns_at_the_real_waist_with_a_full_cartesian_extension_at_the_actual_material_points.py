"""Extend the smooth positive-turn replacement using a true spatial
cutoff and the actual old position data, and measure the resulting
quadratic-form and curvature costs. Numerical diagnostics only.
"""
from r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target import (
 np,sys,time,start,json,hashlib,Path,report,Files,input_poses,refined_graph,
 stretch,velocity,physical,memory,common_tensor,transport,dot,norm,sym_frame,sp)
from r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target import Domain,basis as geometry_basis,calibrated
from r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls import physical as seed

from scipy.ndimage import maximum_filter
from scipy.optimize import minimize
import gc

R=.29866
fweight=.0015
margin=56.
tolerance=58.
stretch_unit=0.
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

def direction(G,E):
 a,b,c=G.T
 t=E.T
 sign=np.where(t[0]<0.,-1.,1.)
 w=.5*np.arctan2(sign*t[2],sign*t[1])
 y=np.sin(w)*np.sqrt(a/(a*c-b*b))
 x=np.cos(w)/np.sqrt(a)-b/a*y
 return x,y,sign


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

def dot3(a,b):return np.sum(a*b,axis=-1)
def tensor(Y):
 U,V=Y[:,1],Y[:,2]
 return np.stack([dot3(U,U),dot3(U,V),dot3(V,V)],axis=1)
def facts(Y,H):
 U,V=Y[:,1],Y[:,2]
 G=tensor(Y)
 normal=np.cross(U,V)
 normal/=np.sqrt(dot3(normal,normal))[:,None]
 sec=np.stack([dot3(Y[:,j],normal) for j in (3,4,5)],axis=1)
 e=np.stack(sym_frame(H.T,(G-H).T),axis=1)*1.e6
 k=np.stack(sym_frame(G.T,sec.T),axis=1)
 def norm(a):return abs(a[:,0])+np.hypot(a[:,1],a[:,2])
 return norm(e),1.e6*(R*norm(k)-1.),e,k,G,normal

def partial(Y,H,focal):
 cost,curv,e,k,G,N=facts(Y,H)
 x,y,sign=direction(G if focal else H,k if focal else e)
 x=x[:,None];y=y[:,None];s=sign[:,None]
 X,W=Y[:,1],Y[:,2]
 V=x*X+y*W
 grad=np.zeros_like(Y)
 if not focal:
  grad[:,1]=2.e6*s*x*V;grad[:,2]=2.e6*s*y*V
  return grad,cost
 Z=x*x*Y[:,3]+2.*x*y*Y[:,4]+y*y*Y[:,5]
 a,b,c=G.T;det=a*c-b*b
 m=dot3(Z,X);n=dot3(Z,W)
 u=((m*c-n*b)/det)[:,None];v=((n*a-m*b)/det)[:,None]
 out=R*s*N;q=2.*(1.+1.e-6*curv[:,None])*V
 grad[:,1]=-x*q-u*out;grad[:,2]=-y*q-v*out
 grad[:,3]=x*x*out;grad[:,4]=2.*x*y*out;grad[:,5]=y*y*out
 return grad*(1.e6*fweight),fweight*(curv+margin)

def setup_grid(P,stage):
 grid(stage[0],stage[1],P[0,2],axis_scale,True)
 return design(P)

def spatial_map(P,stage):
 ids,G=setup_grid(P,stage)
 col=np.broadcast_to(ids[:,None],G.shape).transpose(0,1,3,2)
 M=sp.csr_matrix((G.transpose(0,1,3,2).ravel(),col.ravel(),np.arange(0,G.size+1,16)),
      shape=(len(P)*18,block))
 M.sum_duplicates();M.eliminate_zeros()
 return M

def interp(t):
 i=min(int(t),70)
 return i,t-i

def pose(F):
 return np.moveaxis(F.reshape(6,3,-1),-1,0).copy()

def visit(inputs,n,az,steps,fields,lo=0.,hi=71.):
 global axis_scale
 setup,old,plan,base=inputs
 width=max(1,63000//(n*(az+1)))
 for first in range(0,102,width):
  if setup.sites[first]>.268:break
  last=min(first+width,102)
  D=Domain(setup,setup.sites[first:last+1],az,n)
  G=geometry_basis(D,old,False)
  r,p=np.meshgrid(D.N.v,D.N.phi,indexing='ij')
  P=np.stack([np.broadcast_to(a,r.shape).ravel() for a in (r,p,D.N.L,D.lam)],axis=-1)
  if not first:axis_scale=float(P[0,3])
  delta=patch(P)
  for k,t,F in seed(D,plan,1):
   if k+t==71:break
  assert k+t==71
  Y=pose(F+G.apply(base[71]))+delta
  H=tensor(Y);mid=Y
  if first==0:
   assert np.max(abs(Y[:az+1,0]-Y[az::-1,0][:,[1,0,2]]))<1.e-8
  maps=[(spatial_map(P,stage),z) for stage,z in fields]
  for k,t,F in seed(D,plan,steps):
   s=k+t
   assert 0.<=s<=71.
   if s<lo or s not in (0.,1.,9.,22.,35.,43.,51.,59.,64.,70.):continue
   if s>hi:break
   X=pose(F+G.apply((1.-t)*base[k]+t*base[k+1]))
   Y=X+max(0.,1.-128.*(71.-s))*delta
   for M,z in maps:
    w=(1.-t)*z[k]+t*z[k+1]
    Y=Y+(M@w).reshape(-1,6,3)+X*(stretch_unit*w[-3:])
   yield first,s,P,X,Y,H,mid
  del X,Y,F,P,H,maps,G,delta,D
  gc.collect()

HPI=.5*np.pi
nodes,weights=np.polynomial.legendre.leggauss(8)
nodes=(nodes+1.)/2.;weights=weights/2.
def rates(angles,width,s0,s):
 # Even reflection of the piecewise constant rate followed by
 # convolution with a normalized uniform interval. The new turn is
 # a piecewise quadratic integral, with its end values exact.
 L=s0[-1]
 def old(x):
  return np.where(x<0.,-1.,1.)*np.where(abs(x)>L,2.*HPI-
        np.interp(2.*L-abs(x),s0,angles),np.interp(abs(x),s0,angles))
 knots=np.unique(np.r_[0.,L,np.clip(np.r_[s0+width,s0-width,-s0+width,2*L-s0-width],0.,L)])
 K=(old(knots+width)-old(knots-width))/(2.*width)
 theta=np.r_[0.,np.cumsum(.5*(K[1:]+K[:-1])*np.diff(knots))]
 assert abs(theta[-1]-HPI)<1.e-11
 i=np.clip(np.searchsorted(knots,s)-1,0,len(knots)-2)
 dq=s-knots[i]
 t=np.interp(s,knots,K)
 a=theta[i]+.5*(K[i]+t)*dq
 return np.stack((a,t))
def cap(s,L):
 # The smooth reference turn, for restoring the first axis difference.
 A=1./.32;b=.19;w=.020;c0=(HPI-b*L)/(A-b)
 y=np.clip(s-c0+w,0.,2*w)
 return np.stack([b*s+(A-b)*(np.minimum(s,c0-w)+y-y*y/(4.*w)),A-(A-b)*y/(2*w)])
def turn(field,V,az,radius,t,goal):
 # Aggregate arclength with cubic Hermite speed, derivative at knots.
 p=np.linspace(0.,HPI,az+1)
 d=V[:,2];a=V[:,5]
 g=np.linalg.norm(d,axis=1)
 h=dot3(d,a)/g
 delta=axis_scale*HPI/az
 lens=delta*((g[1:]+g[:-1])*.5+delta*(h[:-1]-h[1:])/12.)
 s=np.r_[0.,np.cumsum(lens)]
 L=s[-1]; J=az//240
 assert s[0]==0 and 1.53439<L<1.53441 and az%240==0
 r=np.r_[s,(s[:-1,None]+lens[:,None]*nodes).ravel()]
 W=rates(field,radius,s[::J],r)
 E=cap(r,L)
 def evaluate(x):
  theta,k=W+x*(E-W)
  b=theta[len(p):].reshape(-1,len(weights))
  X=np.r_[np.cumsum(((np.sin(b)@weights)*lens)[::-1])[::-1],0.]
  Y=np.r_[0.,np.cumsum((np.cos(b)@weights)*lens)]
  return X,Y,theta[:len(p)],k[:len(p)]
 if not t:
  from scipy.optimize import brentq
  def fun(x):
   X,Y,*_=evaluate(x)
   return X[0]-Y[-1]-goal
  value=brentq(fun,-.25,1.)
 else:value=0.
 X,Y,theta,k=evaluate(value)
 z=np.zeros_like(X)
 T=np.stack([-np.sin(theta),np.cos(theta),z],axis=1)
 N=np.stack([-np.cos(theta),-np.sin(theta),z],axis=1)
 return np.stack((np.stack([X,Y,z],axis=1),g[:,None]*T,(k*g*g)[:,None]*N+h[:,None]*T),axis=1),k,value

def displacement(P,Y,item,w):
 # Multiply the horizontal waist displacement by a transverse cutoff.
 az=len(item)
 x,p,L,M=P.T
 h=np.minimum(x/w,1.);u=1.-h
 f=u**3*(1.+3.*h+6.*h*h)
 a=-30.*u*u*h*h/(w*L);b=60.*h*u*(h-u)/(w*L)**2
 q=axis_scale/M
 F,G,J=np.moveaxis(item,1,0)
 def A(t,x):
  return (t.reshape(-1,az,1)*x[None,:,:]).reshape(-1,3)
 return np.stack([A(f,F),A(a,F),A(f*q,G),A(b,F),A(a*q,G),A(f*q*q,J)],axis=1)

def check(P,F,H):
 err,c,e,k,G,N=facts(F,H)
 m,n,r=np.stack([e[:,0]+e[:,1],e[:,2],e[:,0]-e[:,1]])
 i,j=err.argmax(),c.argmax()
 return [float(err[i]),*P[i,:2],float(1.+1.e-6*c[j]),*P[j,:2],
         abs(m).max(),abs(n).max(),abs(r).max(),np.linalg.norm(F[:,0],axis=1).max()]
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


 z=Path('closest-turns.npz')
 assert hashlib.sha256(z.read_bytes()).hexdigest()=='a575ead0eddf2978d8458a0142bd1ca99e5cf727ba0c31f55c96081abae4511b'
 with np.load(z,allow_pickle=False) as m:
  proposals=m['angles'][0,0]
  data=m['poses'][0]
 az=720
 turns={};details={};records={}
 for first,s,P,X,Y,H,Z in visit(inputs,4,az,1,[]):
  if first==0:
   led=np.max(abs(X[:az+1:3,0,:2]-data[:,int(s)]))
   assert led<1.e-7,led
   w=X[:az+1][:,[0,2,5],:]
   U=Z[:az+1]
   A=facts(U,H[:az+1])[3]
   demand=R*(A[:,1]**2+A[:,2]**2-A[:,0]**2)
   for r in (.0015,.006,.024,.054):
    F,k,q=turn(proposals[int(s)],U,az,r,s,w[0,0,0]-w[-1,0,1])
    W=F-w
    turns[s,r]=W
    details[s,r]=[np.linalg.norm(x,axis=1).max() for x in np.moveaxis(W,1,0)]+[
                   k.min(),k.max(),(k-demand).min(),F[0,0,0]-F[-1,0,1],q]
    report('WAIST',clock=s,width=r,detail=details[s,r],actual=led)
  for r in (.0015,.006,.024,.054):
   for v in (.03125,.075,.15,.26):
    if P[0,0]>=v:continue
    W=displacement(P,Y,turns[s,r],v)
    price=check(P,Y+W,H)
    records.setdefault((s,r,v),[]).append(price)
  if s==70.:report('STEP',first=first,max_v=P[:,0].max(),elapsed=time.monotonic()-start)
 def join(records):
  c=max(records,key=lambda x:x[0]);e=max(records,key=lambda x:x[3])
  return c[:3]+e[3:6]+np.max(np.array(records)[:,6:],axis=0).tolist()
 res=[list(key)+[details[key[:2]]]+join(row) for key,row in records.items()]
 for t in sorted(set(x[0] for x in res)):
  B=[x for x in res if x[0]==t]
  C=[x for x in B if x[3][5]>0. and x[3][4]*R<1.]
  report('LEAST',clock=t,energy=min(B,key=lambda x:x[4]),curve=min(B,key=lambda x:x[7]),
         feasible=min(C,key=lambda x:x[7]) if C else [])
 raw=json.dumps(res,separators=(',',':'),default=float).encode()
 Path('extent.json').write_bytes(raw)
 report('SAVE',size=len(res),sha=hashlib.sha256(raw).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()