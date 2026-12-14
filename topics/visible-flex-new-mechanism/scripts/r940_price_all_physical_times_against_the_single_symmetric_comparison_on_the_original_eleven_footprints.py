"""Full time comparison of the eleven-change physical motion against
one stored comparison position. Test positive matrix Bernstein
coefficients on the complete spatial cell and each quartic link.
"""
import ctypes,inspect
import r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change as p
from r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change import (
    d,m,s,g,c,q,sys,Path,A,one,zero,Counter,report,json,hashlib,np,mp,time,start,Poly,add)


import os,zipfile,subprocess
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

def read_map(x,knots):
    m=40
    operators=c.operators(knots,m,False)
    for u in operators:
        assert np.max(np.diff(u.indptr))<=1 and np.all(abs(u.data)==1.)
    X,Y,Z=[(u@x[:-3]).reshape(len(knots)+2,m+3) for u in operators]
    assert np.array_equal(X,Y[:,::-1]) and np.array_equal(Z,Z[:,::-1]) and x[-1]==0.
    source=inspect.getsource(c.local_coefficients)
    source=source[:source.index('    item=')]+source[source.index('    def weights('):source.index('    layers=[]')]
    source=source.replace('def local_coefficients(cfg,scale,extra=False):','def read_radial(cfg,knots):')+'    return weights(knots)\n'
    env=dict(vars(c));exec(source,env)
    R=env['read_radial'](c.cfg,knots)
    assert R.nrows()==612 and R.ncols()==len(knots)+2
    return [R*c.Matrix([[c.exact(v)/q.scale for v in row] for row in u]) for u in (X,Y,Z)],[c.exact(v)/q.scale for v in x[-3:]]

def material(j,field):
    table,tail=field
    ix=j//6
    W=c.basis3(Poly([A(2*j+1)/480,one/480]),[A(i)/40 for i in range(-3,44)],ix)
    H=c.Matrix([[W[ix+r][k] for k in range(4)] for r in range(4)])
    data=[]
    for R in table:
        B=c.Matrix([[R[k,a] for a in range(ix,ix+4)] for k in range(612)])
        data.append([Poly(v) for v in (B*H).tolist()])
    # The symmetric middle has no anisotropic polar coefficient.
    for k in range(102):
        for r in range(6):
            data[2][6*k+r]+=tail[0]*s.polar[0][k][r]+tail[1]*s.polar[1][k][r]
    return data


kernel=r'''
// Product storage is ordered by time, angle, tensor entry, radius.
constexpr int per=7*33,nt=9,total=per*nt;
struct Block{I p[2][total];};
bool positive(const Block& q){
 for(int s=0;s<2;s++)for(int t=0;t<nt;t++)for(int a=0;a<7;a++)for(int r=0;r<11;r++){
   const I* b=q.p[s]+per*t+33*a+r;
   if(!pos(b[0],b[11],b[22]))return false;
 }
 return true;
}
void bisect(const I* src,I* l,I* r,int axis){
 int n=axis==0?11:axis==1?7:9;
 int step=axis==0?1:axis==1?33:per;
 I work[11];
 for(int j=0;j<total;j+=n*step)for(int i=0;i<step;i++){
    int offset=i+j;
    for(int k=0;k<n;k++)work[k]=src[offset+k*step];
    for(int k=0;k<n;k++){
        l[offset+k*step]=work[0];
        r[offset+(n-1-k)*step]=work[n-1-k];
        for(int u=0;u<n-1-k;u++)work[u]=(work[u]+work[u+1])*.5;
    }
 }
}
int preferred(const Block& q){
 double top=-1.;int best=0;
 for(int axis=0;axis<3;axis++){
    int n=axis==0?11:axis==1?7:9;
    int step=axis==0?1:axis==1?33:per;
    for(int s=0;s<2;s++)for(int j=0;j<total;j+=n*step)for(int i=0;i<step;i++){
       const I *start=q.p[s]+j+i;
       for(int k=1;k<n;k++){
          double d=n*std::abs(mid(start[k*step])-mid(start[(k-1)*step]));
          if(d>top){best=axis;top=d;}
       }
    }
 }
 return best;
}
bool reduce(const Block& q,int depth,long long* ct){
 if(positive(q)){++ct[0];ct[1]=std::max(ct[1],(long long)depth);return true;}
 if(depth>=21)return false;
 int axis=preferred(q);
 ++ct[2+axis];
 Block l,r;
 for(int s=0;s<2;s++)bisect(q.p[s],l.p[s],r.p[s],axis);
 return reduce(l,depth+1,ct)&&reduce(r,depth+1,ct);
}
extern "C" int fixed_history(const double* buf,const double* eps,int n,long long* ct){
 J reference;
 unpack(reference,buf);
 Product weights;
 I h[per]={};
 weights.add(reference,reference,h,I(1.));
 I e(eps[0],eps[1]);
 for(int link=0;link<n;link++){
    J poses[5];
    for(J& y:poses)unpack(y,buf);
    I z[total]={};
    for(int i=0;i<5;i++)for(int j=0;j<5;j++)
       weights.add(poses[i],poses[j],z+(i+j)*per,weight(4,i,j));
    Block q;
    for(int k=0;k<total;k++){
      I d=z[k]-h[k%per],r=e*h[k%per];
      q.p[0][k]=r+d;q.p[1][k]=r-d;
    }
    long long* count=ct+5*link;
    if(!reduce(q,0,count))count[0]=-1;
 }
 return 0;
}
}
'''
def prepare():
 global native
 c.csrc+=m.cpp[:m.cpp.index('int tree(')].replace('::size','33')+kernel
 c.prepare()
 native=ctypes.CDLL('./guard.so').fixed_history
 native.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p]
 native.restype=ctypes.c_int

