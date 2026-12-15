"""Directed checks of actual Cartesian fields at both axis feet and the local saddle correction."""
import ctypes,inspect
import r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change as p
from r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change import (
    d,m,s,g,c,q,sys,Path,A,one,zero,Counter,report,json,hashlib,np,mp,time,start,Poly,add)


import os,zipfile,subprocess
def read_map(x,knots):
    m=120
    operators=c.operators(knots,m,False)
    for u in operators:
        assert np.max(np.diff(u.indptr))<=1 and np.all(abs(u.data)==1.)
    X,Y,Z=[(u@x[:-3]).reshape(len(knots)+2,m+3) for u in operators]

    source=inspect.getsource(c.local_coefficients)
    source=source[:source.index('    item=')]+source[source.index('    def weights('):source.index('    layers=[]')]
    source=source.replace('def local_coefficients(cfg,scale,extra=False):','def read_radial(cfg,knots):')+'    return weights(knots)\n'
    env=dict(vars(c));exec(source,env)
    R=env['read_radial'](c.cfg,knots)
    assert R.nrows()==612 and R.ncols()==len(knots)+2
    return [R*c.Matrix([[c.exact(v)/q.scale for v in row] for row in u]) for u in (X,Y,Z)],[c.exact(v)/q.scale for v in x[-3:]]


def column(table,tail,ix,H,cosine):
    data=[]
    for R in table:
        B=c.Matrix([[R[k,a] for a in range(ix,ix+4)] for k in range(612)])
        data.append([Poly(v) for v in (B*H).tolist()])
    col=tail[1]+tail[2]*cosine
    for k in range(102):
        for r in range(6):
            data[2][6*k+r]+=tail[0]*s.polar[0][k][r]+s.polar[1][k][r]*col
    return data

def fields(j,cosine):
    for width,table,tail in [(40,[M[t] for M in p.table],s.quartic_tail[t]) for t in (0,284)]:
        ix=j//6
        W=c.basis3(Poly([A(2*j+1)/480,one/480]),[A(i)/40 for i in range(-3,44)],ix)
        H=c.Matrix([[W[ix+r][k] for k in range(4)] for r in range(4)])
        blocks=[p.R*c.Matrix([[c.exact(z)/q.scale for z in row] for row in data[:,ix:ix+4]]) for data in table]
        yield column(blocks,tail,0,H,cosine)
    for table,tail in (first,middle):
        ix=j//2
        W=c.basis3(Poly([A(2*j+1)/480,one/480]),[A(i)/120 for i in range(-3,124)],ix)
        H=c.Matrix([[W[ix+r][k] for k in range(4)] for r in range(4)])
        yield column(table,tail,ix,H,cosine)

