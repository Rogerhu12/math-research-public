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




region=int(sys.argv[5])
assert region in (55,97)
steps=20
goal=75.75
units=10**12
if region==55:first,last,firstv,lastv=49,61,73,79
else:first,last,firstv,lastv=92,102,74,80
columns=(last-first-3)*(lastv-firstv-1)*3

def motion_basis(j,k):
    # Cardinal cubics times independently chosen value, slope and
    # second derivative at each interior radial knot.
    x=Poly([A(2*j+1)/2,one/2])
    v=Poly([mesh[k],mesh[k+1]-mesh[k]])
    L=c.cfg['L'];H=2*c.cfg['h']*c.cfg['C']
    def spline(y):
        if y[0]<0:y=-y
        if y[0]<1:return Poly([A(2)/3])-y*y+(y**3)*(one/2)
        if y[0]<2:return (Poly([A(2)])-y)**3*(one/6)
        return Poly([zero])
    out={}
    for r in (k,k+1):
        if not firstv<r<lastv:continue
        delta=mesh[2*k+1-r]-mesh[r]
        y=(v-Poly([mesh[r]]))*(one/delta)
        D=delta*L
        js=( (Poly([one])-10*y**3+15*y**4-6*y**5)*H,
             (y-6*y**3+8*y**4-3*y**5)*D,
             (y**2-3*y**3+3*y**4-y**5)*(D**2/(2*H)) )
        for h,q in enumerate(js):
            b=[sum((q[l] if l<len(q) else zero)*A(c.comb(i,l))/c.comb(5,l)
                   for l in range(i+1)) for i in range(6)]
            for i in range(max(first+2,j-1),min(last-1,j+3)):
                p=spline(x-Poly([A(i)]))
                idx=((i-first-2)*(lastv-firstv-1)+r-firstv-1)*3+h
                assert 0<=idx<columns
                out[idx]=[p*t for t in b]
    return out

def changed(raw,k,j):
    T,aff,cub,B=modified(raw,k,j)
    side=int(j>=120)
    i=239-j if side else j
    if not (firstv<=k<lastv and first<=i<last):return T,aff,cub,B
    h=motion_basis(i,k)
    if side:h={l:[Poly([p[n]*(-1)**n for n in range(len(p))]) for p in row] for l,row in h.items()}
    for t in range(1,71):
        x=plan[side,t]
        if not x.any():continue
        for axis in range(3):
            y=[Poly([zero]) for _ in range(6)]
            active=False
            for l,p in h.items():
                r=x[l,axis]
                if r:
                    active=True
                    y=c.zipadd(y,[f*(A(int(r))/units) for f in p])
            if not active:continue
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
    for k in range(firstv,lastv):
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
            if len(selected)>=36 or p[row]<=0.:break
            if all(abs(u[row]-u[s])>.21 or abs(v[row]-v[s])>.03 for s in selected):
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
    field=(U@X.transpose(2,0,1,3).reshape(columns,-1)).reshape(len(Y),2,2,72,3)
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
def fit(F,U,iteration):
    C=np.concatenate([np.column_stack((p,M.reshape(len(p),4))) for p,M in
        [targets(F[i:i+64]) for i in range(0,len(F),64)]])
    price=C[:,0]
    keep=np.where(price>goal-.18)[0]
    H=C[keep,1:].reshape(len(keep),2,2)
    X=np.zeros((2,72,columns,3))
    for side in (0,1):
        f=F[keep,side]
        G=(f@f.swapaxes(-1,-2)-np.eye(2))*1.e6-H[:,None]
        r=.5*(G[...,0,0]+G[...,1,1])
        a=.5*(G[...,0,0]-G[...,1,1])
        local=abs(r)+np.hypot(a,G[...,0,1])
        high=(local[:,1:-1]>=local[:,:-2])&(local[:,1:-1]>=local[:,2:])
        ii,tick=np.where(high&(local[:,1:-1]>price[keep,None]-.21))
        tick=tick+1
        if not len(ii):continue
        indices=np.argsort(-local[ii,tick])[:550]
        ii,tick=ii[indices],tick[indices]
        W=np.maximum(0.,1.-np.abs(np.arange(72)[None,:]-tick[:,None]/steps))
        W[:,[0,71]]=0.
        Y=f[ii,tick]
        A=U[keep[ii]]
        # Recover the full symmetric increment in the three-component
        # orthonormal coordinates, including both off-diagonal copies.
        M=-G[ii,tick]
        R=np.einsum('mib,mja->mijba',A,Y)
        R+=R.swapaxes(1,2).copy()
        R=np.stack((R[:,0,0],R[:,1,1],np.sqrt(2.)*R[:,0,1]),axis=1)
        M=np.stack((M[:,0,0],M[:,1,1],np.sqrt(2.)*M[:,0,1]),axis=1)
        scale=np.clip((price[keep[ii]]-goal+.085)/75.,.0001,.0095)
        y=(M*scale[:,None]).ravel()
        R=R.reshape(len(ii)*3,-1)
        # Form the dual matrix by a product of temporal and spatial kernels.
        K=R@R.T
        K*=np.repeat(np.repeat(W@W.T,3,axis=0),3,axis=1)
        z=np.linalg.solve(K+.0008*np.eye(len(y)),y)
        x=W.T@(R*z[:,None]).reshape(len(ii),3,-1).sum(axis=1)
        X[side]=x.reshape(72,columns,3)
        report('FIT',it=iteration,side=side,price=float(price.max()),labels=len(keep),rows=len(ii),
               rms=float(np.linalg.norm(y-K@z)),norm=float(np.linalg.norm(x)),elapsed=time.monotonic()-start)
    return X

