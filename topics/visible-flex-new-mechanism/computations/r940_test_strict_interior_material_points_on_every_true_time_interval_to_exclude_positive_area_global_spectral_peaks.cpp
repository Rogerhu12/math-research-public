// For each material quintic cell and each original smoothstep interval, prove that at least
// one actual point has both eigenvalues strictly inside a known achieved error.
#include <array>
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>
#include <iomanip>
#include <sstream>
#include <string>
using std::array;
using std::vector;
struct Z{
    array<uint64_t,8> limb{};int n=0;bool minus=false;
    Z(int64_t x=0){if(x){minus=x<0;limb[0]=minus?uint64_t(0)-uint64_t(x):uint64_t(x);n=1;}}
    void trim(){while(n&&!limb[n-1])--n;if(!n)minus=false;}
    static int magnitude(const Z&a,const Z&b){
        if(a.n!=b.n)return a.n>b.n?1:-1;
        for(int i=a.n-1;i>=0;i--)if(a.limb[i]!=b.limb[i])return a.limb[i]>b.limb[i]?1:-1;
        return 0;
    }
    friend Z operator-(Z x){if(x.n)x.minus=!x.minus;return x;}
    friend Z operator+(const Z&a,const Z&b){
        Z c;
        if(a.minus==b.minus){
            c.n=std::max(a.n,b.n);c.minus=a.minus;unsigned __int128 carry=0;
            for(int i=0;i<c.n;i++){carry+=(unsigned __int128)a.limb[i]+b.limb[i];c.limb[i]=uint64_t(carry);carry>>=64;}
            if(carry){if(c.n==8)throw std::overflow_error("fixed integer sum");c.limb[c.n++]=uint64_t(carry);}
        }else{
            int order=magnitude(a,b);if(!order)return c;
            const Z&x=order>0?a:b;const Z&y=order>0?b:a;c.n=x.n;c.minus=x.minus;uint64_t borrow=0;
            for(int i=0;i<c.n;i++){
                unsigned __int128 sub=(unsigned __int128)y.limb[i]+borrow;
                borrow=(unsigned __int128)x.limb[i]<sub;c.limb[i]=uint64_t((unsigned __int128)x.limb[i]-sub);
            }
            c.trim();
        }
        return c;
    }
    friend Z operator-(const Z&a,const Z&b){return a+(-b);}
    friend Z operator*(const Z&a,const Z&b){
        Z c;if(!a.n||!b.n)return c;c.minus=a.minus!=b.minus;c.n=std::min(8,a.n+b.n);
        for(int i=0;i<a.n;i++){
            unsigned __int128 carry=0;
            for(int j=0;j<b.n;j++){
                int k=i+j;unsigned __int128 prod=(unsigned __int128)a.limb[i]*b.limb[j];
                if(k>=8){if(prod||carry)throw std::overflow_error("fixed integer product");continue;}
                unsigned __int128 value=prod+c.limb[k]+carry;
                c.limb[k]=uint64_t(value);carry=value>>64;
            }
            if(carry){int k=i+b.n;if(k>=8)throw std::overflow_error("fixed integer carry");c.limb[k]=uint64_t(carry);}
        }
        c.trim();return c;
    }
    Z& operator+=(const Z&b){*this=*this+b;return *this;}
    friend bool operator>(const Z&a,const Z&b){
        if(a.minus!=b.minus)return b.minus;int k=magnitude(a,b);return a.minus?k<0:k>0;
    }
    std::string hexadecimal()const{
        if(!n)return "0";std::ostringstream o;if(minus)o<<"-";o<<std::hex<<limb[n-1];
        for(int i=n-2;i>=0;i--)o<<std::setw(16)<<std::setfill('0')<<limb[i];return o.str();
    }
};
int test_integers(){
    int64_t a,b,c,d;while(std::cin>>a>>b>>c>>d){
        Z h=Z(a)*b-Z(c)*d,k=Z(a)*c+Z(b)*d,v=(h*h-k*k)*(h*k);
        std::cout<<v.hexadecimal()<<" "<<(h>k)<<" "<<(k>h)<<"\n";
    }
    return std::cin.eof()?0:2;
}
constexpr int nx=97, ny=101, sz=nx*ny, ns=436;
using Raw=array<int32_t,3>;
using D=array<array<int64_t,3>,2>;
using G=array<Z,3>;
struct Laws{G old,middle,last,reference;};
int wrap(int j,int n){int r=j%n;return r<0?r+n:r;}
int binom(int n,int k){int a=1;for(int i=1;i<=k;i++)a=a*(n-i+1)/i;return a;}
int64_t power(int x,int k){int64_t z=1;while(k--)z*=x;return z;}
struct Stencil{array<array<int64_t,6>,2> v{},d{};Stencil(){
    for(int h=0;h<=1;h++)for(int i=0;i<6;i++)for(int j=0;j<=6;j++){
        int x=std::max(0,h+6-2*(i-2)-2*j);int c=(j%2?-1:1)*binom(6,j);
        v[h][i]+=c*power(x,5);d[h][i]+=c*power(x,4);
    }
    for(int h=0;h<2;h++){
        int64_t a=0,b=0;for(int i=0;i<6;i++){a+=v[h][i];b+=d[h][i];}
        if(a!=3840||b!=0)throw std::logic_error("dyadic cardinal basis");
    }
}} st;
D tangent(const vector<Raw>&K,int x,int y){
    D out{};int i=x/2,j=y/2,h=x%2,g=y%2;
    for(int d=0;d<2;d++)for(int t=0;t<3;t++){
        __int128 z=0;
        for(int a=0;a<6;a++)for(int b=0;b<6;b++){
            int64_t w=d==0?nx*st.d[h][a]*st.v[g][b]:ny*st.v[h][a]*st.d[g][b];
            z+=(__int128)w*K[wrap(i+a-2,nx)*ny+wrap(j+b-2,ny)][t];
        }
        if(z<=-((__int128)1<<60)||z>=((__int128)1<<60))throw std::overflow_error("actual control derivative");
        out[d][t]=(int64_t)z;
    }
    return out;
}
G two_gram(const D&A,const D&B){
    G z{};
    for(int i=0,k=0;i<2;i++)for(int j=i;j<2;j++,k++)for(int c=0;c<3;c++)z[k]+=Z(A[i][c])*B[j][c]+Z(B[i][c])*A[j][c];
    return z;
}
G original(const D&A,const D&B){
    auto a=two_gram(A,A),b=two_gram(B,B);for(int i=0;i<3;i++)a[i]=(a[i]+b[i])*1153413;return a;
}
bool pos(const G&a){return a[0]>0&&a[2]>0&&a[0]*a[2]>a[1]*a[1];}
bool interior(const Laws&q,int lo,int hi,int d){
    // The reference is 1153413*(G0+G435)/2^21. The common derivative denominator
    // 3840*384*2^28 cancels. G(a,b) below is twice the symmetric mixed Gram.
    const int64_t ca=int64_t(2000)*(1<<21),dd=int64_t(d)*d;
    auto test=[&](int a,int b,bool upper){
        int x=(d-a)*(d-b),y=a*(d-b)+b*(d-a),z=a*b;G low,high;
        for(int j=0;j<3;j++){
            Z v=ca*(x*q.old[j]+y*q.middle[j]+z*q.last[j]);Z h=dd*q.reference[j];
            low[j]=v-1259*h;high[j]=2741*h-v;
        }
        return pos(low)&&(!upper||pos(high));
    };
    return test(lo,lo,true)&&test(hi,hi,true)&&test(lo,hi,false);
}
void fill(const vector<Raw>&K,vector<D>&T){
    #pragma omp parallel for num_threads(3)
    for(int i=0;i<sz;i++)T[i]=tangent(K,2*(i/ny),2*(i%ny));
}
struct Count{long long terminal=0,unresolved=0;int maxdepth=0;};
void split(const vector<Laws>&sites,int lo,int hi,int d,int depth,Count&c){
    for(auto&v:sites)if(interior(v,lo,hi,d)){c.terminal++;c.maxdepth=std::max(depth,c.maxdepth);return;}
    if(depth>=9){c.unresolved++;return;}
    split(sites,2*lo,lo+hi,d*2,depth+1,c);split(sites,lo+hi,2*hi,d*2,depth+1,c);
}
int main(int argc,char**argv){
    if(argc==2&&std::string(argv[1])=="--verify-arithmetic")return test_integers();
    std::ifstream f("null-peak-worlds.i32",std::ios::binary);
    auto read=[&](vector<Raw>&v){f.read(reinterpret_cast<char*>(v.data()),sz*sizeof(Raw));if(!f)throw std::runtime_error("truncated physical net");};
    static_assert(sizeof(Raw)==12);
    vector<Raw> r0(sz),r1(sz),a(sz),b(sz);read(r0);read(r1);read(a);
    vector<D> t0(sz),t1(sz),ta(sz),tb(sz);fill(r0,t0);fill(r1,t1);fill(a,ta);vector<G> h(sz);
    for(int i=0;i<sz;i++)h[i]=original(t0[i],t1[i]);
    std::ofstream out("world/strict-interior-material-spectral-points-by-original-time-interval.txt");
    for(int k=0;k<ns-1;k++){
        read(b);fill(b,tb);vector<Laws> site(sz);vector<unsigned char> good(sz);
        #pragma omp parallel for num_threads(3)
        for(int n=0;n<sz;n++){site[n]={two_gram(ta[n],ta[n]),two_gram(ta[n],tb[n]),two_gram(tb[n],tb[n]),h[n]};good[n]=interior(site[n],0,1,1);}
        long long corners=0,leaves=0,left=0;int deepest=0;
        #pragma omp parallel for schedule(dynamic,32) num_threads(3) reduction(+:corners,leaves,left) reduction(max:deepest)
        for(int n=0;n<sz;n++){
            int i=n/ny,j=n%ny;array<int,4> v={n,wrap(i+1,nx)*ny+j,i*ny+wrap(j+1,ny),wrap(i+1,nx)*ny+wrap(j+1,ny)};
            if(good[v[0]]||good[v[1]]||good[v[2]]||good[v[3]]){corners++;continue;}
            vector<Laws> extra;for(int q:v)extra.push_back(site[q]);
            for(auto off:array<array<int,2>,5>{{{1,0},{0,1},{1,1},{2,1},{1,2}}}){
                int x=2*i+off[0],y=2*j+off[1];auto a0=tangent(a,x,y),a1=tangent(b,x,y);
                extra.push_back({two_gram(a0,a0),two_gram(a0,a1),two_gram(a1,a1),original(tangent(r0,x,y),tangent(r1,x,y))});
            }
            Count c;split(extra,0,1,1,0,c);leaves+=c.terminal;left+=c.unresolved;deepest=std::max(deepest,c.maxdepth);
        }
        out<<k<<" "<<corners<<" "<<leaves<<" "<<left<<" "<<deepest<<std::endl;
        if(k%90==0)std::cout<<"spectral active-set cell test "<<k<<" "<<corners<<" "<<leaves<<" "<<left<<std::endl;
        a.swap(b);ta.swap(tb);
    }
    return f.peek()==std::ifstream::traits_type::eof()?0:3;
}
