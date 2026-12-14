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

def values(j):
    a,b=panel(j),panel(239-j);k=76
    Z=prepare_base(a,b,j,k)
    lo=float(mesh[k]);hi=float(mesh[k+1])
    grid_x=26;grid_y=72
    u,v=np.meshgrid(np.linspace(-1.,1.,grid_x+1),np.linspace(0.,1.,grid_y+1))
    u=u.ravel();v=v.ravel()
    top=-1.;best=None
    for p in range(0,len(u),48):
        Y,B=sample_rows(Z,u[p:p+48],v[p:p+48],steps)
        H=np.linalg.inv(np.linalg.cholesky(B@B.transpose(0,2,1)))
        F=H[:,None,None]@Y
        G=F@F.swapaxes(-1,-2)
        r=G[...,0,0]-1.;s=G[...,1,1]-1.;m=len(Y)
        V=np.ascontiguousarray(np.stack([.5*(r+s),.5*(r-s),G[...,0,1]],axis=-1).reshape(m,-1,3)*1.e6)
        out=np.zeros((m,5))
        activate(V.ctypes.data,m,V.shape[1],max(70.,top-.005),out.ctypes.data)
        i=out[:,2].argmax()
        if out[i,2]<=top:continue
        top=float(out[i,2]);cc,times,rays,w=witness(V[[i]],out[[i]])
        nt=71*steps+1
        indices=[(int(key//nt),round(float((key%nt)/steps),5),round(float(val),6))
                 for key,val in zip(times[0],w[0]) if val]
        best=(j+.5*(1.+float(u[p+i])),lo+(hi-lo)*float(v[p+i]),float(cc[0]*1.e6),indices)
    report("PEAK",j=j,price=top,at=best,turn=steps,elapsed=time.monotonic()-start)
    return best

def check(item):
    global center,ctr,width,left,right,kl,ka,kb,kr,knots,X
    ctr,width,kl,ka,kb,kr,vs,js=item
    if ctr:
        chosen=json.loads(Path('chosen-%d.json'%ctr).read_text())
        knots,X=zip(*chosen)
        X=np.array(X,dtype='int64')
        assert len(X)==len(set(tuple(u) for u in knots)) and X.shape[1:]==(2,3)
        center=A(vs)
        left,right=ctr-width-2,ctr+width+2
        m.curves=modified
    else:m.curves=curves
    out=[]
    for j,k in js:
        a,b=panel(j),panel(239-j)
        U=m.raw(a,b,j,k)
        if j==111 and k==76:values(j)
        tests=[]
        for level in (76.,76.1,76.2,76.3,76.35,76.4,76.45,76.5,76.6,76.65,76.7,76.8,76.9,77):
            ok,stats=m.verify(U,level)
            tests.append([level,ok,stats])
            if ok:break
        out.append((j,k,tests))
        report("CELL",ctr=ctr,j=j,k=k,level=level,ok=ok,stats=stats,elapsed=time.monotonic()-start)
    return out

def main():
    global mesh,steps
    steps=40
    install()
    d.initialize(sys.argv[4])
    sharpen()
    import inspect
    exec(inspect.getsource(m.verify).replace('if depth==3','if depth==4'),vars(m))
    mesh=c.cfg["mesh"]
    tasks=[
        (0,0,0,0,0,0,'0',[(110,58),(119,66)]),
        (55,4,73,76,77,79,'.275425',[(52,74),(50,75),(59,76)]),
        (97,3,74,76,78,80,'.28435',[(95,76),(96,76),(97,76)]),
        (111,4,73,76,77,79,'.27443',[(107,74),(108,74),(109,74),(110,74),(111,74),(112,74),(111,76),(110,76),(112,76)])
    ]
    work=[(*task[:-1],[pt]) for task in tasks for pt in task[-1]]
    work.sort(key=lambda a:a[-1][0]!=(111,76))
    rows=[]
    with mp.get_context("fork").Pool(4) as pool:
        for result in pool.imap_unordered(check,work):rows.extend(result)
    assert len(rows)==len(work)
    data=json.dumps(sorted(rows),sort_keys=True).encode()
    Path("support.json").write_bytes(data)
    report("DONE",count=len(rows),failed=sum(not z[-1][1] for j,k,z in rows),
        sha=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
