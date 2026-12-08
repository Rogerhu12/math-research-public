vector<Directional> free_fields;
int endpoint,part_count=0,deepest_seen=0;
double global_slope=0;
I physical_width;
J moved(const J&raw){
 J a=offset_first(raw_shape(raw)),v{},b{};
 if(!endpoint){for(int k=0;k<3;k++)v[k]=mul(scale0,a[k]);}
 else{a=repair_map(gauss_map(a),scale1);for(int k=0;k<3;k++)v[k]=mul(scale2,a[k]);}
 b=v;for(const auto &g:free_fields){
  V d=sub(v[0],g.c);I z=dot(d,g.e),iv=inv(sq(physical_width));I q0=I(1)-iv*norm2(d);if(hi(q0)<=0)continue;
  I q=positive(q0),q2=q*q,q4=q2*q2,q5=q4*q,g0=I(.5)*z*z;
  b[0]=add(b[0],mul(g.v*q5*g0,g.n));
  for(int k=1;k<3;k++)b[k]=add(b[k],mul(g.v*(q5*z*dot(g.e,v[k])-I(10)*g0*q4*iv*dot(d,v[k])),g.n));
 }return b;
}
double speed_leaf(const Cell&c,double x0,double x1,double y0,double y1){
 J b=moved(hull(c));V N=cross(b[1],b[2]);I D=norm2(N);if(lo(D)<=0)throw 50;
 double upper=0.;
 for(int i=floor(x0);i<ceil(x1);i++)for(int j=floor(y0);j<ceil(y1);j++){
  double l=max(0.,x0-i),r=min(1.,x1-i),bot=max(0.,y0-j),top=min(1.,y1-j);
  int a1=(i+1)%nu,b1=(j+1)%nv;I g00=phi[0][i][j],g10=phi[0][a1][j],g11=phi[0][a1][b1],g01=phi[0][i][b1];
  for(int k=0;k<2;k++){if((!k&&r<bot)||(k&&l>top))continue;
   I gu=k?g11-g01:g10-g00,gv=I(2)*(k?g01-g00:g11-g10);
   upper=max(upper,hi(rt(norm2(sub(mul(gv,b[1]),mul(gu,b[2])))/D)));
  }
 }return upper;
}
void walk(const Cell&c,double x0,double x1,double y0,double y1,int depth){
 deepest_seen=max(deepest_seen,depth);
 try{double q=speed_leaf(c,x0,x1,y0,y1);if(q<=1.095||depth>=23){part_count++;global_slope=max(global_slope,q);return;}}catch(int){if(depth>=23)throw;}
 Cell l,r;for(int k=0;k<6;k++){auto d=divide(c.nets[k],depth%2);l.nets[k]=d.first;r.nets[k]=d.second;}
 if(depth%2){double m=(y0+y1)/2;walk(l,x0,x1,y0,m,depth+1);walk(r,x0,x1,m,y1,depth+1);}
 else{double m=(x0+x1)/2;walk(l,x0,m,y0,y1,depth+1);walk(r,m,x1,y0,y1,depth+1);}
}
V interval_net(const Net&n){
 V v;for(int k=0;k<3;k++){double l=1e100,h=-l;for(int i=0;i<n.na;i++)for(int j=0;j<n.nb;j++){l=min(l,lo(n.a[i][j][k]));h=max(h,hi(n.a[i][j][k]));}v[k]=box(l,h);}return v;
}
int main(int argc,char**argv){
 if(argc!=2)return 2;endpoint=atoi(argv[1]);read_parameters();nets();
 ifstream sc("all-terminal-scale-factors.txt");scale0=readI(sc);scale1=readI(sc);scale2=readI(sc);if(!sc)return 3;
 ifstream ad("two-new-parabolic-end-shapes.txt");int n;ad>>n;physical_width=readI(ad);
 for(int i=0;i<n;i++){Directional q;q.c=readV(ad);q.n=readV(ad);q.e=readV(ad);q.v=readI(ad);free_fields.push_back(q);}if(!ad)return 4;
 ifstream pot("new-independent-distance-potential.bin",ios::binary);pot.read((char*)phi[0],sizeof(phi[0]));if(!pot)return 5;
 vector<array<J,2>> jets(patches.size());for(int i=0;i<(int)patches.size();i++)for(int j=0;j<2;j++)for(int k=0;k<6;k++)jets[i][j][k]=interval_net(dnet(patches[i].nets[k],j));
 ifstream f("true-released-path-and-chord-requests.txt");int count;f>>count;I path_len;double near=1e90,far=0.;V anchor{};
 for(int row=0;row<count;row++){
  int kind,i,j;f>>kind>>i>>j;int id=i*32+j;
  I x=readI(f),y=readI(f),dx=readI(f),dy=readI(f);J c=point(patches[id],x,y);
  I ex(0.,grow(max(abs(lo(dx)),abs(hi(dx)))*.5)),ey(0.,grow(max(abs(lo(dy)),abs(hi(dy)))*.5));
  for(int k=0;k<6;k++)c[k]=add(c[k],add(mul(ex,jets[id][0][k]),mul(ey,jets[id][1][k])));
  J w=moved(c);
  if(kind==0)anchor=w[0];
  if(kind==1){V v=add(mul(dx,w[1]),mul(dy,w[2]));path_len=path_len+rt(norm2(v));}
  if(kind==2){I l=rt(norm2(sub(w[0],anchor)));near=min(near,lo(l));far=max(far,hi(l));}
 }if(!f)return 6;
 for(int i=0;i<96;i++)for(int j=0;j<32;j++)walk(patches[i*32+j],i,i+1,2*j,2*(j+1),0);
 ofstream out("full-independent-endpoint-bounds.txt");out<<(long long)ceil(hi(path_len)*1e9+3)<<" "<<(long long)ceil(global_slope*1e9+3)<<" "<<(long long)floor(near*1e9-3)<<" "<<(long long)ceil(far*1e9+3)<<" "<<part_count<<" "<<deepest_seen<<"\n";
}
