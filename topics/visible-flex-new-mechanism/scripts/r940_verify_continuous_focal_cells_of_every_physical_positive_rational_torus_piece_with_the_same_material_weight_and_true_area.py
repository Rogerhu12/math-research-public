"""Cover all material cells of all 208 positive physical interpolation
pieces. Each proof cell shares its exact rational weight between both
tangents and all three second derivatives. Active leaves survive as
complete dyadic addresses. The time-varying radius uses true area."""
from pathlib import Path
from fractions import Fraction as F
import json,subprocess
import numpy as np
from flint import arb,ctx
import spline,finite_cov
from whole_critical_sections import PRE
from true_complete_rational_area_scales import aligned
from forward_bounds import I,differences
CPP=r'''
struct Mixed{DJ a,b;P d;};
struct Coord{int a=0,b=0,ia=0,ib=0;double lo=0,hi=1;};
int nx,ny;double coeff[32][32];I derivlim[4][4],rq,amin0,areaL,areaR,areaC;
map<array<int,4>,array<I,6>> eCache;
map<array<int,3>,array<array<I,6>,3>> weights;
I powerint(I x,int k){I v=1;for(int j=0;j<k;j++)v=v*x;return v;}
const array<array<I,6>,3>& wts(int ax,int i,int d){
 auto key=array<int,3>{ax,i,d};auto it=weights.find(key);if(it!=weights.end())return it->second;
 long long dd=2LL*(ax?m:n)*(1LL<<d),nn=(2LL*i+1)*(ax?ny:nx);int j=int(nn/dd);
 I u=I(double(nn-j*dd))/I(double(dd));array<array<I,6>,3> a;int ch[7]={1,6,15,20,15,6,1};int fact[6]={1,1,2,6,24,120};
 for(int k=0;k<3;k++)for(int ix=0;ix<6;ix++){I v=0;int b=5-ix;
 for(int l=0;l<=b;l++)v=v+I((l%2?-1:1)*ch[l])*powerint(u+I(b-l),5-k);
 a[k][ix]=v*powerint(I(ax?ny:nx),k)/I(fact[5-k]);}
 return weights.emplace(key,a).first->second;
}
array<I,6> weightjets(const Coord&c){
 auto key=array<int,4>{c.ia,c.ib,c.a,c.b};auto it=eCache.find(key);if(it!=eCache.end())return it->second;
 auto& wx=wts(0,c.ia,c.a);auto& wy=wts(1,c.ib,c.b);
 int i=((2LL*c.ia+1)*nx)/(2LL*n*(1LL<<c.a)),j=((2LL*c.ib+1)*ny)/(2LL*m*(1LL<<c.b));
 I sx=I(1)/I(double(2LL*n*(1LL<<c.a))),sy=I(1)/I(double(2LL*m*(1LL<<c.b)));
 int ord[6][2]={{0,0},{1,0},{0,1},{2,0},{1,1},{0,2}};array<I,6> outv;
 for(int k=0;k<6;k++){int a=ord[k][0],b=ord[k][1];I v=0;
 for(int x=0;x<6;x++)for(int y=0;y<6;y++)v=v+wx[a][x]*wy[b][y]*coeff[wrap(i+x-2,nx)][wrap(j+y-2,ny)];
 I err=sx*derivlim[a+1][b]+sy*derivlim[a][b+1],vv=v+I(-err.h,err.h);
 vv=both(vv,I(-derivlim[a][b].h,derivlim[a][b].h));
 outv[k]=vv/(powerint(I(n),a)*powerint(I(m),b));
 }if(c.a+c.b<9)eCache.emplace(key,outv);return outv;
}
I raw_radius(const Coord&c){
 I u(c.lo,c.hi),v=I(1)-u;I lin=areaL+u*(areaR-areaL);
 I umax=I(c.lo<=.5&&c.hi>=.5?.25:max(c.lo*(1-c.lo),c.hi*(1-c.hi))); // u endpoints are dyadic and depth is at most 19
 I aa=lin+areaC*umax;return rq*root(I(aa.h)/amin0);
}
void makejets(const Mixed&q,const Coord&c,Deriv*W){
 auto e=weightjets(c);I u(c.lo,c.hi),du=I(1)+u*e[0],h=u*(I(1)-u)/sq(du);
 I wl=I(c.lo)*(1+e[0])/(1+I(c.lo)*e[0]),wr=I(c.hi)*(1+e[0])/(1+I(c.hi)*e[0]);
 if(c.lo==0)wl=0;if(c.hi==1)wr=1;I wt[2]={I(max(0.,wl.l)),I(min(1.,wr.h))};
 I dx=h*e[1],dy=h*e[2],sec=-2*u*h/du,xx=h*e[3]+sec*sq(e[1]),xy=h*e[4]+sec*e[1]*e[2],yy=h*e[5]+sec*sq(e[2]);
 for(int i=0;i<36;i++){
  V d=q.d[i/6][i%6],del[5],corr[5];for(int k=0;k<5;k++)del[k]=subv(q.b[i].v[k],q.a[i].v[k]);
  corr[0]=scalev(dx,d);corr[1]=scalev(dy,d);
  corr[2]=addv(scalev(2*dx,del[0]),scalev(xx,d));
  corr[3]=addv(addv(scalev(dy,del[0]),scalev(dx,del[1])),scalev(xy,d));
  corr[4]=addv(scalev(2*dy,del[1]),scalev(yy,d));
  for(int k=0;k<5;k++)for(int t=0;t<2;t++)W[i+36*t].v[k]=addv(addv(q.a[i].v[k],scalev(wt[t],del[k])),corr[k]);
 }
}
long long vis,passes,lefts;double margin;ofstream rejects,stats;
void visit(const Mixed&q,const Coord&c,int ph,int id,int depth,unsigned long long addr,int&budget){
 vis++;budget--;r=raw_radius(c);Decision d=decide(q,c);
 if(d.pass){passes++;margin=min(margin,d.lower);return;}
 if(depth>=19||budget<=0){lefts++;rejects<<ph<<" "<<id<<" "<<depth<<" "<<addr<<"\n";return;}
 int axis=d.split;if(axis==2){Coord l=c,h=c;l.hi=h.lo=.5*(c.lo+c.hi);visit(q,l,ph,id,depth+1,addr*8+4,budget);visit(q,h,ph,id,depth+1,addr*8+5,budget);return;}
 Mixed l,h;splitj(q.a,l.a,h.a,axis);splitj(q.b,l.b,h.b,axis);divideP(q.d,l.d,h.d,axis);
 Coord cl=c,ch=c;if(axis==0){cl.a++;ch.a++;cl.ia=2*c.ia;ch.ia=2*c.ia+1;}else{cl.b++;ch.b++;cl.ib=2*c.ib;ch.ib=2*c.ib+1;}
 visit(l,cl,ph,id,depth+1,addr*8+2*axis,budget);visit(h,ch,ph,id,depth+1,addr*8+2*axis+1,budget);
}
int main(){
 setup();ifstream f("rational-geometry-metadata.txt");double rr,al;if(!(f>>rr>>al>>nx>>ny)||nx<=0||ny<=0||nx>32||ny>32)return 2;rq=rr;amin0=al;
 for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)f>>coeff[i][j];
 for(int i=0;i<4;i++)for(int j=0;j<4;j++){double v;f>>v;derivlim[i][j]=v;}
 rejects.open("world/all-pending-rational-focal-boxes.txt");stats.open("world/full-rational-focal-coverage-by-piece.txt");long long total=0,pass=0,left=0;
 int ph=0;double l,h,s;while(f>>l>>h>>s){areaL=l;areaR=h;areaC=s;auto A=readnet(2*ph),B=readnet(2*ph+1);vis=passes=lefts=0;margin=1e300;
 for(int id=0;id<n*m;id++){Mixed q;net6(A[id],q.a.data());net6(B[id],q.b.data());
  for(int i=0;i<6;i++)for(int j=0;j<6;j++)q.d[i][j]=subv(B[id][i][j],A[id][i][j]);
  Coord c;c.ia=id/m;c.ib=id%m;int budget=62;visit(q,c,ph,id,0,0,budget);}
 stats<<ph<<" "<<vis<<" "<<passes<<" "<<lefts<<" "<<setprecision(17)<<margin<<endl;
 total+=vis;pass+=passes;left+=lefts;if(ph%13==12)cout<<"rational-focal-progress "<<ph+1<<" "<<total<<" "<<pass<<" "<<left<<endl;ph++;
 }if(ph!=208)return 4;cout<<"whole-208-rational-focal-cover "<<total<<" "<<pass<<" "<<left<<endl;return 0;
}
'''
def bound(x,sign):
 y=arb(x)
 v=float(np.nextafter(float(y.upper() if sign==1 else y.lower()),float('inf') if sign==1 else -float('inf')))
 if sign==1 and not arb(v)>y or sign==-1 and not arb(v)<y:raise ArithmeticError('strict conversion')
 return v
