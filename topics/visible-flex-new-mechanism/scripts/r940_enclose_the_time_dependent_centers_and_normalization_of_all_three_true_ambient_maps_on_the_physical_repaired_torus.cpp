
// One independent Taylor variable tau on [-1,1], centered at the exact time midpoint.
struct Tm{
 I a{},d{};double r=0;
 Tm()=default;Tm(double x):a(x){} Tm(I x):a(x){} Tm(I x,I z,double w):a(x),d(z),r(w){}
};
inline double mag(I x){return max(-lo(x),hi(x));}
inline double dev(Tm s){return grow(mag(s.d)+s.r);}
inline double tl(Tm s){return lo(s.a)-dev(s)-(mag(s.a)+dev(s))*e-tiny;}
inline double th(Tm s){return hi(s.a)+dev(s)+(mag(s.a)+dev(s))*e+tiny;}
inline Tm operator+(Tm a,Tm b){return {a.a+b.a,a.d+b.d,grow(a.r+b.r)};}
inline Tm operator-(Tm a){return {-a.a,-a.d,a.r};}
inline Tm operator-(Tm a,Tm b){return a+(-b);}
inline Tm operator*(Tm a,Tm b){return {a.a*b.a,a.a*b.d+b.a*a.d,grow(mag(a.a)*b.r+mag(b.a)*a.r+dev(a)*dev(b))};}
inline Tm ti(Tm q){double v=tl(q);if(v<=0)throw 11;I ia=inv(q.a);return{ia,-ia*ia*q.d,grow(mag(ia)*mag(ia)*(q.r+dev(q)*dev(q)/v)*(1+4e-14))};}
inline Tm operator/(Tm a,Tm b){return a*ti(b);}
inline Tm tr(Tm q){double v=tl(q);if(v<=0)throw 12;I b=rt(q.a),d=inv(I(2)*b);return {b,d*q.d,grow((mag(d)*q.r+dev(q)*dev(q)/(8*v*sqrt(v)))*(1+8e-14))};}
inline Tm tg(Tm q){I c=box(lo(exppoint(min(0.,lo(q.a)))),hi(exppoint(min(0.,hi(q.a)))));
 double mx=hi(exppoint(min(0.,th(q))));return {c,c*q.d,grow((mag(c)*q.r+.5*mx*dev(q)*dev(q))*(1+4e-14))};}
using V=array<Tm,3>;using M=array<V,3>;using J=array<V,3>;
inline V add(V a,const V&b){for(int i=0;i<3;i++)a[i]=a[i]+b[i];return a;}
inline V sub(V a,const V&b){for(int i=0;i<3;i++)a[i]=a[i]-b[i];return a;}
inline V mul(Tm c,V a){for(auto &t:a)t=t*c;return a;}
inline Tm dot(const V&a,const V&b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
inline V cross(const V&a,const V&b){return {a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};}
inline Tm len(const V&a){return tr(dot(a,a));}
inline V unit(const V&a){return mul(ti(len(a)),a);}
inline V mv(const M&m,const V&x){return {dot(m[0],x),dot(m[1],x),dot(m[2],x)};}
inline M ident(){M a{};for(int i=0;i<3;i++)a[i][i]=1;return a;}
inline M ma(M a,const M&b){for(int i=0;i<3;i++)a[i]=add(a[i],b[i]);return a;}
inline M ms(Tm c,M a){for(auto&v:a)v=mul(c,v);return a;}
inline M mm(const M&a,const M&b){M z{};for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)z[i][j]=z[i][j]+a[i][k]*b[k][j];return z;}
M expm(M a){int n=0;double l=0;for(auto&v:a){double s=0;for(auto&q:v)s+=max(th(q),-tl(q));l=max(l,s);}
 while(l*1.000001>.125){a=ms(.5,a);n++;l*=.5;if(n>18)throw 20;}
 M p=ident(),z=p;for(int k=1;k<=22;k++){p=ms(Tm(inv(I(k))),mm(p,a));z=ma(z,p);}
 for(auto&v:z)for(auto&s:v)s.r=grow(s.r+1e-39);
 while(n--)z=mm(z,z);return z;
}
struct G{V c,b;M bM;Tm iv;};
struct Q{V c,n;Tm iv,k;};
inline J stage(const J&w,const vector<G>&gg,const M&A){
 J z;for(int i=0;i<3;i++)z[i]=mv(A,w[i]);
 for(auto&g:gg){
  const V y=sub(w[0],g.c),b=add(g.b,mv(g.bM,y));const Tm k=tg(Tm(-.5)*g.iv*dot(y,y));
  z[0]=add(z[0],mul(k,b));
  for(int i=1;i<3;i++)z[i]=add(z[i],mul(k,add(mv(g.bM,w[i]),mul(-g.iv*dot(y,w[i]),b))));
 }
 return z;
}
struct Data{int n=0,m=0;vector<double>v;
 vector<Tm> get(Tm h){
  int j=min(n-2,max(0,int(floor(h.a.m*(n-1)))));Tm f=h*Tm(n-1)-Tm(j);vector<Tm>o;
  for(int i=0;i<m;i++){I p(v[j*m+i]),q(v[(j+1)*m+i]);o.push_back(Tm(p)+f*Tm(q-p));}return o;
 }};
