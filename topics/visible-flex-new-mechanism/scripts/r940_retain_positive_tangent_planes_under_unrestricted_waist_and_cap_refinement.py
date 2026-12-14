"""Keep the seventh metric frozen and reopen the outer pose waist jets.
Reuse active normal pressures while refining the principal errors."""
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
   if C is not None:y-=C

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
           dual=mass,lam@f,w,max(r[n:],default=0.),mass*lam
       m[n:]=np.minimum(m[n:],0.);m[:n]=np.minimum(m[:n],top)
       y+=1.57*(m-r)
   step=np.zeros_like(x0);step[used]=x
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
        index=physical.distinct(vals,cut,max(1,n//2),3800)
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
    cost=E+.026*max(0.,cov-.9991)+2.*max(0.,shift-.0008)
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
    R=H+.000004*G.reg+sp.eye(G.n)*1.e-6+.02*sum(A.T@A for A in G.maps[0])
    rows=[];guards=[];x=np.zeros(G.n);y=x.copy()
    loads=[];walls=[]
    initial=best=assess(V,F,F,Z,k)
    for phase in range(32):
        if best[0]<goal*1.e6:break
        if phase>0 and phase%5==0:y=x.copy()
        origin=y
        P=V.apply(y);Y=F+P
        cut=max(goal-.5e-6,(best[1]-max(3.,.17*best[1]))*1.e-6)
        states=extremes(V,F,Y)
        for d,B in metric_cuts(V,states,max(2,n//2),cut):
            loads.append(np.zeros_like(d))
            rows.append((d-goal-B@y,B))
        peak=max(np.max(u[0]) for u in states)
        assert peak<.025
        del states
        L=focal_cone(V,F,Y)
        item=contact_focal(V,F,L,n,750)
        if item:
            d,B=item
            walls.append(np.zeros_like(d))
            guards.append((.016*(d-B@y),.016*B))
        del L
        for d,B in limits(V,Z[0]+P[0],Y[0],n,k,[0.]*5):
            walls.append(np.zeros_like(d))
            guards.append((4.*(d-B@y),4.*B))
        del Y,P
        if not rows:break
        mu=max(.0016,.023*.77**phase)
        mass=min(.058,.01*1.35**phase)
        weights=np.concatenate(loads+walls)
        y,excess,m,b,used,dual=propose(R,rows,guards,weights,mu,origin,130,mass)
        # The separating point may be much worse than the accepted position.
        # Bound its full differential before any use in the curvature oracle.
        z=V.apply(y-x);a,b=whiten(z,V.mult)
        secant=float(np.max(dot(a,a)+dot(b,b)))**.5
        del z,a,b
        assert np.isfinite(secant)
        scale=min(1.,.001/max(1.e-12,secant))
        y=x+scale*(y-x)
        press=dual[-1]*scale
        assert len(press)==len(weights)
        def reduce(active,stress,target):
            assert len(stress)==sum(len(d) for d,_ in active)
            if len(stress)<target:
                return active,np.split(stress,np.cumsum([len(d) for d,_ in active])[:-1]) if active else []
            if not len(stress):return [],[]
            f=np.concatenate([d for d,_ in active]);B=sp.vstack([B for _,B in active],format='csr')
            s=f+np.maximum(B@x,B@y)
            order=np.argpartition(s+4.*np.minimum(stress,5.e-6),-target)[-target:]
            order.sort()
            return [(f[order],B[order])],[stress[order]]
        rows,loads=reduce(rows,press[:m],104000)
        guards,walls=reduce(guards,press[m:],10000)
        x,best,alpha=blend(V,F,Z,k,x,y,best)
        report('ITER',clock=k,phase=phase,rows=m,secant=secant,scale=scale,guards=b,used=used,alpha=alpha,
               trial=1.e6*(goal+excess),best=best,memory=memory(),seconds=time.monotonic()-start)
    if False and rows:
        mass,cost,w,slack,_=dual
        t=float(np.sqrt(max(0.,x@(R@x))))
        z=factor(R)(w)
        q=float(np.sqrt(max(0.,w@z)))
        gapnorm=float(np.linalg.norm(R@z-w)/max(np.linalg.norm(w),1.e-22))
        report('TEST',clock=k,weight=mass,intercept=1.e6*(cost+goal),
               price=1.e6*(cost+goal-t*q),amount=t,slope=q,solve_residual=gapnorm,
               worst_guard=1.e6*max((np.max(d+B@x) for d,B in guards),default=0.))
    report("POSITION",clock=k,source=initial,saved=best,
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


saved_grid,parents=loadfield("fixed-seed.npz")
joint_grid,delta=loadfield("joint-caps.npz")
fixed_grid,changes=loadfield("six-locked.npz")
fine_grid,fine=loadfield("dense-locked.npz")
assert hashlib.sha256(fine.astype("<f8").tobytes()).hexdigest()=="cf971027807b80e8a63d7ee1e847bf64a559b3e18e20c852a935c09217b3217b"
assert fixed_grid==joint_grid and changes.shape==(6,36343)
assert hashlib.sha256(changes.astype('<f8').tobytes()).hexdigest()=='bc86653deab997371fb964732c142178ce33122f57e0714c737c347d63782f48'
assert joint_grid==saved_grid and parents.shape==(6,36343)
assert delta.shape==(7,36343)
assert hashlib.sha256(delta.astype('<f8').tobytes()).hexdigest()=='9cacde20704050af847f6e90645f915dc656fb296ded10c3454888fe18ce1c2e'

def fresh(D,grid,base,angles):
    V=basis(D,grid,False)
    y=V.X+V.apply(base[-1])
    coord=Map(D,y)
    p=coord.changes(y,angles[-1])
    w=basis(D,joint_grid,False).apply(delta[-1])
    assert np.max(abs(w[:3,:,0,:]))<1.e-12
    return coord,physical.create(None,coord.update(y,p,.14)+w)

def poses(D,grid,plan,base,repairs,steps,times,angles,coord,B):
    W=basis(D,saved_grid,False)

    for i,F,Z in addsteps(D,grid,plan,base,repairs,[],steps,times):
        Y=coord.update(F,coord.changes(F,angles[i]),.14)
        r=[0,116,140,156,220,228].index(i)
        P=W.apply(parents[r]+delta[r]+changes[r])+B.apply(fine[r])
        assert np.max(abs(P[:3,:,0,:]))<1.e-12
        yield i,Y+P,Z+P+(Y-F)

def check(setup,grid,plan,base,repairs,steps,times,angles,move,table,az,n):
    D=Domain(setup,setup.sites,az,n)
    V=basis(D,move,False)
    coord,V.mult=fresh(D,grid,base,angles)
    for r,(i,F,Z) in enumerate(poses(D,grid,plan,base,repairs,steps,times,angles,coord,V)):
        P=V.apply(table[r])
        changes=np.max(abs(P[:3,:,0,:]))

        old=assess(V,F,F,Z,i)
        new=assess(V,F,F+P,Z+P,i)
        strain=normop(err(*whiten(F+P,V.mult)))
        v,u=np.unravel_index(np.argmax(strain),strain.shape)
        peak=[D.N.v[v],D.N.phi[u]]
        where=[float(1.e6*strain[D.N.v<a].max()) for a in [.002,.005,.01,.02,.05,.10,.20]]
        report('PLACE',clock=i,place=peak,inner=where)
        waist=np.max(normop(err(*whiten(F+P,V.mult)))[0])
        report("AUDIT",clock=i,az=az,n=n,old=old,new=new,waist=1.e6*float(waist),
               movement=float(changes),seconds=time.monotonic()-start,memory=memory())
    assert r==len(times)-1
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
    times=[0,140]
    extra=[]
    for j,(a,b) in enumerate(zip(setup.sites,setup.sites[1:])):
        if 74<=j<=78:extra.extend([a+.25*(b-a),a+.5*(b-a),a+.75*(b-a)])
        elif j in range(59,84):extra.append(.5*(a+b))
    move=dict(angular=240,knots=sorted(list(setup.sites)+extra))
    D=Domain(setup,setup.sites,az,n)
    V=basis(D,move,False)
    coord,V.mult=fresh(D,grid,base,angles)
    A=Domain(setup,setup.sites,480,2)
    G=basis(A,move,True)
    ca,_=fresh(A,grid,base,angles)
    global allowed
    allowed=np.ones(G.n,dtype=bool)
    for j in range(3):
        for B in G.maps[j]:
            u=B.tocsr()[:G.shape[1]].copy();u.eliminate_zeros()
            allowed[np.unique(u.indices)]=False
    report('SPACE',n=G.n,reopened=int(sum(~allowed)),memory=memory())
    allowed[:]=True
    assert move==fine_grid
    stream=poses(D,grid,plan,base,repairs,steps,times,angles,coord,V)
    prior=poses(A,grid,plan,base,repairs,steps,times,angles,ca,G)
    table=np.zeros((len(times),G.n))
    for r,((i,F,Z),(k,U,_)) in enumerate(zip(stream,prior)):
        assert i==k==times[r]
        table[r],state=solve_one(i,F,Z,U,V,G,None,goal,n)
        assert not np.any(table[r,~allowed])

    path=Path("waist-fixed-cap-updates.npz")
    np.savez(path,y=table,times=times,angular=240,knots=move["knots"])
    report("HASH",sha=hashlib.sha256(path.read_bytes()).hexdigest(),
           digest=hashlib.sha256(table.astype('<f8').tobytes()).hexdigest(),seconds=time.monotonic()-start)
    del F,U,Z,stream,prior,coord,ca,D,A,V,G
    check(setup,grid,plan,base,repairs,steps,times,angles,move,table,1440,11)
    check(setup,grid,plan,base,repairs,steps,times,angles,move,table,1680,10)

if __name__=="__main__":walk()