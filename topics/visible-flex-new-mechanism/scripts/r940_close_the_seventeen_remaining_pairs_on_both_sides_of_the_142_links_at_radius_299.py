"""Restore the complete 1731 pair physical change. Use compact Cartesian
jets on the remaining seventeen pairs with a two-panel collar. The peak
search is diagnostic. The independent interval checks test all times.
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


powers=[1,0,2,3,1,0,1,2]
crossed=[0,1,0,0,1,2,2,1]
fields=len(powers)

def angular(j,r):
    h=Poly([A(2*j+1)/2,one/2])
    # A three-cell angular gap has no nonzero C^2 compact cubic.
    # Use the two quintic Hermite spans with common inner 2-jet.
    if ctr==103:
        delta=-1 if j<103 else 2
        y=(h-Poly([A(103)]))*(one/delta)
        if crossed[r]==0:return Poly([one])-10*y**3+15*y**4-6*y**5
        divisor=150 if not powers[r] else 2
        if crossed[r]==1:return (y-6*y**3+8*y**4-3*y**5)*(A(delta)/divisor)
        return (y**2-3*y**3+3*y**4-y**5)*(A(delta*delta)/(2*divisor))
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

def quintic(y,d):
    return (Poly([one])-10*y**3+15*y**4-6*y**5,
            (y-6*y**3+8*y**4-3*y**5)*d,
            (y**2-3*y**3+3*y**4-y**5)*(d*d/2))
def joined(j,k):
    # Independent two-jets at every interior corner, including
    # the formerly clamped angular boundary x=61.
    x=Poly([A(2*j+1)/2,one/2])
    v=Poly([mesh[k],mesh[k+1]-mesh[k]])
    L=c.cfg['L'];H=2*c.cfg['h']*c.cfg['C']
    out={}
    for r in (k,k+1):
        if not firstv<r<lastv:continue
        delta=mesh[2*k+1-r]-mesh[r]
        y=(v-Poly([mesh[r]]))*(one/delta)
        radial=[]
        for q in quintic(y,delta*L/H):
            radial.append([H*sum((q[l] if l<len(q) else zero)*A(c.comb(i,l))/c.comb(5,l)
                      for l in range(i+1)) for i in range(6)])
        for i in (j,j+1):
            if not first<i<last:continue
            d=A(2*j+1-2*i)
            for a,p in enumerate(quintic((x-Poly([A(i)]))*d,d)):
                for b,w in enumerate(radial):
                    idx=9*((i-first-1)*(lastv-firstv-1)+r-firstv-1)+3*a+b
                    assert 0<=idx<seedcolumns
                    out[idx]=[p*t for t in w]
    return out
def separate(j,k):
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
                assert 0<=idx<seedcolumns
                out[idx]=[p*t for t in b]
    return out


# The original seven changes, two additional regions and later seven.
cfg={
    55:(4,73,76,77,79,'.275425'),
    97:(3,74,76,78,80,'.28435'),
    110:(2,56,58,59,61,None),
    36:(2,53,55,56,58,'.1549625'),
    65:(2,56,58,59,61,'.17225'),
    73:(2,64,66,67,69,'.21202'),
    60:(2,40,42,44,46,'.097'),
    120:(2,64,66,67,69,None),
    16:(2,59,61,62,64,None),
    44:(2,58,60,61,63,None),
    49:(2,30,32,33,35,None),
    66:(3,74,76,77,79,None),
    103:(2,74,76,77,79,None),
    104:(2,69,71,72,73,None),
    117:(1,59,61,62,64,None),
    111:(4,73,76,77,79,None)}
# Additional field 55 denotes the entire joined old 55/66 rectangle.
added={55:(49,71,73,79),36:(32,40,53,58),97:(92,102,74,80),110:(106,114,56,61)}

def records(tag,index,n):
    data=json.loads(Path('%s-%d.json'%(tag,index)).read_text())
    if tag=='chosen':data=[(s,t,x) for (s,t),x in data]
    rows=[]
    for s,t,x in data:
        a=np.asarray(x,dtype='int64')
        if tag=='chosen' and index in [36,60,65,73]:
            assert a.shape==(2,3)
            a=np.pad(a,((0,6),(0,0)))
        assert a.shape==(n,3) and 0<=t<=70 and s in (0,1)
        rows.append((s,t,[(i,y) for i,y in enumerate(a) if y.any()]))
    assert len(rows)==len(set((s,t) for s,t,_ in rows))
    return rows

def initialize():
    global mesh,seed,upgrade,was,isnew,support
    mesh=c.cfg['mesh']
    seed={};upgrade={};was={};isnew={}
    for i,(w,l,a,b,r,v) in cfg.items():
        left,right=(102,105) if i==103 else (i-w-2,min(120,i+w+2))
        for j in range(left,right):
            for k in range(l,r):
                assert (j,k) not in was
                was[j,k]=i
        seed[i]=records('chosen',i,8)
    assert len(was)==679
    for i,(a,b,l,r) in added.items():
        for j in range(a,b):
            for k in range(l,r):
                assert (j,k) not in isnew
                isnew[j,k]=i
        n=9*(b-a-1)*(r-l-1) if i==55 else 3*(b-a-3)*(r-l-1)
        upgrade[i]=records('strain-vertices',i,n)
    support=set(was)|set(isnew)
    assert support-set(was)=={(j,73) for j in range(61,71)}
    assert len(support)==689

def original(raw,k,j):
    global ctr,width,kl,ka,kb,kr,center,first,last,firstv,lastv,seedcolumns
    T,aff,cub,B=curves(raw,k,j)
    side=int(j>=120)
    i=239-j if side else j
    def add(named,h,units):
        for s,t,row in named:
            if side!=s:continue
            for axis in range(3):
                y=[Poly([zero]) for _ in range(6)];flag=False
                for index,x in row:
                    if not x[axis] or index not in h:continue
                    u=A(int(x[axis]))/units
                    y=c.zipadd(y,[p*u for p in h[index]]);flag=True
                if not flag:continue
                B[t][axis]=c.zipadd(B[t][axis],y)
                if t<=43:aff[t][axis]=c.zipadd(aff[t][axis],y)
                for link in (t-1,t):
                    if link<43:continue
                    for v in range(4):
                        z=A(v if link==t-1 else 3-v)/3
                        E=cub[link-43][v]
                        E[axis]=c.zipadd(E[axis],[f*z for f in y])
    if (i,k) in was:
        ctr=was[i,k]
        width,kl,ka,kb,kr,mid=cfg[ctr]
        center=(mesh[ka]+mesh[kb])/2 if mid is None else A(mid)
        add(seed[ctr],dict(enumerate(field(i,k,side))),10**10)
    if (i,k) in isnew:
        name=isnew[i,k]
        first,last,firstv,lastv=added[name]
        seedcolumns=9*(last-first-1)*(lastv-firstv-1) if name==55 else 3*(last-first-3)*(lastv-firstv-1)
        h=joined(i,k) if name==55 else separate(i,k)
        if side:h={l:[Poly([p[n]*(-1)**n for n in range(len(p))]) for p in row] for l,row in h.items()}
        add(upgrade[name],h,10**12)
    return T,aff,cub,B


units=10**12
previous_fields={}
additional=set()
def components():
    for tag,count_expected,parts in [('old',1034,4),('inside',195,3),('outside',118,2),('extra',60,2)]:
        seen=set()
        for part in range(parts):
            recap=json.loads(Path('%s/global-recap-%d.json'%(tag,part)).read_text())
            for row in recap:
                idx=row['region']
                raw=Path('%s/global-vertices-%d.json'%(tag,idx)).read_bytes()
                assert hashlib.sha256(raw).hexdigest()==row['vertex']
                nodes,items=json.loads(raw)
                configure(nodes)
                assert region==idx
                z=np.zeros((2,72,columns,3),dtype='int64')
                for s,t,x in items:
                    assert s in (0,1) and t<71 and not z[s,t].any()
                    z[s,t]=x
                bind,parity=restrictions()
                assert np.array_equal(z.ravel(),z.ravel()[bind]*parity)
                for key in active:
                    assert key not in seen
                    seen.add(key)
                    if tag=='outside':assert key not in inside
                    previous_fields.setdefault(key,[]).append((z,indices,active))
        if tag=='inside':inside=seen
        if tag=='extra':additional.update(seen)
        assert len(seen)==count_expected
        report('RESTORED',layer=tag,count=len(seen))
    nodes,items=json.loads(Path("global-focus.json").read_text())
    configure(nodes)
    assert active=={(j,k) for j in range(3,6) for k in range(18,22)}
    z=np.zeros((2,72,columns,3),dtype="int64")
    for side,t,x in items:
        assert side==0 and 0<t<71 and not z[side,t].any()
        z[side,t]=x
    for key in active:
        assert key not in previous_fields and key not in support
        previous_fields[key]=[(z,indices,active)]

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
        if j==0:bounds.add((0,0,k+1))
        if j==119:bounds.add((0,120,k+1))
        if (j+1,k) in active and (j+1,k+1) in active:
            bounds.add((0,j+1,k+1))
    indices={v:i for i,v in enumerate(sorted(bounds))}
    columns=9*len(indices)
    j,k=min(active);region=102*j+k

def motion_basis(j,k,table=None):
    if table is None:table=indices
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
            if key not in table:continue
            mode,i,_=key
            if not mode:
                d=A(2*j+1-2*i)
                basis=quintic((x-Poly([A(i)]))*d,d)
            else:
                bump=(Poly([one])-z*z)**3*A('.12')
                basis=(bump,bump*z,bump*z*z)
            for a,p in enumerate(basis):
                for b,w in enumerate(radial):
                    idx=9*table[key]+3*a+b
                    out[idx]=[p*t for t in w]
    return out
def position(raw,k,j):
    F=original(raw,k,j)
    for item in previous_fields.get((min(j,239-j),k),[]):F=apply(F,k,j,*item)
    return F
def apply(F,k,j,plan,table,active):
    T,aff,cub,B=F
    side=int(j>=120)
    i=239-j if side else j
    if (i,k) not in active:return T,aff,cub,B
    h=motion_basis(i,k,table)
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

def restrictions():
    # At a true material mirror the odd component has zero even
    # jets. At the middle line there is a single physical jet.
    # Side 1 uses the opposite angular parameter.
    shape=(2,72,columns,3)
    ids=np.arange(np.prod(shape)).reshape(shape)
    sign=np.ones(shape)
    for (mode,j,r),col in indices.items():
        if mode or j not in (0,120):continue
        for a in range(3):
            span=slice(9*col+3*a,9*col+3*(a+1))
            if j==120:
                ids[1,:,span,:]=ids[0,:,span,:]
                sign[1,:,span,:]=(-1.)**a
            else:
                for side in range(2):
                    for axis in range(3):
                        if (axis==1-side)!=(a%2==1):
                            sign[side,:,span,axis]=0.
    return ids.ravel(),sign.ravel()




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
    cpp=ns['code'].split('extern "C" void score')[0]+replacement
    Path("proposal.cpp").write_text(cpp)
    subprocess.run(["g++","-O3","-std=c++17","-shared","-fPIC","-ffp-contract=off",
                    "proposal.cpp","-o","proposal.so"],check=True)
    activate=ctypes.CDLL("./proposal.so").score
    activate.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_double,ctypes.c_void_p]
    activate.restype=None

    witness=ns['witness']





replacement=r"""
double separate_material(const F* a,int n,double q,P z,int& im,int& ip){
 double ap=1.+q*1.e-6,am=1.-q*1.e-6;
 double u=-1.e15,w=-1.e15;
 for(int k=0;k<n;k++){
   auto r=a[k];
   P v={z.x-r.x/ap,z.y-r.y/ap},b={z.x-r.x/am,z.y-r.y/am};
   double g=std::sqrt(dot(v,v)),h=std::sqrt(dot(b,b));
   double i=(r.a-q)/ap+g,j=(-r.a-q)/am+h;
   if(i>u){u=i;ip=k;}
   if(j>w){w=j;im=k;}
 }
 return u+w;
}
// Solve the proposal on a few time rows and separate against all others.
// Rounded positions are always checked again by the full interval method.
extern "C" void score(const F* x,int rows,int n,double threshold,double* values){
 for(int j=0;j<rows;j++){
  const F* a=x+j*n;
  double* v=values+5*j;
  double upper=-1.e10,lower=1.e10;
  for(int i=0;i<n;i++){
   double r=std::sqrt(a[i].x*a[i].x+a[i].y*a[i].y);
   upper=std::max(upper,a[i].a+r);lower=std::min(lower,a[i].a-r);
  }
  double bound=(upper-lower)/(2.+1.e-6*(upper+lower));
  v[0]=std::max(upper,-lower);v[1]=bound;v[2]=v[3]=v[4]=0.;
  if(bound<=threshold)continue;
  F pool[56];int size=0;
  P z={0.,0.};
  double high=threshold;
  for(int it=0;it<25;it++){
   int k=0,l=0;
   if(separate_material(a,n,high,z,k,l)<=5.e-8)break;
   pool[size++]=a[k];pool[size++]=a[l];
   if(feasible(pool,size,high,z))continue;
   double lo=high;high=bound;z={0.,0.};
   for(int i=0;i<28&&high-lo>2.e-6;i++){
    double f=.5*(lo+high);
    if(feasible(pool,size,f,z))high=f;
    else lo=f;
   }
  }
  if(high>threshold){v[2]=high;v[3]=z.x;v[4]=z.y;}
 }
}
"""
steps=48
threshold=74.75
goal=74.59
def needed():
    global allprices,focus
    allprices={}
    for part in range(3):
        rows=json.loads(Path('base/global-prices-%d.json'%part).read_text())
        for j,k,price,source,stats in rows:
            assert (j,k) not in allprices and 0<=j<120 and 0<=k<102 and j%3==part
            allprices[j,k]=price
    assert len(allprices)==12240
    layers=[('complete',0),('complete',1),('complete',2),('retry',0),('early',0)]
    seen=set()
    for tag,part in layers:
        dir=Path(tag)
        recap=json.loads((dir/('global-recap-%d.json'%part)).read_bytes())
        for row in recap:
            i=row['region']
            if (tag=='complete' and i in (1430,8213)) or (tag=='retry' and i!=8213) or (tag=='early' and i!=1430):continue
            data=(dir/('global-vertices-%d.json'%i)).read_bytes()
            assert hashlib.sha256(data).hexdigest()==row['vertex']
            nodes,recs=json.loads(data)
            configure(nodes)
            assert region==i
            z=np.zeros((2,72,columns,3),dtype='int64')
            for side,t,v in recs:
                assert side in (0,1) and 0<=t<71 and not z[side,t].any()
                z[side,t]=v
            source,parity=restrictions()
            assert np.array_equal(z.ravel(),z.ravel()[source]*parity)
            data=(dir/('global-support-%d.json'%i)).read_bytes()
            assert hashlib.sha256(data).hexdigest()==row['sha256']
            details=json.loads(data)
            assert {(j,k) for j,k,*_ in details}==active
            assert not active.intersection(seen)
            seen.update(active)
            for j,k,level,stats,geo,travel,end,bad in details:
                assert not bad and level<=75.
                allprices[j,k]=level
                previous_fields.setdefault((j,k),[]).append((z,indices,active))
    assert len(seen)==1731
    report('RESTORED',layer='full1731',count=len(seen),distribution=Counter(allprices.values()))
    focus={pair for pair,v in allprices.items() if v>threshold}
    assert len(focus)==17
    report('SPOTS',focus=sorted(focus))
    U={(j+x,k+y) for j,k in focus for x in range(-2,3) for y in range(-2,3)
        if 0<=j+x<120 and 0<k+y<101}
    blocks=[]
    while U:
        start=min(U);current={start};U.remove(start)
        agenda=[start]
        while agenda:
            j,k=agenda.pop()
            for p in ((j,k-1),(j,k+1),(j-1,k),(j+1,k)):
                if p in U:
                    U.remove(p)
                    agenda.append(p)
                    current.add(p)
        blocks.append(sorted(current))
    assert focus<={x for a in blocks for x in a}
    blocks.sort(key=lambda p:-len(p))
    totals=[0]*workers
    assignments=[[] for i in totals]
    for group in blocks:
        j=int(np.argmin(totals))
        assignments[j].append(group)
        totals[j]+=len(group)
    report('PARTS',regions=len(blocks),size=sum(totals),peaks=len(focus),
           largest=[len(v) for v in blocks[:15]],totals=totals)
    return assignments

def changed(raw,k,j):
    return apply(position(raw,k,j),k,j,plan,indices,active)

def derivatives(j,k,u,v):
    # The two-jet columns already contain the correct radial factors.
    # Evaluate in two small rectangular matrix products per derivative.
    h=motion_basis(j,k)
    U=np.zeros((len(u),2,columns))
    for idx,f in h.items():
        f1=c.grad(f,(mesh[k+1]-mesh[k])*c.cfg['L'])
        f2=[p.derivative()*(one/(c.cfg['h']*c.cfg['C'])) for p in f]
        for i,w in enumerate([f1,f2]):
            g=bernweights(len(w)-1,v)
            n=max(1,max(map(len,w)))
            P=np.array([[float(p[t].mid()) if t<len(p) else 0. for t in range(n)] for p in w])
            U[:,i,idx]=np.sum((g@P)*u[:,None]**np.arange(n),axis=1)
    return U
def entries(G):
    r=G[...,0,0]-1.;s=G[...,1,1]-1.
    return np.ascontiguousarray(np.stack([.5*(r+s),.5*(r-s),G[...,0,1]],axis=-1).reshape(len(G),-1,3)*1.e6)

def packed(F):
    # The time grid is used only while finding integer corrections.
    # Keep the coarse endpoints and two distinct interior values on
    # each cubic. Nothing from this search replaces exact verification.
    ids=np.r_[np.arange(72)*steps,steps*np.arange(43,71)+steps//4,
              steps*np.arange(43,71)+3*steps//4]
    return F[:,:,ids,:,:].copy()

def expanded(Y):
    t=np.arange(steps)/steps
    old=Y[:,:,:44]
    affine=old[:,:,:-1,None,:,:]*(1.-t[None,None,None,:,None,None])+old[:,:,1:,None,:,:]*t[None,None,None,:,None,None]
    U=bernweights(3,t)@np.linalg.inv(bernweights(3,np.array([0.,.25,.75,1.])))
    sampled=np.stack([Y[:,:,43:71],Y[:,:,72:100],Y[:,:,100:128],Y[:,:,44:72]],axis=3)
    cub=np.einsum('qi,mhrivc->mhrqvc',U,sampled)
    return np.concatenate([affine.reshape(len(Y),2,-1,2,3),
        cub.reshape(len(Y),2,-1,2,3),Y[:,:,71:72]],axis=2)

def compute(Z,u,v,n):
    G,B=sample_rows(Z,u,v,n)
    R=np.linalg.inv(np.linalg.cholesky(B@B.transpose(0,2,1)))
    return R[:,None,None]@G,R

def samples(j):
    import scipy.sparse as sp
    a,b=panel(j),panel(239-j)
    sub=[]
    for k in radial_cells[j]:
        z=prepare_base(a,b,j,k)
        at=allprices[j,k]
        nx,nr=(33,129) if at>threshold else (17,65) if at>=74.5 else (9,33)
        u,v=np.meshgrid(np.linspace(-1.,1.,nx),np.linspace(0.,1.,nr))
        u=u.ravel();v=v.ravel()
        p=np.zeros(len(u))
        for l in range(0,len(u),128):
            sl=slice(l,l+128)
            F,R=compute(z,u[sl],v[sl],24)
            D=entries(F@F.swapaxes(-1,-2))
            out=np.zeros((len(F),5))
            activate(D.ctypes.data,len(F),D.shape[1],goal-.45,out.ctypes.data)
            p[sl]=out[:,2]
        selected=[]
        for row in np.argsort(-p):
            if len(selected)>=96 or p[row]<=goal-.40:break
            if all(abs(u[row]-u[s])>.081 or abs(v[row]-v[s])>.021 for s in selected):
                selected.append(row)
        selected=sorted(set(selected).union((np.arange(0,nr,(nr-1)//8)[:,None]*nx+
                    np.array([0,(nx-1)//2,nx-1])).ravel()))
        U=derivatives(j,k,u[selected],v[selected])
        F,R=compute(z,u[selected],v[selected],steps)
        thin=packed(F)
        assert np.max(abs(expanded(thin[:1])-F[:1]))<1.e-10
        sub.append((thin,sp.csr_matrix((R@U).reshape(-1,columns))))
        i=p.argmax()
        if p[i]>threshold:report('CANDIDATE',j=j,k=k,price=float(p[i]),x=float(u[i]),v=float(v[i]),elapsed=time.monotonic()-start)
    return sub
def evaluate(Y,U,X):
    # Interpolate the product of the spatial derivative matrix and
    # the actual update, keeping a sparse time dependence.
    import scipy.sparse as sp
    Z=U
    field=(Z@X).reshape(len(Y),2,2,72,3)
    field=field.transpose(0,2,3,1,4)/units
    out=expanded(Y)
    for i in range(steps):
        out[:,:,i:71*steps:steps]+=field[:,:,:-1]*(1.-i/steps)+field[:,:,1:]* (i/steps)
    return out
def contact_rows(idx,F,U,P):
    import scipy.sparse as sp
    D=entries(F[idx]@F[idx].swapaxes(-1,-2))
    s,t,r,gamma=witness(D,P[idx])
    nt=F.shape[2]
    side=t//nt;clock=t%nt
    angles=.5*np.arctan2(r[:,:,1],r[:,:,0])
    q=np.stack([np.cos(angles),np.sin(angles)],axis=-1)

    world=np.einsum("irc,irca->ira",q,F[idx[:,None],side,clock])
    X,Z=U[2*idx],U[2*idx+1]
    values=[];row=[];col=[]
    for i in range(4):
        J=(X.multiply(q[:,i,0,None])+Z.multiply(q[:,i,1,None])).tocoo()
        a,b=J.row,J.col
        W=J.data[:,None]*gamma[a,i,None]*world[a,i,:]
        for shift in range(2):
            k=clock[a,i]//steps+shift
            d=clock[a,i]/steps
            w=1.-np.abs(d-k)
            ok=(k<=70)&(w>0.)
            values.append((w[ok,None]*W[ok]).ravel())
            row.append(np.repeat(a[ok],3))
            col.append((((72*side[a,i]+k)*columns+b)[ok,None]*3+np.arange(3)).ravel())
    matrix=sp.coo_matrix((np.concatenate(values),(np.concatenate(row),np.concatenate(col))),
                          shape=(len(idx),144*3*columns)).tocsr()
    matrix.eliminate_zeros()
    return s*1.e6,matrix

def contacts(Y,U,X):
    import scipy.sparse as sp
    X=X.transpose(2,0,1,3).reshape(columns,-1).astype(float)
    P=np.zeros((len(Y),5))
    for i in range(0,len(Y),96):
        f=evaluate(Y[i:i+96],U[2*i:2*i+192],X)
        D=entries(f@f.swapaxes(-1,-2))
        activate(D.ctypes.data,len(f),D.shape[1],goal-.32,P[i:i+len(f)].ctypes.data)
    idx=np.argsort(-P[:,2])[:1200]
    idx=idx[P[idx,2]>goal-.14]
    peak=float(P[:,2].max())
    if not len(idx):return peak,None,None
    pieces=[]
    for i in range(0,len(idx),100):
        a=idx[i:i+100]
        V=U[(2*a[:,None]+np.arange(2)).ravel()]
        F=evaluate(Y[a],V,X)
        pieces.append(contact_rows(np.arange(len(a)),F,V,P[a]))
    return peak,np.concatenate([p[0] for p in pieces]),sp.vstack([p[1] for p in pieces],format='csr')

def tie(M,index,sign):
    import scipy.sparse as sp
    B=M.tocoo()
    out=sp.coo_matrix((B.data*sign[B.col],(B.row,index[B.col])),shape=B.shape).tocsr()
    out.eliminate_zeros()
    return out

def recover():
    import scipy.sparse as sp
    from scipy.optimize import minimize
    with mp.get_context('fork').Pool(4) as pool:
        data=pool.map(samples,sorted(radial_cells))
    parts=[row for group in data for row in group]
    Y=np.concatenate([row[0] for row in parts])
    U=sp.vstack([row[1] for row in parts],format='csr')
    del data,parts
    X=np.zeros((2,72,columns,3),dtype='int64')
    best=float('inf');chosen=X.copy()
    reg=np.ones_like(X,dtype=float)
    for j in range(9):
        a,b=divmod(j,3)
        reg[:,:,j::9]=2.8**a*2.6**b
    reg[:,0]*=.67
    reg=reg.ravel()
    source,parity=restrictions()
    logs=[];rhs=[]
    dual=np.empty(0)
    for it in range(11):
        peak,s,M=contacts(Y,U,X)
        if peak<best:best=peak;chosen=X.copy()
        report('PRICE',region=region,it=it,peak=peak,best=best,rows=0 if s is None else len(s),
               elapsed=time.monotonic()-start)
        if peak<goal+.010 or M is None or it==10:break
        logs.append(tie(M,source,parity))
        rhs.append(s-M@(X.ravel()*(1.e6/units)))
        # Penalize positive violations of the accumulated tangent rows
        # and minimize a weighted squared update. The dual is nonnegative.
        A=sp.vstack(logs,format="csr")
        A.data*=reg[A.indices]
        mask=np.zeros(A.shape[1],dtype=bool)
        mask[A.indices]=True
        ids=np.flatnonzero(mask)
        inv=np.zeros(A.shape[1],dtype=np.int32)
        inv[ids]=np.arange(len(ids))
        reverse=inv[A.indices]
        B=sp.csr_matrix((A.data,reverse,A.indptr),shape=(A.shape[0],len(ids)))
        stage=max(goal,threshold+.001-.045*it)
        b=np.concatenate(rhs)-stage
        eta=.015 if it<5 else .003 if it<12 else .00067 if it<18 else .00014
        def objective(v):
            y=B.T@v
            return .5*(y@y+eta*(v@v))-b@v,B@y+eta*v-b
        result=minimize(objective,np.pad(dual,(0,len(b)-len(dual))),jac=True,method='L-BFGS-B',
                       bounds=[(0.,None)]*len(b),options=dict(ftol=2.e-12,maxiter=150))
        dual=result.x
        z=-reg*(A.T@result.x)
        z=(z[source]*parity).reshape(X.shape)
        assert np.max(abs(z[:,71]))==0.
        a=.77 if peak<=best+.03 else .40
        X=np.rint((1.-a)*chosen+a*(units*1.e-6)*z).astype('int64')
        report('STEP',region=region,it=it,weight=a,dual=float(result.fun),terms=len(b),free=len(ids),
               top=float(np.max(np.abs(z))),elapsed=time.monotonic()-start)
    assert (chosen.ravel()==chosen.ravel()[source]*parity).all()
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
        level=threshold
        ok,stats=m.verify(raw,level)
        if not ok:
            for level in (74.9,75.,75.25,75.5,76.):
                if level<=threshold:continue
                ok,stats=m.verify(raw,level)
                if ok:break
        else:
            lower,detail=m.verify(raw,74.5)
            if lower:level=74.5;stats=detail
        z=Counter();bad=[]
        g.radius=c.native_data([A(".299")])
        move=max(d.geometry(changed(a,k,j),k,z,bad),d.geometry(changed(b,k,239-j),k,z,bad))
        end=endcheck(j,k)
        if not end<A(".000001"):bad.append(("end",float(end)))
        if level>threshold or bad:report("CELL",end=float(end),j=j,k=k,level=level,ok=ok,tube=z,amplitude=move,issues=len(bad),elapsed=time.monotonic()-start)
        out.append((j,k,level if ok else 1000.,stats,z,move,float(end),bad))
    return out

def execute(nodes):
    global plan
    configure(nodes)
    assert all(0<k<101 for j,k in active)
    report('REGION',index=region,size=len(nodes),columns=columns,hot=len(set(nodes)&focus))
    m.curves=position
    if columns:
        plan=recover()
    else:plan=np.zeros((2,72,0,3),dtype='int64')
    assert not np.any(plan[:,71])
    records=[(s,t,x.tolist()) for s,group in enumerate(plan) for t,x in enumerate(group) if x.any()]
    raw=json.dumps([nodes,records],separators=(',',':')).encode()
    Path('global-vertices-%d.json'%region).write_bytes(raw)
    m.curves=changed
    out=[]
    with mp.get_context('fork').Pool(4) as pool:
        for part in pool.imap_unordered(work,sorted(radial_cells)):out.extend(part)
    assert sorted(r[:2] for r in out)==sorted(active)
    data=json.dumps(sorted(out),sort_keys=True).encode()
    Path('global-support-%d.json'%region).write_bytes(data)
    missed=[r[:3] for r in out if r[2]>threshold or r[-1]]
    summary=dict(region=region,end=max(x[6] for x in out),prices=Counter(r[2] for r in out),vertices=len(records),missed=missed,amplitude=max(x[5] for x in out),
           leaves=sum(r[4]['leaves'] for r in out),boxes=sum(r[3]['boxes'] for r in out),
           vertex=hashlib.sha256(raw).hexdigest(),sha256=hashlib.sha256(data).hexdigest())
    report('REGION_DONE',**summary,elapsed=time.monotonic()-start)
    return summary

def main():
    global mesh
    import inspect
    v=inspect.getsource(m.verify)
    assert 'depth==3' in v
    exec(v.replace('depth==3','depth==7'),m.__dict__)
    install()
    d.initialize(sys.argv[4]);sharpen()
    initialize()
    part=int(sys.argv[5])
    components()
    regions=needed()
    assert part==0
    summary=[]
    for nodes in regions[part]:
        summary.append(execute(nodes))
        Path("global-recap-%d.json"%part).write_text(json.dumps(summary,sort_keys=True))
    data=json.dumps(summary,sort_keys=True).encode()
    Path('global-recap-%d.json'%part).write_bytes(data)
    report('DONE',runs=len(summary),missed=[x for rec in summary for x in rec['missed']],
           sha256=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)

workers=1
if __name__=='__main__':main()