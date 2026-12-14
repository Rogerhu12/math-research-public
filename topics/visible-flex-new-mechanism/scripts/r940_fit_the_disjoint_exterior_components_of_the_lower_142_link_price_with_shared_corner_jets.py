"""Use the actual unresolved exterior material pairs and one unoccupied
collar. Fit linked physical pressures and recheck the entire support."""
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




steps=16
units=10**12
threshold=75.5
goal=75.19

def old_support():
    box=[(32,40,53,58),(56,64,40,46),(61,69,56,61),(69,77,64,69),
         (116,120,64,69),(12,20,59,64),(40,48,58,63),(45,53,30,35),
         (61,71,73,79),(102,105,74,79),(100,108,69,73),(114,120,59,64),
         (105,117,73,79),(49,61,73,79),(92,102,74,80),(106,114,56,61)]
    D={(j,k) for a,b,c,d in box for j in range(a,b) for k in range(c,d)}
    assert len(D)==689 and sum((b-a)*(d-c) for a,b,c,d in box)==689
    return D

def components():
    s={}
    for q in range(4):
        raw=Path('levels-%d.json'%q).read_bytes()
        for j,k,v,proof in json.loads(raw):
            assert (j,k) not in s and j%4==q
            s[j,k]=v
    assert sorted(s)==[(j,k) for j in range(120) for k in range(102)]
    old=old_support()
    outside=set(s)-old
    missed={p for p in outside if not (0.<s[p]<=threshold)}
    U={(j+x,k+y) for j,k in missed for x in range(-1,2) for y in range(-1,2)} & outside
    blocks=[]
    while U:
        start=min(U)
        current={start}
        U.remove(start)
        agenda=[start]
        while agenda:
            j,k=agenda.pop()
            for p in ((j,k-1),(j,k+1),(j-1,k),(j+1,k)):
                if p in U:
                    U.remove(p)
                    agenda.append(p)
                    current.add(p)
        blocks.append(sorted(current))
    assert missed<={x for a in blocks for x in a}
    report('BASE',threshold=threshold,exterior=len(outside),cost=Counter(s[p] for p in outside),
           missing=sorted(missed),components=[len(g) for g in blocks])
    return blocks

def configure(nodes):
    global region,active,indices,columns,radial_cells
    active=set(tuple(p) for p in nodes)
    radial_cells={}
    for j,k in sorted(active):
        radial_cells.setdefault(j,[]).append(k)
    bounds=set()
    for j,k in active:
        if (j,k+1) not in active:continue
        # Interior meridian knot. Include a compact angular bubble
        # even in a one-panel-wide component.
        bounds.add((1,j,k+1))
        if (j+1,k) in active and (j+1,k+1) in active:
            bounds.add((0,j+1,k+1))
    indices={v:i for i,v in enumerate(sorted(bounds))}
    columns=9*len(indices)
    j,k=min(active);region=102*j+k

def quintic(y,d):
    return (Poly([one])-10*y**3+15*y**4-6*y**5,
            (y-6*y**3+8*y**4-3*y**5)*d,
            (y**2-3*y**3+3*y**4-y**5)*(d*d/2))

def motion_basis(j,k):
    x=Poly([A(2*j+1)/2,one/2])
    v=Poly([mesh[k],mesh[k+1]-mesh[k]])
    L=c.cfg['L'];H=2*c.cfg['h']*c.cfg['C']
    z=Poly([zero,one])
    out={}
    for r in (k,k+1):
        delta=mesh[2*k+1-r]-mesh[r]
        y=(v-Poly([mesh[r]]))*(one/delta)
        radial=[]
        for q in quintic(y,delta*L/H):
            radial.append([H*sum((q[l] if l<len(q) else zero)*A(c.comb(i,l))/c.comb(5,l)
                      for l in range(i+1)) for i in range(6)])
        for key in ((0,j,r),(0,j+1,r),(1,j,r)):
            if key not in indices:continue
            mode,i,_=key
            if not mode:
                d=A(2*j+1-2*i)
                basis=quintic((x-Poly([A(i)]))*d,d)
            else:
                bump=(Poly([one])-z*z)**3*A('.12')
                basis=(bump,bump*z,bump*z*z)
            for a,p in enumerate(basis):
                for b,w in enumerate(radial):
                    idx=9*indices[key]+3*a+b
                    out[idx]=[p*t for t in w]
    return out
