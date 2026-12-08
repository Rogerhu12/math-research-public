"""Enclose every point of the actual returned degree-(40,36) closed trigonometric endpoint images."""
from pathlib import Path
import hashlib
import subprocess
import numpy as np
from scipy.spatial import cKDTree
import atlas
import graph
SOURCE = r'''
#define main inherited_spine_program
#include "core.hpp"
#undef main
#include <numeric>
using V=array<I,3>;
struct Box{V p;};struct Node{V p;int lo,hi,L=-1,R=-1;};
vector<Box> leaf;vector<Node> tree;
int build(int lo,int hi){
    V p=leaf[lo].p;for(int j=lo+1;j<hi;j++)for(int k=0;k<3;k++)p[k]=hull(p[k],leaf[j].p[k]);
    int me=tree.size();tree.push_back({p,lo,hi});if(hi-lo<=12)return me;
    int k=0;for(int i=1;i<3;i++)if(p[i].h-p[i].l>p[k].h-p[k].l)k=i;
    int mididx=(lo+hi)/2;nth_element(leaf.begin()+lo,leaf.begin()+mididx,leaf.begin()+hi,[&](auto&a,auto&b){return mid(a.p[k])<mid(b.p[k]);});
    int l=build(lo,mididx),r=build(mididx,hi);tree[me].L=l;tree[me].R=r;return me;
}
double upper(V a,V b){I z=0;for(int k=0;k<3;k++)z=z+sq(a[k]-b[k]);return z.h;}
long long checked=0,terminal=0;double largest=0;
bool accept(int i,int j,double budget){
    auto &a=tree[i];auto &b=tree[j];checked++;
    double test=upper(a.p,b.p);if(test<=budget){largest=max(largest,test);return true;}
    if(a.L<0&&b.L<0){
        for(int k=a.lo;k<a.hi;k++)for(int l=b.lo;l<b.hi;l++){terminal++;double t=upper(leaf[k].p,leaf[l].p);if(t>budget)return false;largest=max(largest,t);}return true;
    }
    if(i==j)return accept(a.L,a.L,budget)&&accept(a.L,a.R,budget)&&accept(a.R,a.R,budget);
    if(a.L>=0&&(b.L<0||a.hi-a.lo>=b.hi-b.lo))return accept(a.L,j,budget)&&accept(a.R,j,budget);
    return accept(i,b.L,budget)&&accept(i,b.R,budget);
}

const int n=81,m=73,na=486,mb=292;
using Z = array<I,2>;
vector<vector<V>> read_sites(const char *path){
    ifstream f(path,ios::binary);
    vector<vector<V>> X(n,vector<V>(m));
    for(auto &row:X)for(V &v:row)for(I &s:v){
        double x;f.read(reinterpret_cast<char*>(&x),sizeof x);
        if(!f||!isfinite(x))throw 11;
        s=I(x);
    }
    if(f.peek()!=char_traits<char>::eof())throw 12;
    return X;
}
vector<vector<Pair>> fourier_weights(int n){
    vector<vector<Pair>> a(n,vector<Pair>(n));
    for(int i=0;i<n;i++)for(int k=0;k<n;k++){
        int f=k<=(n-1)/2?k:k-n;
        a[k][i]=sc((-2*PI)*I((i*f)%n)/I(n));
    }
    return a;
}
array<I,2> bound_hessian(const vector<vector<V>>& X){
    auto a=fourier_weights(n),b=fourier_weights(m);
    using Z3=array<Z,3>;
    vector<vector<Z3>> raw(n,vector<Z3>(m));
    for(int k=0;k<n;k++)for(int j=0;j<m;j++)for(int i=0;i<n;i++)for(int z=0;z<3;z++){
        raw[k][j][z][0]=raw[k][j][z][0]+X[i][j][z]*a[k][i].c;
        raw[k][j][z][1]=raw[k][j][z][1]+X[i][j][z]*a[k][i].s;
    }
    array<I,2> ans{};
    for(int k=0;k<n;k++)for(int l=0;l<m;l++){
        Z3 c{};
        for(int j=0;j<m;j++)for(int z=0;z<3;z++){
            auto y=raw[k][j][z];auto t=b[l][j];
            c[z][0]=c[z][0]+y[0]*t.c-y[1]*t.s;
            c[z][1]=c[z][1]+y[0]*t.s+y[1]*t.c;
        }
        I coeffsq=0;
        for(auto &v:c)for(auto &h:v)coeffsq=coeffsq+sq(h);
        // The normalized complex vector magnitude bounds its contribution on every real angle.
        double h=root(I(max(coeffsq.h,1e-250))).h;
        I mag=I(h)/I(n*m);
        int ku=min(k,n-k),lv=min(l,m-l);
        ans[0]=ans[0]+I(ku*ku)*mag;
        ans[1]=ans[1]+I(lv*lv)*mag;
    }
    return ans;
}
vector<vector<I>> cardinal(int n,int N){
    vector<vector<I>> w(N,vector<I>(n));
    for(int k=0;k<N;k++)for(int j=0;j<n;j++){
        if(k*n%N==0){w[k][j]=I(k*n/N==j?1:0);continue;}
        int d=k*n-j*N;
        auto h=PI*I(d)/I(N*n);
        w[k][j]=sc(I(n)*h).s/(I(n)*sc(h).s);
    }
    return w;
}
vector<V> evaluate(const vector<vector<V>>&X,int nu,int nv){
    auto a=cardinal(n,nu),b=cardinal(m,nv);vector<V> Y(nu*nv);
    for(int i=0;i<nu;i++){
        vector<V> midrow(m);
        for(int j=0;j<m;j++)for(int h=0;h<n;h++)for(int z=0;z<3;z++)
            midrow[j][z]=midrow[j][z]+a[i][h]*X[h][j][z];
        for(int l=0;l<nv;l++)for(int j=0;j<m;j++)for(int z=0;z<3;z++)
            Y[i*nv+l][z]=Y[i*nv+l][z]+b[l][j]*midrow[j][z];
    }
    return Y;
}
int main(){
    static_assert(sizeof(double)==8);make_table();auto X=read_sites("initial-sites.bin");
    auto B=bound_hessian(X);
    I eta=(sq(2*PI/I(na))*B[0]+sq(2*PI/I(mb))*B[1])/8;
    auto Y=evaluate(X,na,mb);
    leaf.reserve(Y.size());for(V &p:Y)leaf.push_back({p});Y.clear();tree.reserve(2*leaf.size());build(0,leaf.size());
    ofstream o("world/complete-endpoint-diameter-certification.txt");o<<setprecision(17);
    double bound=0;for(int d=2655;d<=2720;d++){I cap=I(d)/1000-I(2)*I(eta.h);
        checked=terminal=0;largest=0;
        if(cap.l>0&&accept(0,0,sq(cap).l)){
            bound=(I(d)/1000).h;
            o<<"initial_upper "<<bound<<" hess_uu "<<B[0].h<<" hess_vv "<<B[1].h<<" bilinear_vector_error "<<eta.h
             <<" vertices "<<leaf.size()<<" separated_pairs "<<checked<<" leaf_pairs "<<terminal<<"\n";break;
        }
    }
    if(!bound)throw 21;
    auto E=read_sites("terminal-sites.bin");
    auto Y1=evaluate(E,na,mb);int i,j;ifstream("terminal-pair.txt")>>i>>j;
    if(i<0||j<0||i>=int(Y1.size())||j>=int(Y1.size())||i==j)throw 22;
    I d=0;for(int z=0;z<3;z++)d=d+sq(Y1[i][z]-Y1[j][z]);I s=root(d);
    o<<"terminal_chord_lower "<<s.l<<" initial_upper "<<bound<<" hausdorff_mod_isometry_lower "<<((s-I(bound))/I(2)).l
     <<" terminal_grid_indices "<<i<<" "<<j<<"\n";o.close();
    ifstream report("world/complete-endpoint-diameter-certification.txt");cout<<report.rdbuf();
    return 0;
}'''

