"""A fixed repaired physical middle from the exchange triple.
The local samples use the six original jets on the first panel as
interpolation data. No rigorous coverage is claimed."""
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
   used=np.flatnonzero((np.asarray(B.power(2).sum(axis=0)).ravel()>1.e-20)|(abs(x0)>0.))
   used=used[allowed[used]]
   assert len(used)>0
   B=B[:,used]
   solve=factor(B.T@B+mu*R[used][:,used])
   BT=B.T.tocsr()
   for it in range(cycles):
       x=solve(BT@(y-f))
       r=f+B@x
       m=2.*r-y
       top=threshold(m[:n],price)
       if it==cycles-1:
           lam=np.maximum(m,0.)
           lam[:n]=np.maximum(m[:n]-top,0.)
           mass=float(lam[:n].sum())
           lam/=max(1.e-30,mass)
           w=np.zeros_like(x0);j=0
           for d,Q in band:
               w+=Q.T@lam[j:j+len(d)]
               j+=len(d)
           dual=mass,lam@f,w,max(r[n:],default=0.)
       m[n:]=np.minimum(m[n:],0.);m[:n]=np.minimum(m[:n],top)
       y+=1.57*(m-r)
   step=np.zeros_like(x0);step[used]=x
   if C is not None:step=C@step
   return step, float(max(0.,r[:n].max())), n, len(f)-n,len(used),dual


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
    index=physical.distinct(C[...,0],.9985,n,limit)
    if index is None:return
    i,j=index
    y,a,b,s,t,u,v,w=C[index].T
    nu=np.stack([u,v,w])
    r=.99928
    tangent=X[1][:,i,j]*a+X[2][:,i,j]*b
    row={1:-radius*s*nu-2.*r*a*tangent,2:-radius*t*nu-2.*r*b*tangent,
         3:radius*a*a*nu,4:2.*radius*a*b*nu,5:radius*b*b*nu}
    return y-r,physical.material(V,index,row)

def extremes(V,X,Y):
    U,W=whiten(X,V.mult);A,B=whiten(Y,V.mult)
    e=dot(A,A)-1.;f=dot(A,B);g=dot(B,B)-1.
    d=A-U;h=B-W
    lo=(dot(d,d)-e,dot(d,h)-f,dot(h,h)-g)
    hi=(e,f,g)
    def scale(co):
        a,b,c=co
        return .5*(a+c+np.hypot(a-c,2.*b))
    return [(scale(hi),hi,A,B,1.),(scale(lo),lo,U,W,-1.)]

def metric_cuts(V,states,n,cut):
    for vals,(a,b,c),A,B,sign in states:
        index=physical.distinct(vals,cut,n,3600)
        if index is None:continue
        i,j=index
        theta=.5*np.arctan2(2.*b[index],a[index]-c[index])
        u,v=np.cos(theta),np.sin(theta)
        r,s,z=V.mult
        p=r[index]*u+s[index]*v;q=z[index]*v
        tang=A[:,i,j]*u+B[:,i,j]*v
        yield vals[index],physical.material(V,index,{1:2.*sign*p*tang,2:2.*sign*q*tang})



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

def assess(V,X,Y,Z,k):
    hi,lo=extremes(V,X,Y)
    a=float(hi[0].max());b=float(lo[0].max())
    del hi,lo
    cov=float(focal_cone(V,X,Y)[...,0].max())
    actual=float(normop(err(*whiten(Y,V.mult))).max())
    assert actual<=max(a,b)+1.e-11
    focus=float(V.N.residual(V.X,Y,False,False,True)['focus'][0])
    shift=float(np.sqrt(dot(Z[0],Z[0])).max())
    diam=gap=0.
    if k==0:
        diam=float(np.sqrt(dot(Y[0],Y[0])).max())
        gap=float(Y[0,0,0,0]-Y[0,1,0,-1])
    E=max(a,b)
    cost=E+.03*max(0.,cov-.99954)+2.*max(0.,shift-.0008)
    if k==0:cost+=3.*max(0.,diam-1.49325,.89638-gap)
    return (cost*1.e6,E*1.e6,actual*1.e6,focus,cov,shift,diam,gap)