def changed(raw,k,j):
    T,aff,cub,B=curves(raw,k,j)
    side=int(j>=120)
    i=239-j if side else j
    if (i,k) not in active:return T,aff,cub,B
    h=motion_basis(i,k)
    if side:h={l:[Poly([p[n]*(-1)**n for n in range(len(p))]) for p in row] for l,row in h.items()}
    for t in range(71):
        x=plan[side,t]
        if not x.any():continue
        for axis in range(3):
            y=[Poly([zero]) for _ in range(6)]
            hasfield=False
            for l,p in h.items():
                r=x[l,axis]
                if r:
                    hasfield=True
                    y=c.zipadd(y,[f*(A(int(r))/units) for f in p])
            if not hasfield:continue
            B[t][axis]=c.zipadd(B[t][axis],y)
            if t<=43:aff[t][axis]=c.zipadd(aff[t][axis],y)
            for link in (t-1,t):
                if link<43:continue
                for v in range(4):
                    z=A(v if link==t-1 else 3-v)/3
                    E=cub[link-43][v]
                    E[axis]=c.zipadd(E[axis],[f*z for f in y])
    return T,aff,cub,B

def derivatives(j,k,u,v):
    h=motion_basis(j,k)
    U=np.zeros((len(u),2,columns))
    for idx,f in h.items():
        f1=c.grad(f,(mesh[k+1]-mesh[k])*c.cfg['L'])
        f2=[p.derivative()*(one/(c.cfg['h']*c.cfg['C'])) for p in f]
        for i,w in enumerate([f1,f2]):
            g=bernweights(len(w)-1,v)
            for row,p in enumerate(u):
                U[row,i,idx]=sum(float(r(A(str(p))).mid())*n for r,n in zip(w,g[row]))
    return U
def entries(G):
    r=G[...,0,0]-1.;s=G[...,1,1]-1.
    return np.ascontiguousarray(np.stack([.5*(r+s),.5*(r-s),G[...,0,1]],axis=-1).reshape(len(G),-1,3)*1.e6)

def targets(F):
    D=entries(F@F.swapaxes(-1,-2))
    out=np.zeros((len(F),5))
    activate(D.ctypes.data,len(F),D.shape[1],goal-.68,out.ctypes.data)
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



def samples(j):
    a,b=panel(j),panel(239-j)
    sub=[]
    for k in radial_cells[j]:
        z=prepare_base(a,b,j,k)
        # Include the true radial and angular knots.
        u,v=np.meshgrid(np.linspace(-1.,1.,11),np.linspace(0.,1.,41))
        u=u.ravel();v=v.ravel()
        G,B=sample_rows(z,u,v,steps)
        R=np.linalg.inv(np.linalg.cholesky(B@B.transpose(0,2,1)))
        F=R[:,None,None]@G
        p,_=targets(F)
        selected=[]
        for row in np.argsort(-p):
            if len(selected)>=60 or p[row]<=goal-.50:break
            if all(abs(u[row]-u[s])>.12 or abs(v[row]-v[s])>.025 for s in selected):
                selected.append(row)
        # Always keep a sparse guard covering the remainder.
        selected=sorted(set(selected).union((np.arange(0,41,10)[:,None]*11+np.array([2,5,8])).ravel()))
        U=derivatives(j,k,u[selected],v[selected])
        sub.append((F[selected],R[selected]@U))
        if p.max()>0.:report('CANDIDATE',j=j,k=k,price=float(p.max()),elapsed=time.monotonic()-start)
    return sub

def evaluate(Y,U,X):
    # Interpolate the product of the spatial derivative matrix and
    # the actual update, keeping a sparse time dependence.
    import scipy.sparse as sp
    Z=sp.csr_matrix(U.reshape(-1,columns))
    field=(Z@X.transpose(2,0,1,3).reshape(columns,-1)).reshape(len(Y),2,2,72,3)
    field=field.transpose(0,2,3,1,4)/units
    out=Y.copy()
    for i in range(steps):
        out[:,:,i:71*steps:steps]+=field[:,:,:-1]*(1.-i/steps)+field[:,:,1:]* (i/steps)
    return out
