"""Project the finite-clock tensor onto a field along the true middle
surface. Store a fixed C2 tensor spline. Check the metric prices and its
intrinsic Gauss curvature before trying to correct any physical poses.
All output values are numerical.
"""
import r940_control_all_slacks_of_the_fixed_quarter_clock_center_before_recomputing_the_integer_shapes as protected
import r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion as physical
from r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion import (
  np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,memory,
  normop,err,whiten,basis,symmetric,pack,actual,whole,restore)

from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
from itertools import combinations_with_replacement
from r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion import cross,dot

def tangent(U,V):
    return np.stack([U,V],axis=-1).transpose(1,2,0,3)

def middle(D,grid,base):
    G=basis(D,grid,False)
    return G,G.X+G.apply(base[-1])

def dense(D,grid,plan,x,records,eps=75.):
 G=basis(D,grid,False)
 m,n=G.shape;h=n//2+1
 t=np.empty((m,h,1138,3))
 for i,(_,_,F,_) in enumerate(actual(D,G,plan,x,records,8)):
  t[:,:,i],t[:,:,i+569]=pack(F,G.mult)
 assert i==568
 c=np.zeros((m,h,6))
 from concurrent.futures import ThreadPoolExecutor
 def piece(pair):
  i,j=pair
  if i>=j:return -1
  z=physical.get_center(t.ctypes.data+i*24*1138,j-i,1138,eps,c.ctypes.data+i*48)
  return -1 if z<0 else i+z
 with ThreadPoolExecutor(max_workers=4) as pool:
  index=max(pool.map(piece,[(i,min(i+2048,m*h)) for i in range(0,m*h,2048)]))
 report('CENTER',failed=index,m=m,n=n,margin=c[:,:,3].min(),step=c[:,:,4].max(),it=c[:,:,5].max(),
        elapsed=time.monotonic()-start,memory=memory())
 assert index==-1
 C=np.concatenate([c[:,:,:3],c[:,-2::-1,:3]*np.array([1.,-1.,1.])],axis=1)
 C[:,h-1,1]=0.
 a,b,d=np.moveaxis(C*1.e-6,2,0)
 a=a+1.;d=d+1.
 l=np.sqrt(a*(a*d-b*b))
 r,s,z=G.mult
 return r/np.sqrt(a),(a*s-b*r)/l,a*z/l

def block(D,grid,base,plan,repairs):
    G,Y=middle(D,grid,base)
    C=dense(D,grid,plan,base,repairs)
    # The matrix [r s;0 t] whitens the proposed form. Its inverse
    # recovers the corresponding ambient tensor on the middle tangent.
    Q=tangent(*whiten(Y,C))
    QT=Q.swapaxes(-1,-2)
    B=QT@Q
    Z=Q@np.linalg.inv(B)
    A=Z@(np.eye(2)-B)@Z.swapaxes(-1,-2)
    # Exact symmetry of the reference and the reflected coefficients.
    order=[1,0,2]
    A=.5*(A+A[:,::-1][:,:,order][:,:,:,order])
    A=.5*(A+A.swapaxes(-1,-2))
    return A,D.N.v,D.N.phi

def freeze_data(setup,grid,base,plan,repairs,az,n):
    order=[1,0,2]
    pieces=[]
    for l in range(0,102,17):
        D=Domain(setup,setup.sites[l:l+18],az,n)
        pieces.append(block(D,grid,base,plan,repairs))
    A=np.concatenate([x[0] for x in pieces])
    h=np.concatenate([x[1] for x in pieces])
    assert np.all(np.diff(h)>0.) and len(h)==102*n
    # Use a single scalar value in the polar xy-plane. The z value
    # vanishes in this correction. The cutoff below fixes a whole disk.
    last=np.mean(A[-1,:,0,0])
    cap=np.diag([last,last,0.])
    phi=np.asarray(D.N.phi,dtype=float)
    assert h[0]==0. and h[-1]<1. and phi[0]==0.
    coeff=np.rint(A*1.e12).astype(np.int64)
    for a,b in combinations_with_replacement(range(3),2):
        if (a==1)!=(b==1):coeff[:,0,a,b]=coeff[:,0,b,a]=0
        if (a==0)!=(b==0):coeff[:,-1,a,b]=coeff[:,-1,b,a]=0
        if (a==2)!=(b==2):coeff[0,:,a,b]=coeff[0,:,b,a]=0
    assert np.array_equal(coeff,coeff[:,::-1][:,:,order][:,:,:,order])
    cap=np.rint(cap*1.e12).astype(np.int64)
    report("ANCHORS",shape=list(coeff.shape),peak=int(np.max(abs(coeff))),cap=int(cap[0,0]),
           radial=float(h[-1]),seconds=time.monotonic()-start)
    path=Path("material-spline.npz")
    np.savez(path,coeff=coeff,cap=cap,az=az,n=n)
    report("HASH",sha=hashlib.sha256(path.read_bytes()).hexdigest(),
           digest=hashlib.sha256(coeff.astype('<i8').tobytes()).hexdigest())
    return h,phi,coeff,cap

