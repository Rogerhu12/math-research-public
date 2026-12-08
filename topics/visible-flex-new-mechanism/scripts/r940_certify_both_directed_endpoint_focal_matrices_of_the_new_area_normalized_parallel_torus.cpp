// The actual second-coordinate transformation from the baseline interval
// engine is applied to the rational patch before every ambient physical map.
constexpr int maximum_depth=18;
I ri,ro;
struct Verdict{bool good=false,bad=false;};
Verdict test_jets(J raw){
 J v=transport(coords(raw)),w;
 for(int i=0;i<6;i++)w[i]=mat(local_matrix,v[i]);for(const auto& b:local_gauss)linearGaussian(v,w,b);
 J d=compact_delta(w);for(int i=0;i<6;i++)w[i]=add(w[i],d[i]);
 V n=cross(w[1],w[2]);I length=rt(norm2(n));if(lo(length)<=0)return {};
 I a=norm2(w[1]),b=dot(w[1],w[2]),c=norm2(w[2]);
 I h[3];for(int i=0;i<3;i++)h[i]=dot(w[3+i],n)/length;
 Verdict out{true,false};
 for(I q:{-ri,ro}){
    I aa=a+q*h[0],bb=b+q*h[1],cc=c+q*h[2],dt=aa*cc-sq(bb);
    out.good=out.good&&lo(aa)>0&&lo(cc)>0&&lo(dt)>0;
    out.bad=out.bad||hi(aa)<0||hi(cc)<0||hi(dt)<0;
 }
 return out;
}
int C(int n,int k){int b=1;for(int i=1;i<=k;i++)b=b*(n-i+1)/i;return b;}
J midpoint(const Cell&c){
 J x{};
 for(int k=0;k<6;k++){const auto&n=c.nets[k];for(int i=0;i<n.na;i++)for(int j=0;j<n.nb;j++){
    double factor=ldexp((double)(C(n.na-1,i)*C(n.nb-1,j)),2-n.na-n.nb);
    x[k]=add(x[k],mul(I(factor),n.a[i][j]));}}
 return x;
}
int basei,basej;int64_t pass=0,unknown=0,bad=0;int deepest=0;
ofstream pending;
void cover(const Cell&c,int depth,uint64_t code){
 deepest=max(deepest,depth);
 if(test_jets(hull(c)).good){pass++;return;}
 if(depth>=12 && test_jets(midpoint(c)).bad){bad++;pending<<basei<<" "<<basej<<" "<<depth<<" "<<code<<" strict\n";return;}
 if(depth==maximum_depth){unknown++;pending<<basei<<" "<<basej<<" "<<depth<<" "<<code<<" open\n";return;}
 Cell l,r;for(int i=0;i<6;i++){auto z=divide(c.nets[i],depth%2);l.nets[i]=z.first;r.nets[i]=z.second;}
 cover(l,depth+1,code*2);cover(r,depth+1,code*2+1);
}
int main(int argc,char**argv){
 if(argc!=4)return 1;int t=atoi(argv[1]),part=atoi(argv[2]),count=atoi(argv[3]);
 load_inputs();
 ri=t?I(929)/I(1000):I(927)/I(1000);
 ro=t?I(984)/I(1000):I(9811)/I(10000);
 ifstream file("world-and-trial-patches.bin",ios::binary);
 pending.open("signed-focal-unresolved-"+to_string(t)+"-"+to_string(part)+".txt");
 for(int i=0;i<count;i++){
   Cell c;for(int x=0;x<6;x++)for(int y=0;y<6;y++)for(int k=0;k<4;k++){
    int64_t a;file.read((char*)&a,8);if(llabs(a)>=(1LL<<52))return 7;if(k<3)c.nets[0].a[x][y][k]=I(ldexp((double)a,-40),ldexp(1.,-40));}
   if(!file)return 8;
   c.nets[1]=dnet(c.nets[0],0);c.nets[2]=dnet(c.nets[0],1);c.nets[3]=dnet(c.nets[1],0);
   c.nets[4]=dnet(c.nets[1],1);c.nets[5]=dnet(c.nets[2],1);
   basei=24*part+i/32;basej=i%32;cover(c,0,0);
   if((i+1)%128==0)cout<<"SIGNED FOCAL CHUNK "<<i+1<<" "<<pass<<" "<<unknown<<" "<<bad<<endl;
 }
 string text="{\"t\":"+to_string(t)+",\"part\":"+to_string(part)+",\"pass\":"+to_string(pass)+",\"unknown\":"+to_string(unknown)+",\"violated_point\":"+to_string(bad)+",\"deepest\":"+to_string(deepest)+"}";
 ofstream out("signed-focal-summary-"+to_string(t)+"-"+to_string(part)+".json");out<<text;cout<<"RESULT "<<text<<endl;
}
