"""Certify only the unproved outer annulus of the exact nineteenth C2 body.

The complete polynomial core and exact waist are already certified. Restore
their exact inputs; never replace the remaining curved collar with a mesh.
"""
import hashlib,json,math,struct,subprocess,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np

CPP = r'''#include <algorithm>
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

I logi(I a){
    if(a.l<=0)throw runtime_error("log domain");
    mpfr_t x,y;mpfr_init2(x,192);mpfr_init2(y,192);
    mpfr_set_d(x,a.l,MPFR_RNDD);mpfr_log(y,x,MPFR_RNDD);double l=mpfr_get_d(y,MPFR_RNDD);
    mpfr_set_d(x,a.h,MPFR_RNDU);mpfr_log(y,x,MPFR_RNDU);double h=mpfr_get_d(y,MPFR_RNDU);
    mpfr_clear(x);mpfr_clear(y);return I(l,h);
}
I atan_first_quadrant(I y,I x){
    if(x.l<0||y.l<0||(x.l==0&&x.h==0&&y.l==0&&y.h==0))throw runtime_error("angular domain");
    mpfr_t xx,yy,z;mpfr_init2(xx,192);mpfr_init2(yy,192);mpfr_init2(z,192);
    double l=10,h=-10;
    for(double a:{x.l,x.h})for(double b:{y.l,y.h}){
        if(a==0&&b==0)throw runtime_error("angular origin");
        mpfr_set_d(xx,a,MPFR_RNDN);mpfr_set_d(yy,b,MPFR_RNDN);
        mpfr_atan2(z,yy,xx,MPFR_RNDD);l=min(l,mpfr_get_d(z,MPFR_RNDD));
        mpfr_atan2(z,yy,xx,MPFR_RNDU);h=max(h,mpfr_get_d(z,MPFR_RNDU));
    }
    mpfr_clear(xx);mpfr_clear(yy);mpfr_clear(z);return I(l,h);
}
const int PX[10]={0,1,0,2,1,0,3,2,1,0},PY[10]={0,0,1,0,1,2,0,1,2,3};
int IDX[4][4];
struct J3{
    array<I,10> c{};
    J3(double a=0){c[0]=I(a);}
    J3(I a){c[0]=a;}
};
J3 operator+(J3 a,const J3&b){for(int i=0;i<10;i++)a.c[i]=a.c[i]+b.c[i];return a;}
J3 operator-(J3 a,const J3&b){for(int i=0;i<10;i++)a.c[i]=a.c[i]-b.c[i];return a;}
J3 operator-(J3 a){for(auto&x:a.c)x=-x;return a;}
J3 operator*(const J3&a,const J3&b){
    J3 z;
    for(int i=0;i<10;i++)for(int j=0;j<10;j++){
        int x=PX[i]+PX[j],y=PY[i]+PY[j];
        if(x+y<=3)z.c[IDX[x][y]]=z.c[IDX[x][y]]+a.c[i]*b.c[j];
    }return z;
}
J3 js(J3 a,I b){for(auto&v:a.c)v=v*b;return a;}
J3 operator/(J3 a,I b){for(auto&v:a.c)v=v/b;return a;}
J3 jlog(J3 a){
    J3 d=a;d.c[0]=I(0);d=d/a.c[0];J3 d2=d*d,d3=d2*d;
    return J3(logi(a.c[0]))+d-d2/I(2)+d3/I(3);
}
J3 jcompose(const array<I,4>&g,J3 a){
    a.c[0]=I(0);return J3(g[0])+js(a,g[1])+js(a*a,g[2]/I(2))+js(a*a*a,g[3]/I(6));
}
J3 jangle(J3 x,J3 y){
    x.c[0]=I(max(0.,x.c[0].l),x.c[0].h);y.c[0]=I(max(0.,y.c[0].l),y.c[0].h);
    I den=sq(x.c[0])+sq(y.c[0]);I u=x.c[0]/den,v=-y.c[0]/den;
    J3 dx=x,dy=y;dx.c[0]=I(0);dy.c[0]=I(0);
    J3 re=js(dx,u)-js(dy,v),im=js(dx,v)+js(dy,u);
    J3 re2=re*re-im*im,im2=js(re*im,I(2));
    J3 im3=re2*im+im2*re;
    return J3(atan_first_quadrant(y.c[0],x.c[0]))+im-im2/I(2)+im3/I(3);
}
using W3=array<J3,3>;
struct Primitive{
    I a,b;vector<I> c[2];double error[2][4];
};
vector<Primitive> curve;
I actualR,actualQuarter;
double waistHeight;
array<array<I,4>,2> gamma_jets(I s){
    array<array<I,4>,2> answer{};bool first=true;
    auto start=lower_bound(curve.begin(),curve.end(),s.l,[](const Primitive&p,double x){return p.b.h<x;});
    for(auto it=start;it!=curve.end()&&it->a.l<=s.h;++it){
        I restrict(max(s.l,it->a.l),min(s.h,it->b.h));I h=restrict-it->a;
        array<array<I,4>,2> part{};
        for(int c=0;c<2;c++)for(int j=0;j<4;j++){
            I z=0;
            for(int n=int(it->c[c].size())-1;n>=j;n--){
                int factor=1;for(int k=0;k<j;k++)factor*=n-k;
                z=z*h+I(factor)*it->c[c][n];
            }
            part[c][j]=z+I(-it->error[c][j],it->error[c][j]);
            if(first)answer[c][j]=part[c][j];else answer[c][j]=hull(answer[c][j],part[c][j]);
        }first=false;
    }
    if(first)throw runtime_error("No complete exact primitive for the true angular interval");
    return answer;
}
J3 cutoff(J3 ell){
    if(ell.c[0].h<=extension)return J3(0);
    if(ell.c[0].l>=(I(extension)+I(transition)).h)return J3(1);
    I raw=(ell.c[0]-I(extension))/I(transition);
    I u(max(0.,raw.l),min(1.,raw.h)),one=I(1)-u;
    I u2=sq(u),u3=u2*u;
    array<I,4> h;
    h[0]=u3*(I(10)-I(15)*u+I(6)*u2);
    h[0]=I(max(0.,h[0].l),min(1.,h[0].h));
    h[1]=I(30)*u2*sq(one)/I(transition);
    h[2]=I(60)*u*one*(I(1)-I(2)*u)/sq(I(transition));
    h[3]=I(60)*(I(1)-I(6)*u+I(6)*u2)/(sq(I(transition))*I(transition));
    if(ell.c[0].l<extension||ell.c[0].h>(I(extension)+I(transition)).l)
        for(int j=1;j<4;j++)h[j]=hull(h[j],I(0));
    return jcompose(h,ell);
}
I affine_bezier(vector<I> a,I t){
    for(int n=int(a.size())-1;n>0;n--)for(int i=0;i<n;i++)a[i]=a[i]+t*(a[i+1]-a[i]);
    return a[0];
}
W3 polynomial(P p,I xx,I yy,int ix,int iy,int cells){
    double cell=2./cells;I u=(xx-I(-1+cell*ix))/I(cell),v=(yy-I(-1+cell*iy))/I(cell);
    int factorial[4]={1,1,2,6};W3 out{};
    for(int k=0;k<10;k++){
        P q=p;int nx=3,ny=3;
        for(int n=0;n<PX[k];n++){
            for(int i=0;i<nx;i++)for(int j=0;j<=ny;j++)q[i][j]=mul(I(nx),sub(q[i+1][j],q[i][j]));
            nx--;
        }
        for(int n=0;n<PY[k];n++){
            for(int i=0;i<=nx;i++)for(int j=0;j<ny;j++)q[i][j]=mul(I(ny),sub(q[i][j+1],q[i][j]));
            ny--;
        }
        I scale=I(1)/I(factorial[PX[k]]*factorial[PY[k]]);
        for(int n=0;n<PX[k]+PY[k];n++)scale=scale/I(cell);
        for(int c=0;c<3;c++){
            vector<I> columns(ny+1);
            for(int j=0;j<=ny;j++){vector<I> column(nx+1);for(int i=0;i<=nx;i++)column[i]=q[i][j][c];columns[j]=affine_bezier(column,u);}
            out[c].c[k]=scale*affine_bezier(columns,v);
        }
    }return out;
}
W3 actual_world(P p,I xx,I yy,int ix,int iy,int cells){
    J3 x(xx),y(yy);x.c[1]=I(1);y.c[2]=I(1);
    J3 ell=js(jlog(x*x+y*y),I(-.5)*actualR);
    J3 H=cutoff(ell);W3 poly=polynomial(p,xx,yy,ix,iy,cells);
    if(ell.c[0].l>=(I(extension)+I(transition)).h)return poly;
    int sx=mid(xx)>=0?1:-1,sy=mid(yy)>=0?1:-1;
    J3 theta=jangle(js(x,I(sx)),js(y,I(sy)));
    J3 s=js(theta,actualR);auto gam=gamma_jets(s.c[0]);
    W3 collar={js(jcompose(gam[0],s),I(sx)),J3(waistHeight)+ell,js(jcompose(gam[1],s),I(sy))};
    W3 z;for(int c=0;c<3;c++)z[c]=collar[c]+H*(poly[c]-collar[c]);return z;
}
J raw_six(const W3&w){
    J z{};const int slot[6]={0,1,2,3,4,5},factor[6]={1,1,1,2,1,2};
    for(int k=0;k<6;k++)for(int c=0;c<3;c++)z[k][c]=I(factor[k])*w[c].c[slot[k]];
    return z;
}
array<J,2> raw_derivatives(const W3&w){
    array<J,2> z{};
    const int slot[2][6]={{1,3,4,6,7,8},{2,4,5,7,8,9}};
    const int fac[2][6]={{1,2,1,6,2,2},{1,1,2,2,2,6}};
    for(int a=0;a<2;a++)for(int k=0;k<6;k++)for(int c=0;c<3;c++)z[a][k][c]=I(fac[a][k])*w[c].c[slot[a][k]];
    return z;
}
Net correlated_first_jets(const J&m,const array<J,2>&d,I hx,I hy){
    Net z{};
    for(int i=0;i<4;i++)for(int j=0;j<4;j++){
        I u=I(-1)+I(2)*I(i)/I(3),v=I(-1)+I(2)*I(j)/I(3);
        for(int k=0;k<6;k++)z[4*i+j][k]=add(m[k],add(mul(hx*u,d[0][k]),mul(hy*v,d[1][k])));
    }return z;
}
struct RimBox{int i,j,depth;double x0,x1,y0,y1;};
int main(int argc,char**argv){
    if(argc!=5||!numeric_limits<double>::is_iec559||fegetround()!=FE_TONEAREST||numeric_limits<double>::denorm_min()==0)return 2;
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)IDX[i][j]=-1;
    for(int i=0;i<10;i++)IDX[PX[i]][PY[i]]=i;
    ifstream input(argv[1],ios::binary);double h[18];input.read((char*)h,sizeof h);
    int cells=int(h[0]);radius=h[1];D=h[2];signN=h[3];cut=h[4];extension=h[5];transition=h[6];waistHeight=h[7];
    int degree=int(h[8]),ncurve=int(h[9]);actualR=I(h[10],h[11]);actualQuarter=I(h[12],h[13]);
    for(int c=0;c<3;c++){ray[c]=I(h[14+c]);center[c]=I(0);}period=h[17];
    if(cells<=0||(cells&(cells-1))||degree<3||degree>20||ncurve<1||abs(signN)!=1||cut<=0||cut>=1)return 3;
    vector<double> co((cells+3)*(cells+3)*3);input.read((char*)co.data(),co.size()*sizeof(double));
    for(int k=0;k<ncurve;k++){
        Primitive p;double ends[4];input.read((char*)ends,sizeof ends);p.a=I(ends[0],ends[1]);p.b=I(ends[2],ends[3]);
        for(int c=0;c<2;c++)for(int n=0;n<=degree;n++){
            double bounds[2];input.read((char*)bounds,sizeof bounds);p.c[c].push_back(I(bounds[0],bounds[1]));
        }
        input.read((char*)p.error,sizeof p.error);curve.push_back(move(p));
    }
    if(!input||input.peek()!=EOF)return 4;
    for(int i=1;i<ncurve;i++)if(curve[i].a.l>curve[i-1].b.h)throw runtime_error("Exact primitive coverage gap");
    I core2=sq(I(cut));I pure=ex(I(-2)*(I(extension)+I(transition))/actualR);
    if(core2.h>=pure.l)return 5;
    vector<P> p(cells*cells);for(int i=0;i<cells;i++)for(int j=0;j<cells;j++)p[i*cells+j]=convert(co,cells,i,j,3,false);
    vector<RimBox> stack;
    for(int i=0;i<cells;i++)for(int j=0;j<cells;j++){
        double x0=-1+2.*i/cells,x1=-1+2.*(i+1)/cells,y0=-1+2.*j/cells,y1=-1+2.*(j+1)/cells;
        if((min_square(x0,x1)+min_square(y0,y1)).l>1||(max_square(x0,x1)+max_square(y0,y1)).h<core2.l)continue;
        stack.push_back({i,j,0,x0,x1,y0,y1});
    }
    bool symmetric=true;int side=cells+3;
    for(int i=0;i<side;i++)for(int j=0;j<side;j++)for(int c=0;c<3;c++){
        double z=co[(i*side+j)*3+c];
        if(co[((side-1-i)*side+j)*3+c]!=(c==0?-z:z)||co[(i*side+side-1-j)*3+c]!=(c==2?-z:z))
            symmetric=false;
    }
    vector<RimBox> original=stack;stack.clear();ifstream resume(argv[4]);RimBox rb;
    long restored_pending=0,symmetric_reductions=0;
    while(resume>>rb.i>>rb.j>>rb.depth>>rb.x0>>rb.x1>>rb.y0>>rb.y1){
        double cell=2./cells,rx=-1+cell*rb.i,ry=-1+cell*rb.j;
        if(rb.i<0||rb.i>=cells||rb.j<0||rb.j>=cells||rb.depth<0||rb.depth>26||
            rb.x0<rx||rb.x1>rx+cell||rb.y0<ry||rb.y1>ry+cell||rb.x0>=rb.x1||rb.y0>=rb.y1)
            throw runtime_error("Restored annulus box is outside its original spline cell");
        restored_pending++;
        if(symmetric&&(rb.x1<=0||rb.y1<=0)){symmetric_reductions++;continue;}
        stack.push_back(rb);
    }
    if(!resume.eof()||restored_pending==0)throw runtime_error("Incomplete retained annulus remainder");
    if(symmetric)for(const auto&b:stack)if(b.x0<0||b.y0<0)throw runtime_error("A retained box crosses a symmetry axis");
    ofstream audit("rim-independent-actual-two-jets.txt");audit<<setprecision(17);
    for(size_t k=0;k<original.size();k+=max<size_t>(1,original.size()/128)){
        auto b=original[k];double x=(b.x0+b.x1)/2,y=(b.y0+b.y1)/2;
        if(x*x+y*y>1||x*x+y*y<cut*cut)continue;
        J w=raw_six(actual_world(p[b.i*cells+b.j],I(x),I(y),b.i,b.j,cells));
        audit<<x<<" "<<y;for(auto a:w)for(auto z:a)audit<<" "<<z.l<<" "<<z.h;audit<<"\n";
    }
    ofstream good("rim-passed-boxes.txt"),unresolved("rim-unresolved-boxes.txt"),failurefile("rim-strict-witness.json"),allfail("all-rim-strict-witnesses.jsonl");
    allfail<<setprecision(17);long failed_points=0;string firstfailure;double firstx=0,firsty=0;
    good<<setprecision(17);unresolved<<setprecision(17);failurefile<<setprecision(17);
    auto began=chrono::steady_clock::now();long visited=0,passed=0,discarded=0,maxvisits=stol(argv[2]),initial=stack.size();
    double seconds=stod(argv[3]),minf=1e100,mins=1e100,minp=1e100;int maxdepth=0;long arithmetic_errors=0;string first_arithmetic_error,failure;double wx=0,wy=0;
    vector<RimBox> difficult;
    while(!stack.empty()){
        auto b=stack.back();stack.pop_back();maxdepth=max(maxdepth,b.depth);
        if((min_square(b.x0,b.x1)+min_square(b.y0,b.y1)).l>1||(max_square(b.x0,b.x1)+max_square(b.y0,b.y1)).h<core2.l){discarded++;continue;}
        visited++;double x=(b.x0+b.x1)/2,y=(b.y0+b.y1)/2;Decision d{false,(b.x1-b.x0)>=(b.y1-b.y0)?0:1,-1,-1,-1};J at{};
        bool have=false;
        try{
            at=raw_six(actual_world(p[b.i*cells+b.j],I(x),I(y),b.i,b.j,cells));have=true;
            if((max_square(b.x0,b.x1)+max_square(b.y0,b.y1)).h<pure.l){
                P patch=p[b.i*cells+b.j];double cell=2./cells;
                int lx=int(llround(log2(cell/(b.x1-b.x0)))),ly=int(llround(log2(cell/(b.y1-b.y0))));
                int ix=int(llround((b.x0-(-1+cell*b.i))/(b.x1-b.x0))),iy=int(llround((b.y0-(-1+cell*b.j))/(b.y1-b.y0)));
                if(lx<0||lx>26||ly<0||ly>26||ldexp(cell,-lx)!=b.x1-b.x0||ldexp(cell,-ly)!=b.y1-b.y0||
                    -1+cell*b.i+ix*(b.x1-b.x0)!=b.x0||-1+cell*b.j+iy*(b.y1-b.y0)!=b.y0)
                    throw runtime_error("Restored polynomial subpatch is not the stated dyadic rectangle");
                for(int level=lx-1;level>=0;level--){P l,h;split(patch,l,h,0);patch=((ix>>level)&1)?h:l;}
                for(int level=ly-1;level>=0;level--){P l,h;split(patch,l,h,1);patch=((iy>>level)&1)?h:l;}
                d=decide(jets(patch));
            }else{
                auto derivative=raw_derivatives(actual_world(p[b.i*cells+b.j],I(b.x0,b.x1),I(b.y0,b.y1),b.i,b.j,cells));
                auto net=correlated_first_jets(at,derivative,I((b.x1-b.x0)/2),I((b.y1-b.y0)/2));d=decide(net);
            }
        }catch(const exception&e){arithmetic_errors++;if(first_arithmetic_error.empty())first_arithmetic_error=e.what();}
        if(d.pass){
            passed++;minf=min(minf,d.focal);mins=min(mins,d.support);minp=min(minp,d.point);
            good<<b.i<<" "<<b.j<<" "<<b.depth<<" "<<b.x0<<" "<<b.x1<<" "<<b.y0<<" "<<b.y1<<" "<<d.focal<<" "<<d.support<<" "<<d.point<<"\n";
            continue;
        }
        if(have&&(sq(I(x))+sq(I(y))).l>=core2.h&&(sq(I(x))+sq(I(y))).h<=1){
            try{failure=witness(at);}catch(const exception&){}
            if(!failure.empty()){
                wx=x;wy=y;difficult.push_back(b);failed_points++;
                if(firstfailure.empty()){firstfailure=failure;firstx=x;firsty=y;}
                allfail<<"{\"type\":\""<<failure<<"\",\"x\":"<<x<<",\"y\":"<<y<<"}\n";
                continue;
            }
        }
        if(b.depth>=26){difficult.push_back(b);continue;}
        double elapsed=chrono::duration<double>(chrono::steady_clock::now()-began).count();
        if(visited>=maxvisits||elapsed>=seconds){difficult.push_back(b);break;}
        RimBox a=b,c=b;a.depth++;c.depth++;
        if(d.dim==0){a.x1=c.x0=x;}else{a.y1=c.y0=y;}
        stack.push_back(a);stack.push_back(c);
    }
    difficult.insert(difficult.end(),stack.begin(),stack.end());
    if(!firstfailure.empty()){failure=firstfailure;wx=firstx;wy=firsty;}
    for(auto b:difficult)unresolved<<b.i<<" "<<b.j<<" "<<b.depth<<" "<<b.x0<<" "<<b.x1<<" "<<b.y0<<" "<<b.y1<<"\n";
    failurefile<<"{\"type\":\""<<failure<<"\",\"x\":"<<wx<<",\"y\":"<<wy<<"}\n";
    cout<<setprecision(17)<<"{\"initial_cells\":"<<initial<<",\"visited\":"<<visited<<",\"passed\":"<<passed
        <<",\"outside_discarded\":"<<discarded<<",\"unresolved\":"<<difficult.size()<<",\"maximum_depth\":"<<maxdepth
        <<",\"arithmetic_errors\":"<<arithmetic_errors<<",\"first_arithmetic_error\":\""<<first_arithmetic_error<<"\""
        <<",\"restored_unresolved_boxes\":"<<restored_pending<<",\"exact_reflection_reductions\":"<<symmetric_reductions
        <<",\"both_raw_coefficient_reflections_exact\":"<<(symmetric?"true":"false")
        <<",\"inner_core_radius\":"<<cut<<",\"normal_radius\":"<<radius<<",\"diameter_bound\":"<<D
        <<",\"normalized_focal_pencil_lower\":"<<(passed?minf:0)<<",\"positive_flow_support_lower\":"<<(passed?mins:0)
        <<",\"centered_radius_reserve_lower\":"<<(passed?minp:0)<<",\"strict_point_failure\":\""<<failure<<"\""
        <<",\"whole_cartesian_annulus_certified\":"<<(difficult.empty()&&failure.empty()?"true":"false")
        <<",\"seconds\":"<<chrono::duration<double>(chrono::steady_clock::now()-began).count()<<"}\n";
    return 0;
}
'''
def sha(path):
    with Path(path).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def downward(value):
    out=float(value)
    if Fraction.from_float(out)>value:out=math.nextafter(out,-math.inf)
    return out
