"""Local physical position changes chosen by directional separation on all
sampled link times. The final enclosures check the actual altered positions.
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

def gather(j):
    a=panel(j);b=panel(239-j)
    records=[]
    for k in range(kl,kr):
        Z=prepare_base(a,b,j,k)
        h=field(j,k,False)
        dense=108<=j<=113 and k in (ka,kb-1)
        az=11 if dense else 2
        nx=23 if dense else 2
        u,v=np.meshgrid(np.linspace(-1.,1.,az,endpoint=False),np.linspace(0.,1.,nx,endpoint=False))
        u=u.ravel();v=v.ravel()
        P,H=sample_rows(Z,u,v,steps)
        U=np.empty((len(u),2,2))
        for idx,z in enumerate(h):
            A1=c.grad(z,(mesh[k+1]-mesh[k])*c.cfg['L'])
            A2=[p.derivative()*(one/(c.cfg['h']*c.cfg['C'])) for p in z]
            for i,w in enumerate([A1,A2]):
                g=bernweights(len(w)-1,v)
                for row,p in enumerate(u):
                    U[row,i,idx]=sum(float(r(A(str(p))).mid())*n for r,n in zip(w,g[row]))
        records.append((P,H,U))
    return records

def worker(j):
    a=panel(j);b=panel(239-j)
    rows=[]
    for k in range(kl,kr):
        data=m.raw(a,b,j,k)
        ok=False;level=0
        for price in levels:
            ok,delta=m.verify(data,price)
            if ok:level=price;break
        z=Counter();bad=[]
        move=max(d.geometry(modified(a,k,j),k,z,bad),d.geometry(modified(b,k,239-j),k,z,bad))
        rows.append([j,k,level,delta,z,move,bad])
        report('CELL',j=j,k=k,level=level,metric=delta,tube=z,bad=bad[:4],amplitude=move,elapsed=time.monotonic()-start)
    return rows



def fit(P,H,U,knots,steps,goal,tax=.001):
    import subprocess,ctypes,scipy.sparse as sp
    from itertools import combinations
    from scipy.optimize import linprog
    src=Path("witnesses/topics/visible-flex-new-mechanism/scripts")
    a=(src/"r940_free_common_metric_envelope_over_142_real_links_and_symmetric_mirrors.py").read_text()
    b=(src/"r940_matching_chords_as_coupled_physical_displacement_rows_for_every_real_link.py").read_text()
    ns=dict(np=np,ctypes=ctypes,subprocess=subprocess,combinations=combinations,Path=Path)
    exec(a[a.index("code=r"):a.index("def kernel()")]+b[b.index("def kernel()"):b.index("def rows(")],ns)
    activate=ns["kernel"]()
    n=len(P);nt=P.shape[2]
    W=np.linalg.inv(np.linalg.cholesky(H@H.transpose(0,2,1)))
    V=W[:,None,None]@P
    A=W@U
    J=np.zeros((2,nt,len(knots)))
    for i,(side,t) in enumerate(knots):
        J[side,:,i]=np.maximum(0.,1.-abs(t-np.arange(nt)/steps))
    m=6*len(knots)
    X=np.zeros((len(knots),2,3))
    objective=np.zeros(2*m+1);objective[m:2*m]=tax;objective[-1]=1
    C=sp.vstack([sp.eye(m),-sp.eye(m)],format='csr')
    rows=[sp.hstack([C,-abs(C),sp.csr_matrix((2*m,1))],format='csr')]
    rhs=[np.zeros(2*m)]
    best=1.e6;sol=None
    bounds=[(-6.,6.)]*m+[(0.,6.)]*m+[(goal-1.,200.)]
    lower=goal-1.
    for it in range(21):
        B=(J.reshape(-1,len(knots))@X.reshape(len(knots),6)).reshape(2,nt,2,3)
        F=V+(1.e-6*A[:,None,None])@B
        G=F@F.swapaxes(-1,-2);a=G[...,0,0]-1.;d=G[...,1,1]-1.
        R=np.stack([.5*(a+d),.5*(a-d),G[...,0,1]],axis=-1).reshape(n,-1,3)*1.e6
        R=np.ascontiguousarray(R)
        costs=np.zeros((n,5))
        activate(R.ctypes.data,n,2*nt,goal-1.01,costs.ctypes.data)
        peak=float(costs[:,2].max())
        if peak<best:best=peak;sol=X.copy()
        i=np.argsort(-costs[:,2])[:90]
        i=i[costs[i,2]>max(lower+.0002,goal-.92)]
        if not len(i):break
        score,times,rays,weight=ns['witness'](R[i],costs[i])
        angle=.5*np.arctan2(rays[:,:,1],rays[:,:,0])
        p=np.stack([np.cos(angle),np.sin(angle)],axis=-1)
        s=times//nt;t=times%nt
        aa=np.einsum("ijc,icb->ijb",p,A[i])
        ff=np.einsum("ijc,ijcb->ijb",p,F[i[:,None],s,t])
        M=np.einsum("ij,ijk,ijl,ijm->iklm",weight,J[s,t],aa,ff).reshape(len(i),m)
        rows.append(sp.hstack([sp.csr_matrix(M),sp.csr_matrix((len(i),m)),-np.ones((len(i),1))],format='csr'))
        rhs.append(M@X.ravel()-1.e6*score)
        result=linprog(objective,A_ub=sp.vstack(rows,format='csr'),b_ub=np.concatenate(rhs),bounds=bounds,method='highs-ds')
        if not result.success:raise ValueError(result.message)
        X=result.x[:m].reshape(len(knots),2,3)
        lower=float(result.x[-1])
        report('CUT',it=it,peak=peak,best=best,lower=lower,active=len(i),
               rows=[(int(side),float(clock/steps),round(float(coeff),4)) for side,clock,coeff in zip(s[0],t[0],weight[0]) if coeff],
               elapsed=time.monotonic()-start)
    return sol
def probe(j):
    global X
    a=panel(j);b=panel(239-j)
    baseline=X.copy()
    passed=[]
    for i in (100,110,120,135,150,180,200,230,90):
        X=np.rint(baseline*i/100).astype('int64')
        data=m.raw(a,b,j,76)
        ok,z=m.verify(data,76.5)
        if ok:passed.append(i)
        report("PROBE",index=i,ok=ok,j=j,elapsed=time.monotonic()-start)
    return passed

def main():
    global center,ctr,width,left,right,kl,ka,kb,kr,mesh,knots,X,steps,levels
    d.initialize(sys.argv[4])
    sharpen()
    mesh=c.cfg['mesh']
    ctr=111;width=4
    kl,ka,kb,kr=73,76,77,79
    center=A('0.27443')
    levels=[75.95,76.15,76.35,76.5,76.75,77.]
    left,right=ctr-width-2,ctr+width+2
    steps=28
    knots=[(s,t) for s in range(2) for t in range(1,71)]
    assert 0<left<right<120 and 1<=kl<ka<kb<kr<101
    with mp.get_context('fork').Pool(4) as pool:
        pairs=pool.map(gather,range(left,right))
    P,H,U=[np.concatenate(v) for v in zip(*(row for group in pairs for row in group))]
    del pairs
    report('DATA',n=len(P),steps=steps,before=float(np.max(abs(H))),elapsed=time.monotonic()-start)
    X=fit(P,H,U,knots,steps,75.2,tax=.00055)
    X=np.rint(X*10000).astype('int64')
    del P,H,U
    X[np.abs(X)<=2]=0
    m.curves=modified
    baseline=X.copy()
    with mp.get_context("fork").Pool(4) as pool:
        outcomes=pool.map(probe,[109,110,111,112])
    weights=[i for i in (100,110,120,135,150,180,200,230,90)
             if all(i in values for values in outcomes)]
    index=weights[0] if weights else 110
    X=np.rint(baseline*index/100).astype('int64')
    report("SCALE",conclusive=weights,index=index)
    plan=[(k,t.tolist()) for k,t in zip(knots,X) if t.any()]
    data=json.dumps(plan,separators=(',',':')).encode()
    Path('chosen.json').write_bytes(data)
    report('COEFS',count=len(plan),sha=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
    m.curves=modified
    full=[]
    with mp.get_context('fork').Pool(4) as pool:
        for rows in pool.imap_unordered(worker,range(left,right)):full.extend(rows)
    assert sorted((j,k) for j,k,*_ in full)==[(j,k) for j in range(left,right) for k in range(kl,kr)]
    data=json.dumps(sorted(full),sort_keys=True).encode()
    Path('support.json').write_bytes(data)
    report('DONE',cells=len(full),prices=Counter(u[2] for u in full),bad=sum(len(v[-1]) for v in full),
        sha=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
