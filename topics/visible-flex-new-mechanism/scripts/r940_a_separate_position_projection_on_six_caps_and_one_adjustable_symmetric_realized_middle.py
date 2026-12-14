"""Couple six pairs of physical caps to the actual symmetric seventh
position. Hold the synchronized waist curve and first derivative fixed.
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

from scipy.interpolate import BSpline,CubicSpline
from scipy.integrate import cumulative_simpson
L=1.534398

class Map:
    def __init__(self,D,ref):
        self.phi=D.N.phi;self.radial=np.asarray(D.N.v)*D.N.L
        self.C=D.N.C
        self.scale=np.broadcast_to(D.lam,(len(self.radial),len(self.phi)))
        self.ref=ref
        v=ref[2,:2,0,:]
        a=ref[5,:2,0,:]
        speed=np.sqrt(np.sum(v*v,axis=0))
        arc=cumulative_simpson(speed*self.C,x=self.phi,initial=0.)
        f=L/arc[-1]
        self.s=arc*f
        self.u=speed*f
        self.du=f*np.sum(v*a,axis=0)/speed
        self.pairs=D.N.pairs
        self.n=960
        self.knots=(np.arange(self.n+7)-3)*L/self.n
        u,w=np.polynomial.legendre.leggauss(10)
        self.w=w/2
        self.dx=np.diff(self.s)
        self.ts=self.s[:-1,None]+self.dx[:,None]*(1+u[None,:])/2

    def changes(self,X,a):
        coeff=np.r_[-a[1],a,np.pi-a[-2]]
        h=BSpline(self.knots,coeff,3)
        alpha=h(self.s)
        k=h(self.s,1)
        angle=h(self.ts)
        x=np.r_[np.cumsum(((np.sin(angle)@self.w)*self.dx)[::-1])[::-1],0.]
        y=np.r_[0.,np.cumsum((np.cos(angle)@self.w)*self.dx)]
        tangent=np.stack([-np.sin(alpha),np.cos(alpha)])
        normal=np.stack([-np.cos(alpha),-np.sin(alpha)])
        P=[np.stack([x,y]),tangent*self.u,normal*(self.u**2*k)+tangent*self.du]
        alpha0=[P[i]-X[j,:2,0] for i,j in enumerate((0,2,5))]
        W=self.ref[1,2,0]-X[1,2,0]
        W1=self.ref[4,2,0]-X[4,2,0]
        W2=CubicSpline(self.phi,W1)(self.phi,1)/self.C
        return alpha0,[W,W1,W2],(x[0],y[-1])

    def update(self,X,change,r):
        P,W,end=change
        v=self.radial
        b=v/r
        u=np.maximum(0.,1.-b*b)
        c=[u**3,-6*b*u**2/r,(-6*u**2+24*b*b*u)/r**2]
        d=[v*c[0],c[0]+v*c[1],2*c[1]+v*c[2]]
        Y=X.copy()
        for j,(l,m) in enumerate(self.pairs):
            S=(self.C/self.scale)**m
            Y[j,:2]+=P[m][:,None,:]*c[l][None,:,None]*S
            Y[j,2]+=W[m][None,:]*d[l][:,None]*S
        return Y


def fresh(D,grid,base,angles):
    V=basis(D,grid,False)
    y=V.X+V.apply(base[-1])
    coord=Map(D,y)
    p=coord.changes(y,angles[-1])
    return coord,physical.create(None,coord.update(y,p,.14))
    
saved_grid,parents=loadfield("fixed-seed.npz")

def frames(D,grid,plan,base,repairs,steps,times,angles,coord):
    W=basis(D,saved_grid,False)
    assert parents.shape==(6,36343)
    for i,F,Z in addsteps(D,grid,plan,base,repairs,[],steps,times):
        Y=coord.update(F,coord.changes(F,angles[i]),.14)
        P=W.apply(parents[times.index(i)]) if i<284 else 0.
        yield i,Y+P,Z+(Y-F)+P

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

def project_separately(R,link,guards,G,mu,C):
    # Local and shared rows are two separate copies, without forming the
    # dense off-diagonal Schur update. Their sole coupling is in the prox.
    def layer(r,block,hard,M):
        B=sp.vstack([b for _,b in block+hard],format='csr') if block or hard else sp.csr_matrix((0,M.shape[0]))
        b=np.concatenate([v for v,_ in block+hard]) if block or hard else np.zeros(0)
        scale=(B@M).tocsr()
        ids=np.flatnonzero(np.asarray(scale.power(2).sum(axis=0)).ravel()>1.e-24)
        L=M[:,ids].tocsr()
        T=scale[:,ids]
        inv=factor(T.T@T+mu*(L.T@(r@L))) if len(ids) else lambda h:np.zeros(0)
        TT=T.T.tocsr()
        def fun(z):
            a=inv(TT@(z-b))
            return b+T@a,L@a
        return fun,b,sum(len(f) for f,_ in block)
    shared=[];parts=[]
    I=sp.eye(G.n,format='csr')[:,allowed]
    for l,terms in enumerate(link):
        parts.append(layer(R[l],[(d,Q) for d,Q,S in terms],guards[l],I))
        shared.extend((np.zeros_like(d),S) for d,Q,S in terms)
    disabled=C[~allowed,:].tocsr();disabled.eliminate_zeros()
    avail=np.ones(C.shape[1],dtype=bool);avail[disabled.indices]=False
    parts.append(layer(R[-1],shared,guards[-1],C[:,avail].tocsr()))
    return parts

def optimize(R,link,guards,G,mu,C,cycles,mass):
    parts=project_separately(R,link,guards,G,mu,C)
    state=[b.copy() for _,b,n in parts]
    N=parts[-1][2]
    assert N==sum(n for _,_,n in parts[:-1]) and N
    for count in range(cycles):
        projected=[];m=[];x=[]
        for z,(fun,b,n) in zip(state,parts):
            v,p=fun(z)
            projected.append(v);x.append(p)
            t=2.*v-z
            t[n:]=np.minimum(t[n:],0.)
            m.append(t)
        defects=m[-1][:N]+np.concatenate([a[:n] for a,(_,_,n) in zip(m[:-1],parts)])
        bound=threshold(defects,2.*mass)
        d=.5*np.maximum(0.,defects-bound)
        m[-1][:N]-=d
        j=0
        for a,(_,_,n) in zip(m[:-1],parts):
            a[:n]-=d[j:j+n];j+=n
        for z,a,b in zip(state,m,projected):z+=1.55*(a-b)
    defects=projected[-1][:N]+np.concatenate([a[:n] for a,(_,_,n) in zip(projected[:-1],parts)])
    assert not np.any(np.array(x)[:,~allowed])
    return np.array(x),float(defects.max()),N

def checks(V,views,x,previous=None):
    # Measure against the actual changed middle Gram, on this mesh only.
    Q=V.apply(x[-1])
    measure=physical.create(None,views[-1][1]+Q)
    strain=[];focus=cone=shift=gap=radius=0.
    for (i,F,Z),w in zip(views,x):
        P=V.apply(w)
        assert np.max(abs(P[:3,:,0,:]))<1.e-12
        Y=F+P
        r=normop(err(*whiten(Y,measure)))
        index=np.unravel_index(r.argmax(),r.shape)
        strain.append([float(1.e6*r[index]),float(V.N.v[index[0]]),float(V.N.phi[index[1]])])
        if previous is not None and max(z[0] for z in strain)>previous+1.e-8:return None
        focus=max(focus,float(V.N.residual(V.X,Y,False,False,True)['focus'][0]))
        cone=max(cone,float(focal_cone(V,F,Y)[...,0].max()))
        shift=max(shift,float(np.sqrt(dot(Z[0]+P[0],Z[0]+P[0])).max()))
        if not i:
            radius=float(np.sqrt(dot(Y[0],Y[0])).max())
            gap=float(Y[0,0,0,0]-Y[0,1,0,-1])
    assert strain[-1][0]<1.e-4
    peak=max(z[0] for z in strain)
    cost=peak+2.e4*max(0.,cone-.99925)+2.e6*max(0.,shift-.0008)+3.e6*max(0.,radius-1.49325,.89638-gap)
    return dict(cost=cost,peak=peak,strain=strain,focus=focus,cone=cone,shift=shift,gap=gap,radius=radius)

def solve(V,G,views,small,C,goal,n):
    R=[G.normal(int(i>0),Y)[0]+.00004*G.reg+.02*sum(A.T@A for A in G.maps[0])+sp.eye(G.n)*1.e-7
         for i,Y,_ in small]
    x=np.zeros((len(views),G.n))
    best=checks(V,views,x)
    report('BEGIN',**best,memory=memory())
    y=x.copy()
    link=[[] for _ in views[:-1]];guards=[[] for _ in views]
    for stage in range(21):
        gate=max(goal-1.e-6,(best['peak']-max(6.,.15*best['peak']))*1.e-6)
        Q=V.apply(y[-1])
        for l,(i,F,Z) in enumerate(views):
            P=V.apply(y[l])
            if i<284:
                for d,B,S in active_caps(V,F,views[-1][1],P,Q,gate,n):
                    link[l].append((d-goal-B@y[l]-S@y[-1],B,S))
            item=contact_focal(V,F,focal_cone(V,F,F+P),n,320)
            if item:
                d,B=item;guards[l].append((.016*(d-B@y[l]),.016*B))
            for d,B in limits(V,Z[0]+P[0],F[0]+P[0],n,i,[0.]*5):
                guards[l].append((4.*(d-B@y[l]),4.*B))
        mu=max(.003,.12*.72**stage)
        mass=min(.07,.002*1.7**stage)
        y,peak,N=optimize(R,link,guards,G,mu,C,140,mass)
        trial=None;before=best["cost"]
        for h in [1.,.5,.25,.125,.0625,.03125,.015625]:
            q=x+h*(y-x)
            check=checks(V,views,q,before)
            if check is not None and check['cost']<before:
                trial=q;best=check;break
        if trial is not None:x=trial
        report('ROUND',stage=stage,step=h if trial is not None else 0.,
               price=1.e6*(goal+peak),rows=N,actual=best,memory=memory(),seconds=time.monotonic()-start)
        if best['cost']<=goal*1.e6:break
    return x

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

    with np.load("positive-waist.npz",allow_pickle=False) as p:
        angles=p['p5000']
    assert steps==4 and angles.shape==(285,961)
    times=[0,116,140,156,220,228,284]
    move=dict(angular=120,knots=list(setup.sites))
    D=Domain(setup,setup.sites,az,n)
    V=basis(D,move,False)
    coord,V.mult=fresh(D,grid,base,angles)
    A=Domain(setup,setup.sites,480,1)
    G=basis(A,move,True)
    ca,_=fresh(A,grid,base,angles)
    global allowed
    allowed=np.ones(G.n,dtype=bool)
    for j in range(3):
        for B in G.maps[j]:
            u=B.tocsr()[:G.shape[1]].copy();u.eliminate_zeros()
            allowed[np.unique(u.indices)]=False
    C=symmetric(move).tocsr()
    assert C.shape[0]==G.n
    report('SPACE',n=G.n,blocked=int(sum(~allowed)),memory=memory())
    views=list(frames(D,grid,plan,base,repairs,steps,times,angles,coord))
    prior=list(frames(A,grid,plan,base,repairs,steps,times,angles,ca))
    assert [i for i,F,Z in views]==times==[i for i,F,Z in prior]
    table=solve(V,G,views,prior,C,goal,n)
    path=Path("joint-caps.npz")
    np.savez(path,y=table,times=times,angular=120,knots=move["knots"])
    report("HASH",sha=hashlib.sha256(path.read_bytes()).hexdigest(),
           digest=hashlib.sha256(table.astype('<f8').tobytes()).hexdigest(),seconds=time.monotonic()-start)
    del views,prior,G,V,A,D
    for az,n in [(960,8),(1200,10)]:
        D=Domain(setup,setup.sites,az,n)
        V=basis(D,move,False)
        coord,V.mult=fresh(D,grid,base,angles)
        views=list(frames(D,grid,plan,base,repairs,steps,times,angles,coord))
        initial=checks(V,views,np.zeros_like(table))
        final=checks(V,views,table)
        report("AUDIT",az=az,n=n,initial=initial,final=final,memory=memory(),elapsed=time.monotonic()-start)
        del views,D,V
if __name__=="__main__":walk()