"""Enclose all three material Gram entries on every physical link at the independent focal witness and test near and far paired clocks."""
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
def components():
    missed=set();seen=set()
    for part in range(4):
        recap=json.loads(Path('old/global-recap-%d.json'%part).read_text())
        for row in recap:
            idx=row['region']
            raw=Path('old/global-vertices-%d.json'%idx).read_bytes()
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
                assert key not in previous_fields
                previous_fields[key]=(z,indices,active)
    assert len(previous_fields)==453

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
    prev=previous_fields.get((min(j,239-j),k))
    return F if prev is None else apply(F,k,j,*prev)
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



def gram(x,y):
    dot=lambda f,h:sum(a*b for a,b in zip(f,h))
    return [dot(x[:3],y[:3]),(dot(x[:3],y[3:])+dot(y[:3],x[3:]))/2,dot(x[3:],y[3:])]

def weights(n,x):
    return [A(c.comb(n,i))*x**i*(one-x)**(n-i) for i in range(n+1)]

def point_controls(Y,k,u,v,side):
    def values(X):
        P=g.polynomials(X,k)
        w=[sum(B[i]*P[6*j+i](u) for i in range(6)) for j in range(6)]
        if side:w=w[:3]+[-x for x in w[3:]]
        return w
    _,aff,cub,_=Y
    B=weights(5,v)
    a=[values(U) for U in aff]
    return [[x,y] for x,y in zip(a,a[1:])]+[[values(U) for U in row] for row in cub]

def product(z):
    n=len(z)-1
    out=[]
    for r in range(2*n+1):
        f=[zero]*3
        for i in range(max(0,r-n),min(n,r)+1):
            j=r-i
            d=A(c.comb(n,i)*c.comb(n,j))/c.comb(2*n,r)
            f=[a+b*d for a,b in zip(f,gram(z[i],z[j]))]
        out.append(f)
    return out

def scalar(F,G):
    # Compare F to G in a G-orthonormal frame by the two eigenvalues.
    a,b,d=G
    E,H,K=F
    w=a*d-b*b
    h=(E*d+K*a-2*H*b)/(2*w)
    x=E/a-h
    y=(H-b*E/a)/w.sqrt()
    delta=x*x+y*y
    l=delta.sqrt() if delta>0 else abs(x)+abs(y)
    return h+l,h-l,(abs(h-1)+l)*1000000

def values(v,x):
    return [(a+b)/2 for a,b in zip(v,x)]

def split(G):
    out=[];back=[]
    while G:
        out.append(G[0]);back.append(G[-1])
        G=[values(x,y) for x,y in zip(G,G[1:])]
    return out,back[::-1]

def audit(j,k,u,v,detail=False):
    p=point_controls(position(panel(j),k,j),k,u,v,False)
    r=239-j
    q=point_controls(position(panel(r),k,r),k,-u,v,True)
    Z=p+[list(reversed(h)) for h in q[::-1]]
    mats=list(map(product,Z))
    assert len(mats)==142
    H=mats[0][0]
    assert all(x.overlaps(y) for m,n in zip(mats,mats[1:]) for x,y in zip(m[-1],n[0]))
    best=zero
    err=zero
    pair=None
    stamp=None
    trace=[]
    for link,G in enumerate(mats):
        n=len(G)-1
        for l in range(16 if detail else 1):
            B=weights(n,A(l)/16)
            trace.append((link+l/16,[sum(a*b for a,b in zip(B,col)) for col in zip(*G)]))
    trace.append((142.,mats[-1][-1]))
    def improve(F,G,t,s):
        nonlocal best,pair
        lo=scalar(F,G)[0]
        val=1000000*(lo-1)/(lo+1)
        if val>best:
            best=val;pair=(t,s,F,G,lo)
    for t,F in trace:
        v1=scalar(F,H)[2]
        if v1>err:err=v1;stamp=t
    vertices=[(t,F) for t,F in trace if float(t).is_integer()]
    for t,F in vertices:
        for s,G in vertices:improve(F,G,t,s)
    if detail:
        for _ in range(2):
            for t,F in trace:
                s,r,Q,L,e=pair
                improve(F,L,t,r);improve(Q,F,s,t)
    assert pair
    all_controls=mats
    if detail:
        for _ in range(6):
            all_controls=[u for G in all_controls for u in split(G)]
    upper=zero;low=[None]*3;high=[None]*3
    for group in all_controls:
        for F in group:
            s=scalar(F,H)[2]
            upper=max(upper,s.upper())
            for i,p in enumerate(F):
                if low[i] is None or low[i]>p.lower():low[i]=p.lower()
                if high[i] is None or high[i]<p.upper():high[i]=p.upper()
    t,s,Q,L,e=pair
    out=dict(j=j,k=k,u=str(u),v=str(v),initial=list(map(str,H)),inferior=str(err),superior=str(upper),
             instant=stamp,low=list(map(str,low)),high=list(map(str,high)),
             chosen=(t,s),A=list(map(str,Q)),B=list(map(str,L)),ratio=str(e),price=str(best))
    report('DIAG',**out,elapsed=time.monotonic()-start)
    return out

def main():
    d.initialize(sys.argv[4])
    initialize()
    components()
    summary=[audit(85,53,-one,A(9)/20,True)]
    for j,k in [(84,53),(85,53),(85,52),(85,54),(48,71),(54,76),(55,76)]:
        summary.append(audit(j,k,zero,one/2))
    raw=json.dumps(summary,sort_keys=True).encode()
    Path('global-gram.json').write_bytes(raw)
    report('DONE',count=len(summary),sha256=hashlib.sha256(raw).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()