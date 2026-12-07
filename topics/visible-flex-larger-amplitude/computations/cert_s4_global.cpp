// Interval enclosure of both true caps and every complete S4 shoulder patch.
// The runtime fit contains exact binary64 controls and knots. Compile without fast math or FMA.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <limits>
#include <stdexcept>
#include <vector>
using namespace std;
struct I{double l,h;I(double x=0):l(x),h(x){}I(double a,double b):l(a),h(b){}};
double lo(double x){return nextafter(x,-INFINITY);}double hi(double x){return nextafter(x,INFINITY);}
I operator+(I a,I b){return {lo(a.l+b.l),hi(a.h+b.h)};}I operator-(I a){return {-a.h,-a.l};}I operator-(I a,I b){return a+(-b);}
I operator*(I a,I b){double p=a.l*b.l,q=a.l*b.h,r=a.h*b.l,s=a.h*b.h;return {lo(min(min(p,q),min(r,s))),hi(max(max(p,q),max(r,s)))};}
I operator/(I a,I b){if(b.l<=0)throw domain_error("positive denominator");return a*I(lo(1/b.h),hi(1/b.l));}
I hull(I a,I b){return {min(a.l,b.l),max(a.h,b.h)};}I sq(I a){return {a.l<=0&&a.h>=0?0:lo(min(a.l*a.l,a.h*a.h)),hi(max(a.l*a.l,a.h*a.h))};}
I rt(I a){if(a.l<0)throw domain_error("sqrt");return {lo(sqrt(a.l)),hi(sqrt(a.h))};}double mag(I a){return max(-a.l,a.h);}I rat(int a,int b){return I(a)/I(b);}
I cut(I a,I b){double l=max(a.l,b.l),h=min(a.h,b.h);if(l>h)throw domain_error("disjoint enclosures");return {l,h};}
I cs0(I a,int odd){I f=odd?a:I(1),s=f,u=sq(a);for(int j=1;j<=10;j++){f=(-f*u)/I((2*j+odd)*(2*j-1+odd));s=s+f;}I next=(-f*u)/I((22+odd)*(21+odd));return hull(s,s+next);}
I trig(I a,int odd){double m=(a.l+a.h)/2;I at=cs0(I(m),odd);I dx=a-I(m);I d=odd?cs0(I(m),0):-cs0(I(m),1);double rr=(I(.5)*sq(dx)).h;return cut(at+d*dx+I(-rr,rr),I(-1,1));}
I atanI(I x){for(int i=0;i<4;i++)x=x/(I(1)+rt(I(1)+sq(x)));I s=x,p=x,r=-sq(x);for(int i=1;i<=10;i++){p=p*r;s=s+p/I(2*i+1);}return I(16)*hull(s,s+p*r/I(23));}
const I pi=I(0x1.921fb54442d18p+1,0x1.921fb54442d19p+1),R=rat(23,20),a0=rat(27,40),da=rat(1,4096),sn=trig(R,1),co=trig(R,0);
struct J{I v,d,e,k;J(I v=I(),I d=I(),I e=I(),I k=I()):v(v),d(d),e(e),k(k){}J(double x):v(x){}};
J operator+(J a,J b){return {a.v+b.v,a.d+b.d,a.e+b.e,a.k+b.k};}J operator-(J a){return {-a.v,-a.d,-a.e,-a.k};}J operator-(J a,J b){return a+(-b);}J operator*(J a,J b){return {a.v*b.v,a.d*b.v+a.v*b.d,a.e*b.v+I(2)*a.d*b.d+a.v*b.e,a.k*b.v+I(3)*(a.e*b.d+a.d*b.e)+a.v*b.k};}
J compose(J x,I y,I d,I e,I f){return {y,d*x.d,d*x.e+e*sq(x.d),d*x.k+I(3)*e*x.d*x.e+f*sq(x.d)*x.d};}J inv(J a){I v=I(1)/a.v;return compose(a,v,-sq(v),I(2)*v*sq(v),I(-6)*sq(sq(v)));}J operator/(J a,J b){return a*inv(b);}J sine(J x){I s=trig(x.v,1),c=trig(x.v,0);return compose(x,s,c,-s,-c);}J cosine(J x){I s=trig(x.v,1),c=trig(x.v,0);return compose(x,c,-s,-c,s);}J root(J x){I y=rt(x.v);return compose(x,y,I(.5)/y,I(-.25)/(y*x.v),rat(3,8)/(y*sq(x.v)));}J atanJ(J x){I d=I(1)/(I(1)+sq(x.v));return compose(x,atanI(x.v),d,I(-2)*x.v*sq(d),(I(6)*sq(x.v)-I(2))*sq(d)*d);}
I ellipt(I u,I sv,I cv,I a){I p=sv,j=u,m=sq(a),coef=1,sum=u;for(int k=1;k<=33;k++){I z=I(2*k-1)/I(2*k);j=z*j-p*cv/I(2*k);coef=coef*m*(k==1?I(-.5):I(2*k-3)/I(2*k));sum=sum+coef*j;p=p*sq(sv);}I bound=I(1.16);for(int i=0;i<34;i++)bound=bound*m;bound=bound/(I(1)-m);return sum+I(-bound.h,bound.h);}
using V=array<I,3>;V add(V a,V b){return {a[0]+b[0],a[1]+b[1],a[2]+b[2]};}V scale(I r,V v){return {r*v[0],r*v[1],r*v[2]};}I dot(V a,V b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}I norm2(V a){return sq(a[0])+sq(a[1])+sq(a[2]);}V cross(V a,V b){return {a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};}
constexpr int MX=31;struct Angular{V cap[3][4],ap[3];I C[MX],S[MX];};
Angular angular(I q,I a,int K){Angular x{};J aj(a),rr(sn),br(co),P(q,I(1)),s=sine(P),c=cosine(P),z=rr*s,d=root(J(1)-z*z),e=root(J(1)-aj*aj*z*z),u=atanJ(z/d),phi=atanJ(rr*c/br)/aj,cp=cosine(phi),sp=sine(phi);I ma=sq(a);J zz=compose(u,ellipt(u.v,z.v,d.v,a),e.v,-ma*z.v*d.v/e.v,-ma*(sq(d.v)-sq(z.v))/e.v-sq(ma)*sq(z.v)*sq(d.v)/(e.v*sq(e.v)));array<J,3> v[3];v[0]={aj*d*cp,aj*d*sp,zz};J u1=br*s/d,f1=c/(d*d);v[1]={(-aj*z*cp)*u1-d*sp*f1,(-aj*z*sp)*u1+d*cp*f1,e*u1};J l=-(aj*br*br*s*s/(d*e)+e*c*c/(aj*d*d*d));v[2]={l*e*cp,l*e*sp,l*aj*z};for(int i=0;i<3;i++)for(int k=0;k<3;k++){x.cap[i][0][k]=v[i][k].v;x.cap[i][1][k]=v[i][k].d;x.cap[i][2][k]=v[i][k].e;x.cap[i][3][k]=v[i][k].k;}
 I d0=d.v,sv=z.v,ev=e.v,ca=cp.v,sa=sp.v,ang=phi.v,qu=s.v,cq=c.v,up1=u1.v,fp1=f1.v;
 I ea=-a*sq(sv)/ev,pa=-ang/a,J1=(u.v-sv*d0)/I(2),Za=-a*J1*I(1,(I(1)/ev).h);
 x.ap[0]={d0*(ca+sa*ang),d0*(sa-ca*ang),Za};
 x.ap[1]={(-sv*ca+a*sv*sa*pa)*up1-d0*ca*pa*fp1,(-sv*sa-a*sv*ca*pa)*up1-d0*sa*pa*fp1,ea*up1};
 I la=-(sq(co)*sq(qu)/d0*(I(1)/ev-a*ea/sq(ev))+sq(cq)/(sq(d0)*d0)*(ea/a-ev/sq(a)));V nv={ev*ca,ev*sa,a*sv},na={ea*ca-ev*sa*pa,ea*sa+ev*ca*pa,sv};x.ap[2]=add(scale(la,nv),scale(l.v,na));
 x.C[0]=1;x.S[0]=0;
 double mid=(q.l+q.h)/2;I dz=q-I(mid);I cp0=trig(I(mid),0),sp0=trig(I(mid),1),cc=1,ss=0;for(int i=1;i<=K;i++){I n=cc*cp0-ss*sp0,t=ss*cp0+cc*sp0;cc=n;ss=t;I du=I(i)*dz;double rad=(I(.5)*sq(du)).h;x.C[i]=cut(cc-ss*du+I(-rad,rad),I(-1,1));x.S[i]=cut(ss+cc*du+I(-rad,rad),I(-1,1));}return x;}
