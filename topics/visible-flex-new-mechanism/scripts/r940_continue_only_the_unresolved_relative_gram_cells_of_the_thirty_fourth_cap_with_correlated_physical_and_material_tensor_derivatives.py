"""Enclose the signed relative Gram difference itself and its two true derivatives on retained cells."""
from pathlib import Path
import sys
import numpy as np
import r940_bound_the_complete_three_gram_tensor_of_the_actual_thirty_fourth_cap_in_its_certified_global_material_chart as old
from flint import arb
proof=old.proof;F=old.F;ar=old.ar;span=old.span;ev=old.ev

def derivatives(T,z):
    eta,et,ett=[ev(p,z-1) for p in T.eta]
    ettt=6*T.eta[0][3]
    V=z*(2*eta).exp();w=1+2*z*et;wp=2*(et+z*ett);wpp=4*ett+2*z*ettt
    vp=(2*eta).exp()*w;vpp=(2*eta).exp()*(2*et*w+wp)
    H,Hp,Hpp=T.H.at(V);h=2*T.c.log()+T.h1*(V-1)+T.h2*(V-1)**2/2+H
    hp=T.h1+T.h2*(V-1)+Hp;hpp=T.h2+Hpp
    A,Ap,App=T.A.at(z);B,Bp,Bpp=T.B.at(z)
    bb=h+2*eta+B;aa=h+2*eta+2*w.log()+A
    bp=hp*vp+2*et+Bp;ap=hp*vp+2*et+2*wp/w+Ap
    bpp=hpp*vp**2+hp*vpp+2*ett+Bpp
    app=hpp*vp**2+hp*vpp+2*ett+2*(wpp/w-(wp/w)**2)+App
    EA=aa.exp();EB=bb.exp();return EB*bp,EA*ap-EB*bp,EA*(ap*ap+app)-EB*(bp*bp+bpp)

def table(data):
    # Value intervals were already obtained by the prior proof. Reuse its directed kernel for
    # the new input stream, then append genuine differential enclosures for the remaining cells.
    old.table(data);[f]=list(Path("canonical").rglob(old.whole.ten.cert.bounds.old.OUT+".npz"));_,_,R=old.whole.actualworld.old.load_world()
    with np.load(f) as z:t=old.whole.actualworld.native.Target(R,data["previous_radial"],float(z["S"]))
    T=proof.Target(dict(previous_radial=data["previous_radial"],target=data["target"],polar_gauge=t.ep.coef,radial_unit_interval_knots=t.B.t),R)
    lines=Path("all-radial-tensor-bins.txt").read_text().splitlines();M=int(lines[0]);out=[lines[0]]
    for i,line in enumerate(lines[1:]):
        z=span(F(i,M),F(i+1,M));Bp,delta,delta2=derivatives(T,z);parts=list(map(float,line.split()))
        if i<96:
            _,_,delta2=derivatives(T,span(F(0),F(i+1,M)));Dp=delta2/2
        else:
            d=ar(F(parts[2])).union(ar(F(parts[3])));Dp=(delta-d)/z
        bounds=[proof.outward(Bp,False),proof.outward(Bp,True),proof.outward(Dp,False),proof.outward(Dp,True)]
        out.append(line+" "+" ".join(format(v,".17g") for v in bounds))
    Path("all-radial-tensor-bins.txt").write_text("\n".join(out)+"\n")

