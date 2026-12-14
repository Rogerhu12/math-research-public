"""Restore exact horizontal speed by arclength on the genuinely moved waist.
Use the inverse material chart and evaluate the actual repaired middle at
shifted arguments. Test the effect of changing the angular assignment on
the entire two-cap surface, keeping the same physical middle. Sampling.
"""
import r940_the_signed_waist_and_the_product_of_the_two_real_curvatures_against_the_fixed_middle as inner
import r940_both_the_original_meridians_and_the_new_turning_knots_in_one_physical_pose as w
from r940_both_the_original_meridians_and_the_new_turning_knots_in_one_physical_pose import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,geometry_basis,seed,
 pose,tensor,patch,facts,sym_frame,dot3,sp,gc,memory,arc)
from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import Nodes,Image,Sheet
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicHermiteSpline,BSpline
from scipy.optimize import linprog
from types import SimpleNamespace

def reference(inputs,V,phi):
 # The analytic middle, the symmetric spline layers in the original
 # history and the Cartesian layer are evaluated in their actual bases.
 # Nodes is initialized on a small standard angular grid to get the
 # radial factors. Change only its angular functions, including the pole.
 data,old,plan,x=inputs
 cfg=data.cfg
 assert cfg['ids'][0]==18
 st=dict(sites=np.r_[V,1.],az=16,off=np.array([0.]),shift=.5)
 N=Nodes(cfg,st,cfg['modes'])
 N.phi=phi
 N.kwaves=np.stack([np.cos(np.outer(N.freq,phi)+j*np.pi/2)*N.freq[:,None]**j for j in range(3)])
 for k,(_,j) in enumerate(N.pairs):
  T=N.tail[k];A=np.zeros(T.shape[:-1]+(len(phi),))
  c1=T[0,j%2,:,0]*(-1 if j==2 else 1)
  c2=T[3,2,:,8 if j==1 else 0]*(1 if j==0 else -1)
  A[0,0]=c1[:,None]*np.cos(phi+j*np.pi/2)
  A[0,1]=c1[:,None]*np.sin(phi+j*np.pi/2)
  A[1:3,2]=T[1:3,2,:,:1]
  A[3,2]=c2[:,None]*np.cos(2.*phi+j*np.pi/2)
  N.tail[k]=A
 obj=Image(N,18)
 obj.pack(data.parent['rows'][18],float(data.parent['K']))
 Y=obj.map(data.parent['x'][:obj.dim])
 S=Sheet.__new__(Sheet)
 S.N=N;S.ids=[18];S.geometry=Y.shape[2:]
 for grid,z in data.history:
  M=S.basis(grid,False)
  n=M[0][0][0][2].shape[1]
  Y+=S.jets(z[:n],M)[0]
 D=SimpleNamespace(N=N,f=data,base={18:Y},test=S)
 Y+=geometry_basis(D,old,False).apply(x[71])
 P=coords(V,phi,N)
 return (pose(Y)+patch(P)).reshape(len(V),len(phi),6,3)

def coords(V,p,N):
 r,a=np.meshgrid(V,p,indexing='ij')
 return np.stack([np.broadcast_to(t,r.shape).ravel() for t in (r,a,N.L,N.C*(1.-r))],axis=1)

def first(inputs,sites,az,n,z):
 data,old,plan,x=inputs
 D=Domain(data,np.asarray(sites),az,n)
 P=coords(D.N.v,D.N.phi,D.N)
 w.axis_scale=D.N.C
 inner.axis_scale=D.N.C
 G=geometry_basis(D,old,False)
 k,t,F=next(seed(D,plan,1))
 assert k==t==0
 X=pose(F+G.apply(x[0]))
 A=pose(D.base[18]+G.apply(x[71]))+patch(P)
 B=(w.spatial_map(P,(40,88))@z).reshape(X.shape)
 B+=(inner.spatial_map(P,(16,264))@extension).reshape(X.shape)
 assert np.max(abs(B[P[:,0]>.43]),initial=0.)<1.e-14
 return P,X+B,A,D.N.C,D.N.L

