"""Validate the actual local-affine response on the complete disk using root Bernstein derivatives and exact saved world fields."""
from pathlib import Path
import json,sys
import numpy as np
import r940_certify_the_current_changed_polynomial_world_both_focal_signs_and_its_nonplanar_regular_cartesian_pole as ten
import r940_refine_only_the_current_polynomial_cap_focal_boxes_by_restricting_the_original_derivative_control_nets_before_deep_subdivision as stable
import r940_price_a_true_six_jet_ray_on_every_canonical_material_cell_and_repair_the_actual_twenty_seventh_cap_before_further_metric_steps as actualworld

LOCAL=r'''
struct LocalMask{
    I x,y,C[2][2],A[3][3],o[3],center[3],reach;
};
vector<LocalMask> maskBank;vector<PF> refPol;vector<FootTerm> refFoot;
void read_reference(){
    ifstream pf("true-reference-polynomial.txt");int count;pf>>count;if(count!=48)throw 151;
    for(int i=0;i<count;i++){int ax,m,k;double x,n;pf>>ax>>m>>k>>x>>n;if(k<0||k>3)throw 152;if(k==0){PF f;f.axis=ax;f.m=m;refPol.push_back(f);}
        if(!pf||refPol.back().axis!=ax||refPol.back().m!=m||n<=0)throw 152;refPol.back().coef[k]=I(x)/I(n);}
    if(refPol.size()!=pol.size())throw 153;
    ifstream ff("true-reference-physical-foot-weights.txt");int nf;ff>>nf;if((size_t)nf!=foot_modes.size())throw 154;
    refFoot=foot_modes;for(auto& f:refFoot)ff>>f.weight;if(!ff)throw 155;
    ifstream mo("true-affine-physical-material-groups.txt");int ng;mo>>ng;if(ng<=0||ng>70)throw 156;
    for(int g=0;g<ng;g++){double x,y,c[2][2],middle[3],mat[4][3][3],off[4][3],w[4];
        mo>>x>>y;for(auto&r:c)for(double &a:r)mo>>a;for(double&a:middle)mo>>a;
        for(auto& h:mat)for(auto&r:h)for(double&a:r)mo>>a;
        for(auto&r:off)for(double&a:r)mo>>a;for(double&a:w)mo>>a;if(!mo||c[1][0]!=c[0][1])throw 157;
        I disc=sq(I(c[0][0])-I(c[1][1]))+4*sq(I(c[0][1]));
        I diff=disc.l>0?root(disc):(disc.h>0?I(0,root(I(disc.h)).h):I(0));
        I lamlo=(I(c[0][0])+I(c[1][1])-diff)/2;
        // A circular source is allowed; avoid needing sqrt of an interval touching zero.
        if(!(lamlo.l>0))throw 158;
        I rad=I(1)/root(lamlo);
        for(int sx:{-1,1})for(int sy:{-1,1}){LocalMask b{};int sg[3]={sx,1,sy};b.x=I(sx)*x;b.y=I(sy)*y;b.reach=rad;
            b.C[0][0]=I(c[0][0]);b.C[1][1]=I(c[1][1]);b.C[0][1]=b.C[1][0]=I(sx*sy)*I(c[0][1]);
            for(int i=0;i<3;i++){b.center[i]=I(sg[i])*I(middle[i]);for(int m=0;m<4;m++){
                I fac=I(w[m])/4;b.o[i]=b.o[i]+fac*I(sg[i])*I(off[m][i]);
                for(int j=0;j<3;j++)b.A[i][j]=b.A[i][j]+fac*I(sg[i]*sg[j])*I(mat[m][i][j]);}}
            maskBank.push_back(b);
        }
    }
}
array<V,6> affine_cut(const array<V,6>& current,const array<V,6>& ref,TJet X,TJet Y){
    array<V,6> ans=current;
    for(auto &b:maskBank){
        I xx=X.v-b.x,yy=Y.v-b.y;if(xx.l>b.reach.h||xx.h< -b.reach.h||yy.l>b.reach.h||yy.h< -b.reach.h)continue;
        TJet x=plusj(X,cn(-b.x)),y=plusj(Y,cn(-b.y));
        TJet z=plusj(cn(1),scj(-1,plusj(plusj(scj(b.C[0][0],mulj(x,x)),scj(2*b.C[0][1],mulj(x,y))),scj(b.C[1][1],mulj(y,y)))));
        if(z.v.h<=0)continue;z.v=pospart(z.v);TJet z2=mulj(z,z),chi=mulj(mulj(z2,z2),z);
        for(int i=0;i<3;i++){TJet L=cn(b.o[i]);for(int j=0;j<3;j++){
           TJet t{ref[0][j]-b.center[j],ref[1][j],ref[2][j],ref[3][j],ref[4][j],ref[5][j]};
           L=plusj(L,scj(b.A[i][j],t));}
           auto m=mulj(chi,L);I u[]={m.v,m.x,m.y,m.xx,m.xy,m.yy};for(int a=0;a<6;a++)ans[a][i]=ans[a][i]+u[a];
        }
    }return ans;
}
void switchref(){pol.swap(refPol);foot_modes.swap(refFoot);}
array<V,6> addjets(array<V,6> a,const array<V,6>&b){for(int k=0;k<6;k++)a[k]=addv(a[k],b[k]);return a;}
array<V,6> composed(const array<V,6>&canonical,I s,I u){
   auto normal=addjets(canonical,variations(s,u));auto e=sc(u);TJet r={1-s/I(Smax),-I(1)/I(Smax),0,0,0,0};
   TJet X=mulj(r,TJet{e.c,0,-e.s,0,0,-e.c}),Y=mulj(r,TJet{e.s,0,e.c,0,0,-e.s});
   bool needed=false;for(auto&b:maskBank){I dx=X.v-b.x,dy=Y.v-b.y;
      if(dx.l<=b.reach.h&&dx.h>= -b.reach.h&&dy.l<=b.reach.h&&dy.h>= -b.reach.h){needed=true;break;}}
   if(!needed)return normal;
   switchref();auto ref=addjets(canonical,variations(s,u));switchref();return affine_cut(normal,ref,X,Y);
}
array<V,6> composed_cart(I x,I y){auto W=cartdisc(x,y);switchref();auto R=cartdisc(x,y);switchref();
   return affine_cut(W,R,TJet{x,1,0,0,0,0},TJet{y,0,1,0,0,0});}
'''
ENC=r'''
array<V,6> world_jet(const DerNet&d,const Rem&er,Address q,bool point){
   array<V,5> w{};close_edge(w,er,q,point);I as=I(sr[q.i+1])-I(sr[q.i]),ang=2*PI/I(nu);
   I qs=ldexp(1.,-q.a),qu=ldexp(1.,-q.b),s=I(sr[q.i])+as*qs*(point?I(q.ai+.5):I(q.ai,q.ai+1));
   I u=ang*(I(q.j)+qu*(point?I(q.bi+.5):I(q.bi,q.bi+1)));array<V,6> raw{};
   for(int i=0;i<6;i++){V b=d[i][0][0];if(point)b=center_eval(d[i],0,0);else for(auto&row:d[i])for(auto&v:row)cover(b,v);
       if(i==5){raw[0]=addv(b,er.a[0][0]);continue;}
       int a=ords[i][0],z=ords[i][1];raw[i+1]=scalev(I(1)/(ipow(as,a)*ipow(ang,z)),addv(b,scalev(I(1)/(ipow(qs,a)*ipow(qu,z)),w[i])));
   }
   return composed(raw,s,u);
}
array<V,5> enclosure(const DerNet&d,const Rem&er,Address q,bool point){
   auto full=world_jet(d,er,q,point);I as=I(sr[q.i+1])-I(sr[q.i]),ang=2*PI/I(nu);array<V,5> w{};
   for(int i=0;i<5;i++)w[i]=scalev(ipow(as,ords[i][0])*ipow(ang,ords[i][1]),full[i+1]);return w;
}
'''
GEOM=r'''
long long polar_ok=0,polar_left=0,diameter_branches=0;double full_diameter=0;int negative_polar=0;
ofstream polar_todo;
void save_box(ostream&f,const array<V,6>&a,V n){
   for(auto v:{a[0],n,a[1],a[2]})for(auto x:v){double d[2]={nextafter(x.l,-INFINITY),nextafter(x.h,INFINITY)};f.write((char*)d,sizeof(d));}
}
V normal3(V a,V b){V n=cross3(a,b);I d=length_sq(n);if(d.l<=0)return {I(-1,1),I(-1,1),I(-1,1)};
   n=scalev(I(1)/root(d),n);for(auto&v:n)v=both(v,I(-1,1));return n;
}
bool plain(I s){
   I t=s/I(Smax);if(t.l<=(I(.45)+I(.38)).h)return false;
   for(auto &q:base_modes)if(q.weight!=0&&t.l<=(I(q.s)+I(q.h)).h)return false;
   for(auto *v:{&foot_modes,&refFoot})for(auto&q:*v)if(q.weight!=0&&s.l<=(I(q.s)+I(q.rs)).h)return false;
   return true;
}
array<V,6> polar_six(I s,I u){
   auto e=sc(u);I rho=I(flat)*(I(Smax)-s);array<V,6> raw={V{rho*e.c,I(tip),rho*e.s},V{-I(flat)*e.c,0,-I(flat)*e.s},V{-rho*e.s,0,rho*e.c},V{},V{I(flat)*e.s,0,-I(flat)*e.c},V{-rho*e.c,0,-rho*e.s}};
   return composed(raw,s,u);
}
void price_polar(I s,I u,int d){
   auto W=polar_six(s,u);if(plain(s)){I t=1-s/I(Smax);auto e=sc(u);W=composed_cart(t*e.c,t*e.s);}
   array<V,5>a={W[1],W[2],W[3],W[4],W[5]};I D=length_sq(W[0]);
   if(positive(a)&&D.h<sq(I(100999)/20000).l){polar_ok++;full_diameter=max(full_diameter,(2*root(I(D.h))).h);return;}
   if(d>=8){auto M=polar_six(I(mid(s)),I(mid(u)));if(plain(I(mid(s)))){auto e=sc(I(mid(u)));I p=1-I(mid(s))/I(Smax);M=composed_cart(p*e.c,p*e.s);}
      array<V,5> z={M[1],M[2],M[3],M[4],M[5]};if(bad(z)){negative_polar++;polar_todo<<"witness "<<s.l<<" "<<s.h<<" "<<u.l<<" "<<u.h<<"\n";return;}}
   if(d>=23||polar_ok+polar_left>3500000){polar_left++;polar_todo<<"open "<<s.l<<" "<<s.h<<" "<<u.l<<" "<<u.h<<"\n";return;}
   if(d%2){double m=mid(u);price_polar(s,I(u.l,m),d+1);price_polar(s,I(m,u.h),d+1);}
   else{double m=mid(s);price_polar(I(s.l,m),u,d+1);price_polar(I(m,s.h),u,d+1);}
}
void price_diameter(const DerNet&d,const Rem&er,Address q){
   diameter_branches++;auto W=world_jet(d,er,q,false),C=world_jet(d,er,q,true);I hs=(I(sr[q.i+1])-I(sr[q.i]))*ldexp(1.,-q.a),hu=(2*PI/I(nu))*ldexp(1.,-q.b);
   I upper=length_sq(C[0])+I(mag(dot3(W[0],W[1])))*hs+I(mag(dot3(W[0],W[2])))*hu;
   double D=min(upper.h,length_sq(W[0]).h);
   if(D<=sq(I(100999)/20000).l||q.a+q.b>=15){full_diameter=max(full_diameter,(2*root(I(D))).h);return;}
   int dim=q.a<=q.b?0:1;DerNet L,H;halves(d,L,H,dim);Address a=q,b=q;
   if(dim){a.b++;b.b++;a.bi*=2;b.bi=a.bi+1;}else{a.a++;b.a++;a.ai*=2;b.ai=a.ai+1;}
   price_diameter(L,er,a);price_diameter(H,er,b);
}
void all_boxes(){
   ofstream box("true-local-affine-changed-world-soft-boxes.bin",ios::binary);polar_todo.open("actual-local-polar-undecided.txt");
   for(int i=0;i<na-1;i++)for(int j=0;j<nu;j++){Rem er{};auto p=patch(i,j,er);delta_table.clear();DerNet d{};d[5]=p;
      for(int k=0;k<5;k++)d[k]=deri(p,ords[k][0],ords[k][1]);Address q{i,j,0,0,0,0};auto W=world_jet(d,er,q,false);
      save_box(box,W,normal3(W[2],W[1]));price_diameter(d,er,q);
   }
   int first=337;for(int k=0;k<12;k++){
       I s=I(sr.back())+(I(Smax)-I(sr.back()))*I(k,k+1)/12;
       if(plain(s)){double t=(1-s/I(Smax)).h;auto W=composed_cart(I(-t,t),I(-t,t));if(one_cartesian_chart(W))first=min(first,na-1+k);}
       for(int j=0;j<nu;j++){I u=2*PI/I(nu)*I(j,j+1);auto W=polar_six(s,u);V n=normal3(W[2],W[1]);
          if(plain(s)){I r=1-s/I(Smax);auto e=sc(u);auto C=composed_cart(r*e.c,r*e.s);n=normal3(C[1],C[2]);}
          save_box(box,W,n);price_polar(s,u,0);
       }
   }
   cout<<"LOCAL AFFINE COMPLETE DIAMETER BOXES AND REGULAR POLE "<<setprecision(17)<<full_diameter<<" "<<first<<" "<<polar_ok<<" "<<polar_left<<" "<<negative_polar<<" "<<diameter_branches<<endl;
   ofstream d("actual-local-world-polar-diameter-and-pair-data.txt");d<<setprecision(17)<<full_diameter<<" "<<first<<" "<<polar_ok<<" "<<polar_left<<" "<<negative_polar<<" "<<diameter_branches<<"\n";
}
'''

