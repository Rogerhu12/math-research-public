"""Certify the actual disk-polynomial world, both sets of localized repairs and the nonplanar Cartesian pole."""
from pathlib import Path
import sys
import numpy as np
import r940_enclose_the_actual_world_and_local_focal_repairs_of_the_eight_step_harmonic_cap_on_all_its_true_material_rectangles as cert
import r940_enclose_the_certified_half_amplitude_genuine_soft_cap_including_its_actual_flat_pole_and_reprice_all_three_gram_entries as half
import r940_differentiate_both_paths_of_the_intrinsic_killing_clock_on_the_actual_polynomial_gamma20_cap_and_follow_its_physical_world_gradient as physical

CPP=r'''
struct TJet{I v,x,y,xx,xy,yy;};
TJet cn(I c){return {c,0,0,0,0,0};}
TJet plusj(TJet a,TJet b){return {a.v+b.v,a.x+b.x,a.y+b.y,a.xx+b.xx,a.xy+b.xy,a.yy+b.yy};}
TJet scj(I c,TJet a){return {c*a.v,c*a.x,c*a.y,c*a.xx,c*a.xy,c*a.yy};}
TJet mulj(TJet a,TJet b){return {a.v*b.v,a.x*b.v+a.v*b.x,a.y*b.v+a.v*b.y,
  a.xx*b.v+2*a.x*b.x+a.v*b.xx,a.xy*b.v+a.x*b.y+a.y*b.x+a.v*b.xy,a.yy*b.v+2*a.y*b.y+a.v*b.yy};}
struct PF{I coef[4]{};int m,axis;};
vector<PF> pol;
void loadpol(){
    ifstream f("true-polynomial-coefficients.txt");int count;f>>count;if(count!=48)throw 119;
    for(int j=0;j<count;j++){
        int axis,m,k;double x,n;f>>axis>>m>>k>>x>>n;if(!f||n<=0||k<0||k>3||m<0||m>7||axis<0||axis>2)throw 120;
        if(k==0){PF p;p.m=m;p.axis=axis;pol.push_back(p);}
        if(pol.back().m!=m||pol.back().axis!=axis)throw 121;pol.back().coef[k]=I(x)/I(n);
    }
    if(pol.size()!=12)throw 122;
}
array<TJet,4> cheb(TJet v){auto t=plusj(scj(2,v),cn(-1));
    auto q=plusj(scj(2,mulj(t,t)),cn(-1));return {cn(1),t,q,plusj(scj(2,mulj(t,q)),scj(-1,t))};}
TJet sumCheb(const PF& p,const array<TJet,4>& c){
    auto r=scj(p.coef[0],c[0]);for(int i=1;i<=3;i++)r=plusj(r,scj(p.coef[i],c[i]));return r;
}
array<V,6> cartdisc(I x,I y){
    TJet X{x,1,0,0,0,0},Y{y,0,1,0,0,0};auto R=plusj(mulj(X,X),mulj(Y,Y));
    auto one=plusj(cn(1),scj(-1,R)),f=mulj(one,mulj(one,one));auto c=cheb(R);
    array<TJet,8> re{},im{};re[0]=cn(1);for(int i=1;i<8;i++){
        re[i]=plusj(mulj(X,re[i-1]),scj(-1,mulj(Y,im[i-1])));im[i]=plusj(mulj(Y,re[i-1]),mulj(X,im[i-1]));
    }
    array<TJet,3> A{scj(I(flat)*I(Smax),X),cn(I(tip)+height_mode),scj(I(flat)*I(Smax),Y)};
    for(auto &p:pol)A[p.axis]=plusj(A[p.axis],mulj(f,mulj(sumCheb(p,c),p.axis==2?im[p.m]:re[p.m])));
    array<V,6> v{};for(int i=0;i<3;i++){auto a=A[i];v[0][i]=a.v;v[1][i]=a.x;v[2][i]=a.y;v[3][i]=a.xx;v[4][i]=a.xy;v[5][i]=a.yy;}return v;
}
array<V,6> diskpol(I s,I u){
    I inv=I(1)/I(Smax);TJet t{1-s*inv,-inv,0,0,0,0},p{ s*inv,inv,0,0,0,0 };
    auto R=mulj(t,t);auto o=mulj(p,plusj(cn(1),t));auto window=mulj(o,mulj(o,o));auto c=cheb(R);
    array<TJet,8> power{};power[0]=cn(1);Pair phase[8];phase[0]=sc(I(0));
    for(int j=1;j<=7;j++){power[j]=mulj(power[j-1],t);phase[j]=sc(j*u);}
    array<V,6> A{};
    for(auto &q:pol){
        auto d=mulj(window,mulj(power[q.m],sumCheb(q,c)));auto e=phase[q.m];
        I a=q.axis==2?e.s:e.c,b=q.m*(q.axis==2?e.c:-e.s),cc=-q.m*q.m*a;
        I z[]={d.v*a,d.x*a,d.v*b,d.xx*a,d.x*b,d.v*cc};
        for(int i=0;i<6;i++)A[i][q.axis]=A[i][q.axis]+z[i];
    }
    return A;
}
bool one_cartesian_chart(const array<V,6>& W){
    V a=W[1],b=W[2];I aa=dot3(a,a),ab=dot3(a,b),bb=dot3(b,b);
    return aa.l>0&&bb.l>0&&(aa*bb-sq(ab)).l>0;
}
'''
def source():
    base=cert.CPP
    base=base.replace('array<V,6> variations(I s,I u){',CPP+'\narray<V,6> variations(I s,I u){')
    base=base.replace('for(auto &v:W)v=scalev(alpha,v);return W;',
                       'auto pp=diskpol(s,u);for(int i=0;i<6;i++)W[i]=scalev(alpha,addv(W[i],pp[i]));return W;')
    base=base.replace('if(argc!=3)throw 11;', 'loadpol();if(argc!=3)throw 11;')
    base=base.replace('if(scale==8){','if(scale==8){')
    base=base.replace('visits>1900000','visits>3400000').replace('q.a+q.b>=16','q.a+q.b>=21')
    return base

