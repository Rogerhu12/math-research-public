"""Two exact times test a material direction outside all eleven prior
corrections. Alter the physical controls there and retest the complete
support, including every tangent direction at all intervening times.
"""
import inspect,os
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
  for old,new in [('1+86*3+56*7','1+142*9'),('arc<86?3:7','9'),('k<86?3:7','9'),
             ('H[steps][7]','H[steps][9]'),('B f[7],g[7],temp[7]','B f[9],g[9],temp[9]'),
             ('off==651','off==1279')]:
   assert old in a,old
   a=a.replace(old,new)
  a=a.replace('  void move(Sym',newcode+'  void move(Sym')
  a=a.replace('auto x=local(v);','auto x=local(v);table.push_back(x);')
  a=a.replace('for(int trial=0;trial<19;trial++){','table.clear();for(int trial=0;trial<60;trial++){')
  a=a.replace('if(!ok&&who>=0)move(target,', 'if(trial>=5){if(!refresh(table))break;continue;}\n       if(!ok&&who>=0)move(target,')
  a=a.replace('level>=9','level>=12').replace('eps,I(0.),0,8,ct','eps,I(0.),0,11,ct')
  for z in ['table.push_back(x);','table.clear();','if(!refresh(table))','eps,I(0.),0,11,ct']:assert z in a
  c.csrc=a
  original()
 c.prepare=insert
 p=m.cpp
 p=p[:p.index(' int off=1;')]+"""
 int off=1;
 for(int i=0;i<142;i++){
  J p[5];
  for(J& y:p)unpack(y,buf);
  for(int a=0;a<5;a++)for(int b=0;b<5;b++)
   weights.add(p[a],p[b],out.data()+(off+a+b)*33,weight(4,a,b));
  off+=9;
 }
 assert(off==1279);
 """+p[p.index(' for(int a=0;a<angles;a++){'):]
 geom=g.cpp.replace('assert(nt==2||nt==4);','assert(nt==5);').replace('Jet d[96];','Jet d[120];')
 assert 'Jet d[120]' in geom and 'assert(nt==5);' in geom
 m.cpp=p+geom
 exec(inspect.getsource(m.verify).replace("313*36","711*36"),vars(m))
 run=inspect.getsource(g.run)
 run=run[:run.index(' old=pack(aff[0])')]+"""
 for j,group in enumerate(cub):
  if not test(list(map(pack,group)),j):fail.append(('focal',j))
 return top
 """
 exec(run,vars(g))
 m.prepare()
 g.certify=m.ctypes.CDLL('./guard.so').certify
 g.certify.argtypes=[m.ctypes.c_void_p,m.ctypes.c_int,m.ctypes.c_void_p,m.ctypes.c_void_p]
 g.g0=A('.298672')
 g.radius=c.native_data([g.g0])



from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import b,polar_mesh,indices

def initialize(path):
 global table,R

 cfg,af=json.loads(Path(sys.argv[2]).read_text())['segments']
 assert cfg['first']==1 and cfg['last']==8 and af['first']==0 and af['last']==1
 assert cfg['pairs']==af['pairs'] and cfg['ids']==af['ids']
 q.initialize(af)
 for attr in ('fine','mesh','L','C','h','top','k0'):cfg[attr]=af[attr]
 b.cfg=cfg;b.coeff=c.coeff;b.models=c.models;b.waist_k=c.waist_k
 b.layers=b.local_coefficients(cfg,q.scale)
 b.ports=b.local_coefficients(cfg,q.scale,1)
 b.shorts=b.local_coefficients(cfg,q.scale,2)
 plan=[]
 for filename in ('compact-pulses.json','successive-1.json','successive-3.json'):
  plan.extend(json.loads(Path(filename).read_text(),parse_float=str))
 active=indices(plan)
 assert len(active)==1290
 x=np.load(path,allow_pickle=False)['x']
 assert x.shape==(285,5649) and np.isfinite(x).all()
 key=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()
 assert key=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
 report('COEFFICIENTS',digest=key,polar=float(np.max(abs(x[:,-3:]))))
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 ids=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 knots=[af['fine'][i] for i in ids];m=40
 X,Y,Z=[(O@x[284,:-3]).reshape(-1,m+3) for O in c.operators(knots,m,False)]
 assert np.array_equal(X,Y[:,::-1]) and np.array_equal(Z,Z[:,::-1]) and x[284,-1]==0.

 op=c.operators(knots,m,False)
 for M in op:assert np.max(np.diff(M.indptr))<=1 and np.all(abs(M.data)==1.)
 table=[(M@x[:,:-3].T).T.reshape(len(x),len(knots)+2,m+3) for M in op]
 # Keep only the radial spline transform. In each worker we subsequently
 # form only the four columns contributing to its current angular span.
 source=inspect.getsource(c.local_coefficients)
 source=source[:source.index('    item=')]+source[source.index('    def weights('):source.index('    layers=[]')]
 source=source.replace('def local_coefficients(cfg,scale,extra=False):','def read_radial(cfg,knots):')+'    return weights(knots)\n'
 env=dict(vars(c));exec(source,env)
 R=env['read_radial'](af,knots)
 assert R.nrows()==612 and R.ncols()==len(knots)+2
 s.polar=polar_mesh()
 s.tail=[[zero,zero,zero] for _ in range(72)]
 s.active=active
 s.reduced=None
 s.quartic_tail=[[c.exact(u)/q.scale for u in row[-3:]] for row in x]
 raw=inspect.getsource(s.panel).replace('def panel(j):','def bare_panel(j):')
 raw=raw.replace('c.panels(j,0,reduced,72)','[[[zero]]*1836]*72')
 exec(raw,vars(s))

