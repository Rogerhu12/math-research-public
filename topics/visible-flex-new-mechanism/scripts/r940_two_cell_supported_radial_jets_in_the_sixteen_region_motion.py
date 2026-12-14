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
    out=[]
    for j in range(71):
        a=times[j]
        if j<43:
            t=a[None,None,:,None,None]
            Y=(1.-t)*affine[:,:,j:j+1]+t*affine[:,:,j+1:j+2]
        else:Y=np.einsum('qj,mhjvc->mhqvc',bernweights(3,a),cubic[:,:,j-43])
        out.append(Y)
    return np.concatenate(out+[cubic[:,:,-1:,-1]],axis=2),W[:,0]

powers=[1,0,2,3,1,0,1,2]
crossed=[0,1,0,0,1,2,2,1]
fields=len(powers)

def angular(j,r):
    h=Poly([A(2*j+1)/2,one/2])
    def spline(x):
        if x[0]<0:x=-x
        if x[0]<1:return Poly([A(2)/3])-x*x+(x**3)*(one/2)
        if x[0]<2:return (Poly([A(2)])-x)**3*(one/6)
        return Poly([zero])
    def weight(i):
        n=crossed[r]
        if not n:return one
        return A((i-ctr)**n)/(width**(n-1)*(150 if not powers[r] else width))
    return sum((spline(h-Poly([A(i)]))*weight(i)
                for i in range(ctr-width,ctr+width+1)),Poly([zero]))

def radial(k,r):
    p=Poly([mesh[k],mesh[k+1]-mesh[k]])
    p=profile(k,r,p)
    return [sum((p[l] if l<len(p) else zero)*A(c.comb(i,l))/c.comb(5,l)
                for l in range(i+1)) for i in range(6)]

def profile(k,r,p):
    n=powers[r]
    d=(mesh[kb]-mesh[ka])/2
    scale=A('2.25')/(n*d**(n-1)) if n else one
    if ka<=k<kb:
        return (p-Poly([center]))**n*scale if n else Poly([one])
    if k<ka:v=mesh[ka];delta=mesh[kl]-v
    else:v=mesh[kb];delta=mesh[kr]-v
    y=(p-Poly([v]))*(one/delta)
    b=v-center
    w0=b**n if n else one
    w1=delta if n==1 else n*delta*b**(n-1) if n else zero
    w2=n*(n-1)*delta**2*b**(n-2) if n>=2 else zero
    h0=Poly([one])-10*y**3+15*y**4-6*y**5
    h1=y-6*y**3+8*y**4-3*y**5
    h2=(y**2-3*y**3+3*y**4-y**5)*(one/2)
    return (h0*w0+h1*w1+h2*w2)*scale