patches=[
 [
  "local96",
  "16777900005",
  "658d768d6bc801e4236104a49c968d7a24e14e146dacf75febaf8877137ee980",
  "abead0cf93538bc6fc2749b33dccabdaa460aed560691e6b88949c7b977b4cdd",
  96,
  3,
  71,
  ".2408"
 ],
 [
  "local37",
  "16780984662",
  "4675139786e8f1d3655334d316e05261e9fd4fb4a333109ef7b7a42b581a81bc",
  "36b35a9721df09fb5b6247ffa32d90a80a502f9545266d9f618e8437fcd0ead1",
  37,
  3,
  50,
  ".12191"
 ],
 [
  "cross620",
  "16791486797",
  "d5a1886166e69a104dc8011be5f3e7313c92755b1be9046940a9b9b9928e5bbe",
  "4375333d26aa21640dafc177c63a1c3c4cc954d94f8912e57ea923d48968a502",
  62,
  4,
  71,
  ".2408"
 ],
 [
  "nextSix0",
  "16790538201",
  "2a9bfa79c8c9e80dbc504067ec82985385c55ab055f8912b68c24e57c61707b8",
  "359167c5d40321cf9a5aa41f08d579b4dfe7ec2ea7f17781939c8cd02614cf3c",
  105,
  2,
  71,
  ".2408"
 ],
 [
  "nextSix1",
  "16791088950",
  "5f072c4f697316f5e15939ac987642ff3fc65a437d4085a02449f9bea2d762ab",
  "4c476515a5753510cb80f933ec8ebd2386f59fac2bb578b69a808c85ac995722",
  108,
  2,
  76,
  "auto"
 ],
 [
  "cross621",
  "16789358785",
  "b02e65c602e5edb955d6592e027a3a3683d5bac30b2e7eb1c41baad2f800aeed",
  "a5bb685c3dc5770de5647bfeccbe77db59dac7f674d63799fb0a10bf2970467c",
  62,
  2,
  50,
  ".12191"
 ],
 [
  "end1180",
  "16790394875",
  "5a47541a277a9150f3d5f6a93f217043c3fc575f4ec9e776f59ed49d0528f430",
  "054659c16484071265a4ed56d599f5df94c48745cd98443f3da2107da66677a4",
  116,
  2,
  78,
  "auto"
 ],
 [
  "nextSix2",
  "16792510692",
  "816fac9ed25b50e53dead8de48153048adcc3709a630d85ff12d9e41ffe731af",
  "15811240606df7a4f5c72811650b0b7047e5e0eb476304b1a26dcc742ea0e144",
  108,
  2,
  50,
  ".12191"
 ],
 [
  "cross622",
  "16791593981",
  "676780585a251924027c3ce38a68044a061b3837240e7e7336c9130d05c89450",
  "3d05f5011b03f8ce688853afa9f0052c3abb0eac2088ac58844397b112458980",
  97,
  2,
  50,
  ".12191"
 ],
 [
  "nextSix3",
  "16792787734",
  "5e925d701cc61a47a5ab4ef0c8cb003237b7a01beb770c3ad56dff845ec9aa85",
  "f4fefc935ab85af312c2eba07441f7fa66f268ee7fcc47fe65e7f256b7e57e73",
  106,
  2,
  58,
  "auto"
 ],
 [
  "nextSix4",
  "16792423965",
  "373c88d6652696bec78bf1edd26d7b54f13b0ffdf4f2ac4dc13c0cf4bc248662",
  "d52d3fffc728d4f0580123a4e38d653b22185decd52f4060e7467142e8af09ce",
  20,
  2,
  60,
  "auto"
 ]
]

def restore():
 out={}
 for p,arc,zsha,sha,c,w,k,center in patches:
  path=Path(p+'.zip')
  for delay in (0,10,25,60):
   time.sleep(delay)
   with path.open('wb') as fp:
    rc=subprocess.run(['gh','api','/repos/'+os.environ['GITHUB_REPOSITORY']+'/actions/artifacts/'+arc+'/zip'],stdout=fp).returncode
   if not rc and hashlib.sha256(path.read_bytes()).hexdigest()==zsha:break
  else:raise RuntimeError(p)
  with zipfile.ZipFile(path) as z:lines=z.read('chosen.json')
  assert hashlib.sha256(lines).hexdigest()==sha
  out[p]=json.loads(lines)
 return out


def change(j,k,X):
    side=int(j>=120)
    a=239-j if side else j
    for name,_,_,_,ctr,w,ka,vstar in patches:
        if not (ka-2<=k<ka+3 and ctr-w-2<=a<ctr+w+2):continue
        p.ctr,p.width,p.ka,p.kl,p.kb,p.kr=ctr,w,ka,ka-2,ka+1,ka+3
        p.mesh=c.cfg['mesh']
        p.center=(p.mesh[ka]+p.mesh[ka+1])/2 if vstar=='auto' else A(vstar)
        p.fields=8
        for (which,t),x in records[name]:
            assert 0<=t<284
            if which!=side or t!=0:continue
            assert len(x)==8
            for b,part in zip(x,p.field(a,k,side)):
                for i,v in enumerate(b):
                    if v:
                        assert v==int(v)
                        X[i]=c.zipadd(X[i],[d*(A(int(v))/10**10) for d in part])
    return X

def block(X,k):return [row[6*k:6*k+6] for row in X]

