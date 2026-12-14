"""Refine physical controls using the adaptive maximizers of the full
degree-eight spectral cost, with the same comparison and real clock
range. Numerical time separation, no directed arithmetic. The curvature
tests use explicit clocks only.
"""
import r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion as physical
from r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion import (
  np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,memory,
  normop,err,whiten,basis,symmetric,pack,actual,whole,restore,
  dot,cross,contact,focal,limits,factor)
from r940_minimize_the_true_spectral_peak_of_a_constant_convex_combination_of_quarter_time_metrics import weighted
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

def assess(V,F,Z,k):
    E=normop(err(*whiten(F,V.mult)))
    y=E.max()
    radius=gap=0.
    if k==0:
        radius=float(np.sqrt(dot(F[0],F[0])).max())
        gap=float(F[0,0,0,0]-F[0,1,0,-1])
    shift=float(np.sqrt(dot(Z[0],Z[0])).max())
    fc=float(V.N.residual(V.X,F,False,False,True)['focus'][0])
    cost=y+.030*max(0.,fc-.9991)+2.*max(0.,shift-.0008)
    if k==0:cost+=3.*max(0.,radius-1.49325,.89638-gap)
    idx=np.unravel_index(E.argmax(),E.shape)
    return (cost*1.e6,float(y*1.e6),fc,shift,radius,gap,float(V.N.v[idx[0]]),float(V.N.phi[idx[1]]))

def read(path,digest):
    raw=Path(path).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==digest
    v=np.zeros(285,dtype=np.int64)
    for i,w in json.loads(raw).items():v[int(i)]=int(w)
    assert v.min()>=0 and v.sum()==10**10
    return v*1.e-10


uncut=physical.corrected

def addsteps(D,grid,plan,base,repairs,parent,steps,times):
    V=basis(D,parent[0],False)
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
        P=V.apply((1.-t)*parent[1][k]+t*parent[1][k+1]+blend(k+t-43.)@parent[2])
        yield k*steps+int(round(t*steps)),F+P,Z+P