def main():
 ctx.prec=176;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
 w=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
 ff=np.load(p/'integer_material_translations_and_rational_world_rotations_for_all_five_actual_sections.npz')
 good=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
 aa=json.loads((p/'all_true_raw_area_bounds_on_the_208_unbowed_material_rational_pairs.json').read_text())
 K=w['controls'];den=int(w['denominator']);eta=w['material_weight_controls'].astype(float)/(32*2**20)
 if den<=0 or den&(den-1) or abs(K).max()>2**52:raise ArithmeticError('input coefficients')
 rr=arb(int(w['dnum']))/(10*int(w['dden']))
 src=[format(bound(rr,1),'.17g'),format(bound(good['initial_area'][0],-1),'.17g'),*map(str,eta.shape)]
 src.extend(format(v,'.17g') for v in eta.ravel());dx=I(eta)
 for i in range(4):
    current=dx
    for j in range(4):
        src.append(format(float(current.mag().max()),'.17g'));current=differences(current,1)
    dx=differences(dx,0)
 for row in aa['time_bounds']:
    for v in (row['area0'][1],row['area1'][1],row['upper_time_quadratic_coefficient']):src.append(format(bound(v,1),'.17g'))
 Path('rational-geometry-metadata.txt').write_text(' '.join(src)+'\n')
 with open('rational-aligned-control-banks.bin','wb') as z:
    for j in range(52):
        bank=[]
        for C,sh,q in zip(K[4*j:4*j+5],ff['shift'][j],ff['quaternion'][j]):
            X=aligned(C,sh,q,den);bank.append(np.stack([X.l,X.h],axis=-1))
        for k in range(4):
            bank[k].tofile(z);bank[k+1].tofile(z)
 code=spline.CPP.split('int main(int argc,char**argv){')[0].replace('constexpr int n=81,m=73;',f'constexpr int n={K.shape[1]},m={K.shape[2]};')
 start=code.index('vector<P> loadphase(int t){');a=code.index('    vector<P> patches(n*m);',start)
 code=code[:start]+'''vector<P> readnet(int t){
    ifstream f("rational-aligned-control-banks.bin",ios::binary);
    f.seekg((long long)t*n*m*6*sizeof(double));vector<V>A(n*m);
    for(auto&v:A)for(auto&x:v){double l,h;f.read((char*)&l,8);f.read((char*)&h,8);if(!f||!isfinite(l)||!isfinite(h)||l>h)throw 8;x=I(l,h);}
'''+code[a:]
 code=code[:code.index('void chase(')]
 a,b=finite_cov.SOURCE.split('long long active_count')[0].split('Decision nonlinear(const Slab&s){')
 old='net6(s.ends[0],W);net6(s.ends[1],W+36);';assert old in b
 b=b.replace(old,'makejets(q,c,W);')
 a0,a1=CPP.split('long long vis,passes,lefts;')
 code+=a+PRE+a0+'Decision decide(const Mixed&q,const Coord&c){'+b+'long long vis,passes,lefts;'+a1
 Path('rational-global.cpp').write_text(code);subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','rational-global.cpp','-o','rational-global'],check=True)
 subprocess.run(['./rational-global'],check=True)
if __name__=='__main__':main()
