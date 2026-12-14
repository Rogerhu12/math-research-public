"""Fit one actual comparison surface to an unaltered physical movie.
Use the exact generalized eigenvalue at every step. Numerical checks
only, including the added material and time grids.
"""
import r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion as physical
from r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion import (
  np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,memory,
  normop,err,whiten,basis,symmetric,pack,actual,whole,restore,
  dot,cross,contact,focal,limits,factor)
from itertools import chain

def threshold(data,total):
   active=data[data>0.]
   if not len(active) or active.sum()<=total:return 0.
   for _ in range(120):
       q=(active.sum()-total)/len(active)
       v=active[active>q]
       if len(v)==len(active):return q
       active=v
   x=np.sort(active)[::-1]
   return np.max((np.cumsum(x)-total)/np.arange(1,len(x)+1))

def propose(R,rows,limits,C,mu,x0,cycles,price):
   band=rows+limits
   B=sp.vstack([q[1] for q in band],format='csr')
   n=sum(len(q[0]) for q in rows)
   f=np.concatenate([q[0] for q in band])
   y=f+B@x0
   if C is not None:B=(B@C).tocsr()
   solve=factor(B.T@B+mu*R)
   BT=B.T.tocsr()
   for it in range(cycles):
       x=solve(BT@(y-f))
       r=f+B@x
       m=2.*r-y
       top=threshold(m[:n],price)
       m[n:]=np.minimum(m[n:],0.);m[:n]=np.minimum(m[:n],top)
       y+=1.57*(m-r)
   return C@x if C is not None else x, float(max(0.,r[:n].max())), n, len(f)-n

def panel(D,grid,plan,base,repairs):
 G=basis(D,grid,False)
 m,n=G.shape;h=n//2+1
 t=np.empty((m,h,570,3))
 r,s,q=G.mult
 assert abs(r-r[:,::-1]).max()+abs(q-q[:,::-1]).max()+abs(s+s[:,::-1]).max()<1.e-11
 for i,(_,_,F,_) in enumerate(actual(D,G,plan,base,repairs,4)):
  t[:,:,i],t[:,:,i+285]=pack(F,G.mult)
 assert i==284
 return t.reshape(-1,570,3)


import ctypes,subprocess
code=r'''
#include <algorithm>
#include <cmath>
#include <cassert>
extern "C" void envelope(const double* history,const double* goal,int n,int nt,double* out){
 #pragma omp parallel for num_threads(4)
 for(int i=0;i<n;i++){
    double p=1.+1.e-6*goal[3*i],q=1.e-6*goal[3*i+1],w=1.e-6*goal[3*i+2];
    double det=p*p-q*q-w*w;
    assert(det>.5);
    double top=-1.,s=0.,u=0.,v=0.;
    int index=-1;
    for(int j=0;j<nt;j++){
       const double *z=history+3*(i*nt+j);
       double a=z[0]-goal[3*i],b=z[1]-goal[3*i+1],c=z[2]-goal[3*i+2];
       double t=a*p-b*q-c*w;
       double x=(std::abs(t)+std::sqrt(std::max(0.,t*t-det*(a*a-b*b-c*c))))/det;
       if(x>top){
           top=x;index=j;s=t>=0?1.:-1.;
           u=s*b-x*q;v=s*c-x*w;
       }
    }
    double r=std::hypot(u,v);
    if(r==0.)r=u=1.;
    out[5*i]=top;out[5*i+1]=index;out[5*i+2]=s;out[5*i+3]=u/r;out[5*i+4]=v/r;
 }
}
'''
def compile_peak():
    Path('envelope.cc').write_text(code)
    subprocess.run(['g++','-O3','-std=c++17','-shared','-fPIC','-march=native','-fopenmp',
                    'envelope.cc','-o','envelope.so'],check=True)
    lib=ctypes.CDLL('./envelope.so')
    fn=lib.envelope
    fn.argtypes=[ctypes.c_void_p]*2+[ctypes.c_int]*2+[ctypes.c_void_p]
    fn.restype=None
    return fn