def bound(Z):
    terms=[sum((v*v for v in group),Poly([zero])) for group in zip(*Z)]
    return (max(abs(p(c.unit)).upper() for p in terms).sqrt()*q.scale).upper()

def spatial(X,depth=0):
    r=bound(X)
    if r<A('1.49329') or depth>=7:return r
    children=[[],[]]
    for row in X:
        left=[];right=[]
        while row:
            left.append(row[0]);right.append(row[-1])
            row=[(v+w)*(one/2) for v,w in zip(row,row[1:])]
        children[0].append(left);children[1].append(right[::-1])
    return max(spatial(z,depth+1) for z in children)

inside=r'''
bool check(const I* raw,int depth,unsigned long long &leaves,int& peak){
 bool ok=true;
 for(int i=0;i<77;i++){
  const I* v=raw+3*i;
  for(int s=0;s<2;s++){
   const I* u=v+s*231;
   if(u[0].l<=0. || u[2].l<=0. || (u[0]*u[2]-u[1]*u[1]).l<=0.){ok=false;break;}
  }
  if(!ok)break;
 }
 if(ok){++leaves;peak=std::max(depth,peak);return true;}
 if(depth>=12)return false;
 I half[924];I* left=half;I* right=left+462;
 int n=depth%2?7:11,step=depth%2?33:3;
 for(int j=0;j<462;j++)if((j/step)%n==0){
  I a[11];for(int t=0;t<n;t++)a[t]=raw[j+t*step];
  for(int t=0;t<n;t++){
   left[j+t*step]=a[0];right[j+(n-1-t)*step]=a[n-1-t];
   for(int u=0;u<n-1-t;u++)a[u]=(a[u]+a[u+1])*.5;
  }
 }
 return check(left,depth+1,leaves,peak)&&check(right,depth+1,leaves,peak);
}
extern "C" int static_pair(const double* buf,const double* eps,int nt,long long *ct) {
 J target,trial;
 unpack(target,buf);unpack(trial,buf);
 Product weights;
 I H[231],X[231],A[462];
 for(int i=0;i<231;i++){H[i]=I(0.);X[i]=I(0.);}
 weights.add(target,target,H,I(1.));
 weights.add(trial,trial,X,I(1.));
 auto pass=[&](int i)->bool{
   I e(eps[2*i],eps[2*i+1]);
   for(int j=0;j<231;j++){
    I D=X[j]-H[j],v=H[j]*e;
    A[j]=v+D;A[231+j]=v-D;
   }
   unsigned long long n=0;int depth=0;
   if(check(A,0,n,depth)){ct[0]=n;ct[1]=depth;return true;}
   return false;
 };
 int lo=-1,hi=nt;
 while(lo+1<hi){
    int j=(lo+hi)/2;
    if(pass(j))hi=j;else lo=j;
 }
 return hi;
}
}
'''
def prepare():
    global price,radius,costs,lim
    source = m.cpp[:m.cpp.index("int tree(")]
    c.csrc+=source.replace('::size','33')+inside
    g.prepare()
    price=ctypes.CDLL('./guard.so').static_pair
    price.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p]
    price.restype=ctypes.c_int
    radius=c.native_data([A('.29866')])
    costs=[5,6,7,8,9,10,11,12,13,14,15,16,18,20,22,25,30,35,40,45,50,60,70,80,90,100,125,150,200,500]
    lim=c.native_data([A(t)/10**6 for t in costs])
def test(F,H,k):
    T=m.derivs(H,k,False)+m.derivs(F,k,False)
    def evaluate(L,center=zero,width=one,depth=0):
        data=c.native_data(g.affine_angle(g.transform(L,center,width)))
        out=np.zeros(2,dtype=np.int64)
        assert data.size==720
        i=price(data.ctypes.data,lim.ctypes.data,len(costs),out.ctypes.data)
        if i<len(costs):return costs[i],int(out[0]),int(out[1]),depth
        if depth==8:return 0,0,0,depth
        h=width/2
        a,b=[evaluate(L,center+s*h,h,depth+1) for s in (-1,1)]
        return max(a[0],b[0]) if a[0]*b[0] else 0,a[1]+b[1],max(a[2],b[2]),max(a[3],b[3])
    return evaluate(T)

