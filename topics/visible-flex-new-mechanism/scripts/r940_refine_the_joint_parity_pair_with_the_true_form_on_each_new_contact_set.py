"""Jointly change the two parity spaces and measure the even immersion at the
macroscopic exchange. Numerical fit on the full pair of closed poses.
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

import ctypes,subprocess
source=r'''
#include <cmath>
#include <algorithm>
#include <cassert>
struct V{
 double a,b,c;
 V operator+(V w)const{return {a+w.a,b+w.b,c+w.c};}
 V operator-(V w)const{return {a-w.a,b-w.b,c-w.c};}
 V operator*(double s)const{return {s*a,s*b,s*c};}
 double dot(V w)const{return a*w.a+b*w.b+c*w.c;}
 double sq()const{return dot(*this);}
};
struct J{V e,f,h[3];};
extern "C" void sharp(const J *ref,const J *now,int n,double R,double cut,double *out){
#pragma omp parallel for num_threads(4)
 for(int i=0;i<n;i++){
    J X=ref[i],Y=now[i];
    double a=X.e.sq(),b=X.e.dot(X.f),c=X.f.sq(),d=a*c-b*b;
    double l=2*Y.e.dot(X.e)-a,m=Y.e.dot(X.f)+Y.f.dot(X.e)-b,r=2*Y.f.dot(X.f)-c;
    double det=l*r-m*m;
    assert(d>0 && l>0 && det>0);
    double s[3],t[3];V Q[3];
    for(int k=0;k<3;k++){
       double u=X.e.dot(X.h[k]),v=X.f.dot(X.h[k]);
       s[k]=(u*c-b*v)/d;t[k]=(a*v-b*u)/d;
       Q[k]=(Y.h[k]-Y.e*s[k]-Y.f*t[k])*R;
    }
    double u=1/std::sqrt(l),v=-m*u/std::sqrt(det),w=std::sqrt(l/det);
    V A=Q[0]*(u*u),B=Q[0]*(u*v)+Q[1]*(u*w),C=Q[0]*(v*v)+Q[1]*(2*v*w)+Q[2]*(w*w);
    V p=(A+C)*.5,q=(A-C)*.5;
    double aa=q.sq(),ab=q.dot(B),bb=B.sq(),b0=p.dot(q),b1=p.dot(B);
    double delta=std::hypot(aa-bb,2*ab);
    double ub=p.sq()+.5*(aa+bb+delta)+2*std::hypot(b0,b1);
    double* target=out+8*i;
    target[0]=0.;
    if(ub<cut*cut)continue;
    double angle=.5*std::atan2(2*ab,aa-bb);
    double co=std::cos(angle),si=std::sin(angle);
    double U=co*b0+si*b1,W=-si*b0+co*b1;
    double x,y;
    if(U==0. && std::abs(W)<=delta){
       y=delta>0.?W/delta:0.;x=std::sqrt(std::max(0.,1.-y*y));
    }else{
       double lo=std::abs(U),hi=std::hypot(U,W);
       for(int k=0;k<65;k++){
          double h=(lo+hi)*.5,j=h+delta;
          if((U/h)*(U/h)+(W/j)*(W/j)>1)lo=h;else hi=h;
       }
       x=U/hi;y=W/(hi+delta);
       if(std::abs(x*x+y*y-1.)>1.e-8){
          y=std::clamp(y,-1.,1.);
          x=std::copysign(std::sqrt(std::max(0.,1.-y*y)),U);
       }
    }
    double arg=.5*std::atan2(si*x+co*y,co*x-si*y);
    double z=u*std::cos(arg)+v*std::sin(arg),h=w*std::sin(arg);
    double a0=z*z,a1=2*z*h,a2=h*h;
    V P=Q[0]*a0+Q[1]*a1+Q[2]*a2;
    double norm=std::sqrt(P.sq());
    if(norm<cut)continue;
    target[0]=norm;target[1]=z;target[2]=h;
    target[3]=s[0]*a0+s[1]*a1+s[2]*a2;
    target[4]=t[0]*a0+t[1]*a1+t[2]*a2;
    target[5]=P.a/norm;target[6]=P.b/norm;target[7]=P.c/norm;
 }
}
'''
def compile_kernel():
    Path('sharp.cc').write_text(source)
    subprocess.run(['g++','-std=c++17','-O3','-march=native','-fopenmp',
                    '-shared','-fPIC','sharp.cc','-o','sharp.so'],check=True)
    f=ctypes.CDLL('./sharp.so').sharp
    f.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int,ctypes.c_double,ctypes.c_double,ctypes.c_void_p]
    f.restype=None
    return f

radius=.29866
def contiguous(X):
    return np.ascontiguousarray(X[1:].reshape(15,-1).T)
def focal_cone(V,X,Y):
    U=contiguous(X);D=contiguous(Y)
    out=np.empty((len(D),8))
    sharp(U.ctypes.data,D.ctypes.data,len(D),radius,.990,out.ctypes.data)
    return out.reshape(V.shape+(8,))

def contact_focal(V,X,C,n,limit):
    index=physical.distinct(C[...,0],.9965,n,limit)
    if index is None:return
    i,j=index
    y,a,b,s,t,u,v,w=C[index].T
    nu=np.stack([u,v,w])
    r=.9981
    tangent=X[1][:,i,j]*a+X[2][:,i,j]*b
    row={1:-radius*s*nu-2.*r*a*tangent,2:-radius*t*nu-2.*r*b*tangent,
         3:radius*a*a*nu,4:2.*radius*a*b*nu,5:radius*b*b*nu}
    return y-r,physical.material(V,index,row)

def sanity():
    rng=np.random.default_rng(82461)
    X=rng.normal(size=(72,5,3))
    X[:,:2]=np.eye(3)[None,:2]+.03*X[:,:2]
    Y=X+.05*rng.normal(size=X.shape)
    out=np.empty((len(X),8))
    sharp(X.ctypes.data,Y.ctypes.data,len(X),radius,0.,out.ctypes.data)
    arg=np.pi*np.arange(8192)/8192
    for P,Q,s in zip(X,Y,out):
        z=np.column_stack((np.cos(arg),np.sin(arg)))
        z=np.vstack((z,s[1:3]))
        D=np.column_stack((z[:,0]**2,2.*z[:,0]*z[:,1],z[:,1]**2))
        W=(D@P[2:])@np.linalg.pinv(P[:2])
        B=D@Q[2:]-W@Q[:2]
        a=z@P[:2];b=z@Q[:2]
        L=(a*(2.*b-a)).sum(axis=1)
        f=radius*np.linalg.norm(B,axis=1)/L
        assert abs(L[-1]-1.)<1.e-11 and abs(f[-1]-s[0])<1.e-11
        assert f.max()-s[0]<1.e-11 and s[0]-f[:-1].max()<1.e-6
        assert np.max(abs(W[-1]-s[3:5]))<1.e-11
        assert np.max(abs(radius*B[-1]-s[0]*s[5:]))<1.e-11
    report("FORM",cases=len(X),rays=len(arg))

uncut=physical.corrected

def addsteps(D,grid,plan,base,repairs,parent,steps,times):
    lifts=[(basis(D,M,False),table) for M,table in parent]
    def selected(D,G,plan,x,steps):
        for i,t,Y in physical.physical(D,plan,steps):
            if steps*i+int(round(steps*t)) not in times:continue
            z=sum(r*u for r,u in zip(physical.blend(t),x[4*i:4*i+5]))
            Z=G.apply(z)
            yield i,t,Y+Z,Z
    stream=whole(D,grid,plan,base,repairs,steps)
    while True:
        try:
            physical.corrected=selected
            k,t,F,Z=next(stream)
        except StopIteration:
            break
        finally:
            physical.corrected=uncut
        clock=k*steps+int(round(t*steps))
        for V,table in lifts:
           P=V.apply(table[times.index(clock)])
           F+=P;Z+=P
        yield clock,F,Z


def exchange(F):
    G=F[:,[1,0,2],:,::-1].copy()
    G[[2,4]]*=-1.
    return G

def spaces(move,G):
    C=symmetric(move).tocsr()
    d=np.asarray(C.power(2).sum(axis=0)).ravel()
    K=2.*C@sp.diags(1./d)@C.T-sp.eye(C.shape[0])
    K=K.tocsr();K.eliminate_zeros()
    assert np.all(np.diff(K.indptr)==1)
    assert np.all(abs(K.data)==1.)
    assert np.all(K.indices[K.indices]==np.arange(K.shape[0]))
    def select(sign):
        i=np.arange(K.shape[0])
        q=np.flatnonzero((i<K.indices)|((i==K.indices)&(K.data==sign)))
        A=(sp.eye(C.shape[0])+sign*K)[:,q].tocsr()
        A.eliminate_zeros()
        return A@sp.diags(1./np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()))
    out={s:select(s).tocsr() for s in (-1,1)}
    assert sum(B.shape[1] for B in out.values())==G.n
    rng=np.random.default_rng(72296)
    for s,B in out.items():
        P=G.apply(B@rng.normal(size=B.shape[1]))
        residual=[float(abs(a-s*b).max()/max(1.,abs(a).max())) for a,b in zip(P,exchange(P))]
        report('PARITY',sign=s,n=B.shape[1],residual=residual)
        assert max(residual)<1.e-8
    return out

def frame(F):
    T=exchange(F)
    u,v,s,t=F[1],F[2],T[1],T[2]
    a=.5*(dot(u,u)+dot(s,s))
    b=.5*(dot(u,v)+dot(s,t))
    c=.5*(dot(v,v)+dot(t,t))
    d=a*c-b*b
    return 1./np.sqrt(a),-b/np.sqrt(a*d),np.sqrt(a/d)

def evaluate(V,F,Y,Z):
    m=frame(Y)
    E=normop(err(*whiten(Y,m)))
    top=float(E.max())*1.e6
    idx=np.unravel_index(E.argmax(),E.shape)
    v,w=Y[1],Y[2]
    N=cross(w,v);det=dot(N,N)
    K=(dot(N,Y[3])*dot(N,Y[5])-dot(N,Y[4])**2)/det**2
    fc=float(V.N.residual(V.X,Y,False,False,True)['focus'][0])
    cov=float(focal_cone(V,F,Y)[...,0].max())
    r=float(np.sqrt(dot(Y[0],Y[0])).max())
    gap=float(Y[0,0,0,0]-Y[0,1,0,-1])
    shift=float(np.sqrt(dot(Z[0],Z[0])).max())
    cost=top+2.e4*max(0.,cov-.99945)+2.e6*max(0.,r-1.49325,.89639-gap,shift-.0012)
    return dict(cost=cost,peak=top,focus=fc,cone=cov,radius=r,gap=gap,shift=shift,
        location=[float(V.N.v[idx[0]]),float(V.N.phi[idx[1]])],
        axis=[float(K[0,0]),float(K[0,-1])],axisdiff=float(np.max(abs(K-K[:,::-1]))))

def parity_report(Y):
    T=exchange(Y)
    H=frame(Y)
    A,B=whiten(Y,H)
    C,D=whiten(T,H)
    u=.5*(A+C);v=.5*(B+D)
    a=dot(u,u);b=dot(u,v);c=dot(v,v)
    lo=.5*(a+c-np.hypot(a-c,2.*b))
    assert np.min(lo)>1.e-6
    level=float(lo.min())
    i,j=np.unravel_index(lo.argmin(),lo.shape)
    det=a*c-b*b
    s=1./np.sqrt(a);t=-b/np.sqrt(a*det);h=np.sqrt(a/det)
    x=.5*(A-C);y=.5*(B-D)
    X=s*u;Y=t*u+h*v
    L=s*x;M=t*x+h*y
    N=cross(X,Y)
    z=.5*(dot(L,Y)-dot(M,X))
    omega=dot(M,N)*X-dot(L,N)*Y+z*N
    mL=cross(omega,X);mM=cross(omega,Y)
    p=dot(L-mL,L-mL);q=dot(M-mM,M-mM);r=dot(L-mL,M-mM)
    d=np.sqrt(.5*(p+q+np.hypot(p-q,2*r)))
    return dict(relative=level,index=[int(i),int(j)],maxrotation=float(np.sqrt(dot(omega,omega)).max()),
                difference=1.e6*float(d.max()),normal=float(abs(z).max()))
def directions(V,X,P,n,cut,test=None):
    # Frozen mean norm. Positive side at each foot with its own
    # quadratic term retained, opposite side linearized at X.
    W=frame(X)
    a,b,c=W
    m=exchange(X)
    u,v=whiten(X,W)
    A,B=whiten(m,W)
    d,e=whiten(P,W)
    j,k=whiten(exchange(P),W)
    p=dot(u,u)-1.+dot(u,d)-dot(A,j)+.5*dot(d,d)
    r=dot(u,v)+.5*(dot(u,e)+dot(v,d)-dot(A,k)-dot(B,j)+dot(d,e))
    q=dot(v,v)-1.+dot(v,e)-dot(B,k)+.5*dot(e,e)
    val=.5*(p+q+np.hypot(p-q,2*r))
    idx=physical.distinct(val,cut,n,6800)
    if idx is None:return
    i,t=idx
    h=.5*np.arctan2(2.*r[idx],p[idx]-q[idx])
    x,y=np.cos(h),np.sin(h)
    dx=a[idx]*x+b[idx]*y;dy=c[idx]*y
    M=(u[:,i,t]+d[:,i,t])*x+(v[:,i,t]+e[:,i,t])*y
    N=A[:,i,t]*x+B[:,i,t]*y
    N=N[[1,0,2]]
    direct=physical.material(V,idx,{1:M*dx,2:M*dy})
    partner=physical.material(V,(i,len(V.N.phi)-1-t),{1:-N*dx,2:N*dy})
    if test is not None:
        trial=V.apply(test)
        h0,h1=whiten(trial,W)
        t0,t1=whiten(exchange(trial),W)
        dy1=dot(M,h0[:,i,t]*x+h1[:,i,t]*y)
        dy2=dot(N,(t0[:,i,t]*x+t1[:,i,t]*y)[[1,0,2]])
        err=np.max(abs(dy1-dy2-(direct+partner)@test))
        report("PARTNER",error=float(err))
        assert err<1.e-11
    return val[idx],(direct+partner).tocsr()

def propose(R,rows,guards,mu,x0,cycles,mass):
    c=rows+guards
    B=sp.vstack([b for d,b in c],format='csr')
    f=np.concatenate([d for d,b in c])
    n=sum(len(d) for d,b in rows)
    y=f+B@x0
    used=np.flatnonzero((np.asarray(B.power(2).sum(axis=0)).ravel()>1.e-22)|(x0!=0.))
    B=B[:,used];T=B.T.tocsr()
    solve=factor(T@B+mu*R[used][:,used])
    for it in range(cycles):
        step=solve(T@(y-f));r=f+B@step
        w=2.*r-y;top=threshold(w[:n],mass)
        w[:n]=np.minimum(top,w[:n]);w[n:]=np.minimum(0.,w[n:])
        y+=1.56*(w-r)
    out=np.zeros_like(x0);out[used]=step
    return out,n,len(f)-n,float(r[:n].max()*1.e6),len(used)

def step(V,G,Y,X,Z,n,rounds):
    R=G.normal(0,Y)[0]+.000001*G.reg+.003*sum(A.T@A for A in G.maps[0])+sp.eye(G.n)*1.e-6
    rows=[];guards=[]
    x=np.zeros(G.n);y=x.copy()
    initial=best=evaluate(V,X,X,Z)
    test=np.random.default_rng(937).normal(size=G.n)*1.e-7
    for it in range(rounds):
        P=V.apply(y)
        cut=max(1.,best['peak']-max(.85,.17*best['peak']))
        hit=directions(V,X,P,max(1,n//2),cut*1.e-6,test if it==0 else None)
        if hit is not None:
            d,B=hit;rows.append((d-B@y,B))
        if not rows:break
        L=focal_cone(V,X,X+P)
        item=contact_focal(V,X,L,n,470)
        if item:
            d,B=item;guards.append((.015*(d-B@y),.015*B))
        for d,B in limits(V,Z[0]+P[0],X[0]+P[0],n,0,[0.]*5):
            guards.append((4.*(d-B@y),4.*B))
        del L,P
        y,a,b,trial,m=propose(R,rows,guards,max(.00006,.008*.64**it),x,115,min(.25,.015*1.56**it))
        U=V.apply(x);D=V.apply(y-x)
        alpha=0.
        W=frame(X+U)
        v,w=whiten(X+U,W);z,h=whiten(exchange(X+U),W)
        t,u=whiten(D,W);r,s=whiten(exchange(D),W)
        T=.5*(err(v,w)-err(z,h))
        M=np.stack([dot(v,t)-dot(z,r),(dot(w,t)+dot(v,u)-dot(h,r)-dot(z,s))/np.sqrt(2.),dot(w,u)-dot(h,s)])
        Q=.5*(err(t,u)-err(r,s))
        levels=sorted((np.max(normop(T+dx*(M+dx*Q)))*1.e6,dx) for dx in
                         [1.,.75,.5,.375,.25,.125,.0625,.03125,.015625,.0078125,.00390625])
        del W,T,M,Q,v,w,z,h,t,u,r,s
        for val,f in levels[:4]:
            if val>best['cost']+.1:break
            C=U+f*D
            offer=evaluate(V,X,X+C,Z+C)
            if offer['cost']<best['cost']:best=offer;alpha=f
        x=x+alpha*(y-x)
        report('STEP',it=it,used=m,rows=a,guards=b,trial=trial,
            accepted=alpha,price=best['peak'],time=time.monotonic()-start,memory=memory())
    return x,best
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
   
   

    global sharp
    sharp=compile_kernel()
    sanity()

    prev=dict(angular=120,knots=list(setup.sites))
    with np.load("parity-seed.npz",allow_pickle=False) as data:
        assert list(data["knots"])==prev["knots"] and data["angular"]==120
        assert hashlib.sha256(data["y"].astype("<f8").tobytes()).hexdigest()=="95815a70a127f205580743a06fb08c3b4bf202afcec67c4d9397f79f250d415c"
        seed=data["y"][5]
    extra=[.5*(a+b) for a,b in zip(setup.sites[39:79],setup.sites[40:80])]
    move=dict(angular=240,knots=sorted(list(setup.sites)+extra))
    def pose(az,n):
        D=Domain(setup,setup.sites,az,n)
        f=next(addsteps(D,grid,plan,base,repairs,[],4,[0]))
        assert f[0]==0
        P=basis(D,prev,False).apply(seed)
        return D,f[1]+P,f[2]+P
    D,F,Z=pose(az,n)
    V=basis(D,move,False)
    A,U,_=pose(480,2)
    G=basis(A,move,True)
    with np.load("parity-fine.npz",allow_pickle=False) as data:
        assert list(data["knots"])==move["knots"] and data["angular"]==240
        assert hashlib.sha256(data["y"].astype("<f8").tobytes()).hexdigest()=="cf5d1fffa1a36e3861216a8d83fdd2137f20250ce1fc1bcea49cd5353dd58439"
        x=data["y"][4]
    with np.load("joint-previous.npz",allow_pickle=False) as data:
        assert list(data["knots"])==move["knots"] and data["angular"]==240
        assert hashlib.sha256(data["y"].astype("<f8").tobytes()).hexdigest()=="f0d196b26cb386a2468dd49f7e2d5af61f29dfb00ffbf5fe4844832bf27e073d"
        x=data["y"][-1]
    states=[x]
    report("BEGIN",price=evaluate(V,F,F+V.apply(x),Z+V.apply(x)),immersion=parity_report(F+V.apply(x)))
    for stage in range(5):
        pose0=V.apply(x);Y=U+G.apply(x)
        dx,best=step(V,G,Y,F+pose0,Z+pose0,n,21)
        x=x+dx;states.append(x)
        report("CHANGE",stage=stage,nvar=G.n,price=best,memory=memory(),seconds=time.monotonic()-start)
    path=Path("exchange-next.npz")
    np.savez(path,y=np.array(states),angular=move['angular'],knots=move['knots'])
    report("HASH",sha=hashlib.sha256(path.read_bytes()).hexdigest(),
           digest=hashlib.sha256(np.array(states).astype('<f8').tobytes()).hexdigest(),seconds=time.monotonic()-start)
    del G,V,F,Z,A,U,D
    for aa,nn in [(1200,9),(1680,12)]:
        D,F,Z=pose(aa,nn)
        V=basis(D,move,False)
        for stage,z in enumerate(states):
            w=V.apply(z)
            report("AUDIT",az=aa,n=nn,stage=stage,price=evaluate(V,F,F+w,Z+w),immersion=parity_report(F+w),
                   memory=memory(),seconds=time.monotonic()-start)
        del D,F,Z,V

if __name__=='__main__':walk()