def compare(ref,forms,k,ppm):
 T=m.derivs(ref,k,False)
 data=[sum((m.derivs(V,k,False) for V in link),[]) for link in forms]
 assert len(T)==36 and len(data)==71 and all(len(v)==180 for v in data)
 eps=c.native_data([A(str(ppm))/1000000])
 counts=np.zeros((71,6),dtype=np.int64)
 def solve(ids,x,h,depth):
    Q=T+sum((data[i] for i in ids),[])
    buf=c.native_data(g.affine_angle(g.transform(Q,x,h)))
    assert len(buf)==360+1800*len(ids)
    stamps=np.zeros((len(ids),5),dtype=np.int64)
    assert native(buf.ctypes.data,eps.ctypes.data,len(ids),stamps.ctypes.data)==0
    extra=[]
    for i,v in zip(ids,stamps):
        if v[0]<0:extra.append(i);continue
        assert v[0]>=1
        counts[i,0]+=v[0]
        counts[i,1]=max(counts[i,1],v[1])
        counts[i,2:5]+=v[2:]
        counts[i,5]=max(counts[i,5],depth)
    if not extra:return []
    if depth==4:return extra
    a=h/2
    return sorted(set(solve(extra,x-a,a,depth+1)+solve(extra,x+a,a,depth+1)))
 bad=solve(range(71),zero,one,0)
 return bad,[int(counts[:,0].sum()),int(counts[:,1].max()),*counts[:,2:5].sum(axis=0).tolist(),int(counts[:,5].max())]

def modified(raw,j,k):
    matches=[a for a in patches if a[4]-a[5]-2<=min(j,239-j)<a[4]+a[5]+2 and a[6]-2<=k<a[6]+3]
    if not matches:return False,p.quartics(raw,j,k)[2]
    assert len(matches)==1
    key,arc,zsha,sha,p.ctr,p.width,p.ka,where=matches[0]
    p.kl,p.kb,p.kr=p.ka-2,p.ka+1,p.ka+3
    p.mesh=c.cfg['mesh']
    p.center=(p.mesh[p.ka]+p.mesh[p.kb])/2 if where=='auto' else A(where)
    p.knots=[row for row,_ in records[key]]
    p.X=[np.asarray(z,dtype=np.int64) for _,z in records[key]]
    assert all(x.shape==(8,3) for x in p.X)
    assert all(0<=t<284 for _,t in p.knots)
    return True,p.modified(raw,j,k)[2]

def worker(group):
    p.cache.clear()
    result=[]
    for j in group:
        raw=p.full(j)
        Z=material(j,change)
        counts=Counter()
        for k in range(102):
            patch,frames=modified(raw,j,k)
            T=[z[6*k:6*k+6] for z in Z]
            Y=add(frames[-1][-1],T)
            for ppm in [93,95,100,110,125]:
                bad,stats=compare(Y,frames,k,ppm)
                if not bad:break
            if bad:ppm=0
            result.append([j,k,patch,ppm,bad,stats])
            counts[ppm]+=1
        report("STRIP",angle=j,counts=counts,elapsed=time.monotonic()-start)
    return result

def main():
    global change,records
    p.initialize(sys.argv[4])
    prepare()
    records=restore()
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    ids=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    knots=[c.cfg['fine'][i] for i in sorted(set(ids+list(range(0,17))+list(range(69,81))))]
    with np.load('target-surface.npz',allow_pickle=False) as z:
        x=z['y']
        assert z['angular']==40 and np.array_equal(knots,z['knots'])
        assert hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()=='b6c9a8a0668f06c97b0c0ddd53d9c81f383aef1b45c20c374608850a6d3cb933'
    change=read_map(x,knots)
    part=int(os.environ['PATCH'])
    groups=[list(range(6*g,6*g+6)) for g in range(40) if g%5==part]
    report("READY",part=part,groups=groups,elapsed=time.monotonic()-start)
    rows=[]
    with mp.get_context('fork').Pool(4) as pool:
        for block in pool.imap_unordered(worker,groups):rows.extend(block)
    assert sorted((j,k) for j,k,*_ in rows)==[(j,k) for group in groups for j in group for k in range(102)]
    bad=[v for v in rows if not v[3]]
    data=json.dumps(sorted(rows),sort_keys=True,separators=(',',':')).encode()
    Path('whole-history.json').write_bytes(data)
    report("RESULT",part=part,cells=len(rows),changes=sum(v[2] for v in rows),
           prices=Counter(v[3] for v in rows),bad=len(bad),first=bad[:3],
           leaves=sum(v[-1][0] for v in rows),elapsed=time.monotonic()-start,
           sha=hashlib.sha256(data).hexdigest())
    assert not bad
if __name__=='__main__':main()

# Seats zero and one use exactly the same coefficient test as three.