def blend(t):
    # Five coefficients of an extra piecewise linear displacement over
    # a complete link. Fade the two endpoint values into adjacent links.
    c=np.zeros(5)
    if t<0:c[0]=max(0.,1.+t)
    elif t>1:c[-1]=max(0.,2.-t)
    else:
        k=min(int(4*t),3)
        a=4.*t-k
        c[k]=1.-a;c[k+1]=a
    return c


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
extern "C" void separate(const J *spatial,const J *extra,const double *coeff,
                        int np,double tol,double *out){
 const double a[5]={1.,4.,6.,4.,1.};
 const double b[9]={1.,8.,28.,56.,70.,56.,28.,8.,1.};
 #pragma omp parallel for num_threads(4)
 for(int p=0;p<np;p++){
   for(int l=0;l<4;l++){
     J x[5];
     for(int i=0;i<5;i++) for(int j=0;j<6;j++){
       double y=spatial[5*p].d[j];
       for(int k=1;k<5;k++)y+=coeff[l*25+5*i+k]*(spatial[5*p+k].d[j]-spatial[5*p].d[j]);
       x[i].d[j]=y+.25*((4-i)*extra[5*p+l].d[j]+i*extra[5*p+l+1].d[j]);
     }
     S grams[9]={};
     for(int i=0;i<5;i++) for(int j=0;j<5;j++){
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
     double *d=out+5*(4*p+l);
     d[0]=best.val;d[1]=best.t;d[2]=best.s.a;d[3]=best.s.b;d[4]=best.s.c;
   }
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
coeff=np.ascontiguousarray(np.stack([collocation@basis4((nodes+l)*.25)@collocation for l in range(4)]))
assert np.max(abs(coeff.sum(axis=2)-1.))<1.e-12

def packed(V,raw):
    peaks=np.stack([np.concatenate(whiten(F,V.mult)).reshape(6,-1).T for F in raw],axis=1)
    return np.ascontiguousarray(peaks)

def continuous(V,L,x,tol=5.e-11):
    # The only approximations in this time separation are floating
    # arithmetic and the stated subinterval tolerance in strain.
    L,prior=L
    extra=prior+packed(V,[V.apply(u) for u in x])
    assert L.shape==extra.shape and L.shape[1:]==(5,6)
    result=np.empty((L.shape[0],4,5))
    separate(L.ctypes.data,extra.ctypes.data,coeff.ctypes.data,len(L),tol,result.ctypes.data)
    return result,extra

def chainrows(V,L,x,extra,contact,l,cut,limit):
    L=L[0]
    top=contact[:,l,0]
    active=np.flatnonzero(top>cut)
    if not len(active):return
    if len(active)>limit:active=active[np.argsort(-top[active])[:limit]]
    i,j=np.unravel_index(active,V.shape)
    val,t,a,b,c=contact[active,l].T
    sign=np.where(a+c>=0.,1.,-1.)
    theta=.5*np.arctan2(2.*b,a-c)+np.where(sign<0.,.5*np.pi,0.)
    u,v=np.cos(theta),np.sin(theta)
    r,s,z=V.mult
    p=r[i,j]*u+s[i,j]*v
    q=z[i,j]*v
    Y=np.einsum('ij,ijk->ik',basis4((t+l)*.25)@collocation,L[active])
    Y+=(1.-t[:,None])*extra[active,l]+t[:,None]*extra[active,l+1]
    tangent=Y[:,:3].T*u+Y[:,3:].T*v
    assert np.max(abs(sign*(dot(tangent,tangent)-1.)-val))<1.e-12
    B=physical.material(V,(i,j),{1:tangent*(2.*sign*p),2:tangent*(2.*sign*q)})
    z=(1.-t)*(B@x[l])+t*(B@x[l+1])
    return val-z,B,t

def blocksolve(R,patches,mu,x0,cap,cycles):
    # Each block uses the row-wise convex mixture weights from the
    # actual maximizing time of that row.
    s=[.035*t for t in R]
    metric=[];limits=[]
    for primary,l,d,B,t in patches:
        t=np.broadcast_to(t,(len(d),))
        rows=[sp.csr_matrix((len(d),x0.shape[1]))]*5
        for j,w in ((l,1.-t),(l+1,t)):
            if w.max()>0.:
                rows[j]=B.multiply(w[:,None]).tocsr()
                s[j]+=B.T@rows[j]
        (metric if primary else limits).append((d,sp.hstack(rows,format='csr')))
    n=sum(len(d) for d,T in metric)
    d=np.concatenate([vec for vec,T in metric+limits])
    B=sp.vstack([T for vec,T in metric+limits],format='csr')
    B.eliminate_zeros();BT=B.T.tocsr()
    x=x0.copy();z=x.copy();u=np.zeros(len(d))
    solve=[factor(a+.98*mu*t) for a,t in zip(s,R)]
    for step in range(cycles):
        u+=.98*(d+B@z.ravel())
        top=threshold(u[:n],cap)
        u[:n]=np.maximum(0.,u[:n]-top)
        u[n:]=np.maximum(0.,u[n:])
        accum=(BT@u).reshape(x.shape)
        for j in range(5):
            q=solve[j](s[j]@x[j]-.98*accum[j])
            z[j]=2.*q-x[j];x[j]=q
    r=d+B@x.ravel()
    return x,1.e6*max(0.,r[:n].max()),1.e6*max(0.,np.max(r[n:],initial=0.)),len(r)

def scoretrial(V,L,images,trial,D):
    z,extra=continuous(V,L,trial)
    ee=z[:,:,0]
    i,l=np.unravel_index(ee.argmax(),ee.shape)
    t=(l+z[i,l,1])*.25
    peak=float(ee[i,l]*1.e6)
    samples=[]
    for r,(k,F,Z) in enumerate(images):
        T=V.apply(D[r]@trial)
        samples.append(assess(V,F+T,Z+T,k))
    values=np.max(samples,axis=0)
    assert peak+1.e-4>=values[1]
    cost=peak+3.e4*max(values[2]-.998,0.)+2.e6*max(values[3]-.0008,0.)
    return (float(cost),peak,float(values[2]),float(values[3]),float(t),float(values[1]))

def iterates(V,G,images,sparse,D,goal,n,cycles,prior):
    R=[]
    base=.0004*G.reg+.16*sum(A.T@A for A in G.maps[0])
    for i,U,Z in sparse:R.append(G.normal(1,U)[0]+base)
    patches=[]
    x=np.zeros((len(R),G.n))
    y=x.copy()
    L=(packed(V,[images[j][1] for j in range(0,len(images),2)])-prior,prior)
    state=scoretrial(V,L,images,x,D)
    report("BEFORE",state=state,memory=memory(),elapsed=time.monotonic()-start)
    for phase in range(12):
        cut=max(goal-.5e-6,(state[1]-max(1.5,.15*state[1]))*1.e-6)
        result,extra=continuous(V,L,y)
        for l in range(4):
            item=chainrows(V,L,y,extra,result,l,cut,2600)
            if item is not None:
                d,B,t=item
                patches.append((True,l,d-goal,B,t))
        del result,extra
        for r,(i,F,Z) in enumerate(images):
            l=min(r//2,3)
            u=D[r]@y;P=V.apply(u)
            X=F+P;Y=Z+P
            hits=[0.,0.,0.,0.,0.]
            for z,B in focal(V,X,V.N.cfg['R'],n,.9950,350,.018,hits):
                patches.append((False,l,z+.018*.0031-B@u,B,D[r,l+1]))
            for z,B in limits(V,Y[0],X[0],n,i,hits):
                patches.append((False,l,4.*(z-B@u),4.*B,D[r,l+1]))
        mu=max(.06,.9*.72**phase)
        cap=min(.12,.007*1.6**phase)
        y,rel,hard,m=blocksolve(R,patches,mu,x,cap,cycles)
        best=state
        alpha=0.
        for a in (1.,.5,.25,.125,.0625,.03125,.015625):
            values=scoretrial(V,L,images,x+a*(y-x),D)
            if values[0]<best[0]:
                best=values;alpha=a
            elif alpha:break
        x+=alpha*(y-x)
        state=best
        report("CUT",phase=phase,state=state,alpha=alpha,affine=goal*1.e6+rel,
               excess=hard,rows=m,sec=time.monotonic()-start,memory=memory())
        if state[0]<goal*1.e6:break
    return x,state

def verify(setup,grid,move,plan,base,repairs,parent,table,w,az,n,steps,first):
    times=list(range((first-1)*steps,(first+2)*steps+1))
    records=np.zeros((len(times),5))
    timecheck=0.
    for l in range(0,102,17):
        D=Domain(setup,setup.sites[l:l+18],az,n)
        V=basis(D,move,False)
        V.mult=weighted(D,grid,plan,base,repairs,w)
        previous=basis(D,parent[0],False)
        prior=packed(V,[previous.apply(v) for v in parent[2]])
        core=[]
        for r,(i,F,Z) in enumerate(addsteps(D,grid,plan,base,repairs,parent,steps,times)):
            if first*steps<=i<=(first+1)*steps and i%(steps//4)==0:core.append(F)
            assert times[r]==i
            before=assess(V,F,Z,i)
            T=V.apply(blend(i/steps-first)@table)
            after=assess(V,F+T,Z+T,i)
            records[r]=np.maximum(records[r],[before[1],after[1],before[2],after[2],after[3]])
        assert r+1==len(times) and len(core)==5
        scan,extra=continuous(V,(packed(V,core)-prior,prior),table)
        timecheck=max(timecheck,1.e6*scan[:,:,0].max())
    active=records[steps:2*steps+1]
    assert timecheck+.0001>=active[:,1].max()
    report("AUDIT",az=az,rad=n,sub=steps,adaptive=timecheck,peak=active.max(axis=0).tolist(),
           at=(first+float(active[:,1].argmax())/steps),
           quarters=active[::steps//4].max(axis=0).tolist(),
           neighbors=records.max(axis=0).tolist(),elapsed=time.monotonic()-start)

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
   
   
    w=read('weights.json','f1140a75d209550c05bf287c22cda1619fa01361575a75015777fb5382c717d4')

    with np.load("preceding.npz",allow_pickle=False) as p:
        parent=(dict(knots=p["knots"].tolist(),angular=int(p["angular"])),p["y"])
        assert int(p["steps"])==1 and parent[1].shape==(72,7222)

    global separate
    separate=compile_kernel()
    with np.load('first-link.npz',allow_pickle=False) as p:
        assert int(p['first'])==43 and p['y'].shape==(5,7222)
        parent=(*parent,p['y'])
    first=43
    move=dict(angular=80,knots=list(setup.sites))
    times=list(range(first*steps,(first+1)*steps+1))
    D=Domain(setup,setup.sites,az,n)
    V=basis(D,move,False)
    V.mult=weighted(D,grid,plan,base,repairs,w)
    A=Domain(setup,setup.sites,160,1)
    G=basis(A,move,True)
    marks=list(range(first*4,(first+1)*4+1))
    images=list(addsteps(D,grid,plan,base,repairs,parent,steps,times))
    sparse=list(addsteps(A,grid,plan,base,repairs,parent,4,marks))
    assert [i for i,F,Z in images]==times and [i for i,U,Z in sparse]==marks
    Dtime=np.array([blend(i/steps-first) for i in times])
    previous=basis(D,parent[0],False)
    prior=packed(V,[previous.apply(v) for v in parent[2]])
    table,state=iterates(V,G,images,sparse,Dtime,goal,n,int(sys.argv[10]),prior)
    path=Path("coupled-link.npz")
    np.savez(path,y=table,first=first,subdivisions=steps,angular=move['angular'],knots=move['knots'])
    report("HASH",sha=hashlib.sha256(path.read_bytes()).hexdigest(),
           digest=hashlib.sha256(table.astype('<f8').tobytes()).hexdigest(),
           shape=list(table.shape),scores=state,seconds=time.monotonic()-start)
    del images,sparse,D,A,V,G,previous,prior
    for a,b,k in [(az,n,steps),(960,8,16),(1200,9,24)]:
        verify(setup,grid,move,plan,base,repairs,parent,table,w,a,b,k,first)

if __name__=="__main__":walk()
