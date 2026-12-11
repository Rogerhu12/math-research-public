"""Integrate the actual changed torus area, harmonic trial lengths and trial energies on all spatial cells."""
from pathlib import Path
import subprocess
import directed_hodge,spline

MEASURES=r'''
constexpr int nm=6;
using Measures=array<I,nm>;
array<I,3> mob;
array<array<I,3>,3> affine;
I second_power(I x){return sq(x);}
Series second_power(Series x){return square(x);}
I positive_root(I x){return root(x);}
Series positive_root(Series x){return rad(x);}

template<class T> using Vec=array<T,3>;
template<class T> T norm2(const Vec<T>& q){
    return second_power(q[0])+second_power(q[1])+second_power(q[2]);
}
template<class T> T scalar(const Vec<T>& u,const Vec<T>& v){
    return u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
}
template<class T> Vec<T> product(const Vec<T>& u,const Vec<T>& v){
    Vec<T> r;for(int i=0;i<3;i++)r[i]=u[(i+1)%3]*v[(i+2)%3]-u[(i+2)%3]*v[(i+1)%3];return r;
}
template<class T> array<T,nm> evaluate(const array<Vec<T>,5>& v){
    auto x=v[4],tx=v[0],ty=v[1],wx=v[2],wy=v[3];
    T x2=norm2(x),w(I(1)),b2(length_sq(mob));Vec<T> z,diff;
    for(int i=0;i<3;i++) w=w-I(2)*mob[i]*x[i];
    w=w+b2*x2;
    for(int i=0;i<3;i++){z[i]=(x[i]-mob[i]*x2)/w;diff[i]=b2*x[i]-T(mob[i]);}
    auto transformed=[&](const Vec<T>& t){
        T xx=I(2)*scalar(x,t),dd=I(2)*scalar(diff,t);Vec<T> rr,ans{};
        for(int i=0;i<3;i++)rr[i]=(t[i]-mob[i]*xx-z[i]*dd)/w;
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)ans[i]=ans[i]+affine[i][j]*rr[j];
        return ans;
    };
    auto u=transformed(tx),t=transformed(ty);T j=positive_root(norm2(product(u,t)));
    Vec<T> l,m;
    for(int i=0;i<3;i++){l[i]=wx[0]*t[i]-wy[0]*u[i];m[i]=wx[1]*t[i]-wy[1]*u[i];}
    T ll=norm2(l),mm=norm2(m);
    return {j,positive_root(ll),positive_root(mm),ll/j,scalar(l,m)/j,mm/j};
}
array<Net,5> nets(const P& x,const P& u){
    Net a(x),b(u);return {a.derivative(0),a.derivative(1),b.derivative(0),b.derivative(1),a};
}
Measures node_integral(const array<Net,5>& a){
    array<Values,5> f;for(int k=0;k<5;k++)f[k]=at_nodes(a[k]);
    Measures z{};for(int i=0;i<4;i++)for(int j=0;j<4;j++){
        array<V,5> t;for(int k=0;k<5;k++)t[k]=f[k][i][j];
        auto e=evaluate(t);I wt=weights[i]*weights[j];
        for(int k=0;k<nm;k++)z[k]=z[k]+wt*e[k];
    }return z;
}
long long work=0,leaves_count=0;int max_depth=0;
Measures cover_cell(const P& x,const P& u,int depth){
    work++;auto a=nets(x,u);int axis=depth%2;
    try{
        double choose[2]{};Measures err{};I peano=I(331776)/(I(9)*40320*40320);
        for(int d=0;d<2;d++){
            array<JetVector,5> v;for(int i=0;i<5;i++)v[i]=series(a[i],d);
            auto e=evaluate(v);
            for(int k=0;k<nm;k++){
                double val=mag(e[k].a[8]);err[k]=err[k]+peano*val;choose[d]=max(choose[d],val);
            }
        }
        double big=0;for(auto q:err)big=max(big,q.h);
        if(big<ldexp(4.e-9,-depth)||depth>=18){
            auto z=node_integral(a);
            for(int k=0;k<nm;k++)z[k]=z[k]+I(-err[k].h,err[k].h);
            leaves_count++;max_depth=max(depth,max_depth);return z;
        }
        axis=choose[1]>choose[0];
    }catch(int e){if(e!=1||depth>=18)throw;}
    P xl,xh,ul,uh;divideP(x,xl,xh,axis);divideP(u,ul,uh,axis);
    auto l=cover_cell(xl,ul,depth+1),h=cover_cell(xh,uh,depth+1);
    for(int k=0;k<nm;k++)l[k]=l[k]+h[k];
    return l;
}
int run(int i){
    setup();gauss_setup();ifstream g("affinity-world-parameters.bin",ios::binary);
    g.seekg(i*24*sizeof(double));auto load_bound=[&](){
        double pair[2];g.read((char*)pair,sizeof(pair));
        if(!g||!isfinite(pair[0])||!isfinite(pair[1])||pair[1]<pair[0])throw 3;return I(pair[0],pair[1]);
    };
    for(auto &v:mob)v=load_bound();for(auto &r:affine)for(auto &v:r)v=load_bound();
    is_chart=false;auto x=loadphase(i);is_chart=true;auto y=loadphase(i);Measures sum{};
    for(int a=0;a<n;a++)for(int b=0;b<m;b++){
        auto &s=y[a*m+b];for(int p=0;p<6;p++)for(int q=0;q<6;q++){
            s[p][q][0]=s[p][q][0]+(I(a)+I(p)/5)/I(n);
            s[p][q][1]=s[p][q][1]+(I(b)+I(q)/5)/I(m);
        }
        auto h=cover_cell(x[a*m+b],s,0);
        for(int k=0;k<nm;k++)sum[k]=sum[k]+h[k];
    }
    ofstream out("world/intrinsic-flat-affinity-"+to_string(i)+".txt");out<<hexfloat;
    for(auto &h:sum)out<<h.l<<" "<<h.h<<" ";
    out<<defaultfloat<<work<<" "<<leaves_count<<" "<<max_depth<<"\n";
    cout<<"actual affine torus full cells "<<i<<" "<<work<<" "<<leaves_count<<" "<<max_depth<<endl;return 0;
}
}
int main(int argc,char**argv){return marked_energy::run(stoi(argv[1]));}
'''


def build(shape):
    src=spline.CPP.replace('int main(int argc,char**argv){','int original_spline_main(int argc,char**argv){')
    pattern='constexpr int n=81,m=73;'
    if src.count(pattern)!=1:raise ArithmeticError('unknown spline cells')
    src=src.replace(pattern,f'constexpr int n={shape[0]},m={shape[1]};')
    kernel=directed_hodge.SOURCE
    init=kernel.split('array<Series,3> energy_series(')[0]
    quadrature=kernel[kernel.index('I nodes[4]'):kernel.index('Measure gauss(')]
    Path('affinity_cells.cpp').write_text(src+init+quadrature+MEASURES)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','affinity_cells.cpp','-o','affinity_cells'],check=True)
