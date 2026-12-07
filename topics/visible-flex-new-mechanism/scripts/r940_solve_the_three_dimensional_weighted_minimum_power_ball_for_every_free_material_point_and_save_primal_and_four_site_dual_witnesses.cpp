#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <limits>
#include <stdexcept>
#include <vector>
using I=std::int64_t;
using V=std::array<double,3>;
double dot(V a,V b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
V sub(V a,V b){for(int k=0;k<3;++k)a[k]-=b[k];return a;}
struct Sol { V y{};std::array<int,4> ids{-1,-1,-1,-1};std::array<double,4>w{};double dual=-1.e200;int n=0; };
bool solve(double a[3][4],int n,double* x){
    for(int i=0;i<n;++i){int p=i;for(int j=i+1;j<n;++j)if(std::abs(a[j][i])>std::abs(a[p][i]))p=j;
        if(std::abs(a[p][i])<1.e-13)return false;
        for(int j=i;j<=n;++j)std::swap(a[i][j],a[p][j]);
        double den=a[i][i];for(int j=i;j<=n;++j)a[i][j]/=den;
        for(int r=0;r<n;++r)if(r!=i){double f=a[r][i];for(int j=i;j<=n;++j)a[r][j]-=f*a[i][j];}}
    for(int i=0;i<n;++i)x[i]=a[i][n];return true;
}
double power(V y,V h,double r2){V u=sub(y,h);return dot(u,u)-r2;}
Sol subproblem(std::array<int,5> a,int n,const std::vector<V>& c,const std::vector<double>& r2){
    Sol best;
    for(int mask=1;mask<(1<<n);++mask){
        const int m=__builtin_popcount(static_cast<unsigned>(mask));if(m>4)continue;
        Sol s;s.n=m;int z=0;for(int i=0;i<n;++i)if(mask>>i&1)s.ids[z++]=a[i];auto b=c[s.ids[0]];
        V d[3]{};double M[3][4]{},coef[3]{};for(int k=0;k<m-1;++k)d[k]=sub(c[s.ids[k+1]],b);
        for(int i=0;i<m-1;++i){for(int j=0;j<m-1;++j)M[i][j]=2*dot(d[i],d[j]);M[i][m-1]=dot(d[i],d[i])+r2[s.ids[0]]-r2[s.ids[i+1]];}
        if(!solve(M,m-1,coef))continue;s.w[0]=1;for(int i=0;i<m-1;++i){s.w[0]-=coef[i];s.w[i+1]=coef[i];}
        if(*std::min_element(s.w.begin(),s.w.begin()+m)<-1.e-13)continue;
        double sum=0;for(int i=0;i<m;++i){s.w[i]=std::max(s.w[i],0.);sum+=s.w[i];}
        for(int i=0;i<m;++i){s.w[i]/=sum;for(int k=0;k<3;++k)s.y[k]+=s.w[i]*c[s.ids[i]][k];}
        s.dual=0;for(int i=0;i<m;++i)s.dual+=s.w[i]*power(s.y,c[s.ids[i]],r2[s.ids[i]]);
        if(s.dual>best.dual)best=s;
    }return best;
}
Sol all(const std::vector<V>& c,const std::vector<double>& r2,double& hi){
    int id=std::min_element(r2.begin(),r2.end())-r2.begin();std::array<int,5> a{id,-1,-1,-1,-1};
    Sol s=subproblem(a,1,c,r2);
    for(int it=0;it<75;++it){hi=-1.e200;int j=0;
        for(int k=0;k<(int)c.size();++k){double p=power(s.y,c[k],r2[k]);if(p>hi){hi=p;j=k;}}
        if(hi-s.dual<3.e-11)return s;
        for(int k=0;k<s.n;++k)a[k]=s.ids[k];if(std::find(a.begin(),a.begin()+s.n,j)!=a.begin()+s.n)return s;
        a[s.n]=j;Sol p=subproblem(a,s.n+1,c,r2);
        if(p.dual<=s.dual+2.e-14)return s;s=p;
    }
    hi=-1.e200;for(int k=0;k<(int)c.size();++k)hi=std::max(hi,power(s.y,c[k],r2[k]));return s;
}
template<class T>void read(std::ifstream& f,T* p,std::size_t n){f.read(reinterpret_cast<char*>(p),sizeof(T)*n);if(!f)throw std::runtime_error("unexpected input end");}
int main(int argc,char** argv){
    if(argc!=3)throw std::runtime_error("input and output expected");
    std::ifstream f(argv[1],std::ios::binary);std::ofstream o(argv[2],std::ios::binary);I hdr[4];read(f,hdr,4);
    const I nt=hdr[0],n=hdr[1],K=hdr[2],Q=hdr[3];if(nt<1||K<4||n<1||Q<1)throw std::runtime_error("tuple dimensions");
    std::vector<std::array<I,3>> C(nt*K);read(f,C.data(),nt*K);std::vector<I> er(nt*K),lo(n*K),hi(n*K);read(f,er.data(),nt*K);read(f,lo.data(),n*K);read(f,hi.data(),n*K);
    std::vector<V> c(K);std::vector<double> r2(K);
    for(I t=0;t<nt;++t){for(I j=0;j<K;++j)for(int k=0;k<3;++k)c[j][k]=double(C[t*K+j][k])/Q;
        for(I i=0;i<n;++i)for(int role=0;role<2;++role){
            for(I j=0;j<K;++j){I r=role?hi[i*K+j]+er[t*K+j]:std::max<I>(0,lo[i*K+j]-er[t*K+j]);double x=double(r)/Q;r2[j]=x*x;}
            double upper=0;Sol s=all(c,r2,upper);double out[14]={s.y[0],s.y[1],s.y[2],s.dual,upper,double(s.n)};
            for(int k=0;k<4;++k){out[6+k]=s.ids[k];out[10+k]=s.w[k];}
            o.write(reinterpret_cast<const char*>(out),sizeof(out));
        }
    }
    if(!o)throw std::runtime_error("failed output");
}
