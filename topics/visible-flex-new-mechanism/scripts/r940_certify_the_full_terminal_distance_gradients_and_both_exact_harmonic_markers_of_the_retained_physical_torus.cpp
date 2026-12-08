
vector<G> newer;
struct Directional {V c,n,e;I v;};vector<Directional> last;
I areaRef,scale0,scale1,scale2;constexpr int nu=192,nv=96;
double phi[2][nu][nv];
J raw_shape(const J&x){
 J a=transport(x),w;for(int k=0;k<6;k++)w[k]=mat(local_matrix,a[k]);
 for(const auto&g:local_gauss)linearGaussian(a,w,g);
 J d=compact_delta(w);for(int k=0;k<6;k++)w[k]=add(w[k],d[k]);return w;
}
J offset_first(const J&w,I*trace0=nullptr){
 V C=cross(w[1],w[2]);I D=norm2(C),jac=rt(D);if(lo(jac)<=0||lo(D)<=0)throw 1;
 V n=mul(-inv(jac),C);I g=norm2(w[1]),f=dot(w[1],w[2]),h=norm2(w[2]);
 I B[2][2]={{dot(w[3],n),dot(w[4],n)},{dot(w[4],n),dot(w[5],n)}};
 if(trace0)*trace0=jac*(I(1)-offset*(h*B[0][0]-I(2)*f*B[0][1]+g*B[1][1])/D);
 J a{};a[0]=add(w[0],mul(offset,n));
 for(int j=0;j<2;j++){
  I k=(h*B[j][0]-f*B[j][1])/D,l=(g*B[j][1]-f*B[j][0])/D;
  a[j+1]=sub(w[j+1],mul(offset,add(mul(k,w[1]),mul(l,w[2]))));
 }
 return a;
}
J gauss_map(const J&a){
 J b=a;for(const auto&g:newer){
  V d=sub(a[0],g.c);I q=gaussian(-I(.5)*g.inv*norm2(d));
  b[0]=add(b[0],mul(q,g.b));
  for(int k=1;k<=2;k++)b[k]=sub(b[k],mul(q*g.inv*dot(d,a[k]),g.b));
 }return b;
}
J repair_map(const J&v,I scale){
 J a{},b{};for(int k=0;k<3;k++)a[k]=b[k]=mul(scale,v[k]);
 for(const auto&g:last){
  V d=sub(a[0],g.c);I x=dot(d,g.e),q0=I(1)-norm2(d)/(I(.55)*I(.55));
  if(hi(q0)<=0)continue;I q=positive(q0),q2=q*q,q4=q2*q2,q5=q4*q,s=I(.5)*x*x;
  b[0]=add(b[0],mul(g.v*q5*s,g.n));
  for(int k=1;k<=2;k++)b[k]=add(b[k],mul(g.v*(q5*x*dot(g.e,a[k])-I(10)*s*q4*dot(d,a[k])/(I(.55)*I(.55))),g.n));
 }return b;
}
I area(const J&x){return rt(norm2(cross(x[1],x[2])));}
void read_parameters(){
 tab[0]=1;I decay=expnear(-I(1)/I(16));for(int k=1;k<=1024;k++)tab[k]=tab[k-1]*decay;
 ifstream f("true-world-intervals.txt");A[0]=readM(f);A[1]=readM(f);scaleSize=readI(f);
 for(int i=0;i<2;i++){int m;f>>m;nonzero_gaussians(ga[i],m,f);}
 int m;f>>m;for(int i=0;i<m;i++){Q q;q.c=readV(f);q.n=readV(f);q.inv=readI(f);q.k=readI(f);if(q.k.m!=0||q.k.r!=0)quad.push_back(q);}if(!f)throw 4;
 ifstream b("real-local-field.txt");local_matrix=readM(b);b>>m;nonzero_gaussians(local_gauss,m,b);if(!b)throw 5;
 ifstream h("compact-repair-sites.txt");h>>m;for(int i=0;i<m;i++){
  CompactSite q;q.c=readV(h);q.n=readV(h);q.value=readI(h);q.quad=readI(h);q.iv=readI(h);q.iq=readI(h);sites.push_back(q);}
 if(!h)throw 6;
 ifstream v("two-final-fields-for-the-distance.txt");v>>m;nonzero_gaussians(newer,m,v);
 v>>m;for(int i=0;i<m;i++){Directional a;a.c=readV(v);a.n=readV(v);a.e=readV(v);a.v=readI(v);last.push_back(a);}
 if(!v)throw 7;
}
using N6=array<I,6>;
N6 weights(int k,I s){
 N6 b{};b[0]=1;I u=I(1)-s;
 for(int n=1;n<=k;n++){for(int j=n;j>0;j--)b[j]=u*b[j]+s*b[j-1];b[0]=u*b[0];}return b;
}
J point(const Cell& c,I u,I v){
 J w{};for(int k=0;k<6;k++){const auto&q=c.nets[k];auto a=weights(q.na-1,u),b=weights(q.nb-1,v);
  for(int i=0;i<q.na;i++)for(int j=0;j<q.nb;j++)w[k]=add(w[k],mul(a[i]*b[j],q.a[i][j]));
 }return w;
}
vector<Cell> patches;
void nets(){
 ifstream f("world-and-trial-patches.bin",ios::binary);
 for(int i=0;i<96*32;i++){
  Cell c;for(int x=0;x<6;x++)for(int y=0;y<6;y++)for(int k=0;k<4;k++){int64_t a;f.read((char*)&a,8);if(llabs(a)>=(1LL<<52))throw 8;if(k<3)c.nets[0].a[x][y][k]=I(ldexp((double)a,-40),ldexp(1.,-40));}
  c.nets[1]=dnet(c.nets[0],0);c.nets[2]=dnet(c.nets[0],1);c.nets[3]=dnet(c.nets[1],0);c.nets[4]=dnet(c.nets[1],1);c.nets[5]=dnet(c.nets[2],1);
  patches.push_back(c);
 }if(!f)throw 9;
}
void write_interval(ofstream&out,I a){
 double m=1099511627776.;long long l=(long long)floor(lo(a)*m-2),h=(long long)ceil(hi(a)*m+2);
 if(llabs(l)>=(1LL<<52)||llabs(h)>=(1LL<<52))throw 11;out<<l<<" "<<h<<"\n";
}
void normalization(int t){
 ifstream f("all-actual-endpoint-quadrature-arguments.txt");int count;f>>count;I numerator=0,denom=0;int nr=0,nd=0;
 vector<J>stage;
 for(int k=0;k<count;k++){
  int mode,i,j;f>>mode>>i>>j;I u=readI(f),v=readI(f),trace;
  J y=offset_first(raw_shape(point(patches[i*32+j],u,v)),&trace);
  if(mode==1){numerator=numerator+trace;nr++;}else{auto z=gauss_map(y);denom=denom+area(z);nd++;if(t)stage.push_back(z);}
 }if(!f||nd!=99*57)throw 10;
 if(!t){if(nr!=193*95)throw 12;areaRef=numerator/I(nr);scale0=rt(areaRef/(denom/I(nd)));
  ofstream a("initial-exact-area-rule.txt");write_interval(a,areaRef);write_interval(a,scale0);return;}
 ifstream a("initial-exact-area-rule.txt");areaRef=readI(a);scale0=readI(a);if(!a)throw 13;
 scale1=rt(areaRef/(denom/I(nd)));I check=0;
 for(const auto&z:stage)check=check+area(repair_map(z,scale1));scale2=rt(areaRef/(check/I(nd)));
 ofstream b("all-terminal-scale-factors.txt");write_interval(b,scale0);write_interval(b,scale1);write_interval(b,scale2);
}

