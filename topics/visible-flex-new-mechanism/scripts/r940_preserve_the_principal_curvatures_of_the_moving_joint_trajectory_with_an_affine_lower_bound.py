"""Exact interval geometry of the 72 physical controls. Measure
displacement on the whole material mesh. Protect both signs of
the true second form through an affine lower support of the Gram.
"""
from r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history import (
 sys,Path,hashlib,json,Counter,np,A,one,zero,mp,report,time,start,
 c,b,q,Poly,initialize,panel,curves)
import ctypes

cpp=r'''
struct Jet {
 I a[15];
 I& operator[](int j){return a[j];}
 const I& operator[](int j)const{return a[j];}
};
inline I dot(const I* a,const I* b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
inline double absolute(I a){return max(std::abs(a.l),std::abs(a.h));}
inline I length(const I* a,int n){
 I t;
 for(int i=0;i<n;i++){I m(absolute(a[i]));t=t+m*m;}
 return rt(I(t.h));
}
inline bool signs(const I* g,const I* x,I b){
 return pos(g[0]-b*x[0],g[1]-b*x[1],g[2]-b*x[2])
     && pos(g[0]+b*x[0],g[1]+b*x[1],g[2]+b*x[2]);
}
inline void cross3(const I* u,const I* v,I* w){
 for(int i=0;i<3;i++)w[i]=u[(i+1)%3]*v[(i+2)%3]-u[(i+2)%3]*v[(i+1)%3];
}
bool direct(const I* h,I b){
 I n[3];cross3(h,h+3,n);
 I d=dot(n,n);if(d.l<=0)return false;
 I a=rt(d),g[3]={a*dot(h,h),a*dot(h,h+3),a*dot(h+3,h+3)};
 I x[3];for(int r=0;r<3;r++)x[r]=dot(n,h+6+3*r);
 return signs(g,x,b);
}
bool bound(const Jet* d,int m,const I* v,I b){
 // Reference derivative frame, an arbitrary binary64 matrix.
 I L[6],T[6],n[3];
 for(int i=0;i<6;i++){L[i]=I(mid(v[i]));T[i]=v[i]-L[i];}
 const I* A=L;const I* B=L+3;
 I a=dot(A,A),s=dot(A,B),h=dot(B,B);
 I low=I(min(a.l,h.l))-I(absolute(s));
 if(low.l<=0)return false;
 I delta=length(T,6)*reciprocal(rt(low));
 if(delta.h>=1.)return false;
 cross3(A,B,n);I den=dot(n,n);
 if(den.l<=0.)return false;
 I inverse=reciprocal(rt(den));
 for(I& t:n)t=t*inverse;
 I W[3][2],error[3];
 for(int i=0;i<3;i++){
   const I* H=v+6+3*i;
   I t=dot(A,H),u=dot(B,H);
   W[i][0]=I(mid((h*t-s*u)*reciprocal(den)));
   W[i][1]=I(mid((a*u-s*t)*reciprocal(den)));
   I alpha(mid(dot(n,H))),r[3];
   for(int j=0;j<3;j++)r[j]=H[j]-W[i][0]*v[j]-W[i][1]*v[j+3]-alpha*n[j];
   I q=rt(I(2.))*delta*length(r,3)+delta*delta*I(absolute(alpha));
   error[i]=I(-q.h,q.h);
 }
 for(int p=0;p<m;p++){
   const I* U=d[p].a;const I* V=U+3;
   I g[3]={2.*dot(A,U)-a,dot(A,V)+dot(B,U)-s,2.*dot(B,V)-h};
   I xu=dot(n,U),xv=dot(n,V),x[3];
   for(int i=0;i<3;i++)x[i]=dot(n,U+6+3*i)-W[i][0]*xu-W[i][1]*xv+error[i];
   if(!signs(g,x,b))return false;
 }
 return true;
}
bool tree(const Jet* d,int nt,I b,int level,int na,int nr,int nu,long long* cnt){
 int m=nt*24;
 Jet v=d[0];
 for(int p=1;p<m;p++)for(int j=0;j<15;j++)v[j]=unite(v[j],d[p][j]);
 if(direct(v.a,b)||bound(d,m,v.a,b)){
   ++cnt[0];cnt[1]=max(cnt[1],(long long)na);
   cnt[2]=max(cnt[2],(long long)nr);cnt[3]=max(cnt[3],(long long)nu);
   return true;
 }
 if(level>=28)return false;
 // Choose one axis by widths. This choice is outside the proof.
 double span[3]={0.,0.,0.};
 int dim[]={4,6,nt},stride[]={1,4,24};
 for(int k=0;k<3;k++){
  int s=stride[k],n=dim[k];
  for(int i=0;i<m;i++)if((i/s)%n==0){
   for(int j=0;j<15;j++)for(int r=1;r<n;r++){
    double t=std::abs(mid(d[i+s*r][j])-mid(d[i][j]));
    span[k]=max(span[k],j<6?t:.12*t);
   }
  }
 }
 int k=0;for(int i=1;i<3;i++)if(span[i]>span[k])k=i;
 if(span[k]<1e-12)return false;
 int s=stride[k],n=dim[k];
 std::vector<Jet> box(2*m);Jet* l=box.data();Jet* r=l+m;
 for(int i=0;i<m;i++)if((i/s)%n==0){
  for(int j=0;j<15;j++){
   I h[6];for(int t=0;t<n;t++)h[t]=d[i+s*t][j];
   for(int t=0;t<n;t++){
    l[i+s*t][j]=h[0];r[i+s*(n-1-t)][j]=h[n-1-t];
    for(int u=0;u<n-1-t;u++)h[u]=(h[u]+h[u+1])*.5;
   }
  }
 }
 return tree(l,nt,b,level+1,na+(k==0),nr+(k==1),nu+(k==2),cnt)
     && tree(r,nt,b,level+1,na+(k==0),nr+(k==1),nu+(k==2),cnt);
}
extern "C" int certify(const double* vals,int nt,const double* radius,long long* cnt){
 assert(nt==2||nt==4);
 Jet d[96];I third=reciprocal(I(3.));
 for(int t=0;t<nt;t++)for(int j=0;j<15;j++)for(int i=0;i<6;i++){
  I a[5];
  for(I& x:a){
   assert(std::isfinite(vals[0])&&std::isfinite(vals[1])&&vals[0]<=vals[1]);
   x=I(vals[0],vals[1]);vals+=2;
  }
  Jet* p=d+t*24+i*4;
  p[0][j]=a[0]-a[1]+a[2]-a[3]+a[4];
  p[1][j]=a[0]-(a[1]+a[2])*third+a[3]+a[4];
  p[2][j]=a[0]+(a[1]-a[2])*third-a[3]+a[4];
  p[3][j]=a[0]+a[1]+a[2]+a[3]+a[4];
 }
 return tree(d,nt,I(radius[0],radius[1]),0,0,0,0,cnt);
}
'''
def prepare():
 global certify,radius
 c.csrc+=cpp;c.prepare()
 certify=ctypes.CDLL('./guard.so').certify
 certify.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p]
 certify.restype=ctypes.c_int
 radius=c.native_data([A('.2986652')])

