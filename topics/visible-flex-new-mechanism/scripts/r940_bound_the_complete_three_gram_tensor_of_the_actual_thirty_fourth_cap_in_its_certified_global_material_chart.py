"""Enclose both generalized metric eigenvalues over the true changed disk, including its regular polar chart."""
import sys,json
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_validate_the_covariantly_localized_complete_gamma20_world_on_its_true_signed_focal_cells_and_at_the_cartesian_pole as whole
import r940_certify_the_entire_post_repair_native_chart_with_all_local_material_fields_and_its_changed_regular_radial_curvature as registered
proof=registered.proof;F=proof.F;ar=proof.ar;span=proof.span;ev=proof.ev;ctx.prec=160

def radial(T,z):
    eta,et,ett=[ev(p,z-1) for p in T.eta]
    V=z*(2*eta).exp();w=1+2*z*et
    H,_,_=T.H.at(V)
    baseline=2*T.c.log()+T.h1*(V-1)+T.h2*(V-1)**2/2+H+2*eta
    A,Ap,_=T.A.at(z);B,Bp,_=T.B.at(z)
    b=baseline+B;delta=2*w.log()+A-B
    return b.exp(),delta,2*(2*et+2*z*ett)/w+Ap-Bp

def table(data,M=8192):
    _,_,R=whole.actualworld.old.load_world()
    # The target's radial gauge uses the actual cap length, independently of the shoulder arclength.
    [f]=list(Path("canonical").rglob(whole.ten.cert.bounds.old.OUT+".npz"))
    with np.load(f) as Z:T=whole.actualworld.native.Target(R,data["previous_radial"],float(Z["S"]))
    G=proof.Target(dict(previous_radial=data["previous_radial"],target=data["target"],polar_gauge=T.ep.coef,radial_unit_interval_knots=T.B.t),R)
    def edge(x):return [proof.outward(x,False),proof.outward(x,True)]
    with Path("all-radial-tensor-bins.txt").open("w") as out:
        out.write(str(M)+"\n")
        for i in range(M):
            z=span(F(i,M),F(i+1,M));B,d,dp=radial(G,z)
            if i<24:
                _,_,der=radial(G,span(F(0),F(i+1,M)))
                D=B*der*arb(0).union(d).exp()
            else:D=B*d.expm1()/z
            out.write(" ".join(format(v,".17g") for v in edge(B)+edge(D))+"\n")
    Q=proof.chart_coefficients(dict(poly_labels=data["polynomial_labels"],material=data["material"][:32]))
    L,_=registered.local_terms(data["regions"],data["material"][32:])
    with Path("full-radius-registered-disk-fields.txt").open("w") as f:
        f.write(str(len(Q))+" "+str(len(L))+"\n")
        for (a,m),co in Q.items():f.write(f"{a} {m} "+" ".join(format(v,".17g") for c in co for v in edge(c))+"\n")
        for row in L:f.write(" ".join(format(v,".17g") for a in row for v in edge(a))+"\n")