struct Row{int h,k,b;double c;};struct Fit{double W,xc;int M,J;vector<double>kn;vector<Row>rows;};
Fit readfit(const char*path){FILE*f=fopen(path,"r");if(!f)throw domain_error("missing fit");Fit m{};int n;if(fscanf(f,"%la%d%d%d",&m.W,&m.M,&m.J,&n)!=4 ||m.M!=8||n<1||m.J>12)throw domain_error("fit header");m.kn.resize(m.M+12);for(auto &z:m.kn)if(fscanf(f,"%la",&z)!=1)throw domain_error("knot");for(int i=0;i<n;i++){Row z{};if(fscanf(f,"%d%d%d%la",&z.h,&z.k,&z.b,&z.c)!=4)throw domain_error("fit row");if(z.b==3&&!z.h&&!z.k)m.xc=z.c;m.rows.push_back(z);}fclose(f);return m;}
struct RP{I cap[3][3],ax[3][MX],hc[3][MX],hs[3][MX];};
I horner(const int*p,int j,I t){I y=0;for(int k=5;k>=j;k--){int vv=p[k];for(int h=0;h<j;h++)vv*=k-h;y=y*t+I(vv)*I(.5);}return y;}
const int herm[6][6]={{2,0,0,-20,30,-12},{0,2,0,-12,16,-6},{0,0,1,-3,3,-1},{0,0,0,20,-30,12},{0,0,0,-8,14,-6},{0,0,0,1,-2,1}};
I deboor(const vector<double>&kn,const vector<I>&cp,int deg,int span,I t){I p[6];for(int j=0;j<=deg;j++)p[j]=cp[span-deg+j];for(int r=1;r<=deg;r++)for(int j=deg;j>=r;j--){int i=span-deg+j;I d=I(kn[i+deg-r+1])-I(kn[i]);I u=(t-I(kn[i]))/d;I v=(I(kn[i+deg-r+1])-t)/d;p[j]=v*p[j-1]+u*p[j];}return p[deg];}
struct Curve{vector<vector<I>> c;vector<vector<double>> k;Curve(){}Curve(vector<I>p,vector<double>kn){c={p};k={kn};for(int m=0;m<3;m++){vector<I> v;for(int i=0;i<int(p.size())-1;i++)v.push_back(I(5-m)*(p[i+1]-p[i])/(I(kn[i+6-m])-I(kn[i+1])));p=v;kn=vector<double>(kn.begin()+1,kn.end()-1);c.push_back(p);k.push_back(kn);}}
 I get(int d,int span,I t)const{double m=(t.l+t.h)/2;I v=deboor(k[d],c[d],5-d,span-d,I(m));I der=deboor(k[d+1],c[d+1],4-d,span-d-1,t);return v+(t-I(m))*der;}
};
struct Radial {Fit m;int maxk;vector<array<Curve,3>> cs;vector<array<array<I,6>,3>> hs;
 Radial(Fit f):m(f),maxk(2*f.J+1){cs.resize(maxk+1);hs.resize(maxk+1);for(int k=0;k<=maxk;k++)for(int j=0;j<3;j++){vector<I>p(m.M+6);for(Row z:m.rows){if(abs(z.k)!=k||((j==0)==bool(z.h)))continue;I c=(j==2&&z.k<0)?I(-z.c):I(z.c);if(z.b>=6)p[z.b-6+3]=p[z.b-6+3]+c;else hs[k][j][z.b]=hs[k][j][z.b]+c;}cs[k][j]=Curve(p,m.kn);}}
 RP get(int span,I t){RP f{};I hw[3][6];double mid=(t.l+t.h)/2;for(int i=0;i<6;i++)for(int j=0;j<3;j++)hw[j][i]=horner(herm[i],j,I(mid))+(t-I(mid))*horner(herm[i],j+1,t);
 for(int j=0;j<3;j++){I w=1;for(int i=0;i<3;i++){f.cap[j][i]=w*hw[j][i];w=w*I(m.W);}for(int k=0;k<=maxk;k++)for(int d=0;d<3;d++){I v=cs[k][d].get(j,span,t);for(int i=3;i<6;i++)v=v+hs[k][d][i]*hw[j][i];if(d==0)f.ax[j][k]=v;else if(d==1)f.hc[j][k]=v;else f.hs[j][k]=v;}}return f;}
};
struct Bound{bool pass=false;double d,c,sup,rank;};struct Stats{double D=0,H=1e3,rank=1e3;long long cells=0,fail=0;};
array<V,6> world(const RP& f,const Angular&a,int M){array<V,6>x{};int dt[6]={0,1,0,2,1,0},dq[6]={0,0,1,0,1,2};
 for(int j=0;j<6;j++){int t=dt[j],q=dq[j];for(int i=0;i<3;i++)x[j]=add(x[j],scale(f.cap[t][i],a.cap[i][q]));for(int m=0;m<=M;m++){I c=q==0?a.C[m]:q==1?-I(m)*a.S[m]:I(-m*m)*a.C[m];I s=q==0?a.S[m]:q==1?I(m)*a.C[m]:I(-m*m)*a.S[m];x[j][0]=x[j][0]+f.ax[t][m]*c;x[j][1]=x[j][1]+f.hc[t][m]*c;x[j][2]=x[j][2]+f.hs[t][m]*s;}}return x;}