def polynomials(X,k):
 a=one-c.cfg['mesh'][k];b0=one-c.cfg['mesh'][k+1]
 dv=a-b0;C=c.cfg['C'];L=c.cfg['L']
 rho=(a+b0)/2
 V=[[] for _ in range(5)]
 for x in X:
  u=c.grad(x,dv);p=c.grad(u,dv)
  angular=lambda row:[p.derivative()*(one/c.cfg['h']) for p in row]
  v=angular(x)
  d=c.zipsub(angular(v),c.mulh(u,a,b0))
  if k==101:
   z=c.zipadd(c.mulh(c.grad(v,dv),a,b0),v)
   v=c.down(v,dv)
   z=c.down(c.down(z,dv),dv)
   d=c.down(c.down(d,dv),dv)
   rho=one
  else:
   z=c.grad(v,dv)
   z=c.zipadd(c.elevate(z),[p*(one/rho) for p in v])
  for bucket,row,fac in zip(V,(u,v,p,z,d),(L,C*rho,L*L,L*C*rho,(C*rho)**2)):
   while len(row)<6:row=c.elevate(row)
   assert len(row)==6
   bucket.extend(r*(q.scale/fac) for r in row)
 return sum(V,[])

def affine_angle(P):
 for p in P:
  a=[p[i] if i<len(p) else zero for i in range(4)]
  # The residual is included in every angular Bernstein coefficient.
  yield from a
  yield (p-Poly(a))(c.unit) if len(p)>4 else zero

