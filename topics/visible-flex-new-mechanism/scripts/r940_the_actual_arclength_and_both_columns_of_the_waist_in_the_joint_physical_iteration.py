"""Couple the full two-column waist Gram, its true integrated length,
and the near-waist Gaussian curvature to the two existing physical
correction layers. Keep all tangential and normal derivatives of the
same first position. Quadrature and sampled blocking tests only.
"""
from r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target import (
 np,sys,time,start,json,hashlib,Path,report,Files,input_poses,refined_graph,
 stretch,velocity,physical,memory,common_tensor,transport,dot,norm,sym_frame,sp)
from r940_all_one_hundred_forty_three_calibrated_physical_knots_and_one_continuous_octant_target import Domain,basis as geometry_basis,calibrated
from r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls import physical as seed

from scipy.ndimage import maximum_filter
from scipy.optimize import minimize
import gc
import r940_the_signed_waist_and_the_product_of_the_two_real_curvatures_against_the_fixed_middle as inner
import r940_both_the_original_meridians_and_the_new_turning_knots_in_one_physical_pose as initial

R=.29866
turn_reserve=.0018
belts=8.
training_angle=720
product_weight=.0015
outer_cap=.9987
fweight=.0015
margin=56.
tolerance=58.
stretch_unit=0.
width=.011
frac=.42
limit=.43
base=np.arcsinh(limit/width)
def geodesic(r):
 t=1./np.hypot(r,width)
 return (1.-frac)*r/limit+frac/base*np.arcsinh(r/width),(1.-frac)/limit+frac/base*t,-frac/base*r*t**3

def grid(radial,angular,L,C,fixed):
 global nr,na,block,size,symmetry,amplitude,lock
 nr=radial;na=angular
 block=3*(nr+1)*(na+1)+3
 size=block*(3 if fixed else 4)
 lock=fixed
 # Physical coefficient amplitudes depend only on their own indices.
 x=np.linspace(0.,limit,50001)
 r=np.interp(np.arange(nr+1)/nr,geodesic(x)[0],x)
 amplitude=np.ones_like(r)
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

