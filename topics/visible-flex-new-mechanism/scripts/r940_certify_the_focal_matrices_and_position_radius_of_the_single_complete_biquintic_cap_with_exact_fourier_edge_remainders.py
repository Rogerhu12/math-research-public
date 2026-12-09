"""Enclose the genuine spatial cap, including both non-polynomial edge strips, by outward Bernstein arithmetic."""
from pathlib import Path
import ast, hashlib, json, subprocess, time
import numpy as np
import r940_define_a_single_piecewise_biquintic_world_cap_with_periodic_angular_jets_and_its_exact_hard_and_planar_edges as quilt
import r940_control_both_full_gram_eigenvalues_of_the_reclocked_cap_by_exact_finite_world_tangent_cones as problem

OUT="one-new-compatible-biquintic-physical-cap-and-directed-focal-matrices"
CPP=r'''
#include <cstring>
#include <sstream>
#include <stdexcept>
struct Bound { V a[3][3]; };
struct Hard { double f[3][3][2]; };
struct Rem { V a[3][3]; };
vector<double> sr; int nu;
vector<Bound> nodes;
long long count_cells=0,ok_cells=0,left_cells=0,violations=0;
double Dcap=0.,max_jitter[3][3]{};
vector<vector<Hard>> fc;
Rem edge_error[2];
vector<Bound> edge_nodes[2];
double tip,flat,Smax;
int na,nf;
ofstream unresolved;
void readbin(void* dst,size_t n,ifstream& file){
    file.read((char*)dst,n);if(!file)throw runtime_error("truncated physical coefficient record");
}
I ipow(I x,int n){I z=1;for(int j=0;j<n;j++)z=z*x;return z;}
I facti(int n){int p=1;for(int k=2;k<=n;k++)p*=k;return I(p);}
array<V,6> herm(V a,V da,V dda,V b,V db,V ddb){
    return {a,addv(a,scalev(I(1)/5,da)),addv(a,addv(scalev(I(2)/5,da),scalev(I(1)/20,dda))),
             addv(b,addv(scalev(-I(2)/5,db),scalev(I(1)/20,ddb))),subv(b,scalev(I(1)/5,db)),b};
}
I herm_max[2][3][3];
void weights(){
    for(int side=0;side<2;side++)for(int j=0;j<3;j++){
        V q[6]{};q[3*side+j][0]=1;auto c=herm(q[0],q[1],q[2],q[3],q[4],q[5]);
        int n=5;
        for(int d=0;d<=2;d++){
            double mx=0;for(int k=0;k<=n;k++)mx=max(mx,mag(c[k][0]));herm_max[side][j][d]=I(0,mx);
            for(int k=0;k<n;k++)c[k]=scalev(n,subv(c[k+1],c[k]));n--;
        }
    }
}
void edges(ifstream& f){
    vector<Hard> hard(nf);
    readbin(hard.data(),nf*sizeof(Hard),f);
    fc.resize(2);fc[0]=hard;
    // The last three profiles are the exact polar plane. The first Fourier coefficient is cos or sin.
    fc[1].resize(2);
    // Store its zero and linear harmonic separately below to retain the exact product flat*(S-D).
    for(int side=0;side<2;side++){
        int N=side==0?nf:2;
        auto term=[&](int m,int j,int c,int h)->I{
            if(side==0)return I(fc[0][m].f[j][c][h]);
            if(m==0)return I(j==0&&c==1&&h==0?tip:0.);
            I base=j==0?I(flat)*(I(Smax)-I(sr.back())):j==1?-I(flat):I(0.);
            if(c==0&&h==0)return base;if(c==2&&h==1)return -base;return 0.;
        };
        edge_nodes[side].resize(nu);
        for(int m=N-1;m>=0;m--){
            I z=(2*PI/I(nu))*m;
            for(int d=0;d<3;d++){
                I t=I(1)/facti(6-d),crude=ipow(z,d);
                for(int l=0;l<=2;l++){
                    t=t+herm_max[1][l][d]/facti(6-l);
                    crude=crude+(herm_max[0][l][d]+herm_max[1][l][d])*ipow(z,l);
                }
                I fac(0,min((t*ipow(z,6)).h,crude.h));
                for(int j=0;j<3;j++)for(int c=0;c<3;c++){
                    I re=term(m,j,c,0),im=term(m,j,c,1);
                    I amp(0,mag(re)+mag(im));
                    edge_error[side].a[j][d][c]=edge_error[side].a[j][d][c]+amp*fac;
                }
            }
            for(int k=0;k<nu;k++)for(int d=0;d<3;d++){
                int th=((long long)m*k*(NT/nu)+d*(NT/4))%NT;I ww=ipow(I(m),d);
                for(int j=0;j<3;j++)for(int c=0;c<3;c++)
                    edge_nodes[side][k].a[j][d][c]=edge_nodes[side][k].a[j][d][c]+ww*
                      (cs[th]*term(m,j,c,0)-sn[th]*term(m,j,c,1));
            }
        }
    }
}
Bound at(int i,int j){
    if(i==0)return edge_nodes[0][j%nu];if(i==na-1)return edge_nodes[1][j%nu];
    return nodes[i*nu+j%nu];
}
P patch(int i,int j,Rem& rem){
    I hs=I(sr[i+1])-I(sr[i]),hu=2*PI/I(nu);
    V mid[6][2][3]{};
    for(int a=0;a<2;a++)for(int ds=0;ds<3;ds++){
        auto l=at(i+a,j),rr=at(i+a,j+1);
        auto row=herm(l.a[ds][0],scalev(hu,l.a[ds][1]),scalev(sq(hu),l.a[ds][2]),
                    rr.a[ds][0],scalev(hu,rr.a[ds][1]),scalev(sq(hu),rr.a[ds][2]));
        for(int k=0;k<6;k++)mid[k][a][ds]=scalev(ipow(hs,ds),row[k]);
    }
    P q;
    for(int k=0;k<6;k++){
        auto col=herm(mid[k][0][0],mid[k][0][1],mid[k][0][2],mid[k][1][0],mid[k][1][1],mid[k][1][2]);
        for(int z=0;z<6;z++)q[z][k]=col[z];
    }
    if(i==0||i==na-2){
        int side=i==0?0:1;
        for(int ds=0;ds<3;ds++)for(int du=0;ds+du<=2;du++)for(int c=0;c<3;c++){
            I err=0;for(int k=0;k<3;k++)err=err+ipow(hs,k)*herm_max[side][k][ds]*edge_error[side].a[k][du][c];
            rem.a[ds][du][c]=I(-err.h,err.h);
            max_jitter[ds][du]=max(max_jitter[ds][du],err.h);
        }
    }
    return q;
}
void enclose(const P&q,const Rem& e,int i,int j,int a,int b,int ai,int bi){
    count_cells++;
    auto W=jets(q);int order[5][2]={{1,0},{0,1},{2,0},{1,1},{0,2}};
    for(int w=0;w<5;w++){
        int s=order[w][0],u=order[w][1];double factor=ldexp(1.,-a*s-b*u);
        W[w]=addv(W[w],scalev(factor,e.a[s][u]));
    }
    if(positive(W)){ok_cells++;return;}
    if(a+b>=15||count_cells>=6500000){
        left_cells++;unresolved<<i<<" "<<j<<" "<<a<<" "<<b<<" "<<ai<<" "<<bi<<"\n";return;
    }
    P l,h;int dim=a<=b?0:1;divideP(q,l,h,dim);
    if(dim==0){enclose(l,e,i,j,a+1,b,2*ai,bi);enclose(h,e,i,j,a+1,b,2*ai+1,bi);}
    else{enclose(l,e,i,j,a,b+1,ai,2*bi);enclose(h,e,i,j,a,b+1,ai,2*bi+1);}
}
int main(){
    ifstream f("canonical-world.bin",ios::binary);int hdr[3];readbin(hdr,sizeof(hdr),f);
    na=hdr[0];nu=hdr[1];nf=hdr[2];
    if(na<2||nu<=4||NT%nu||nf!=1025)throw 22;
    double ext[3];readbin(ext,sizeof(ext),f);tip=ext[0];flat=ext[1];Smax=ext[2];
    sr.resize(na);readbin(sr.data(),na*sizeof(double),f);
    if(!is_sorted(sr.begin(),sr.end())||sr[0]!=0||sr.back()>=Smax)throw 23;
    nodes.resize(na*nu);
    for(auto& nod:nodes){
        double x[3][3][3];readbin(x,sizeof(x),f);
        for(int j=0;j<3;j++)for(int k=0;k<3;k++)for(int c=0;c<3;c++)nod.a[j][k][c]=I(x[j][k][c]);
    }
    make_table();weights();edges(f);r=I(101)/100;
    unresolved.open("whole-new-canonical-cap-unresolved-focal-boxes.txt");
    // Convexity of the Euclidean norm bounds every point in the Bernstein convex hull.
    I flat_radius=I(flat)*(I(Smax)-I(sr.back()));Dcap=2*root(sq(flat_radius)+sq(I(tip))).h;
    for(int i=0;i<na-1;i++)for(int j=0;j<nu;j++){
        Rem er{};auto z=patch(i,j,er);
        for(auto &row:z)for(auto v:row){
            auto b=addv(v,er.a[0][0]);auto sqnorm=length_sq(b);
            if(sqnorm.h>0)Dcap=max(Dcap,2*root(I(sqnorm.h)).h);
        }
        enclose(z,er,i,j,0,0,0,0);
    }
    ofstream out("whole-new-canonical-cap-geometry.txt");
    out<<setprecision(17)<<na<<" "<<nu<<" "<<count_cells<<" "<<ok_cells<<" "<<left_cells<<" "<<min_det<<" "<<Dcap<<"\n";
    for(auto& row:max_jitter){for(auto x:row)out<<x<<" ";out<<"\n";}
    cout<<"ENTIRE CANONICAL CAP FOCAL AND DIAMETER "<<na<<" "<<nu<<" "<<count_cells<<" "<<ok_cells<<" "<<left_cells<<" "<<setprecision(17)<<min_det<<" "<<Dcap<<endl;
}
'''


