"""Directed common-weight Bernstein geometry on the actual Cartesian disk core.

The exact retained binary spline coefficients define the real C2 field.
The genuine collar is identically one on the certified core. A saved scalar
exponential flow is enclosed by its true nonlinear six-jet formula and a
second-order common-weight remainder. This is only a new continuous core
certificate, not a certificate for the outer collar or the complete sphere.
"""
import ast,hashlib,json,math,os,struct,subprocess,sys,time
from pathlib import Path
import numpy as np

CPP=r'''#include <algorithm>
#include <array>
#include <cfenv>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
#include <mpfr.h>
using namespace std;
double dn(double x){return nextafter(x,-numeric_limits<double>::infinity());}
double up(double x){return nextafter(x,numeric_limits<double>::infinity());}
struct I{double l,h;I(double x=0):l(x),h(x){if(!isfinite(x))throw runtime_error("nonfinite interval");} I(double a,double b):l(a),h(b){if(!isfinite(a)||!isfinite(b)||a>b)throw runtime_error("invalid interval");}};
I operator+(I a,I b){return I(dn(a.l+b.l),up(a.h+b.h));}
I operator-(I a,I b){return I(dn(a.l-b.h),up(a.h-b.l));}
I operator-(I a){return I(-a.h,-a.l);}
I operator*(I a,I b){double z[4]={a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h};return I(dn(*min_element(z,z+4)),up(*max_element(z,z+4)));}
I operator/(I a,I b){if(b.l<=0&&b.h>=0)throw runtime_error("interval denominator");return a*I(dn(1/b.h),up(1/b.l));}
I sq(I a){double hi=up(max(a.l*a.l,a.h*a.h));return I(a.l<=0&&a.h>=0?0:max(0.,dn(min(a.l*a.l,a.h*a.h))),hi);}
I mp(I a,int kind){
    mpfr_t x,y;mpfr_init2(x,192);mpfr_init2(y,192);I z;
    mpfr_set_d(x,a.l,MPFR_RNDD);
    if(kind==0)mpfr_sqrt(y,x,MPFR_RNDD);else mpfr_exp(y,x,MPFR_RNDD);
    z.l=mpfr_get_d(y,MPFR_RNDD);
    mpfr_set_d(x,a.h,MPFR_RNDU);
    if(kind==0)mpfr_sqrt(y,x,MPFR_RNDU);else mpfr_exp(y,x,MPFR_RNDU);
    z.h=mpfr_get_d(y,MPFR_RNDU);mpfr_clear(x);mpfr_clear(y);
    return z;
}
I root(I a){if(a.l<0)throw runtime_error("negative interval sqrt");return mp(a,0);}
I ex(I a){return mp(a,1);}
I pi(){mpfr_t q;mpfr_init2(q,192);mpfr_const_pi(q,MPFR_RNDD);double l=mpfr_get_d(q,MPFR_RNDD);mpfr_const_pi(q,MPFR_RNDU);double h=mpfr_get_d(q,MPFR_RNDU);mpfr_clear(q);return I(l,h);}
double ab(I a){return max(abs(a.l),abs(a.h));}
double mid(I a){return a.l+(a.h-a.l)/2;}
I hull(I a,I b){return I(min(a.l,b.l),max(a.h,b.h));}
using V=array<I,3>;
V add(V a,V b){for(int c=0;c<3;c++)a[c]=a[c]+b[c];return a;}
V sub(V a,V b){for(int c=0;c<3;c++)a[c]=a[c]-b[c];return a;}
V mul(I a,V b){for(int c=0;c<3;c++)b[c]=a*b[c];return b;}
I dot(V a,V b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
I norm2(V a){I z=sq(a[0])+sq(a[1])+sq(a[2]);return I(max(0.,z.l),z.h);}
double upperroot(I a){return root(I(0,max(0.,a.h))).h;}
double norm(V a){return upperroot(norm2(a));}
V cross(V a,V b){return {a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};}
V diagonal(V a,V p){return {a[0]*p[0],a[1]*p[1],a[2]*p[2]};}
V point(V a){return {I(mid(a[0])),I(mid(a[1])),I(mid(a[2]))};}
using P=array<array<V,4>,4>;
using J=array<V,6>;
using Net=array<J,16>;
P diff(const P&p,int dim){
    P q{};
    for(int i=0;i<4;i++)for(int j=0;j<4;j++){
        int k=dim==0?i:j;V v{};
        if(k>0)v=mul(I(k),sub(p[i][j],dim==0?p[i-1][j]:p[i][j-1]));
        if(k<3)v=add(v,mul(I(3-k),sub(dim==0?p[i+1][j]:p[i][j+1],p[i][j])));
        q[i][j]=v;
    }return q;
}
Net jets(const P&p){
    P u=diff(p,0),v=diff(p,1),uu=diff(u,0),uv=diff(u,1),vv=diff(v,1);Net n{};
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)n[4*i+j]={p[i][j],u[i][j],v[i][j],uu[i][j],uv[i][j],vv[i][j]};
    return n;
}
void split(const P&p,P&l,P&h,int dim){
    for(int j=0;j<4;j++){
        V a[4];for(int i=0;i<4;i++)a[i]=dim==0?p[i][j]:p[j][i];
        V L[4],H[4];L[0]=a[0];H[3]=a[3];
        for(int k=1;k<4;k++){for(int i=0;i<4-k;i++)a[i]=mul(I(.5),add(a[i],a[i+1]));L[k]=a[0];H[3-k]=a[3-k];}
        for(int i=0;i<4;i++)if(dim==0){l[i][j]=L[i];h[i][j]=H[i];}else{l[j][i]=L[i];h[j][i]=H[i];}
    }
}
P subpatch(P p,int levels,int ix,int iy){
    for(int n=levels-1;n>=0;n--){
        P l,h;split(p,l,h,0);p=((ix>>n)&1)?h:l;
        split(p,l,h,1);p=((iy>>n)&1)?h:l;
    }return p;
}
J atmid(const Net&n){
    int b[4]={1,3,3,1};J q{};
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)for(int k=0;k<6;k++)
        q[k]=add(q[k],mul(I(b[i]*b[j])/I(64),n[4*i+j][k]));
    return q;
}
J anchor(const Net&n){J q=atmid(n);for(auto&v:q)v=point(v);return q;}
J delta_hull(const Net&n,const J&q){
    J a{};for(int k=0;k<6;k++)for(int c=0;c<3;c++){
        I v=n[0][k][c]-q[k][c];
        for(int p=1;p<16;p++)v=hull(v,n[p][k][c]-q[k][c]);
        a[k][c]=v;
    }return a;
}
double radius,D,signN,cut,period,sigma,extension,transition;
V ray,center,flowray,flowcenter;
bool active_flow=false;
struct Term{I base,lin,rem;};
Term flow_term(int k,int c,const J&x,const J&v,const J&dx,const J&dv){
    if(k==0)return {x[0][c],dx[0][c],I(0)};
    if(k<3)return {x[k][c]+v[k][0]*x[0][c],
        dx[k][c]+v[k][0]*dx[0][c]+dv[k][0]*x[0][c],dv[k][0]*dx[0][c]};
    int i=k==5?2:1,j=k==3?1:2;
    I z=v[k][0]+v[i][0]*v[j][0];
    I dz=dv[k][0]+dv[i][0]*v[j][0]+v[i][0]*dv[j][0];
    return {x[k][c]+v[i][0]*x[j][c]+v[j][0]*x[i][c]+z*x[0][c],
        dx[k][c]+v[i][0]*dx[j][c]+v[j][0]*dx[i][c]+z*dx[0][c]+
        dv[i][0]*x[j][c]+dv[j][0]*x[i][c]+dz*x[0][c],
        dv[i][0]*dx[j][c]+dv[j][0]*dx[i][c]+dz*dx[0][c]+
        dv[i][0]*dv[j][0]*(x[0][c]+dx[0][c])};
}
Net transform_flow(const Net&base,const Net&height){
    if(!active_flow)return base;
    J x=anchor(base),u=anchor(height);x[0]=sub(x[0],flowcenter);
    Net xx=base;for(auto&w:xx)w[0]=sub(w[0],flowcenter);
    J DX=delta_hull(xx,x),DU=delta_hull(height,u);Net out{};
    for(int c=0;c<3;c++){
        J v{},DV{};for(int k=0;k<6;k++){v[k][0]=flowray[c]*u[k][0];DV[k][0]=flowray[c]*DU[k][0];}
        I E=ex(v[0][0]),M=I(ab(DV[0][0]));
        double rem_exp=(I(.5)*ex(M)*sq(M)).h;I RE(-rem_exp,rem_exp);
        for(int k=0;k<6;k++){
            Term all=flow_term(k,c,x,v,DX,DV);
            I R=E*(all.rem+DV[0][0]*all.lin+DV[0][0]*all.rem+RE*(all.base+all.lin+all.rem));
            for(int p=0;p<16;p++){
                J dx{},dv{};for(int z=0;z<6;z++){dx[z]=sub(xx[p][z],x[z]);dv[z][0]=flowray[c]*(height[p][z][0]-u[z][0]);}
                Term a=flow_term(k,c,x,v,dx,dv);
                out[p][k][c]=E*(a.base+a.lin+dv[0][0]*a.base)+R;
                if(k==0)out[p][k][c]=out[p][k][c]+flowcenter[c];
            }
        }
    }return out;
}
J direct_flow(J x,const J&u){
    if(!active_flow)return x;
    x[0]=sub(x[0],flowcenter);J out{};
    for(int c=0;c<3;c++){
        I E=ex(flowray[c]*u[0][0]);out[0][c]=E*x[0][c]+flowcenter[c];
        for(int i=1;i<3;i++)out[i][c]=E*(x[i][c]+flowray[c]*u[i][0]*x[0][c]);
        for(int k=3;k<6;k++){int i=k==5?2:1,j=k==3?1:2;
            out[k][c]=E*(x[k][c]+flowray[c]*(u[i][0]*x[j][c]+u[j][0]*x[i][c])+
                (flowray[c]*u[k][0]+sq(flowray[c])*u[i][0]*u[j][0])*x[0][c]);}
    }return out;
}
void arrange(const J&w,I aa,I shear,I bb,V T[2],V H[3]){
    T[0]=mul(aa,w[1]);T[1]=mul(bb,sub(w[2],mul(shear,w[1])));
    H[0]=mul(sq(aa),w[3]);H[1]=mul(aa*bb,sub(w[4],mul(shear,w[3])));
    H[2]=mul(sq(bb),add(sub(w[5],mul(I(2)*shear,w[4])),mul(sq(shear),w[3])));
}
struct Decision{bool pass;int dim;double focal,support,point;};
Decision decide(const Net&w){
    J q=anchor(w);I g=norm2(q[1]);if(g.l<=0)return {false,0,-1,-1,-1};
    I aa=I(1)/root(g),shear=dot(q[1],q[2])/g;
    I second=norm2(sub(q[2],mul(shear,q[1])));if(second.l<=0)return {false,1,-1,-1,-1};
    I bb=I(1)/root(second);V T[2],H[3];arrange(q,aa,shear,bb,T,H);
    V N=mul(I(signN),cross(T[0],T[1]));I B[3],Gamma[3][2];
    for(int k=0;k<3;k++){B[k]=dot(H[k],N);for(int j=0;j<2;j++)Gamma[k][j]=dot(H[k],T[j]);}
    double kappa=upperroot(sq(B[0])+I(2)*sq(B[1])+sq(B[2]));
    I matrix[16][2][3],linear_support[16];double maxA=0,maxB=0,maxD=0,maxP=0,maxX=0;
    double coord[16][15]{};V rel=sub(q[0],center);
    I s0=dot(N,diagonal(ray,sub(rel,mul(I(radius),N))));
    V h=diagonal(ray,sub(rel,mul(I(2*radius),N)));
    for(int p=0;p<16;p++){
        V t[2],hh[3],e[2];arrange(w[p],aa,shear,bb,t,hh);
        I A[2][2],beta[2];I a2=0,b2=0;
        for(int j=0;j<2;j++){
            e[j]=sub(t[j],T[j]);for(int i=0;i<2;i++){A[j][i]=dot(e[j],T[i]);a2=a2+sq(A[j][i]);}
            beta[j]=dot(e[j],N);b2=b2+sq(beta[j]);
        }
        maxA=max(maxA,upperroot(a2));maxB=max(maxB,upperroot(b2));I d2=0;
        for(int k=0;k<3;k++){
            V d=sub(sub(sub(hh[k],H[k]),mul(Gamma[k][0],e[0])),mul(Gamma[k][1],e[1]));
            d2=d2+I(k==1?2:1)*norm2(d);
            I b=B[k]+dot(d,N);int i=k==2?1:0,j=k==0?0:1;
            I gram=I(i==j?1:0)+A[i][j]+A[j][i];
            matrix[p][0][k]=gram+I(radius)*b;matrix[p][1][k]=gram-I(radius)*b;
            coord[p][k]=mid(gram);coord[p][k+3]=mid(I(radius)*b);
            coord[p][k+6]=mid(I(radius)*dot(d,T[0]));coord[p][k+9]=mid(I(radius)*dot(d,T[1]));
        }
        maxD=max(maxD,upperroot(d2));
        V position=sub(w[p][0],q[0]),v=mul(I(-1),add(mul(beta[0],T[0]),mul(beta[1],T[1])));
        linear_support[p]=s0+dot(N,diagonal(ray,position))+dot(h,v);
        maxP=max(maxP,norm(position));maxX=max(maxX,norm(w[p][0]));
        coord[p][12]=mid(linear_support[p]);coord[p][13]=mid(beta[0]);coord[p][14]=mid(beta[1]);
    }
    double diffsize[2]{};
    for(int p=0;p<16;p++)for(int d=0;d<2;d++){
        if((d==0&&p/4==3)||(d==1&&p%4==3))continue;
        int z=p+(d==0?4:1);double a=0;for(int k=0;k<15;k++)a+=pow(coord[p][k]-coord[z][k],2);
        diffsize[d]=max(diffsize[d],a);
    }
    int dim=diffsize[0]>=diffsize[1]?0:1;
    if(maxA>=.9)return {false,dim,-1,-1,-1};
    I u=I(maxB)/(I(1)-I(maxA));
    I eta=I(radius)*(I(.5*kappa)*sq(u)+I(maxD)*u);
    double minimum=1e100;bool focal=true;
    for(int p=0;p<16;p++)for(int side=0;side<2;side++){
        I a=matrix[p][side][0]-eta,b=matrix[p][side][1],c=matrix[p][side][2]-eta;
        I det=a*c-sq(b),trace=a+c;
        if(a.l<=0||c.l<=0||det.l<=0||trace.l<=0){focal=false;minimum=min(minimum,min(a.l,det.l));}
        else minimum=min(minimum,(det/trace).l);
    }
    double maxray=max({ray[0].h,ray[1].h,ray[2].h});
    I remainder=I(norm(h))*(I(maxA)*u+I(.5)*sq(u))+I(maxray)*(I(maxP)*u+I(radius)*sq(u));
    double support=1e100;for(auto z:linear_support)support=min(support,(z-remainder).l);
    double gap=(I(D)/I(2)-I(maxX)).l;
    return {focal&&support>=0&&gap>=0,dim,minimum,support,gap};
}
string witness(const J&w){
    V n=cross(w[1],w[2]);I a=norm2(n);if(a.l<=0)return "";
    V N=mul(I(signN)/root(a),n);
    I g[3]={dot(w[1],w[1]),dot(w[1],w[2]),dot(w[2],w[2])};
    I b[3]={dot(w[3],N),dot(w[4],N),dot(w[5],N)};
    for(int sign:{-1,1}){
        I x=g[0]+I(sign*radius)*b[0],y=g[1]+I(sign*radius)*b[1],z=g[2]+I(sign*radius)*b[2];
        if(x.h<0||z.h<0||(x*z-sq(y)).h<0)return "strict_true_core_focal_failure";
    }
    if(dot(N,diagonal(ray,sub(sub(w[0],center),mul(I(radius),N)))).h<0)return "strict_true_core_positive_flow_support_failure";
    if((I(4)*norm2(w[0])-sq(I(D))).l>0)return "strict_true_core_diameter_failure";
    return "";
}
P convert(const vector<double>&v,int cells,int i,int j,int channels,bool scalar){
    static int t[4][4]={{1,4,1,0},{0,4,2,0},{0,2,4,0},{0,1,4,1}};P p{};
    for(int a=0;a<4;a++)for(int b=0;b<4;b++)for(int u=0;u<4;u++)for(int w=0;w<4;w++){
        I weight=I(t[a][u]*t[b][w])/I(36);
        for(int c=0;c<(scalar?1:3);c++)p[a][b][c]=p[a][b][c]+weight*I(v[((i+u)*(cells+3)+j+w)*channels+c]);
    }return p;
}
struct Box{P p,u;double x0,x1,y0,y1;int depth;};
I min_square(double a,double b){if(a<=0&&b>=0)return I(0);return sq(I(min(abs(a),abs(b))));}
I max_square(double a,double b){return sq(I(max(abs(a),abs(b))));}
int main(int argc,char**argv){
    if(!numeric_limits<double>::is_iec559||fegetround()!=FE_TONEAREST||numeric_limits<double>::denorm_min()==0)return 2;
    if(argc!=4)return 3;
    ifstream input(argv[1],ios::binary);double h[22];input.read((char*)h,sizeof h);
    int cells=int(h[0]),flowcells=int(h[1]);radius=h[2];D=h[3];extension=h[4];transition=h[5];period=h[6];sigma=h[7];signN=h[8];cut=h[9];
    for(int c=0;c<3;c++){ray[c]=I(h[10+c]);center[c]=I(h[13+c]);flowray[c]=I(h[16+c]);flowcenter[c]=I(h[19+c]);}
    if(cells<1||(cells&(cells-1))||flowcells<0||(flowcells&&(flowcells&(flowcells-1)))||radius<=0||D<=0||abs(signN)!=1)return 4;
    vector<double> coeff((cells+3)*(cells+3)*3);input.read((char*)coeff.data(),coeff.size()*sizeof(double));
    vector<double> flow;
    if(flowcells){flow.resize((flowcells+3)*(flowcells+3));input.read((char*)flow.data(),flow.size()*sizeof(double));}
    if(!input||input.peek()!=EOF)return 5;
    for(double x:coeff)if(!isfinite(x))return 6;for(double x:flow){if(!isfinite(x))return 6;active_flow=active_flow||(x!=0);}
    for(int c=0;c<3;c++)if(ray[c].l<=0||flowray[c].l<=0)return 7;
    I inside0=ex(I(-2)*I(sigma)*(I(extension)+I(transition)));
    I inside1=ex(I(-2)*(I(2)*pi()/I(period))*(I(extension)+I(transition)));
    double core2=min(inside0.l,inside1.l);I cut2=sq(I(cut));if(cut2.h>=core2)return 8;
    int mesh=max(cells,max(1,flowcells)),ratio=mesh/cells,level=0;while((1<<level)<ratio)level++;
    int fratio=flowcells?mesh/flowcells:1,flevel=0;while((1<<flevel)<fratio)flevel++;
    vector<Box> stack;
    for(int i=0;i<mesh;i++)for(int j=0;j<mesh;j++){
        double x0=-1+2.*i/mesh,x1=-1+2.*(i+1)/mesh,y0=-1+2.*j/mesh,y1=-1+2.*(j+1)/mesh;
        if((min_square(x0,x1)+min_square(y0,y1)).l>cut2.h)continue;
        P p=subpatch(convert(coeff,cells,i/ratio,j/ratio,3,false),level,i%ratio,j%ratio),u{};
        if(flowcells)u=subpatch(convert(flow,flowcells,i/fratio,j/fratio,1,true),flevel,i%fratio,j%fratio);
        stack.push_back({p,u,x0,x1,y0,y1,0});
    }
    ofstream audit("core-exact-two-jet-interface.txt");audit<<setprecision(17);
    for(size_t k=0;k<stack.size();k+=max(size_t(1),stack.size()/97)){
        const Box&b=stack[k];if((max_square(b.x0,b.x1)+max_square(b.y0,b.y1)).h>=core2)continue;
        J w=direct_flow(atmid(jets(b.p)),atmid(jets(b.u)));
        audit<<(b.x0+b.x1)/2<<" "<<(b.y0+b.y1)/2<<" "<<b.x1-b.x0<<" "<<b.y1-b.y0;
        for(auto&v:w)for(auto z:v)audit<<" "<<z.l<<" "<<z.h;audit<<"\n";
    }audit.close();
    long long initial=stack.size(),visited=0,passed=0,discarded=0,maxvisits=stoll(argv[2]);
    double seconds=stod(argv[3]),minf=1e100,mins=1e100,minp=1e100;
    ofstream leaves("world-core-passed-boxes.txt"),pending("world-core-unresolved-boxes.txt"),fail("world-core-strict-witness.json");
    leaves<<setprecision(17);pending<<setprecision(17);auto start=chrono::steady_clock::now();
    string failure;double wx=0,wy=0;
    while(!stack.empty()){
        Box b=move(stack.back());stack.pop_back();
        if((min_square(b.x0,b.x1)+min_square(b.y0,b.y1)).l>cut2.h){discarded++;continue;}
        visited++;bool polynomial_domain=(max_square(b.x0,b.x1)+max_square(b.y0,b.y1)).h<core2;
        Decision q{false,(b.x1-b.x0)>=(b.y1-b.y0)?0:1,-1,-1,-1};
        if(polynomial_domain){
            Net p=jets(b.p),u=jets(b.u);Net w=transform_flow(p,u);
            try{q=decide(w);}catch(const exception&){q.pass=false;}
            if(!q.pass){
                double xx=(b.x0+b.x1)/2,yy=(b.y0+b.y1)/2;
                if((sq(I(xx))+sq(I(yy))).h<=cut2.l){
                    try{failure=witness(direct_flow(atmid(p),atmid(u)));}catch(const exception&){}
                    if(!failure.empty()){wx=xx;wy=yy;stack.push_back(move(b));break;}
                }
            }
        }
        if(q.pass){
            passed++;minf=min(minf,q.focal);mins=min(mins,q.support);minp=min(minp,q.point);
            leaves<<b.x0<<" "<<b.x1<<" "<<b.y0<<" "<<b.y1<<" "<<q.focal<<" "<<q.support<<" "<<q.point<<"\n";continue;
        }
        double elapsed=chrono::duration<double>(chrono::steady_clock::now()-start).count();
        if(b.depth>=22||visited>=maxvisits||elapsed>=seconds){stack.push_back(move(b));break;}
        Box a=b,c=b;split(b.p,a.p,c.p,q.dim);split(b.u,a.u,c.u,q.dim);a.depth++;c.depth++;
        if(q.dim==0){a.x1=c.x0=(b.x0+b.x1)/2;}else{a.y1=c.y0=(b.y0+b.y1)/2;}
        stack.push_back(move(a));stack.push_back(move(c));
    }
    for(const auto&b:stack)pending<<b.x0<<" "<<b.x1<<" "<<b.y0<<" "<<b.y1<<" "<<b.depth<<"\n";
    fail<<setprecision(17)<<"{\"type\":\""<<failure<<"\",\"x\":"<<wx<<",\"y\":"<<wy<<"}\n";
    cout<<setprecision(17)<<"{\"initial_cells\":"<<initial<<",\"visited\":"<<visited<<",\"passed\":"<<passed
        <<",\"outside_discarded\":"<<discarded<<",\"unresolved\":"<<stack.size()
        <<",\"core_radius\":"<<cut<<",\"actual_constant_collar_squared_radius_lower\":"<<core2
        <<",\"normal_radius\":"<<radius<<",\"diameter_bound\":"<<D<<",\"normalized_focal_pencil_lower\":"<<(passed?minf:0)
        <<",\"positive_flow_support_lower\":"<<(passed?mins:0)<<",\"centered_radius_reserve_lower\":"<<(passed?minp:0)
        <<",\"strict_point_failure\":\""<<failure<<"\",\"scalar_exponential_flow_present\":"<<(active_flow?"true":"false")
        <<",\"core_disk_continuously_certified\":"<<(stack.empty()&&failure.empty()?"true":"false")
        <<",\"entire_sphere_or_reach_claimed\":false,\"seconds\":"<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<"}\n";
    return 0;
}
'''

