// Earlier physical development on the unchanged R1324 target, with a direct material Gram bound.
#include <bits/stdc++.h>
namespace fixed_collar {
#include "199e704e_construction_bound.cpp"
}
using namespace fixed_collar;

namespace {
double abs_upper(H a) { return max(abs(a.a),abs(a.b)); }
H tilt_upper(H x,H eta,H d,H c) {
    if (x.b<=eta.a) return H(0);
    H v=clip((x-eta)/d,0,1);
    return c*d*clip(powh(v,4)*(2.5+v*(-3+v)),0,.5)+c*clip(x-eta-d,0,INFINITY);
}
void gram_collar() {
    // The physical map is exactly the extended developed Y here; the metric gate stays original.
    const H start=frac(9971,10000),width=ve-start;
    const int radial=128,angles=256;
    double highest=0.,worst_circle=0.,worst_mixed=0.;
    vector<pair<H,H>> angular;
    if(N!=angles)throw runtime_error("angular partition mismatch");
    for(int a=0;a<angles;a++){ Angle angle(a,H(a,a+1));angular.emplace_back(angle.k[1][1][0],angle.k[1][0][0]); }
    for(int i=0;i<radial;i++) {
        H lat=start+width*(H(i,i+1)/radial),mid=H((lat.a+lat.b)*.5);
        J v(lat);v.w[1][0]=H(1);
        auto m=fixed_metric(v);H R=polar_radius(lat),Rm=polar_radius(mid);
        H delta=Rm-fixed_metric(J(mid))[0].w[0][0]
                 +(-m[1].w[0][0]-m[0].w[1][0])*(lat-mid);
        H difference=(1-gate_c(v).w[0][0])*delta;
        H ratio_error=difference/(R-difference);
        H circle=ratio_error*(2+ratio_error);
        H scale(0.,max(1.,sq(1+ratio_error).b));
        worst_circle=max(worst_circle,abs_upper(circle));
        for(int a=0;a<angles;a++) {
            auto [s,c]=angular[a];
            H tilt_y=tilt_upper(R*s,qcross,rampcross,frac(1,8));
            H tilt_z=tilt_upper(R*c,cap[2],cap[3],cap[4]);
            // Gram of the two developed Cartesian unit tangents has offdiagonal sin(y-tilt)*sin(z-tilt).
            H mixed=scale*tilt_y*tilt_z;
            H upper=H(abs_upper(circle))+H(abs_upper(mixed));
            worst_mixed=max(worst_mixed,abs_upper(mixed));
            highest=max(highest,upper.b);
            if(!(upper.b<frac(1,1000000).a)) throw runtime_error("unresolved polar Gram");
        }
    }
    cout<<"material_gram_9971_to_998 "<<radial<<" "<<angles<<" "<<highest
        <<" radial_profile "<<worst_circle<<" roll_overlap "<<worst_mixed<<"\n";
}
}
int main(int argc,char**argv) {
    try {
        if(argc!=4)throw runtime_error("physical.packet material.packet gram|geometry");
        char load[]="load",zero[]="0",one[]="1";char* cli[]={argv[0],argv[1],load,zero,one};
        if(load_cartesian_world(5,cli))throw runtime_error("physical packet");
        gram_packet(argv[2]);H R=polar_radius(ve);
        qcross=root((R-cap[2])*(R+cap[2]));rampcross=sq(cap[2])/(2*(R+qcross));
        cout<<setprecision(17);
        if(string(argv[3])=="gram"){gram_collar();return 0;}
        if(string(argv[3])!="geometry")throw runtime_error("unknown mode");
        // The developed surface, metric, polar radius and roll are frozen at the R1324 constants.
        // Only the subsequent native physical blend uses these earlier limits.
        vb=frac(199,200);ve=frac(9971,10000);
        for(int i=0;i<(int)gram_cells.size();i++){
            auto& p=gram_cells[i];if((p.l+p.w).b<frac(992,1000).a)continue;
            Count c;
            for(int a=0;a<N;a++)if(!certify_box(p,a,0,1,a,a+1,0,c))return 1;
            cout<<"earlier_developed_piece "<<i<<" "<<N<<" "<<c.count<<" "<<c.leaf<<" "<<c.deep<<" "<<c.low<<"\n"<<flush;
        }
        return 0;
    } catch(exception&e){cerr<<e.what()<<"\n";return 2;}
}