def field(j,k,side):
    hs=[]
    for r in range(fields):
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
        assert 0<=t<=70
        for axis in range(3):
            if not x[:,axis].any():continue
            Y=[Poly([zero]) for _ in range(6)]
            for w,p in zip(h,x[:,axis]):
                if p:
                    v=A(int(p))/10000000000
                    Y=c.zipadd(Y,[a*v for a in w])
            B[t][axis]=c.zipadd(B[t][axis],Y)
            if t<=43:aff[t][axis]=c.zipadd(aff[t][axis],Y)
            for link in (t-1,t):
                if link<43:continue
                for v in range(4):
                    z=A(v if link==t-1 else 3-v)/3
                    E=cub[link-43][v]
                    E[axis]=c.zipadd(E[axis],[f*z for f in Y])
    return T,aff,cub,B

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
        J[side,:,i]=np.maximum(0.,1.-abs(t-abscissa))
    label=np.ones((2,fields))
    if ctr==120:
        J[1]=J[0]
        label[1]=np.array([(-1)**p for p in crossed])
    m=3*fields*len(knots)
    X=np.zeros((len(knots),fields,3))
    baseline=seed.astype(float)*1.e-4
    assert baseline.shape==X.shape
    objective=np.zeros(2*m+1);objective[m:2*m]=tax;objective[-1]=1
    C=sp.vstack([sp.eye(m),-sp.eye(m)],format='csr')
    rows=[sp.hstack([C,-abs(C),sp.csr_matrix((2*m,1))],format='csr')]
    rhs=[np.zeros(2*m)]
    best=1.e6;sol=None
    bounds=[(-.12,.12)]*m+[(0.,.12)]*m+[(goal-1.,200.)]
    lower=goal-1.
    for it in range(14):
        B=(J.reshape(-1,len(knots))@(X+baseline).reshape(len(knots),3*fields)).reshape(2,nt,fields,3)
        B*=label[:,None,:,None]
        F=V+(1.e-6*A[:,None,None])@B
        G=F@F.swapaxes(-1,-2);a=G[...,0,0]-1.;d=G[...,1,1]-1.
        R=np.stack([.5*(a+d),.5*(a-d),G[...,0,1]],axis=-1).reshape(n,-1,3)*1.e6
        R=np.ascontiguousarray(R)
        costs=np.zeros((n,5))
        activate(R.ctypes.data,n,2*nt,goal-1.01,costs.ctypes.data)
        peak=float(costs[:,2].max())
        if peak<best:best=peak;sol=X.copy()
        i=np.argsort(-costs[:,2])[:160]
        i=i[costs[i,2]>max(lower+.0002,goal-.97)]
        if not len(i):break
        score,times,rays,weight=ns['witness'](R[i],costs[i])
        angle=.5*np.arctan2(rays[:,:,1],rays[:,:,0])
        p=np.stack([np.cos(angle),np.sin(angle)],axis=-1)
        s=times//nt;t=times%nt
        aa=np.einsum("ijc,icb->ijb",p,A[i])
        aa*=label[s]
        ff=np.einsum("ijc,ijcb->ijb",p,F[i[:,None],s,t])
        M=np.einsum("ij,ijk,ijl,ijm->iklm",weight,J[s,t],aa,ff).reshape(len(i),m)
        rows.append(sp.hstack([sp.csr_matrix(M),sp.csr_matrix((len(i),m)),-np.ones((len(i),1))],format='csr'))
        rhs.append(M@X.ravel()-1.e6*score)
        result=linprog(objective,A_ub=sp.vstack(rows,format='csr'),b_ub=np.concatenate(rhs),bounds=bounds,method='highs-ds')
        if not result.success:raise ValueError(result.message)
        raw=result.x[:m].reshape(len(knots),fields,3)
        if peak>best+.20:X=.40*raw+.60*sol
        else:X=.68*raw+.32*X
        lower=float(result.x[-1])
        report('CUT',ctr=ctr,it=it,peak=peak,best=best,lower=lower,active=len(i),
               rows=[(int(side),float(abscissa[clock]),round(float(coeff),4)) for side,clock,coeff in zip(s[0],t[0],weight[0]) if coeff],
               elapsed=time.monotonic()-start)
    return sol+baseline
def split(p,side):
    # Restrict one quintic Bernstein row to a radial half span.
    assert len(p)==6
    left=[p[0]];right=[p[-1]]
    while len(p)>1:
        p=[(a+b)*(one/2) for a,b in zip(p,p[1:])]
        left.append(p[0]);right.append(p[-1])
    return right[::-1] if side else left

def restrict(U,side):
    T,aff,cub,B=U
    def cut(X):return [split(p,side) for p in X]
    return cut(T),list(map(cut,aff)),[list(map(cut,link)) for link in cub],list(map(cut,B))

def jets(half,side):
    # Three independent radial jets at the midpoint. Values are
    # Bernstein controls heading away from the midpoint.
    radial=[[1,1,1,0,0,0],[0,1,2,0,0,0],[0,0,1,0,0,0]]
    y=Poly([zero,-one if side else one])
    profile=(Poly([one])-y*y)**3
    out=[]
    for n,row in enumerate(radial):
        if not half:row=[(-1)**n*x for x in row[::-1]]
        for power in (0,1,2):
            z=(y**power)*profile*A('.001')
            out.append([z*a for a in row])
    return out

def patch(U,half,side,keys,X):
    T,aff,cub,B=U
    h=jets(half,side)
    for (sgn,t),x in zip(keys,X):
        if sgn!=side:continue
        assert 0<=t<=70
        for axis in range(3):
            if not x[:,axis].any():continue
            Y=[Poly([zero]) for _ in range(6)]
            for w,p in zip(h,x[:,axis]):
                if p:
                    v=A(int(p))/10000000000
                    Y=c.zipadd(Y,[a*v for a in w])
            B[t][axis]=c.zipadd(B[t][axis],Y)
            if t<=43:aff[t][axis]=c.zipadd(aff[t][axis],Y)
            for link in (t-1,t):
                if link<43:continue
                for v in range(4):
                    z=A(v if link==t-1 else 3-v)/3
                    E=cub[link-43][v]
                    E[axis]=c.zipadd(E[axis],[f*z for f in Y])
    return T,aff,cub,B