def speeds(inputs,z,az,test):
 P,X,A,C,L=first(inputs,[0.,.0001],az,1,z)
 p=P[:,1]
 q=np.linalg.norm(X[:,2],axis=1)*C
 b=np.linalg.norm(A[:,2],axis=1)*C
 sx=cumulative_simpson(q,x=p,initial=0.)
 sy=cumulative_simpson(b,x=p,initial=0.)
 lam=sy[-1]/sx[-1]
 J=CubicHermiteSpline(sy,p,1./b)
 T=J(sx*lam)
 T[0]=0.;T[-1]=np.pi/2.
 ref=reference(inputs,np.array([0.]),T)[0]
 prime=lam*q/(np.linalg.norm(ref[:,2],axis=1)*C)
 clock=CubicHermiteSpline(p,T-p,prime-1.)
 K=facts(ref,tensor(ref))[3]
 need=.2992*abs(K[:,0]**2-K[:,1]**2-K[:,2]**2)
 a=arc(X)/lam
 r=lam*X[:,1]*L
 d=ref[:,1]*L
 report('ARCLENGTH',az=az,first=sx[-1],middle=sy[-1],ratio=lam,
        angular=max(abs(T-p)),der=max(abs(prime-1.)),mark=lam*(X[0,0,0]-X[-1,0,1]),
        rate=[min(a),max(a)],signed=min(a-need),correction=max(abs(np.linalg.norm(r,axis=1)/np.linalg.norm(d,axis=1)-1.)),
        check=max(abs(test(p)-(T-p))) if test is not None else 0.,elapsed=time.monotonic()-start)
 return lam,clock

