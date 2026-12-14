"""Certify the same tensor for all times using metric coefficients
formed directly from the joint derivative Bernstein controls.
"""
import ctypes
import r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history as s
from r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history import (
 sys,Path,hashlib,json,Counter,np,A,one,zero,mp,report,time,start,c,
 initialize,panel,curves,jets,Poly)
from r940_preserve_the_principal_curvatures_of_the_moving_joint_trajectory_with_an_affine_lower_bound import affine_angle,transform

cpp=r'''
namespace full {
constexpr int links=142,angles=7,rad=11;
constexpr int nr=6,na=4;
struct V{I v[6];};
struct J{V p[nr][na];};
constexpr int choose(int n,int k){
 return k==0?1:(k>n/2?choose(n,n-k):choose(n-1,k-1)+choose(n-1,k));
}
I weight(int n,int i,int j){
 return I(choose(n,i)*choose(n,j))*reciprocal(I(choose(2*n,i+j)));
}
void unpack(J& y,const double*& v){
 const I third=reciprocal(I(3.));
 for(int i=0;i<6;i++)for(int j=0;j<nr;j++){
  I a[5];
  for(I& u:a){
   assert(std::isfinite(v[0])&&std::isfinite(v[1])&&v[0]<=v[1]);
   u=I(v[0],v[1]);v+=2;
  }
  V* p=y.p[j];
  p[0].v[i]=a[0]-a[1]+a[2]-a[3]+a[4];
  p[1].v[i]=a[0]-(a[1]+a[2])*third+a[3]+a[4];
  p[2].v[i]=a[0]+(a[1]-a[2])*third-a[3]+a[4];
  p[3].v[i]=a[0]+a[1]+a[2]+a[3]+a[4];
 }
}
inline I inner(const I* u,const I* v){
 return u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
}
struct Product{
 I w[nr][nr][na][na];
 Product(){
  for(int r=0;r<nr;r++)for(int t=0;t<nr;t++)
   for(int a=0;a<na;a++)for(int b=0;b<na;b++)
    w[r][t][a][b]=weight(5,r,t)*weight(3,a,b);
 }
 void add(const J& x,const J& y,I* all,I tau) const{
  for(int r=0;r<nr;r++)for(int t=0;t<nr;t++)
   for(int a=0;a<na;a++)for(int b=0;b<na;b++){
    const I* u=x.p[r][a].v;
    const I* v=y.p[t][b].v;
    I* z=all+(a+b)*::size+r+t;
    I f=tau*w[r][t][a][b];
    z[0]=z[0]+f*inner(u,v);
    z[rad]=z[rad]+f*inner(u,v+3);
    z[2*rad]=z[2*rad]+f*inner(u+3,v+3);
   }
 }
};
int tree(const I* all,I eps,int depth,int limit,long long* ct){
 bool good=true;
 for(int k:{0,6,3,1,5,2,4}){
  if(radial(all+k*::size,eps,I(0.),0,8,ct)){
   good=false;break;
  }
 }
 if(good){
  ct[6]=max(ct[6],(long long)depth);
  ++ct[7];return 0;
 }
 if(depth==limit)return 1;
 std::vector<I> m(2*angles*::size);
 I* l=m.data();I* r=l+angles*::size;
 for(int j=0;j<::size;j++)divide(all+j,l+j,r+j,angles,::size);
 return tree(l,eps,depth+1,limit,ct)||tree(r,eps,depth+1,limit,ct);
}
extern "C" int tensor(const double* buf,const double* eps,int lim,long long* ct){
 std::vector<I> out(angles*::size);
 Product weights;
 J target;unpack(target,buf);
 weights.add(target,target,out.data(),I(1.));
 int off=1;
 for(int side=0;side<2;side++){
  J old;unpack(old,buf);
  for(int i=0;i<43;i++){
   J next;unpack(next,buf);
   const J* p[]={&old,&next};
   for(int a=0;a<2;a++)for(int b=0;b<2;b++)
     weights.add(*p[a],*p[b],out.data()+(off+a+b)*33,weight(1,a,b));
   off+=3;old=next;
  }
 }
 for(int side=0;side<2;side++)for(int i=0;i<28;i++){
  J p[4];
  for(J& y:p)unpack(y,buf);
  for(int a=0;a<4;a++)for(int b=0;b<4;b++)
   weights.add(p[a],p[b],out.data()+(off+a+b)*33,weight(3,a,b));
  off+=7;
 }
 assert(off==651);
 for(int a=0;a<angles;a++){
  I* block=out.data()+a*::size;
  for(int j=33;j<::size;j++)block[j]=block[j]-block[j%33];
 }
 return tree(out.data(),I(eps[0],eps[1]),0,lim,ct);
}
}
'''
def prepare():
 global tensor
 c.csrc+=cpp
 s.prepare()
 tensor=ctypes.CDLL('./guard.so').tensor
 tensor.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p]
 tensor.restype=ctypes.c_int