def blend(V,F,Z,k,x,y,best):
    # Compute the upper term quadratically and the lower term affinely.
    U=V.apply(x);D=V.apply(y-x)
    A,B=whiten(F,V.mult);u,v=whiten(U,V.mult);r,s=whiten(D,V.mult)
    hi0=err(A+u,B+v)
    hi1=np.array([2.*dot(A+u,r),np.sqrt(2.)*(dot(A+u,s)+dot(B+v,r)),2.*dot(B+v,s)])
    hi2=np.array([dot(r,r),np.sqrt(2.)*dot(r,s),dot(s,s)])
    lo0=np.array([dot(u,u),np.sqrt(2.)*dot(u,v),dot(v,v)])-hi0
    lo1=-np.array([2.*dot(A,r),np.sqrt(2.)*(dot(A,s)+dot(B,r)),2.*dot(B,s)])
    def top(M):
        a,b,c=M
        return .5*np.max(a+c+np.hypot(a-c,np.sqrt(2.)*b))
    levels=[]
    for t in (1.,.75,.5,.375,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
        e=max(top(hi0+t*(hi1+t*hi2)),top(lo0+t*lo1))
        if e*1.e6<best[0]+.0000001:levels.append((e,t))
    del A,B,u,v,r,s,hi0,hi1,hi2,lo0,lo1
    choice=0.
    for i,(e,t) in enumerate(sorted(levels)[:4]):
        if e*1.e6>best[0]:break
        H=U+t*D
        trial=assess(V,F,F+H,Z+H,k)
        assert abs(e*1.e6-trial[1])<.00001
        if trial[0]<best[0]:best=trial;choice=t
    return x+choice*(y-x),best,choice

def solve_one(k,F,Z,U,V,G,C,goal,n):
    H=G.normal(int(k>0),U)[0]
    R=H+.000001*G.reg+sp.eye(G.n)*1.e-6+.02*sum(A.T@A for A in G.maps[0])
    R=(C.T@R@C).tocsr()
    rows=[];guards=[];x=np.zeros(G.n);y=x.copy()
    initial=best=assess(V,F,F,Z,k)
    for phase in range(18):
        if best[0]<goal*1.e6:break
        P=V.apply(y);Y=F+P
        cut=max(goal-.5e-6,(best[1]-max(1.,.14*best[1]))*1.e-6)
        states=extremes(V,F,Y)
        for d,B in metric_cuts(V,states,n,cut):
            rows.append((d-goal-B@y,B))
        del states
        L=focal_cone(V,F,Y)
        item=contact_focal(V,F,L,max(1,n//2),1100)
        if item:
            d,B=item
            guards.append((.08*(d-B@y),.08*B))
        del L
        for d,B in limits(V,Z[0]+P[0],Y[0],n,k,[0.]*5):
            guards.append((4.*(d-B@y),4.*B))
        del Y,P
        if not rows and not guards:break
        if not rows:rows=[(np.array([0.]),sp.csr_matrix((1,G.n)))]
        mu=max(.000085,.008*.64**phase)
        mass=min(.115,.006*1.42**phase)
        y,excess,m,b,used,dual=propose(R,rows,guards,C,mu,x,135,mass)
        E=V.apply(y-x);a1,a2=whiten(E,V.mult)
        norm=float(np.max(dot(a1,a1)+dot(a2,a2)))**.5
        del E,a1,a2
        y=x+min(1.,.001/max(1.e-12,norm))*(y-x)
        x,best,alpha=blend(V,F,Z,k,x,y,best)
        if k%8==0 and phase%8==0:report('ITER',clock=k,phase=phase,rows=m,guards=b,used=used,alpha=alpha,
               trial=1.e6*(goal+excess),best=best,memory=memory(),seconds=time.monotonic()-start)
    if False and rows:
        mass,cost,w,slack=dual
        t=float(np.sqrt(max(0.,x@(R@x))))
        z=factor(R)(w)
        q=float(np.sqrt(max(0.,w@z)))
        gapnorm=float(np.linalg.norm(R@z-w)/max(np.linalg.norm(w),1.e-22))
        report('TEST',clock=k,weight=mass,intercept=1.e6*(cost+goal),
               price=1.e6*(cost+goal-t*q),amount=t,slope=q,solve_residual=gapnorm,
               worst_guard=1.e6*max((np.max(d+B@x) for d,B in guards),default=0.))
    if k%8==0 or best[3]>.9989 or best[2]>91.:report("POSITION",clock=k,source=initial,saved=best,
           seconds=time.monotonic()-start,memory=memory())
    return x,best
def loadfield(path):
    with np.load(path,allow_pickle=False) as p:
        return dict(knots=p["knots"].tolist(),angular=int(p["angular"])),p['y']

def weighted(D,grid,plan,base,repairs,w):
    V=basis(D,grid,False)
    Y=V.X+V.apply(base[-1])+basis(D,w[0],False).apply(w[1])
    return physical.create(None,Y)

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


def tips(F):
    return np.asarray([F[1,2,0,0],F[2,1,0,0],F[1,2,0,-1],F[2,0,0,-1]])

def frame_lock(B,F,H):
    global allowed
    n=B.shape[1]-1
    L=sp.vstack([B.maps[j][a][[i]] for j,a,i in [(1,2,0),(2,1,0),(1,2,n),(2,0,n)]],format='csr')
    trial=np.random.default_rng(381).normal(size=B.n)
    assert abs(L@trial-tips(B.apply(trial))).max()<1.e-9
    direction=np.array([row.indices[np.argmax(abs(row.data))] for row in L])
    assert len(set(direction.tolist()))==4
    I=sp.eye(B.n,format='csr')
    W=L[:,direction].toarray()
    lift=(I[:,direction]@sp.csr_matrix(np.linalg.inv(W))).tocsr()
    P=(I-lift@L).tocsr()
    allowed=np.ones(B.n,dtype=bool)
    allowed[direction]=False
    assert abs((L@P).toarray()).max()<1.e-8
    d=tips(H)-tips(F)
    A=B.normal(0,F)[0]+.0000008*B.reg+.002*sum(A.T@A for A in B.maps[0])+sp.eye(B.n)*1.e-6
    solve=factor(A)
    U=np.stack([solve(u) for u in L.toarray()],axis=-1)
    initial=U@np.linalg.solve(L@U,d)
    initial+=lift@(d-L@initial)
    report("FRAME",pivots=direction.tolist(),before=d.tolist(),linear=float(abs(L@initial-d).max()))
    return P,initial

def kernel(w,x):
    v=x/w
    z=np.maximum(0.,1.-v*v)
    return [z**3,-6.*v*z*z/w,(-6.*z*z+24.*v*v*z)/(w*w)]
def centerjet(w,x):
    r=.5*w
    h=1.e-4*r
    scales=[h,r,w]
    out=np.zeros((3,len(x)))
    for d in scales:
        a,b=[v for v in scales if v!=d]
        weight=a*b/((a-d)*(b-d))
        t=x/d
        u=np.clip(t,-1.,1.)
        fp=u-u**3+.6*u**5-u**7/7.
        f=.5*u**2-.25*u**4+.1*u**6-u**8/56.+fp*(t-u)
        fpp=(1.-u*u)**3
        out+=weight*np.array([d*d*f,d*fp,fpp])
    out[:,abs(x)>=w]=0.
    return out

def local(D,F,axis,center):
    # Physical coordinates are v L and the signed angular displacement times C.
    n=round(len(D.N.phi)-1)//240
    slots=np.arange(n+1)
    if axis:slots=-1-slots
    u=D.N.L*np.asarray(D.N.v)
    vv=D.N.C*(np.asarray(D.N.phi)[slots]-D.N.phi[slots[0]])
    end=np.searchsorted(u,D.f.sites[1]*D.N.L*(1.-1.e-9))
    assert end>3 and n>3
    w=min(.004,.7*u[end],.7*abs(vv[-1]))
    U=np.unique(np.r_[np.linspace(0.,w,65),np.linspace(0.,.00005*w,33),np.geomspace(.00005*w,w,35)])
    V=U*(-1. if axis else 1.)
    def table(v,g):
        M=np.ones((len(g),len(v)))
        for i,x in enumerate(v):
            for j,y in enumerate(v):
                if i!=j:M[:,i]*=(g-y)/(x-y)
        return M
    # Auxiliary local diagnostics interpolate the six original jets on
    # the first panel. The correction itself is evaluated analytically.
    raw=F[:,:,:end+1,slots].copy()
    scale=np.broadcast_to(D.lam,F.shape[2:])[:end+1,slots]/D.N.C
    for j,(p,q) in enumerate(D.N.pairs):raw[j]*=scale**q
    Z=table(u[:end+1],U)@raw@table(vv,V).T
    vnorm=dot(Z[1],Z[1])[0,0]
    anorm=dot(Z[2],Z[2])[0,0]
    kh=-.12 if (axis or center) else -3.27
    qh=-.04/kh
    lift=qh*vnorm-Z[3,axis,0,0]
    shift=kh*anorm-Z[5,axis,0,0]
    c,d=kernel(w,U),kernel(w,V)
    p,q=centerjet(w,U),centerjet(w,V)
    old=[float(Z[3,axis,0,0]/vnorm),float(Z[5,axis,0,0]/anorm)]
    for i,(a,b) in enumerate(D.N.pairs):
        Z[i,axis]+=lift*p[a][:,None]*d[b][None,:]+shift*c[a][:,None]*q[b][None,:]
    A,B=Z[1:3]
    N=cross(B,A)
    delta=dot(N,N)
    N/=np.sqrt(delta)
    L,M,R=[dot(N,H) for H in Z[3:]]
    K=(L*R-M*M)/delta
    T=(L*dot(B,B)+R*dot(A,A)-2.*M*dot(A,B))/delta
    focus=.29866*.5*np.max(abs(T)+np.sqrt(np.maximum(0.,T*T-4.*K)))
    assert abs(K[0,0]+.04)<1.e-9
    return Z,dict(layer=w,old=old,axis=[float(L[0,0]/vnorm),float(R[0,0]/anorm),float(K[0,0])],
                  focus=float(focus),interval=[float(K.min()),float(K.max())])

def pay(D,F,H):
    a=[]
    for i in range(2):
        X,b=local(D,F,i,False)
        Y,c=local(D,H,i,True)
        E=normop(err(*whiten(X,physical.create(None,Y))))
        a.append(dict(axis=i,first=b,middle=c,error=float(E.max()*1.e6),tip=float(E[0,0]*1.e6)))
    return a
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


    move=dict(angular=120,knots=list(setup.sites))
    with np.load("tri-seed.npz",allow_pickle=False) as a:
        assert hashlib.sha256(a['y'].astype('<f8').tobytes()).hexdigest()=='7e4df4961d8727111b62afe2ed30707ed593e6f95b2a874b571e4cbbab583775'
        assert np.array_equal(a['knots'],move["knots"]) and int(a['angular'])==120
        first,middle=a["y"][-1]
    with np.load("fixed-axis-position.npz",allow_pickle=False) as a:
        assert hashlib.sha256(a['first'].astype('<f8').tobytes()).hexdigest()=='703f282392be857b40fdfc9df8b2eaceeeb6da9bb3753ead23bddf3e3e2f5e3e'
        assert np.array_equal(a['knots'],move["knots"]) and int(a['angular'])==120
        assert np.array_equal(a["middle"],middle)
        first=a["first"][-1]
    extra=[.5*(a+b) for a,b in zip(setup.sites[39:79],setup.sites[40:80])]
    finegrid=dict(angular=240,knots=sorted(list(setup.sites)+extra))
    def pose(az,n):
        D=Domain(setup,setup.sites,az,n)
        V=basis(D,move,False)
        F=next(addsteps(D,grid,plan,base,repairs,[],4,[0]))
        B=basis(D,grid,False)
        H=B.X+B.apply(base[-1])+V.apply(middle)
        X=V.apply(first)
        V=basis(D,finegrid,False)
        V.mult=physical.create(None,H)
        return D,V,F[1]+X,F[2]+X,H
    def check(D,V,F,Z,H,x,index):
        W=V.apply(x)
        Y=F+W
        gap=tips(Y)-tips(H)
        p=assess(V,Y,Y,Z+W,0)
        data=[[float(Y[3,i,0,-i]),float(Y[5,i,0,-i])] for i in (0,1)]
        assert max(abs(gap))<1.e-9
        report("AXIS",az=V.shape[1]-1,n=len(D.N.v)//102,index=index,gap=gap.tolist(),panels=data,
               mu=p,memory=memory(),elapsed=time.monotonic()-start)
    D,V,F,Z,H=pose(az,n)
    A,W,U,T,J=pose(480,2)
    G=basis(A,finegrid,True)
    C,x=frame_lock(G,U,J)
    report('SPACE',n=G.n)
    del A,W,T,J
    states=[x]
    check(D,V,F,Z,H,x,0)
    for j in range(5):
        dx=V.apply(x)
        y,best=solve_one(0,F+dx,Z+dx,U+G.apply(x),V,G,C,goal,n)
        x=x+y
        states.append(x)
        del dx
        check(D,V,F,Z,H,x,j+1)
    table=np.asarray(states)
    path=Path("fine-first.npz")
    np.savez(path,first=table,knots=finegrid["knots"],angular=finegrid["angular"])
    report("HASH",sha=hashlib.sha256(path.read_bytes()).hexdigest(),
           digest=hashlib.sha256(table.astype('<f8').tobytes()).hexdigest(),seconds=time.monotonic()-start)
    del V,F,Z,H,U,G,D
    for aa,nn in [(1200,10),(1680,11)]:
        D,V,F,Z,H=pose(aa,nn)
        for i,x in enumerate(states):check(D,V,F,Z,H,x,i)
        del D,V,F,Z,H
if __name__=="__main__":walk()