cache={}
def radial_coefficients(index):
 if index in cache:return cache[index]
 def columns(x):
  return R*c.Matrix([[c.exact(v)/q.scale for v in row] for row in x[:,index:index+4]])
 ans=[[columns(M[i]) for M in table] for i in range(285)]
 cache[index]=ans
 return ans

def full(j):
 u=s.bare_panel(j)
 h=c.cfg['h'];z=(2*j+1)*h
 ix=j//6
 W=c.basis3(Poly([A(2*j+1)/480,one/480]),[A(i)/40 for i in range(-3,44)],ix)
 H=c.Matrix([[W[ix+r][k] for k in range(4)] for r in range(4)])
 return u,[[(L*H).tolist() for L in data] for data in radial_coefficients(ix)]

def combine(X,Y,t):
 return [[a*(one-t)+b*t for a,b in zip(v,w)] for v,w in zip(X,Y)]
def add(X,Y):
 return [c.zipadd(a,b) for a,b in zip(X,Y)]
def elevate(X):
 n=len(X)
 return [X[0]]+[combine(X[i],X[i-1],A(i)/n) for i in range(1,n)]+[X[-1]]

def quartics(U,j,k):
 raw,plan=U
 T,aff,cub,B=curves(raw,k,j)
 J=[]
 for data,(a,b0,c0) in zip(plan,s.quartic_tail):
  row=[[Poly(v) for v in d[6*k:6*k+6]] for d in data]
  col=b0+c0*raw[-1]
  row[2]=[f+a*p+v*col for f,p,v in zip(row[2],s.polar[0][k],s.polar[1][k])]
  J.append(row)
 forms=[];motion=[]
 for i in range(71):
  P=[aff[i],aff[i+1]] if i<43 else cub[i-43]
  while len(P)<5:P=elevate(P)
  forms.append([add(x,y) for x,y in zip(P,J[4*i:4*i+5])])
  for p in range(4):motion.append(add(combine(B[i],B[i+1],A(p)/4),J[4*i+p]))
 motion.append(add(B[-1],J[-1]))
 assert len(forms)==71 and len(motion)==285
 return T,[],forms,motion



def raw_pair(U,V,k):
    data=m.derivs(U[0],k,False)
    for side,item in enumerate((U,V)):
        for link in item[2]:
            for p in link:data.extend(m.derivs(p,k,side))
    assert len(data)==711*36
    return data

def prepare_base(a,b,j,k):
    # Store the full sampled time history of physical differentiations in the
    # exact coordinates used by the certified full-tensor verifier.
    coefficients=raw_pair(quartics(a,j,k),quartics(b,239-j,k),k)
    z=np.zeros((len(coefficients),22),dtype=np.float64)
    for i,p in enumerate(coefficients):
        for n in range(min(22,len(p))):
            z[i,n]=float(p[n].mid())
    return z.reshape(711,2,3,6,22)

def bernweights(n,t):
    return np.array([c.comb(n,i)*t**i*(1.-t)**(n-i) for i in range(n+1)]).T

def sample_rows(Z,u,v,steps):
    # Z shape (time controls, two columns, Cartesian rows, radial controls, powers)
    basis=(bernweights(5,v)[:,:,None]*(u[:,None,None]**np.arange(22)[None,None,:])).reshape(len(u),-1)
    W=(basis@Z.reshape(-1,132).T).reshape(len(u),711,2,3)
    controls=W[:,1:].reshape(len(u),2,71,5,2,3)
    out=[]
    for j in range(71):
        y=np.einsum('qj,mhjvc->mhqvc',bernweights(4,times[j]),controls[:,:,j])
        out.append(y)
    return np.concatenate(out+[controls[:,:,-1:,-1]],axis=2),W[:,0]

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