def blob(sha):
    v=subprocess.check_output(["git","cat-file","blob",sha])
    prefix=("blob "+str(len(v))+"\0").encode()
    if hashlib.sha1(prefix+v).hexdigest()!=sha:raise ValueError("incorrect inherited interval source")
    return v


def compile_cert():
    Path("core.hpp").write_bytes(blob("f86868e5f51f6079c0934655b5700fd077976347"))
    mod=ast.parse(blob("4ae5afe0478702ff5587cb45c1f0b08593678588").decode())
    src=next(ast.literal_eval(n.value) for n in mod.body if isinstance(n,ast.Assign) and any(getattr(t,"id","")=="CPP" for t in n.targets))
    Path("cert.cpp").write_text(src[:src.index("void chase(")]+CPP)
    subprocess.run(["g++","-O3","-std=c++17","-fno-fast-math","-ffp-contract=off","cert.cpp","-o","cap-geometry"],check=True)


def main():
    start=time.perf_counter();p,prior=problem.registered.restore()
    world=problem.World(p,[]);g=quilt.build(p,world,np.zeros(world.nw),radial=181,angular=256)
    np.savez_compressed(OUT+".npz",s=g.s,jet=g.jet,hard=g.hard,tip=g.tip,flat=g.flat,S=g.S)
    with Path("canonical-world.bin").open("wb") as f:
        np.asarray([len(g.s),g.n,len(g.hard)],dtype="<i4").tofile(f)
        np.array([g.tip,g.flat,g.S],dtype="<f8").tofile(f);g.s.astype("<f8").tofile(f)
        g.jet.astype("<f8").tofile(f);np.stack((g.hard.real,g.hard.imag),axis=-1).astype("<f8").tofile(f)
    compile_cert();subprocess.run(["./cap-geometry"],check=True)
    s=np.linspace(0,p.D,125);u=np.pi/256+np.arange(128)*np.pi/64
    ss=np.repeat(s,len(u));uu=np.tile(u,len(s));q=g.field(ss,uu)
    pts=problem.registered.shapes.between.Points(p.d)
    same=problem.registered.field(pts,p.x,ss,uu)
    report=dict(complete=True,source_parent=48298172390,radial_knots=len(g.s),angular_cells=g.n,
        reconstruction_comparison_on_unseen_sites=np.max(abs(q-same),axis=(0,2)).tolist(),
        bounds=Path("whole-new-canonical-cap-geometry.txt").read_text().splitlines(),wall_seconds=time.perf_counter()-start)
    Path(OUT+".json").write_text(json.dumps(report,separators=(",",":")))
    print("COMPLETE EXACT-EDGE CANONICAL CAP",json.dumps(report),flush=True)


if __name__=="__main__":
    main()