struct Item{int64_t v[9];};
vector<Item> bank;int64_t NP,NT,IQ;Data ds[4];
J getrow(int row,Tm h){int j=min(int(NT)-2,int(floor(h.a.m*(NT-1))));Tm f=h*Tm(double(NT-1))-Tm(j);
 J r;for(int k=0;k<9;k++){I p((double)bank[j*NP+row].v[k]/IQ,1.0001/IQ),q((double)bank[(j+1)*NP+row].v[k]/IQ,1.0001/IQ);r[k/3][k%3]=Tm(p)+f*Tm(q-p);}return r;}
ofstream bankout;
void put(Tm s){const double v[]={s.a.m,s.a.r,s.d.m,s.d.r,s.r};bankout.write((const char*)v,sizeof(v));}
void put(const V&v){for(auto&a:v)put(a);}
void put(const M&m){for(auto&a:m)put(a);}
int countok=0,total=0,deep=0;double mins=1e20,maxs=-1,maxrem=0;
void go(int orig,I left,I right,int depth,int path){
 total++;deep=max(deep,depth);
 try{
 Tm h((left+right)*I(.5),(right-left)*I(.5),0);auto ac=ds[0].get(h),old=ds[1].get(h),sh=ds[2].get(h),pa=ds[3].get(h);
 Tm v2(inv(rt(I(2)))),v6(inv(rt(I(6)))),million(inv(I(1e6)));M P{};
 P[0][0]=v2*ac[0]+v6*ac[1];P[1][1]=-v2*ac[0]+v6*ac[1];P[2][2]=Tm(-2)*v6*ac[1];
 P[0][1]=P[1][0]=v2*ac[2];P[0][2]=P[2][0]=v2*ac[3];P[1][2]=P[2][1]=v2*ac[4];
 auto A=ma(ident(),ms(old[64],ma(expm(ms(million,P)),ms(-1,ident()))));
 const Tm v1=I(400)/I(1089)+I(0,4.5e-16),v22=I(2500)/I(5041)+I(0,4.5e-16);
 vector<G> ga,gb;for(int i=0;i<32;i++){auto z=getrow(i,h);V n=unit(cross(z[1],z[2]));
     ga.push_back({z[0],mul(old[2*i],n),ms(old[2*i+1],ident()),v1});}
 for(int i=0;i<16;i++){auto z=stage(getrow(32+i,h),ga,A);V e=unit(z[1]),n=unit(cross(z[1],z[2])),f=cross(n,e);
   M m{};for(int a=0;a<3;a++)for(int b=0;b<3;b++)m[a][b]=sh[2*i]*(e[a]*e[b]-f[a]*f[b])+sh[2*i+1]*(e[a]*f[b]+f[a]*e[b]);
   gb.push_back({z[0],{},m,v22});}
 Tm area{};for(int i=78;i<NP;i++){auto z=stage(stage(getrow(i,h),ga,A),gb,ident());area=area+len(cross(z[1],z[2]));}
 Tm sc=tr(Tm(I(233334319)/I(1000000)+I(0,6.e-14))*Tm(3397)/area);
 if(tl(sc)<=0)throw 13;
 // Preserve true coefficients even if their Taylor remainder calls for later temporal subdivision.
 M A3=ident();Tm a=pa[60],b=pa[61],c=pa[62];A3[0][0]=A3[0][0]+a+b+Tm(.5)*c;A3[1][1]=A3[1][1]+a-b+Tm(.5)*c;A3[2][2]=A3[2][2]+a-c;
 A3[0][1]=A3[1][0]=pa[63];A3[0][2]=A3[2][0]=pa[64];A3[1][2]=A3[2][1]=pa[65];
 vector<Q>quad;for(int j=0;j<30;j++){auto z=stage(stage(getrow(48+j,h),ga,A),gb,ident());V n=unit(cross(z[1],z[2]));for(int k=0;k<2;k++){
     I w=I(k?72:31)/I(100);
     quad.push_back({mul(sc,z[0]),n,Tm(inv(sq(w))+I(0,8.e-14)),pa[j*2+k]});}}
 if(sc.r>1.5e-5 && depth<2)throw 14;
 int32_t head[3]={orig,depth,path};bankout.write(reinterpret_cast<const char*>(head),sizeof(head));
 put(A);put(A3);put(sc);for(auto*g:{&ga,&gb})for(auto&v:*g){put(v.c);put(v.b);put(v.bM);put(v.iv);}
 for(auto&q:quad){put(q.c);put(q.n);put(q.iv);put(q.k);}
 countok++;mins=min(mins,tl(sc));maxs=max(maxs,th(sc));maxrem=max(maxrem,sc.r);
 }catch(int ex){if(depth>=12){cerr<<"unresolved temporal denominator "<<orig<<' '<<depth<<' '<<path<<' '<<ex<<endl;throw;}
 I m=(left+right)*I(.5);go(orig,left,m,depth+1,2*path);go(orig,m,right,depth+1,2*path+1);}
}
int main(){
 ifstream p("material-time-tangents.bin",ios::binary),q("original-time-coefficients.bin",ios::binary);if(!p||!q)return 2;
 p.read((char*)&NP,8);p.read((char*)&NT,8);p.read((char*)&IQ,8);if(NP!=3475||NT!=48||IQ!=100000000)return 3;
 bank.resize(NP*NT);p.read((char*)bank.data(),sizeof(Item)*bank.size());
 for(auto&d:ds){int64_t dim[2];q.read((char*)dim,16);d.n=dim[0];d.m=dim[1];if(d.n<2||d.n>201||d.m<1||d.m>90)return 4;
     d.v.resize(d.n*d.m);q.read((char*)d.v.data(),8*d.v.size());}
 if(!p||!q||ds[0].m!=5||ds[1].m!=65||ds[2].m!=32||ds[3].m!=66)return 5;
 tab[0]=1;I step=expnear(-I(1)/I(16));for(int k=1;k<=1024;k++)tab[k]=tab[k-1]*step;
 ifstream t("phase-time-bounds.txt");bankout.open("all-certified-time-coefficients.bin",ios::binary);
 int i,l,d,r,v,orig=0;while(t>>i>>l>>d>>r>>v){go(i,I(l)/I(d),I(r)/I(v),0,0);orig++;cout<<"ORIGINAL TIME CELL "<<i<<" -> "<<countok<<" leaves"<<endl;}
 if(!t.eof()||!bankout||orig==0)return 6;
 ofstream out("complete-physical-time-coefficient-enclosure.json");out<<setprecision(17)<<"{\"original_intervals\":"<<orig<<",\"leaves\":"<<countok<<",\"nodes\":"<<total<<",\"depth\":"<<deep<<",\"scale_lower\":"<<mins<<",\"scale_upper\":"<<maxs<<",\"scale_remainder\":"<<maxrem<<"}";
 cout<<"RESULT {\"original_intervals\":"<<orig<<",\"leaves\":"<<countok<<",\"nodes\":"<<total<<",\"depth\":"<<deep<<",\"scale_lower\":"<<setprecision(17)<<mins<<",\"scale_upper\":"<<maxs<<",\"scale_remainder\":"<<maxrem<<"}"<<endl;
}
