double weight1,factor;
Tang two_jets(const Grid&g,int i,int j,const Tile&t,bool moving){
    int a=moving?t.k0:0,b=moving?t.k1:0;I u(t.x0,t.x1),v(t.y0,t.y1);Tang T;
    for(int k=0;k<2;k++){
        if(b==a+1&&(t.a>0||t.b<1)){
            auto x=power_value(g,a,a,i,j,u,v,k==0,k==1),y=power_value(g,b,b,i,j,u,v,k==0,k==1);
            for(int c=0;c<3;c++)T[k][c]=lerp(x[c],y[c],I(t.a,t.b));
        }else T[k]=power_value(g,a,b,i,j,u,v,k==0,k==1);
    }
    return T;
}
bool pass(int i,int j,const Tile&t){
    Tang v=two_jets(physical,i,j,t,true);array<Tang,2>base;
    I w[2]={I(1)-I(weight1),I(weight1)};array<double,3> g{0,0,0};
    for(int k=0;k<2;k++){
        base[k]=two_jets(shears[k],i,j,t,false);auto p=gram(base[k]);
        for(int a=0;a<3;a++)g[a]+=mid(w[k])*mid(p[a]);
    }
    if(!(g[0]>0))return false;
    double c=g[1]/g[0],y=g[2]-c*g[1];if(!(y>0))return false;
    double f=1/sqrt(g[0]),h=1/sqrt(y);v=whiten(v,f,c,h);
    auto mv=gram(v);array<I,3> ref{},L{},U{},delta{};
    I lo=(I(1)-I(tolerance))*I(factor),hi=(I(1)+I(tolerance))*I(factor);
    for(int z=0;z<2;z++){
        base[z]=whiten(base[z],f,c,h);auto b=gram(base[z]);
        for(int k=0;k<3;k++)ref[k]=ref[k]+w[z]*b[k];
    }
    for(int k=0;k<3;k++){L[k]=mv[k]-lo*ref[k];U[k]=hi*ref[k]-mv[k];}
    if(pd(L[0],L[1],L[2])&&pd(U[0],U[1],U[2]))return true;
    // Contract (T−T_i)·(T+T_i) before hulling the signed Gram differences.
    for(int z=0;z<2;z++){
        if(w[z].h==0)continue;
        auto d=whiten(two_jets(shears[2+z],i,j,t,true),f,c,h);
        Tang sum;for(int a=0;a<2;a++)for(int k=0;k<3;k++)
            sum[a][k]=both(v[a][k]+base[z][a][k],2*base[z][a][k]+d[a][k]);
        delta[0]=delta[0]+w[z]*ip(d[0],sum[0]);
        delta[1]=delta[1]+w[z]*(ip(d[0],sum[1])+ip(d[1],sum[0]))/I(2);
        delta[2]=delta[2]+w[z]*ip(d[1],sum[1]);
    }
    for(int k=0;k<3;k++){
        L[k]=both(L[k],(I(1)-lo)*ref[k]+delta[k]);
        U[k]=both(U[k],(hi-I(1))*ref[k]-delta[k]);
    }
    return pd(L[0],L[1],L[2])&&pd(U[0],U[1],U[2]);
}
