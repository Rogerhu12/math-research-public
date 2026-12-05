// Directed geometry on the fixed new collar. Reuse both official input consumers.
#include <bits/stdc++.h>
namespace archive {
#include "c9e73f4a_global_gram_bound.cpp"
}
using namespace archive;
using namespace std;

H vb=frac(1993,2000), ve=frac(499,500);
H pose=H(36839412720369.)/H(35184372088832.);
H qcross, rampcross;
H integ(const vector<H>& c,H x){
    H v(0);for(int k=(int)c.size()-1;k>=0;k--)v=v*x+c[k]/(k+1);return v*x;
}
H polar_radius(H lat){
    lat=clip(lat,0.,1.);H result(0);
    // Monotonicity of the positive speed permits separate end evaluations.
    auto endpoint=[&](double x){
        H s=cap[1];for(auto& r:refs){
            if(x>=r.r.b)continue;
            H a=clip((H(x)-r.l)/r.w,0.,1.);
            auto& c=r.f[1][0].q;s=s+r.w*(integ(c,H(1))-integ(c,a));
        }
        return s;
    };
    return hull(endpoint(lat.a),endpoint(lat.b));
}
J gate_c(J v){
    H x=clip((v.w[0][0]-vb)/(ve-vb),0,1),d=(H(1)/(ve-vb)),t=1-x;
    auto cdf=[](double y){H z(y>.5?1-y:y);
        H a=powh(z,5)*(126+z*(-420+z*(540+z*(-315+z*70))));return y>.5?1-a:a;};
    // For x>.5 the conversion 1-x is exact by Sterbenz.
    H val=hull(cdf(x.a),cdf(x.b));
    H g=630*powh(x,4)*powh(t,4)*d;
    H gg=2520*powh(x,3)*powh(t,3)*(1-2*x)*sq(d);
    H ggg=2520*sq(x)*sq(t)*(3*sq(1-2*x)-2*x*t)*powh(d,3);
    return chain(v,val,g,gg,ggg);
}
array<J,2> roll(J z,H eta,H d,H c){
    H arg=z.w[0][0],v=clip((arg-eta)/d,0,1),outer=clip(arg-eta-d,0,INFINITY);
    if(arg.b<=eta.a)return {};
    H o=c*d/2;
    H turn=c*d*clip(powh(v,4)*(2.5+v*(-3+v)),0,.5)+c*outer;
    H tp=c*clip(powh(v,3)*(10+v*(-15+6*v)),0,1);
    H tpp=c*30*sq(v)*sq(1-v)/d;
    auto [sv,cv]=sc(turn);auto [s0,c0]=sc(o);auto [s1,c1]=sc(o+c*outer);
    H jx=-c*sq(d)*powh(v,5)*(.5+v*(-.5+v/7));
    H jz=-sq(c)*powh(d,3)*powh(v,9)*(frac(25,36)+v*(-1.5+v*(frac(14,11)+v*(-.5+v/13))))/2;
    H pad(-1e-14,1e-14);
    jx=jx+H(0,(d*powh(o,3)/6).b)+pad+(c1-c0)/c;
    jz=jz+H(0,(d*powh(o,4)/24).b)+pad+(s1-s0)/c-outer;
    return {chain(z,jx,-sv,-cv*tp,sv*sq(tp)-cv*tpp),chain(z,jz,cv-1,-sv*tp,-cv*sq(tp)-sv*tpp)};
}
struct Full {array<J,3> X,Y;J weight; bool old;};
Full fields(const GCell& p,int a,H s,H u,bool force=false){
    if(!p.p[8].empty())throw runtime_error("not the polar partition");
    const Block& b=data7[p.block];
    auto X=body(b,a,p.off+p.ratio*s,u);for(auto& q:X)q=scale_s(q,p.ratio);
    Angle phi(a,u);array<J,8> h;
    for(int j=0;j<8;j++)h[j]=form(p.p[j],phi,s,j==1||j==3||j==6);
    J t(p.l+p.w*s);t.w[1][0]=p.w;
    J v=t+h[0]+h[2]*h[4]+h[5]*h[7];Full out;out.X=X;
    out.old=v.w[0][0].b<=vb.a;if(out.old&&!force)return out;
    J dq=h[1]+h[3]*h[4]+h[6]*h[7];
    auto [sn,cs]=sc(dq.w[0][0]);
    J ds=chain(dq,sn,cs,-sn,-cs),dc=chain(dq,cs,-sn,-cs,sn);
    J su,cu;for(int j=0;j<=3;j++){su.w[0][j]=phi.k[1][1][j];cu.w[0][j]=phi.k[1][0][j];}
    J sinus=su*dc+cu*ds,cosinus=subtract(cu*dc,su*ds);
    J A=fixed_metric(v)[1];
    H velocity=A.w[0][0];H Av(0),Avv(0);bool found=false;
    H w=clip(v.w[0][0],0,1);
    for(auto& r:refs)if(w.b>=r.l.a&&w.a<=r.r.b){
        H x=clip((H(max(w.a,r.l.a),min(w.b,r.r.b))-r.l)/r.w,0,1);
        H k1=polynomial(r.f[1][0].q,x,1)/r.w,k2=2*polynomial(r.f[1][0].q,x,2)/sq(r.w);
        Av=found?hull(Av,k1):k1;Avv=found?hull(Avv,k2):k2;found=true;
    }
    if(!found)throw runtime_error("no cdf reference");
    J rr=chain(v,polar_radius(w),-velocity,-Av,-Avv),y=rr*sinus,z=rr*cosinus;
    auto cy=roll(y,qcross,rampcross,frac(1,8)),cz=roll(z,cap[2],cap[3],cap[4]);
    out.Y={J(pose)+cy[0]+cz[0],negative(y+cy[1]),z+cz[1]};out.weight=gate_c(v);return out;
}
bool certify_box(const GCell& p,int a,double sl,double sr,double ul,double ur,int depth,Count& count){
    count.count++;count.deep=max(count.deep,depth);double sm=(sl+sr)*.5,um=(ul+ur)*.5;
    H ds(sl-sm,sr-sm),du=H(ul-um,ur-um)*pi/(2*N);
    try {
        auto all=fields(p,a,H(sl,sr),H(ul,ur));
        if(all.old){count.leaf++;return true;}
        auto center=fields(p,a,H(sm),H(um),true);
        // Evaluate the full comparison at centers outside the new collar as well.
        array<J,3> Z;
        for(int k=0;k<3;k++){
            J d=subtract(all.Y[k],all.X[k]);J dm=subtract(center.Y[k],center.X[k]);
            // Centered first Taylor formula for every coefficient through degree two.
            for(int i=0;i<=2;i++)for(int j=0;i+j<=2;j++){
                H h=dm.w[i][j]+d.w[i+1][j]*(i+1)*ds+d.w[i][j+1]*(j+1)*du;
                H prior=d.w[i][j];d.w[i][j]=H(max(h.a,prior.a),min(h.b,prior.b));
            }
            Z[k]=all.X[k]+all.weight*d;
        }
        auto r=rows7(Z,Test::Tube,frac(389207,100000));auto diam=rows7(Z,Test::Diameter,H(0));r.push_back(diam[0]);
        double low=INFINITY;for(auto& h:r)low=min(low,h.x.a);
        if(low>0){count.leaf++;count.low=min(count.low,low);return true;}
    } catch(const exception& ex){if(depth==22)cerr<<"enclosure "<<ex.what()<<" ";}
    if(depth>=22){cerr<<"failed tile "<<p.l.a<<" "<<sl<<" "<<sr<<" "<<ul<<" "<<ur<<"\n";return false;}
    if((sr-sl)>=(ur-ul))return certify_box(p,a,sl,sm,ul,ur,depth+1,count)&&certify_box(p,a,sm,sr,ul,ur,depth+1,count);
    return certify_box(p,a,sl,sr,ul,um,depth+1,count)&&certify_box(p,a,sl,sr,um,ur,depth+1,count);
}
int main(int argc,char**argv){try{
    if(argc!=5)throw runtime_error("physical.packet material.packet first_angle end_angle");
    char load[]="load",zero[]="0",one[]="1";char* cli[]={argv[0],argv[1],load,zero,one};
    if(load_cartesian_world(5,cli))throw runtime_error("physical packet");
    gram_packet(argv[2]);H R=polar_radius(ve);qcross=root((R-cap[2])*(R+cap[2]));
    rampcross=sq(cap[2])/(2*(R+qcross));
    cout<<setprecision(17)<<"extended "<<R.a<<" "<<R.b<<" threshold "<<qcross.a<<" "<<qcross.b<<"\n";
    int a0=stoi(argv[3]),a1=stoi(argv[4]);if(a0<0||a1>N||a0>=a1)throw runtime_error("angular range");
    for(int i=0;i<(int)gram_cells.size();i++){
        auto& p=gram_cells[i];if((p.l+p.w).b<.994)continue;
        Count c;for(int a=a0;a<a1;a++)if(!certify_box(p,a,0,1,a,a+1,0,c))return 1;
        cout<<"new_tube_piece "<<i<<" "<<a0<<" "<<a1<<" "<<c.count<<" "<<c.leaf<<" "<<c.deep<<" "<<c.low<<"\n"<<flush;
    }
    return 0;
}catch(exception&e){cerr<<e.what()<<"\n";return 2;}}
