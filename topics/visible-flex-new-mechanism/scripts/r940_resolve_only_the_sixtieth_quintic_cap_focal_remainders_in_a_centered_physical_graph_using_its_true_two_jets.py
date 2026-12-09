"""Close only outstanding physical focal rectangles with a local graph in an exact fixed orthogonal frame."""
from pathlib import Path
import sys
import numpy as np
import r940_enclose_the_complete_new_quintic_gamma20_world_on_its_exact_cartesian_knot_spans_and_retest_the_true_focal_matrices as parent

CPP=r'''
bool graph_focal(const DerNet&d,const Rem&er,Address q){
    auto W=world_jet(d,er,q,false),C=world_jet(d,er,q,true);
    I hs=(I(sr[q.i+1])-I(sr[q.i]))*ldexp(1.,-q.a)/2,hu=PI/I(nu)*ldexp(1.,-q.b);
    for(int k=0;k<3;k++){
        I os=I(mag(W[3][k]))*hs+I(mag(W[4][k]))*hu,ou=I(mag(W[4][k]))*hs+I(mag(W[5][k]))*hu;
        W[1][k]=both(W[1][k],C[1][k]+I(-os.h,os.h));W[2][k]=both(W[2][k],C[2][k]+I(-ou.h,ou.h));}
    V n=midvec(cross3(midvec(C[1]),midvec(C[2])));double v0=mid(length_sq(n));if(!(v0>0))return false;
    double z[3];for(int k=0;k<3;k++)z[k]=mid(n[k])/sqrt(v0);
    // Any fixed nonzero binary vector defines an exactly orthogonal Householder reflection.
    // Choose the sign opposite to the vertical component to keep the denominator away from zero.
    V h={I(z[0]),I(z[1]),I(z[2]+(z[2]>=0?1.:-1.))};I hh=length_sq(h);
    if(hh.l<=0)return false;
    V frame[3];for(int i=0;i<3;i++){V ei={0,0,0};ei[i]=1;frame[i]=subv(ei,scalev(2*h[i]/hh,h));}
    I A[2][3];for(int i=0;i<2;i++)for(int j=0;j<3;j++)A[i][j]=dot3(W[1+i],frame[j]);
    I det=A[0][0]*A[1][1]-A[0][1]*A[1][0];if(det.l<=0&&det.h>=0)return false;
    I V0[2][2]={{A[1][1]/det,-A[0][1]/det},{-A[1][0]/det,A[0][0]/det}};
    I p[2]={V0[0][0]*A[0][2]+V0[0][1]*A[1][2],V0[1][0]*A[0][2]+V0[1][1]*A[1][2]};
    // H_ij below is the second material derivative of height after subtracting the two graph slopes.
    // The exact ambient normal is parallel to this (unnormalized) vector.
    V normal=subv(subv(frame[2],scalev(p[0],frame[0])),scalev(p[1],frame[1]));
    I H[3]={dot3(W[3],normal),dot3(W[4],normal),dot3(W[5],normal)};
    auto bilinear=[&](I a,I b,I c,I e){return a*c*H[0]+(a*e+b*c)*H[1]+b*e*H[2];};
    auto quadratic=[&](I a,I b){return sq(a)*H[0]+2*a*b*H[1]+sq(b)*H[2];};
    I u=quadratic(V0[0][0],V0[0][1]),v=bilinear(V0[0][0],V0[0][1],V0[1][0],V0[1][1]),w=quadratic(V0[1][0],V0[1][1]);
    double theta=.5*atan2(2*mid(v),mid(u)-mid(w));I c=cos(theta),ss=sin(theta),cs=c*ss;
    I a=c*p[0]+ss*p[1],b=-ss*p[0]+c*p[1],len=sq(c)+sq(ss),J=root(1+sq(p[0])+sq(p[1]));
    I u0=V0[0][0]*c+V0[1][0]*ss,u1=V0[0][1]*c+V0[1][1]*ss;
    I v0a=V0[1][0]*c-V0[0][0]*ss,v1=V0[1][1]*c-V0[0][1]*ss;
    I I0=quadratic(u0,u1),I1=bilinear(u0,u1,v0a,v1),I2=quadratic(v0a,v1);
    if(len.l<=0)return false;
    for(int sg:{-1,1}){I g0=J*(len+sq(a))+sg*r*I0,g1=J*a*b+sg*r*I1,g2=J*(len+sq(b))+sg*r*I2;
       if(g0.l<=0||g2.l<=0||(g0*g2-sq(g1)).l<=0)return false;}
    return true;
}
'''
def source():
    s=parent.source();i=s.index("void price_d(")
    s=s[:i]+CPP+s[i:]
    v="auto w=enclosure(p,er,q,false);if(positive(w)){okC++;return;}"
    if s.count(v)!=1:raise ArithmeticError("unexpected primary focal code")
    s=s.replace(v,"auto w=enclosure(p,er,q,false);if(positive(w)||graph_focal(p,er,q)){okC++;return;}")
    s=s.replace("q.a+q.b>=23||stepsC>=3200000","q.a+q.b>=27||stepsC>=4900000")
    i=s.index("read_reference();load_quintic();if(group==8)")
    return s[:i]+r'''
    read_reference();load_quintic();int sub=atoi(argv[3]);
    string g=to_string(group)+"-"+to_string(sub);
    remC.open("current-60-still-open-"+g+".txt");probes.open("current-60-probes-"+g+".txt");
    ifstream input("actual-specific-focal-rectangles.txt");if(!input)throw 194;
    Address a;int oldi=-1,oldj=-1;long long n=0;DerNet dn{};Rem er{};
    while(input>>a.i>>a.j>>a.a>>a.b>>a.ai>>a.bi){
        if(failedC)break;
        if(a.i!=oldi||a.j!=oldj){oldi=a.i;oldj=a.j;er=Rem{};auto pos=patch(a.i,a.j,er);delta_table.clear();dn[5]=pos;
           for(int j=0;j<5;j++)dn[j]=deri(pos,ords[j][0],ords[j][1]);}
        n++;price_d(restrict_dyadic(dn,a),er,a);
    }
    ofstream out("current-60-graph-focal-result-"+g+".txt");
    for(ostream* o:{(ostream*)&out,(ostream*)&cout})*o<<"CURRENT SIXTIETH GRAPH FOCAL "<<group<<" "<<sub<<" "<<n<<" "<<stepsC<<" "<<okC<<" "<<leftC<<" "<<failedC<<" "<<signC<<" "<<badC.i<<" "<<badC.j<<" "<<badC.a<<" "<<badC.b<<" "<<badC.ai<<" "<<badC.bi<<endl;
}
'''