def evaluate(V,T,F,change):
    H=np.ascontiguousarray(pack(F,V.mult)[0].reshape(-1,3))
    m,h=T.shape[:2]
    assert H.shape[0]==m and T.flags.c_contiguous and T.dtype==H.dtype==np.dtype('float64')
    result=np.empty((m,5))
    envelope(T.ctypes.data,H.ctypes.data,m,h,result.ctypes.data)
    ix=result[:,0].argmax()
    peak,which=result[ix,:2]
    i,j=np.unravel_index(ix,(V.shape[0],(V.shape[1]+1)//2))
    fc=float(V.N.residual(V.X,F,False,False,True)['focus'][0])
    a,b=whiten(change,physical.create(None,F))
    norm=np.sqrt(dot(a,a)+dot(b,b)).max()
    shift=np.sqrt(dot(change[0],change[0])).max()
    cost=peak+3.e4*max(0.,fc-.998)+2.e6*max(0.,shift-.0008)
    return result,(float(cost),float(peak),fc,float(shift),float(norm),int(which),
                  float(V.N.v[i]),float(V.N.phi[j]))

def active(V,result,F,limit,threshold):
    index=np.flatnonzero(result[:,0]>threshold)
    assert len(index)
    if len(index)>limit:
        index=index[np.argsort(-result[index,0])[:limit]]
    peak,clock,sign,a,b=result[index].T
    i,j=np.unravel_index(index,(V.shape[0],(V.shape[1]+1)//2))
    angle=.5*np.arctan2(b,a)
    r,s,t=V.mult
    q=r[i,j]*np.cos(angle)+s[i,j]*np.sin(angle)
    z=t[i,j]*np.sin(angle)
    speed=F[1][:,i,j]*q+F[2][:,i,j]*z
    cov=-2.*(sign+1.e-6*peak)*speed/dot(speed,speed)
    A=physical.material(V,(i,j),{1:cov*q,2:cov*z})
    return peak*1.e-6,A

def fit(V,T,Y,C,G,M,n,goal):
    R=G.normal(1,M)[0]+.00035*G.reg+.075*sum(A.T@A for A in G.maps[0])
    R=C.T@(R@C)
    x=np.zeros(G.n)
    y=x.copy()
    rows=[];guards=[]
    result,best=evaluate(V,T,Y,V.apply(x))
    report("BEFORE",data=best,seconds=time.monotonic()-start,memory=memory())
    for phase in range(30):
        U=V.apply(y);F=Y+U
        vals,current=evaluate(V,T,F,U)
        if current[0]<goal*1.e6:break
        level,B=active(V,vals,F,3600,min(goal*1.e6-.20,current[1]-.2))
        rows.append((level-goal-B@y,B))
        hits=[0.,0.,0.,0.,0.]
        for z,B in focal(V,F,V.N.cfg['R'],n,.992,240,.02,hits):
            guards.append((z+.02*.0035-B@y,B))
        for z,B in limits(V,U[0],F[0],n,1,hits):
            guards.append((3.*(z-B@y),3.*B))
        mu=max(.025,1.2*.7**phase);mass=min(.22,.007*1.5**phase)
        y,e,r,h=propose(R,rows,guards,C,mu,x,110,mass)
        chosen=0.
        for t in (1.,.625,.375,.25,.125,.0625,.03125,.015625,.0078125):
            Z=V.apply(x+t*(y-x))
            _,trial=evaluate(V,T,Y+Z,Z)
            if trial[0]<best[0]:
                best=trial;chosen=t
            elif chosen:break
        x+=chosen*(y-x)
        report("ROUND",phase=phase,data=best,step=chosen,affine=(e+goal)*1.e6,rows=r,guards=h,
               memory=memory(),seconds=time.monotonic()-start)
        if best[0]<goal*1.e6:break
    return x,best

def audit(setup,grid,plan,base,repairs,move,x,a,k,h):
    peak=0.;where=None;maxima=np.zeros(71*h+1)
    focus=0.;change=0.;absolute=0.;K=[100.,-100.]
    for l in range(0,102,17):
        D=Domain(setup,setup.sites[l:l+18],a,k)
        V=basis(D,grid,False)
        U=basis(D,move,False).apply(x)
        Y=V.X+V.apply(base[-1])+U
        W=physical.create(None,Y)
        u,v=whiten(U,W)
        change=max(change,float(np.sqrt(dot(u,u)+dot(v,v)).max()))
        absolute=max(absolute,float(np.sqrt(dot(U[0],U[0])).max()))
        focus=max(focus,float(V.N.residual(V.X,Y,False,False,True)['focus'][0]))
        N=cross(Y[1],Y[2])
        curv=(dot(Y[3],N)*dot(Y[5],N)-dot(Y[4],N)**2)/dot(N,N)**2
        K=[min(K[0],float(curv.min())),max(K[1],float(curv.max()))]
        for i,(_,_,F,_) in enumerate(actual(D,V,plan,base,repairs,h)):
            e=normop(err(*whiten(F,W)))
            maxima[i]=max(maxima[i],float(e.max()*1.e6))
            if e.max()*1.e6>peak:
                peak=e.max()*1.e6
                r,j=np.unravel_index(e.argmax(),e.shape)
                where=[i,float(D.N.v[r]),float(D.N.phi[j])]
        assert i==71*h and np.max(abs(Y-F-U))<1.e-6
    report("AUDIT",az=a,n=k,s=h,peak=peak,quarter=maxima[::h//4].max(),middle=maxima[-1],
           integer=maxima[::h].max(),where=where,focus=focus,shift=absolute,jet=change,K=K,
           elapsed=time.monotonic()-start,memory=memory())

def main():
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



 global envelope
 envelope=compile_peak()
 move=dict(angular=int(sys.argv[10]),
           knots=[setup.sites[k] for k in sorted(set(fine+list(range(0,17))+list(range(69,81))))])
 D=Domain(setup,setup.sites,az,n)
 A=Domain(setup,setup.sites,120,1)
 V=basis(D,move,False)
 G=basis(A,move,True)
 C=symmetric(move)
 T=panel(D,grid,plan,base,repairs)
 B=basis(D,grid,False);Y=B.X+B.apply(base[-1])
 W=basis(A,grid,False);M=W.X+W.apply(base[-1])
 report("DIM",variables=int(G.n),columns=C.shape[1],elapsed=time.monotonic()-start,memory=memory())
 x,best=fit(V,T,Y,C,G,M,n,threshold*1.e-6)
 path=Path("target-surface.npz")
 np.savez(path,y=x,angular=move['angular'],knots=move['knots'])
 report("HASH",sha=hashlib.sha256(path.read_bytes()).hexdigest(),
        digest=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest(),
        state=best,seconds=time.monotonic()-start)
 del V,G,T,D,A,Y,M,B,W
 for a,k,h in [(az,n,4),(az+240,n+1,8),(az+480,n+2,12)]:
  audit(setup,grid,plan,base,repairs,move,x,a,k,h)

if __name__=='__main__':main()