def score(F):
    top=0.
    for i in range(0,len(F),80):
        f=F[i:i+80]
        D=entries(f@f.swapaxes(-1,-2))
        out=np.zeros((len(f),5))
        activate(D.ctypes.data,len(f),D.shape[1],goal-.15,out.ctypes.data)
        top=max(top,float(out[:,2].max()))
    return top
def contacts(F,U):
    import scipy.sparse as sp
    P=np.zeros((len(F),5))
    for i in range(0,len(F),72):
        f=F[i:i+72]
        D=entries(f@f.swapaxes(-1,-2))
        activate(D.ctypes.data,len(f),D.shape[1],goal-.32,P[i:i+len(f)].ctypes.data)
    idx=np.argsort(-P[:,2])[:500]
    idx=idx[P[idx,2]>goal-.14]
    peak=float(P[:,2].max())
    if not len(idx):return peak,None,None
    D=entries(F[idx]@F[idx].swapaxes(-1,-2))
    s,t,r,gamma=witness(D,P[idx])
    nt=F.shape[2]
    side=t//nt;clock=t%nt
    angles=.5*np.arctan2(r[:,:,1],r[:,:,0])
    q=np.stack([np.cos(angles),np.sin(angles)],axis=-1)
    scaled=np.einsum("irc,icj->irj",q,U[idx])
    world=np.einsum("irc,irca->ira",q,F[idx[:,None],side,clock])
    M=(scaled[:,:,:,None]*world[:,:,None,:])*gamma[:,:,None,None]
    M=M.reshape(len(idx),4,columns*3)
    values=[];row=[];col=[]
    for i in range(4):
        a,b=np.nonzero(M[:,i])
        for shift in range(2):
            k=clock[a,i]//steps+shift
            d=clock[a,i]/steps
            w=1.-np.abs(d-k)
            ok=(k<=70)&(w>0.)
            values.append(w[ok]*M[a[ok],i,b[ok]])
            row.append(a[ok]);col.append(((72*side[a,i]+k)*3*columns+b)[ok])
    matrix=sp.coo_matrix((np.concatenate(values),(np.concatenate(row),np.concatenate(col))),
                          shape=(len(idx),144*3*columns)).tocsr()
    return peak,s*1.e6,matrix

def recover():
    import scipy.sparse as sp
    from scipy.optimize import minimize
    with mp.get_context('fork').Pool(4) as pool:
        data=pool.map(samples,sorted(radial_cells))
    Y,U=[np.concatenate(items) for items in zip(*(row for group in data for row in group))]
    del data
    X=np.zeros((2,72,columns,3),dtype='int64')
    best=float('inf');chosen=X.copy()
    reg=np.ones_like(X,dtype=float)
    reg[:,0]=.45
    reg=reg.ravel()
    logs=[];rhs=[]
    for it in range(14):
        F=evaluate(Y,U,X)
        peak,s,M=contacts(F,U)
        del F
        if peak<best:best=peak;chosen=X.copy()
        report('PRICE',region=region,it=it,peak=peak,best=best,rows=0 if s is None else len(s),
               elapsed=time.monotonic()-start)
        if peak<goal+.014 or M is None or it==13:break
        logs.append(M)
        rhs.append(s-goal-M@(X.ravel()*(1.e6/units)))
        # Penalize positive violations of the accumulated tangent rows
        # and minimize a weighted squared update. The dual is nonnegative.
        A=sp.vstack(logs,format="csr").multiply(reg[None,:]).tocsr()
        b=np.concatenate(rhs)
        eta=.012 if it<6 else .003
        def objective(v):
            y=A.T@v
            return .5*(y@y+eta*(v@v))-b@v,A@y+eta*v-b
        result=minimize(objective,np.zeros(len(b)),jac=True,method='L-BFGS-B',
                       bounds=[(0.,None)]*len(b),options=dict(ftol=2.e-12,maxiter=200))
        z=-reg*(A.T@result.x)
        z=z.reshape(X.shape)
        assert np.max(abs(z[:,71]))==0.
        a=.90 if peak<=best+.03 else .42
        X=np.rint((1.-a)*chosen+a*(units*1.e-6)*z).astype('int64')
        report('STEP',region=region,it=it,weight=a,dual=float(result.fun),terms=len(b),
               top=float(np.max(np.abs(z))),elapsed=time.monotonic()-start)
    return chosen
