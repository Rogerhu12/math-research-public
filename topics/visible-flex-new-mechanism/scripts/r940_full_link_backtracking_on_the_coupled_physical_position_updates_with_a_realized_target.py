"""Simultaneous update of a physical half motion against one induced
metric. Each constraint uses a maximizing time on the actual degree-eight
Gram polynomial of its own material label. Per-step spatial remeasurement
and verification on independent angle and meridian grids are numerical.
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

def loadfield(path):
    with np.load(path,allow_pickle=False) as p:
        return dict(knots=p["knots"].tolist(),angular=int(p["angular"])),p['y']

def weighted(D,grid,plan,base,repairs,w):
    V=basis(D,grid,False)
    Y=V.X+V.apply(base[-1])+basis(D,w[0],False).apply(w[1])
    return physical.create(None,Y)

import ctypes,subprocess
source=r'''
#include <cmath>
#include <algorithm>
#include <cassert>
struct J{double d[6];};
struct S{double a,b,c;};
inline double value(S s){
   double m=.5*(s.a+s.c), d=.5*(s.a-s.c);
   return std::abs(m)+std::sqrt(d*d+s.b*s.b);
}
struct Best{
 double val,t;
 S s;
 void update(S orig,double tau){
   double b=value(orig);
   if(b>val){val=b;s=orig;t=tau;}
 }
 void split(const S* poly,double base,double h,int depth,double tol){
   update(poly[0],base);update(poly[8],base+h);
   double bound=val;
   for(int i=1;i<8;i++)bound=std::max(bound,value(poly[i]));
   if(bound<=val+tol)return;
   assert(depth<23);
   S tmp[9],p[9],q[9];
   std::copy(poly,poly+9,tmp);
   for(int k=0;k<9;k++){
     p[k]=tmp[0];q[8-k]=tmp[8-k];
     for(int i=0;i<8-k;i++){
       S x=tmp[i],y=tmp[i+1];
       tmp[i]={.5*(x.a+y.a),.5*(x.b+y.b),.5*(x.c+y.c)};
     }
   }
   update(p[8],base+.5*h);
   split(p,base,.5*h,depth+1,tol);
   split(q,base+.5*h,.5*h,depth+1,tol);
 }
};

extern "C" void separate(const J *raw,const J *left,const J *right,
                        int np,double tol,double *out){
 const double a[5]={1.,4.,6.,4.,1.};
 const double b[9]={1.,8.,28.,56.,70.,56.,28.,8.,1.};
 #pragma omp parallel for num_threads(4)
 for(int p=0;p<np;p++){
     J x[5];
     for(int i=0;i<5;i++) for(int j=0;j<6;j++)
       x[i].d[j]=raw[5*p+i].d[j]+.25*((4-i)*left[p].d[j]+i*right[p].d[j]);
     S grams[9]={};
     for(int i=0;i<5;i++)for(int j=0;j<5;j++){
       const double w=a[i]*a[j]/b[i+j];
       const double *u=x[i].d,*v=x[j].d;
       S &z=grams[i+j];
       for(int axis=0;axis<3;axis++){
         z.a+=w*u[axis]*v[axis];z.b+=w*u[axis]*v[axis+3];z.c+=w*u[axis+3]*v[axis+3];
       }
     }
     for(S &z:grams){z.a-=1.;z.c-=1.;}
     Best best={-1.,0.,{}};
     best.split(grams,0.,1.,0,tol);
     double *d=out+5*p;
     d[0]=best.val;d[1]=best.t;d[2]=best.s.a;d[3]=best.s.b;d[4]=best.s.c;
 }
}
'''
def compile_kernel():
    Path('link.cc').write_text(source)
    subprocess.run(['g++','-std=c++17','-march=native','-fopenmp','-O3','-shared','-fPIC',
                    'link.cc','-o','link.so'],check=True)
    lib=ctypes.CDLL('./link.so')
    fn=lib.separate
    fn.argtypes=[ctypes.c_void_p]*3+[ctypes.c_int,ctypes.c_double,ctypes.c_void_p]
    fn.restype=None
    return fn

def basis4(t):
    t=np.asarray(t)
    return np.stack([a*(1.-t)**(4-j)*t**j for j,a in enumerate((1.,4.,6.,4.,1.))],axis=-1)
nodes=np.arange(5)*.25
collocation=np.linalg.inv(basis4(nodes))

clocks=np.array([0,1,3,6,10,14,19,24,29,34,39,43,45,49,54,61,71])
groups=np.searchsorted(clocks[1:],np.arange(71),side='right')

def weight(k,t):
    g=groups[k]
    return (k-clocks[g]+t)/(clocks[g+1]-clocks[g])
def expanded(x,k):
    if k==71:return x[-1]
    g=groups[k]
    return x[g]+weight(k,0.)*(x[g+1]-x[g])

def one(V,F):
    return np.ascontiguousarray(np.concatenate(whiten(F,V.mult)).reshape(6,-1).T)

def links(D,V,grid,plan,base,repairs):
    data=[]
    count=0
    for k,t,F,Z in whole(D,grid,plan,base,repairs,4):
        a=one(V,F)
        data.append(a)
        if len(data)<5:continue
        b=np.stack(data,axis=1)
        y=b[:,0:1]+np.einsum('ij,njk->nik',collocation,b-b[:,0:1],optimize=False)
        yield count,np.ascontiguousarray(y),F,Z
        data=[a];count+=1
    assert count==71 and len(data)==1

def highest(B,left,right):
    assert B.flags.c_contiguous and B.dtype==left.dtype==right.dtype==np.dtype('float64')
    assert B.shape==(len(left),5,6) and left.shape==right.shape==(len(B),6)
    out=np.empty((len(B),5))
    kernel(B.ctypes.data,left.ctypes.data,right.ctypes.data,len(B),5.e-11,out.ctypes.data)
    return out

def active(V,k,H,X,Y,samples,x,cut,limit,n):
    h=samples[:,0].reshape(V.shape)
    idx=physical.distinct(h,cut,n,limit)
    if idx is None:return None
    i,j=idx
    pos=np.ravel_multi_index(idx,V.shape)
    peak,t,a,b,c=samples[pos].T
    sign=np.where(a+c>=0.,1.,-1.)
    ang=.5*np.arctan2(2.*b,a-c)+np.where(sign<0.,.5*np.pi,0.)
    u,v=np.cos(ang),np.sin(ang)
    r,s,z=V.mult
    p=r[idx]*u+s[idx]*v;q=z[idx]*v
    B=np.einsum('ij,ijk->ik',basis4(t),H[pos])
    B+=(1.-t[:,None])*X[pos]+t[:,None]*Y[pos]
    tangent=B[:,:3].T*u+B[:,3:].T*v
    assert np.max(abs(sign*(dot(tangent,tangent)-1.)-peak))<1.e-12
    row=physical.material(V,idx,{1:tangent*(2.*sign*p),2:tangent*(2.*sign*q)})
    g=groups[k];w=weight(k,t)
    return g,peak-(1.-w)*(row@x[g])-w*(row@x[g+1]),row,w

def regularizers(setup,grid,move,plan,base,repairs):
    A=Domain(setup,setup.sites,120,1)
    V=basis(A,move,True)
    R=[]
    mass=.0010*V.reg+.40*sum(B.T@B for B in V.maps[0])
    for i,(k,t,W,Z) in enumerate(whole(A,grid,plan,base,repairs,1)):
        if i in clocks[:-1]:
            R.append(V.normal(int(i>0),W)[0]+mass)
    assert len(R)==len(clocks)-1
    return R

def guards(V,F,Z,k,n):
    if k==71:return []
    hits=[0.]*5
    g=groups[k];w=weight(k,0.)
    rows=[]
    for d,B in focal(V,F,V.N.cfg['R'],n,.995,140,.016,hits):
        rows.append((False,g,d+.016*.0013,B,w))
    for d,B in limits(V,Z[0],F[0],n,k,hits):
        rows.append((False,g,2.*d,2.*B,w))
    return rows

def update(R,rows,x0,mu,cap,steps):
    m,p=x0.shape
    active=[];other=[]
    T=[.023*Q for Q in R]
    for primary,g,d,B,w in rows:
        v=np.broadcast_to(w,(len(d),))
        band=[sp.csr_matrix((len(d),p))]*(m-1)
        for j,t in ((g,1.-v),(g+1,v)):
            if j<m-1 and np.max(t)>0:
                band[j]=B.multiply(t[:,None]).tocsr()
                T[j]+=B.T@band[j]
        A=sp.hstack(band,format='csr')
        A.eliminate_zeros()
        (active if primary else other).append((d,A))
    n=sum(len(d) for d,_ in active)
    d=np.concatenate([d for d,A in active+other])
    B=sp.vstack([A for d,A in active+other],format='csr')
    BT=B.T.tocsr()
    del active,other
    solve=[factor(t+.98*mu*h) for t,h in zip(T,R)]
    x=x0[:-1].copy();u=np.zeros(len(d));z=x.copy()
    for iteration in range(steps):
        u+=.98*(d+B@z.ravel())
        h=threshold(u[:n],cap)
        u[:n]=np.maximum(0.,u[:n]-h)
        u[n:]=np.maximum(0.,u[n:])
        a=(BT@u).reshape(m-1,p)
        for j in range(m-1):
            y=solve[j](T[j]@x[j]-.98*a[j])
            z[j]=2.*y-x[j];x[j]=y
    q=d+B@x.ravel()
    out=np.zeros_like(x0);out[:-1]=x
    return out,1.e6*q[:n].max(),1.e6*q[n:].max(initial=0.),len(d)

def pricing(V,raw,x,cut,n,limit):
    top=(-1.,);hits=[]
    zeros=np.zeros((len(raw[0]),6))
    left=one(V,V.apply(x[0]))
    for k,H in enumerate(raw):
        right=one(V,V.apply(expanded(x,k+1))) if k<70 else zeros
        out=highest(H,left,right)
        r=out[:,0].argmax()
        if out[r,0]>top[0]:
            i,j=np.unravel_index(r,V.shape)
            top=(out[r,0],k+out[r,1],V.N.v[i],V.N.phi[j])
        item=active(V,k,H,left,right,out,x,cut,limit,n)
        if item is not None:hits.append(item)
        left=right
    return (float(top[0]*1.e6),*(float(t) for t in top[1:])),hits

def solve(D,V,grid,plan,base,repairs,R,n,goal,cycles):
    raw=[];rows=[]
    for i,(_,_,F,Z) in enumerate(whole(D,grid,plan,base,repairs,1)):
        rows.extend(guards(V,F,Z,i,n))
    for k,H,_,_ in links(D,V,grid,plan,base,repairs):
        raw.append(H)
        if k%10==0:report('CACHE',link=k,memory=memory(),seconds=time.monotonic()-start)
    assert k==70
    x=np.zeros((len(clocks),R[0].shape[0]))
    best,hits=pricing(V,raw,x,goal-.4e-6,n,240)
    for g,d,B,w in hits:rows.append((True,g,d-goal,B,w))
    report('SEPARATION',iteration=0,price=best,best=best,memory=memory(),elapsed=time.monotonic()-start)
    for phase in range(cycles):
        # Price the full trial against every time link. Even the rejected full
        # trial supplies contact rows. At smaller trials admit only violations
        # near the current peak and keep a step only on actual improvement.
        mu=max(.12,.75*.86**phase);cap=min(.12,.018*1.35**phase)
        y,q,r,count=update(R,rows,x,mu,cap,80)
        report('TRIAL',iteration=phase,affine=goal*1.e6+q,guards=r,rows=count,
               memory=memory(),elapsed=time.monotonic()-start)
        tries=[]
        for fraction in (1.,.25,.0625,.015625):
            z=x+fraction*(y-x)
            gate=goal-.4e-6 if fraction==1. else max(goal-.4e-6,(best[0]-3.)*1.e-6)
            price,events=pricing(V,raw,z,gate,n,200 if fraction==1. else 70)
            tries.append((fraction,price))
            for g,d,B,w in events:rows.append((True,g,d-goal,B,w))
            if price[0]<best[0]:
                x=z;best=price
                break
        report('SEPARATION',iteration=phase+1,best=best,trials=tries,memory=memory(),elapsed=time.monotonic()-start)
        if best[0]<goal*1.e6:break
    assert not np.any(x[-1])
    return x,best

def audit(setup,grid,plan,base,repairs,x,w,az,n,sub):
    original=proposed=(-1.,)
    peak=np.zeros(5);gap=0.
    for j in range(0,102,17):
        D=Domain(setup,setup.sites[j:j+18],az,n)
        V=basis(D,w[0],False)
        V.mult=weighted(D,grid,plan,base,repairs,w)
        old=np.zeros((np.prod(V.shape),6))
        left=one(V,V.apply(x[0]))
        for k,H,_,_ in links(D,V,grid,plan,base,repairs):
            right=one(V,V.apply(expanded(x,k+1)))
            y=highest(H,left,right)
            z=highest(H,old,old)
            def more(q,r):
                ix=q[:,0].argmax();v=q[ix,0]*1.e6
                if v<=r[0]:return r
                i,l=np.unravel_index(ix,V.shape)
                return tuple(map(float,(v,k+q[ix,1],V.N.v[i],V.N.phi[l])))
            original=more(z,original);proposed=more(y,proposed)
            left=right
        for i,(k,t,F,Z) in enumerate(whole(D,grid,plan,base,repairs,sub)):
            p=(1.-t)*expanded(x,k)+t*expanded(x,k+1)
            Y=V.apply(p)
            F+=Y;Z+=Y
            v=normop(err(*whiten(F,V.mult))).max()*1.e6
            focus=V.N.residual(V.X,F,False,False,True)['focus'][0]
            shift=np.sqrt(dot(Z[0],Z[0])).max()
            radius=0.
            if i==0:
                radius=np.sqrt(dot(F[0],F[0])).max()
                if not j:gap=F[0,0,0,0]-F[0,1,0,-1]
            peak=np.maximum(peak,[v,focus,shift,radius,0. if i%sub else v])
        assert i==71*sub
        report('STRIP',from_row=j,old=original,now=proposed,grid=peak.tolist(),
               memory=memory(),elapsed=time.monotonic()-start)
    assert peak[0]<=proposed[0]+.00011
    report('AUDIT',az=az,n=n,sub=sub,old=original,now=proposed,grid=peak.tolist(),
           gap=float(gap),memory=memory(),elapsed=time.monotonic()-start)

def walk():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af)
    plan=[]
    for name in sys.argv[3:6]:plan.extend(json.loads(Path(name).read_text()))
    az,n,steps=map(int,sys.argv[6:9]);goal=float(sys.argv[9])*1.e-6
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
   
   
    global kernel
    kernel=compile_kernel()
    w=loadfield('target-surface.npz')
    move=w[0]
    D=Domain(setup,setup.sites,az,n)
    V=basis(D,move,False)
    V.mult=weighted(D,grid,plan,base,repairs,w)

    R=regularizers(setup,grid,move,plan,base,repairs)
    x,best=solve(D,V,grid,plan,base,repairs,R,n,goal,int(sys.argv[10]))
    path=Path('multi-knot.npz')
    np.savez(path,y=x,times=clocks,angular=move['angular'],knots=move['knots'])
    report('HASH',sha=hashlib.sha256(path.read_bytes()).hexdigest(),
           digest=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest(),shape=list(x.shape),
           cost=best,seconds=time.monotonic()-start,memory=memory())
    del D,V,R
    for a,b,k in ((az,n,4),(960,8,8)):
        audit(setup,grid,plan,base,repairs,x,w,a,b,k)

if __name__=='__main__':walk()
