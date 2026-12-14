"""Recheck the narrowest curvature radii and all frozen material derivatives at the remaining limiting pairs."""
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



def witness(P,r,v):
    u=A(r)/2
    t=A(v)/10
    W=[A(c.comb(5,i))*t**i*(one-t)**(5-i) for i in range(6)]
    values=[sum(W[i]*P[l*6+i](u) for i in range(6)) for l in range(15)]
    a,b,d,e,f=[values[3*i:3*i+3] for i in range(5)]
    def dot(x,y):return sum(t*z for t,z in zip(x,y))
    h=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
    det=dot(h,h)
    assert det>0
    norm=det.sqrt()
    E,F,G=dot(a,a),dot(a,b),dot(b,b)
    A0,A1,A2=[dot(x,h)/norm for x in (d,e,f)]
    tr=G*A0+E*A2-2*F*A1
    disc=tr**2-4*det*(A0*A2-A1**2)
    if not disc>0:return None
    radius=2*det/(abs(tr)+disc.sqrt())
    return radius


def upper(aff,cub,bad,k):
    ends=sorted(set(k for tag,j in bad for k in (j,j+1)))
    lowest=None
    for t in ends:
        X=aff[t] if t<44 else cub[t-44][-1]
        P=g.polynomials(X,k)
        for i in range(-2,3):
            for h in range(11):
                e=witness(P,i,h)
                if e is not None and (lowest is None or e<lowest[0]):
                    lowest=(e,t,i,h)
    if lowest is None:return None
    return [str(lowest[0]),*lowest[1:],float(lowest[0].upper())]

friction=r'''
namespace fixedlabels {
constexpr int rows=7,cols=11;
struct Gram {
 I e,f,g;
 I val(int d)const{
  if(!d)return e;
  if(d==1)return g;
  // Two axes, then sixteen oblique rational directions.
  int x=(d-2)/2+1,y=(d%2==0?4:-4);
  return I(x*x)*e+I(2*x*y)*f+I(y*y)*g;
 }
};
using Table=std::vector<Gram>;
int check(const Table& a,int nt,int depth,int *ct){
 int value=0;
 for(int d=0;d<18;d++){
  const Gram* mid=a.data()+(3*cols+5)*nt;
  double high=-1.e250,low=1.e250;
  int p=0,q=0;
  for(int t=0;t<nt;t++){
   const I x=mid[t].val(d);
   if(x.l>high){high=x.l;p=t;}
   if(x.h<low){low=x.h;q=t;}
  }
  if(p==q)continue;
  int wins=74;
  for(int pos=0;pos<rows*cols;pos++){
   I x=a[pos*nt+p].val(d),y=a[pos*nt+q].val(d);
   I u=I(1000000.)*(x-y),v=x+y;
   while(wins&&(u-I(wins)*v).l<=0)
    wins--;
   if(!wins)break;
  }
  if(wins>value)value=wins;
  if(value==74)break;
 }
 if(value>=71||depth>=6){ct[0]++;ct[1]=max(ct[1],depth);return value;}
 Table b(a.size()),c(a.size());
 int length=depth%2?cols:rows;
 int step=depth%2?nt:nt*cols;
 int n=depth%2?rows:cols;
 for(int i=0;i<n;i++)for(int t=0;t<nt;t++){
  int k=depth%2?i*nt*cols+t:i*nt+t;
  for(int g=0;g<3;g++){
   auto elem=[&](Gram &v)->I&{return g==0?v.e:g==1?v.f:v.g;};
   I w[cols];
   for(int j=0;j<length;j++){Gram x=a[k+j*step];w[j]=elem(x);}
   for(int h=0;h<length;h++){
    elem(b[k+h*step])=w[0];elem(c[k+(length-1-h)*step])=w[length-1-h];
    for(int j=0;j+1<length-h;j++)w[j]=I(.5)*(w[j]+w[j+1]);
   }
  }
 }
 int x=check(b,nt,depth+1,ct);
 if(!x)return 0;
 int y=check(c,nt,depth+1,ct);
 return x<y?x:y;
}
extern "C" int lower(const double* buf,int nt,int *ct){
 full::Product weights;
 Table all(rows*cols*nt);
 for(auto& z:all)z={I(0.),I(0.),I(0.)};
 for(int k=0;k<nt;k++){
  full::J x;
  full::unpack(x,buf);
  for(int r=0;r<6;r++)for(int t=0;t<6;t++)
   for(int i=0;i<4;i++)for(int j=0;j<4;j++){
    const I* u=x.p[r][i].v;
    const I* v=x.p[t][j].v;
    Gram& z=all[((i+j)*cols+r+t)*nt+k];
    I f=weights.w[r][t][i][j];
    z.e=z.e+f*full::inner(u,v);
    z.f=z.f+f*full::inner(u,v+3);
    z.g=z.g+f*full::inner(u+3,v+3);
   }
 }
 return check(all,nt,0,ct);
}
}
'''