def mesh_half(k,half):
    p=list(mesh)
    p[k+1-half]=(mesh[k]+mesh[k+1])/2
    c.cfg['mesh']=p

def gather_halves(pair,k):
    records=[]
    for half in range(2):
        mesh_half(k,half)
        blocks=[restrict(U,half) for U in pair]
        Z=prepare_base(*blocks,59,k)
        h=jets(half,False)
        u,v=np.meshgrid(np.linspace(-1.,1.,25),np.linspace(0.,1.,38))
        u=u.ravel();v=v.ravel()
        P,H=sample_rows(Z,u,v,steps)
        U=np.empty((len(u),2,fields))
        for idx,z in enumerate(h):
            A1=c.grad(z,(mesh[k+1]-mesh[k])*c.cfg['L']/2)
            A2=[p.derivative()*(one/(c.cfg['h']*c.cfg['C'])) for p in z]
            for i,w in enumerate([A1,A2]):
                D=np.array([[float(p[j].mid()) if j<len(p) else 0. for j in range(9)] for p in w])
                U[:,i,idx]=np.einsum('ij,jk,ik->i',bernweights(len(w)-1,v),D,u[:,None]**np.arange(9))
        records.append((P,H,U))
    return [np.concatenate(v) for v in zip(*records)]

def cell(k):
    global fields,seed
    c.cfg['mesh']=mesh
    fields=8
    pair=[modified(panel(j),k,j) for j in (59,180)]
    fields=9
    keys=[(side,t) for side in range(2) for t in range(71)]
    seed=np.zeros((len(keys),fields,3),dtype='int64')
    P,H,U=gather_halves(pair,k)
    report('SAMPLE',k=k,n=len(P),steps=steps,elapsed=time.monotonic()-start)
    result=fit(P,H,U,keys,steps,76.61,tax=.0002)
    A0=np.rint(result*10000).astype('int64')
    del P,H,U
    assert np.max(np.abs(A0))<=1200 and q.scale<A(10)
    plan=[(key,x.tolist()) for key,x in zip(keys,A0) if x.any()]
    data=json.dumps(plan,separators=(',',':')).encode()
    Path('bump-%d.json'%k).write_bytes(data)
    report('COEFS',k=k,count=len(plan),sha=hashlib.sha256(data).hexdigest())
    rows=[]
    for half in range(2):
        mesh_half(k,half)
        blocks=[patch(restrict(R,half),half,side,keys,A0) for side,R in enumerate(pair)]
        Z=m.raw(*blocks,59,k)
        for level in [75.74,75.75,75.76,75.78,75.79,75.8]:
            ok,delta=m.verify(Z,level)
            if ok:break
        if not ok:level=0.
        z=Counter();bad=[]
        move=max(d.geometry(R,k,z,bad) for R in blocks)
        report('CELL',j=59,k=k,half=half,level=level,metric=delta,tube=z,bad=bad[:2],amplitude=move,elapsed=time.monotonic()-start)
        rows.append((half,level,delta,z,bad))
    data=json.dumps(rows,sort_keys=True).encode()
    Path('support-%d.json'%k).write_bytes(data)
    report('DONE',k=k,sha=hashlib.sha256(data).hexdigest())
    c.cfg['mesh']=mesh

def main():
    global abscissa,times,center,ctr,width,left,right,kl,ka,kb,kr,mesh,knots,X,steps
    d.initialize(sys.argv[4]);sharpen()
    m.curves=lambda U,k,j:U
    mesh=c.cfg['mesh']
    ctr,width,kl,ka,kb,kr=(55,4,73,76,77,79)
    left,right=49,61
    center=A('.275425')
    terms=json.loads(Path('chosen-55.json').read_text())
    knots=[key for key,x in terms];X=np.array([x for key,x in terms],dtype='int64')
    assert X.shape==(14,8,3)
    times=[np.arange(n)/n for n in [30 if j<7 else 60 if 34<=j<=42 else 10 for j in range(71)]]
    abscissa=np.concatenate([j+t for j,t in enumerate(times)]+[np.array([71.])])
    steps=len(abscissa)
    for k in (74,77):cell(k)
if __name__=='__main__':main()