def recover():
    with mp.get_context('fork').Pool(4) as pool:
        data=pool.map(samples,range(first,last))
    Y,U=[np.concatenate(items) for items in zip(*(row for group in data for row in group))]
    del data
    X=np.zeros((2,72,columns,3),dtype='int64')
    top=score(Y)
    for it in range(7):
        if top<goal-.032:break
        S=fit(evaluate(Y,U,X),U,it)
        best=top;out=None
        for step in (1.,.67,1.4,.42,.25,1.9,.1):
            A=X+np.rint(S*(step*units*1.e-6)).astype('int64')
            cost=score(evaluate(Y,U,A))
            report('PROBE',it=it,step=step,price=cost,elapsed=time.monotonic()-start)
            if cost<best:best=cost;out=A
            if cost<goal-.032:break
        if out is None:break
        X=out;top=best
        report('SELECT',it=it,price=top,elapsed=time.monotonic()-start)
    return X

def work(j):
    a=panel(j);b=panel(239-j)
    out=[]
    for k in range(firstv,lastv):
        raw=m.raw(a,b,j,k)
        for level in [75.75,75.85,75.95,76.,76.05,76.1,76.2,76.3,76.4]:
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
    if region==97:
        ctr,width,kl,ka,kb,kr=97,3,74,76,78,80
        center=A('.28435')
    else:
        ctr,width,kl,ka,kb,kr=55,4,73,76,77,79
        center=A('.275425')
    left,right=ctr-width-2,ctr+width+2
    assert (left,right,kl,kr)==(first,last,firstv,lastv)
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
    assert sorted(r[:2] for r in out)==[(j,k) for j in range(first,last) for k in range(firstv,lastv)]
    data=json.dumps(sorted(out),sort_keys=True).encode()
    Path('strain-support-%d.json'%region).write_bytes(data)
    missed=[r[:3] for r in out if r[2]>goal or r[-1]]
    report('DONE',region=region,vertices=len(records),missed=missed,amplitude=max(x[5] for x in out),
           leaves=sum(r[4]['leaves'] for r in out),boxes=sum(r[3]['boxes'] for r in out),
           vertex=hashlib.sha256(raw).hexdigest(),sha256=hashlib.sha256(data).hexdigest(),
           elapsed=time.monotonic()-start)
if __name__=='__main__':main()