def prepare_lower():
    global lower
    m.cpp+=friction
    sharpen()
    lower=m.ctypes.CDLL('./guard.so').lower
    lower.argtypes=[m.ctypes.c_void_p,m.ctypes.c_int,m.ctypes.c_void_p]
    lower.restype=m.ctypes.c_int
    g.radius=c.native_data([A('.299122')])

def protected(p,q1,k):
    clocks=[0,1,2,3,4,5,8,12,16,20,25,30,32,34,36,38,40,42,43,45,47,50,52,55,58,61,64,68,71]
    P=[]
    for side,(_,aff,cub,_) in enumerate((p,q1)):
        for t in clocks:
            v=aff[t] if t<=43 else cub[t-44][-1]
            P.extend(m.derivs(v,k,side))
    n=len(clocks)*2
    assert len(P)==n*36
    def spread(center,width,level):
        buf=c.native_data(g.affine_angle(g.transform(P,center,width)))
        assert len(buf)==n*360
        ct=np.zeros(2,dtype=np.int32)
        value=lower(buf.ctypes.data,n,ct.ctypes.data)
        if value>=70 or level>=2:return [value,int(ct[0]),int(ct[1]),level]
        if level==3:return None
        h=width/2
        left=spread(center-h,h,level+1)
        if not left:return None
        right=spread(center+h,h,level+1)
        if not right:return None
        return [min(left[0],right[0]),left[1]+right[1],max(left[2],right[2]),max(left[3],right[3])]
    outcome=spread(zero,one,0)
    return outcome

def collect():
    targets=set()
    for i in range(4):
        rows=json.loads(Path('foci/global-radius-%d.json'%i).read_text())
        assert len(rows)==6120
        for j,k,side,last,tests,E in rows:
            assert j%4==i and 0<=j<120 and 0<=k<102
            if last!='.299122':targets.add((j,k))
    return targets

def retest(item):
    j,k,always=item
    p=position(panel(j),k,j);q=position(panel(239-j),k,239-j)
    out=[]
    for side,(Z,aff,cub,U) in enumerate((p,q)):
        tests=[]
        last='.298749'
        levels=['.299122','.29908','.299','.2989','.2988']
        if j==4 and k in [19,20] and side==0:levels=['.2987535','.298753','.298752','.29875']
        for h in levels:
            g.radius=c.native_data([A(h)])
            stats=Counter();bad=[]
            g.run((Z,aff,cub,[]),k,stats,bad)
            tests.append([h,stats,bad])
            if not bad:
                last=h
                break
        E=upper(aff,cub,tests[0][2],k) if tests[0][2] else None
        out.append([last,tests,E])
    chk=protected(p,q,k) if always or any(x[0]!='.299122' for x in out) else None
    report('SITE',j=j,k=k,levels=[x[0] for x in out],lower=chk,
           rivals=[x[2] for x in out],elapsed=time.monotonic()-start)
    return j,k,out,chk

def main():
    d.initialize(sys.argv[4]);prepare_lower()
    initialize()
    components()
    selected=collect()
    targets=selected|additional
    assert not selected&additional
    items=[(j,k,(j,k) in selected) for j,k in sorted(targets)]
    rows=[]
    report('START',selected=len(selected),extra=len(additional))
    with mp.get_context('fork').Pool(4) as pool:
        for result in pool.imap_unordered(retest,items):rows.append(result)
    assert len(rows)==len(items)
    levels=Counter(x[0] for j,k,out,chk in rows for x in out)
    leaves=sum(a[-1][1]['leaves'] for j,k,out,chk in rows for r,a,b in out if r!='.298749')
    buf=json.dumps(sorted(rows),sort_keys=True).encode()
    Path('global-contact.json').write_bytes(buf)
    report('DONE',levels=levels,leaves=leaves,sha256=hashlib.sha256(buf).hexdigest(),
           elapsed=time.monotonic()-start)
if __name__=='__main__':main()