"""Build the actual full boxes of the half-amplitude cap, prove its regular planar remainder, and re-solve its comparison coordinates."""
from pathlib import Path
import numpy as np
import json
import r940_enclose_the_actual_world_and_local_focal_repairs_of_the_eight_step_harmonic_cap_on_all_its_true_material_rectangles as cert
import r940_repair_the_actual_five_world_step_harmonic_cap_at_the_independent_focal_stations_before_releasing_its_whole_gram_again as fix
EXTRA=r'''

double cover_radius=0;int tail_first=337;long long flatpass=0,flatleft=0;
void price_radius(V x){I z=length_sq(x);if(z.h>0)cover_radius=max(cover_radius,(2*root(I(z.h))).h);}
FBox on_plane(I s,I u){
    auto e=sc(u);I rho=I(flat)*(I(Smax)-s);auto v=variations(s,u);
    V x{rho*e.c,I(tip),rho*e.s},a{-I(flat)*e.c,0,-I(flat)*e.s},b{-rho*e.s,0,rho*e.c};
    x=addv(x,v[0]);a=addv(a,v[1]);b=addv(b,v[2]);auto n=cross3(b,a);I d=length_sq(n);
    if(d.l<=0)n={I(-1,1),I(-1,1),I(-1,1)};else{n=scalev(I(1)/root(d),n);for(auto &i:n)i=both(i,I(-1,1));}
    return {x,n,a,b};
}
bool pure_plane(I si){
    I t=si/I(Smax);if(t.l<=(I(.45)+I(.38)).h)return false;
    for(auto &q:base_modes)if(q.weight!=0&&t.l<=(I(q.s)+I(q.h)).h)return false;
    for(auto &q:foot_modes)if(q.weight!=0&&si.l<=(I(q.s)+I(q.rs)).h)return false;
    return true;
}
void prove_plane(I s,I u,int depth){
    if(pure_plane(s)){flatpass++;return;}
    auto e=sc(u);I rho=I(flat)*(I(Smax)-s);auto v=variations(s,u);
    array<V,5> J={V{-I(flat)*e.c,0,-I(flat)*e.s},V{-rho*e.s,0,rho*e.c},V{},V{I(flat)*e.s,0,-I(flat)*e.c},V{-rho*e.c,0,-rho*e.s}};
    for(int k=0;k<5;k++)J[k]=addv(J[k],v[k+1]);if(positive(J)){flatpass++;return;}
    if(depth>=16){flatleft++;return;}if(depth%2==0){double m=mid(s);prove_plane(I(s.l,m),u,depth+1);prove_plane(I(m,s.h),u,depth+1);}
    else{double m=mid(u);prove_plane(s,I(u.l,m),depth+1);prove_plane(s,I(m,u.h),depth+1);}
}
void material_boxes(){
    ofstream boxes("true-half-physical-eight-step-soft-boxes.bin",ios::binary);I hu=2*PI/I(nu);
    for(int i=0;i<na-1;i++)for(int j=0;j<nu;j++){
        Rem er{};auto p=patch(i,j,er);Address a{i,j,0,0,0,0};I hs=I(sr[i+1])-I(sr[i]),s(sr[i],sr[i+1]),u=hu*I(j,j+1);delta_table.clear();
        auto dv=variations(s,u);V extra=addv(er.a[0][0],dv[0]);V x=addv(p[0][0],extra);
        for(auto &row:p)for(auto v:row){V z=addv(v,extra);cover(x,z);price_radius(z);}
        auto w=actual(p,er,a,false);V d=scalev(I(1)/hs,w[0]),e=scalev(I(1)/hu,w[1]);V n=cross3(e,d);I len=length_sq(n);
        if(len.l<=0)n={I(-1,1),I(-1,1),I(-1,1)};else{n=scalev(I(1)/root(len),n);for(auto &v:n)v=both(v,I(-1,1));}
        output(boxes,{x,n,d,e});
    }
    for(int k=0;k<12;k++){
        I s=I(sr.back())+(I(Smax)-I(sr.back()))*I(k,k+1)/12;bool pure=pure_plane(s);if(pure)tail_first=min(tail_first,na-1+k);
        for(int j=0;j<nu;j++){
            I u=hu*I(j,j+1);auto z=on_plane(s,u);if(pure)z.n={0,-1,0};price_radius(z.x);output(boxes,z);prove_plane(s,u,0);
        }
    }
    ofstream r("half-world-diameter-and-actual-planar-pole.txt");r<<setprecision(17)<<cover_radius<<" "<<tail_first<<" "<<flatpass<<" "<<flatleft<<" "<<sr.back()/Smax<<"\n";
    cout<<"HALF HARMONIC WORLD DIAMETER AND POLE "<<setprecision(17)<<cover_radius<<" "<<tail_first<<" "<<flatpass<<" "<<flatleft<<" "<<sr.back()/Smax<<endl;
}
'''

def main():
    body=cert.CPP
    pivot=body.index("int main(int argc,char**argv){");start=body.index("    string end=",pivot)
    cert.CPP=body[:pivot]+EXTRA+body[pivot:start]+"    material_boxes();return 0;\n}\n"
    cert.main(0,4)
    if Path("true-half-physical-eight-step-soft-boxes.bin").stat().st_size!=337*256*4*3*2*8:raise ArithmeticError("incomplete closed surface material boxes")
    w,S,r=fix.old.load_world();[p]=list(Path("actual-eight").rglob(fix.OUT+".npz"))
    with np.load(p) as z:
        x=.5*z["world"];w=fix.Augmented(w,z["centers"]);h=z["radial"].copy();cent=z["centers"].copy()
    a=fix.old.Disk(w,r,48,80);af=a.solve(x);h=fix.old.optimize_rad(a,h);b=fix.old.Disk(w,r,89,160);bf=b.solve(x)
    report=dict(complete=True,parent=48324299863,amplitude="1/2",radius="101/100",focal_boxes_run=48327135523,fit_chart=af,held_chart=bf,
                fit=fix.old.evaluation(a,h),held=fix.old.evaluation(b,h))
    np.savez_compressed("actual-half-amplitude-harmonic-cap-and-full-comparison.npz",world=x,radial=h,centers=cent,chart=b.state[12],nodes_t=b.t,nodes_u=b.theta,tri=b.T)
    Path("actual-half-amplitude-harmonic-comparison.json").write_text(json.dumps(report,allow_nan=False,separators=(",",":")))
    print("FULL HALF AMPLITUDE HARMONIC CAP AND TARGET",json.dumps(report),flush=True)
if __name__=="__main__":main()