def main():
    group=int(sys.argv[1]);sub=int(sys.argv[2])
    [f]=list(Path("actual-quintic-parent").rglob("*.npz"))
    with np.load(f) as z:parent.prepare(z)
    [result]=list(Path("focal-retained").rglob(f"actual-local-focal-result-{group}.txt"))
    [pending]=list(Path("focal-retained").rglob(f"actual-local-unresolved-{group}.txt"))
    summary=list(map(int,result.read_text().split()));rows=sorted(tuple(map(int,l.split())) for l in pending.read_text().splitlines())
    if summary[0]!=group or summary[1]!=10400 or summary[4]!=len(rows) or summary[5]:raise ArithmeticError("invalid predecessor coverage or actual negative foot")
    if any(len(row)!=6 or row[1]%8!=group or min(row)<0 for row in rows):raise ArithmeticError("invalid focal addresses")
    selected=[q for q in rows if (q[0]+q[1]//8)%2==sub]
    Path("actual-specific-focal-rectangles.txt").write_text("".join(" ".join(map(str,a))+"\n" for a in selected))
    original=parent.whole.ten.cert.main
    # The original compiled geometry entry receives two integers (group, partition count).
    # This extra independent selector is supplied within the generated verifier itself.
    src=source().replace("int sub=atoi(argv[3]);",f"int sub={sub};")
    parent.whole.ten.cert.CPP=src;original(group,8)
if __name__=="__main__":main()
