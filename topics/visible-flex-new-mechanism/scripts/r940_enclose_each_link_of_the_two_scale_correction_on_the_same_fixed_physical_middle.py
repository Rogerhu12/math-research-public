"""Bound the two-scale position correction at every clock on the fixed realized middle."""
import os
import r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds as d
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 m,s,c,q,sys,Path,A,one,zero,panel,curves,Counter,report,json,hashlib,np,mp,time,start)

CHECK=r'''
struct Signs { I q[6]; };
bool positive(const I* x){
 return x[0].l>0. && x[2].l>0. && (x[0]*x[2]-x[1]*x[1]).l>0.;
}
bool sign_box(const std::vector<Signs>& Q,int nt,int depth,long long* ct){
 bool up=true,down=true;
 for(const auto& z:Q){
  if(up)up=positive(z.q);
  if(down)down=positive(z.q+3);
  if(!up||!down)break;
 }
 if(up&&down){ct[0]++;ct[1]=std::max(ct[1],(long long)depth);return true;}
 if(depth>=18)return false;
 const int dim[]={angles,rad,nt},step[]={rad*nt,nt,1};
 int axis=depth%3,deg=dim[axis]-1,stride=step[axis];
 std::vector<Signs> left(Q.size()),right(Q.size());
 for(int first=0;first<(int)Q.size();first++){
  if((first/stride)%dim[axis])continue;
  for(int c=0;c<6;c++){
   I a[11];for(int i=0;i<=deg;i++)a[i]=Q[first+i*stride].q[c];
   for(int k=0;k<=deg;k++){
    left[first+k*stride].q[c]=a[0];
    right[first+(deg-k)*stride].q[c]=a[deg-k];
    for(int i=0;i<deg-k;i++)a[i]=(a[i]+a[i+1])*I(.5);
   }
  }
 }
 return sign_box(left,nt,depth+1,ct)&&sign_box(right,nt,depth+1,ct);
}
int separate(const std::vector<I>& out,I eps,long long* ct){
 int off=1;
 for(int link=0;link<142;link++){
  int nt=link<86?3:7;
  std::vector<Signs> box(angles*rad*nt);
  for(int a=0;a<angles;a++)for(int i=0;i<rad;i++)for(int t=0;t<nt;t++){
   const I* h=out.data()+a*::size+i;
   const I* g=h+(off+t)*33;
   Signs& s=box[(a*rad+i)*nt+t];
   for(int j=0;j<3;j++){
    I H=h[j*rad],d=g[j*rad]-H;
    s.q[j]=eps*H+d;s.q[j+3]=eps*H-d;
   }
  }
  if(!sign_box(box,nt,0,ct)){ct[2]=link;return 1;}
  off+=nt;
 }
 assert(off==651);return 0;
}
'''

def setup():
    d.initialize(sys.argv[4])
    marker='extern "C" int tensor('
    assert m.cpp.count(marker)==1
    first,tail=m.cpp.split(marker)
    tail=tail[:tail.index(' for(int a=0;a<angles;a++){',tail.index(' assert(off==651);'))]
    m.cpp=first+CHECK+marker+tail+' return separate(out,I(eps[0],eps[1]),ct);\n}\n}\n'
    m.cpp+=d.g.cpp
    m.prepare()
    d.g.certify=m.ctypes.CDLL('./guard.so').certify
    d.g.certify.argtypes=[m.ctypes.c_void_p,m.ctypes.c_int,m.ctypes.c_void_p,m.ctypes.c_void_p]
    d.g.certify.restype=m.ctypes.c_int
    d.g.radius=c.native_data([A('.29869')])


# Restore the accepted floating field only to choose deterministic
# integer Hermite data. From the integers onward, all geometric
# quantities are determined by the original mesh and its exact scale.
width=.012
frac=.42
base=np.arcsinh(1./width)
def geodesic(r):
 t=1./np.hypot(r,width)
 return (1.-frac)*r+frac/base*np.arcsinh(r/width),1.-frac+frac/base*t,-frac/base*r*t**3

def grid(radial,angular,L,C,fixed):
 global nr,na,block,size,symmetry,amplitude,lock
 nr=radial;na=angular
 block=3*(nr+1)*(na+1)+3
 size=block*(3 if fixed else 4)
 lock=fixed
 # Physical coefficient amplitudes depend only on their own indices.
 x=np.linspace(0.,1.,50001)
 r=np.interp(np.arange(nr+1)/nr,geodesic(x)[0],x)
 amplitude=1.7e-6/np.hypot(nr*geodesic(r)[1]/L,2.*na/(np.pi*C*np.maximum(1.-r,1./nr)))
 # A single independent jet across the quarter turn of the middle.
 ids=np.arange(block)
 q=ids[:-3].reshape(nr+1,na+1,3)
 q[:,:,1]=q[:,::-1,0].copy()
 q[:,:,2]=np.minimum(q[:,:,2],q[:,::-1,2])
 ids[-2]=ids[-3]
 symmetry=ids

