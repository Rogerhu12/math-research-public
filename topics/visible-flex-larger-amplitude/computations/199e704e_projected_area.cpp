// Interval midpoint quadrature of a unit-vector projection of the area form.
#include <bits/stdc++.h>
namespace archive {
#include "c9e73f4a_cartesian_bound.cpp"
}
using namespace archive;
using namespace std;
using HV=array<H,3>;
HV derivative(const array<J,3>& x,int a,int b){
    HV out;for(int k=0;k<3;k++)out[k]=x[k].w[a][b]*(fact(a)*fact(b));return out;
}
HV wedge(HV a,HV b){
    HV out;for(int k=0;k<3;k++){int i=(k+1)%3,j=(k+2)%3;out[k]=a[i]*b[j]-a[j]*b[i];}return out;
}
H scal(HV a,HV b){ H z;for(int k=0;k<3;k++) z=z+a[k]*b[k];return z; }
HV projected_normal(HV b){
    HV n;H norm;
    for(int k=0;k<3;k++){n[k]=H((b[k].a+b[k].b)*.5);norm=norm+sq(n[k]);}
    H den(root(norm).b);for(auto& v:n)v=v/den;return n;
}
// B = X_s cross X_u. Use exact first and second product rules on the enclosed jet.
double mag(H x){return max(abs(x.a),abs(x.b));}
H surface_tile(const Block& p,int a,double s,double t,double u,double v){
    auto c=body(p,a,H(.5*(s+t)),H(.5*(u+v)));
    auto b=wedge(derivative(c,1,0),derivative(c,0,1));
    HV n=projected_normal(b);
    auto x=body(p,a,H(s,t),H(u,v));
    auto j=[&](int k,int l,int h,int i){return scal(n,wedge(derivative(x,k,l),derivative(x,h,i)));};
    H btt=j(3,0,0,1)+2*j(2,0,1,1)+j(1,0,2,1);
    H buu=j(1,2,0,1)+2*j(1,1,0,2)+j(1,0,0,3);
    H ds=H(t)-s,du=(H(v)-u)*pi/(2*N);
    return (scal(n,b)-(sq(ds)*mag(btt)+sq(du)*mag(buu))/24)*ds*du;
}
// The filled polar cap is bounded below by its signed projection onto the yz-plane.
H lid(const Block& p,int a,double s,double u,double v){
    auto c=body(p,a,H(s),H(.5*(u+v)));
    auto x=body(p,a,H(s),H(u,v));
    auto d=[&](const array<J,3>& X,int i,int j){return X[1].w[0][i]*X[2].w[0][j]*(fact(i)*fact(j))-X[2].w[0][i]*X[1].w[0][j]*(fact(i)*fact(j));};
    H du=(H(v)-u)*pi/(2*N);return (d(c,0,1)-sq(du)*mag(d(x,1,2)+d(x,0,3))/24)*du/2;
}
int main(int argc,char**argv){try{
    if(argc!=7)throw runtime_error("physical.packet first_angle end_angle angular_subdiv radial_step cut_per_mille");
    char lab[]="load",z[]="0",o[]="1";char* cmd[]={argv[0],argv[1],lab,z,o};
    if(archive::main(5,cmd))throw runtime_error("physical packet load");
    int begin=stoi(argv[2]),end=stoi(argv[3]),nang=stoi(argv[4]);double step=stod(argv[5]);int last=-1;
    int cut_per_mille=stoi(argv[6]); if(cut_per_mille<980||cut_per_mille>994)throw runtime_error("cut index");
    H ceiling=frac(cut_per_mille,1000);double edge=double(cut_per_mille)/1000;
    while(last+1<(int)data7.size()&&data7[last+1].base.r.b<ceiling.a)++last;
    ++last; auto& cut=data7.at(last).base; double fraction=floor((edge-cut.l.b)/cut.width.b*1024.-1.)/1024.; H cutoff=cut.l+cut.width*fraction;
    if(!(fraction>0&&fraction<1&&cutoff.b<ceiling.a&&cutoff.a>edge-.0001))throw runtime_error("cutoff");
    if(last<0||data7[last].base.r.a<.9||begin<0||end>N||end<=begin||nang<1||nang>64||(nang&(nang-1))||step<.000001||step>.02)throw runtime_error("bad partition");
    H total,disc;
    for(int a=begin;a<end;a++){
        H apart,acap;
        for(int j=0;j<=last;j++){
            auto& p=data7[j];int ns=1;while(p.base.width.b>step*ns)ns*=2;
            double fin=j==last?fraction:1.;
            for(int ix=0;ix<ns;ix++)for(int k=0;k<nang;k++)
                apart=apart+surface_tile(p,a,fin*ix/ns,fin*(ix+1)/ns,a+double(k)/nang,a+double(k+1)/nang);
        }
        for(int k=0;k<nang;k++)acap=acap+lid(data7[last],a,fraction,a+double(k)/nang,a+double(k+1)/nang);
        total=total+apart;disc=disc+acap;
        cout<<setprecision(17)<<"angle "<<a<<" surface_lower "<<apart.a<<" cap_lower "<<acap.a<<" last "<<last<<" cut_lower "<<cutoff.a<<"\n"<<flush;
    }
    H hemi=(total+disc)*4;cout<<"hemi_shard_lower "<<hemi.a<<"\n";
}catch(const exception&e){cerr<<e.what()<<"\n";return 2;}}
