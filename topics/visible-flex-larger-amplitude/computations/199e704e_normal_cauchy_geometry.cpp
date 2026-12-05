// Directed curvature, radius, and projection bounds for the exact Fourier/Hermite strip.
// Compile with -O2 -std=c++17 -ffp-contract=off and without fast-math.
#include <iostream>
#include <fstream>
#include <vector>
#include <array>
#include <cmath>
#include <iomanip>
#include <stdexcept>
#include <algorithm>
#include <limits>
#include <string>
namespace interval {
#include "c9e73f4a_curvature_bound.cpp"
}
using interval::H;
using interval::hull;
using interval::sq;
using interval::root;
using interval::frac;
using namespace std;
using V3=array<H,3>;
H inner(V3 a,V3 b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
H norm2(V3 a){return sq(a[0])+sq(a[1])+sq(a[2]);}
V3 wedge(V3 a,V3 b){return {a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};}
using Row=array<array<vector<H>,3>,3>;
using Term=array<array<H,3>,2>;
vector<Term> angles(int j,int n,int kmax){
    vector<Term> t;
    for(int k=0;k<=kmax;++k){
        int quadrant=(k*(2*j+1)+n)/(2*n);
        H z=H(double(2*j*k-2*n*quadrant),double(2*(j+1)*k-2*n*quadrant))*interval::pi/(8*n);
        auto [s,c]=interval::sc(z);
        H sine=2*s*c,cosine=1-2*sq(s);
        for(int m=0;m<quadrant%4;++m){H tmp=cosine;cosine=-sine;sine=tmp;}
        Term a={array<H,3>{cosine,-k*sine,-k*k*cosine},array<H,3>{sine,k*cosine,-k*k*sine}};
        t.push_back(a);
    }
    return t;
}
H fullrange(const vector<H>& b){
    H y=b.front();for(H x:b)y=hull(y,x);
    return y;
}
H read_double(istream& in){double x;in>>x;if(!in||!isfinite(x))throw runtime_error("packet input");return H(x);}
int main(int argc,char**argv){
    if(argc!=3)throw runtime_error("geometry.packet quadrant_boxes");
    ifstream in(argv[1]);int knots,kmax,n=stoi(argv[2]);in>>knots>>kmax;
    if(knots<2||knots>500||kmax<=0||kmax>48||n<1024||n>65536)throw runtime_error("unsupported dimensions");
    vector<H> v;vector<Row> data;
    for(int i=0;i<knots;++i){
        v.push_back(read_double(in));Row a;
        for(auto& jet:a)for(auto& f:jet)for(int k=0;k<=kmax;++k)f.push_back(read_double(in));
        data.push_back(a);
    }
    string extra;if(in>>extra)throw runtime_error("trailing data");
    vector<vector<Term>> trig;for(int j=0;j<n;++j)trig.push_back(angles(j,n,kmax));
    double least[10];fill(least,least+10,INFINITY);long long tested=0;
    H C=frac(3892038,1000000),radius=frac(1284622,1000000);
    for(int i=0;i+1<knots;++i){
        Row coef;H h=v[i+1]-v[i];if(h.a<=0)throw runtime_error("radial partition");
        for(int f=0;f<3;++f)for(int k=0;k<=kmax;++k){
            H X=data[i][0][f][k],V=data[i][1][f][k],A=data[i][2][f][k];
            H Y=data[i+1][0][f][k],U=data[i+1][1][f][k],B=data[i+1][2][f][k];
            vector<H> bern={X,X+h*V/5,X+2*h*V/5+sq(h)*A/20,Y-2*h*U/5+sq(h)*B/20,Y-h*U/5,Y};
            for(int d=0;d<3;++d){
                coef[d][f].push_back(fullrange(bern));if(d==2)break;
                vector<H> next;for(size_t l=1;l<bern.size();++l)next.push_back((5-d)*(bern[l]-bern[l-1])/h);
                bern=next;
            }
        }
        H sy=-coef[0][1][1],sz=coef[0][2][1];
        for(int k=3;k<=kmax;k+=2){
            H y=coef[0][1][k],z=coef[0][2][k];
            sy=sy-k*H(max(abs(y.a),abs(y.b)));sz=sz-k*H(max(abs(z.a),abs(z.b)));
        }
        least[8]=min(least[8],sy.a);least[9]=min(least[9],sz.a);
        if(min(sy.a,sz.a)<=0)throw runtime_error("projection quadrant");
        for(int j=0;j<n;++j){
            array<V3,6> Y{};
            for(int f=0;f<3;++f)for(int k=(f!=0);k<=kmax;k+=2){
                auto a=trig[j][k][f==1];H x=coef[0][f][k],v1=coef[1][f][k],v2=coef[2][f][k];
                Y[0][f]=Y[0][f]+x*a[0];Y[1][f]=Y[1][f]+v1*a[0];Y[2][f]=Y[2][f]+x*a[1];
                Y[3][f]=Y[3][f]+v2*a[0];Y[4][f]=Y[4][f]+v1*a[1];Y[5][f]=Y[5][f]+x*a[2];
            }
            auto [X,V,U,A,B,Z]=Y;V3 normal=wedge(V,U);H nlen=root(norm2(normal));
            H E=C*nlen*norm2(V),G=C*nlen*norm2(U),F=C*nlen*inner(V,U);
            H e=inner(normal,A),g=inner(normal,Z),f=inner(normal,B);
            H omega=X[1]*U[2]-X[2]*U[1],axialdet=V[0]*omega-U[0]*(X[1]*V[2]-X[2]*V[1]);
            H rows[]={E+e,(E+e)*(G+g)-sq(F+f),E-e,(E-e)*(G-g)-sq(F-f),
                      sq(radius)-norm2(X),omega,axialdet,nlen};
            for(int row=0;row<8;++row){
                least[row]=min(least[row],rows[row].a);
                if(rows[row].a<=0){cerr<<setprecision(17)<<"undecided "<<i<<" "<<j<<" "<<row<<" "<<rows[row].a<<"\n";return 1;}
            }
            ++tested;
        }
    }
    cout<<setprecision(17)<<"{\"passed\":true,\"boxes\":"<<tested<<",\"radial\":"<<knots-1<<",\"angular\":"<<n<<",\"lower\":[";
    for(int i=0;i<10;++i){if(i)cout<<",";cout<<least[i];}cout<<"]}\n";
}
