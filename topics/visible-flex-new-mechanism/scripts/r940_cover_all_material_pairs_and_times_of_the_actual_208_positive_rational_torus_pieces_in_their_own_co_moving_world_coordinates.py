"""Verify separated, nonstationary, and local material pairs throughout the
actual positive rational time pieces. Save dyadic addresses wherever the
tree still cannot decide. The local Schur test uses complete focal coverage
as a separate hypothesis; the remaining tests are unconditional."""
from pathlib import Path
import json,subprocess
import numpy as np
from flint import arb,ctx
import pairs
from real_rational_slabs import prepare,source
CPP=r'''
SpatialBounds realbounds(const P&A,const P&B,const Coord&c){
 auto e=weightjets(c);I u(c.lo,c.hi);I wl=I(c.lo)*(1+e[0])/(1+I(c.lo)*e[0]),wh=I(c.hi)*(1+e[0])/(1+I(c.hi)*e[0]);
 if(c.lo==0)wl=0;if(c.hi==1)wh=1;
 I w(max(0.,wl.l),min(1.,wh.h));I den=1+u*e[0],g=(u*(1-u))/sq(den);
 I dx=g*e[1]/I(double(1LL<<c.a)),dy=g*e[2]/I(double(1LL<<c.b));SpatialBounds z;V delta;
 for(int i=0;i<6;i++)for(int j=0;j<6;j++){
   V d=subv(B[i][j],A[i][j]),p=addv(A[i][j],scalev(w,d));
   if(i||j){cover(z.x,p);cover(delta,d);}else {z.x=p;delta=d;}
   if(i<5){V aa=scalev(5,subv(A[i+1][j],A[i][j])),bb=scalev(5,subv(B[i+1][j],B[i][j])),v=addv(aa,scalev(w,subv(bb,aa)));
    if(i||j)cover(z.u,v);else z.u=v;}
   if(j<5){V aa=scalev(5,subv(A[i][j+1],A[i][j])),bb=scalev(5,subv(B[i][j+1],B[i][j])),v=addv(aa,scalev(w,subv(bb,aa)));
    if(i||j)cover(z.v,v);else z.v=v;}
 }
 z.u=addv(z.u,scalev(dx,delta));z.v=addv(z.v,scalev(dy,delta));return z;
}
double signed_radius_min;long long schur;
bool near_schur(const Block&A,const Block&B){
 auto [i,w]=shortest(A.i,A.ni,B.i,B.ni,n);auto [j,h]=shortest(A.j,A.nj,B.j,B.nj,m);if(w>16||h>16)return false;
 int k=0,l=0;while(2*(1<<k)<=w)k++;while(2*(1<<l)<=h)l++;
 UV a=tab[k][l][i*m+j];for(int u:{i,wrap(i+w-(1<<k),n)})for(int v:{j,wrap(j+h-(1<<l),m)})a=uvunion(a,tab[k][l][u*m+v]);
 I l2=I(w*w)*length_sq(a[0])+I(h*h)*length_sq(a[1])+I(2*w*h)*I(mag(dot3(a[0],a[1])));
 return l2.h<sq(I(314159)/I(100000)*I(signed_radius_min)).l;
}
struct RPatch{P a,b;Coord c;};
void divr(const RPatch&z,RPatch&l,RPatch&h,int dim){
 l.c=h.c=z.c;if(dim==2){l.a=h.a=z.a;l.b=h.b=z.b;l.c.hi=h.c.lo=.5*(z.c.lo+z.c.hi);return;}
 divideP(z.a,l.a,h.a,dim);divideP(z.b,l.b,h.b,dim);
 if(dim==0){l.c.a++;h.c.a++;l.c.ia*=2;h.c.ia=2*h.c.ia+1;}else{l.c.b++;h.c.b++;l.c.ib*=2;h.c.ib=2*h.c.ib+1;}
}
double dtime2(const RPatch&x){
 double v=0;for(int i:{0,2,5})for(int j:{0,2,5})for(int k=0;k<3;k++)v=max(v,mag(x.a[i][j][k]-x.b[i][j][k]));return v*(x.c.hi-x.c.lo);
}
ofstream unresolved;
void fine2(const RPatch&a,const RPatch&b,int t,int pa,int pb,string adr,int&budget){
 budget--;finevis++;SpatialBounds x=realbounds(a.a,a.b,a.c),y=realbounds(b.a,b.b,b.c);radius_upper=raw_radius(a.c).h;
 int done=separate(x,y);if(done){if(done==1)disjoint++;else station++;return;}
 if(adr.size()>=15||budget<=0){openpairs++;unresolved<<t<<" "<<pa<<" "<<pb<<" "<<(adr.empty()?"-":adr)<<"\n";return;}
 double size[5]={length_upper(x.u),length_upper(x.v),length_upper(y.u),length_upper(y.v),max(dtime2(a),dtime2(b))};
 int dim=max_element(size,size+5)-size;RPatch l,h,ll,hh;
 if(dim==4){divr(a,l,h,2);divr(b,ll,hh,2);fine2(l,ll,t,pa,pb,adr+'8',budget);fine2(h,hh,t,pa,pb,adr+'9',budget);}
 else if(dim<=1){divr(a,l,h,dim);fine2(l,b,t,pa,pb,adr+char('0'+2*dim),budget);fine2(h,b,t,pa,pb,adr+char('1'+2*dim),budget);}
 else{divr(b,l,h,dim-2);fine2(a,l,t,pa,pb,adr+char('0'+2*dim),budget);fine2(a,h,t,pa,pb,adr+char('1'+2*dim),budget);}
}
double rmax;
void scan(int a,int b,int phase){
 visit++;const Block&A=hier[a];const Block&B=hier[b];radius_upper=rmax;
 if(a!=b){int s=separate(A.a,B.a);if(s){if(s==1)disjoint++;else station++;return;}}
 if(near_pair(A,B)){near++;return;}if(near_schur(A,B)){schur++;return;}
 if(A.left<0&&B.left<0){int ai=A.i*m+A.j,bi=B.i*m+B.j;Coord x,y;x.ia=A.i;x.ib=A.j;y.ia=B.i;y.ib=B.j;
  int budget=60;big++;fine2({early[ai],late[ai],x},{early[bi],late[bi],y},phase,ai,bi,"",budget);return;}
 if(a==b){scan(A.left,A.left,phase);scan(A.left,A.right,phase);scan(A.right,A.right,phase);return;}
 if(A.left>=0&&(B.left<0||widths(A.a.x)>=widths(B.a.x))){scan(A.left,b,phase);scan(A.right,b,phase);}
 else{scan(a,B.left,phase);scan(a,B.right,phase);}
}
int main(){
 setup();ifstream f("rational-geometry-metadata.txt");double rr,a0;f>>rr>>a0>>nx>>ny;rq=rr;amin0=a0;
 for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)f>>coeff[i][j];for(int i=0;i<4;i++)for(int j=0;j<4;j++){double v;f>>v;derivlim[i][j]=v;}
 ifstream rl("all-times-raw-radius-lower.txt");if(!(rl>>signed_radius_min))return 2;
 ofstream stats("world/all-positive-rational-pairs-coverage.txt");unresolved.open("world/remaining-positive-rational-pair-addresses.txt");
 long long totals[7]{};for(int t=0;t<208;t++){
 double a,b,s;if(!(f>>a>>b>>s))return 3;areaL=a;areaR=b;areaC=s;Coord c;rmax=raw_radius(c).h;
 early=readnet(2*t);late=readnet(2*t+1);tiles.resize(n*m);
 for(int i=0;i<n*m;i++){c.ia=i/m;c.ib=i%m;tiles[i]=realbounds(early[i],late[i],c);}
 hier.clear();window_table();hierarchy(0,0,n,m);visit=big=disjoint=station=near=schur=finevis=openpairs=0;scan(0,0,t);
 long long cnt[]={visit,disjoint,station,near,schur,finevis,openpairs};stats<<t;for(int k=0;k<7;k++){stats<<" "<<cnt[k];totals[k]+=cnt[k];}stats<<endl;
 if(t%13==12){cout<<"positive-rational-two-foot-progress "<<t+1;for(auto v:totals)cout<<" "<<v;cout<<endl;}
 }cout<<"complete-positive-rational-two-foot-pricing";for(auto v:totals)cout<<" "<<v;cout<<endl;return 0;
}
'''
def main():
 ctx.prec=176;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
 w=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
 ff=np.load(p/'integer_material_translations_and_rational_world_rotations_for_all_five_actual_sections.npz')
 g=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
 aa=json.loads((p/'all_true_raw_area_bounds_on_the_208_unbowed_material_rational_pairs.json').read_text())
 prepare(w,ff,g,aa,set(range(208)))
 rr=arb(int(w['dnum']))/(10*int(w['dden']))*(arb(aa['raw_area_range'][0])/arb(g['initial_area'][1])).sqrt()
 lower=float(np.nextafter(float(rr.lower()),-np.inf))
 if not arb(lower)<rr:raise ArithmeticError('lower raw radius')
 Path('all-times-raw-radius-lower.txt').write_text(format(lower,'.17g'))
 base=source(w['controls']).split('void makejets(')[0];reuse=pairs.EXTRA.split('ofstream unresolved;')[0]
 Path('pairs-true.cpp').write_text(base+reuse+CPP)
 subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','pairs-true.cpp','-o','pairs-true'],check=True);subprocess.run(['./pairs-true'],check=True)
if __name__=='__main__':main()
