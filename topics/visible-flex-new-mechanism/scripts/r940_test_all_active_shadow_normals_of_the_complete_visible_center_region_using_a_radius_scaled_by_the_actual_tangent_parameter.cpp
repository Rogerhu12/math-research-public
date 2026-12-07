// Check the complete proximal-normal inequality on every possible center cube.
// Include the immutable integer BVH and exact segment query, with a different entry point.
#define main original_classification_main
#include "voxel.cpp"
#undef main
#include <string>
#include <sstream>
using D3=std::array<long double,3>;
const I U=10000000,B=9800000,S=9720000;
I ceilroot(I x){I u=root(x);return u*u==x?u:u+1;}
I ceildiv(W x,I y){return (I)((x+y-1)/y);}
void nearby(int node,V x,I xx,I err,vector<int>& ids){
 auto &k=tree[node];if(!hits(x,xx,k.mid,B+err+k.span+k.maxe+2))return;
 if(k.l<0){for(int i=k.begin;i<k.end;++i)if(hits(x,xx,sites[i].b,B+err+sites[i].e+2))ids.push_back(i);return;}
 nearby(k.l,x,xx,err,ids);nearby(k.r,x,xx,err,ids);
}
struct Row{V p;I e,t,dl,hi;D3 n;};
long double dotd(D3 a,D3 b){long double z=0;for(int i=0;i<3;i++)z+=a[i]*b[i];return z;}
D3 normd(D3 a){long double z=sqrtl(dotd(a,a));if(z<1.e-20L)return {1,0,0};for(auto& k:a)k/=z;return a;}
V choose(D3 a){a=normd(a);V e;for(int j=0;j<3;j++)e[j]=llroundl(a[j]*U);I n=dot(e,e);if(n<(U-2)*(U-2)||n>(U+2)*(U+2))throw std::runtime_error("direction normalization");return e;}
I checked(V E,const vector<Row>& rows,V dx,I err,bool ambient){
 if(ambient&&dot(E,dx)<-U*(S-err-16))return -1;
 I count=0;for(auto& v:rows){V diff;for(int k=0;k<3;k++){I f=(I)((W)B*E[k]/U);diff[k]=f-v.p[k];}
 // p is integer truncation of b-t*x. Two vectors of three truncated coordinates cost <4 units;
 // normalizing E/U costs at most 2B/U; all rounding is covered by 8 units.
 I d=ceilroot(dot(diff,diff))+v.e+8;
 if((W)d*d*U>(W)2*B*((W)B*U-(W)S*v.hi))return 0;count++;}
 return count+1;
}
vector<Row> make_rows(const vector<int>& ids,V x,I x2,I dh){
 I au=ceilroot(x2),al=root(x2),dlo=std::max<I>(1,al-dh);dlo*=dlo;I dhi=(au+dh)*(au+dh);
 vector<Row> rows;rows.reserve(ids.size());
 for(int i:ids){V b=sites[i].b;I e=sites[i].e,xb=dot(x,b);
   I dn=dh*ceilroot(dot(b,b))+e*au+dh*e;
   I lo=xb<=dn?0:std::min<I>(U,(I)((W)U*(xb-dn)/dhi));
   I hi=xb+dn<=0?0:std::min<I>(U,ceildiv((W)U*(xb+dn),dlo));
   I tau=xb<=0?0:std::min<I>(U,(I)((W)U*xb/std::max<I>(1,x2)));
   V p;D3 v;for(int j=0;j<3;j++){p[j]=b[j]-(I)((W)tau*x[j]/U);v[j]=p[j];}
   I terr=std::max(std::llabs(tau-lo),std::llabs(hi-tau));
   I er=e+dh+ceildiv((W)terr*au,U);
   rows.push_back({p,er,tau,lo,hi,normd(v)});
 }return rows;
}
I accepted=0,empty=0,left=0,tested=0,deepest=0;std::ofstream bad;
void certify(V dx,I half,int dep){
 I dh=ceilroot(3*half*half),dd=dot(dx,dx);const I rad=19200000;
 if(dd>(rad+dh)*(rad+dh)){empty++;return;}V x;for(int j=0;j<3;j++)x[j]=M[j]+dx[j]-O[j];I aa=dot(x,x);
 if(blocks(0,x,aa,B-dh,-1)){empty++;return;}
 vector<int> ids;nearby(0,x,aa,dh,ids);
 if(ids.empty()){accepted++;return;}tested++;deepest=std::max<I>(dep,deepest);
 bool ambient=dd>=(rad-dh)*(rad-dh);
 auto rows=make_rows(ids,x,aa,dh);D3 e{};for(auto& l:rows)for(int j=0;j<3;j++)e[j]+=l.n[j]*std::pow((long double)l.hi/U,3);
 e=normd(e);
 auto test=[&](D3 a){return checked(choose(a),rows,dx,dh,ambient)>0;};
 if(test(e)){accepted++;return;}
 // A numerical proposal only; every successful direction is rechecked using integers above.
 D3 best=e;long double bestval=-1.e9L;
 for(int it=0;it<35;it++){long double weakest=2;D3 w=e;
   for(const auto &v:rows){long double y=dotd(e,v.n)-(long double)S/B*v.hi/U-(long double)v.e/B*.20L;if(y<weakest){weakest=y;w=v.n;}}
   if(ambient){D3 b={(long double)dx[0],(long double)dx[1],(long double)dx[2]};b=normd(b);long double val=dotd(e,b)+(long double)S/rad;if(val<weakest){weakest=val;w=b;}}
   if(weakest>bestval){bestval=weakest;best=e;}
   long double f=.5L/(1+.13L*it);for(int j=0;j<3;j++)e[j]+=f*w[j];e=normd(e);
 }
 if(test(best)){accepted++;return;}
 if(dep>=2||bestval<-.08L){left++;if(left<=350000)bad<<dx[0]<<" "<<dx[1]<<" "<<dx[2]<<" "<<half<<" "<<dep<<" "<<ambient<<" "<<ids.size()<<" "<<(double)bestval<<"\n";return;}
 for(int i:{-1,1})for(int j:{-1,1})for(int k:{-1,1})certify({dx[0]+i*half/2,dx[1]+j*half/2,dx[2]+k*half/2},half/2,dep+1);
}
int main(int argc,char**argv){
 if(argc!=5)return 2;std::ifstream f(argv[1]);int n;f>>n;for(int i=0;i<n;i++){Ball q;f>>q.b[0]>>q.b[1]>>q.b[2]>>q.e;if(!f||q.e<0||q.e>85000)return 3;q.b=sub(q.b,O);sites.push_back(q);}build(0,n);
 I h=std::stoll(argv[3]);if(h%8)return 4;
 int w=(19200000+root(3*(h/2)*(h/2))+1)/h+1;std::ifstream grid(argv[2],std::ios::binary);bad.open(argv[4]);I count=0;
 for(int i=-w;i<=w;i++)for(int j=-w;j<=w;j++)for(int k=-w;k<=w;k++){int z=grid.get();if(z<0)return 5;if(z&1){certify({i*h,j*h,k*h},h/2,0);count++;}}
 if(grid.peek()!=EOF)return 6;std::cout<<"{\"whole_input\":"<<count<<",\"accepted\":"<<accepted<<",\"proved_empty\":"<<empty<<",\"unresolved\":"<<left<<",\"active_nodes\":"<<tested<<",\"max_depth\":"<<deepest<<"}\n";
}