def chunks(inputs,z,az,n,extra=False):
 v=np.asarray(inputs[0].sites)
 if extra:
  from scipy.optimize import brentq
  t=np.asarray([brentq(lambda r:w.geodesic(r)[0]-k/40,0.,w.limit,xtol=1.e-16) for k in range(1,40)])
  v=np.unique(np.r_[v,t])
 width=max(1,16000//(n*(az+1)))
 for i in range(0,len(v)-1,width):
  P,X,A,C,L=first(inputs,v[i:i+width+1],az,n,z)
  yield P,X,A,C,L
  del P,X,A
  gc.collect()

def functions():
 rho=.938
 knots=np.unique(np.r_[np.linspace(0.,rho,20),.001,.003,.006,.012,.021,.035,.071,.085,.12,.24])
 ext=np.r_[[0.]*3,knots,[rho]*3]
 n=len(ext)-4
 # First two coefficients agree, so the radial derivative at zero vanishes.
 # Last three vanish to keep two continuous derivatives at the cutoff.
 return BSpline(ext,np.eye(n)[:,:-3],3,extrapolate=False)

def components(H,D):
 return np.stack(sym_frame(H.T,D.T),axis=-1)

def state(Z):
 a,b,c=Z.T
 return np.abs(a)+np.hypot(b,c)

def profiles(inputs,z,lam,clock,az,n):
 model=functions()
 items=[]
 for P,X,A,C,L in chunks(inputs,z,az,n):
  H=tensor(A)
  F=lam**2*tensor(X)
  v,p,_,M=P.T
  dp=clock(p)
  dq=clock(p,1)
  U,V=A[:,1],A[:,2]
  W=M[:,None]*dp[:,None]*A[:,4]
  Z=M[:,None]*dp[:,None]*A[:,5]+dq[:,None]*V
  W2=(dp*M/L)[:,None]*V
  Z2=0.*V
  J=[components(H,F-H)]
  for a,b in [(W,Z),(W2,Z2)]:
   change=np.stack([2*dot3(a,U),dot3(a,V)+dot3(b,U),2*dot3(b,V)],axis=1)
   J.append(components(H,-change))
  items.append((np.stack(J,axis=-1)*1.e6,v))
 J,v=[np.concatenate(a) for a in zip(*items)]
 V,I=np.unique(v,return_inverse=True)
 T,U=[np.nan_to_num(model(V,i)) for i in [0,1]]
 J=J.reshape(len(V),az+1,3,3)
 assert np.array_equal(v,np.repeat(V,az+1))
 n=T.shape[1]
 old=np.linspace(1.,0.,n)
 old[1]=1.
 h=old.copy()
 rows=[]
 saved=None
 for k in range(40):
  controls=np.stack([np.ones_like(V),T@h,U@h],axis=-1)
  Z=np.einsum('raci,ri->rac',J,controls)
  m,b,c=Z.transpose(2,0,1)
  d=np.maximum(np.hypot(b,c),1.e-20)
  price=abs(m)+d
  high=np.max(price)
  active=np.arange(len(V)),price.argmax(axis=1)
  direction=np.stack([np.where(m<0.,-1.,1.),b/d,c/d],axis=-1)
  j=np.einsum('rc,rci->ri',direction[active],J[active])
  W=j[:,1:2]*T+j[:,2:]*U
  rows.append(np.column_stack([W,-np.ones(len(V)),-j[:,0]]))
  if saved is None or high<saved[0]:saved=[high,h.copy()]
  R=np.concatenate(rows)
  sol=linprog(np.r_[np.zeros(n),1.],A_ub=R[:,:-1],b_ub=R[:,-1],
      bounds=[(1.,1.)]*2+[(-.25,1.25)]*(n-2)+[(0.,None)],method='highs')
  assert sol.success,sol.message
  low=sol.fun
  if not k%4 or saved[0]-low<.0001:
   report('TAPER',iteration=k,low=low,high=saved[0],actual=high,initial=np.max(state(J[:,:,:,0].reshape(-1,3))),
          sites=len(v),elapsed=time.monotonic()-start)
  if saved[0]-low<.0001:break
  h=sol.x[:-1]
 return saved[1]
def verify(inputs,z,lam,clock,coef,az,n,extra):
 model=functions()
 peak=[];signed=[];raw=[];whole=[]
 radius=curvature=error=waist=0.
 count=0
 for P,X,A,C,L in chunks(inputs,z,az,n,extra):
  count+=len(P)
  order=az+1
  p=P[:order,1]
  delta=clock(p)
  dp=clock(p,1)
  vv=P[::order,0]
  a=np.nan_to_num(model(vv))@coef
  b=np.nan_to_num(model(vv,1))@coef
  test=reference(inputs,vv,p)
  error=max(error,np.max(abs(test.reshape(A.shape)-A)))
  assert error<1.e-7,error
  Q=A.reshape(len(vv),order,6,3).copy()
  for i,t in enumerate(vv):
   if not a[i] and not b[i]:continue
   angle=p+a[i]*delta
   angle[0]=0.;angle[-1]=np.pi/2.
   R=reference(inputs,np.array([t]),angle)[0]
   Q[i]=R
   Q[i,:,1]+=R[:,2]*(C*(1.-t)/L*b[i]*delta)[:,None]
   Q[i,:,2]*=(1.+a[i]*dp)[:,None]
  D=Q.reshape(A.shape)
  H=tensor(D)
  e,y,_,_,_,_=facts(lam*X,H)
  initial=state(components(tensor(A),tensor(X)-tensor(A)))*1.e6
  scaled=state(components(tensor(A),tensor(lam*X)-tensor(A)))*1.e6
  for values,dest in [(initial,raw),(scaled,whole),(e,peak)]:
   i=values.argmax();dest.append([values[i],*P[i,:2]])
  if vv[0]==0.:
   waist=np.max(abs(tensor(lam*X[:order])[:,2]/H[:order,2]-1.))*1.e6
  radius=max(radius,np.max(np.linalg.norm(X[:,0],axis=1)))
  curvature=max(curvature,np.max(y)*1.e-6+1.)
 report('RETEST',count=count,az=az,n=n,extra=extra,original=max(raw),scaled=max(whole),mapped=max(peak),
        angular_ppm=waist,radius=radius*lam,focus=curvature,diameter=2.*radius*lam,
        axis_ratio=.896484760639/(2.*radius),reach_ratio_bound=.29866/(2.*radius),
        reference_error=error,elapsed=time.monotonic()-start,memory=memory())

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
 assert hashlib.sha256(Path('prior.npz').read_bytes()).hexdigest()=='ca62a1bc78613637391f410e2fb1e051243b446d3e39d53ac745c293f6d4a197'
 global extension
 assert hashlib.sha256(Path('inner.npz').read_bytes()).hexdigest()=='ffe28f65210759ea2f46dfe2d12bb4ca7705408b8b5946d4f93ba14ab5d4514d'
 extension=np.load('inner.npz',allow_pickle=False)['z']
 z=np.load('prior.npz',allow_pickle=False)['z']
 P,X,A,C,L=first(inputs,[0.,.02,.41,.665,.838,1.],240,1,z)
 p=P[:241,1];V=P[::241,0]
 err=abs(A-reference(inputs,V,p).reshape(A.shape))
 report('REFERENCE',shape=err.shape,error=err.max(),at=np.unravel_index(err.argmax(),err.shape))
 assert err.max()<1.e-7
 _,rough=speeds(inputs,z,2640,None)
 lam,clock=speeds(inputs,z,10560,rough)
 coef=profiles(inputs,z,lam,clock,480,3)
 verify(inputs,z,lam,clock,coef,480,3,False)
 verify(inputs,z,lam,clock,coef,704,2,True)
 verify(inputs,z,lam,clock,coef,960,5,True)
 np.savez_compressed('waist-chart.npz',coef=coef,x=clock.x,y=clock.c,scale=lam)
 report('SAVE',sha=hashlib.sha256(Path('waist-chart.npz').read_bytes()).hexdigest())
if __name__=='__main__':main()
