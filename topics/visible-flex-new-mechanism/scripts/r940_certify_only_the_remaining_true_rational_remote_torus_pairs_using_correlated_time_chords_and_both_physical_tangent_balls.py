"""Continue only the 3,121 remote pair boxes. Both feet share the same time
coefficient in the chord enclosure. A strict tangent-ball test at either
foot excludes a coincident or short doubly normal chord."""
from pathlib import Path
import json,subprocess
import numpy as np
from flint import ctx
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

V boxP(const P&p){V v=p[0][0];for(int i=0;i<6;i++)for(int j=0;j<6;j++)cover(v,p[i][j]);return v;}
V boxD(const RPatch&q){V v=subv(q.b[0][0],q.a[0][0]);for(int i=0;i<6;i++)for(int j=0;j<6;j++)cover(v,subv(q.b[i][j],q.a[i][j]));return v;}
int cover_chord(const RPatch&a,const RPatch&b,const SpatialBounds&x,const SpatialBounds&y){
 I u(a.c.lo,a.c.hi);auto e=weightjets(a.c),f=weightjets(b.c);
 I hinge=u*(1-u),ea=hinge*e[0]/(1+u*e[0]),eb=hinge*f[0]/(1+u*f[0]);
 V v0=subv(boxP(a.a),boxP(b.a)),d0=boxD(a),d1=boxD(b),v=addv(addv(v0,scalev(u,subv(d0,d1))),subv(scalev(ea,d0),scalev(eb,d1)));
 V d=subv(x.x,y.x);for(int k=0;k<3;k++)d[k]=both(d[k],v[k]);I dist=length_sq(d);
 if(dist.l<=0)return 0;I r2=sq(2*I(radius_upper));if(dist.l>r2.h)return 1;
 for(const auto*g:{&x,&y}){
  if(nonzero(dot3(d,g->u))||nonzero(dot3(d,g->v)))return 2;
  V N=cross3(g->u,g->v);I aN=length_sq(N);if(aN.l>0&&(sq(dist)*aN-r2*sq(dot3(d,N))).l>0)return 3;
 }return 0;
}
long long explicit_ball=0;
ofstream unresolved;
void fine2(const RPatch&a,const RPatch&b,int t,int pa,int pb,string adr,int&budget){
 budget--;finevis++;SpatialBounds x=realbounds(a.a,a.b,a.c),y=realbounds(b.a,b.b,b.c);radius_upper=raw_radius(a.c).h;
 int done=cover_chord(a,b,x,y);if(done){if(done==1)disjoint++;else if(done==2)station++;else explicit_ball++;return;}
 if(adr.size()>=31||budget<=0){openpairs++;unresolved<<t<<" "<<pa<<" "<<pb<<" "<<(adr.empty()?"-":adr)<<"\n";return;}
 double size[5]={length_upper(x.u),length_upper(x.v),length_upper(y.u),length_upper(y.v),max(dtime2(a),dtime2(b))};
 int dim=max_element(size,size+5)-size;RPatch l,h,ll,hh;
 if(dim==4){divr(a,l,h,2);divr(b,ll,hh,2);fine2(l,ll,t,pa,pb,adr+'8',budget);fine2(h,hh,t,pa,pb,adr+'9',budget);}
 else if(dim<=1){divr(a,l,h,dim);fine2(l,b,t,pa,pb,adr+char('0'+2*dim),budget);fine2(h,b,t,pa,pb,adr+char('1'+2*dim),budget);}
 else{divr(b,l,h,dim-2);fine2(a,l,t,pa,pb,adr+char('0'+2*dim),budget);fine2(a,h,t,pa,pb,adr+char('1'+2*dim),budget);}
}

int main(){
 setup();ifstream f("rational-geometry-metadata.txt");double rr,al;f>>rr>>al>>nx>>ny;rq=rr;amin0=al;
 for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)f>>coeff[i][j];for(int i=0;i<4;i++)for(int j=0;j<4;j++){double v;f>>v;derivlim[i][j]=v;}
 struct Saved{int i,j;string path;};vector<Saved> input[208];
 int ph0,ia,ib,nold=0;string pth;ifstream old("previous/remaining-positive-rational-pair-addresses.txt");
 while(old>>ph0>>ia>>ib>>pth){if(ph0<0||ph0>=208)return 2;input[ph0].push_back({ia,ib,pth=="-"?"":pth});nold++;}
 if(!old.eof()||nold!=3121)return 3;unresolved.open("world/remaining-after-the-correlated-chord-and-tangent-ball-continuation.txt");
 ofstream report("world/correlated-chord-coverage-by-time.txt");long long total[5]{};
 for(int ph=0;ph<208;ph++){double aa,bb,ss;f>>aa>>bb>>ss;areaL=aa;areaR=bb;areaC=ss;if(input[ph].empty())continue;
 early=readnet(2*ph);late=readnet(2*ph+1);finevis=disjoint=station=explicit_ball=openpairs=0;
 for(const auto&z:input[ph]){Coord ca,cb;ca.ia=z.i/m;ca.ib=z.i%m;cb.ia=z.j/m;cb.ib=z.j%m;RPatch a{early[z.i],late[z.i],ca},b{early[z.j],late[z.j],cb};
 for(char c:z.path){int v=c-'0';if(v<0||v>9)return 4;int d=v/2;RPatch l,h;
   if(d<=1||d==4){divr(a,l,h,d==4?2:d);a=v%2?h:l;}
   if(d>=2){divr(b,l,h,d==4?2:d-2);b=v%2?h:l;}
 }int budget=950;fine2(a,b,ph,z.i,z.j,z.path,budget);}
 long long row[]={finevis,disjoint,station,explicit_ball,openpairs};report<<ph<<" "<<input[ph].size();for(int k=0;k<5;k++){total[k]+=row[k];report<<" "<<row[k];}report<<endl;
 }cout<<"new-correlated-remote-tree "<<nold;for(auto v:total)cout<<" "<<v;cout<<endl;return 0;
}
'''
def main():
 ctx.prec=176;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
 lines=(p/'remaining-positive-rational-pair-addresses.txt').read_text().splitlines();ph={int(l.split()[0]) for l in lines}
 w=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
 ff=np.load(p/'integer_material_translations_and_rational_world_rotations_for_all_five_actual_sections.npz')
 g=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
 aa=json.loads((p/'all_true_raw_area_bounds_on_the_208_unbowed_material_rational_pairs.json').read_text())
 tight=json.loads((p/'complete-tight-areas-of-the-incident-actual-rational-focal-knots.json').read_text())
 for a in aa['time_bounds']:
    i=int(a['index'])
    if str(i) in tight:a['area0']=tight[str(i)]
    if str(i+1) in tight:a['area1']=tight[str(i+1)]
 prepare(w,ff,g,aa,ph);base=source(w['controls']).split('void makejets(')[0]
 reuse=pairs.EXTRA.split('ofstream unresolved;')[0];Path('remaining.cpp').write_text(base+reuse+CPP)
 subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','remaining.cpp','-o','remaining'],check=True);subprocess.run(['./remaining'],check=True)
if __name__=='__main__':main()
