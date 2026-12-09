"""Certify distant rolling-ball pairs on the entire frozen canonical positive cap and its reflection."""
from pathlib import Path
import argparse,ast,json,time,subprocess
import numpy as np
import r940_certify_the_focal_matrices_and_position_radius_of_the_single_complete_biquintic_cap_with_exact_fourier_edge_remainders as old
OUT="canonical-cap-continuous-nonlocal-pair-block"
EXTRA=r'''
struct FootBox{
    V x,n;double rad=0,angular=0;
};
struct PatchTree{
    int a,b,j,k,L=-1,R=-1;FootBox f;
};
vector<FootBox> footpatch;
vector<PatchTree> forests;
vector<I> route;
vector<int> roots;
int base_rows=8,base_angles=16,RR;
long long visited=0,via_path=0,via_boxes=0,unpaid=0,pair_count=0;
ofstream pair_file;
double normup(V x){I q=length_sq(x);return q.h>0?root(I(q.h)).h:0;}
V reflect(V x){x[1]=-x[1];return x;}
FootBox combine(FootBox a,const FootBox&b){
    cover(a.x,b.x);cover(a.n,b.n);a.rad=max(a.rad,b.rad);a.angular=max(a.angular,b.angular);return a;
}
FootBox get_patch(int i,int j){
    I ang=2*PI/I(nu),theta=hull(I(j)*ang,I(j+1)*ang);
    if(i==na-1){
        I h=I(flat)*(I(Smax)-I(sr.back()));auto trig=sc(theta);
        if(h.l<=0)throw runtime_error("flat disk has invalid radius");
        return {{I(0,h.h)*trig.c,I(tip),I(0,h.h)*trig.s},{0,-1,0},h.h,(h*ang).h};
    }
    Rem err{};P q=patch(i,j,err);
    V pos=q[0][0];for(const auto &a:q)for(const auto &v:a)cover(pos,v);pos=addv(pos,err.a[0][0]);
    auto w=jets(q);V a=addv(w[0],err.a[1][0]),b=addv(w[1],err.a[0][1]);
    V n=cross3(b,a);I nn=length_sq(n);
    if(nn.l<=0){for(auto &v:n)v=I(-1,1);}
    else{
        n=scalev(I(1)/root(nn),n);
        for(auto &z:n)z=both(z,I(-1,1));
    }
    return {pos,n,normup(a),normup(b)};
}
int build_param(int a,int b,int j,int k){
    int p=forests.size();forests.push_back({a,b,j,k});
    if(b-a==1&&k-j==1){forests[p].f=footpatch[a*nu+j];return p;}
    int l,h;
    if((b-a>=k-j&&b-a>1)||k-j==1){
        int mid=(a+b)/2;l=build_param(a,mid,j,k);h=build_param(mid,b,j,k);
    }else{
        int mid=(j+k)/2;l=build_param(a,b,j,mid);h=build_param(a,b,mid,k);
    }
    forests[p].L=l;forests[p].R=h;forests[p].f=combine(forests[l].f,forests[h].f);return p;
}
bool near_path(const PatchTree&a,const PatchTree&b){
    // route[i] integrates one upper speed rectangle in each row up to the i-th node.
    // One may go through the regular pole or turn on either foot's parallel and then take a radial arc.
    int left_end=min(a.a,b.a),right=max(a.b,b.b);
    I rad=route[right]-route[left_end];
    I pole=2*route[RR]-route[a.a]-route[b.a];if(pole.h<=(2*r).l)return true;
    int angle=nu/2;
    for(int d:{-nu,0,nu})angle=min(angle,max(abs(a.j-b.k+d),abs(a.k-b.j+d)));
    return (rad+I(angle)*min(a.f.angular,b.f.angular)).h<=(2*r).l;
}
bool far_balls(const FootBox&a,const FootBox&b,bool reflection){
    V q=reflection?reflect(b.x):b.x,n=reflection?reflect(b.n):b.n;
    V d=subv(q,a.x);I D=length_sq(d);
    if(D.l<=(I(2)*r*max(mag(dot3(d,n)),mag(dot3(d,a.n)))).h)return false;
    // For opposite sides compare both centre-pair squares with 4r^2.
    V sum=addv(a.n,n);I cross=dot3(d,sum),nd=length_sq(subv(a.n,n));
    I residual=D-I(2)*r*I(mag(cross))-sq(r)*nd;
    if(residual.l>=0)return true;
    return length_sq(subv(d,scalev(r,sum))).l>=(4*sq(r)).h&&length_sq(addv(d,scalev(r,sum))).l>=(4*sq(r)).h;
}
void walk(int i,int j,bool reflected){
    ++visited;const auto&a=forests[i];const auto&b=forests[j];
    if(!reflected&&near_path(a,b)){via_path++;return;}
    if(far_balls(a.f,b.f,reflected)){via_boxes++;return;}
    if((a.L<0&&b.L<0)||visited>8500000){
        ++unpaid;pair_file<<a.a<<" "<<a.b<<" "<<a.j<<" "<<a.k<<" "<<b.a<<" "<<b.b<<" "<<b.j<<" "<<b.k<<" "<<int(reflected)<<"\n";return;
    }
    if(i==j){walk(a.L,a.L,reflected);walk(a.L,a.R,reflected);walk(a.R,a.R,reflected);return;}
    if(a.L>=0&&(b.L<0||(a.b-a.a)*(a.k-a.j)>=(b.b-b.a)*(b.k-b.j))){walk(a.L,j,reflected);walk(a.R,j,reflected);}
    else{walk(i,b.L,reflected);walk(i,b.R,reflected);}
}
int main(int argc,char**argv){
    if(argc!=3)throw 12;int group=stoi(argv[1]),ng=stoi(argv[2]);
    ifstream f("canonical-world.bin",ios::binary);int hd[3];readbin(hd,sizeof(hd),f);na=hd[0];nu=hd[1];nf=hd[2];
    if(na!=326||nu!=256||nf!=1025)throw 22;RR=na;
    double z[3];readbin(z,sizeof(z),f);tip=z[0];flat=z[1];Smax=z[2];sr.resize(na);readbin(sr.data(),na*sizeof(double),f);
    nodes.resize(na*nu);for(auto &n:nodes){double v[3][3][3];readbin(v,sizeof(v),f);
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)n.a[i][j][k]=I(v[i][j][k]);}
    make_table();weights();edges(f);r=I(101)/100;
    vector<double> maxrad(na);
    for(int i=0;i<na;i++)for(int j=0;j<nu;j++){
        auto v=get_patch(i,j);footpatch.push_back(v);maxrad[i]=max(maxrad[i],v.rad);
    }
    route={I(0)};for(auto q:maxrad)route.push_back(route.back()+I(q));
    // A radial route followed by a parallel arc may cross other angular blocks of the same row.
    // Therefore every patch inherits the full angular-period row maximum, including the exact polar plane.
    for(int i=0;i<RR;i++){
        double mx=0;for(int j=0;j<nu;j++)mx=max(mx,footpatch[i*nu+j].angular);
        for(int j=0;j<nu;j++)footpatch[i*nu+j].angular=mx;
    }
    for(int i=0;i<base_rows;i++)for(int j=0;j<base_angles;j++)
        roots.push_back(build_param(i*RR/base_rows,(i+1)*RR/base_rows,j*nu/base_angles,(j+1)*nu/base_angles));
    string id=to_string(group);pair_file.open("continuous-soft-cap-unresolved-pair-rectangles-"+id+".txt");
    int ct=0;
    for(int i=0;i<(int)roots.size();i++)for(int j=i;j<(int)roots.size();j++)for(int sign=0;sign<=1;sign++){
        if(ct++%ng!=group)continue;pair_count++;walk(roots[i],roots[j],sign==1);
    }
    ofstream o("continuous-soft-cap-pair-counts-"+id+".txt");o<<group<<" "<<ng<<" "<<ct<<" "<<pair_count<<" "<<visited<<" "<<via_path<<" "<<via_boxes<<" "<<unpaid<<"\n";
    cout<<"ALL MATERIAL RECTANGLES AND REFLECTED SOFT FEET "<<group<<" "<<ng<<" "<<ct<<" "<<pair_count<<" "<<visited<<" "<<via_path<<" "<<via_boxes<<" "<<unpaid<<endl;
}
'''