def transform(P,left,width):
 if left==zero and width==one:return P
 Q=Poly([left,width])
 def sub(p):
  x=Poly([zero])
  for i in range(len(p)-1,-1,-1):x=x*Q+p[i]
  return x
 return list(map(sub,P))

def run(U,k,stats,fail):
 def pack(X):
  p=polynomials(X,k)
  return p,c.native_data(affine_angle(p))
 def test(group,link,depth=0,center=zero,step=one):
  if depth==0:data=np.concatenate([buf for p,buf in group])
  else:data=np.concatenate([c.native_data(affine_angle(transform(p,center,step))) for p,buf in group])
  count=np.zeros(4,dtype=np.int64)
  assert len(data)==len(group)*900
  if certify(data.ctypes.data,len(group),radius.ctypes.data,count.ctypes.data):
   stats['leaves']+=int(count[0])
   for name,v in zip(('angular','radial','time'),count[1:]):
    stats[name]=max(stats[name],int(v))
   stats['extra']=max(stats['extra'],depth)
   return True
  if depth==6:return False
  h=step/2
  return test(group,link,depth+1,center-h,h) and test(group,link,depth+1,center+h,h)
 Z,aff,cub,B=U
 goal=A('.000107')
 top=0.
 for j,row in enumerate(B):
  v=sum(abs(b.enclosure([p(c.unit) for p in block])).upper()**2 for block in row)
  d=v.sqrt()*q.scale
  if not d<goal:fail.append(('movement',j,str(d)))
  top=max(top,float(d.upper()))
 old=pack(aff[0])
 for i,X in enumerate(aff[1:]):
  new=pack(X)
  if not test([old,new],i):fail.append(('focal',i))
  old=new
 # Enclose the actual cubic end controls too.
 for j,group in enumerate(cub):
  if not test(list(map(pack,group)),j+43):fail.append(('focal',j+43))
 return top

def worker(item):
 j,spans=item
 raw=panel(j)
 rows=[]
 for k in spans:
  stats=Counter();fail=[]
  d=run(curves(raw,k,j),k,stats,fail)
  report('CELL',j=j,k=k,top=d,bad=len(fail),errors=fail[:3],stats=stats,elapsed=time.monotonic()-start)
  rows.append((j,k,d,stats,fail))
 return rows

def main():
 initialize(sys.argv[4]);prepare()
 groups=[]
 probes=[(0,[0,1,13,14,18,101]),(110,[74,76,78,80,98,101]),(12,[0,13,14,15,16,100]),
         (2,[13,14,15,16,72]),(60,[20,21,22,75,100,101]),(80,[0,1,11,25,41,45]),
         (238,[0,1,14,36,77,99]),(95,[40,41,46,66,68,69]),(113,[33,71,74,80,95])]
 with mp.get_context('fork').Pool(4) as pool:
  for values in pool.imap_unordered(worker,probes):groups.extend(values)
 data=json.dumps(sorted(groups),sort_keys=True).encode()
 Path('enclosed-geometry.json').write_bytes(data)
 report('RESULT',count=len(groups),bad=sum(len(e) for j,k,d,s,e in groups),
        top=max(d for j,k,d,s,e in groups),leaves=sum(s['leaves'] for j,k,d,s,e in groups),
        sha256=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