def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_bytes());out.mkdir(exist_ok=True,parents=True)
    began=time.perf_counter();parent=root/cfg["new_parent_member"];original=root/cfg["old_parent_member"];table=root/cfg["primitive_member"]
    if sha(parent)!=cfg["new_parent_sha256"] or sha(original)!=cfg["old_parent_sha256"] or sha(table)!=cfg["primitive_sha256"]:
        raise ArithmeticError("The actual repaired world, its predecessor or exact waist changed")
    with np.load(parent,allow_pickle=False) as p,np.load(original,allow_pickle=False) as old:
        if int(p["total_joint_steps"])!=19 or int(p["new_annulus_geometry_restoration_steps"])!=2:
            raise ArithmeticError("Restore exactly the two accepted local physical repairs")
        for key in ("cells","period","h","extension","transition","outward_sign","waist_parameters",
                    "diameter_bound","radius","material_chart_coefficients","material_chart_cells","material_map_composition_json"):
            if not np.array_equal(p[key],old[key]):raise ArithmeticError("The waist, material map or geometric gate changed: "+key)
        cells=int(p["cells"]);coef=np.asarray(p["coefficients"],dtype="<f8");before=np.asarray(old["coefficients"],dtype="<f8")
        rwork=float(p["radius"]);D=float(p["diameter_bound"]);h=float(p["h"])
        e=float(p["extension"]);tr=float(p["transition"]);P=float(p["period"]);sign=float(p["outward_sign"])
        params=np.asarray(p["waist_parameters"],float)
    changed=np.any(coef!=before,axis=1).reshape(cells+3,cells+3)
    if not np.any(changed):raise ArithmeticError("No actual physical repair was supplied")
    cut=Fraction.from_float(cfg["unchanged_core_radius"]);minimum=None
    for i,j in np.argwhere(changed):
        x0=Fraction(-1)+Fraction(2*max(0,int(i)-3),cells);x1=Fraction(-1)+Fraction(2*(min(cells-1,int(i))+1),cells)
        y0=Fraction(-1)+Fraction(2*max(0,int(j)-3),cells);y1=Fraction(-1)+Fraction(2*(min(cells-1,int(j))+1),cells)
        dx=Fraction(0) if x0<=0<=x1 else min(abs(x0),abs(x1));dy=Fraction(0) if y0<=0<=y1 else min(abs(y0),abs(y1))
        distance=dx*dx+dy*dy
        if distance<=cut*cut:raise ArithmeticError("An actual changed basis reaches the retained exact central disk")
        minimum=distance if minimum is None else min(minimum,distance)
    affected=np.empty((cells,cells),bool)
    for i in range(cells):
        for j in range(cells):affected[i,j]=np.any(changed[i:i+4,j:j+4])
    previous=json.loads((root/cfg["previous_summary_member"]).read_bytes())
    r=float(previous["normal_radius"])
    if Fraction.from_float(r)<=Fraction.from_float(D)/10 or r>rwork:
        raise ArithmeticError("The complete certificate radius no longer pays the actual required diameter upper bound")
    with np.load(table,allow_pickle=False) as t:
        if float(t["radius"])!=rwork or float(t["diameter"])!=D or float(t["height"])!=h or not np.array_equal(t["actual_free_waist_parameters"],params):
            raise ArithmeticError("The exact waist is not the same retained curve")
        degree=int(t["degree"]);R=np.asarray(t["R"],float);quarter=np.asarray(t["quarter"],float)
        ray=np.asarray(t["positive_ray_diagonal"],float);controls=np.asarray(t["actual_four_angular_controls"],float)
        if not np.array_equal(ray,np.asarray(cfg["positive_ray_numerators"],float)/2**20):raise ArithmeticError("The single positive flow changed")
        ends=np.asarray(t["endpoints"],dtype="<f8");cc=np.asarray(t["coefficients"],dtype="<f8");err=np.asarray(t["remainder"],dtype="<f8")
    header=[cells,r,D,sign,float(cut),e,tr,h,degree,len(ends),*R,*quarter,*ray,P]
    binary=out/"actual-annulus-exact-input.bin"
    with binary.open("wb") as stream:
        stream.write(struct.pack("<18d",*header));stream.write(np.ascontiguousarray(coef).tobytes())
        for k in range(len(ends)):
            for value in (ends[k],cc[k],err[k]):stream.write(np.ascontiguousarray(value).tobytes())
    old_binary=root/cfg["previous_binary_member"]
    if sha(old_binary)!=cfg["previous_directed_input_sha256"]:raise ArithmeticError("The old actual residual certificate changed")
    ob=old_binary.read_bytes();nb=binary.read_bytes();coefficient_end=18*8+coef.size*8
    oldhead=np.frombuffer(ob[:18*8],dtype="<f8");newhead=np.frombuffer(nb[:18*8],dtype="<f8")
    allowed=oldhead.copy();allowed[4]=float(cut)
    if not np.array_equal(allowed,newhead) or ob[coefficient_end:]!=nb[coefficient_end:]:
        raise ArithmeticError("Only the actual spline coefficients and central reuse cutoff may change")
    if not np.array_equal(np.frombuffer(ob[18*8:coefficient_end],dtype="<f8").reshape(before.shape),before):
        raise ArithmeticError("The old exact certificate used another physical field")
    old_pending=np.loadtxt(root/cfg["previous_unresolved_member"],ndmin=2)
    if len(old_pending)!=previous["unresolved"] or old_pending.shape[1]!=7:raise ArithmeticError("Incomplete previous annulus remainder")
    inherited=0;old_passed=0;inherited_min=[math.inf]*3;old_cover=[]
    for entry in cfg["previous_passed_covers"]:
        rows=np.loadtxt(root/entry["member"],ndmin=2)
        if len(rows)!=entry["passed_boxes"] or rows.shape[1]!=10:raise ArithmeticError("A previous certified box file changed")
        ij=rows[:,:2].astype(int)
        if np.any(rows[:,:2]!=ij) or np.any(ij<0) or np.any(ij>=cells):raise ArithmeticError("Invalid previous original spline cell")
        keep=~affected[ij[:,0],ij[:,1]];nkeep=int(np.sum(keep));old_passed+=len(rows);inherited+=nkeep
        if entry["radius"]<r:raise ArithmeticError("A previous tube certificate is too small to inherit")
        if nkeep:
            focal=downward(Fraction.from_float(float(np.min(rows[keep,7])))*Fraction.from_float(r)/Fraction.from_float(entry["radius"]))
            inherited_min[0]=min(inherited_min[0],focal)
            inherited_min[1]=min(inherited_min[1],float(np.min(rows[keep,8])))
            inherited_min[2]=min(inherited_min[2],float(np.min(rows[keep,9])))
        old_cover.append(dict(run=entry["run"],old_passed=len(rows),inherited_unchanged=nkeep,
            invalidated_by_actual_coefficient_support=len(rows)-nkeep,member_sha256=sha(root/entry["member"])))
    if old_passed!=previous["passed"]:raise ArithmeticError("Not every previous passed leaf was accounted for")
    pending=[];old_unchanged_pending=0
    for row in old_pending:
        i,j=int(row[0]),int(row[1])
        if not affected[i,j]:pending.append(tuple(row));old_unchanged_pending+=1
    # Re-cover each genuinely changed original polynomial cell only once,
    # instead of rechecking its hundreds of thousands of old fine leaves.
    changed_cells=0
    for i,j in np.argwhere(affected):
        i=int(i);j=int(j);x0=-1+2*i/cells;x1=-1+2*(i+1)/cells;y0=-1+2*j/cells;y1=-1+2*(j+1)/cells
        dx=0. if x0<=0<=x1 else min(abs(x0),abs(x1));dy=0. if y0<=0<=y1 else min(abs(y0),abs(y1))
        if dx*dx+dy*dy>1:continue
        if max(x0*x0,x1*x1)+max(y0*y0,y1*y1)<float(cut*cut):continue
        pending.append((i,j,0,x0,x1,y0,y1));changed_cells+=1
    todo=out/"actual-changed-or-previously-unresolved-original-boxes.txt"
    todo.write_text("".join("%d %d %d %.17g %.17g %.17g %.17g\n"%tuple(row) for row in pending))
    source=out/"exact-annulus-certificate.cpp";source.write_text(CPP)
    subprocess.run(["g++","-O3","-std=c++17","-ffp-contract=off","-fno-fast-math","-frounding-math",
        str(source),"-lmpfr","-lgmp","-o",str(out/"exact-annulus-certificate")],check=True)
    process=subprocess.run([str((out/"exact-annulus-certificate").resolve()),str(binary.resolve()),
        str(cfg["maximum_cell_visits"]),str(cfg["certificate_seconds"]),str(todo.resolve())],cwd=out,capture_output=True,text=True)
    (out/"annulus-native-stdout.txt").write_text(process.stdout);(out/"annulus-native-stderr.txt").write_text(process.stderr)
    if process.returncode:raise ArithmeticError(("Actual changed world certificate failed",process.returncode,process.stderr[-1800:]))
    result=json.loads(process.stdout.strip().splitlines()[-1])
    if result["restored_unresolved_boxes"]!=len(pending):raise ArithmeticError("A genuinely changed original cell or old remainder was omitted")
    newpassed=result["passed"];result["new_passed_boxes"]=newpassed;result["passed"]+=inherited
    if inherited:
        for k,key in enumerate(("normalized_focal_pencil_lower","positive_flow_support_lower","centered_radius_reserve_lower")):
            result[key]=min(result[key],inherited_min[k]) if newpassed else inherited_min[k]
    from regular_disk_caps import CardinalDiskField,ClosedDiskCarrier
    from actual_closed_waist import restored_gamma
    reference=ClosedDiskCarrier(restored_gamma(root,P,dict(waist_parameters=params.tolist())),P,h,e,tr,CardinalDiskField(cells,coef))
    audit=np.loadtxt(out/"rim-independent-actual-two-jets.txt",ndmin=2);xy=audit[:,0]+1j*audit[:,1]
    raw=reference.evaluate(xy);bounds=audit[:,2:].reshape(-1,6,3,2)
    difference=np.maximum(np.maximum(bounds[...,0]-raw,raw-bounds[...,1]),0)
    relative=float(np.max(difference/np.maximum(1,abs(raw)),initial=0))
    if relative>cfg["maximum_original_two_jet_interface_difference"]:raise ArithmeticError(("Exact repaired interface changed",relative))
    result.update(status="completed",actual_repaired_parameter_sha256=sha(parent),original_parameter_sha256=sha(original),
        primitive_table_sha256=sha(table),directed_binary_input_sha256=sha(binary),
        source_cpp_sha256=hashlib.sha256(CPP.encode()).hexdigest(),original_core_radius_reused=float(cut),
        exact_squared_distance_to_every_changed_coefficient_support_lower=str(minimum),
        actually_changed_coefficient_nodes=int(np.sum(changed)),actually_changed_original_cells=changed_cells,
        unchanged_old_pending_boxes=old_unchanged_pending,previous_passed_boxes_inherited=inherited,
        previous_passed_boxes_invalidated_only_where_the_actual_field_changed=old_passed-inherited,
        complete_previous_coverage_accounting=old_cover,
        all_retained_strict_point_witnesses=sum(1 for line in (out/"all-rim-strict-witnesses.jsonl").read_text().splitlines() if line.strip()),
        whole_repaired_north_and_south_caps_certified=result["whole_cartesian_annulus_certified"],
        whole_repaired_bare_sphere_focal_support_and_point_ball_certified=result["whole_cartesian_annulus_certified"],
        exact_waist_and_material_maps_unchanged=True,all_unaffected_old_proofs_preserved=True,
        independent_actual_two_jet_points=len(audit),actual_two_jet_interface_relative_difference=relative,
        old_world_optimization_or_nearest_foot_search_repeated=False,
        moving_panel_common_metric_and_completion_claimed=False,total_seconds_including_compile=time.perf_counter()-began)
    (out/"summary.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print("ACTUAL_REPAIRED_NINETEENTH_COMPLETE_CAP_CERTIFICATE",json.dumps(result,allow_nan=False),flush=True)
if __name__=="__main__":main()