def focal(X,k):
    P=g.polynomials(X,k)
    def visit(zero0,w,depth):
        data=c.native_data(g.affine_angle(g.transform(P,zero0,w)))
        assert data.size==900
        data=np.tile(data,2)
        cnt=np.zeros(4,dtype=np.int64)
        if g.certify(data.ctypes.data,2,radius.ctypes.data,cnt.ctypes.data):
            return int(cnt[0])
        if depth==8:return 0
        h=w/2
        a,b=visit(zero0-h,h,depth+1),visit(zero0+h,h,depth+1)
        return a+b if a*b else 0
    return visit(zero,one,0)

def worker(j):
    raw=s.bare_panel(j)
    U,W,F,H=list(fields(j,raw[-1]))
    stats=Counter();errors=[];ledger=[]
    high=move=zero
    for k in range(102):
        T,aff,cub,B=s.curves(raw,k,j)
        X=add(aff[0],change(j,k,add(block(U,k),block(F,k))))
        Y=add(cub[-1][-1],add(block(W,k),block(H,k)))
        for i,(Z,Q) in enumerate([(X,s.difference(aff[0],B[0])),(Y,s.difference(cub[-1][-1],B[-1]))]):
            shift=bound(s.difference(Z,Q))
            move=max(move,shift)
            if not shift<A('.001743'):errors.append([k,i,'move',str(shift)])
        R=spatial(X)
        high=max(high,R)
        if not R<A('1.49329'):errors.append([k,'radius',str(R)])
        fn=focal(X,k)
        gn=focal(Y,k)
        if not fn or not gn:errors.append([k,'curvature',fn,gn])
        cost,leaves,depth,level=test(X,Y,k)
        if not cost:errors.append([k,'metric'])
        ledger.append([k,cost,leaves,depth,level,fn,gn])
        if k==0 and j in (0,239):
            a=0 if j==0 else 1
            report("AXIS",axis=a,origin=str(q.scale*X[a][0](A(2*a-1))),reference=str(q.scale*Y[a][0](A(2*a-1))))
    return j,str(high),str(move),ledger,errors

def main():
    global first,middle,records
    p.initialize(sys.argv[4])
    records=restore()
    with np.load("fixed-axis-position.npz",allow_pickle=False) as a:
        y=a['first']
        assert np.array_equal(a['knots'],c.cfg['fine']) and int(a['angular'])==120
        assert hashlib.sha256(y.astype('<f8').tobytes()).hexdigest()=='703f282392be857b40fdfc9df8b2eaceeeb6da9bb3753ead23bddf3e3e2f5e3e'
        first=read_map(y[-1],c.cfg['fine'])
        middle=read_map(a['middle'],c.cfg['fine'])
    prepare()
    rows=[];covered=Counter();err=[]
    jobs=sorted(range(240),key=lambda j:min(abs(j-k) for k in [0,4,96,144,108,235,239]))
    with mp.get_context("fork").Pool(4) as pool:
        for row in pool.imap_unordered(worker,jobs):
            rows.append(row)
            j,high,move,tab,exceptions=row
            err.extend([[j]+x for x in exceptions])
            marks=Counter(z[1] for z in tab)
            covered.update(marks)
            report("ROW",j=j,r=high,m=move,number=len(tab),marks=marks,first=exceptions[:6],bad=len(exceptions),elapsed=time.monotonic()-start)
    assert sorted(t[0] for t in rows)==list(range(240))
    data=sorted(rows)
    out=Path('static-ledger.json')
    out.write_text(json.dumps(data))
    assert sum(covered.values())==240*102
    report("GLOBAL",costs=covered,failed=len(err),first=err[:10],leaves=sum(z[2] for row in data for z in row[3]),
           geometry=sum(z[5]+z[6] for row in data for z in row[3]),sha=hashlib.sha256(out.read_bytes()).hexdigest(),
           elapsed=time.monotonic()-start)

if __name__=='__main__':main()