def modified(U,j,k):
    T,aff,forms,motion=quartics(U,j,k)
    side=int(j>=120)
    jj=239-j if side else j
    h=field(jj,k,side)
    for (sgn,t),x in zip(knots,X):
        if sgn!=side:continue
        assert 0<=t<284
        for axis in range(3):
            if not x[:,axis].any():continue
            Y=[Poly([zero]) for _ in range(6)]
            for w,p in zip(h,x[:,axis]):
                if not p:continue
                v=A(int(p))/10000000000
                Y=c.zipadd(Y,[a*v for a in w])
            motion[t][axis]=c.zipadd(motion[t][axis],Y)
            for l in (t//4-1,t//4):
                if l<0 or not (4*l<=t<=4*l+4):continue
                C=forms[l][t-4*l]
                C[axis]=c.zipadd(C[axis],Y)
    return T,aff,forms,motion

def gather(j):
    a=full(j);b=full(239-j)
    records=[]
    for k in range(kl,kr):
        Z=prepare_base(a,b,j,k)
        h=field(j,k,False)
        dense=abs(j+.5-ctr)<width+1 and k in (ka,kb-1)
        az=10 if dense else 6 if ka-1<=k<=ka+1 else 3
        nx=33 if dense else 11 if ka-1<=k<=ka+1 else 5
        u,v=np.meshgrid(np.linspace(-1.,1.,az,endpoint=False),np.linspace(0.,1.,nx,endpoint=False))
        u=u.ravel();v=v.ravel()
        P,H=sample_rows(Z,u,v,steps)
        U=np.empty((len(u),2,fields))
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
    a=full(j);b=full(239-j)
    result=[]
    for k in range(kl,kr):
        U=modified(a,j,k);V=modified(b,239-j,k)
        data=raw_pair(U,V,k)
        level=0
        for price in levels:
            ok,delta=m.verify(data,price)
            if ok:level=price;break
        z=Counter();bad=[]
        move=max(d.geometry(U,k,z,bad),d.geometry(V,k,z,bad))
        result.append([j,k,level,delta,z,move,bad])
        report('CELL',j=j,k=k,level=level,metric=delta,tube=z,bad=bad[:4],amplitude=move,elapsed=time.monotonic()-start)
    return result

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
    span=np.minimum(abscissa.astype(int),70)
    coeff=bernweights(4,abscissa-span)
    for i,(side,t) in enumerate(knots):
        for l in (t//4-1,t//4):
            if l<0 or not (4*l<=t<=4*l+4):continue
            J[side,span==l,i]=coeff[span==l,t-4*l]
    m=3*fields*len(knots)
    X=np.zeros((len(knots),fields,3))
    objective=np.zeros(2*m+1);objective[m:2*m]=tax;objective[-1]=1
    C=sp.vstack([sp.eye(m),-sp.eye(m)],format='csr')
    rows=[sp.hstack([C,-abs(C),sp.csr_matrix((2*m,1))],format='csr')]
    rhs=[np.zeros(2*m)]
    best=1.e6;sol=None
    bounds=[(-6.,6.)]*m+[(0.,6.)]*m+[(goal-1.,200.)]
    lower=goal-1.
    for it in range(18):
        B=(J.reshape(-1,len(knots))@X.reshape(len(knots),3*fields)).reshape(2,nt,fields,3)
        F=V+(1.e-6*A[:,None,None])@B
        G=F@F.swapaxes(-1,-2);a=G[...,0,0]-1.;d=G[...,1,1]-1.
        R=np.stack([.5*(a+d),.5*(a-d),G[...,0,1]],axis=-1).reshape(n,-1,3)*1.e6
        R=np.ascontiguousarray(R)
        costs=np.zeros((n,5))
        activate(R.ctypes.data,n,2*nt,goal-1.01,costs.ctypes.data)
        peak=float(costs[:,2].max())
        if peak<best:best=peak;sol=X.copy()
        i=np.argsort(-costs[:,2])[:160]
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
        X=result.x[:m].reshape(len(knots),fields,3)
        lower=float(result.x[-1])
        report('CUT',it=it,peak=peak,best=best,lower=lower,active=len(i),
               rows=[(int(side),float(abscissa[clock]),round(float(coeff),4)) for side,clock,coeff in zip(s[0],t[0],weight[0]) if coeff],
               elapsed=time.monotonic()-start)
    return sol

def tangent_pair(first,second,x,f,t):
    v=[A(c.comb(5,i))*f**i*(one-f)**(5-i) for i in range(6)]
    weights=[A(c.comb(4,i))*t**i*(one-t)**(4-i) for i in range(5)]
    def inner(row):
        return [sum(r*poly(x) for r,poly in zip(v,row[j:j+6])) for j in range(0,36,6)]
    def gram(y):
        u,z=y[:3],y[3:]
        return sum(j*j for j in u),sum(j*k for j,k in zip(u,z)),sum(j*j for j in z)
    vel=[sum(r*j for r,j in zip(weights,data)) for data in zip(*(inner(row) for row in first))]
    a,b,d=gram(inner(second))
    u,w,y=gram(vel)
    D=a*d-b*b
    assert D>0
    T=(d*(u-a)-2*b*(w-b)+a*(y-d))/D
    J=((u-a)*(y-d)-(w-b)**2)/D
    r=(T*T-4*J).sqrt()
    values=[(T+r)/2,(T-r)/2]
    assert min(values)>-1
    ratios=[abs(q/(2+q))*1000000 for q in values]
    return max(q.lower() for q in ratios),max(q.upper() for q in ratios)

def check_pair(change,site=None):
    import scipy.optimize as so
    def entries(j):
        raw=full(j)
        return (modified if change else quartics)(raw,j,50)[2]
    a=[m.derivs(P,50,False) for P in entries(6)[21]]
    b=m.derivs(entries(233)[0][0],50,True)
    def evaluate(z):
        return tangent_pair(a,b,*[A(int(i))/1000000000 for i in z])
    if site is None:
        lo,hi=tangent_pair(a,b,-one/5,one/12,one/3)
        report("ORIGINAL",lower=str(lo),upper=str(hi))
        def loss(p):
            return -float(evaluate(np.rint(p*1.e9))[0])
        opt=so.minimize(loss,[-.2,1./12,1./3],method="Nelder-Mead",
            bounds=[(-1.,1.),(0.,1.),(0.,1.)],options=dict(maxiter=250,xatol=1.e-9,fatol=1.e-12))
        site=np.rint(opt.x*1.e9).astype('int64').tolist()
    assert -10**9<=site[0]<=10**9 and 0<=min(site[1:])<=max(site[1:])<=10**9
    lo,hi=evaluate(site)
    report("PAIR",changed=change,site=site,lower=str(lo),upper=str(hi),elapsed=time.monotonic()-start)
    return site

def main():
    global abscissa,times,center,ctr,width,left,right,kl,ka,kb,kr,mesh,knots,X,steps,levels
    initialize(sys.argv[4])
    sharpen()
    mesh=c.cfg['mesh']
    import os
    patches=[[6,2,50,".12191"]]
    task=int(os.environ["PATCH"])
    ctr,width,ka,vstar=patches[task]
    report("PART",task=task,angle=ctr,width=width,cell=ka,center=vstar)
    kl,kb,kr=ka-2,ka+1,ka+3
    center=(mesh[ka]+mesh[ka+1])/2 if vstar=='auto' else A(vstar)
    report('ACTUAL',kl=kl,ka=ka,kb=kb,kr=kr,lo=str(mesh[ka]),hi=str(mesh[kb]))
    levels=[73.25,73.5,73.75,74.,74.25,74.5,74.6,74.7,74.75,74.8,75.]
    left,right=ctr-width-2,ctr+width+2
    times=[np.arange(n)/n for n in [40 if j<3 else 100 if 44<=j<=45 else 30 if j in (43,46) else 7 for j in range(71)]]
    abscissa=np.concatenate([j+t for j,t in enumerate(times)]+[np.array([71.])])
    steps=len(abscissa)
    knots=[(s,t) for s in range(2) for t in range(284) if t%4==0 or t//4<5 or 19<=t//4<=23 or 31<=t//4<=47]
    assert 0<=left<right<=120 and 1<=kl<ka<kb<kr<101
    for index in {j//6 for j in range(left,right)}|{(239-j)//6 for j in range(left,right)}:radial_coefficients(index)
    site=check_pair(False)
    with mp.get_context('fork').Pool(4) as pool:
        pairs=pool.map(gather,range(left,right))
    P,H,U=[np.concatenate(v) for v in zip(*(row for group in pairs for row in group))]
    del pairs
    report('DATA',n=len(P),steps=steps,before=float(np.max(abs(H))),elapsed=time.monotonic()-start)
    X=fit(P,H,U,knots,steps,73.55,tax=.0004)
    X=np.rint(X*10000).astype('int64')
    del P,H,U
    X[np.abs(X)<=2]=0
    plan=[(k,t.tolist()) for k,t in zip(knots,X) if t.any()]
    data=json.dumps(plan,separators=(',',':')).encode()
    Path('chosen.json').write_bytes(data)
    report('COEFS',count=len(plan),sha=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
    check_pair(True,site)
    result=[]
    with mp.get_context('fork').Pool(4) as pool:
        for rows in pool.imap_unordered(worker,range(left,right)):result.extend(rows)
    assert sorted((j,k) for j,k,*_ in result)==[(j,k) for j in range(left,right) for k in range(kl,kr)]
    data=json.dumps(sorted(result),sort_keys=True).encode()
    Path('support.json').write_bytes(data)
    report('DONE',cells=len(result),prices=Counter(u[2] for u in result),bad=sum(len(v[-1]) for v in result),
        sha=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()