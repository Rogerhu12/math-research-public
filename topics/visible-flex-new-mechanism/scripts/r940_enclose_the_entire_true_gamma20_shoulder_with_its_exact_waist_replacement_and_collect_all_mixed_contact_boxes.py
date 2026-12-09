"""Build outward position/normal/tangent boxes on the actual closed Gamma20 world and certify the new annulus locally."""
from pathlib import Path
from fractions import Fraction
import ast,json,subprocess
import numpy as np
import r940_resolve_only_the_retained_canonical_cap_boxes_using_signed_fourier_hermite_differences_and_true_focal_witnesses as fourier
old=fourier.old

EXTRA=r'''
struct FBox{V x,n,es,eu;};
I gerr[3][3];I Hwaist;
long long foc_eval=0,foc_ok=0,foc_left=0;double maxdiam=0,maxr1=0;ofstream unclosed;
V gcor(int ds,int du,int i){
    V out{};if(!isSleeve||sr[i]>=.45)return out;
    I s=I(sr[i],sr[i+1]),lo=I(8)/100,hi=I(45)/100,z(0,1);I width=hi-lo;
    I magw(1);
    if(ds==1)magw=I(30)/(16*width);
    if(ds==2)magw=I(15)/sq(width);
    if(ds>0&&(s.h<=lo.l||s.l>=hi.h))return out;
    for(int c=0;c<3;c++){I k=magw*gerr[c][du];out[c]=I(-k.h,k.h);}
    return out;
}
array<V,5> full_jets(const P &p,const Rem &er,Address q){
    array<V,5> W=jets(p);close_edge(W,er,q,false);I width=I(sr[q.i+1])-I(sr[q.i]),ang=2*PI/I(nu);
    I hs=width*I(ldexp(1.,-q.a)),hu=ang*I(ldexp(1.,-q.b));
    int ds[]={1,0,2,1,0},du[]={0,1,0,1,2};
    if(isSleeve)for(int k=0;k<5;k++)W[k]=addv(W[k],scalev(ipow(hs,ds[k])*ipow(hu,du[k]),gcor(ds[k],du[k],q.i)));
    return W;
}
void focal_tree(const P&p,const Rem&er,Address a){
    ++foc_eval;auto W=full_jets(p,er,a);
    if(positive(W)){++foc_ok;return;}
    if(a.a+a.b>=16||foc_eval>3000000){
        ++foc_left;unclosed<<a.i<<" "<<a.j<<" "<<a.a<<" "<<a.b<<" "<<a.ai<<" "<<a.bi<<"\n";return;
    }
    int dim=a.a<=a.b?0:1;Address b=a,c=a;
    if(!dim){b.a++;c.a++;b.ai*=2;c.ai=b.ai+1;}else{b.b++;c.b++;b.bi*=2;c.bi=b.bi+1;}
    P left,right;divideP(p,left,right,dim);focal_tree(left,er,b);focal_tree(right,er,c);
}
FBox makebox(const P&p,const Rem &er,Address a){
    V x=p[0][0];for(auto &row:p)for(auto v:row)cover(x,v);
    x=addv(x,addv(er.a[0][0],gcor(0,0,a.i)));
    auto J=full_jets(p,er,a);I hs=(I(sr[a.i+1])-I(sr[a.i]))*I(ldexp(1.,-a.a)),hu=2*PI*I(ldexp(1.,-a.b))/I(nu);
    V es=scalev(I(1)/hs,J[0]),eu=scalev(I(1)/hu,J[1]);V n=cross3(eu,es);I dd=length_sq(n);
    if(dd.l<=0){n={I(-1,1),I(-1,1),I(-1,1)};}
    else{n=scalev(I(1)/root(dd),n);for(auto &v:n)v=both(v,I(-1,1));}
    return {x,n,es,eu};
}
void output(ostream &f,const FBox &v){
    for(auto w:{v.x,v.n,v.es,v.eu})for(auto i:w){double lower=nextafter(double(i.l),-INFINITY),upper=nextafter(double(i.h),INFINITY);f.write((char*)&lower,sizeof(lower));f.write((char*)&upper,sizeof(upper));}
}
void input(ifstream &f){
    int header[3];readbin(header,sizeof(header),f);na=header[0];nu=header[1];nf=header[2];
    if((isSleeve?na!=49:na!=326)||nu!=256||nf!=1025)throw runtime_error("incorrect defining world table");
    double v[3];readbin(v,sizeof(v),f);tip=v[0];flat=v[1];Smax=v[2];sr.resize(na);readbin(sr.data(),na*sizeof(double),f);
    nodes.resize(na*nu);
    for(auto &q:nodes){double a[3][3][3];readbin(a,sizeof(a),f);
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)q.a[i][j][k]=I(a[i][j][k]);}
    edges(f);init_herm();make_bounds();r=I(101)/100;
}
int main(int argc,char**argv){
    if(argc!=2)throw 21;isSleeve=stoi(argv[1])==1;
    ifstream f(isSleeve?"sleeve.bin":"soft.bin",ios::binary);
    if(isSleeve){
        ifstream errors("gamma-bounds.bin",ios::binary);double eb[3][3];readbin(eb,sizeof(eb),errors);
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)gerr[i][j]=I(eb[i][j]);
        int64_t h[2];readbin(h,sizeof(h),errors);Hwaist=I(double(h[0]))/I(double(h[1]));
    }
    make_table();weights();input(f);
    ofstream boxes(isSleeve?"true-shoulder-boxes.bin":"true-soft-boxes.bin",ios::binary);
    ofstream low("waist-boundary-boxes.bin",ios::binary);unclosed.open("true-shoulder-focal-unresolved.txt");
    for(int i=0;i<na-1;i++)for(int j=0;j<nu;j++){
        Rem er{};P p=patch(i,j,er);Address a{i,j,0,0,0,0};
        delta_table.clear();auto x=makebox(p,er,a);output(boxes,x);
        if(isSleeve){
            for(auto &row:p)for(auto v:row){V pos=addv(v,addv(er.a[0][0],gcor(0,0,i)));
                I D=length_sq(pos);if(D.h>0)maxdiam=max(maxdiam,(2*root(I(D.h))).h);}
            focal_tree(p,er,a);
            if(i==0){
                // x and eu are allowed to vary over this entire first patch, including the waist edge.
                // For the product trace remove all artificial vertical extent and use its known derivative.
                x.x[1]=Hwaist;x.es={0,1,0};x.eu[1]=0;
                V n=cross3(x.eu,x.es);I nn=length_sq(n);
                if(nn.l<=0)throw runtime_error("uncertified waist tangent");x.n=scalev(I(1)/root(nn),n);
                for(auto&v:x.n)v=both(v,I(-1,1));output(low,x);
            }
        }
    }
    if(!isSleeve){
        for(int i=0;i<12;i++)for(int j=0;j<nu;j++){
            I rad=I(flat)*(I(Smax)-I(sr.back()))*I(11-i,12-i)/12;auto t=sc(I(j,j+1)*2*PI/nu);
            output(boxes,{{rad*t.c,I(tip),rad*t.s},{0,-1,0},{-I(flat)*t.c,0,-I(flat)*t.s},{-rad*t.s,0,rad*t.c}});
        }
    }
    if(isSleeve){
        ofstream out("geometry-of-true-shoulder.txt");out<<setprecision(17)<<foc_eval<<" "<<foc_ok<<" "<<foc_left<<" "<<maxdiam<<"\n";
        cout<<"TRUE ENTIRE CLOSED SHOULDER "<<foc_eval<<" "<<foc_ok<<" "<<foc_left<<" "<<setprecision(17)<<maxdiam<<endl;
    }
}
'''

