"""Recover all three components of the strain relative to one sampled
comparison. Extend quadratic position jets through both collars and
accept only an interval-certified physical update.
"""
import r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds as d
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 m,s,g,c,q,sys,Path,A,one,zero,panel,curves,Counter,report,json,hashlib,np,mp,time,start)
Poly=m.Poly
newcode=r"""
  bool refresh(const std::vector<Sym>& h){
    for(double s:{.003,.0005,.0001,.00001,.000001})if(at_cost(h,s))return true;
    return false;
  }
  bool at_cost(const std::vector<Sym>& h,double e){
    // A two dimensional search proposes the comparison tensor.
    // Only the independent interval tests inside verify can accept it.
    struct P { double x,y; };
    P p[132]={{-.0005,-.0005},{.0005,-.0005},{.0005,.0005},{-.0005,.0005}},r[132];
    int n=4;
    const double cost=eps.l*(1.-e);
    for(int pass=0;pass<95;pass++){
      const P v=p[0];double area=0,cx=0,cy=0;
      for(int j=2;j<n;j++){
        double a=p[j-1].x-v.x,b=p[j-1].y-v.y,c=p[j].x-v.x,d=p[j].y-v.y;
        double w=a*d-b*c;area+=w;cx+=w*(a+c);cy+=w*(b+d);
      }
      if(!(area>1.e-46))return false;
      cx=cx/(3.*area)+v.x;cy=cy/(3.*area)+v.y;
      double lo=-1.,hi=-1.,ax=0.,ay=0.,bx=0.,by=0.;
      for(auto t:h){
        double a=cx-t.b/(1.+cost),b=cy-t.c/(1.+cost),f=std::sqrt(a*a+b*b);
        double u=(t.a-cost)/(1.+cost)+f;
        if(u>lo){lo=u;ax=f>0?a/f:0.;ay=f>0?b/f:0.;}
        a=cx-t.b/(1.-cost);b=cy-t.c/(1.-cost);f=std::sqrt(a*a+b*b);
        u=(-t.a-cost)/(1.-cost)+f;
        if(u>hi){hi=u;bx=f>0?a/f:0.;by=f>0?b/f:0.;}
      }
      if(lo+hi<=0.){Y={(lo-hi)*.5,cx,cy};return true;}
      int l=0;
      auto dot=[&](P w){return lo+hi+(ax+bx)*(w.x-cx)+(ay+by)*(w.y-cy);};
      for(int j=0;j<n;j++){
        auto a=p[j],b=p[(j+1)%n];
        double f=dot(a),g=dot(b);
        if(f<=0.)r[l++]=a;
        if((f<=0.)!=(g<=0.)){
          double s=f/(f-g);
          r[l++]={a.x+s*(b.x-a.x),a.y+s*(b.y-a.y)};
        }
      }
      if(l<3)return false;
      assert(l<120);n=l;
      for(int j=0;j<n;j++)p[j]=r[j];
    }
    return false;
  }
  std::vector<Sym> table;
"""
def sharpen():
 original=c.prepare
 def insert():
  a=c.csrc
  a=a.replace('  void move(Sym',newcode+'  void move(Sym')
  a=a.replace('auto x=local(v);','auto x=local(v);table.push_back(x);')
  a=a.replace('for(int trial=0;trial<19;trial++){','table.clear();for(int trial=0;trial<60;trial++){')
  a=a.replace('if(!ok&&who>=0)move(target,', 'if(trial>=5){if(!refresh(table))break;continue;}\n       if(!ok&&who>=0)move(target,')
  a=a.replace('level>=9','level>=12').replace('eps,I(0.),0,8,ct','eps,I(0.),0,11,ct')
  for z in ['table.push_back(x);','table.clear();','if(!refresh(table))','eps,I(0.),0,11,ct']:assert z in a
  c.csrc=a
  original()
 c.prepare=insert
 m.cpp+=g.cpp
 m.prepare()
 g.certify=m.ctypes.CDLL('./guard.so').certify
 g.certify.argtypes=[m.ctypes.c_void_p,m.ctypes.c_int,m.ctypes.c_void_p,m.ctypes.c_void_p]
 g.g0=A('.298749')
 g.radius=c.native_data([g.g0])


def prepare_base(a,b,j,k):
    # Store the full sampled time history of physical differentiations in the
    # exact coordinates used by the certified full-tensor verifier.
    coefficients=m.raw(a,b,j,k)
    z=np.zeros((len(coefficients),22),dtype=np.float64)
    for i,p in enumerate(coefficients):
        for n in range(min(22,len(p))):
            z[i,n]=float(p[n].mid())
    return z.reshape(313,2,3,6,22)