def main(group,parts):
    start=time.perf_counter()
    [p]=list(Path("canonical").rglob(old.OUT+".npz"))
    with np.load(p) as b, Path("canonical-world.bin").open("wb") as f:
        s,j,h=b["s"],b["jet"],b["hard"];np.asarray([len(s),j.shape[1],len(h)],dtype="<i4").tofile(f)
        np.asarray([b["tip"],b["flat"],b["S"]],dtype="<f8").tofile(f);s.astype("<f8").tofile(f)
        j.astype("<f8").tofile(f);np.stack((h.real,h.imag),axis=-1).astype("<f8").tofile(f)
    mod=ast.parse(old.blob("4ae5afe0478702ff5587cb45c1f0b08593678588").decode())
    lib=next(ast.literal_eval(n.value) for n in mod.body if isinstance(n,ast.Assign) and any(getattr(t,"id","")=="CPP" for t in n.targets))
    Path("core.hpp").write_bytes(old.blob("f86868e5f51f6079c0934655b5700fd077976347"))
    source=lib[:lib.index("void chase(")]+old.CPP[:old.CPP.index("int main(){")]
    source=source.replace("I amp(0,mag(re)+mag(im));","I amp(0,(I(mag(re))+I(mag(im))).h);")
    Path("softpairs.cpp").write_text(source+EXTRA)
    subprocess.run(["g++","-O3","-std=c++17","-fno-fast-math","-ffp-contract=off","softpairs.cpp","-o","softpairs"],check=True)
    subprocess.run(["./softpairs",str(group),str(parts)],check=True)
    data=Path("continuous-soft-cap-pair-counts-"+str(group)+".txt").read_text().split()
    res=dict(original_canonical_run=48304160070,preproved_focal_run=48305723655,counts=list(map(int,data)),seconds=time.perf_counter()-start)
    Path(OUT+"-"+str(group)+".json").write_text(json.dumps(res,separators=(",",":")))


if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("group",type=int);a.add_argument("parts",type=int)
    args=a.parse_args();main(args.group,args.parts)