def digest(path):
    with Path(path).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()

def main():
    config_path,retained,out=map(Path,sys.argv[1:]);cfg=json.loads(config_path.read_bytes())
    out.mkdir(parents=True,exist_ok=True);began=time.perf_counter()
    path=retained/cfg["parent_member"]
    with np.load(path,allow_pickle=False) as data:
        if bool(data.get("requires_physical_fine_bank_restoration",False)):
            raise ArithmeticError("The actual second physical bank requires its own faithful common mesh")
        cells=int(data["cells"]);coef=np.asarray(data["coefficients"],dtype="<f8")
        if coef.shape!=((cells+3)**2,3):raise ArithmeticError("Wrong actual raw world coefficient array")
        flow=bool(data.get("requires_complete_exponential_flow_restoration",False))
        if flow:
            fcells=int(data["flow_cells"]);q=np.asarray(data["flow_coefficients"],float)
            if q.shape!=((fcells+3)**2,3) or np.any(q[:,1:]!=0):
                raise ArithmeticError("The actual saved field is not a single scalar height")
            fcoef=np.asarray(q[:,0],dtype="<f8")
            fa=np.asarray(data["flow_diagonal"],float);fo=np.asarray(data["flow_center"],float)
        else:fcells=0;fcoef=np.zeros(0,dtype="<f8");fa=np.ones(3);fo=np.zeros(3)
        if "fixed_positive_ray_diagonal" in data.files:
            ray=np.asarray(data["fixed_positive_ray_diagonal"],float)
            center=np.asarray(data["fixed_positive_ray_center"],float)
            ray_origin="the unchanged fixed positive flow in the actual saved parameters"
        else:
            ray_path=retained/cfg["positive_ray_report_member"]
            ray_record=json.loads(ray_path.read_bytes())
            if not ray_record["success"] or ray_record["normal_radius"]!=float(data["radius"]):
                raise ArithmeticError("The saved positive-flow record belongs to a different actual radius")
            if ray_record["minimum_actual_sampled_support"]<=0:
                raise ArithmeticError("The saved actual auxiliary flow was not positive even at its original points")
            ray=np.asarray(ray_record["diagonal_matrix"],float);center=np.zeros(3)
            if not np.array_equal(ray*2**20,np.rint(ray*2**20)):
                raise ArithmeticError("The actual dyadic positive flow changed")
            ray_origin="actual saved final positive-flow report "+digest(ray_path)
        if ray.shape!=(3,) or center.shape!=(3,) or np.any(ray<=0):
            raise ArithmeticError("A fixed positive diagonal flow is required")
        period=float(data["period"]);sigma=float(2*np.pi/period)
        values=[float(cells),float(fcells),float(data["radius"]),float(data["diameter_bound"]),
                float(data["extension"]),float(data["transition"]),period,sigma,
                float(data["outward_sign"]),float(cfg["core_radius"]),
                *ray,*center,*fa,*fo]
        if len(values)!=22 or not np.isfinite(values).all() or not np.isfinite(coef).all() or not np.isfinite(fcoef).all():
            raise ArithmeticError("Nonfinite original core input")
        identity=dict(cells=cells,scalar_flow_cells=fcells,period=period,sigma_runtime_hex=sigma.hex(),
            core_radius_hex=float(cfg["core_radius"]).hex(),radius=values[2],diameter_bound=values[3],
            original_joint_steps=int(data.get("total_joint_steps",0)),
            original_geometry_steps=int(data.get("total_geometry_steps",0)),
            original_geometry_restoration_steps=int(data.get("total_geometry_restoration_steps",0)),
            fixed_positive_ray_diagonal=ray.tolist(),fixed_positive_ray_center=center.tolist(),
            fixed_ray_provenance=ray_origin,
            scalar_flow_diagonal=fa.tolist(),scalar_flow_center=fo.tolist(),parameter_sha256=digest(path))
    input_path=out/"actual-core-exact-binary-coefficients.bin"
    input_path.write_bytes(struct.pack("<22d",*values)+np.ascontiguousarray(coef).tobytes()+fcoef.tobytes())
    (out/"core-certificate.cpp").write_text(CPP)
    subprocess.run(["g++","-O3","-std=c++17","-ffp-contract=off","-fno-fast-math","-frounding-math",
                    str(out/"core-certificate.cpp"),"-lmpfr","-lgmp","-o",str(out/"core-certificate")],check=True)
    p=subprocess.run([str((out/"core-certificate").resolve()),str(input_path.resolve()),
        str(cfg["maximum_cell_visits"]),str(cfg["certificate_seconds"])],cwd=out,capture_output=True,text=True)
    (out/"core-native-stdout.txt").write_text(p.stdout)
    (out/"core-native-stderr.txt").write_text(p.stderr)
    if p.returncode:raise RuntimeError(("Directed actual core process failed",p.returncode,p.stderr[-1200:]))
    result=json.loads(p.stdout.strip().splitlines()[-1])
    # Check the new polynomial-interface representation against the exact
    # previously used evaluator at independent genuine core coordinates.
    regular=Path(__file__).with_name("regular_disk_caps.py")
    namespace={}
    exec(compile(regular.read_text(),str(regular),"exec"),namespace)
    field=namespace["CardinalDiskField"](cells,coef)
    audit=np.loadtxt(out/"core-exact-two-jet-interface.txt",ndmin=2)
    z=audit[:,0]+1j*audit[:,1];W=field.evaluate(z)
    if flow:
        sf=namespace["CardinalDiskField"](fcells,np.column_stack((fcoef,np.zeros((len(fcoef),2)))))
        u=sf.evaluate(z)[:,:,0]
        ast_source=Path(__file__).with_name("complete_disk_scalar_flow.py")
        tree=ast.parse(ast_source.read_text())
        node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=="apply_flow_six")
        env={"np":np,"PAIRS":((0,0),(0,1),(1,1))}
        exec(compile(ast.Module(body=[node],type_ignores=[]),str(ast_source),"exec"),env)
        W=env["apply_flow_six"](W,u,fa,fo)
    hx,hy=audit[:,2],audit[:,3]
    scale=np.column_stack((np.ones(len(z)),hx,hy,hx*hx,hx*hy,hy*hy))
    physical=W*scale[:,:,None]
    native=audit[:,4:].reshape(-1,6,3,2)
    outside=np.maximum(np.maximum(native[...,0]-physical,physical-native[...,1]),0)
    error=float(np.max(outside/np.maximum(1,abs(physical)),initial=0))
    if error>cfg["physical_interface_audit_tolerance"]:
        raise ArithmeticError(("The independent actual world six-jet interface changed",error))
    result.update(input_identity=identity,parameter_sha256=digest(path),
        directed_input_sha256=digest(input_path),source_cpp_sha256=hashlib.sha256(CPP.encode()).hexdigest(),
        independent_actual_core_points=len(z),actual_six_jet_interface_roundoff=error,
        exact_real_coefficient_field_certified_not_rounded_sample_jets=True,
        both_runtime_sigma_and_exact_two_pi_over_period_core_domains_checked=True,
        outer_material_annulus_and_closed_waist_still_require_their_own_continuous_certificate=True,
        no_PDE_cone_nearest_foot_or_old_proof_computation_repeated=True,
        physical_parameters_changed=False,completion_claimed=False,
        total_seconds_including_compile=time.perf_counter()-began)
    (out/"summary.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print("ACTUAL_CONTINUOUS_CARTESIAN_CORE_GEOMETRY",json.dumps(result,allow_nan=False),flush=True)

if __name__=="__main__":main()
