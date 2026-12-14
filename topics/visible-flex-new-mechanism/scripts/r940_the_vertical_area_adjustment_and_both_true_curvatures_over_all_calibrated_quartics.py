"""Check both principal curvatures and the area derivative for the
vertical field on the real three-edge calibration of the quartic film.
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


cpp=r'''
namespace area {
constexpr int nr=8,na=2,nt=4;
using Cell=I[6];
struct Slice{Cell p[6][4];};
using Grid=Cell[nr][na];
void unpack(Jet* d,const double*& vals,I multiplier){
 I third=reciprocal(I(3.));
 for(int j=0;j<15;j++)for(int i=0;i<6;i++){
  I a[5];
  for(I& x:a){
   assert(std::isfinite(vals[0])&&std::isfinite(vals[1])&&vals[0]<=vals[1]);
   x=I(vals[0],vals[1])*multiplier;vals+=2;
  }
  Jet* p=d+i*4;
  p[0][j]=a[0]-a[1]+a[2]-a[3]+a[4];
  p[1][j]=a[0]-(a[1]+a[2])*third+a[3]+a[4];
  p[2][j]=a[0]+(a[1]-a[2])*third-a[3]+a[4];
  p[3][j]=a[0]+a[1]+a[2]+a[3]+a[4];
 }
}
void split(const Slice& u,Slice* out,int n,bool angular){
 if(n==1){out[0]=u;return;}
 Slice l,r;
 int m=angular?4:6;
 for(int k=0;k<6;k++)for(int i=0;i<24/m;i++){
  I a[6];
  for(int j=0;j<m;j++)a[j]=angular?u.p[i][j][k]:u.p[j][i][k];
  for(int j=0;j<m;j++){
   if(angular){l.p[i][j][k]=a[0];r.p[i][m-1-j][k]=a[m-1-j];}
   else{l.p[j][i][k]=a[0];r.p[m-1-j][i][k]=a[m-1-j];}
   for(int p=0;p+1<m-j;p++)a[p]=(a[p]+a[p+1])*.5;
  }
 }
 split(l,out,n/2,angular);
 split(r,out+n/2,n/2,angular);
}
void build(const Jet* d,Grid& result){
 Slice s,u[nr];
 for(int i=0;i<24;i++)for(int k=0;k<6;k++)s.p[i/4][i%4][k]=d[i][k];
 split(s,u,nr,false);
 for(int r=0;r<nr;r++){
  Slice v[na];split(u[r],v,na,true);
  for(int a=0;a<na;a++)for(int k=0;k<6;k++){
    I x=v[a].p[0][0][k];
    for(int h=0;h<6;h++)for(int j=0;j<4;j++)x=unite(x,v[a].p[h][j][k]);
    result[r][a][k]=x;
  }
 }
}
void separate(const I* y,I* out,int length){
 if(length==1){
  I t=y[0];
  for(int i=1;i<5;i++)t=unite(t,y[i]);
  *out=t;
  return;
 }
 I a[5],b[5],v[5];
 for(int i=0;i<5;i++)v[i]=y[i];
 for(int i=0;i<5;i++){
  a[i]=v[0];b[4-i]=v[4-i];
  for(int j=0;j<4-i;j++)v[j]=(v[j]+v[j+1])*.5;
 }
 separate(a,out,length/2);
 separate(b,out+length/2,length/2);
}
I derivative(I* f,I du,I dv,I lambda){
 f[2]=f[2]+lambda*du;f[5]=f[5]+lambda*dv;
 I w[3];cross3(f,f+3,w);
 I den=dot(w,w);assert(den.l>0.);
 I x=f[1]*dv-f[4]*du,y=f[3]*du-f[0]*dv;
 return (w[0]*x+w[1]*y)*reciprocal(rt(den));
}
extern "C" int full_box(const double* vals,const double* params,double* sums,long long* counts){
 auto read=[&](){I y(params[0],params[1]);assert(y.l<=y.h);params+=2;return y;};
 I multiplier=read(),lambda=read(),radius=read(),effect[5],grad[nr][na][2];
 for(int i=0;i<5;i++)effect[i]=lambda*read();
 for(int r=0;r<nr;r++)for(int a=0;a<na;a++)for(int i=0;i<2;i++)grad[r][a][i]=read();
 int misses=0;
 for(int j=0;j<71;j++){
   Jet d[120];Grid u[5];
   for(int t=0;t<5;t++){
     unpack(d+24*t,vals,multiplier);build(d+24*t,u[t]);
   }
   for(int i=0;i<120;i++)for(int k=0;k<5;k++)d[i][3*k+2]=d[i][3*k+2]+effect[k];
   if(!tree(d,5,radius,0,0,0,0,counts+4*j)){counts[4*j]=-1;++misses;}
   I total[nt];
   for(int r=0;r<nr;r++)for(int a=0;a<na;a++){
     I z[nt][6];
     for(int k=0;k<6;k++){
       I q[5],s[nt];
       for(int t=0;t<5;t++)q[t]=u[t][r][a][k];
       separate(q,s,nt);
       for(int i=0;i<nt;i++)z[i][k]=s[i];
     }
     for(int i=0;i<nt;i++)total[i]=total[i]+derivative(z[i],grad[r][a][0],grad[r][a][1],lambda);
   }
   for(int i=0;i<nt;i++){
     I value=total[i]*I(1./(nr*na));
     *sums++=value.l;*sums++=value.h;
   }
 }
 return misses;
}
}
'''
def prepare():
 global native
 c.csrc+=g.cpp[:g.cpp.index('extern "C" int certify')]+cpp
 c.prepare()
 native=ctypes.CDLL('./guard.so').full_box
 native.argtypes=[ctypes.c_void_p]*4
 native.restype=ctypes.c_int

def field(j,k):
 mesh=c.cfg['mesh'];a,b=mesh[k:k+2]
 C=c.cfg['C'];L=c.cfg['L'];h=c.cfg['h']
 rho=one-(a+b)/2
 def jet(r,n,l,m):
    v=(a+(b-a)*r/n).union(a+(b-a)*(r+1)/n)
    angle=((2*j+2*one*l/m)*h).union((2*j+2*one*(l+1)/m)*h)
    z=(v-A('.66'))/A('.26')
    u=one-z*z
    if u.upper()<=zero:u=zero
    elif u.lower()<zero:u=zero.union(u.upper())
    s=(angle*2).sin();b0=(angle*2).cos()
    p=u**3;dp=-6*z*u**2/A('.26');ddp=(-6*u**2+24*z*z*u)/A('.26')**2
    q=s**4;dq=8*s**3*b0;ddq=48*s**2*b0**2-16*s**4
    return [dp*q/L,p*dq/(C*rho),ddp*q/(L*L),(dp+p/rho)*dq/(L*C*rho),
            (p*ddq-(one-v)*dp*q)/(C*rho)**2]
 out=[(c.unit*A('.000036')).exp(),c.unit*A('.00034'),A('.298648')]
 out+=jet(0,1,0,1)
 for r in range(8):
  for l in range(2):out+=jet(r,8,l,2)[:2]
 return c.native_data(out),16*h*L*C*rho*(b-a)

def worker(group):
 p.cache.clear()
 sums=[zero]*284
 bad=[];rows=[]
 for j in group:
    raw=p.full(j)
    for k in spans:
       patch,frames=modified(raw,j,k)
       data=(u for link in frames for X in link for u in g.polynomials(X,k))
       buf=c.native_data(g.affine_angle(data))
       assert len(buf)==355*90*10
       info,scale=field(j,k)
       ans=np.full((284,2),np.nan)
       counts=np.zeros((71,4),dtype=np.int64)
       misses=native(buf.ctypes.data,info.ctypes.data,ans.ctypes.data,counts.ctypes.data)
       assert np.isfinite(ans).all() and np.all(ans[:,0]<=ans[:,1])
       assert misses==np.count_nonzero(counts[:,0]<0)
       for t in np.flatnonzero(counts[:,0]<0):bad.append((j,k,int(t)))
       rows.append([j,k,patch,int(counts[:,0].clip(min=0).sum()),counts[:,1:].max(axis=0).tolist()])
       for i,(left,right) in enumerate(ans):sums[i]+=scale*c.exact(left).union(c.exact(right))
    report('ANGLE',angle=j,bad=len(bad),first=bad[:3],elapsed=time.monotonic()-start)
 return rows,bad,[(str(x.lower()),str(x.upper())) for x in sums]

def main():
 global records,spans
 p.initialize(sys.argv[4])
 prepare()
 records=restore()
 mesh=c.cfg['mesh']
 spans=[k for k in range(102) if not (mesh[k]>=A('.92') or mesh[k+1]<=A('.4'))]
 assert 0<min(spans)<max(spans)<101
 report('BAND',spans=spans,bounds=[str(mesh[min(spans)]),str(mesh[max(spans)+1])])
 groups=[list(range(6*i,6*i+6)) for i in range(40)]
 tot=[zero]*284;bad=[];rows=[]
 with mp.get_context('fork').Pool(4) as pool:
  for clauses,misses,table in pool.imap(worker,groups):
   rows+=clauses;bad+=misses
   for i,(a,b) in enumerate(table):tot[i]+=A(a).union(A(b))
 assert [(j,k) for j,k,*_ in rows]==[(j,k) for j in range(240) for k in spans]
 data=json.dumps(dict(rows=rows,bad=bad,derivative=[(str(z.lower()),str(z.upper())) for z in tot]),
    separators=(',',':')).encode()
 Path('vertical.json').write_bytes(data)
 report('RESULT',cells=len(rows),changed=sum(x[2] for x in rows),sha=hashlib.sha256(data).hexdigest(),
    leaves=sum(x[3] for x in rows),bad=len(bad),first=bad[:8],minimum=str(min(x.lower() for x in tot)),
    maximum=str(max(x.upper() for x in tot)),elapsed=time.monotonic()-start)
if __name__=='__main__':main()