def cut(v):
    u=np.clip((v-.86)/.115,0.,1.)
    return 1.-u**3*(10.-15.*u+6.*u**2),-30.*u**2*(1.-u)**2/.115,-60.*u*(1.-u)*(1.-2.*u)/.115**2

def smooth(a,axis,sigma,left,right):
    if sigma==0.:return a
    b=np.moveaxis(a,axis,0)
    size=min(len(b)-1,int(np.ceil(5.*sigma)))
    l=-1. if left else 1.;r=-1. if right else 1.
    c=np.concatenate([l*b[size:0:-1],b,r*b[-2:-size-2:-1]],axis=0)
    d=gaussian_filter1d(c,sigma,truncate=5.,axis=0,mode='nearest')[size:-size]
    if left:d[0]=0.
    if right:d[-1]=0.
    return np.moveaxis(d,0,axis)

def sides(first,last,n):
    return ((2 if first else 1,np.zeros(n)),(2 if last else 1,np.zeros(n)))

def derivatives(source,D,sigma):
    h,phi,coeff,cap=source
    v,a=D.N.v,D.N.phi
    c,dc,ddc=[w[:,None] for w in cut(v)]
    ans=np.zeros((6,3,3,len(v),len(a)))
    y=np.r_[h,1.]
    for i,j in combinations_with_replacement(range(3),2):
        odd=lambda d:(i==d)!=(j==d)
        x=np.r_[coeff[:,:,i,j],np.full((1,len(phi)),cap[i,j])]*1.e-12
        goal=float(x[-1,0])
        x=smooth(smooth(x,1,sigma[0],odd(1),odd(0)),0,sigma[1],odd(2),False)
        # Both interpolation operators are linear and commute.
        spl=CubicSpline(phi,x,axis=1,bc_type=sides(odd(1),odd(0),len(y)))
        def radial(l):return CubicSpline(y,spl(a,l),axis=0,bc_type=sides(odd(2),False,len(a)))
        S=radial(0);B=radial(1);P=S(v)-goal;M=S(v,1);T=B(v)
        z=[goal+c*P,c*M+dc*P,c*T,
           c*S(v,2)+2.*dc*M+ddc*P,c*B(v,1)+dc*T,c*radial(2)(v)]
        for r,(l,b) in enumerate(D.N.pairs):
            ans[r,i,j]=ans[r,j,i]=z[r]/(D.N.L**l*(D.N.C*(1.-v[:,None]))**b)
    return ans

