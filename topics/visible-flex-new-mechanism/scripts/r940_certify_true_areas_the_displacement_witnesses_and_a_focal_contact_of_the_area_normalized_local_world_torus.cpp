
// Real-centered complex discs use the same outward + and * as real balls.
using V=array<I,3>;using M=array<V,3>;using J=array<V,3>;
double mag(I a){return grow(abs(a.m)+a.r);}
V add(V a,V b){for(int j=0;j<3;j++)a[j]=a[j]+b[j];return a;}
V sub(V a,V b){for(int j=0;j<3;j++)a[j]=a[j]-b[j];return a;}
V times(I c,V a){for(auto &x:a)x=x*c;return a;}
I dot(V a,V b){return (a[0]*b[0]+a[1]*b[1])+a[2]*b[2];}
V cross(V a,V b){return {a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};}
V mv(M a,V v){return {dot(a[0],v),dot(a[1],v),dot(a[2],v)};}
I readI(istream &f){int64_t a,b;f>>a>>b;if(llabs(a)>=(1LL<<52)||llabs(b)>=(1LL<<52)||a>b)throw 1;
 if(a==b)return I(ldexp((double)a,-40));return box(ldexp((double)a,-40),ldexp((double)b,-40));}
V readV(istream &f){V a;for(auto &x:a)x=readI(f);return a;}
M readM(istream &f){M a;for(auto &x:a)x=readV(f);return a;}
double expup(double x){if(x<=0)return hi(exppoint(x));if(x>32)throw 2;return ldexp(1.,(int)ceil(x/.69+1e-12));}
I cexp(I x){
 if(x.m>0)throw 3;
 auto a=exppoint(x.m);
 // |exp(m+z)-exp(m)| <= |z| exp(m+|z|), also for complex z.
 return I(a.m,grow(a.r+grow(x.r*expup(hi(x)))));
}
struct G{V c,b;M B;I inv;};struct Q{V c,n;I inv,k;};
vector<G> gs[2];vector<Q> qs;M A[2];I sc;
J stage(const J &w,const M &a,const vector<G>& g){
 J v;for(int j=0;j<3;j++)v[j]=mv(a,w[j]);
 for(const auto &r:g){auto y=sub(w[0],r.c),b=add(r.b,mv(r.B,y));auto f=cexp(I(-.5)*r.inv*dot(y,y));
  v[0]=add(v[0],times(f,b));for(int j=1;j<3;j++)v[j]=add(v[j],times(f,sub(mv(r.B,w[j]),times(r.inv*dot(y,w[j]),b))));}
 return v;
}
M locally;vector<G> bump;
J world(J w){
 M id{};for(int k=0;k<3;k++)id[k][k]=1;
 auto v=stage(stage(w,A[0],gs[0]),id,gs[1]);J z;
 for(int k=0;k<3;k++){v[k]=times(sc,v[k]);z[k]=mv(A[1],v[k]);}
 for(auto &q:qs){V d=sub(v[0],q.c),p=sub(d,times(dot(d,q.n),q.n));I f=dot(p,p)*I(.5),g=q.k*cexp(I(-.5)*q.inv*dot(d,d));auto grad=sub(p,times(f*q.inv,d));
  z[0]=add(z[0],times(g*f,q.n));for(int j=1;j<3;j++)z[j]=add(z[j],times(g*dot(grad,v[j]),q.n));}
 return stage(z,locally,bump);
}
struct Net{I a[6][6][4];};
I K[6][6];int choose(int n,int k){int o=1;for(int i=0;i<k;i++)o=o*(n-i)/(i+1);return o;}
void makeK(){
 for(int k=0;k<=5;k++)for(int i=0;i<=5;i++){int v=0;
   for(int j=0;j<=5-k;j++)for(int h=0;h<=k;h++)if(i==j+h)v+=choose(5,k)*choose(5-k,j)*choose(k,h)*((k-h)%2?-1:1);
   K[k][i]=ldexp((double)v,-(5-k));}
}
void monomial(Net& n){Net m{},o{};
 for(int a=0;a<6;a++)for(int b=0;b<6;b++)for(int j=0;j<4;j++)for(int k=0;k<6;k++)m.a[a][b][j]=m.a[a][b][j]+K[a][k]*n.a[k][b][j];
 for(int a=0;a<6;a++)for(int b=0;b<6;b++)for(int j=0;j<4;j++)for(int k=0;k<6;k++)o.a[a][b][j]=o.a[a][b][j]+K[b][k]*m.a[a][k][j];n=o;
}
double real_lower=0;
double energy(const Net &n,I u,I v,bool bounded){
 J raw{};I dx,dy;
 // Analytic power series centered on the effective original patch, whose
 // coordinates are [-1/2,1/2]^2. Each knot side has its own exact extension.
 for(int j=0;j<4;j++){I val,ax,ay;
   for(int k=5;k>=0;k--){I f,d;
     for(int b=5;b>=0;b--){d=d*v+f;f=f*v+n.a[k][b][j];}
     ax=ax*u+val;val=val*u+f;ay=ay*u+d;}
   if(j==3){dx=ax;dy=ay;}else{raw[0][j]=val;raw[1][j]=ax;raw[2][j]=ay;}
 }
 auto w=world(raw);auto N=cross(w[1],w[2]);I sqn=dot(N,N);
 // Positive disc excludes zero and the negative half-axis, giving one
 // holomorphic square root agreeing with the real area element.
 if(lo(sqn)<=0)throw 4;
 if(!bounded){I z=rt(sqn);real_lower=lo(z);return hi(z);}
 return hi(rt(I(mag(sqn))));
}
I nodes[8],wt[8];uint64_t leaves=0,visits=0,quad=0;int deepest=0;
I tot,errsum;
void go(const Net&n,double u,double v,double x,double y,int lev){
 visits++;deepest=max(deepest,lev);double M=-1.,a=0;
 try{M=energy(n,I(u,grow(3*x)),I(v,grow(3*y)),true);
     a=energy(n,I(u),I(v),false);}catch(int){M=-1;}
 // On a coordinate disc of radius 3 (relative to a real half-width), the
 // degree-15 Taylor tail is <= M*(1/3)^16/(1-1/3). Positive Gauss weights
 // and exactness give twice this tail per coordinate.
 double rem=M<0?1e40:grow(6.*M/43046721.);
 if(M>=0 && rem<.00004*max(a,1e-8)){
     I Q=0;
     try{for(int i=0;i<8;i++)for(int j=0;j<8;j++){double h=energy(n,I(u)+I(x)*nodes[i],I(v)+I(y)*nodes[j],false);Q=Q+wt[i]*wt[j]*box(real_lower,h); }}catch(int){M=-1;}
     if(M>=0){I ar=4*x*y;tot=tot+ar*(Q+I(0,rem));errsum=errsum+ar*I(rem);leaves++;quad+=64;return;}
 }
 if(lev>=22){cerr<<"unresolved holomorphic patch "<<u<<" "<<v<<" "<<x<<" "<<y<<" "<<M<<" "<<a<<endl;throw 10;}
 // Compare one-axis disc bounds before deciding which genuine angle to refine.
 double mx=1e90,my=1e90;
 try{mx=energy(n,I(u,grow(3*x)),I(v),true);}catch(int){}
 try{my=energy(n,I(u),I(v,grow(3*y)),true);}catch(int){}
 bool split=(mx==my?lev%2==0:mx>my);
 if(split){go(n,u-x/2,v,x/2,y,lev+1);go(n,u+x/2,v,x/2,y,lev+1);}
 else{go(n,u,v-y/2,x,y/2,lev+1);go(n,u,v+y/2,x,y/2,lev+1);}
}
int main(int argc,char**argv){
 if(argc!=4)return 1;int t=atoi(argv[1]),part=atoi(argv[2]),count=atoi(argv[3]);makeK();
 tab[0]=1;I dd=expnear(-I(1)/I(16));for(int k=1;k<=1024;k++)tab[k]=tab[k-1]*dd;
 ifstream g("gauss8.txt");for(int i=0;i<8;i++){int64_t a,b,c,d;g>>a>>b>>c>>d;nodes[i]=box(ldexp((double)a,-50),ldexp((double)b,-50));wt[i]=box(ldexp((double)c,-50),ldexp((double)d,-50));}if(!g)return 2;
 ifstream c("true-world-intervals.txt");A[0]=readM(c);A[1]=readM(c);sc=readI(c);
 for(int j=0;j<2;j++){int n;c>>n;for(int i=0;i<n;i++){G q;q.c=readV(c);q.b=readV(c);q.B=readM(c);q.inv=readI(c);double m=0;
   for(auto w:q.b)m+=abs(w.m)+w.r;for(auto row:q.B)for(auto w:row)m+=abs(w.m)+w.r;if(m>0)gs[j].push_back(q);}}
 int m;c>>m;for(int i=0;i<m;i++){Q q;q.c=readV(c);q.n=readV(c);q.inv=readI(c);q.k=readI(c);if(q.k.m!=0||q.k.r!=0)qs.push_back(q);}if(!c)return 3;
 ifstream f("real-local-field.txt");locally=readM(f);int countB;f>>countB;
 for(int i=0;i<countB;i++){G q;q.c=readV(f);q.b=readV(f);q.B=readM(f);q.inv=readI(f);bump.push_back(q);}if(!f||countB!=18)return 13;
 ifstream src("world-and-trial-patches.bin",ios::binary);
 for(int row=0;row<count;row++){Net n;for(int a=0;a<6;a++)for(int b=0;b<6;b++)for(int k=0;k<4;k++){
   int64_t p;src.read((char*)&p,8);n.a[a][b][k]=I(ldexp((double)p,-40),ldexp(1.,-40));}
   if(!src)return 4;monomial(n);go(n,0.,0.,.5,.5,0);
   if((row+1)%128==0)cout<<"TRUE ENERGY PART "<<t<<" "<<part<<" "<<row+1<<" "<<leaves<<" "<<hi(tot)<<endl;
 }
 int64_t upper=(int64_t)ceil(grow(hi(tot))*1.e12+1);int64_t lower=(int64_t)floor(lo(tot)*1.e12-1);string text="{\"lower_times_1e12\":"+to_string(lower)+",\"phase_sixteenths\":"+to_string(t)+",\"part\":"+to_string(part)+",\"upper_times_1e12\":"+to_string(upper)+",\"whole_knot_patches\":"+to_string(count)+",\"leaves\":"+to_string(leaves)+",\"gauss_points\":"+to_string(quad)+",\"deepest\":"+to_string(deepest)+"}";
 ofstream out("complete-physical-area-"+to_string(t)+"-"+to_string(part)+".json");out<<text;cout<<"RESULT "<<text<<endl;
}