def source():
    mod=ast.parse(old.blob("4ae5afe0478702ff5587cb45c1f0b08593678588").decode())
    lib=next(ast.literal_eval(n.value) for n in mod.body if isinstance(n,ast.Assign) and any(getattr(t,"id","")=="CPP" for t in n.targets))
    Path("core.hpp").write_bytes(old.blob("f86868e5f51f6079c0934655b5700fd077976347"))
    code=old.CPP[:old.CPP.index("void enclose(")].replace("void edges(ifstream& f){","bool isSleeve;void edges(ifstream& f){")
    code=code.replace("fc[1].resize(2);","fc[1].resize(isSleeve?nf:2);if(isSleeve)readbin(fc[1].data(),nf*sizeof(Hard),f);")
    code=code.replace("int N=side==0?nf:2;","int N=side==0||isSleeve?nf:2;")
    code=code.replace("if(side==0)return I(fc[0][m].f[j][c][h]);","if(side==0||isSleeve)return I(fc[side][m].f[j][c][h]);")
    code=code.replace("I amp(0,mag(re)+mag(im));","I amp(0,(I(mag(re))+I(mag(im))).h);")
    signed=fourier.ADD[:fourier.ADD.index("I chooseb(")]
    signed=signed.replace("int N=side==0?nf:2;","int N=side==0||isSleeve?nf:2;")
    signed=signed.replace("if(side==0)return {I(fc[0][m].f[j][c][0]),I(fc[0][m].f[j][c][1])};",
                          "if(side==0||isSleeve)return {I(fc[side][m].f[j][c][0]),I(fc[side][m].f[j][c][1])};")
    return lib[:lib.index("void chase(")]+code+signed+EXTRA