def endcheck(j,k):
    D=motion_basis(j,k)
    result=zero
    for side in (0,1):
        total=zero
        for axis in range(3):
            Y=[Poly([zero]) for _ in range(6)]
            for col,h in D.items():
                p=plan[side,0,col,axis]
                if p:Y=c.zipadd(Y,[v*(A(int(p))/units) for v in h])
            total+=max(abs(f(c.unit)).upper() for f in Y)**2
        result=max(result,(total.sqrt()*q.scale).upper())
    return result

def work(j):
    a=panel(j);b=panel(239-j)
    out=[]
    for k in radial_cells[j]:
        raw=m.raw(a,b,j,k)
        for level in [75.25,75.5,75.6,75.7,75.75,76.]:
            ok,stats=m.verify(raw,level)
            if ok:break
        z=Counter();bad=[]
        move=max(d.geometry(changed(a,k,j),k,z,bad),d.geometry(changed(b,k,239-j),k,z,bad))
        end=endcheck(j,k)
        if not end<A(".0000001"):bad.append(("end",float(end)))
        report("CELL",end=float(end),j=j,k=k,level=level,ok=ok,tube=z,amplitude=move,issues=len(bad),elapsed=time.monotonic()-start)
        out.append((j,k,level if ok else 1000.,stats,z,move,float(end),bad))
    return out

def execute(nodes):
    global plan
    configure(nodes)
    assert all(k<101 for j,k in active)
    report('REGION',index=region,size=len(nodes),columns=columns,nodes=nodes)
    m.curves=curves
    if columns:
        plan=recover()
    else:plan=np.zeros((2,72,0,3),dtype='int64')
    assert not np.any(plan[:,71])
    records=[(s,t,x.tolist()) for s,group in enumerate(plan) for t,x in enumerate(group) if x.any()]
    raw=json.dumps([nodes,records],separators=(',',':')).encode()
    Path('exterior-vertices-%d.json'%region).write_bytes(raw)
    m.curves=changed
    out=[]
    with mp.get_context('fork').Pool(4) as pool:
        for part in pool.imap_unordered(work,sorted(radial_cells)):out.extend(part)
    assert sorted(r[:2] for r in out)==sorted(active)
    data=json.dumps(sorted(out),sort_keys=True).encode()
    Path('exterior-support-%d.json'%region).write_bytes(data)
    missed=[r[:3] for r in out if r[2]>threshold or r[-1]]
    summary=dict(region=region,end=max(x[6] for x in out),prices=Counter(r[2] for r in out),vertices=len(records),missed=missed,amplitude=max(x[5] for x in out),
           leaves=sum(r[4]['leaves'] for r in out),boxes=sum(r[3]['boxes'] for r in out),
           vertex=hashlib.sha256(raw).hexdigest(),sha256=hashlib.sha256(data).hexdigest())
    report('REGION_DONE',**summary,elapsed=time.monotonic()-start)
    return summary

def main():
    global mesh
    install()
    d.initialize(sys.argv[4]);sharpen()
    mesh=c.cfg['mesh']
    part=int(sys.argv[5])
    regions=components()
    assert 0<=part<workers
    summary=[]
    for i,nodes in enumerate(sorted(regions,key=lambda p:-len(p))):
        if i%workers!=part:continue
        summary.append(execute(nodes))
    data=json.dumps(summary,sort_keys=True).encode()
    Path('exterior-recap-%d.json'%part).write_bytes(data)
    report('DONE',runs=len(summary),missed=[x for rec in summary for x in rec['missed']],
           sha256=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)

workers=4
if __name__=='__main__':main()