CPP=r'''
struct Scalar1{I v,x,y;};
Scalar1 c1(I a){return {a,0,0};}
Scalar1 a1(Scalar1 a,Scalar1 b){return {a.v+b.v,a.x+b.x,a.y+b.y};}
Scalar1 y1(I t,Scalar1 p){return {t*p.v,t*p.x,t*p.y};}
Scalar1 m1(Scalar1 a,Scalar1 b){return {a.v*b.v,a.x*b.v+a.v*b.x,a.y*b.v+a.v*b.y};}
I rdI(istream&f){double a,b;f>>a>>b;if(!f||a>b||!isfinite(a)||!isfinite(b))throw 161;return I(a,b);}
struct DPoly{int axis,m;I c[4];};struct DLocal{I x,y,a,b,c,m,n,k;};vector<DPoly> cp;vector<DLocal> cl;
struct Target2{I B,D;};vector<Target2> rt;int NM;
Target2 joinT(Target2 a,Target2 b){return {hull(a.B,b.B),hull(a.D,b.D)};}
void load_chart(){
    ifstream f("full-radius-registered-disk-fields.txt");int n,k;f>>n>>k;if(!f||n!=8||k>200||k<0)throw 162;
    for(int j=0;j<n;j++){DPoly p;f>>p.axis>>p.m;for(auto &a:p.c)a=rdI(f);cp.push_back(p);}
    for(int j=0;j<k;j++){DLocal a;for(auto p:{&a.x,&a.y,&a.a,&a.b,&a.c,&a.m,&a.n,&a.k})*p=rdI(f);cl.push_back(a);}
    ifstream h("all-radial-tensor-bins.txt");h>>NM;if(!h||NM!=8192)throw 163;rt.resize(2*NM);
    for(int j=0;j<NM;j++){rt[j+NM].B=rdI(h);rt[j+NM].D=rdI(h);}
    for(int j=NM-1;j;j--)rt[j]=joinT(rt[2*j],rt[2*j+1]);
}
Target2 radial_range(I z){
    // The complete certified degree-one chart maps the disk onto itself.
    int i=max(0,min(NM-1,(int)floor(z.l*NM)));int k=max(0,min(NM-1,(int)floor(z.h*NM)));if(i>k)throw 164;
    Target2 R=rt[NM+i];i+=NM;k+=NM+1;while(i<k){if(i%2)R=joinT(R,rt[i++]);if(k%2)R=joinT(R,rt[--k]);i/=2;k/=2;}return R;
}
array<Scalar1,2> chart1(Scalar1 X,Scalar1 Y){
    auto z=a1(m1(X,X),m1(Y,Y)),t=a1(y1(2,z),c1(-1)),o=a1(c1(1),y1(-1,z));
    auto O=m1(o,m1(o,o));auto T2=a1(y1(2,m1(t,t)),c1(-1));array<Scalar1,4>T={c1(1),t,T2,a1(y1(2,m1(t,T2)),y1(-1,t))};
    array<Scalar1,8> re{},im{};re[0]=c1(1);for(int i=1;i<8;i++){re[i]=a1(m1(X,re[i-1]),y1(-1,m1(Y,im[i-1])));im[i]=a1(m1(Y,re[i-1]),m1(X,im[i-1]));}
    array<Scalar1,2> Q{X,Y};for(auto &p:cp){auto y=c1(0);for(int j=0;j<4;j++)y=a1(y,y1(p.c[j],T[j]));Q[p.axis]=a1(Q[p.axis],m1(O,m1(y,p.axis?im[p.m]:re[p.m])));}
    for(auto &l:cl){Scalar1 x=a1(X,c1(-l.x)),y=a1(Y,c1(-l.y));auto xx=a1(y1(l.a,x),y1(l.b,y));auto yy=a1(y1(l.b,x),y1(l.c,y));
        auto g=a1(c1(1),y1(-1,a1(m1(x,xx),m1(y,yy))));if(g.v.h<=0)continue;g.v=pospart(g.v);auto g2=m1(g,g),chi=m1(g,m1(g2,g2));
        Q[0]=a1(Q[0],m1(chi,a1(y1(l.m,x),y1(l.n,y))));Q[1]=a1(Q[1],m1(chi,a1(y1(l.n,x),y1(l.k,y))));
    }return Q;
}
bool SPD(I a,I b,I c){return a.l>0&&c.l>0&&(a*c-sq(b)).l>0;}
bool indefinite(I a,I b,I c){return a.h<0||c.h<0||(a*c-sq(b)).h<0;}
int gram(V E,V Vv,Scalar1 X,Scalar1 Y,I scale,bool fail){
    auto Q=chart1(X,Y);I q[2]={Q[0].v,Q[1].v},z=sq(q[0])+sq(q[1]);auto target=radial_range(z);
    I vx[]={Q[0].x,Q[1].x},vy[]={Q[0].y,Q[1].y};I xq=vx[0]*q[0]+vx[1]*q[1],yq=vy[0]*q[0]+vy[1]*q[1];
    double aa=mid(target.B)*(mid(vx[0])*mid(vx[0])+mid(vx[1])*mid(vx[1]))+mid(target.D)*mid(xq)*mid(xq);
    double ab=mid(target.B)*(mid(vx[0])*mid(vy[0])+mid(vx[1])*mid(vy[1]))+mid(target.D)*mid(xq)*mid(yq);
    if(aa>0&&isfinite(ab/aa)){I k=I(ab/aa);Vv=subv(Vv,scalev(k,E));vy[0]=vy[0]-k*vx[0];vy[1]=vy[1]-k*vx[1];yq=vy[0]*q[0]+vy[1]*q[1];}
    I a=target.B*(sq(vx[0])+sq(vx[1]))+target.D*sq(xq),b=target.B*(vx[0]*vy[0]+vx[1]*vy[1])+target.D*xq*yq;
    I c=target.B*(sq(vy[0])+sq(vy[1]))+target.D*sq(yq);I A=length_sq(E),B=dot3(E,Vv),C=length_sq(Vv);
    I l=I(1)/scale;
    if(fail)return indefinite(A-l*a,B-l*b,C-l*c)||indefinite(scale*a-A,scale*b-B,scale*c-C);
    return SPD(A-l*a,B-l*b,C-l*c)&&SPD(scale*a-A,scale*b-B,scale*c-C);
}
int gp(const DerNet&d,const Rem&e,Address q,bool point,I scale,bool fail){
   auto W=world_jet(d,e,q,point);I as=I(sr[q.i+1])-I(sr[q.i]),ang=2*PI/I(nu),qs=ldexp(1.,-q.a),qu=ldexp(1.,-q.b);
   I s=I(sr[q.i])+as*qs*(point?I(q.ai+.5):I(q.ai,q.ai+1));
   I u=ang*(I(q.j)+qu*(point?I(q.bi+.5):I(q.bi,q.bi+1)));auto t=sc(u);I rho=1-s/I(Smax);
   return gram(W[1],W[2],{rho*t.c,-t.c/I(Smax),-rho*t.s},{rho*t.s,-t.s/I(Smax),rho*t.c},scale,fail);
}
long long ngv=0,ngok=0,ngopen=0,npolarok=0,npolaropen=0;int witness=0;Address witness_q;ofstream openG;
void gcheck(const DerNet&d,const Rem&e,Address q){
  ngv++;I scale=I(6)/5;
  if(gp(d,e,q,false,scale,false)){ngok++;return;}
  if(!witness&&gp(d,e,q,true,I(7)/6,true)){witness=1;witness_q=q;}
  if(q.a+q.b>=23||ngv>3500000){ngopen++;openG<<q.i<<" "<<q.j<<" "<<q.a<<" "<<q.b<<" "<<q.ai<<" "<<q.bi<<"\n";return;}
  int dim=q.a<=q.b?0:1;DerNet l,h;halves(d,l,h,dim);Address a=q,b=q;
  if(dim){a.b++;b.b++;a.bi*=2;b.bi=a.bi+1;}else{a.a++;b.a++;a.ai*=2;b.ai=a.ai+1;}gcheck(l,e,a);gcheck(h,e,b);
}
void gpolar(I s,I u,int depth){
   auto t=sc(u);I r=1-s/I(Smax);bool p=plain(s);int ok;
   if(p){auto x=r*t.c,y=r*t.s;auto W=composed_cart(x,y);ok=gram(W[1],W[2],{x,1,0},{y,0,1},I(6)/5,false);}
   else{auto W=polar_six(s,u);ok=gram(W[1],W[2],{r*t.c,-t.c/I(Smax),-r*t.s},{r*t.s,-t.s/I(Smax),r*t.c},I(6)/5,false);}
   if(ok){npolarok++;return;}if(depth>=22||npolarok+npolaropen>2500000){npolaropen++;openG<<s.l<<" "<<s.h<<" "<<u.l<<" "<<u.h<<"\n";return;}
   if(depth%2){auto m=mid(u);gpolar(s,I(u.l,m),depth+1);gpolar(s,I(m,u.h),depth+1);}
   else{auto m=mid(s);gpolar(I(s.l,m),u,depth+1);gpolar(I(m,s.h),u,depth+1);}
}
'''
def source():
    c=whole.source();p=c.index("int main(int argc,char**argv){");end=c.index("read_reference();if(group==8)",p)
    return c[:p]+CPP+c[p:end]+r'''
    read_reference();load_chart();
    if(group<8){
        // The point chosen by the earlier held spectrum selects a dyadic subcell centre;
        // the following evaluation itself is directed and uses no floating spectral value.
        double s0=Smax*(1-.5690625),u0=6.075721641376487;int i=int(upper_bound(sr.begin(),sr.end(),s0)-sr.begin())-1;
        double dangle=2*mid(PI)/nu;int j=int(u0/dangle);if(i>=0&&i<na-1&&j>=0&&j<nu&&j%8==group){
            int ds=9,du=9;int is=max(0,min((1<<ds)-1,int((s0-sr[i])/(sr[i+1]-sr[i])*(1<<ds))));
            int iu=max(0,min((1<<du)-1,int((u0/dangle-j)*(1<<du))));Address q{i,j,ds,du,is,iu};Rem er{};
            auto pp=patch(i,j,er);delta_table.clear();DerNet d{};d[5]=pp;for(int k=0;k<5;k++)d[k]=deri(pp,ords[k][0],ords[k][1]);
            auto l=restrict_dyadic(d,q);if(gp(l,er,q,true,I(7)/6,true)){witness=1;witness_q=q;}
        }
    }openG.open("whole-three-gram-open-"+to_string(group)+".txt");openG<<setprecision(17);
    if(group==8){for(int j=0;j<nu;j++)for(int k=0;k<12;k++){
        I s=I(sr.back())+(I(Smax)-I(sr.back()))*I(k,k+1)/12;I u=2*PI/I(nu)*I(j,j+1);gpolar(s,u,0);}}
    else{for(int i=0;i<na-1;i++)for(int j=group;j<nu;j+=8){
         Rem e{};auto p=patch(i,j,e);delta_table.clear();DerNet d{};d[5]=p;for(int k=0;k<5;k++)d[k]=deri(p,ords[k][0],ords[k][1]);
         gcheck(d,e,{i,j,0,0,0,0});}}
    ofstream receipt_out("whole-three-gram-result-"+to_string(group)+".txt");
    for(ostream *o:{(ostream*)&receipt_out,(ostream*)&cout})*o<<"TRUE COMPLETE DISK GRAM AT THE FIXED CERTIFIED REGISTRATION "<<group<<" "<<ngv<<" "<<ngok<<" "<<ngopen<<" "<<npolarok<<" "<<npolaropen<<" "<<witness<<" "<<witness_q.i<<" "<<witness_q.j<<" "<<witness_q.a<<" "<<witness_q.b<<" "<<witness_q.ai<<" "<<witness_q.bi<<endl;
}
'''
def main():
    [f]=list(Path("latest-cell-ray").rglob(whole.actualworld.OUT+".npz"))
    with np.load(f) as z:whole.prepare(z);table(z)
    whole.ten.cert.CPP=source();whole.ten.cert.main(int(sys.argv[1]),8)
if __name__=="__main__":main()
