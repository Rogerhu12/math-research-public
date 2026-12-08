// Dyadic material subdivision and a six-dimensional world-position/normal BVH.
// At a first self-contact before the one-sided focal radius the two surface
// normals are opposite. The chord equals twice the signed radius times
// each oriented normal, with opposite signs for the two endpoints.
using Box=array<I,6>;
struct Label{int patch,depth;uint64_t code;};
struct Leaf{Box b;Label label;};
struct Node{Box b;int a=-1,bindex=-1,start=0,end=0;};
vector<Cell> parents;vector<Leaf> leaves;vector<int> perm;vector<Node> nodes;
constexpr int cover_limit=16, extra_depth=16;
double rmin,rmax[2];int maxt=0;bool inward=true;
uint64_t bvh=0,coarse_pairs=0,last_tests=0,unresolved=0;ofstream pending;
Box image_box(const Cell &c){
 J x=transport(coords(hull(c))),w;for(int k=0;k<6;k++)w[k]=mat(local_matrix,x[k]);
 for(auto& a:local_gauss)linearGaussian(x,w,a);
 auto dv=compact_delta(w);for(int k=0;k<3;k++)w[k]=add(w[k],dv[k]);
 V n=cross(w[1],w[2]);I l=rt(norm2(n));Box b;
 for(int i=0;i<3;i++){b[i]=w[0][i];b[3+i]=lo(l)>0?-n[i]/l:box(-1.,1.);}
 return b;
}
pair<Cell,Cell> halves(const Cell&c,int axis){
 Cell l,h;for(int k=0;k<6;k++){auto q=divide(c.nets[k],axis);l.nets[k]=q.first;h.nets[k]=q.second;}return {l,h};
}
void cover(const Cell&c,Label l){
 Box b=image_box(c);double dx=0,dn=0;
 for(int k=0;k<3;k++){dx=max(dx,b[k].r);dn=max(dn,b[3+k].r);}
 if((dx<.115&&dn<.105)||l.depth==cover_limit){leaves.push_back({b,l});return;}
 auto q=halves(c,l.depth%2);cover(q.first,{l.patch,l.depth+1,l.code*2});
 cover(q.second,{l.patch,l.depth+1,l.code*2+1});
}
Cell recover(Label l){
 Cell c=parents[l.patch];for(int k=0;k<l.depth;k++){
     auto q=halves(c,k%2);c=(l.code>>(l.depth-1-k)&1)?q.second:q.first;}
 return c;
}
Box combine(const Box&a,const Box&b){Box x;for(int i=0;i<6;i++)x[i]=box(min(lo(a[i]),lo(b[i])),max(hi(a[i]),hi(b[i])));return x;}
int build(int l,int r){
 int key=nodes.size();nodes.emplace_back();auto b=leaves[perm[l]].b;
 for(int i=l+1;i<r;i++)b=combine(b,leaves[perm[i]].b);
 nodes[key].b=b;nodes[key].start=l;nodes[key].end=r;
 if(r-l>4){
  int ax=0;double width=-1;for(int j=0;j<6;j++){
   double s=b[j].r*(j<3?1.:1.4);if(s>width){width=s;ax=j;}}
  int m=(l+r)/2;
  nth_element(perm.begin()+l,perm.begin()+m,perm.begin()+r,[&](int i,int j){return leaves[i].b[ax].m<leaves[j].b[ax].m;});
  int a=build(l,m),c=build(m,r);nodes[key].a=a;nodes[key].bindex=c;
 }
 return key;
}
int possible(const Box&a,const Box&b,int mask){
 V d,N;for(int i=0;i<3;i++){
   if(lo(a[3+i])+lo(b[3+i])>1e-12||hi(a[3+i])+hi(b[3+i])< -1e-12)return 0;
   double l=max(lo(a[3+i]),-hi(b[3+i])),h=min(hi(a[3+i]),-lo(b[3+i]));
   if(l>h+1e-12)return 0;
   N[i]=box(l-1e-12,h+1e-12);d[i]=b[i]-a[i];}
 const I len=norm2(d),q=dot(d,N);
 for(int j=0;j<2;j++){if(!(mask&(1<<j)))continue;
  const int sg=(j==0?-1:1);I R=box(rmin-1e-10,rmax[j]+1e-10);
  if(lo(len)>hi(I(4)*I(rmax[j]+1e-10)*I(rmax[j]+1e-10))||lo(len-I(2*sg)*I(rmax[j]+1e-10)*q)>0){mask^=1<<j;continue;}
  bool ok=true;
  for(int i=0;i<3;i++){
   I n=I(2*sg)*N[i];I diff=d[i]-R*n;
   if(lo(diff)>0||hi(diff)<0){ok=false;break;}
   if(lo(n)>0||hi(n)<0){I z=d[i]/n;double l=max(lo(R),lo(z)),h=min(hi(R),hi(z));
     if(l>h){ok=false;break;}R=box(l,h);}}
  if(!ok)mask^=1<<j;
 }
 return mask;
}
void refine(const Cell&a,const Box&u,Label A,const Cell&b,const Box&v,Label B,int mask,int depth){
 last_tests++;mask=possible(u,v,mask);if(!mask)return;
 if(depth==extra_depth){unresolved++;pending<<A.patch<<" "<<A.depth<<" "<<A.code<<" "<<B.patch<<" "<<B.depth<<" "<<B.code<<" "<<mask<<"\n";return;}
 double su=0,sv=0;for(int j=0;j<6;j++){su=max(su,u[j].r);sv=max(sv,v[j].r);}
 if(su>=sv){auto z=halves(a,A.depth%2);
  refine(z.first,image_box(z.first),{A.patch,A.depth+1,A.code*2},b,v,B,mask,depth+1);
  refine(z.second,image_box(z.second),{A.patch,A.depth+1,A.code*2+1},b,v,B,mask,depth+1);
 }else{auto z=halves(b,B.depth%2);
  refine(a,u,A,z.first,image_box(z.first),{B.patch,B.depth+1,B.code*2},mask,depth+1);
  refine(a,u,A,z.second,image_box(z.second),{B.patch,B.depth+1,B.code*2+1},mask,depth+1);}
}
void visit(int x,int y,int mask){
 bvh++;const Node&A=nodes[x],&B=nodes[y];mask=possible(A.b,B.b,mask);if(!mask)return;
 if(A.a<0&&B.a<0){
  for(int i=A.start;i<A.end;i++)for(int j=B.start;j<B.end;j++){
   if(x==y&&i>j)continue;const Leaf&u=leaves[perm[i]],&v=leaves[perm[j]];
   int m=possible(u.b,v.b,mask);if(!m)continue;
   coarse_pairs++;auto c=recover(u.label);auto d=recover(v.label);refine(c,u.b,u.label,d,v.b,v.label,m,0);}
 }else if(x==y){visit(A.a,A.a,mask);visit(A.a,A.bindex,mask);visit(A.bindex,A.bindex,mask);}
 else if(B.a<0||(A.a>=0&&A.end-A.start>=B.end-B.start)){visit(A.a,y,mask);visit(A.bindex,y,mask);}
 else{visit(x,B.a,mask);visit(x,B.bindex,mask);}
}
int main(int argc,char**argv){
 if(argc!=4)return 1;int t=atoi(argv[1]),count=atoi(argv[3]);load_inputs();
 rmin=t?.08:.94835;rmax[0]=t?.929:.927;rmax[1]=t?.984:.9811;
 ifstream file("world-and-trial-patches.bin",ios::binary);
 for(int i=0;i<count;i++){
  Cell c;for(int a=0;a<6;a++)for(int b=0;b<6;b++)for(int k=0;k<4;k++){
    int64_t v;file.read((char*)&v,8);if(llabs(v)>=(1LL<<52))return 4;if(k<3)c.nets[0].a[a][b][k]=I(ldexp((double)v,-40),ldexp(1.,-40));}
  if(!file)return 5;c.nets[1]=dnet(c.nets[0],0);c.nets[2]=dnet(c.nets[0],1);c.nets[3]=dnet(c.nets[1],0);
  c.nets[4]=dnet(c.nets[1],1);c.nets[5]=dnet(c.nets[2],1);parents.push_back(c);cover(c,{i,0,0});
  if((i+1)%256==0)cout<<"DIRECTED WORLD NORMAL BOXES "<<t<<" "<<i+1<<" "<<leaves.size()<<endl;
 }
 for(int i=0;i<(int)leaves.size();i++)perm.push_back(i);build(0,perm.size());
 pending.open("remaining-remote-parallel-pairs-"+to_string(t)+".txt");
 visit(0,0,t?3:2);
 string s="{\"t\":"+to_string(t)+",\"world_normal_boxes\":"+to_string(leaves.size())+",\"tree_visits\":"+to_string(bvh)+",\"opposite_leaf_pairs\":"+to_string(coarse_pairs)+",\"refined_pairs\":"+to_string(last_tests)+",\"remaining\":"+to_string(unresolved)+"}";
 ofstream o("true-remote-parallel-end-summary-"+to_string(t)+".json");o<<s;cout<<"RESULT "<<s<<endl;
}