def bernweights(n,t):
    return np.array([c.comb(n,i)*t**i*(1.-t)**(n-i) for i in range(n+1)]).T

def sample_rows(Z,u,v,steps):
    # Z shape (time controls, two columns, Cartesian rows, radial controls, powers)
    basis=(bernweights(5,v)[:,:,None]*(u[:,None,None]**np.arange(22)[None,None,:])).reshape(len(u),-1)
    W=(basis@Z.reshape(-1,132).T).reshape(len(u),313,2,3)
    affine=W[:,1:89].reshape(len(u),2,44,2,3)
    cubic=W[:,89:].reshape(len(u),2,28,4,2,3)
    t=np.arange(steps)/steps
    A=affine[:,:,:-1,None,:,:]*(1.-t[None,None,None,:,None,None])+affine[:,:,1:,None,:,:]*t[None,None,None,:,None,None]
    B=np.einsum('qj,mhrjvc->mhrqvc',bernweights(3,t),cubic)
    return np.concatenate([A.reshape(len(u),2,-1,2,3),B.reshape(len(u),2,-1,2,3),
                           cubic[:,:,-1:,-1]],axis=2),W[:,0]


def angular(j,r):
    h=Poly([A(2*j+1)/2,one/2])
    def spline(x):
        if x[0]<0:x=-x
        if x[0]<1:return Poly([A(2)/3])-x*x+(x**3)*(one/2)
        if x[0]<2:return (Poly([A(2)])-x)**3*(one/6)
        return Poly([zero])
    return sum((spline(h-Poly([A(i)]))*(one if r==0 else A(i-ctr)/150)
                for i in range(ctr-width,ctr+width+1)),Poly([zero]))

def radial(k,r):
    p=Poly([mesh[k],mesh[k+1]-mesh[k]])
    p=profile(k,r,p)
    return [sum((p[l] if l<len(p) else zero)*A(c.comb(i,l))/c.comb(5,l)
                for l in range(i+1)) for i in range(6)]

def profile(k,r,p):
    if ka<=k<kb:return (p-Poly([center]))*A('2.25') if r==0 else Poly([one])
    if k<ka:
        d=mesh[kl]-mesh[ka]
        y=(p-Poly([mesh[ka]]))*(one/d);v=mesh[ka]-center
    else:
        d=mesh[kr]-mesh[kb]
        y=(p-Poly([mesh[kb]]))*(one/d);v=mesh[kb]-center
    h=Poly([one])-10*y**3+15*y**4-6*y**5
    return (h*v+(y-6*y**3+8*y**4-3*y**5)*d)*A('2.25') if r==0 else h

def field(j,k,side):
    hs=[]
    for r in range(2):
        h=angular(j,r)
        if side:h=Poly([h[n]*(-1)**n for n in range(len(h))])
        hs.append([h*p for p in radial(k,r)])
    return hs

def modified(raw,k,j):
    T,aff,cub,B=curves(raw,k,j)
    if not kl<=k<kr:return T,aff,cub,B
    side=int(j>=120)
    i=239-j if side else j
    if not left<=i<right:return T,aff,cub,B
    h=field(i,k,side)
    for (sgn,t),x in zip(knots,X):
        if sgn!=side:continue
        assert 1<=t<=70
        for axis in range(3):
            a,b=[A(int(p))/10000000000 for p in x[:,axis]]
            if a==0 and b==0:continue
            Y=[v*a+w*b for v,w in zip(*h)]
            B[t][axis]=c.zipadd(B[t][axis],Y)
            if t<=43:aff[t][axis]=c.zipadd(aff[t][axis],Y)
            for link in (t-1,t):
                if link<43:continue
                for v in range(4):
                    z=A(v if link==t-1 else 3-v)/3
                    E=cub[link-43][v]
                    E[axis]=c.zipadd(E[axis],[f*z for f in Y])
    return T,aff,cub,B


def install():
    global activate,witness
    import subprocess,ctypes,scipy.sparse as sp
    from itertools import combinations
    from scipy.optimize import linprog
    src=Path("witnesses/topics/visible-flex-new-mechanism/scripts")
    a=(src/"r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors.py").read_text()
    b=(src/"r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link.py").read_text()
    ns=dict(np=np,ctypes=ctypes,subprocess=subprocess,combinations=combinations,Path=Path)
    exec(a[a.index("code=r"):a.index("def kernel()")]+b[b.index("def kernel()"):b.index("def rows(")],ns)
    activate=ns["kernel"]()

    witness=ns['witness']



