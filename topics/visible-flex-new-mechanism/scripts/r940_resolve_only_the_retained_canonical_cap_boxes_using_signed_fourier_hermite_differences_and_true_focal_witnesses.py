"""Resolve retained first/last edge boxes using the signed Fourier-minus-Hermite remainder in the true two-jets."""
from pathlib import Path
import json,subprocess,time,ast
import numpy as np
import r940_certify_the_focal_matrices_and_position_radius_of_the_single_complete_biquintic_cap_with_exact_fourier_edge_remainders as old

OUT="directed-signed-fourier-edge-and-retained-biquintic-cap-focal-result"
ADD=r'''
constexpr int QO=12;
struct ZI {I r,i;};
ZI plusz(ZI a,ZI b){return {a.r+b.r,a.i+b.i};}
ZI minusz(ZI a,ZI b){return {a.r-b.r,a.i-b.i};}
ZI timesz(ZI a,ZI b){return {a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r};}
void ifft_sum(vector<ZI>&a){
    for(int i=1,j=0;i<NT;i++){int bit=NT>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;if(i<j)swap(a[i],a[j]);}
    for(int len=2;len<=NT;len<<=1)
        for(int st=0;st<NT;st+=len)for(int j=0;j<len/2;j++){
            int k=j*(NT/len);ZI t=timesz({cs[k],sn[k]},a[st+j+len/2]),v=a[st+j];
            a[st+j]=plusz(v,t);a[st+j+len/2]=minusz(v,t);
        }
}
I tab[2][3][3][QO+1][NT],tails[2][3][3];
ZI coeff(int side,int m,int j,int c){
    if(side==0)return {I(fc[0][m].f[j][c][0]),I(fc[0][m].f[j][c][1])};
    if(m==0)return {I(j==0&&c==1?tip:0.),0};
    I x=j==0?I(flat)*(I(Smax)-I(sr.back())):j==1?-I(flat):I(0.);
    return c==0?ZI{x,0}:c==2?ZI{0,-x}:ZI{0,0};
}
void make_bounds(){
    I h=2*PI/I(nu);
    for(int side=0;side<2;side++)for(int j=0;j<3;j++)for(int c=0;c<3;c++){
        int N=side==0?nf:2;
        for(int d=0;d<=QO;d++){
            vector<ZI> f(NT);
            for(int k=0;k<N;k++){
                ZI x=coeff(side,k,j,c);I pow=ipow(h*k,d);
                switch(d%4){
                    case 0:f[k]={pow*x.r,pow*x.i};break;case 1:f[k]={-pow*x.i,pow*x.r};break;
                    case 2:f[k]={-pow*x.r,-pow*x.i};break;default:f[k]={pow*x.i,-pow*x.r};
                }
            }
            ifft_sum(f);for(int k=0;k<NT;k++)tab[side][j][c][d][k]=f[k].r;
        }
        I rem=0;
        for(int k=0;k<N;k++){
            auto x=coeff(side,k,j,c);rem=rem+(I(mag(x.r))+I(mag(x.i)))*ipow(h*k,QO+1);
        }
        tails[side][j][c]=rem;
    }
}
struct Address{int i,j,a,b,ai,bi;};
bool siblings(Address p,Address q){
    if(p.i!=q.i||p.j!=q.j||p.a!=q.a||p.b!=q.b||p.a+p.b==0)return false;
    if(p.a>p.b)return p.bi==q.bi&&p.ai%2==0&&p.ai+1==q.ai;
    return p.ai==q.ai&&p.bi%2==0&&p.bi+1==q.bi;
}
vector<Address> retained(){
    vector<Address> z;Address q;ifstream f("original-left.txt");long long original=0;
    while(f>>q.i>>q.j>>q.a>>q.b>>q.ai>>q.bi){
        original++;
        while(!z.empty()&&siblings(z.back(),q)){
            z.pop_back();if(q.a>q.b){q.ai/=2;q.a--;}else{q.bi/=2;q.b--;}
        }
        z.push_back(q);
    }if(original!=3263624)throw runtime_error("incomplete original residual set");
    cout<<"RETAINED LEAVES AND EXACT UNION OF SIBLING BOXES "<<original<<" "<<z.size()<<endl;return z;
}
using Poly=array<I,6>;
I evalpoly(Poly v,int deg,I x){
    if(x.l==0&&x.h==0)return v[0];if(x.l==1&&x.h==1)return v[deg];
    for(int m=deg;m>0;m--)for(int j=0;j<m;j++)v[j]=(1-x)*v[j]+x*v[j+1];return v[0];
}
Poly diffpoly(Poly p,int degree){
    Poly q{};for(int i=0;i<degree;i++)q[i]=I(degree)*(p[i+1]-p[i]);return q;
}
I boundpoly(Poly p,int d,int level,int index,bool point){
    for(int bit=level-1;bit>=0;bit--){
        Poly l{},h{},q=p;for(int k=0;k<=d;k++){
            l[k]=q[0];h[d-k]=q[d-k];for(int j=0;j<d-k;j++)q[j]=(q[j]+q[j+1])/2;
        }p=(index>>bit)&1?h:l;
    }
    if(point)return evalpoly(p,d,I(.5));I z=p[0];for(int k=1;k<=d;k++)z=hull(z,p[k]);return z;
}
Poly hermf[2][3][3];
void init_herm(){
    for(int side=0;side<2;side++)for(int j=0;j<3;j++){
        V w[6]{};w[3*side+j][0]=1;auto z=herm(w[0],w[1],w[2],w[3],w[4],w[5]);
        for(int i=0;i<6;i++)hermf[side][j][0][i]=z[i][0];
        for(int k=1;k<3;k++)hermf[side][j][k]=diffpoly(hermf[side][j][k-1],6-k);
    }
}
struct Diff {I a[3][3][QO+1];};
map<int,Diff> delta_table;
void close_edge(array<V,5>&W,const Rem&e,Address q,bool point){
    if(q.i!=0&&q.i!=na-2)return;
    int side=q.i==0?0:1;
    const double su=ldexp(1.,-q.b),sr0=ldexp(1.,-q.a);
    double center=(q.bi+.5)*su,nper=NT/nu;int off=lround(center*nper),idx=(q.j*(NT/nu)+off)%NT;
    double y0=off/nper;
    I delta=point?I(center-y0):I(q.bi*su-y0,(q.bi+1)*su-y0);
    I hs=I(sr[q.i+1])-I(sr[q.i]),hu=2*PI/I(nu);
    if(!delta_table.count(off)){
        Diff dif{};
        for(int j=0;j<3;j++){
            auto &aa=edge_nodes[side][q.j],&bb=edge_nodes[side][(q.j+1)%nu];
            auto row=herm(aa.a[j][0],scalev(hu,aa.a[j][1]),scalev(sq(hu),aa.a[j][2]),
                        bb.a[j][0],scalev(hu,bb.a[j][1]),scalev(sq(hu),bb.a[j][2]));
            for(int c=0;c<3;c++){
                Poly pol{};for(int k=0;k<6;k++)pol[k]=row[k][c];
                for(int d=0;d<=QO;d++){
                    dif.a[j][c][d]=tab[side][j][c][d][idx]-(d<=5?evalpoly(pol,5-d,I(y0)):I(0));
                    if(d<5)pol=diffpoly(pol,5-d);
                }
            }
        }
        delta_table[off]=dif;
    }
    auto &dif=delta_table[off];int ord[5][2]={{1,0},{0,1},{2,0},{1,1},{0,2}};
    for(int k=0;k<5;k++){
        int dr=ord[k][0],du=ord[k][1];
        I fac=I(ipow(I(sr0),dr))*ipow(I(su),du);V correct{};
        for(int j=0;j<3;j++){
            I rv=ipow(hs,j)*boundpoly(hermf[side][j][dr],5-dr,q.a,q.ai,point);
            for(int c=0;c<3;c++){
                I rest=tails[side][j][c]*ipow(I(mag(delta)),QO+1-du);
                for(int m=2;m<=QO+1-du;m++)rest=rest/I(m);
                I v=dif.a[j][c][QO]; // Taylor polynomial evaluated with interval derivatives.
                for(int l=QO-1;l>=du;l--)v=dif.a[j][c][l]+delta*v/I(l+1-du);
                correct[c]=correct[c]+rv*(v+I(-rest.h,rest.h));
            }
        }
        for(int c=0;c<3;c++)W[k][c]=W[k][c]+fac*both(correct[c],e.a[dr][du][c]);
    }
}
I chooseb(int n,int k){int v=1;for(int j=0;j<k;j++)v=v*(n-j)/(j+1);return v;}
array<V,5> center_jets(const P& q){
    array<V,5>a{};
    for(int i=0;i<=5;i++)for(int j=0;j<=5;j++){
        auto add=[&](int d,int n,int m,V x){
            a[d]=addv(a[d],scalev(chooseb(n,i)*chooseb(m,j)*I(ldexp(1.,-n-m)),x));
        };
        if(i<5)add(0,4,5,scalev(5,subv(q[i+1][j],q[i][j])));
        if(j<5)add(1,5,4,scalev(5,subv(q[i][j+1],q[i][j])));
        if(i<4)add(2,3,5,scalev(20,subv(subv(q[i+2][j],q[i+1][j]),subv(q[i+1][j],q[i][j]))));
        if(i<5&&j<5)add(3,4,4,scalev(25,subv(subv(q[i+1][j+1],q[i][j+1]),subv(q[i+1][j],q[i][j]))));
        if(j<4)add(4,5,3,scalev(20,subv(subv(q[i][j+2],q[i][j+1]),subv(q[i][j+1],q[i][j]))));
    }
    return a;
}
bool bad_focal(const array<V,5>&W){
    V nn=cross3(W[0],W[1]);I j=length_sq(nn);
    if(j.l<=0)return false;nn=scalev(I(1)/root(j),nn);
    I a=length_sq(W[0]),b=dot3(W[0],W[1]),c=length_sq(W[1]);
    I k=dot3(nn,W[2]),l=dot3(nn,W[3]),m=dot3(nn,W[4]);
    for(int s:{-1,1}){
        I x=a+s*r*k,y=b+s*r*l,z=c+s*r*m;
        if(x.h<0||z.h<0||(x*z-sq(y)).h<0)return true;
    }
    return false;
}
long long ev=0,good=0,blocked=0,bad=0;double low_det=1e200;
ofstream proofbad;
void revisit(const P&p,const Rem&e,Address q){
    ev++;auto W=jets(p);close_edge(W,e,q,false);
    if(positive(W)){good++;return;}
    if(q.a+q.b<=4||q.a+q.b==10){
        auto P0=center_jets(p);close_edge(P0,e,q,true);
        if(bad_focal(P0)){bad++;proofbad<<q.i<<" "<<q.j<<" "<<q.a<<" "<<q.b<<" "<<q.ai<<" "<<q.bi<<"\n";}
    }
    if(q.a+q.b>=14||ev>=4000000||bad>12){
        blocked++;unresolved<<q.i<<" "<<q.j<<" "<<q.a<<" "<<q.b<<" "<<q.ai<<" "<<q.bi<<"\n";return;
    }
    int d=q.a<=q.b?0:1;auto a=q,b=q;
    if(d==0){a.a++;b.a++;a.ai*=2;b.ai=2*b.ai+1;}else{a.b++;b.b++;a.bi*=2;b.bi=2*b.bi+1;}
    P l,h;divideP(p,l,h,d);revisit(l,e,a);revisit(h,e,b);
}
int main(){
    ifstream f("canonical-world.bin",ios::binary);int hd[3];readbin(hd,sizeof(hd),f);na=hd[0];nu=hd[1];nf=hd[2];
    if(na!=326||nu!=256||nf!=1025)throw 21;
    double z[3];readbin(z,sizeof(z),f);tip=z[0];flat=z[1];Smax=z[2];sr.resize(na);readbin(sr.data(),na*sizeof(double),f);
    nodes.resize(na*nu);for(auto &n:nodes){double v[3][3][3];readbin(v,sizeof(v),f);
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)n.a[i][j][k]=I(v[i][j][k]);}
    make_table();weights();edges(f);init_herm();make_bounds();r=I(101)/100;
    auto jobs=retained();int oldi=-1,oldj=-1;P rootpatch;Rem e{};
    proofbad.open("new-strict-physical-focal-witness-addresses.txt");
    unresolved.open("remaining-signed-physical-focal-boxes.txt");
    for(auto q:jobs){
        if(q.i!=oldi||q.j!=oldj){
            oldi=q.i;oldj=q.j;e={};rootpatch=patch(q.i,q.j,e);delta_table.clear();
        }
        P v=rootpatch;
        for(int k=q.a-1;k>=0;k--){P l,h;divideP(v,l,h,0);v=(q.ai>>k)&1?h:l;}
        for(int k=q.b-1;k>=0;k--){P l,h;divideP(v,l,h,1);v=(q.bi>>k)&1?h:l;}
        revisit(v,e,q);
    }
    cout<<"SIGNED EDGE RESIDUAL OUTCOME "<<jobs.size()<<" "<<ev<<" "<<good<<" "<<blocked<<" "<<bad<<" "<<setprecision(17)<<min_det<<endl;
    ofstream a("signed-canonical-cap-focal-summary.txt");a<<jobs.size()<<" "<<ev<<" "<<good<<" "<<blocked<<" "<<bad<<" "<<setprecision(17)<<min_det<<"\n";
}
'''


