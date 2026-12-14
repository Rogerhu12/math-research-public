"""Use one bicubic Hermite metric reference on both grids, including
a prescribed isotropic pole. Refit the small center correction once.
Test it at the true shifted arguments in the frozen nine-pose geometry.
"""
from r940_all_angular_quarter_knots_in_the_coupled_true_interior_height_and_full_inverse_material_chart import (
 static,np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,whiten,corrected,dot,basis,factor,input_poses,make_frame,
 graph_basis,velocity,area_weights,scalar,volume,stretch,norm,profile,
 sym_frame,target_map)
from scipy.interpolate import RectBivariateSpline
from concurrent.futures import ThreadPoolExecutor
cpp=static.code+r'''
extern "C" void reprice(double* data,int rows,int n,double* shifts){
 for(int j=0;j<rows;j++){
  const F* a=(const F*)data+j*n;
  double hi=.0001;
  for(int k=0;k<n;k++){
   hi=std::max(hi,std::abs(a[k].a)+std::sqrt(a[k].x*a[k].x+a[k].y*a[k].y));
  }
  P z={0.,0.};double lo=0.;
  if(hi>62.){
   if(feasible(a,n,62.,z))hi=62.;
   else{
    lo=62.;
    while(hi-lo>.025){
     double q=.5*(lo+hi);
     if(feasible(a,n,q,z))hi=q;
     else lo=q;
    }
   }
  }
  double u=-1.e15,v=1.e15,g=1.+hi*1.e-6,h=1.-hi*1.e-6;
  for(int k=0;k<n;k++){
   u=std::max(u,(a[k].a-hi)/g+std::hypot(z.x-a[k].x/g,z.y-a[k].y/g));
   v=std::min(v,(a[k].a+hi)/h-std::hypot(z.x-a[k].x/h,z.y-a[k].y/h));
  }
  double* r=shifts+4*j;
  r[0]=.5*(u+v);r[1]=z.x;r[2]=z.y;r[3]=hi;
 }
}
'''
def compile_price():
 import ctypes,subprocess
 Path('reprice.cpp').write_text(cpp)
 subprocess.run(['g++','-O3','-std=c++17','-shared','-fPIC','-ffp-contract=off','reprice.cpp','-o','reprice.so'],check=True)
 f=ctypes.CDLL('./reprice.so').reprice
 f.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_void_p];f.restype=None
 return f



def hermite(t,d):
 a=1.-t
 return (a*a*(1.+2.*t),t*t*(1.+2.*a),d*a*a*t,-d*t*t*a)