powers=[(1,0),(0,1),(2,0),(1,1),(0,2)]
region=int(sys.argv[5])
assert region in (51,96)
if region==51:
    first,last=46,55
    rin,rout=72,78
    lo,hi=74,76
    focus=[(52,74),(50,75)]
    goal=75.97
else:
    first,last=92,101
    rin,rout=73,79
    lo,hi=76,77
    focus=[(95,76),(96,76),(97,76)]
    goal=75.94
steps=20
units=10**12
def motion_basis(j,k):
    x=Poly([A(2*j+1)/2,one/2])
    v=Poly([mesh[k],mesh[k+1]-mesh[k]])
    L=c.cfg['L']
    H=2*c.cfg['h']*c.cfg['C']
    x0=A('96.5' if region==96 else '51.5')
    v0=mesh[76]+A('.63')*(mesh[77]-mesh[76]) if region==96 else mesh[75]
    def spline(y):
        if y[0]<0:y=-y
        if y[0]<1:return Poly([A(2)/3])-y*y+(y**3)*(one/2)
        if y[0]<2:return (Poly([A(2)])-y)**3*(one/6)
        return Poly([zero])
    def angular(n):
        y=Poly([zero])
        for i in range(first+2,last-1):
            e=A(i)-x0
            a=one if n==0 else H*e if n==1 else H**2*(e**2-one/3)
            y+=spline(x-Poly([A(i)]))*a
        return y
    def meridian(n):
        if lo<=k<hi:return ((v-Poly([v0]))*L)**n if n else Poly([one])
        a=mesh[lo if k<lo else hi]
        delta=mesh[rin if k<lo else rout]-a
        y=(v-Poly([a]))*(one/delta)
        d=(a-v0)*L
        e=delta*L
        z=Poly([one])-10*y**3+15*y**4-6*y**5
        if not n:return z
        f=y-6*y**3+8*y**4-3*y**5
        if n==1:return z*d+f*e
        return z*d**2+f*(2*d*e)+(y**2-3*y**3+3*y**4-y**5)*e**2
    out=[]
    for n,h in powers:
        p=meridian(n);q=angular(h)*A(100**(n+h-1))
        out.append([q*sum((p[l] if l<len(p) else zero)*A(c.comb(i,l))/c.comb(5,l)
                        for l in range(i+1)) for i in range(6)])
    return out


def changed(raw,k,j):
    T,aff,cub,B=modified(raw,k,j)
    side=int(j>=120)
    i=239-j if side else j
    if not (rin<=k<rout and first<=i<last):return T,aff,cub,B
    h=motion_basis(i,k)
    if side:h=[[Poly([p[n]*(-1)**n for n in range(len(p))]) for p in row] for row in h]
    for t in range(1,71):
        x=plan[side,t]
        if not x.any():continue
        for axis in range(3):
            y=[Poly([zero]) for _ in range(6)]
            for p,r in zip(h,x[:,axis]):
                if r:y=c.zipadd(y,[f*(A(int(r))/units) for f in p])
            B[t][axis]=c.zipadd(B[t][axis],y)
            if t<=43:aff[t][axis]=c.zipadd(aff[t][axis],y)
            for link in (t-1,t):
                if link<43:continue
                for v in range(4):
                    z=A(v if link==t-1 else 3-v)/3
                    E=cub[link-43][v]
                    E[axis]=c.zipadd(E[axis],[f*z for f in y])
    return T,aff,cub,B
def grid(j,k,u,v):
    a,b=panel(j),panel(239-j)
    z=prepare_base(a,b,j,k)
    h=motion_basis(j,k)
    U=np.empty((len(u),2,len(h)))
    for idx,f in enumerate(h):
        f1=c.grad(f,(mesh[k+1]-mesh[k])*c.cfg['L'])
        f2=[p.derivative()*(one/(c.cfg['h']*c.cfg['C'])) for p in f]
        for i,w in enumerate([f1,f2]):
            g=bernweights(len(w)-1,v)
            for row,p in enumerate(u):
                U[row,i,idx]=sum(float(r(A(str(p))).mid())*n for r,n in zip(w,g[row]))
    Y,B=sample_rows(z,u,v,steps)
    R=np.linalg.inv(np.linalg.cholesky(B@B.transpose(0,2,1)))
    return (R[:,None,None]@Y,R@U)