def world_source():
    more=half.EXTRA
    diam=r'''
long long dcalls=0,dlimit=0;
void diameter_piece(const P& pos,const Rem& er,Address q){
    dcalls++;I as=I(sr[q.i+1])-I(sr[q.i]),bt=2*PI/I(nu);
    I hs=as*ldexp(1.,-q.a),hu=bt*ldexp(1.,-q.b);
    I s=I(sr[q.i])+hs*I(q.ai,q.ai+1),u=bt*q.j+hu*I(q.bi,q.bi+1);
    I sc0=I(sr[q.i])+hs*I(q.ai+.5),uc=bt*q.j+hu*I(q.bi+.5);
    V X=pos[0][0];for(auto& row:pos)for(auto v:row)cover(X,v);
    X=addv(X,addv(er.a[0][0],variations(s,u)[0]));
    V xc=addv(center_eval(pos,0,0),addv(er.a[0][0],variations(sc0,uc)[0]));
    auto W=actual(pos,er,q,false);
    I uv=length_sq(xc)+I(mag(dot3(X,W[0])))+I(mag(dot3(X,W[1])));
    double hi=min(uv.h,length_sq(X).h);
    if(hi<=sq(I(10099)/2000).l||q.a+q.b>=13){
        if(q.a+q.b>=13)dlimit++;cover_radius=max(cover_radius,(2*root(I(hi))).h);return;
    }
    int dim=q.a<=q.b?0:1;Address a=q,b=q;if(dim){a.b++;b.b++;a.bi*=2;b.bi=a.bi+1;}else{a.a++;b.a++;a.ai*=2;b.ai=a.ai+1;}
    P lo,up;divideP(pos,lo,up,dim);diameter_piece(lo,er,a);diameter_piece(up,er,b);
}
'''
    more=more.replace("void material_boxes(){",diam+"\nvoid material_boxes(){").replace("cover(x,z);price_radius(z);","cover(x,z);")
    more=more.replace("auto w=actual(p,er,a,false);","diameter_piece(p,er,a);auto w=actual(p,er,a,false);")
    # A whole material square in the regular pole chart replaces the angularly singular last cells.
    more=more.replace('if(pure_plane(s)){flatpass++;return;}',r'''if(pure_plane(s)){
        I t=1-s/I(Smax);auto e=sc(u);auto W=cartdisc(t*e.c,t*e.s);array<V,5> h={W[1],W[2],W[3],W[4],W[5]};
        if(positive(h)){flatpass++;return;}
        if(depth>=18){flatleft++;return;}
        if(depth%2==0){double m=mid(s);prove_plane(I(s.l,m),u,depth+1);prove_plane(I(m,s.h),u,depth+1);}
        else{double m=mid(u);prove_plane(s,I(u.l,m),depth+1);prove_plane(s,I(m,u.h),depth+1);}return;
    }''')
    more=more.replace('if(pure)tail_first=min(tail_first,na-1+k);',r'''if(pure){
        double t=(1-s/I(Smax)).h;auto W=cartdisc(I(-t,t),I(-t,t));
        if(one_cartesian_chart(W))tail_first=min(tail_first,na-1+k);
    }''').replace('if(pure)z.n={0,-1,0};',r'''if(pure){
       I t=1-s/I(Smax);auto e=sc(u);auto ww=cartdisc(t*e.c,t*e.s);V n=cross3(ww[1],ww[2]);I g=length_sq(n);
       if(g.l>0){n=scalev(I(1)/root(g),n);for(auto &v:n)v=both(v,I(-1,1));z.n=n;}
    }''')
    body=source();pivot=body.index("int main(int argc,char**argv){");start=body.index("    string end=",pivot)
    return body[:pivot]+more+body[pivot:start]+"    material_boxes();return 0;\n}\n"

def main(part):
    [zfile]=list(Path("true-ten").rglob(physical.OUT+".npz"))
    target=Path("actual-eight");target.mkdir(exist_ok=True)
    with np.load(zfile) as z:
        x=z["world"];labs=z["physical_polynomials"];base=z["base_parent"];c=z["centers"]
        if len(labs)!=48 or len(x)!=48+len(c):raise ArithmeticError("complete world field required")
        txt="48\n"+"\n".join(" ".join([str(int(ax)),str(int(m)),str(int(b)),cert.digits(v,n)])
             for (ax,m,b,n),v in zip(labs,x[:48]))+"\n"
        Path("true-polynomial-coefficients.txt").write_text(txt)
        np.savez(target/(cert.fix.OUT+".npz"),world=np.r_[base,x[48:]],centers=np.vstack((z["base_centers"],c)))
    cert.CPP=world_source() if part==4 else source()
    cert.main(0 if part==4 else part,8)
    if part==4:
        dest=Path("true-half-physical-eight-step-soft-boxes.bin")
        if dest.stat().st_size!=337*256*4*3*2*8:raise ArithmeticError("incomplete changed material world")
        s=Path("half-world-diameter-and-actual-planar-pole.txt").read_text().split()
        print("TRUE CHANGED POLYNOMIAL WORLD AND REGULAR POLE",*s,flush=True)
if __name__=="__main__":main(int(sys.argv[1]))