def main():
    out=Path('world');out.mkdir(exist_ok=True)
    model=atlas.Family(Path('previous'))
    X=[model.at(t)[0].X.copy() for t in (0.,1.)]
    if any(x.shape!=(81,73,3) or not np.isfinite(x).all() for x in X):
        raise ValueError('the saved normal graph changed its domain')
    for name,x in zip(('initial','terminal'),X):
        data=x.astype('<f8').tobytes(order='C')
        Path(name+'-sites.bin').write_bytes(data)
        print('frozen '+name+' master',hashlib.sha256(data).hexdigest(),flush=True)
    np.savez_compressed(out/'frozen-complete-normal-graph-endpoint-world-sites.npz',initial=X[0],terminal=X[1])
    Y=graph.rectangular(X[1],graph.tables(486,292,0.),0,0).reshape(-1,3)
    # Any actual two vertices provide the lower witness. Independent outward arithmetic evaluates the chosen pair.
    best=(0.,0,0)
    for start in np.linspace(0,len(Y)-1,35,dtype=int):
        a=start
        for step in range(7):
            ds=np.einsum('ij,ij->i',Y-Y[a],Y-Y[a]);b=int(ds.argmax())
            best=max(best,(ds[b],a,b));a=b
    Path('terminal-pair.txt').write_text(f'{best[1]} {best[2]}\n')
    Path('endpoints.cpp').write_text(SOURCE)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','endpoints.cpp','-o','endpoints'],check=True)
    subprocess.run(['./endpoints'],check=True)

if __name__=='__main__':
    main()