def entries(G):
    r=G[...,0,0]-1.;s=G[...,1,1]-1.
    return np.ascontiguousarray(np.stack([.5*(r+s),.5*(r-s),G[...,0,1]],axis=-1).reshape(len(G),-1,3)*1.e6)

def targets(F):
    D=entries(F@F.swapaxes(-1,-2))
    out=np.zeros((len(F),5))
    for i in range(len(F)):
        activate(D[i].ctypes.data,1,D.shape[1],goal-.22,out[i].ctypes.data)
    err=out[:,2]
    z=out[:,3:5]
    ap=1.+1.e-6*err[:,None]
    am=1.-1.e-6*err[:,None]
    lo=np.max((D[...,0]-err[:,None])/ap+np.linalg.norm(D[...,1:]/ap[...,None]-z[:,None],axis=-1),axis=1)
    hi=np.min((D[...,0]+err[:,None])/am-np.linalg.norm(D[...,1:]/am[...,None]-z[:,None],axis=-1),axis=1)
    val=.5*(lo+hi)
    M=np.zeros((len(F),2,2))
    M[:,0,0]=val+z[:,0];M[:,0,1]=M[:,1,0]=z[:,1];M[:,1,1]=val-z[:,0]
    return err,M


def samples(j,k):
    u,v=np.meshgrid(np.linspace(-1.,1.,12),np.linspace(0.,1.,43))
    F,U=grid(j,k,u.ravel(),v.ravel())
    return F,U

def evaluate(Y,U,X):
    V=X[:,1:]-X[:,:-1]
    D=X[:,:-1,None]+V[:,:,None]*np.arange(steps)[None,None,:,None,None]/steps
    D=D.reshape(2,71*steps,len(powers),3)
    D=np.concatenate((D,X[:,-1:]),axis=1)
    return Y+np.einsum('mib,stba->mstia',U,D)*(1./units)
def score(F):
    top=0.
    for i in range(0,len(F),80):
        f=F[i:i+80]
        D=entries(f@f.swapaxes(-1,-2))
        out=np.zeros((len(f),5))
        activate(D.ctypes.data,len(f),D.shape[1],goal-.22,out.ctypes.data)
        top=max(top,float(out[:,2].max()))
    return top