const I Dlim=rat(275,100),Clim=rat(362,100),Hlim=rat(275,1000);
Bound check(const array<V,6>&x,double xc){V v=x[0];v[0]=v[0]-I(xc);V z=cross(x[1],x[2]);I dd=I(2)*rt(norm2(v)),n2=norm2(z);if(n2.l<=0)return {false,dd.h,0,-1000,0};I n=rt(n2),sh=dot(v,z)/n,E=norm2(x[1]),F=dot(x[1],x[2]),G=norm2(x[2]),L=dot(z,x[3]),B=dot(z,x[4]),N=dot(z,x[5]),fac=Clim*n;bool ok=dd.h<Dlim.l&&sh.l>Hlim.h;for(int sign:{1,-1}){I A=fac*E+I(sign)*L,H=fac*G+I(sign)*N,J=fac*F+I(sign)*B;ok=ok&&A.l>0&&H.l>0&&(A*H-sq(J)).l>0;}return {ok,dd.h,0,sh.l,n.l};}
Angular angleBox(I q,I a,int m){Angular v=angular(q,a,m);double mid=(q.l+q.h)/2;Angular z=angular(I(mid),a,m);for(int k=0;k<3;k++)for(int o=0;o<3;o++)for(int d=0;d<3;d++)v.cap[k][o][d]=cut(v.cap[k][o][d],z.cap[k][o][d]+(q-I(mid))*v.cap[k][o+1][d]);return v;}
struct Tree{vector<vector<Angular>> a;vector<vector<RP>> r;Fit m;int levels=0;Stats out;long long nodes=0;double vcone=0;I spanwidth=0;int nt=0,nq=0;
 void visit(int k,int i,int j){nodes++;auto val=check(world(r[k][i],a[k][j],2*m.J+1),m.xc);if(!val.pass&&k<levels){for(int u=0;u<2;u++)for(int v=0;v<2;v++)visit(k+1,2*i+u,2*j+v);return;}V vel{};for(int h=0;h<3;h++)vel=add(vel,scale(r[k][i].cap[0][h],a[k][j].ap[h]));auto ww=world(r[k][i],a[k][j],2*m.J+1);I dv=dot(vel,cross(ww[1],ww[2]))*spanwidth*pi/I(2)/I(nt<<k)/I(nq<<k);vcone=(I(vcone)+I(dv.l)).l;out.D=max(out.D,val.d);out.H=min(out.H,val.sup);out.rank=min(out.rank,val.rank);out.fail+=!val.pass;out.cells++;}
};
int main(int argc,char**argv){if(argc<2)return 2;Fit m=readfit(argv[1]);Radial r(m);int nt=argc>2?atoi(argv[2]):12,nq=argc>3?atoi(argv[3]):64,na=argc>4?atoi(argv[4]):1,lev=argc>5?atoi(argv[5]):5;Tree tr;tr.m=m;tr.levels=lev;tr.nt=nt;tr.nq=nq;double totalVol=1e9;tr.a.resize(lev+1);tr.r.resize(lev+1);
 for(int aa=0;aa<na;aa++){tr.vcone=0;I a=a0+da*I(rat(aa,na).l,rat(aa+1,na).h);for(int k=0;k<=lev;k++){int n=nq<<k;tr.a[k].clear();for(int j=0;j<n;j++)tr.a[k].push_back(angleBox(pi*I(.5)*I(rat(j,n).l,rat(j+1,n).h),a,r.maxk));}
 for(int span=5;span<6+m.M;span++){const double l=m.kn[span],h=m.kn[span+1];tr.spanwidth=I(h)-I(l);for(int k=0;k<=lev;k++){int n=nt<<k;tr.r[k].clear();for(int i=0;i<n;i++){I T=I(l)+(I(h)-I(l))*I(rat(i,n).l,rat(i+1,n).h);tr.r[k].push_back(r.get(span,T));}}
 for(int i=0;i<nt;i++)for(int j=0;j<nq;j++)tr.visit(0,i,j);fprintf(stderr,"a%d span%d nodes%lld fail%lld\n",aa,span,tr.nodes,tr.out.fail);}
 I emin=rt(I(1)-sq(a)*sq(sn)),J1=(R-sn*co)/I(2),cav=emin*co-sq(a)*sn*J1/emin;
 totalVol=min(totalVol,(I(8)*I(tr.vcone)+I(4)*pi*(I(1)-co)*cav).l);}
 I a=hull(a0,a0+da);double capD=0,capH=1e5;for(int i=0;i<1024;i++){I u=R*I(rat(i,1024).l,rat(i+1,1024).h),su=trig(u,1),cu=trig(u,0),e=rt(I(1)-sq(a)*sq(su)),z=ellipt(u,su,cu,a),cp=trig(R/a,0);capD=max(capD,(I(2)*rt(sq(a*cu-I(m.xc))+sq(z))).h);capH=min(capH,(a*cu*e+a*su*z-I(m.xc)*e*I(cp.l,1)).l);}
 I capC=rt(I(1)-sq(a)*sq(sn))/(a*co);
 I tm=rat(23,100);int sp=5;while(sp<5+m.M&&tm.l>m.kn[sp+1])sp++;RP rf=r.get(sp,tm);auto ax0=world(rf,angular(I(0),a0,r.maxk),r.maxk)[0],ax1=world(rf,angular(pi/I(2),a0,r.maxk),r.maxk)[0];
 I d0=ax0[0]-I(m.xc),d1=ax1[0]-I(m.xc);I rho0=rt(sq(ax0[1])+sq(ax0[2])),rho1=rt(sq(ax1[1])+sq(ax1[2]));I dm=rt(sq(d0-d1)+sq(rho0-rho1));if(d0.l<0||d1.l<0)return 7;
 printf("{\"Dcap\":%.14g,\"Ccap\":%.14g,\"Hcap\":%.14g,\"mark\":%.14g,\"dV_da_lower\":%.14g}\n",capD,capC.h,capH,dm.l,totalVol);bool edges=capD<Dlim.l&&capC.h<Clim.l&&capH>Hlim.h&&dm.l>(Dlim/I(5)).h&&totalVol>0;
 auto&s=tr.out;printf("{\"boxes\":%lld,\"nodes\":%lld,\"unresolved\":%lld,\"D_shoulder_upper\":%.14g,\"support_shoulder_lower\":%.14g,\"rank_lower\":%.14g}\n",s.cells,tr.nodes,s.fail,s.D,s.H,s.rank);return s.fail||!edges?1:0;}