long long leaf=0,bad=0,visited=0;double peak[2]={0.,0.};int deep=0;
I outward_slope(const J&y,I a,I b){
 V t=cross(y[1],y[2]);I det=norm2(t);if(lo(det)<=0)throw 14;
 I direct=rt(norm2(sub(mul(b,y[1]),mul(a,y[2])))/det);
 auto &u=y[1],&v=y[2];double e=0,f=0,g=0;for(int k=0;k<3;k++){e+=u[k].m*u[k].m;f+=u[k].m*v[k].m;g+=v[k].m*v[k].m;}
 double D=e*g-f*f;if(D<=0)return direct;
 double p=(g*a.m-f*b.m)/D,q=(e*b.m-f*a.m)/D;
 V w;for(int k=0;k<3;k++)w[k]=I(p*u[k].m+q*v[k].m);
 I x=a-dot(w,u),z=b-dot(w,v);I local=rt(norm2(w))+rt(norm2(sub(mul(z,u),mul(x,v)))/det);
 return hi(local)<hi(direct)?local:direct;
}
array<double,2> speeds(const Cell&c,double x0,double x1,double y0,double y1){
 J a=offset_first(raw_shape(hull(c)));
 J b=repair_map(gauss_map(a),scale1);
 for(int k=0;k<3;k++){a[k]=mul(I(997644448259.)/I(1e12),a[k]);b[k]=mul(scale2/scale0,b[k]);}
 array<double,2> mx{};
 for(int i=(int)floor(x0);i<(int)ceil(x1);i++)for(int j=(int)floor(y0);j<(int)ceil(y1);j++){
  int I1=(i+1)%nu,J1=(j+1)%nv;
  double left=max(0.,x0-i),right=min(1.,x1-i),bot=max(0.,y0-j),top=min(1.,y1-j);
  for(int t=0;t<2;t++){if((t==0&&right<bot)||(t==1&&left>top))continue;
   for(int m=0;m<2;m++){I p0=I(phi[m][i][j]),p1=I(phi[m][I1][j]),p2=I(phi[m][i][J1]),p3=I(phi[m][I1][J1]);
    I u=I(2)*(t==0?p1-p0:p3-p2),v=I(3)*(t==0?p3-p1:p2-p0);
    mx[m]=max(mx[m],hi(outward_slope(m?b:a,u,v)));
   }
  }
 }return mx;
}
void check(const Cell&c,double x0,double x1,double y0,double y1,int depth){
 visited++;deep=max(deep,depth);
 try{auto vmax=speeds(c,x0,x1,y0,y1);
  if((vmax[0]<=1.0144&&vmax[1]<=1.0085)||depth>=25){leaf++;if(vmax[0]>1.0144||vmax[1]>1.0085)bad++;
   for(int m=0;m<2;m++)peak[m]=max(peak[m],vmax[m]);return;}}
 catch(int){if(depth>=25)throw;}
 Cell L,R;int a=depth%2;for(int k=0;k<6;k++){auto c2=divide(c.nets[k],a);L.nets[k]=c2.first;R.nets[k]=c2.second;}
 double xm=(x0+x1)/2,ym=(y0+y1)/2;
 if(a){check(L,x0,x1,y0,ym,depth+1);check(R,x0,x1,ym,y1,depth+1);}
 else{check(L,x0,xm,y0,y1,depth+1);check(R,xm,x1,y0,y1,depth+1);}
}
int main(int argc,char**argv){
 if(argc!=3)return 1;read_parameters();nets();
 if(string(argv[1])=="scale"){normalization(atoi(argv[2]));return 0;}
 ifstream s("all-terminal-scale-factors.txt");scale0=readI(s);scale1=readI(s);scale2=readI(s);if(!s)return 15;
 ifstream f("true-periodic-distance-potentials.bin",ios::binary);f.read((char*)phi,sizeof(phi));if(!f)return 16;
 int part=atoi(argv[2]);for(int i=24*part;i<24*(part+1);i++){
  for(int j=0;j<32;j++)check(patches[i*32+j],2*i,2*(i+1),3*j,3*(j+1),0);
  cout<<"PHYSICAL LIPSCHITZ ROW "<<i<<" "<<leaf<<" "<<bad<<" "<<peak[0]<<" "<<peak[1]<<endl;
 }
 ofstream out("complete-terminal-distance-gradient-certificate.txt");out<<leaf<<" "<<bad<<" "<<deep<<"\n";
 for(int m=0;m<2;m++){long long v=(long long)ceil(peak[m]*1e10+2);out<<v<<"\n";}
 return 0;
}