def main():
    [sleeve]=list(Path("sleeve").rglob("complete-gamma20-original-waist-negative-annuli-and-canonical-caps.npz"))
    [soft]=list(Path("canonical").rglob(old.OUT+".npz"))
    [g]=list(Path("waist-error").rglob("directed-whole-gamma20-minus-frozen-fourier-waist.json"))
    v=json.loads(g.read_text())
    if not v["complete"]:raise ValueError("directed waist comparison absent")
    with np.load(sleeve) as z,Path("sleeve.bin").open("wb") as f:
        s=z["ell"];j=z["jet"];lo=z["initial_fourier"];hi=z["canonical_edge_fourier"];cp=json.loads(str(z["curve_parameters"]))
        np.asarray([len(s),j.shape[1],len(lo)],dtype="<i4").tofile(f);np.zeros(3,dtype="<f8").tofile(f)
        s.astype("<f8").tofile(f);j.astype("<f8").tofile(f)
        for h in (lo,hi):np.stack((h.real,h.imag),axis=-1).astype("<f8").tofile(f)
    h=Fraction(cp["central_half_height"])
    if max(abs(h.numerator),h.denominator)>=2**53:raise ArithmeticError("height rational conversion needs subdivision")
    with Path("gamma-bounds.bin").open("wb") as f:
        np.asarray(v["world_difference_bounds_xyz_by_derivative"],dtype="<f8").tofile(f)
        np.asarray([h.numerator,h.denominator],dtype="<i8").tofile(f)
    with np.load(soft) as z,Path("soft.bin").open("wb") as f:
        s=z["s"];j=z["jet"];b=z["hard"];np.asarray([len(s),j.shape[1],len(b)],dtype="<i4").tofile(f)
        np.asarray([z["tip"],z["flat"],z["S"]],dtype="<f8").tofile(f);s.astype("<f8").tofile(f)
        j.astype("<f8").tofile(f);np.stack((b.real,b.imag),axis=-1).astype("<f8").tofile(f)
    Path("bounds.cpp").write_text(source());subprocess.run(["g++","-O3","-std=c++17","-fno-fast-math","-ffp-contract=off","bounds.cpp","-o","bounds"],check=True)
    # Run the old soft envelope first. Its new table is only needed for previously untested mixed pairs.
    subprocess.run(["./bounds","0"],check=True);subprocess.run(["./bounds","1"],check=True)
    for name,rows in (("true-shoulder-boxes.bin",48),("true-soft-boxes.bin",337),("waist-boundary-boxes.bin",1)):
        if Path(name).stat().st_size!=rows*256*4*3*2*8:raise ArithmeticError(("invalid physical enclosure stream",name))
    Path("waist-height.json").write_text(json.dumps({"numerator":h.numerator,"denominator":h.denominator}))
if __name__=="__main__":main()