def basis(x):
 y=1.-x
 def mat(*a):return np.stack(a,axis=1)/6.
 return [mat(y**3,4.-6.*x*x+3.*x**3,4.-6.*y*y+3.*y**3,x**3),
         mat(-3.*y*y,-12.*x+9.*x*x,12.*y-9.*y*y,3.*x*x),
         mat(6.*y,-12.+18.*x,-12.+18.*y,6.*x)]



def add_layer(z,rows_count,cols_count):
 global JETS
 grid(rows_count,cols_count,float(c.cfg['L']),float(c.cfg['C']),True)
 assert not z[:,-3:].any() and z.shape==(72,block)
 z=z[:,:-3].reshape(72,nr+1,na+1,3)
 r=np.array([float(x) for x in c.cfg['mesh']])
 y,g,d2=geodesic(r)
 u=np.clip(y*nr,0.,nr)
 v=np.arange(241)*na/240.
 i=np.minimum(nr-1,u.astype(np.int32));j=np.minimum(na-1,v.astype(np.int32))
 wr=basis(u-i);wa=basis(v-j)
 a=i[:,None]+np.arange(-1,3);b=j[:,None]+np.arange(-1,3)
 rr=np.minimum(nr,abs(a));ang=np.minimum(abs(b),2*na-b)
 assert not z[71:].any()
 z[70]=0.
 # Units for the mixed jets of orders x,y are chosen so that
 # one normalized increment corresponds to .005 in v and pi/480
 # in angle. Coefficient unit in physical coordinates is 1e-14.
 for component in range(3):
  left=np.zeros((103,3,nr+1));right=np.zeros((241,3,na+1))
  for x in range(3):
   h=wr[x]*(nr*g*.005)[:,None]**x
   if x==2:h+=wr[1]*(nr*d2*.005**2)[:,None]
   h*=amplitude[rr]*(rr<=nr-2)
   if component==2:h*=np.sign(a)
   np.add.at(left,(np.arange(103)[:,None],x,rr),h)
   w=wa[x]*(na/240.)**x
   if component==0:w*=np.sign(na-b)
   if component==1:w*=np.sign(b)
   np.add.at(right,(np.arange(241)[:,None],x,ang),w)
  for t in np.flatnonzero(np.any(z[:,:,:,component]!=0.,axis=(1,2))):
   R=left.reshape(-1,nr+1)@z[t,:,:,component]@right.reshape(-1,na+1).T
   V=np.rint(R*1.e14).astype('int64').reshape(103,3,241,3).transpose(0,2,1,3)
   V[0,:,0 if component==2 else 1]=0
   if component==2:V[0,:,2]=0
   V[:,0,:,0 if component==1 else 1]=0;V[:,240,:,0 if component==0 else 1]=0
   if component==0:V[:,240,:,2]=0
   if component==1:V[:,0,:,2]=0
   # Keep the original axis labels and the entire polar chart.
   V[0,[0,240],0,0]=0
   V[100:]=0
   rows=np.argwhere(np.any(V!=0,axis=(-1,-2)))
   for k,j in rows:
    key=(int(t),int(k),int(j))
    if key not in JETS:JETS[key]=np.zeros((3,3,3),dtype='int64')
    JETS[key][component]+=V[k,j]

def corners():
 global JETS
 f=Path('accepted-steps.npz')
 assert hashlib.sha256(f.read_bytes()).hexdigest()=='6829f57b4f2c62488ab4d3df5ff1205ad5229e5cb1d138119b84ad75e7b9bf88'
 with np.load(f,allow_pickle=False) as h:
  assert np.array_equal(h['stages'],np.array([[148,78],[238,125]]))
  levels=[h['level0'],h['level1']]
 JETS={}
 for z,(rows_count,cols_count) in zip(levels,((148,78),(238,125))):
  add_layer(z,rows_count,cols_count)

 assert len(JETS)
 keys=sorted(JETS)
 raw=np.array([list(key)+JETS[key].ravel().tolist() for key in keys],dtype='<i8')
 np.savez_compressed('physical-knots.npz',knots=raw)
 report('CORNERS',count=len(keys),sha=hashlib.sha256(raw.tobytes()).hexdigest(),
   saved=hashlib.sha256(Path('physical-knots.npz').read_bytes()).hexdigest(),
   time=[min(x[0] for x in keys),max(x[0] for x in keys)],
   radial=[min(x[1] for x in keys),max(x[1] for x in keys)])
 global ACTIVE
 ACTIVE={}
 for t,k,j in keys:
  assert t<70
  for x in [j-1,j]:
   for y in [k-1,k]:
    if 0<=x<240 and 0<=y<102:ACTIVE.setdefault((x,y),set()).add(t)
 assert all(0<=k<101 for j,k in ACTIVE)
 report('PIECES',count=len(ACTIVE),cells=sum(len(x) for x in ACTIVE.values()))

def hermite(w,a,b):
 z,p,q=a;y,u,v=b
 return [z,z+w*p/5,z+2*w*p/5+w*w*q/20,
          y-2*w*u/5+w*w*v/20,y-w*u/5,y]