def prepare(data):
    cert=ten.cert;x=data["world"];R=data["reference_world"];base=data["base_parent"];p=data["centers"];C=data["base_centers"]
    sec=data["second_only_centers"];regions=json.loads(str(data["world_affine_fields"]));lab=data["polynomial_labels"];v=48+len(p);g=4*len(regions)
    if not(len(lab)==48 and len(R)==v and len(x)==v+g+len(sec)):raise ValueError("incomplete actual local world")
    def poly(q):return "48\n"+"\n".join(" ".join((str(int(ax)),str(int(m)),str(int(k)),cert.digits(a,n))) for (ax,m,k,n),a in zip(lab,q[:48]))+"\n"
    Path("true-polynomial-coefficients.txt").write_text(poly(x));Path("true-reference-polynomial.txt").write_text(poly(R))
    ctr=np.vstack((C,p,sec));coef=np.r_[base,x[48:v],x[v+g:]];refcoef=np.r_[base[len(base)-len(C):],R[48:v],np.zeros(len(sec))]
    if len(refcoef)!=len(ctr):raise ArithmeticError("reference foot mismatch")
    ww=[]
    for row,a in zip(ctr,refcoef):
        u=row[1];seen=[]
        for sg,k in ((1,0),(-1,0),(-1,1),(1,1)):
            theta=sg*u+k*np.pi
            if any(abs(cert.fix.wrapped(theta-t))<1.e-9 for t in seen):continue
            seen.append(theta);ww.append(a)
    Path("true-reference-physical-foot-weights.txt").write_text(str(len(ww))+"\n"+cert.digits(*ww)+"\n")
    L=[str(len(regions))]
    for i,(point,cm,center,mm,off) in enumerate(regions):
        L.append(cert.digits(*np.r_[point,np.ravel(cm),center,np.ravel(mm),np.ravel(off),x[v+4*i:v+4*i+4]]))
    Path("true-affine-physical-material-groups.txt").write_text("\n".join(L)+"\n")
    D=Path("actual-eight");D.mkdir(exist_ok=True);np.savez(D/(cert.fix.OUT+".npz"),world=coef,centers=ctr)