def main():
    t0=time.perf_counter()
    work=Path("canonical")
    [p]=list(work.rglob(old.OUT+".npz"));[left]=list(work.rglob("whole-new-canonical-cap-unresolved-focal-boxes.txt"))
    Path("original-left.txt").symlink_to(left.resolve())
    with np.load(p) as b, Path("canonical-world.bin").open("wb") as f:
        s,j,h=b["s"],b["jet"],b["hard"]
        np.asarray([len(s),j.shape[1],len(h)],dtype="<i4").tofile(f)
        np.asarray([b["tip"],b["flat"],b["S"]],dtype="<f8").tofile(f);s.astype("<f8").tofile(f)
        j.astype("<f8").tofile(f);np.stack((h.real,h.imag),axis=-1).astype("<f8").tofile(f)
    s=old.blob("4ae5afe0478702ff5587cb45c1f0b08593678588").decode()
    mod=ast.parse(s);lib=next(ast.literal_eval(n.value) for n in mod.body if isinstance(n,ast.Assign) and any(getattr(t,"id","")=="CPP" for t in n.targets))
    Path("core.hpp").write_bytes(old.blob("f86868e5f51f6079c0934655b5700fd077976347"))
    src=lib[:lib.index("void chase(")]+old.CPP[:old.CPP.index("int main(){")]+ADD
    Path("edge.cpp").write_text(src)
    subprocess.run(["g++","-O3","-std=c++17","-fno-fast-math","-ffp-contract=off","edge.cpp","-o","edge"],check=True)
    subprocess.run(["./edge"],check=True)
    ans=Path("signed-canonical-cap-focal-summary.txt").read_text().strip()
    report=dict(original_run=48304160070,original_artifact=16284128273,original_certified_leaves=69528,
        original_unresolved=3263624,outcome=ans,seconds=time.perf_counter()-t0)
    Path(OUT+".json").write_text(json.dumps(report,separators=(",",":")))
    print("COMPLETE RETAINED DIRECTED SOFT CAP",json.dumps(report),flush=True)


if __name__=="__main__":
    main()