def derivs(X,k,side):
 result=[]
 for i,d in enumerate(jets(X,k)[3:]):
  while len(d)<6:d=c.elevate(d)
  assert len(d)==6
  if side:
   # Argument reversal on the second half. Cartesian exchange
   # drops from the Gram entries. The angular column changes sign.
   d=[Poly([p[j]*((-1)**(j+int(i>=3))) for j in range(len(p))]) for p in d]
  result.extend(d)
 return result

def raw(first,second,j,k):
 W,A,P,_=curves(first,k,j)
 _,B,Q,_=curves(second,k,239-j)
 out=derivs(W,k,False)
 for side,Y in enumerate((A,B)):
  for X in Y:out.extend(derivs(X,k,side))
 for side,Y in enumerate((P,Q)):
  for link in Y:
   for X in link:out.extend(derivs(X,k,side))
 assert len(out)==313*36
 return out

def verify(data,ppm):
 eps=c.native_data([A(str(ppm))/1000000])
 stats=Counter()
 def test(center,width,depth):
  buf=c.native_data(affine_angle(transform(data,center,width)))
  assert len(buf)==313*36*10
  count=np.zeros(8,dtype=np.int64)
  code=tensor(buf.ctypes.data,eps.ctypes.data,2+depth,count.ctypes.data)
  if not code:
   stats['boxes']+=int(count[7]);stats['radial_tests']+=int(count[0])
   for name,value in zip(('radial','temporal','projection','angular','restart'),list(count[1:4])+[count[6],depth]):
    stats[name]=max(stats[name],int(value))
   return True
  if depth==3:return False
  h=width/2
  return test(center-h,h,depth+1) and test(center+h,h,depth+1)
 return test(zero,one,0),stats

def worker(pair):
 j,spans=pair
 a=panel(j);b=panel(239-j)
 ans=[]
 for k in spans:
  u=raw(a,b,j,k)
  ok,stats=verify(u,85)
  report('TEST',j=j,k=k,ok=ok,stats=stats,elapsed=time.monotonic()-start)
  ans.append((j,k,ok,stats))
 return ans

def main():
 initialize(sys.argv[4]);prepare()
 probes=[(48,[0,2,13,17,20,78,101]),(111,[74,76,78,101]),(60,[0,20,21,22,101]),
         (96,[2,70,76,78]),(23,[13,50,71,94,99]),(97,[41,42,79,95]),
         (1,[0,1,19,61,90]),(63,[0,50,75,100])]
 rows=[]
 with mp.get_context('fork').Pool(4) as pool:
  for group in pool.imap_unordered(worker,probes):rows.extend(group)
 data=json.dumps(sorted(rows),sort_keys=True).encode()
 report('TOTAL',count=len(rows),bad=[(j,k) for j,k,ok,s in sorted(rows) if not ok],
        sha256=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
