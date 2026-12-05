// Directed mirror normal curvature at a fixed actual material latitude.
#include <bits/stdc++.h>
namespace old_gc {
#include "c9e73f4a_global_gram_bound.cpp"
}
using namespace old_gc;
struct Polar {J v,q;};
Polar map_at(const GCell& cell,int a,H s,H u){
    if(!cell.p[8].empty())throw runtime_error("nonzero waist correction");
    Angle phi(a,u);array<J,8> h;
    for(int j=0;j<8;j++)h[j]=form(cell.p[j],phi,s,j==1||j==3||j==6);
    J t(cell.l+cell.w*s);t.w[1][0]=cell.w;
    J angle(u*pi/H(2*N));angle.w[0][1]=H(1);
    return {t+h[0]+h[2]*h[4]+h[5]*h[7],angle+h[1]+h[3]*h[4]+h[6]*h[7]};
}
int main(int argc,char**argv){try{
    if(argc!=3)throw runtime_error("usage: body material");
    char load[]="load",zero[]="0",one[]="1";char* cli[]={argv[0],argv[1],load,zero,one};
    if(load_cartesian_world(5,cli)!=0)throw runtime_error("Cartesian input did not load");
    gram_packet(argv[2]);if(data7.size()!=308||gram_cells.size()!=1072)throw runtime_error("source partition");
    cout<<setprecision(17);
    for(int test:{0,1}){
        H target=test?frac(11,25):frac(28,125);int a=test?9:54;
            H u(a);int low=0,high=gram_cells.size()-1;
            // In the interior the pure analytic chart contains no waist correction.
            while(gram_cells[low].l.a<.18)++low;
            while(gram_cells[high].l.a>.62)--high;
            while(high-low>1){int j=(low+high)/2;
                H v=map_at(gram_cells[j],a,H(0),u).v.w[0][0];
                if(v.b<target.a)low=j;else if(v.a>target.b)high=j;else throw runtime_error("ambiguous knot");}
            int id=low;const auto&c=gram_cells[id];
            if(map_at(c,a,H(0),u).v.w[0][0].b>=target.a||map_at(c,a,H(1),u).v.w[0][0].a<=target.b)throw runtime_error("missing root bracket");
            double l=0.,h=1.;
            for(int k=0;k<38;k++){double m=(l+h)/2;H z=map_at(c,a,H(m),u).v.w[0][0];
                if(z.b<target.a)l=m;else if(z.a>target.b)h=m;else break;}
            H ss(l,h);auto P=map_at(c,a,ss,u);auto v=P.v;H v_s=v.w[1][0];if(v_s.a<=0)throw runtime_error("radial inverse");
            H sp=-v.w[0][1]/v_s;H spp=-(v.w[0][2]*2+2*v.w[1][1]*sp+2*v.w[2][0]*sq(sp))/v_s;
            auto X=body(data7[c.block],a,c.off+c.ratio*ss,u);
            H speed(0),cross2(0);array<H,3> V,A;
            for(int j=0;j<3;j++){auto x=scale_s(X[j],c.ratio);
                V[j]=x.w[0][1]+x.w[1][0]*sp;
                A[j]=2*x.w[0][2]+2*x.w[1][1]*sp+2*x.w[2][0]*sq(sp)+x.w[1][0]*spp;
                speed=speed+sq(V[j]);}
            for(int j=0;j<3;j++)cross2=cross2+sq(V[(j+1)%3]*A[(j+2)%3]-V[(j+2)%3]*A[(j+1)%3]);
            if(speed.a<=0)throw runtime_error("curve speed");
            H k2=cross2/(speed*speed*speed);
            H cutoff=test?frac(458,1000):frac(475,1000);
            if(k2.b>=sq(cutoff).a)throw runtime_error("curvature bound failed");
            H native=c.l+c.w*ss;
                cout<<"latitude "<<test<<" angle_index "<<a<<" cell "<<id<<" body "<<c.block<<" native "<<native.a<<" "<<native.b
                    <<" material_angle "<<P.q.w[0][0].a<<" "<<P.q.w[0][0].b<<" curvature_squared "<<k2.a<<" "<<k2.b<<"\n";
    }
    return 0;
}catch(const exception&e){cerr<<e.what()<<"\n";return 2;}}