def geometry(Y,A):
    # A contains the six scaled material jets of the additive field.
    # Derivative directions are held constant for this point evaluation.
    M,U,V,R,S,T=A
    for i in range(3):M[i,i]+=1.
    _,u,v,a,b,c=Y
    def pair(x,B,y):return np.einsum('ikl,ijkl,jkl->kl',x,B,y)
    E=pair(u,M,u);F=pair(u,M,v);G=pair(v,M,v)
    h=E*G-F*F
    Ee=pair(u,U,u);Ff=pair(u,V,u)
    Gu=pair(v,U,v);Gv=pair(v,V,v)
    gamma1=[pair(a,M,u)+.5*Ee,pair(a,M,v)+pair(u,U,v)-.5*Ff]
    gamma2=[pair(b,M,u)+.5*Ff,pair(b,M,v)+.5*Gu]
    gamma3=[pair(c,M,u)+pair(u,V,v)-.5*Gu,pair(c,M,v)+.5*Gv]
    def inner(x,y):return (G*x[0]*y[0]-F*(x[0]*y[1]+x[1]*y[0])+E*x[1]*y[1])/h
    num=(pair(a,M,c)-pair(b,M,b)+pair(a,V,v)+pair(u,U,c)-pair(b,U,v)-pair(u,V,b)
         +pair(u,S,v)-.5*(pair(u,T,u)+pair(v,R,v))+inner(gamma2,gamma2)-inner(gamma1,gamma3))
    assert np.min(h)>0 and np.min(E)>0
    K=num/h;d=np.sqrt(E*h)
    return (1./np.sqrt(E),-F/d,E/d),K

def audit(setup,grid,base,plan,repairs,source,az,n,steps,scales):
 stats={s:dict(low=10000.,high=-10000.,clocks=np.zeros(steps*71+1)) for s in scales}
 for l in range(0,102,17):
  D=Domain(setup,setup.sites[l:l+18],az,n)
  G,Y=middle(D,grid,base)
  N=cross(Y[1],Y[2])
  check=(dot(N,Y[3])*dot(N,Y[5])-dot(N,Y[4])**2)/dot(N,N)**2
  _,K0=geometry(Y,np.zeros((6,3,3,len(D.N.v),len(D.N.phi))))
  assert np.max(np.abs(K0-check))<1.e-5
  measures={}
  for s in scales:
    H,K=geometry(Y,derivatives(source,D,s))
    measures[s]=H
    b=stats[s]
    if np.min(K)<b['low']:
        i,j=np.unravel_index(K.argmin(),K.shape)
        b['low']=float(K[i,j]);b['minat']=[float(D.N.v[i]),float(D.N.phi[j])]
    if np.max(K)>b['high']:
        i,j=np.unravel_index(K.argmax(),K.shape)
        b['high']=float(K[i,j]);b['maxat']=[float(D.N.v[i]),float(D.N.phi[j])]
  for index,(_,_,F,_) in enumerate(actual(D,G,plan,base,repairs,steps)):
    for s,H in measures.items():
        e=normop(err(*whiten(F,H)))*1.e6
        b=stats[s]
        if e.max()>b['clocks'].max():
            u,v=np.unravel_index(e.argmax(),e.shape)
            b['where']=[index,float(D.N.v[u]),float(D.N.phi[v])]
        b['clocks'][index]=max(e.max(),b['clocks'][index])
  assert index==steps*71 and np.max(abs(F-Y))<1.e-6
  report('BLOCK',lo=l,az=az,elapsed=time.monotonic()-start,memory=memory())
 for s,b in stats.items():
    u=b.pop('clocks')
    report("AUDIT",scale=s,az=az,n=n,steps=steps,peak=u.max(),integer=u[::steps].max(),
           quarter=u[::(steps//4)].max(),**b)

def main():
 physical.get_center=protected.compile_kernel()
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 az,n,steps=map(int,sys.argv[6:9]);threshold=float(sys.argv[9])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 u=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(u.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
 base=np.load('belt-quartic.npz',allow_pickle=False)['x']
 assert base.shape==(285,5649) and hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'

 repairs=restore()
 report("DATA",scale=float(setup.scale),sites=len(setup.sites),az=az,rad=n,steps=steps,
        total=sum(map(len,repairs.values())),seconds=time.monotonic()-start)
 assert len(setup.sites)==103 and az%240==0


 source=freeze_data(setup,grid,base,plan,repairs,az,n)
 scales=[(0.,0.),(.45,.45),(.55,.7),(.75,.55),(.75,.75),(1.,.75),(.75,1.),(1.,1.),(1.25,.75)]
 for a,k,t in [(480,4,4),(720,5,8),(960,8,8),(1200,7,12)]:
  audit(setup,grid,base,plan,repairs,source,a,k,t,scales)
if __name__=='__main__':main()
