"""Couple the unrestricted initial pose with its actual symmetric central pose.
Compare all three physical positions after each step.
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

def active_caps(V,F,H,P,Q,gate,n):
    # The two convex tests are expressed in the fixed original middle frame.
    U,S=whiten(F,V.mult)
    A,B=whiten(F+P,V.mult)
    W,T=whiten(H,V.mult)
    C,D=whiten(H+Q,V.mult)
    a,b,c=err(A,B);d,e,f=err(C,D)
    u,v=A-U,B-S
    w,t=C-W,D-T
    for sign in (1.,-1.):
        if sign>0:
            p=a-d+dot(w,w)
            r=(b-e)/np.sqrt(2.)+dot(w,t)
            q=c-f+dot(t,t)
            L,J,M,N=A,B,W,T
        else:
            p=d-a+dot(u,u)
            r=(e-b)/np.sqrt(2.)+dot(u,v)
            q=f-c+dot(v,v)
            L,J,M,N=U,S,C,D
        vals=.5*(p+q+np.hypot(p-q,2*r))
        idx=physical.distinct(vals,gate,n,3000)
        if idx is None:continue
        i,j=idx
        th=.5*np.arctan2(2*r[idx],p[idx]-q[idx])
        x,y=np.cos(th),np.sin(th)
        l,z,o=V.mult
        g=l[idx]*x+z[idx]*y;h=o[idx]*y
        def matrix(A,B):
            tangent=2*sign*(A[:,i,j]*x+B[:,i,j]*y)
            return physical.material(V,idx,{1:g*tangent,2:h*tangent})
        yield vals[idx],matrix(L,J),-matrix(M,N)


def change(V,C,x):
    return V.apply(x[:C.shape[0]]),V.apply(C@x[C.shape[0]:])

def rates(F):
    N=cross(F[2],F[1]);d=np.sqrt(dot(N,N))
    k=dot(N,F[5])/(d*dot(F[2],F[2]))
    q=dot(N,F[3])/(d*dot(F[1],F[1]))
    return dict(ax=[[float(k[0,i]),float(q[0,i]),float(k[0,i]*q[0,i])] for i in (0,-1)], 
        low=float(k[0].min()),high=float(k[0].max()),kmin=float((k*q)[0].min()),kmax=float((k*q)[0].max()))

def price(V,views,A,B):
    (X,Z),(Y,T)=views
    H=physical.create(None,Y+B)
    strain=normop(err(*whiten(X+A,H)))
    e=float(strain.max())*1.e6
    a,b=np.unravel_index(strain.argmax(),strain.shape)
    focus=cone=shift=0.
    for (F,L),Q in zip(views,(A,B)):
        focus=max(focus,float(V.N.residual(V.X,F+Q,False,False,True)['focus'][0]))
        cone=max(cone,float(focal_cone(V,F,F+Q)[...,0].max()))
        shift=max(shift,float(np.sqrt(dot(L[0]+Q[0],L[0]+Q[0])).max()))
    assert np.max(abs(B[:3]-exchange(B)[:3]))<1.e-8
    F=X+A
    rad=float(np.sqrt(dot(F[0],F[0])).max())
    gap=float(F[0,0,0,0]-F[0,1,0,-1])
    pair=float(normop(err(*whiten(F,frame(F)))).max())*1.e6
    fee=e+6.e4*max(0.,cone-.99937)+3.e6*max(0.,rad-1.493262,.89639-gap,shift-.0014)
    return dict(cost=fee,peak=e,pair=pair,focus=focus,cone=cone,radius=rad,gap=gap,shift=shift,
         maximum=[float(V.N.v[a]),float(V.N.phi[b])],first=rates(F),central=rates(Y+B))

def step(V,G,C,views,small,n,rounds):
    N=G.n+C.shape[1]
    def normal(F,j):
        return G.normal(j,F)[0]+.000004*G.reg+.003*sum(A.T@A for A in G.maps[0])+sp.eye(G.n)*1.e-6
    R=sp.block_diag((normal(small[0],0),C.T@(normal(small[1],1)@C)),format='csr')
    x=np.zeros(N);y=x.copy();rows=[];guards=[]
    X,Z=views[0];H,T=views[1]
    V.mult=physical.create(None,H)
    initial=best=price(V,views,*change(V,C,x))
    for k in range(rounds):
        P,Q=change(V,C,y)
        gate=max(1.,best['peak']-min(5.,.19*best['peak']))*1.e-6
        for d,A,B in active_caps(V,X,H,P,Q,gate,max(1,n//2)):
            L=sp.hstack((A,B@C),format='csr')
            rows.append((d-L@y,L))
        if not rows:break
        for j,((F,Z0),U) in enumerate(zip(views,[P,Q])):
            def extend(A):
                if j:return sp.hstack((sp.csr_matrix((A.shape[0],G.n)),A@C),format='csr')
                return sp.hstack((A,sp.csr_matrix((A.shape[0],C.shape[1]))),format='csr')
            item=contact_focal(V,F,focal_cone(V,F,F+U),n,500)
            if item:
                d,B=item;L=extend(B)
                guards.append((.02*(d-L@y),.02*L))
            for d,B in limits(V,Z0[0]+U[0],F[0]+U[0],n,j,[0.]*5):
                L=extend(B)
                guards.append((5.*(d-L@y),5.*L))
        y,m,l,test,d=propose(R,rows,guards,max(.00015,.011*.71**k),x,115,min(.09,.005*1.37**k))
        U,W=change(V,C,x)
        dir0,dir1=change(V,C,y-x)
        ref=physical.create(None,H+W)
        v,w=whiten(X+U,ref);z,h=whiten(H+W,ref)
        t,u=whiten(dir0,ref);r,s=whiten(dir1,ref)
        L=err(v,w)-err(z,h)
        M=np.stack([2.*(dot(v,t)-dot(z,r)),np.sqrt(2.)*(dot(w,t)+dot(v,u)-dot(h,r)-dot(z,s)),2.*(dot(w,u)-dot(h,s))])
        K=err(t,u)-err(r,s)
        levels=sorted((np.max(normop(L+dx*(M+dx*K)))*1.e6,dx) for dx in
                       [1.,.75,.5,.375,.25,.125,.0625,.03125,.015625,.0078125,.00390625])
        del M,L,K,ref,v,w,z,h,t,u,r,s
        alpha=0.
        for val,f in levels[:4]:
            if val>best['cost']+.05:break
            offer=price(V,views,U+f*dir0,W+f*dir1)
            if offer['cost']<best['cost']:best=offer;alpha=f
        x=x+alpha*(y-x)
        report('STEP',step=k,trial=test,peak=best['peak'],pair=best['pair'],used=d,rows=m,guards=l,alpha=alpha,
                time=time.monotonic()-start,memory=memory())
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

    move=dict(angular=120,knots=list(setup.sites))
    with np.load('tri-seed.npz',allow_pickle=False) as z:
        assert np.array_equal(z["knots"],move["knots"]) and z["angular"]==move["angular"]
        assert hashlib.sha256(z["y"].astype("<f8").tobytes()).hexdigest()=="7e4df4961d8727111b62afe2ed30707ed593e6f95b2a874b571e4cbbab583775"
        seed=z['y'][-1]
    C=symmetric(move).tocsr()
    def pose(az,n):
        D=Domain(setup,setup.sites,az,n)
        F=next(addsteps(D,grid,plan,base,repairs,[],4,[0]))
        V=basis(D,grid,False)
        T=V.apply(base[-1]);H=V.X+T
        assert np.max(abs(exchange(H)[:3]-H[:3]))<1.e-8
        W=basis(D,move,False)
        dx,dy=[W.apply(coef) for coef in seed]
        return D,[(F[1]+dx,F[2]+dx),(H+dy,T+dy)]
    D,views=pose(az,n)
    V=basis(D,move,False)
    A,small=pose(480,1)
    G=basis(A,move,True)
    # Evaluation-only bases do not require a preformed global matrix.
    assert C.shape[0]==G.n
    x=np.zeros(G.n+C.shape[1])
    states=[x]
    report('START',space=[G.n,C.shape[1]],initial=price(V,views,*change(V,C,x)),memory=memory())
    for k in range(5):
        updated=[(F+P,Z+P) for (F,Z),P in zip(views,change(V,C,x))]
        compact=[F+P for (F,Z),P in zip(small,change(G,C,x))]
        q,best=step(V,G,C,updated,compact,n,20)
        x=x+q;states.append(x)
        report('CHANGE',stage=k,price=best,memory=memory(),seconds=time.monotonic()-start)
    table=seed[None,...]+np.array([[z[:G.n],C@z[G.n:]] for z in states])
    path=Path('exchange-and-middle.npz')
    np.savez(path,y=table,knots=move["knots"],angular=move["angular"])
    report('HASH',sha=hashlib.sha256(path.read_bytes()).hexdigest(),
           digest=hashlib.sha256(table.astype('<f8').tobytes()).hexdigest(),seconds=time.monotonic()-start)
    del D,V,G,A,views,small,updated,compact
    for az,n in [(1440,9),(1680,11)]:
        D,views=pose(az,n)
        V=basis(D,move,False)
        for k,z in enumerate(table-seed[None,...]):
            P,Q=V.apply(z[0]),V.apply(z[1])
            report('AUDIT',az=az,n=n,stage=k,price=price(V,views,P,Q),memory=memory(),seconds=time.monotonic()-start)
        del V,views,D,P,Q

if __name__=='__main__':walk()