CPP=r'''
struct Tensor1{I g[3][3],h[3][3];};
Tensor1 signed_fields(const array<V,6>&W,const array<TJet,2>&Q,I shear){
    Tensor1 out{};I z=sq(Q[0].v)+sq(Q[1].v);auto H=radial_range(z);
    V e[2]={W[1],subv(W[2],scalev(shear,W[1]))};
    V de[2][2]={{W[3],subv(W[4],scalev(shear,W[3]))},{W[4],subv(W[5],scalev(shear,W[4]))}};
    I u[2][2],du[2][2][2],v[2]={I(0),I(0)},dv[2][2]={},zd[2]={};
    for(int j=0;j<2;j++){
       auto q=Q[j];u[0][j]=q.x;u[1][j]=q.y-shear*q.x;
       du[0][0][j]=q.xx;du[0][1][j]=q.xy-shear*q.xx;
       du[1][0][j]=q.xy;du[1][1][j]=q.yy-shear*q.xy;
       for(int h=0;h<2;h++){v[h]=v[h]+q.v*u[h][j];for(int a=0;a<2;a++)
            dv[a][h]=dv[a][h]+(a?q.y:q.x)*u[h][j]+q.v*du[a][h][j];}
       zd[0]=zd[0]+2*q.v*q.x;zd[1]=zd[1]+2*q.v*q.y;
    }
    for(int i=0;i<2;i++)for(int j=i;j<2;j++){
        int c=i+j;I T=(i==j?sq(u[i][0])+sq(u[i][1]):u[i][0]*u[j][0]+u[i][1]*u[j][1]);
        I pq=(i==j?sq(v[i]):v[i]*v[j]);out.g[0][c]=i==j?length_sq(e[i]):dot3(e[i],e[j]);
        out.h[0][c]=H.B*T+H.D*pq;
        for(int a=0;a<2;a++){I dT=0;for(int k=0;k<2;k++)dT=dT+du[a][i][k]*u[j][k]+u[i][k]*du[a][j][k];
            out.g[a+1][c]=dot3(de[a][i],e[j])+dot3(e[i],de[a][j]);
            out.h[a+1][c]=zd[a]*(H.Bp*T+H.Dp*pq)+H.B*dT+H.D*(dv[a][i]*v[j]+v[i]*dv[a][j]);}
    }
    return out;
}
array<TJet,2> world_chart(I s,I u){
    auto e=sc(u);I p=1-s/I(Smax);TJet X{p*e.c,-e.c/I(Smax),-p*e.s,0,e.s/I(Smax),-p*e.c};
    TJet Y{p*e.s,-e.s/I(Smax),p*e.c,0,-e.c/I(Smax),-p*e.s};return chart2(X,Y);
}
bool correlated(const DerNet&d,const Rem&er,Address q){
    I hs=(I(sr[q.i+1])-I(sr[q.i]))*ldexp(1.,-q.a),hu=(2*PI/I(nu))*ldexp(1.,-q.b);
    I s=I(sr[q.i])+hs*I(q.ai,q.ai+1),u=(2*PI/I(nu))*q.j+hu*I(q.bi,q.bi+1);
    I sm=I(sr[q.i])+hs*I(q.ai+.5),um=(2*PI/I(nu))*q.j+hu*I(q.bi+.5);
    auto W=world_jet(d,er,q,false),C=world_jet(d,er,q,true);auto Q=world_chart(s,u),qc=world_chart(sm,um);
    auto raw=signed_fields(C,qc,I(0));I k=0;if(raw.h[0][0].l>0)k=I(mid(raw.h[0][1])/mid(raw.h[0][0]));
    auto Z=signed_fields(W,Q,k),M=signed_fields(C,qc,k);I sca=I(6)/5;
    for(int sg:{0,1}){
        I v[3];for(int i=0;i<3;i++){
             auto diff=[&](const Tensor1& a,int h){return sg?a.h[h][i]*sca-a.g[h][i]:a.g[h][i]-a.h[h][i]/sca;};
             I rem=(I(mag(diff(Z,1)))*hs+I(mag(diff(Z,2)))*hu)/2;
             v[i]=both(diff(Z,0),diff(M,0)+I(-rem.h,rem.h));
        }
        if(!SPD(v[0],v[1],v[2]))return false;
    }return true;
}
long long ntest=0,npay=0,nopen=0;ofstream todoC;
void check_remainder(const DerNet& d,const Rem& e,Address q){
    ntest++;if(gp(d,e,q,false,I(6)/5,false)||correlated(d,e,q)){npay++;return;}
    if(q.a+q.b>=26||ntest>4200000){nopen++;todoC<<q.i<<" "<<q.j<<" "<<q.a<<" "<<q.b<<" "<<q.ai<<" "<<q.bi<<"\n";return;}
    int dim=q.a<=q.b?0:1;DerNet l,h;halves(d,l,h,dim);Address a=q,b=q;
    if(dim){a.b++;b.b++;a.bi*=2;b.bi=a.bi+1;}else{a.a++;b.a++;a.ai*=2;b.ai=a.ai+1;}check_remainder(l,e,a);check_remainder(h,e,b);
}
'''
def source():
    s=old.source().replace("struct Target2{I B,D;};","struct Target2{I B,D,Bp,Dp;};")
    s=s.replace("return {hull(a.B,b.B),hull(a.D,b.D)};","return {hull(a.B,b.B),hull(a.D,b.D),hull(a.Bp,b.Bp),hull(a.Dp,b.Dp)};")
    s=s.replace("rt[j+NM].D=rdI(h);","rt[j+NM].D=rdI(h);rt[j+NM].Bp=rdI(h);rt[j+NM].Dp=rdI(h);")
    i=s.index("array<Scalar1,2> chart1(");j=s.index("bool SPD",i)
    more=s[i:j].replace("Scalar1","TJet").replace("chart1(","chart2(").replace("c1(","cn(").replace("a1(","plusj(").replace("y1(","scj(").replace("m1(","mulj(")
    p=s.index("int main(int argc,char**argv){");end=s.index("    if(group<8)",p)
    return s[:p]+more+CPP+s[p:end]+r'''
    ifstream f2("actual-retained-gram-rectangles.txt");todoC.open("actual-correlated-open-"+to_string(group)+".txt");
    int i=-1,j=-1,count=0;Address q;DerNet rootnet{};Rem e{};
    while(f2>>q.i>>q.j>>q.a>>q.b>>q.ai>>q.bi){
         if(q.i!=i||q.j!=j){i=q.i;j=q.j;e=Rem{};auto p=patch(i,j,e);delta_table.clear();rootnet[5]=p;
             for(int k=0;k<5;k++)rootnet[k]=deri(p,ords[k][0],ords[k][1]);}
         count++;check_remainder(restrict_dyadic(rootnet,q),e,q);
    }
    ofstream result("actual-correlated-three-gram-result-"+to_string(group)+".txt");
    for(ostream *o:{(ostream*)&result,(ostream*)&cout})*o<<"CORRELATED ENTIRE PHYSICAL THREE GRAM ON THE SAVED REMAINDER "<<group<<" "<<count<<" "<<ntest<<" "<<npay<<" "<<nopen<<endl;
}
'''

def main():
    group=int(sys.argv[1]);[poly]=list(Path("latest-cell-ray").rglob(old.whole.actualworld.OUT+".npz"))
    [input_rectangles]=list(Path("retained").rglob(f"whole-three-gram-open-{group}.txt"))
    [r]=list(Path("retained").rglob(f"whole-three-gram-result-{group}.txt"))
    fields=r.read_text().split("REGISTRATION ")[1].split()
    if int(fields[0])!=group:raise ArithmeticError("wrong previous partition")
    expected=int(fields[3]);lines=input_rectangles.read_text().splitlines()
    if len(lines)!=expected:raise ArithmeticError("incomplete outstanding union")
    parts=sorted((tuple(map(int,row.split())) for row in lines))
    if any(len(a)!=6 or a[1]%8!=group or min(a)<0 for a in parts):raise ArithmeticError("invalid previous cell addresses")
    Path("actual-retained-gram-rectangles.txt").write_text("".join(" ".join(map(str,a))+"\n" for a in parts))
    with np.load(poly) as z:old.whole.prepare(z);table(z)
    old.whole.ten.cert.CPP=source();old.whole.ten.cert.main(group,8)
if __name__=="__main__":main()
