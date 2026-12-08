// A true short double-normal chord has two independent surface material coordinates.
// Use four actual Taylor variables for the remaining distant pairs.
using TF=second::T;
struct QuadVar {I a;array<I,4> b{};double r=0;};
inline double magI(I z){return max(hi(z),-lo(z));}
inline double range4(const QuadVar&z){return grow(z.r+magI(z.b[0])+magI(z.b[1])+magI(z.b[2])+magI(z.b[3]));}
inline QuadVar ext(const TF&a,int side){QuadVar z;z.a=a.a;z.b[2*side]=a.x;z.b[2*side+1]=a.y;z.r=a.r;return z;}
inline QuadVar add4(QuadVar a,const QuadVar&b){a.a=a.a+b.a;for(int i=0;i<4;i++)a.b[i]=a.b[i]+b.b[i];a.r=grow(a.r+b.r);return a;}
inline QuadVar neg4(QuadVar a){a.a=-a.a;for(auto&x:a.b)x=-x;return a;}
inline QuadVar mul4(const QuadVar&a,const QuadVar&b){QuadVar z;z.a=a.a*b.a;
 for(int i=0;i<4;i++)z.b[i]=a.a*b.b[i]+a.b[i]*b.a;
 z.r=grow(magI(a.a)*b.r+magI(b.a)*a.r+range4(a)*range4(b));return z;}
inline I range(const QuadVar&a){return a.a+I(0,range4(a));}
struct Packet {array<second::V,4> v;array<V,4>broad;double width;};
struct Key {int root,depth;uint32_t path;uint64_t ord()const{return (uint64_t(root+1)<<32)+(1ULL<<depth)+path;}};
std::vector<Cell> bases;std::unordered_map<uint64_t,Packet> packets;
inline Cell restricted(Key key){
 Cell c=bases[key.root];
 for(int i=0;i<key.depth;i++){int side=(key.path>>(key.depth-i-1))&1;
   for(auto&net:c.nets){auto d=divide(net,i%2);net=side?d.second:d.first;}}
 return c;}
Packet& price(Key k){
 auto id=k.ord();auto iter=packets.find(id);if(iter!=packets.end())return iter->second;
 Cell c=restricted(k);auto raw=second::hull(c);auto y=second::transport(second::coords(raw));
 Packet p;p.v={raw[0],y[0],y[1],y[2]};p.width=0;
 for(int i=0;i<4;i++)for(int j=0;j<3;j++){auto z=p.v[i][j];
   p.broad[i][j]=box(second::lo(z),second::hi(z));
   if(i==1)p.width+=p.broad[i][j].r;}
 return packets.emplace(id,p).first->second;
}
uint64_t countall=0,nearcount=0,distcount=0,tancount=0,remain=0;
ofstream output;
inline bool immediate(const Packet&A,const Packet&B){
 auto raw=sub(A.broad[0],B.broad[0]);
 if(hi(norm2(raw))<3.0625){nearcount++;return true;}
 auto d=sub(A.broad[1],B.broad[1]);const I target=I(18967)/I(10000);
 if(lo(norm2(d))>hi(sq(target))){distcount++;return true;}
 for(const Packet*S:{&A,&B})for(int j=2;j<4;j++){auto z=dot(d,S->broad[j]);if(lo(z)>0||hi(z)<0){tancount++;return true;}}
 array<QuadVar,3> D;QuadVar L;
 for(int j=0;j<3;j++){D[j]=add4(ext(A.v[1][j],0),neg4(ext(B.v[1][j],1)));L=add4(L,mul4(D[j],D[j]));}
 if(lo(range(L))>hi(sq(target))){distcount++;return true;}
 for(int s=0;s<2;s++){const auto& P=s?B:A;
   for(int i=2;i<4;i++){QuadVar z;for(int j=0;j<3;j++)z=add4(z,mul4(D[j],ext(P.v[i][j],s)));
     I y=range(z);if(lo(y)>0||hi(y)<0){tancount++;return true;}}}
 return false;
}
void solve(Key a,Key b,int lim){
 countall++;if(a.ord()>b.ord())swap(a,b);
 // unordered_map preserves references on rehash in C++17.
 auto&A=price(a);auto&B=price(b);if(immediate(A,B))return;
 if(a.depth>=lim&&b.depth>=lim){remain++;output<<a.root<<' '<<a.depth<<' '<<a.path<<' '<<b.root<<' '<<b.depth<<' '<<b.path<<'\n';return;}
 if(b.depth>=lim||(a.depth<lim&&A.width>=B.width)){solve({a.root,a.depth+1,a.path*2},b,lim);solve({a.root,a.depth+1,a.path*2+1},b,lim);}
 else{solve(a,{b.root,b.depth+1,b.path*2},lim);solve(a,{b.root,b.depth+1,b.path*2+1},lim);}
}
int main(int argc,char**argv){
 if(argc!=4)return 2;int start=atoi(argv[1]),end=atoi(argv[2]),limit=atoi(argv[3]);
 tab[0]=1;I decay=expnear(-I(1)/I(16));for(int k=1;k<=1024;k++)tab[k]=tab[k-1]*decay;
 @LOAD@
 second::init();ifstream p("raw-rational-world-net.bin",ios::binary);int64_t den=0;p.read((char*)&den,8);
 for(int i=0;i<3072;i++){Cell c;int64_t raw[108];p.read((char*)raw,sizeof raw);
  for(int a=0;a<6;a++)for(int b=0;b<6;b++)for(int k=0;k<3;k++){
     int64_t x=raw[(6*a+b)*3+k];if(llabs(x)>=(1LL<<52)||den>=(1LL<<52))return 6;
     c.nets[0].a[a][b][k]=I((double)x)/I((double)den);}
  c.nets[1]=dnet(c.nets[0],0);c.nets[2]=dnet(c.nets[0],1);c.nets[3]=dnet(c.nets[1],0);
  c.nets[4]=dnet(c.nets[1],1);c.nets[5]=dnet(c.nets[2],1);bases.push_back(c);}
 if(!p)return 7;output.open("unresolved-initial-double-normal-chord-pairs.txt");
 for(int a=start*32;a<end*32;a++){for(int b=a;b<3072;b++)solve({a,0,0},{b,0,0},limit);
 if(a%32==31)cout<<"TRUE DOUBLE NORMAL ROW "<<a/32<<" "<<countall<<" "<<remain<<" "<<packets.size()<<endl;}
 ofstream o("whole-initial-double-normal-chord-validation.json");o<<"{\"range\":["<<start<<","<<end<<"],\"nodes\":"<<countall<<",\"no_short_raw_chord\":"<<nearcount<<",\"large_distance\":"<<distcount<<",\"nonorthogonal\":"<<tancount<<",\"unresolved\":"<<remain<<",\"unique_cells\":"<<packets.size()<<"}";
 o.close();cout<<"RESULT "<<ifstream("whole-initial-double-normal-chord-validation.json").rdbuf()<<endl;
}
