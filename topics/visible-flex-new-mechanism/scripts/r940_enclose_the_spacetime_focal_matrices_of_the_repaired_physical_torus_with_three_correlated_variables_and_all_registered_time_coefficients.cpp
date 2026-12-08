
namespace live {
struct Tm{I a,d;double r;};
struct CG{array<Tm,3>c,b;array<array<Tm,3>,3>M;Tm inv;};
using Co=vector<Tm>;
second::T cv(const Tm&q){return {q.a,I(0),I(0),q.d,q.r};}
second::T next(Co const&v,int&k){return cv(v.at(k++));}
second::V vv(Co const&v,int&k){return {next(v,k),next(v,k),next(v,k)};}
second::M mm(Co const&v,int&k){return {vv(v,k),vv(v,k),vv(v,k)};}
void setup(Co const&v){int k=0;
 second::A[0]=mm(v,k);second::A[1]=mm(v,k);second::scaleSize=next(v,k);
 for(int j=0;j<2;j++){second::ga[j].clear();for(int i=0;i<(j?16:32);i++){second::G g;
   g.c=vv(v,k);g.b=vv(v,k);g.B=mm(v,k);g.inv=next(v,k);second::ga[j].push_back(g);}}
 second::quad.clear();for(int i=0;i<60;i++){second::Q q;q.c=vv(v,k);q.n=vv(v,k);q.inv=next(v,k);q.k=next(v,k);second::quad.push_back(q);}
 if(k!=int(v.size()))throw 44;
}
second::J raw(const Cell&mid,const Cell&speed){
 auto m=second::hull(mid),d=second::hull(speed);
 for(int i=0;i<6;i++)for(int k=0;k<3;k++){
     m[i][k].time=d[i][k].a;m[i][k].r=grow(m[i][k].r+second::dev(d[i][k]));
 }
 return m;
}
int dep=0,orig=0,tl=0,tp=0,reg=0;uint64_t yes=0,no=0,visit=0;
ofstream waitfile;
void process(const Cell&m,const Cell&v,int level,uint64_t path){
 visit++;try{if(second::test(raw(m,v))){yes++;return;}}catch(int){}
 if(level>=dep){no++;waitfile<<orig<<' '<<tl<<' '<<tp<<' '<<reg<<' '<<level<<' '<<path<<'\n';return;}
 const int axis=level%2;Cell ml,mr,vl,vr;
 for(int k=0;k<6;k++){auto b=divide(m.nets[k],axis);ml.nets[k]=b.first;mr.nets[k]=b.second;
   auto q=divide(v.nets[k],axis);vl.nets[k]=q.first;vr.nets[k]=q.second;}
 process(ml,vl,level+1,2*path);process(mr,vr,level+1,2*path+1);
}
void jets(Cell&w){w.nets[1]=dnet(w.nets[0],0);w.nets[2]=dnet(w.nets[0],1);w.nets[3]=dnet(w.nets[1],0);w.nets[4]=dnet(w.nets[1],1);w.nets[5]=dnet(w.nets[2],1);}
}
int main(int argc,char**argv){
 if(argc!=4)return 1;live::dep=atoi(argv[3]);if(live::dep<0||live::dep>16)return 2;
 tab[0]=1;I base=expnear(-I(1)/I(16));for(int k=1;k<=1024;k++)tab[k]=tab[k-1]*base;
 ifstream co(argv[1],ios::binary),time(argv[2]),raw("rational-film-control-bank.bin",ios::binary);if(!co||!time||!raw)return 3;
 int64_t den,nt;raw.read((char*)&den,8);raw.read((char*)&nt,8);if(nt!=48||den<=0||den>=4503599627370496LL)return 4;
 vector<int64_t>b(nt*3072*108);raw.read((char*)b.data(),8*b.size());if(!raw)return 5;
 struct Bounds{int i,l,d,r,v;};vector<Bounds> bounds;Bounds u{};while(time>>u.i>>u.l>>u.d>>u.r>>u.v)bounds.push_back(u);
 if(bounds.empty())return 6;
 vector<int> full(bounds.size());vector<array<bool,4096>> used(bounds.size());constexpr int nc=1267;int pcount=0;live::waitfile.open("pending-spacetime-focal-cells.txt");
 while(true){int32_t head[3];co.read((char*)head,12);if(co.eof()&&co.gcount()==0)break;if(!co)return 7;
  live::orig=head[0];live::tl=head[1];live::tp=head[2];int id=head[0]-bounds.front().i;
  if(id<0||id>=int(bounds.size())||bounds[id].i!=head[0]||head[1]>12||head[1]<0||head[2]<0||head[2]>=(1<<head[1]))return 8;
  const int side=1<<(12-head[1]);for(int x=head[2]*side;x<(head[2]+1)*side;x++){if(used[id][x])return 13;used[id][x]=true;}full[id]+=side;vector<live::Tm> coeff;for(int k=0;k<nc;k++){
    double v[5];co.read((char*)v,sizeof(v));for(auto x:v)if(!isfinite(x))return 9;
    if(v[1]<0||v[3]<0||v[4]<0)return 10;
    coeff.push_back({I(v[0],v[1]),I(v[2],v[3]),v[4]});}
  if(!co)return 11;live::setup(coeff);auto u=bounds[id];I l=I(u.l)/I(u.d),r=I(u.r)/I(u.v);
  I d=(r-l)/I(1<<head[1]);I mid=l+d*(I(head[2])+I(.5)),rad=d*.5;
  int j=min(46,max(0,int(floor(47*mid.m))));I a=I(47)*mid-I(j),s=I(47)*rad;
  for(int i=0;i<3072;i++){
   live::reg=i;Cell M,S;
   for(int v=0;v<108;v++){const int ii=v/18,bb=v/3%6,k=v%3;
    int64_t x=b[(j*3072+i)*108+v],y=b[((j+1)*3072+i)*108+v];
    I c=I(double(x))/I(double(den)),e=I(double(y-x))/I(double(den));
    M.nets[0].a[ii][bb][k]=c+a*e;S.nets[0].a[ii][bb][k]=s*e;}
   live::jets(M);live::jets(S);live::process(M,S,0,0);
  }
  pcount++;cout<<"WHOLE MATERIAL TIME TAYLOR "<<live::orig<<' '<<live::tl<<' '<<live::tp<<' '<<live::visit<<' '<<live::no<<endl;
 }
 for(auto q:full)if(q!=4096)return 12;
 ofstream out("complete-spacetime-focal-status.json");out<<"{\"original\":"<<full.size()<<",\"actual_time_slabs\":"<<pcount<<",\"nodes\":"<<live::visit<<",\"certified\":"<<live::yes<<",\"pending\":"<<live::no<<",\"depth\":"<<live::dep<<"}";
 cout<<"RESULT {\"original\":"<<full.size()<<",\"actual_time_slabs\":"<<pcount<<",\"nodes\":"<<live::visit<<",\"certified\":"<<live::yes<<",\"pending\":"<<live::no<<",\"depth\":"<<live::dep<<"}"<<endl;
}
