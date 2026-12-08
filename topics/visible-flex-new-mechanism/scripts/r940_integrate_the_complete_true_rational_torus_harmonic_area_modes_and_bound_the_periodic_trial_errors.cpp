
struct HarmonicMode{int a,b;};
using Moment=array<I,2>;
using ComplexSeries=array<Series,2>;

ComplexSeries oscillation(const Series &angle){
    ComplexSeries z{};
    auto cs=sc(angle.a[0]);z[0].a[0]=cs.c;z[1].a[0]=cs.s;
    for(int h=1;h<=8;h++){
        I a=0,b=0;
        for(int j=1;j<=h;j++){
            a=a-j*angle.a[j]*z[1].a[h-j];
            b=b+j*angle.a[j]*z[0].a[h-j];
        }
        z[0].a[h]=a/h;z[1].a[h]=b/h;
    }
    return z;
}
Moment mode_error(const Net& x,const Net& y,const Net& u,int axis,HarmonicMode k){
    auto a=series(x,axis),b=series(y,axis),h=series(u,axis);
    Series norm2;
    for(int d=0;d<3;d++)norm2=norm2+square(a[(d+1)%3]*b[(d+2)%3]-a[(d+2)%3]*b[(d+1)%3]);
    auto den=rad(norm2);auto z=oscillation((2*PI)*(I(k.a)*h[0]+I(k.b)*h[1]));
    return {(den*z[0]).a[8],(den*z[1]).a[8]};
}
Moment mode_quadrature(const Net& x,const Net& y,const Net& u,HarmonicMode k){
    auto a=at_nodes(x),b=at_nodes(y),h=at_nodes(u);
    Moment ret{};
    for(int i=0;i<4;i++)for(int j=0;j<4;j++){
        I norm=root(length_sq(cross3(a[i][j],b[i][j])));
        auto cs=sc(2*PI*(k.a*h[i][j][0]+k.b*h[i][j][1]));
        I w=weights[i]*weights[j]*norm;
        ret[0]=ret[0]+w*cs.c;ret[1]=ret[1]+w*cs.s;
    }
    return ret;
}
Moment actual_mode(const P&x,const P&u,HarmonicMode k,int depth){
    Net a=Net(x).derivative(0),b=Net(x).derivative(1),z=Net(u);
    int axis=depth%2;
    try{
        auto p=mode_error(a,b,z,0,k),q=mode_error(a,b,z,1,k);
        I c=I(331776)/(I(9)*40320*40320);
        Moment err={c*(mag(p[0])+I(mag(q[0]))),c*(mag(p[1])+I(mag(q[1])))};
        if(max(err[0].h,err[1].h)<ldexp(1.e-8,-depth)||depth>=13){
            auto ans=mode_quadrature(a,b,z,k);
            for(int j=0;j<2;j++)ans[j]=ans[j]+I(-err[j].h,err[j].h);
            return ans;
        }
        axis=max(mag(p[0]),mag(p[1]))>max(mag(q[0]),mag(q[1]))?0:1;
    }catch(int problem){if(problem!=1||depth>=13)throw;}
    P xl,xh,ul,uh;divideP(x,xl,xh,axis);divideP(u,ul,uh,axis);
    auto lo=actual_mode(xl,ul,k,depth+1),hi=actual_mode(xh,uh,k,depth+1);
    return {lo[0]+hi[0],lo[1]+hi[1]};
}
double minC,maxRho;
void poincare(const P&x,int n,int m,int depth){
    auto a=scalev(I(n),Net(x).derivative(0).range()),b=scalev(I(m),Net(x).derivative(1).range());
    int axis=depth%2;
    try{
        I area=root(length_sq(cross3(a,b))),tr=length_sq(a)+length_sq(b);
        minC=min(minC,(area/tr).l);maxRho=max(maxRho,area.h);return;
    }catch(int problem){if(problem!=1||depth>=15)throw;}
    P lo,hi;divideP(x,lo,hi,axis);
    poincare(lo,n*(1+(axis==0)),m*(1+(axis==1)),depth+1);
    poincare(hi,n*(1+(axis==0)),m*(1+(axis==1)),depth+1);
}
int64_t signed_number(ifstream &f){int64_t z;f.read((char*)&z,sizeof(z));if(!f)throw 5;return z;}
I exact_number(int64_t value){
    if(value<=-(int64_t(1)<<53)||value>=(int64_t(1)<<53))throw 6;
    return I(double(value));
}
int calculate_modes(){
    setup();gauss_setup();make_table();ofstream out("directed-rational-area-fourier-and-harmonic-errors.txt");
    out<<setprecision(17);
    const vector<HarmonicMode> modes={{1,0},{0,1},{1,1},{1,-1},{2,0},{0,2},{2,1},{2,-1},{1,2},{1,-2},{0,3},{3,0},{0,4},{4,0},{3,1},{3,-1},{1,3},{1,-3}};
    for(int frame:{0,47}){
        ifstream in("dirichlet-input-"+to_string(frame)+".bin",ios::binary);
        int n=int(signed_number(in)),m=int(signed_number(in));
        if(n!=96||m!=32)throw 7;
        I dx=exact_number(signed_number(in)),da=exact_number(signed_number(in));
        vector<P> X(n*m),U(n*m);
        for(auto &p:X)for(auto &row:p)for(auto &z:row)for(auto &w:z)w=exact_number(signed_number(in))/dx;
        for(int i=0;i<n;i++)for(int j=0;j<m;j++)for(int k=0;k<6;k++)for(int l=0;l<6;l++){
            auto &s=U[i*m+j][k][l];
            s[0]=exact_number(signed_number(in))/da+(I(i)+I(k)/5)/I(n);
            s[1]=exact_number(signed_number(in))/da+(I(j)+I(l)/5)/I(m);
        }
        if(in.peek()!=EOF)throw 8;
        minC=1e10;maxRho=0;Measure M{};
        for(int c=0;c<n*m;c++){
            poincare(X[c],n,m,0);auto v=integrate(X[c],U[c],0);
            for(int j=0;j<3;j++)M[j]=M[j]+v[j];
        }
        if(!(minC>0))throw 9;
        out<<"H "<<frame<<" "<<minC<<" "<<maxRho;for(I v:M)out<<" "<<v.l<<" "<<v.h;out<<endl;
        for(auto k:modes){
            Moment mom{};
            for(int c=0;c<n*m;c++){
                auto v=actual_mode(X[c],U[c],k,0);
                for(int j=0;j<2;j++)mom[j]=mom[j]+v[j];
            }
            out<<"M "<<frame<<" "<<k.a<<" "<<k.b;
            for(I v:mom)out<<" "<<v.l<<" "<<v.h;
            out<<endl;cout<<"TRUE FULL AREA MODE "<<frame<<" "<<k.a<<" "<<k.b<<" "<<mid(mom[0])<<" "<<mid(mom[1])<<endl;
        }
    }
    return 0;
}
}
int main(){return marked_energy::calculate_modes();}