class Reference:
 def __init__(self,r,p,z,x,y):
  self.r=r;self.p=p
  self.values=[[z,x],[y,np.gradient(x,p,axis=1,edge_order=2)]]
 def ev(self,v,p):
  i=np.clip(np.searchsorted(self.r,v,side='right')-1,0,len(self.r)-2)
  j=np.clip(np.searchsorted(self.p,p,side='right')-1,0,len(self.p)-2)
  d=self.r[i+1]-self.r[i];e=self.p[j+1]-self.p[j]
  rows=hermite((v-self.r[i])/d,d)
  cols=hermite((p-self.p[j])/e,e)
  out=np.zeros_like(v)
  for m,q in enumerate(rows):
   for n,s in enumerate(cols):
    out+=q*s*self.values[n//2][m//2][i+m%2,j+n%2]
  return out

def full_reference(D,F):
 Z,X,Y,P,Q,R=F
 r=D.N.v;theta=D.N.phi
 L=D.N.L;C=D.N.C;H=C*(1.-r[:,None]);W=D.lam
 B=Y*W/H
 Bv=(Q*L*W+C*B)/H
 Bp=R*W*W/H
 U=[dot(X,X),dot(X,B),dot(B,B)]
 def diff(x,y):return [2.*dot(X,x),dot(x,B)+dot(X,y),2.*dot(B,y)]
 G=diff(P*L,Bv);T=diff(Q*W,Bp)
 # Extend the last span to its missing endpoint by extrapolating
 # the metric and its slope on the same physical input.
 m=len(r)//102
 assert m==7
 weights=np.array([1.,-7.,21.,-35.,35.,-21.,7.])
 end=lambda z:weights@z[-m:]
 total=.5*(end(U[0])+(C/L)**2*end(U[2]))
 pole=[total.mean(),0.,total.mean()*(L/C)**2]
 def attach(z,x):return np.vstack([z,np.broadcast_to(x,(1,len(theta)))])
 report('POLE',last=float(r[-1]),spread=float(np.ptp(total)),value=float(total.mean()),
        length=float(L),angular=float(C))
 return [Reference(np.r_[r,1.],theta,attach(u,a),attach(g,end(g)),attach(t,0.))
         for u,g,t,a in zip(U,G,T,pole)]

def transport(D,T,coef):
 # The inverse map takes old physical labels into the material
 # coordinate system. Apply the two polar affine factors exactly.
 c=coef*1.e-6
 shape=(len(D.N.v),len(D.N.phi))
 count=T[0][0].shape[1]-2
 (u,uv,up),(w,wv,wp)=[[-(A[:,:-2]@x).reshape(shape) for A in group] for group,x in zip(T,(c[:count],c[count:-2]))]
 r=D.N.v[:,None]+u
 q=D.N.phi[None,:]+w
 t=np.clip((r-.72)/.21,0.,1.)
 f=t**3*(10.+t*(-15.+6.*t))
 df=30.*t**2*(1.-t)**2/.21
 da=c[-2]+c[-1];db=c[-2]-c[-1]
 a=np.exp(-f*da);b=np.exp(-f*db)
 cos=np.cos(q);sin=np.sin(q);x=a*cos;y=b*sin
 h2=x*x+y*y;h=np.sqrt(h2)
 vs=h+(1.-r)*df*(da*x*x+db*y*y)/h
 vt=-(1.-r)*(b*b-a*a)*sin*cos/h
 ps=df*(da-db)*x*y/h2
 pt=a*b/h2
 v=1.-(1.-r)*h
 p=q+np.arctan2((b-a)*sin*cos,a*cos*cos+b*sin*sin)
 L=D.N.L;W=D.lam
 i=vs*(1.+uv)+vt*wv
 j=L/W*(vs*up+vt*(1.+wp))
 k=D.N.C*(1.-v)/L*(ps*(1.+uv)+pt*wv)
 l=D.N.C*(1.-v)/W*(ps*up+pt*(1.+wp))
 assert (i*l-j*k).min()>0. and v.min()>-1.e-9 and p.min()>-1.e-9 and p.max()<1.571

 return v,p,i,j,k,l

def physical(D,N,coeff,F,fixed):
 Z,X,Y,J,K,H=F
 w,u,v,t,r,z=[(M@coeff).reshape(X.shape[1:])*1.e-6 for M in N]
 # All three world components, all two jets, exact graph formula.
 Q=Z+stretch(w*Z)
 U=X+stretch(w*X+u*Z)
 V=Y+stretch(w*Y+v*Z)
 R=J+stretch(w*J+2.*u*X+t*Z)
 S=K+stretch(w*K+v*X+u*Y+r*Z)
 W=H+stretch(w*H+2.*v*Y+z*Z)
 dr,da=area_weights(D)

 Y=np.array([Q,U,V,R,S,W])
 if fixed is None:lam,data=scalar(Y,dr,da,volume(F,dr,da))
 else:lam=fixed;data=Y+fixed*profile(Y)
 return lam,data

def pushed(D,T,N,coeff,F,ref,fixed):
 m=N[0].shape[1]
 v,p,i,j,k,l=transport(D,T,coeff[:-m])
 det=i*l-j*k
 lam,Y=physical(D,N,coeff[-m:],F,fixed)
 X=(l*Y[1]-k*Y[2])/det
 W=(i*Y[2]-j*Y[1])/det
 fitted=[a.ev(v,p) for a in ref]
 G=dot(X,X),dot(X,W),dot(W,W)
 H=sym_frame(fitted,G);H[0]-=1.
 return H*1.e6,v,p,lam

def mapback(D,A,v,p):
 r=D.N.v;theta=D.N.phi
 u=r[:,None];w=theta[None,:]
 h=RectBivariateSpline(r,theta,v-u)
 b=RectBivariateSpline(r,theta,p-w)
 x,y=u-(v-u),w-(p-w)
 for _ in range(3):
  x,y=u-h.ev(x,y),w-b.ev(x,y)
 rem=max(abs(x+h.ev(x,y)-u).max(),abs(y+b.ev(x,y)-w).max())
 return np.stack([RectBivariateSpline(r,theta,z).ev(x,y) for z in A]),float(rem)

def price(E):
 m,w,_,n=E.shape
 cols=w//2+1
 Y=np.zeros((m,w,3));score=np.zeros((m,cols))
 compare=compile_price()
 with ThreadPoolExecutor(4) as pool:
  for lo in range(0,m,18):
   z=E[lo:lo+18]
   r=len(z)
   a=np.concatenate([z[:,:cols],z[:,::-1][:,:cols]],axis=-1)
   a[:,:,2,n:]*=-1.
   a=np.ascontiguousarray(a.transpose(0,1,3,2))
   b=np.zeros((r,cols,4))
   tasks=[pool.submit(compare,a.ctypes.data+(2*n)*24*j,min(480,r*cols-j),2*n,b.ctypes.data+32*j)
          for j in range(0,r*cols,480)]
   for task in tasks:task.result()
   b[:,-1,2]=0.
   Y[lo:lo+r]=np.concatenate([b[:,:,:3],b[:,-2::-1,:3]*np.array([1.,1.,-1.])],axis=1)
   score[lo:lo+r]=b[:,:,3]
 return Y.transpose(2,0,1),score

def measure(E,C):
 h,x,y=E*1.e-6;u,v,w=C*1.e-6
 return norm(sym_frame((1.+u+v,w,1.+u-v), (h-u+x-v,y-w,h-u-x+v)))*1.e6

def retest(D,grid,data,weights,which,ref,proposal=None,fixed=None):
 m=len(D.N.v);w=len(D.N.phi)
 N=graph_basis(D,grid);T=velocity(D,80,D.f.sites)
 A=np.empty((m,w,3,len(data)));coords=[];H=[];area=[]
 for i,F in enumerate(data):
  E,v,p,lam=pushed(D,T,N,weights[i],F,ref,None if fixed is None else fixed[i])
  area.append(lam)
  Z,res=mapback(D,E,v,p)
  A[:,:,:,i]=Z.transpose(1,2,0)
  H.append(E);coords.append((v,p))
  report('PUSH',time=which[i]/2,zero=float(norm(E).max()),rem=res,area=float(lam),memory=memory(),elapsed=time.monotonic()-start)
 del N,T
 Y,score=price(A)
 j,k=np.unravel_index(score.argmax(),score.shape)
 report('EST',peak=float(score[j,k]),location=[float(D.N.v[j]),float(D.N.phi[k])],memory=memory(),elapsed=time.monotonic()-start)
 y0=Y[:,-1,:].copy();y0[0]=y0[0].mean();y0[1:]=0.
 b=np.concatenate([Y,y0[:,None,:]],axis=1)
 r=np.r_[D.N.v,1.]
 center=[RectBivariateSpline(r,D.N.phi,z) for z in b]
 for name,C in [('grid',center),('prior',proposal)]:
  if C is None:continue
  peak=0.;record=None;digest=hashlib.sha256();parts=np.zeros(5)
  for i,E in enumerate(H):
   v,p=coords[i]
   c=np.stack([z.ev(v,p) for z in C])
   cost=measure(E,c)
   cuts=[0.,.09,.28,.5,.97,1.]
   for t in range(5):
    on=(D.N.v>=cuts[t])&(D.N.v<cuts[t+1]);parts[t]=max(parts[t],cost[on].max())
   j,k=np.unravel_index(cost.argmax(),cost.shape)
   if cost[j,k]>peak:
    peak=float(cost[j,k]);record=[which[i]/2,float(D.N.v[j]),float(D.N.phi[k])]
   digest.update(np.ascontiguousarray(cost,dtype='<f8').tobytes())
  report('TRUE',phase=name,peak=peak,where=record,latitude=parts.tolist(),rows=m,cols=w,sha256=digest.hexdigest(),elapsed=time.monotonic()-start)
 return center,b,r,area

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
 D,data=input_poses(setup,old,plan,x,which,7,1200,params)
 ref=full_reference(D,data[-1])
 trial,C,r,area=retest(D,old,data,weights,which,ref)
 out=Path('hermite-center.npz')
 np.savez(out,center=C,v=r,phi=D.N.phi,area=area)
 report('SAVE',sha256=hashlib.sha256(out.read_bytes()).hexdigest())
 del D,data
 D,data=input_poses(setup,old,plan,x,which,8,1440,params)
 retest(D,old,data,weights,which,ref,trial,area)
if __name__=='__main__':main()
