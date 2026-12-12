#include "static_log_factor.hpp"
using Sym2=array<I,3>;
bool mixed_positive(const Sym2&A,const Sym2&B){
    auto good=[&](double t){
        if(!(0<=t&&t<=1))return false;
        Sym2 C;
        for(int k=0;k<3;k++)C[k]=(I(1)-I(t))*A[k]+I(t)*B[k];
        return pd(C[0],C[1],C[2]);
    };
    if(pd(A[0],A[1],A[2])||pd(B[0],B[1],B[2]))return true;
    // Floating midpoints select a legal coefficient. Only outward interval SPD accepts it.
    array<double,3>a,d;
    for(int k=0;k<3;k++){a[k]=mid(A[k]);d[k]=mid(B[k])-a[k];}
    double c2=d[0]*d[2]-d[1]*d[1];
    double c1=a[0]*d[2]+a[2]*d[0]-2*a[1]*d[1];
    if(c2<0&&good(-c1/(2*c2)))return true;
    for(double t:{.5,.25,.75,.0625,.9375,.015625,.984375})if(good(t))return true;
    return false;
}
bool pass(int i,int j,const Tile&t){
    Tang v=two_jets(physical,i,j,t,true);
    array<Tang,2> refjet;
    I wt[2]={I(1)-I(weight1),I(weight1)};
    array<double,3> midpoint{};
    for(int m=0;m<2;m++){
        refjet[m]=two_jets(shears[m],i,j,t,false);
        auto g=gram(refjet[m]);for(int k=0;k<3;k++)midpoint[k]+=mid(wt[m])*mid(g[k]);
    }
    if(!(midpoint[0]>0))return false;
    double c=midpoint[1]/midpoint[0],s=midpoint[2]-c*midpoint[1];
    if(!(s>0))return false;
    double f=1/sqrt(midpoint[0]),h=1/sqrt(s);v=whiten(v,f,c,h);
    Sym2 g{},mv=gram(v),oldmix{},direct[2],delta[2];
    for(int m=0;m<2;m++){
        refjet[m]=whiten(refjet[m],f,c,h);auto z=gram(refjet[m]);
        for(int k=0;k<3;k++)g[k]=g[k]+wt[m]*z[k];
    }
    I a=I(factor)*exp_logjet(logjet(i,j,I(t.x0,t.x1),I(t.y0,t.y1),0,0));
    const I E0(THRESHOLD),eta(GAIN),sc=sq(I(SCALE_NUM))/sq(I(SCALE_DEN));
    for(int k=0;k<3;k++){
        direct[0][k]=sc*mv[k]-(I(1)-E0)*a*g[k];
        direct[1][k]=(I(1)+E0)*a*g[k]-sc*mv[k];
    }
    bool ok[2];for(int m=0;m<2;m++)ok[m]=pd(direct[m][0],direct[m][1],direct[m][2]);
    if(ok[0]&&ok[1])return true;
    Tang D=whiten(two_jets(shears[4],i,j,t,true),f,c,h),S;
    for(int p=0;p<2;p++)for(int k=0;k<3;k++)S[p][k]=I(2)*v[p][k]-D[p][k];
    Sym2 gap{ip(D[0],S[0]),(ip(D[0],S[1])+ip(D[1],S[0]))/I(2),ip(D[1],S[1])};
    for(int k=0;k<3;k++){
        gap[k]=gap[k]+(sc-I(1))*mv[k];
        delta[0][k]=gap[k]-eta*a*g[k];
        delta[1][k]=I(0)-gap[k]-eta*a*g[k];
    }
    for(int m=0;m<2;m++)if(!ok[m])ok[m]=mixed_positive(direct[m],delta[m]);
    if(ok[0]&&ok[1])return true;
    // A second, algebraically equivalent enclosure for the new absolute residual.
    for(int m=0;m<2;m++){
        Tang z=whiten(two_jets(shears[2+m],i,j,t,true),f,c,h);
        for(int p=0;p<2;p++)for(int k=0;k<3;k++)S[p][k]=both(v[p][k]+refjet[m][p][k],I(2)*refjet[m][p][k]+z[p][k]);
        oldmix[0]=oldmix[0]+wt[m]*ip(z[0],S[0]);
        oldmix[1]=oldmix[1]+wt[m]*(ip(z[0],S[1])+ip(z[1],S[0]))/I(2);
        oldmix[2]=oldmix[2]+wt[m]*ip(z[1],S[1]);
    }
    for(int k=0;k<3;k++){
        direct[0][k]=both(direct[0][k],(sc-(I(1)-E0)*a)*g[k]+sc*oldmix[k]);
        direct[1][k]=both(direct[1][k],((I(1)+E0)*a-sc)*g[k]-sc*oldmix[k]);
    }
    for(int m=0;m<2;m++)if(!ok[m])ok[m]=mixed_positive(direct[m],delta[m]);
    return ok[0]&&ok[1];
}
