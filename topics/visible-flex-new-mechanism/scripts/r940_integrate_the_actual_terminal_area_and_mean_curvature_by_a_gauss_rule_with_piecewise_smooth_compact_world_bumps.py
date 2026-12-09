"""Directed tensor quadrature of the actual area and signed total mean
curvature on the physically changed terminal torus. Retain a genuine
second-derivative error bound on cells containing bump support boundaries."""
from pathlib import Path
import json,subprocess
import numpy as np
import spline
from directed_hodge import SOURCE as BASIC
PRE=BASIC[BASIC.index('struct Net'):BASIC.index('JetVector series')]
GAUSS=BASIC[BASIC.index('I nodes[4]'):BASIC.index('Measure gauss(')]
CPP=r'''
namespace full_integrals {
struct Bump{int kind;V c,u,d;I r,a;};vector<Bump> bumps;
using JJ=J<4>;using JV=array<JJ,3>;using A6=array<JV,6>;
JV plusv(JV a,JV b){for(int j=0;j<3;j++)a[j]=a[j]+b[j];return a;}
JV minusv(JV a,JV b){for(int j=0;j<3;j++)a[j]=a[j]-b[j];return a;}
JV mulv(JJ a,JV b){for(int j=0;j<3;j++)b[j]=a*b[j];return b;}
JJ dotv(JV a,JV b){JJ s;for(int j=0;j<3;j++)s=s+a[j]*b[j];return s;}
JJ normv(JV a){JJ s;for(int j=0;j<3;j++)s=s+square(a[j]);return s;}
JV crv(JV a,JV b){JV c;for(int i=0;i<3;i++)c[i]=a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3];return c;}
JV constv(V a){JV x;for(int j=0;j<3;j++)x[j]=JJ(a[j]);return x;}
JV series4(Net n,int dir){
 JV z{};int degree=dir?n.dv:n.du,fac=1;
 for(int k=0;k<=min(4,degree);k++){if(k)fac*=k;V b=n.range();for(int j=0;j<3;j++)z[j].a[k]=b[j]/I(fac);if(k<min(4,degree))n=n.derivative(dir);}
 return z;
}
vector<int> active(const Net& p){V X=p.range();vector<int> act;for(int n=0;n<int(bumps.size());n++)if(length_sq(subv(X,bumps[n].c)).l<=sq(bumps[n].r).h)act.push_back(n);return act;}
array<JJ,2> series_integrands(const A6&x,const vector<int>&act,bool&edge){
 A6 w=x;int ord[][2]={{1,1},{1,2},{2,2}};
 for(int id:act){
  const Bump &q=bumps[id];JV dx=minusv(x[0],constv(q.c)),u=constv(q.u);I rr=sq(q.r);
  JJ e=JJ(I(1))-(I(1)/rr)*normv(dx);if(e.a[0].h<=0)continue;
  bool cut=e.a[0].l<0;if(cut){edge=true;e.a[0].l=0;}
  JJ e2=square(e),e3=e2*e,e4=square(e2),g=dotv(dx,u);JV du=u;I hc=0;
  if(q.kind){du=mulv((I(1)/q.r)*g,u);g=(I(1)/(2*q.r))*square(g);hc=I(1)/q.r;}
  array<JJ,6> scalar{};JJ px[3],gx[3],ux[3];
  for(int j=1;j<=2;j++){px[j]=dotv(dx,x[j]);gx[j]=dotv(du,x[j]);ux[j]=dotv(u,x[j]);scalar[j]=e4*gx[j]-(I(8)/rr)*e3*g*px[j];}
  for(int k=0;k<3;k++){int i=ord[k][0],j=ord[k][1];JJ base=e4*dotv(du,x[k+3])-(I(8)/rr)*e3*g*dotv(dx,x[k+3]);
   scalar[k+3]=base+(I(48)/sq(rr))*e2*g*px[i]*px[j]-(I(8)/rr)*e3*(g*dotv(x[i],x[j])+px[i]*gx[j]+px[j]*gx[i])+hc*e4*ux[i]*ux[j];}
  for(int k=1;k<6;k++){if(cut)for(I&h:scalar[k].a)h=hull(I(0),h);
   for(int j=0;j<3;j++)w[k][j]=w[k][j]+(q.a*q.d[j])*scalar[k];}
 }
 JV nrm=crv(w[1],w[2]);JJ det=normv(nrm);JV b=plusv(mulv(normv(w[2]),w[3]),mulv(normv(w[1]),w[5]));
 b=minusv(b,mulv(I(2)*dotv(w[1],w[2]),w[4]));return {rad(det),I(.5)*(dotv(nrm,b)/det)};
}
array<I,2> nodal(array<V,6>x,const vector<int>&act){
 array<V,6>w=x;int ord[][2]={{1,1},{1,2},{2,2}};
 for(int id:act){const Bump&q=bumps[id];V dx=subv(x[0],q.c),u=q.u;I rr=sq(q.r),e=1-length_sq(dx)/rr;
  if(e.h<=0)continue;e.l=max(0.,e.l);I e2=sq(e),e3=e2*e,e4=sq(e2),g=dot3(dx,u),hc=0;V du=u;
  if(q.kind){du=scalev(g/q.r,u);g=sq(g)/(2*q.r);hc=I(1)/q.r;}
  I px[3],gx[3],ux[3],b[6];for(int j=1;j<=2;j++){px[j]=dot3(dx,x[j]);gx[j]=dot3(du,x[j]);ux[j]=dot3(u,x[j]);b[j]=e4*gx[j]-8*e3*g*px[j]/rr;}
  for(int k=0;k<3;k++){int i=ord[k][0],j=ord[k][1];b[k+3]=e4*dot3(du,x[k+3])-8*e3*g*dot3(dx,x[k+3])/rr
   +48*e2*g*px[i]*px[j]/sq(rr)-8*e3*(g*dot3(x[i],x[j])+px[i]*gx[j]+px[j]*gx[i])/rr+hc*e4*ux[i]*ux[j];}
  for(int k=1;k<6;k++)w[k]=addv(w[k],scalev(q.a*b[k],q.d));
 }
 V nrm=cross3(w[1],w[2]);I D=length_sq(nrm);V h=addv(scalev(length_sq(w[2]),w[3]),scalev(length_sq(w[1]),w[5]));
 h=subv(h,scalev(2*dot3(w[1],w[2]),w[4]));return {root(D),dot3(nrm,h)/(2*D)};
}
long long visited=0,accepted=0,crossing=0,coarse=0;double tolA,tolM;
array<I,2> integrate(P p,int lev,int&budget){
 visited++;budget--;Net n0(p),x=n0.derivative(0),y=n0.derivative(1);
 array<Net,6> ns={n0,x,y,x.derivative(0),x.derivative(1),y.derivative(1)};
 auto act=active(n0);int split=lev%2;
 try{
    double err[2][2]{};bool cut=false;array<array<JJ,2>,2> js;
    for(int a=0;a<2;a++){A6 f;for(int q=0;q<6;q++)f[q]=series4(ns[q],a);js[a]=series_integrands(f,act,cut);}
    // The rule is exact through cubic order (in fact order seven).
    // Taylor of order 3 at 1/2 gives remainder bounded by |f^[4]|/16
    // at either a node or an integration point. Both positive measures
    // have fourth moment 1/80, so their difference costs 1/40, not 1/8.
    // Across a support seam use a first-order expansion and second moment
    // 1/12 of each measure; its weak second derivative is bounded a.e.
    for(int a=0;a<2;a++)for(int q=0;q<2;q++){
       int o=cut?2:4;I scale=cut?I(1)/6:I(1)/40;
       err[a][q]=(scale*I(mag(js[a][q].a[o]))).h;}
    double ratios[2];for(int a=0;a<2;a++)ratios[a]=max(err[a][0]/tolA,err[a][1]/tolM);
    split=ratios[0]>ratios[1]?0:1;double weight=ldexp(1./double(n*m),-lev);
    bool narrow=err[0][0]+err[1][0]<tolA*weight&&err[0][1]+err[1][1]<tolM*weight;
    if(narrow||lev>=17||budget<=0){
        array<Values,6> av;for(int j=0;j<6;j++)av[j]=at_nodes(ns[j]);array<I,2>s{};
        for(int i=0;i<4;i++)for(int j=0;j<4;j++){array<V,6>b;for(int k=0;k<6;k++)b[k]=av[k][i][j];
         auto v=nodal(b,act);for(int k=0;k<2;k++)s[k]=s[k]+weights[i]*weights[j]*v[k];}
        for(int k=0;k<2;k++){I e=I(err[0][k])+I(err[1][k]);I raw=js[0][k].a[0];
          s[k]=both(s[k]+I(-e.h,e.h),raw);}
        crossing+=cut;coarse+=!narrow;accepted++;return s;
    }
 }catch(int ex){if(ex!=1||lev>=23)throw;}
 P l,h;divideP(p,l,h,split);auto lo=integrate(l,lev+1,budget),hi=integrate(h,lev+1,budget);
 return {lo[0]+hi[0],lo[1]+hi[1]};
}
int run(){
 setup();gauss_setup();ifstream in("terminal-world-bumps.txt");int k;in>>k;
 for(int i=0;i<k;i++){Bump q;double f;in>>q.kind;for(V*v:{&q.c,&q.u,&q.d})for(I&x:*v){in>>f;x=f;}
 in>>f;q.r=f;in>>f;q.a=f;bumps.push_back(q);}
 if(!in)return 5;auto X=loadphase(0);I area=0,mean=0;tolA=.001;tolM=.075;
 ofstream out("world/terminal-full-physical-gauss-energy-integrals.txt");out<<setprecision(17);cout<<setprecision(17);
 for(int i=0;i<int(X.size());i++){int budget=800;auto z=integrate(X[i],0,budget);area=area+z[0];mean=mean+z[1];
 if(i%500==499)cout<<"true-terminal-integration-progress "<<i+1<<" "<<visited<<" "<<coarse<<endl;}
 out<<area.l<<" "<<area.h<<" "<<mean.l<<" "<<mean.h<<" "<<visited<<" "<<accepted<<" "<<crossing<<" "<<coarse<<"\n";
 cout<<"new-total-physical-signed-curvature-and-area "<<area.l<<" "<<area.h<<" "<<mean.l<<" "<<mean.h<<" "<<visited<<" "<<accepted<<" "<<crossing<<" "<<coarse<<endl;return 0;}
}
int main(){return full_integrals::run();}
'''
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    q=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    k=np.load(p/'actual_world_endpoint_strains_curvature_pressure_and_the_registered_endpoint_mean.npz')
    v=np.load(p/'true_area_preserving_parallel_torus_schedule_and_one_positive_common_density.npz')
    K=q['controls'];D=int(q['denominator']);c=v['reference_controls'][-1];fmt=lambda x:format(float(x),'.17g')
    if D&(D-1) or abs(K[-1]).max()>=2**52:raise ArithmeticError('exact dyadic physical coordinates')
    lines=[str(np.count_nonzero(c))]
    for i in np.flatnonzero(c):lines.append(' '.join([str(int(k['kind'][i])),*map(fmt,k['center'][i]),*map(fmt,k['axis'][i]),*map(fmt,k['direction'][i]),fmt(k['width'][i]),fmt(c[i])]))
    Path('terminal-world-bumps.txt').write_text('\n'.join(lines)+'\n');(K[-1].astype(float)/D).tofile(o/'world-time-spline-sites.bin')
    base=spline.CPP.split('int main(int argc,char**argv){')[0].replace('constexpr int n=81,m=73;',f'constexpr int n={K.shape[1]},m={K.shape[2]};')
    lib=CPP.replace('namespace full_integrals {','namespace full_integrals {\n'+PRE+GAUSS)
    Path('gauss-terminal.cpp').write_text(base+lib)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','gauss-terminal.cpp','-o','gauss-terminal'],check=True)
    subprocess.run(['./gauss-terminal'],check=True);(o/'world-time-spline-sites.bin').unlink()
if __name__=='__main__':main()