def fit(F,U,iteration):
    # Recompute both sides and the single pointwise comparison after every step.
    C=np.concatenate([np.column_stack((p,M.reshape(len(p),4))) for p,M in
        [targets(F[i:i+64]) for i in range(0,len(F),64)]])
    price=C[:,0]
    keep=np.where(price>max(goal-.18,price.max()-.45))[0]
    assert len(keep)>0
    H=C[keep,1:].reshape(len(keep),2,2)
    X=np.zeros((2,72,len(powers),3))
    for side in (0,1):
        f=F[keep,side]
        G=(f@f.swapaxes(-1,-2)-np.eye(2))*1.e6-H[:,None]
        r=.5*(G[...,0,0]+G[...,1,1])
        a=.5*(G[...,0,0]-G[...,1,1])
        local=abs(r)+np.hypot(a,G[...,0,1])
        ii,tick=np.where(local>price[keep,None]-.16)
        take=(tick>0)&(tick<71*steps)
        ii,tick=ii[take],tick[take]
        if not len(ii):continue
        clocks=sorted(set(t for v in tick for t in (int(v//steps),int(v//steps)+1)
                  if 0<t<71 and abs(v-t*steps)<steps))
        W=np.maximum(0.,1.-np.abs(np.asarray(clocks)[None,:]-tick[:,None]/steps))
        Y=f[ii,tick]
        A=U[keep[ii]]
        M=-G[ii,tick]
        fac=np.sqrt(np.clip((price[keep[ii]]-goal+.2)/.4,.04,1.))
        fac/=np.sqrt(np.bincount(ii)[ii])
        R=np.einsum('mib,mja->mijba',A,Y)
        R+=R.swapaxes(1,2).copy()
        R=R.reshape(len(ii),4,-1)
        # Assemble by occupied time vertices without a dense sample x clock matrix.
        m=R.shape[-1];n=len(clocks)*m
        K=np.zeros((n,n));b=np.zeros(n)
        for k in range(len(clocks)):
            z=np.nonzero(W[:,k])[0]
            D=(R[z]*(fac[z]*W[z,k])[:,None,None]).reshape(-1,m)
            V=(M[z]*fac[z,None,None]).reshape(-1)
            I=slice(m*k,m*(k+1))
            K[I,I]=D.T@D;b[I]=D.T@V
            if k+1<len(clocks):
                J=slice(m*(k+1),m*(k+2))
                N=(R[z]*(fac[z]*W[z,k+1])[:,None,None]).reshape(-1,m)
                K[I,J]=D.T@N;K[J,I]=K[I,J].T
        x=np.linalg.solve(K+.00010*len(keep)*np.eye(n),b)
        X[side,clocks]=x.reshape(len(clocks),len(powers),3)
        report('FIT',it=iteration,side=side,price=float(price.max()),labels=len(keep),rows=len(ii),
               clocks=clocks,norm=float(np.linalg.norm(x)),elapsed=time.monotonic()-start)
    return X

def recover():
    Y,U=[np.concatenate(items) for items in zip(*(samples(j,k) for j,k in focus))]
    X=np.zeros((2,72,len(powers),3),dtype='int64')
    top=score(Y)
    for it in range(6):
        if top<goal-.024:break
        S=fit(evaluate(Y,U,X),U,it)
        best=top;out=None
        for step in (.004,.0025,.006,.0015,.0008,.008,.0004):
            A=X+np.rint(S*(step*units*1.e-6)).astype('int64')
            cost=score(evaluate(Y,U,A))
            report('PROBE',it=it,step=step,price=cost,elapsed=time.monotonic()-start)
            if cost<best:best=cost;out=A
            if cost<goal-.024:break
        if out is None:break
        X=out;top=best
        report('SELECT',it=it,price=top,elapsed=time.monotonic()-start)
    return X

def work(j):
    a=panel(j);b=panel(239-j)
    out=[]
    for k in range(rin,rout):
        raw=m.raw(a,b,j,k)
        for level in [75.75,75.95,76.,76.1,76.2,76.3,76.4]:
            ok,stats=m.verify(raw,level)
            if ok:break
        z=Counter();bad=[]
        move=max(d.geometry(changed(a,k,j),k,z,bad),d.geometry(changed(b,k,239-j),k,z,bad))
        report("CELL",j=j,k=k,level=level,ok=ok,tube=z,amplitude=move,issues=len(bad),elapsed=time.monotonic()-start)
        out.append((j,k,level if ok else 1000.,stats,z,move,bad))
    return out

def main():
    global mesh,knots,X,left,right,ctr,width,kl,ka,kb,kr,center,plan
    install()
    d.initialize(sys.argv[4]);sharpen()
    mesh=c.cfg['mesh']
    if region==96:
        ctr,width,kl,ka,kb,kr=97,3,74,76,78,80
        center=A('.28435')
    else:
        ctr,width,kl,ka,kb,kr=55,4,73,76,77,79
        center=A('.275425')
    left,right=ctr-width-2,ctr+width+2
    knots,X=zip(*json.loads(Path('chosen-%d.json'%ctr).read_text()))
    X=np.asarray(X,dtype='int64')
    assert len(X)==len(set(tuple(u) for u in knots)) and X.shape[1:]==(2,3)
    m.curves=modified
    plan=recover()
    assert not np.any(plan[:,[0,71]])
    records=[(s,t,x.tolist()) for s,group in enumerate(plan) for t,x in enumerate(group) if x.any()]
    raw=json.dumps(records,separators=(',',':')).encode()
    Path('strain-vertices-%d.json'%region).write_bytes(raw)
    m.curves=changed
    out=[]
    with mp.get_context('fork').Pool(4) as pool:
        for part in pool.imap_unordered(work,range(first,last)):out.extend(part)
    assert sorted(r[:2] for r in out)==[(j,k) for j in range(first,last) for k in range(rin,rout)]
    data=json.dumps(sorted(out),sort_keys=True).encode()
    Path('strain-support-%d.json'%region).write_bytes(data)
    missed=[r[:3] for r in out if r[2]>76. or r[-1]]
    report('DONE',region=region,vertices=len(records),missed=missed,amplitude=max(x[5] for x in out),
           leaves=sum(r[4]['leaves'] for r in out),boxes=sum(r[3]['boxes'] for r in out),
           vertex=hashlib.sha256(raw).hexdigest(),sha256=hashlib.sha256(data).hexdigest(),
           elapsed=time.monotonic()-start)
if __name__=='__main__':main()