def source():
    t=ten.source();pivot=t.index("int main(int argc,char**argv){");end=t.index("    string end=",pivot)
    h=stable.CPP.replace("array<P,5> DerNet","array<P,6> DerNet").replace("k<5;k++)divideP","k<6;k++)divideP")
    i=h.index("array<V,5> enclosure(");j=h.index("void price_d(",i);h=h[:i]+ENC+h[j:]
    h=h.replace("stepsC>=2300000","stepsC>=3200000")
    body=t[pivot:end]+r'''
    read_reference();if(group==8){all_boxes();return 0;}string groupstr=to_string(group);remC.open("actual-local-unresolved-"+groupstr+".txt");probes.open("actual-local-probes-"+groupstr+".txt");
    int nx=0;ifstream hot("actual-focal-priority.txt");int hs,hu;vector<pair<int,int>> seq;
    while(hot>>hs>>hu)if(hu%8==group&&hs>=0&&hs<na-1)seq.emplace_back(hs,hu);
    for(int i=0;i<na-1;i++)for(int j=group;j<nu;j+=8)seq.emplace_back(i,j);
    vector<char> seen(na*nu);
    for(auto ij:seq){if(failedC)break;int i=ij.first,j=ij.second;if(seen[i*nu+j])continue;seen[i*nu+j]=1;
        Rem er{};auto p=patch(i,j,er);delta_table.clear();DerNet d{};d[5]=p;
        for(int k=0;k<5;k++)d[k]=deri(p,ords[k][0],ords[k][1]);price_d(d,er,{i,j,0,0,0,0});nx++;}
    cout<<"ACTUAL LOCAL COMPOSED WORLD CERTIFICATE "<<group<<" "<<nx<<" "<<stepsC<<" "<<okC<<" "<<leftC<<" "<<failedC<<" "<<signC<<" "<<badC.i<<" "<<badC.j<<" "<<badC.a<<" "<<badC.b<<" "<<badC.ai<<" "<<badC.bi<<endl;
    ofstream out("actual-local-focal-result-"+groupstr+".txt");out<<group<<" "<<nx<<" "<<stepsC<<" "<<okC<<" "<<leftC<<" "<<failedC<<" "<<signC<<" "<<badC.i<<" "<<badC.j<<" "<<badC.a<<" "<<badC.b<<" "<<badC.ai<<" "<<badC.bi<<"\n";
}
'''
    return t[:pivot]+LOCAL+h+GEOM+body
def main():
    [f]=list(Path("latest-cell-ray").rglob(actualworld.OUT+".npz"));[j]=list(Path("latest-cell-ray").rglob(actualworld.OUT+".json"))
    [oldc]=list(Path("canonical").rglob(ten.cert.bounds.old.OUT+".npz"));rep=json.loads(j.read_text());hot=[]
    with np.load(f) as z,np.load(oldc) as ca:
        prepare(z);s=ca["s"]
        for v in rep["final_feet"]:
            i=np.searchsorted(s,v[0])-1
            for a in range(max(0,i-2),min(len(s)-1,i+3)):
                for sg,off in ((1,0),(-1,0),(-1,np.pi),(1,np.pi)):
                    jj=int((off+sg*v[1])%(2*np.pi)*256/(2*np.pi))
                    for b in range(jj-2,jj+3):hot.append((a,b%256))
    Path("actual-focal-priority.txt").write_text("".join(f"{a} {b}\n" for a,b in sorted(set(hot))))
    ten.cert.CPP=source();ten.cert.main(int(sys.argv[1]),8)
if __name__=="__main__":main()