def visit(inputs,n,az,steps,fields,lo=0.,hi=71.,added=0):
 global axis_scale
 setup,old,plan,base=inputs
 width=max(1,63000//(n*(az+1)))
 sites=np.asarray(setup.sites)
 if added:
  from scipy.optimize import brentq
  knot=np.asarray([brentq(lambda r:geodesic(r)[0]-k/(32*added),0.,limit,
                      xtol=1.e-16) for k in range(1,32*added)])
  previous=(sites[:-1,None]+np.outer(np.diff(sites),np.arange(n)/n)).ravel()
  oldknot=np.asarray([brentq(lambda r:initial.geodesic(r)[0]-k/40.,0.,initial.limit,
                     xtol=1.e-16) for k in range(1,40)])
  wknot=np.asarray([brentq(lambda r:inner.geodesic(r)[0]-k/16.,0.,inner.limit,
                     xtol=1.e-16) for k in range(1,16)])
  sites=np.unique(np.r_[0.,previous[previous<limit],knot,oldknot[oldknot<limit],wknot,inner.limit,limit])
  n=1
 for first in range(0,len(sites)-1,width):
  if sites[first]>initial.limit:break
  last=min(first+width,len(sites)-1)
  D=Domain(setup,sites[first:last+1],az,n)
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
   if s<lo:continue
   if s>hi:break
   X=pose(F+G.apply((1.-t)*base[k]+t*base[k+1]))
   assert s==0.
   initial.axis_scale=axis_scale
   inner.axis_scale=axis_scale
   Y=X+(initial.spatial_map(P,(40,88))@prior+inner.spatial_map(P,(16,264))@inner_field).reshape(X.shape)
   for M,z in maps:
    w=(1.-t)*z[k]+t*z[k+1]
    Y=Y+(M@w).reshape(-1,6,3)+X*(stretch_unit*w[-3:])
   yield first,s,P,X,Y,H,mid
  del X,Y,F,P,H,maps,G,delta,D
  gc.collect()

from r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates import factor

def sample(inputs,az,sub,clock):
 pieces=[]
 for b,extra in ((az,2),(528,2)):
  for i,t,P,X,Y,H,Z in visit(inputs,sub,b,1,[],clock,clock,extra):
   u=P[:,0]<limit
   pieces.append((P[u],Y[u],H[u],Z[u]))
 P,Y,H,Z=[np.concatenate(u) for u in zip(*pieces)]
 ix=np.flatnonzero(P[:,0]==0.)
 iy=np.flatnonzero(P[:,0]!=0.)
 m=len(ix)
 assert m==az+530
 order=np.r_[ix,iy]
 P,Y,H,Z=[a[order] for a in (P,Y,H,Z)]
 assert abs(P[m-1,1]-np.pi/2.)<1.e-14
 k=facts(Z[:m],H[:m])[3]
 demand=.2992*(k[:,1]**2+k[:,2]**2-k[:,0]**2)+turn_reserve
 assert np.min(demand)>0.
 return P,Y,H,demand

def arc(W):
 A,B,D=W[:,1],W[:,2],W[:,5]
 N=np.cross(A,B);N/=np.linalg.norm(N,axis=1)[:,None]
 return dot3(D,N)/dot3(B,B)
def signed_product(Y,demand,all_data=False):
 m=len(demand)
 U,V=Y[:m,1],Y[:m,2]
 N=np.cross(U,V);N/=np.linalg.norm(N,axis=1)[:,None]
 a=dot3(N,Y[:m,3])/dot3(U,U)
 b=dot3(N,Y[:m,5])/dot3(V,V)
 target=(turn_reserve-demand)/.2992
 scale=np.maximum(.035,np.sqrt(abs(target)))
 gap=a*b-target
 if all_data:
  return dict(near_axis_k=abs(gap).max(),scaled=max(abs(gap)/scale),
    at=int((abs(gap)/scale).argmax()),K=[min(a*b),max(a*b)],target=[min(target),max(target)],
    turns=[min(b),max(b)],radial=[min(a),max(a)],radial_positive=int((a>0.).sum()))
 return max(abs(gap)/scale)
def length_row(Y,H,n):
 # Composite Simpson quadrature on the first angular grid, divisible by 2.
 q=axis_scale*np.pi/(6.*n)*np.r_[1.,np.tile([4.,2.],n//2-1),4.,1.]
 v=Y[:n+1,2]
 speed=np.linalg.norm(v,axis=1)
 delta=float(q@(speed-np.sqrt(H[:n+1,2])))
 return delta,v*(q/speed)[:,None]
def measure(P,Y,H,demand,az=training_angle):
 q,b,c,K,G,N=facts(Y,H)
 h=arc(Y[:len(demand)])-demand
 i,j,k=q.argmax(),b.argmax(),h.argmin()
 return [q[i],1.+1.e-6*b[j],h[k],*P[i,:2],*P[j,:2],P[k,1],np.sqrt(np.mean(q*q)),np.max(np.linalg.norm(Y[:,0],axis=1)),signed_product(Y,demand),q[:len(demand)].max(),length_row(Y,H,az)[0]]

def build(P,stage,factorize=True):
 global maps,jets,reg,mark,flat
 flat=spatial_map(P,stage)
 if not factorize:return
 maps=[[flat[(a*3+j)::18].tocsr() for j in range(3)] for a in range(6)]
 d=np.flatnonzero(P[:,0]==0.)[-1]
 mark=(maps[0][0][0]-maps[0][1][d]).toarray().ravel()
 # Vanishing outer jets, exact mirror parity on all three mirrors.
 # The regularizer is quadratic in actual displacement, first, second.
 reg=sp.csc_matrix((flat.shape[1],flat.shape[1]))
 for row,scale in zip(maps,(.014,.001,.001,1.e-5,1.4142e-5,1.e-5)):
  for A in row:
   reg=reg+(scale**2)*(A.T@A)
 reg=reg.tocsc()

def lin(a,v,ids=None):
 # Contract one Cartesian differential with a three-vector field.
 def part(B,w):
  t=B if ids is None else B[ids]
  return t.multiply(w[:,None]).tocsr()
 return part(maps[a][0],v[:,0])+part(maps[a][1],v[:,1])+part(maps[a][2],v[:,2])

def jac(Y,H):
 a,b,c=H.T;ua=1./np.sqrt(a);v=np.sqrt(a/(a*c-b*b));u=-b*v/a
 U=ua[:,None]*Y[:,1];V=u[:,None]*Y[:,1]+v[:,None]*Y[:,2]
 r=np.r_[dot3(U,U)-1.,np.sqrt(2.)*dot3(U,V),dot3(V,V)-1.]
 J=sp.vstack([lin(1,2.*ua[:,None]*U),
     lin(1,np.sqrt(2.)*(ua[:,None]*V+u[:,None]*U))+lin(2,np.sqrt(2.)*v[:,None]*U),
     lin(1,2.*u[:,None]*V)+lin(2,2.*v[:,None]*V)],format='csr')
 return r,J

def derivative(ids,Y,G,N,x,y):
 # x,y are frozen tangent directions, normalized in the actual G.
 # Normal varies by the tangential projection term with components p,q.
 x=x[:,None];y=y[:,None];A=Y[ids]
 U,V=A[:,1],A[:,2]
 B=x*U+y*V
 Z=x*x*A[:,3]+2.*x*y*A[:,4]+y*y*A[:,5]
 a,b,c=G[ids].T;den=a*c-b*b
 u=dot3(Z,U);v=dot3(Z,V)
 p=(u*c-v*b)/den;q=(v*a-u*b)/den
 n=N[ids];k=dot3(Z,n)
 F=2.*k[:,None]*B
 D=lin(3,x*x*n,ids)+lin(4,2.*x*y*n,ids)+lin(5,y*y*n,ids)
 D=D-lin(1,p[:,None]*n+x*F,ids)-lin(2,q[:,None]*n+y*F,ids)
 return k,D

def restrictions(Y,H,demand,aw,cw):
 _,_,_,K,G,N=facts(Y,H)
 ids=np.arange(len(demand))
 b,D=derivative(ids,Y,G,N,np.zeros(len(ids)),1./np.sqrt(G[ids,2]))
 assert np.max(abs(b-arc(Y[ids])))<1.e-9
 offsets=[aw*(demand-b)];pieces=[-aw*D]
 a,A=derivative(ids,Y,G,N,1./np.sqrt(G[ids,0]),np.zeros(len(ids)))
 assert np.max(abs(G[ids,1]))<1.e-8 and np.max(abs(dot3(N[ids],Y[ids,4])))<1.e-8
 kstar=(turn_reserve-demand)/.2992
 wt=product_weight/np.maximum(.035,np.sqrt(abs(kstar)))
 edge=wt*(a*b-kstar)
 Gp=D.multiply((wt*a)[:,None])+A.multiply((wt*b)[:,None])
 assert abs(max(abs(edge))-product_weight*signed_product(Y,demand))<1.e-10
 offsets.extend([edge,-edge])
 pieces.extend([Gp,-Gp])
 for sign in (1.,-1.):
  z=sign*K[:,0]+np.hypot(K[:,1],K[:,2])
  ids=np.flatnonzero(R*z>.963)
  if not len(ids):continue
  phi=.5*np.arctan2(sign*K[ids,2],sign*K[ids,1])
  a,b,c=G[ids].T
  y=np.sin(phi)*np.sqrt(a/(a*c-b*b));x=np.cos(phi)/np.sqrt(a)-b/a*y
  k,D=derivative(ids,Y,G,N,x,y)
  assert np.max(abs(k*sign-z[ids]))<1.e-7
  offsets.append(cw*(R*sign*k-outer_cap))
  pieces.append((cw*R*sign)*D)
 return np.concatenate(offsets),sp.vstack(pieces,format='csr')

def project(r,goal):
 a,b,c=r.reshape(3,-1)
 m=.5*(a+c);u=.5*(a-c);w=np.sqrt(.5)
 s=np.hypot(u,w*b);top=np.clip(m+s,-goal,goal);bot=np.clip(m-s,-goal,goal)
 q=.5*(top+bot);d=.5*(top-bot)/np.maximum(1.e-20,s)
 return np.r_[q+d*u,d*b,q-d*u]

def score(a,aw,cw):
 return max(a[0]*1.e-6,aw*(.00025-a[2]),cw*(a[1]-.9992),product_weight*a[-3],belts*1.e-6*a[-2],20.*abs(a[-1]))

def propose(Y,H,demand,aw,cw,goal,count,smooth,test):
 r,J=jac(Y,H)
 b,K=restrictions(Y,H,demand,aw,cw)
 if test:
  z=np.random.default_rng(914).normal(size=J.shape[1])*1.e-9
  A=(flat@z).reshape(Y.shape)
  r0=jac(Y+A,H)[0]
  e0=np.max(np.abs(J@z-r0+r))
  h=aw*(demand-arc((Y+A)[:len(demand)]))
  e1=np.max(abs((K@z+b)[:len(demand)]-h))
  report('DIFFERENTIAL',gram=e0,waist=e1,signal=max(abs(K@z)))
  assert e0<1.e-9 and e1<1.e-8
 wgt=np.ones(len(Y));wgt[:len(demand)]=belts
 ww=np.tile(wgt,3)
 r*=ww;J=J.multiply(ww[:,None]).tocsr()
 Q=J.T@J+K.T@K+smooth*reg
 scale=1./np.sqrt(np.maximum(Q.diagonal(),1.e-20))
 D=sp.diags(scale,format='csc')
 S=factor((D@Q@D+1.e-11*sp.eye(Q.shape[0])).tocsc())
 def inv(t):
  return scale*np.asarray(S(scale*t)).ravel()
 length,V=length_row(Y,H,training_angle)
 idx=np.arange(len(V))
 row=lin(2,V,idx)
 lm=np.asarray(row.sum(axis=0)).ravel()
 C=np.stack([mark,lm])
 B=np.stack([inv(t) for t in C],axis=1)
 A=B@np.linalg.inv(C@B)
 rhs=np.array([0.,-length])
 if test:
  before=length_row(Y+(flat@z).reshape(Y.shape),H,training_angle)[0]
  report('LENGTH',length=length,error=abs(before-length-lm@z))
  assert abs(before-length-lm@z)<1.e-9
 u=r.copy();w=b.copy()
 best=1000.;hist=[]
 for j in range(count):
  d=inv(J.T@(u-r)+K.T@(w-b))
  d-=A@(C@d-rhs)
  a=r+J@d;e=b+K@d
  u+=1.58*(project(2.*a-u,goal)-a)
  w+=1.58*(np.minimum(0.,2.*e-w)-e)
  if not j%8 or j==count-1:
   i,k,l=a.reshape(3,-1)
   g=np.max(.5*abs(i+l)+np.hypot(.5*(i-l),np.sqrt(.5)*k))
   q=max(g,e.max())
   if q<best:best=q;step=d.copy()
   hist.append([j,g,e.max()])
 return step,len(b),hist

def fit(inputs,stage,az,sub,clock,loops,count,aw,cw):
 P,F,H,demand=sample(inputs,az,sub,clock)
 build(P,stage)
 q=measure(P,F,H,demand)
 report('BEGIN',sites=len(P),coeff=flat.shape[1],traits=q,radius=R,clock=clock,
        scale=axis_scale,time=time.monotonic()-start)
 z=np.zeros(flat.shape[1])
 report('BEFORE',**signed_product(F,demand,True))
 current=F+(flat@z).reshape(F.shape)
 q=measure(P,current,H,demand)
 report('SEED',summary=q,time=time.monotonic()-start)
 stalls=0
 for i in range(loops):
  prev=score(q,aw,cw)
  goal=max(.000081,min(.000098,(.86+.025*stalls)*prev))
  dz,n,h=propose(current,H,demand,aw,cw,goal,count,1.+stalls**2,i==0)
  X=(flat@dz).reshape(current.shape)
  options=[]
  for r in [1.,.72,.5,.35,.22,.125,.065,.032,.016,.008]:
   W=current+r*X
   distance=np.linalg.norm(W[:,0]-F[:,0],axis=1).max()
   v=measure(P,W,H,demand)
   value=max(score(v,aw,cw),.5*(distance-.0016))
   options.append([value,r,distance,v])
  m,step,distance,traits=min(options,key=lambda x:x[0])
  accept=m<prev-1.e-11
  if accept:
   z+=step*dz;current=F+(flat@z).reshape(F.shape)
   q=traits;stalls=0
  else:stalls+=1
  report('STEP',iteration=i,step=step if accept else 0.,before=prev,worst=score(q,aw,cw),
         new=q,lifting=distance,first=options[0][:3],constraints=n,predict=h[-1],
         anchor=mark@z,time=time.monotonic()-start,rss=memory())
  if stalls>=4:break
 report('AFTER',**signed_product(current,demand,True))
 return z

def inspect(inputs,stage,clock,z,az,sub,extra=0):
 global flat,maps,reg
 if "maps" in globals(): del flat,maps,reg
 gc.collect()
 rows=[];d=0.
 for i,t,P,X,F,H,Z in visit(inputs,sub,az,1,[],clock,clock,extra):
  B=spatial_map(P,stage)
  W=(B@z).reshape(F.shape)
  W[P[:,0]>=limit]=0.
  Y=F+W
  d=max(d,np.max(np.linalg.norm(Y[:,0]-X[:,0],axis=1)))
  K=facts(Z[:az+1],H[:az+1])[3]
  demand=.2992*(K[:,1]**2+K[:,2]**2-K[:,0]**2)+turn_reserve
  T=measure(P,Y,H,demand,az)
  if i:T[2]=T[7]=T[-1]=T[-2]=T[-3]=None
  else:T[2]+=turn_reserve
  if not i:
   report('PRODUCT',**signed_product(Y,demand,True))
   report('WAIST',arc=[arc(Y[:az+1]).min(),arc(Y[:az+1]).max()],detail=T,
          dx=Y[0,0,0]-X[0,0,0],dy=Y[az,0,1]-X[az,0,1],
          difference=Y[0,0,0]-Y[az,0,1],pos=d)
  rows.append(T)
 report('VERIFY',clock=clock,angular=az,subdivision=sub,extra=extra,gram=max(rows,key=lambda a:a[0]),focus=max(rows,key=lambda a:a[1]),
        radius=max(x[-4] for x in rows),motion=d,time=time.monotonic()-start)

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


 global prior,inner_field
 assert hashlib.sha256(Path('prior.npz').read_bytes()).hexdigest()=='ca62a1bc78613637391f410e2fb1e051243b446d3e39d53ac745c293f6d4a197'
 prior=np.load('prior.npz',allow_pickle=False)['z']
 assert hashlib.sha256(Path('inner.npz').read_bytes()).hexdigest()=='ffe28f65210759ea2f46dfe2d12bb4ca7705408b8b5946d4f93ba14ab5d4514d'
 inner_field=np.load('inner.npz',allow_pickle=False)['z']
 stage=(32,240)
 clock=0.
 z=fit(inputs,stage,training_angle,3,clock,24,190,.055,.125)
 np.savez_compressed('belt-three.npz',stage=stage,z=z)
 report('SAVE',sha=hashlib.sha256(Path('belt-three.npz').read_bytes()).hexdigest())
 inspect(inputs,stage,clock,z,1440,11)
 inspect(inputs,stage,clock,z,1056,3,4)
if __name__=='__main__':main()