def lift(j,k,t):
 # First take quintic Hermite in the angular argument, then radial.
 w=200*(c.cfg['mesh'][k+1]-c.cfg['mesh'][k])
 singleton=np.zeros((3,3,3),dtype='int64')
 F=[[JETS.get((t,k+i,j+g),singleton) for g in range(2)] for i in range(2)]
 f=one/(q.scale*10**14)
 def axis(a):
  polys=[]
  for row in F:
   nodes=[]
   for r in range(3):
    z=hermite(one,*[[A(int(p))*f for p in item[a,r]] for item in row])
    nodes.append(sum((g*h for g,h in zip(W,z)),m.Poly([zero])))
   polys.append(nodes)
  # Scalar/Poly division is applied via Arb multiplication.
  result=[]
  for p in range(6):
   coeff=hermite(w,*[[v[p] if p<len(v) else zero for v in row] for row in polys])
   result.append(coeff)
  return [m.Poly([row[i] for row in result]) for i in range(6)]
 return [axis(i) for i in range(3)]

def plus(X,V,a=one):
 return [[p+w*a for p,w in zip(r,s)] for r,s in zip(X,V)]

def formula(raw,k,j):
 base,aff,cub,B=curves(raw,k,j)
 fields={t:lift(j,k,t) for t in ACTIVE.get((j,k),set())}
 top=zero
 for t,V in fields.items():
  bound=sum((max(abs(p(c.unit)).upper() for p in row)**2 for row in V),zero).sqrt()*q.scale
  top=max(top,bound.upper())
  if t<=43:aff[t]=plus(aff[t],V)
  if 43<=t<=70:
   cub[t-43]=[plus(X,V,A(3-i)/3) for i,X in enumerate(cub[t-43])]
  if 44<=t<=71:
   cub[t-44]=[plus(X,V,A(i)/3) for i,X in enumerate(cub[t-44])]
 return (base,aff,cub,[]),top

def worker(j):
    first=panel(j);second=panel(239-j)
    out=[]
    B=m.curves
    for k in range(102):
        U,b=formula(first,k,j);V,e=formula(second,k,239-j)
        assert max(b,e)<A('.00002')
        fail=[];stats=Counter()
        if (j,k) in ACTIVE:d.g.run(U,k,stats,fail)
        if (239-j,k) in ACTIVE:d.g.run(V,k,stats,fail)
        m.curves=lambda raw,t,u: U if u==j else V
        data=m.raw(first,second,j,k)
        data[:36]=m.derivs(U[2][-1][-1],k,False)
        m.curves=B
        bad=[]
        def test(center,width,level,eps):
            Z=c.native_data(m.affine_angle(m.transform(data,center,width)))
            ct=np.zeros(8,dtype=np.int64)
            rc=m.tensor(Z.ctypes.data,eps.ctypes.data,0,ct.ctypes.data)
            if not rc:
                stats['accepted']+=int(ct[0]);stats['maxdepth']=max(stats['maxdepth'],int(ct[1]))
                stats['restart']=max(stats['restart'],level)
                return True
            if level==3:bad.append(int(ct[2]));return False
            half=width/2
            return test(center-half,half,level+1,eps) and test(center+half,half,level+1,eps)
        accepted=1000
        for ceiling,eps in EPS:
            bad=[]
            if test(zero,one,0,eps):
                accepted=ceiling
                break
        record=[j,k,accepted,stats,bad,str(max(b,e)),fail]
        out.append(record)
        if fail or accepted>96 or (j==0 and 34<=k<=37):
            report("UNRESOLVED",cell=record,elapsed=time.monotonic()-start)
    report('COLUMNS',j=j,count=len(out),peak=max(r[2] for r in out),
           active=sum(1 for r in out if r[3]['leaves']),elapsed=time.monotonic()-start)
    return out

def main():
    global EPS,W
    setup()
    corners()
    from math import comb
    t=m.Poly([one/2,one/2])
    W=[t**i*m.Poly([one/2,-one/2])**(5-i)*comb(5,i) for i in range(6)]
    EPS=[(v,c.native_data([A(str(v))/1000000])) for v in (95,96,97,98,99,100,102,105,108,111,115,120,150)]
    # Move several old extremal cells and independent retest
    # maxima to the front without changing the union of panels.
    front=[42,10,116,115,119,0,5,37]
    js=front+[j for j in range(120) if j not in front]
    rows=[]
    with mp.get_context('fork').Pool(4) as pool:
        for z in pool.imap_unordered(worker,js):rows.extend(z)
    assert {(j,k) for j,k,*_ in rows}=={(j,k) for j in js for k in range(102)}
    out=json.dumps(sorted(rows),sort_keys=True,separators=(',',':')).encode()
    Path('full-retest.json').write_bytes(out)
    report('SIGNS',count=len(rows),failed=sum(bool(z[-1] or z[4]) for z in rows),
           by_ceiling=dict(Counter(z[2] for z in rows)),
           movement=str(max(A(z[5]) for z in rows)),
           boxes=sum(z[3]['accepted'] for z in rows),
           focal=sum(z[3]['leaves'] for z in rows),
           sha=hashlib.sha256(out).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
