// Material derivatives use the original chart. The physical time parameter is one original unit edge.
using Sym3 = array<I,3>;
struct FramedGram { Sym3 value; array<Sym3,3> derivative; };
FramedGram framed_gram(const Grid&grid,int i,int j,const Tile&t,bool moving){
    I u(t.x0,t.x1),v(t.y0,t.y1),s(t.a,t.b);
    auto jet=[&](int dx,int dy,V3*dt){
        int k=moving?t.k0:0;
        V3 a=power_value(grid,k,k,i,j,u,v,dx,dy);
        if(!moving){if(dt)*dt=V3{};return a;}
        V3 b=power_value(grid,k+1,k+1,i,j,u,v,dx,dy),z;
        for(int c=0;c<3;c++){if(dt)(*dt)[c]=b[c]-a[c];z[c]=lerp(a[c],b[c],s);}
        return z;
    };
    Tang T,Dt;T[0]=jet(1,0,&Dt[0]);T[1]=jet(0,1,&Dt[1]);
    V3 xy=jet(1,1,nullptr);
    array<Tang,3> D{Tang{jet(2,0,nullptr),xy},Tang{xy,jet(0,2,nullptr)},Dt};
    FramedGram z{};int left[6]={0,1,2,0,0,1},right[6]={0,1,2,1,2,2};
    for(int f=0;f<6;f++){
        int a=left[f],b=right[f];
        I q=moving?affine_on(t,f):I(a==b?1:0),dq=I(0);
        if(moving){
            bool found=false;
            for(int m=0;m<4;m++)if(t.a<=(m+1)*.25&&t.b>=m*.25){
                I d=4*(I(affine_controls[4*t.k0+m+1][f])-I(affine_controls[4*t.k0+m][f]));
                dq=found?hull(dq,d):d;found=true;
            }
            if(!found)throw 89;
        }
        for(int x=0,k=0;x<2;x++)for(int y=x;y<2;y++,k++){
            I c=T[x][a]*T[y][b];if(a!=b)c=c+T[x][b]*T[y][a];
            z.value[k]=z.value[k]+q*c;
            for(int n=0;n<3;n++){
                I d=D[n][x][a]*T[y][b]+T[x][a]*D[n][y][b];
                if(a!=b)d=d+D[n][x][b]*T[y][a]+T[x][b]*D[n][y][a];
                z.derivative[n][k]=z.derivative[n][k]+q*d+(n==2?dq*c:I(0));
            }
        }
    }
    return z;
}
FramedGram signed_tensor(int i,int j,const Tile&t,bool upper){
    auto X=framed_gram(physical,i,j,t,true),A=framed_gram(shears[0],i,j,t,false),B=framed_gram(shears[1],i,j,t,false);
    I u(t.x0,t.x1),v(t.y0,t.y1),w(weight1),fac=(I(1)+full_alpha)*I(factor),scale=upper?(I(1)+I(tolerance)):(I(1)-I(tolerance));
    V3 H=static_tensor_jet(i,j,u,v),Hx=static_tensor_jet(i,j,u,v,1,0),Hy=static_tensor_jet(i,j,u,v,0,1);
    array<V3,3> DH{Hx,Hy,V3{}};FramedGram out{};
    auto diff=[&](I q,I a,I b,I extra){I r=scale*(fac*((I(1)-w)*a+w*b)+extra);return upper?r-q:q-r;};
    for(int k=0;k<3;k++){
        out.value[k]=diff(X.value[k],A.value[k],B.value[k],H[k]);
        for(int a=0;a<3;a++)out.derivative[a][k]=diff(X.derivative[a][k],A.derivative[a][k],B.derivative[a][k],DH[a][k]);
    }
    return out;
}
bool centered_minor_test(int i,int j,const Tile&t,bool&negative){
    negative=false;if(t.k1!=t.k0+1)return false;
    Tile pt=t;pt.x0=pt.x1=(t.x0+t.x1)*.5;pt.y0=pt.y1=(t.y0+t.y1)*.5;pt.a=pt.b=(t.a+t.b)*.5;
    array<I,3> radius{(I(t.x0,t.x1)-I(pt.x0))/I(physical.nx),(I(t.y0,t.y1)-I(pt.y0))/I(physical.ny),I(t.a,t.b)-I(pt.a)};
    bool pass_all=true;
    for(bool upper:{false,true}){
        auto c=signed_tensor(i,j,pt,upper).value;auto Z=signed_tensor(i,j,t,upper);auto b=Z.value;
        I det=c[0]*c[2]-sq(c[1]),one=c[0];
        if(c[0].h<0||c[2].h<0||det.h<0){negative=true;return false;}
        for(int a=0;a<3;a++){
            auto d=Z.derivative[a];one=one+radius[a]*d[0];
            det=det+radius[a]*(b[2]*d[0]+b[0]*d[2]-2*b[1]*d[1]);
        }
        if(one.l<=0||det.l<=0)pass_all=false;
    }
    return pass_all;
}
