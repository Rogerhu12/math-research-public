#include <map>
// Enclose the actual two-jet pencil after each complete ambient world map.
struct Term{V center,axis,direction;I coefficient,iv;int degree;};
vector<Term> groups[3];int phase;long long uncovered=0,win=0,rejected=0,pending=0,evaluations=0,visited=0;
constexpr int depthcap=20;double min_margin=1.e99;ofstream open_cells,open_pairs;
J corrected(const J&w,const vector<Term>&fields){
 J z=w;for(const auto&f:fields){
  V d=sub(w[0],f.center);I q0=I(1)-f.iv*norm2(d);if(hi(q0)<=0)continue;
  I v=dot(d,f.axis),g,der,second;if(f.degree==0){g=I(1);der=I(0);second=I(0);}
  else if(f.degree==1){g=v;der=I(1);second=I(0);}else{g=I(.5)*sq(v);der=v;second=I(1);}
  I q=positive(q0),q2=sq(q),q3=q2*q,q4=sq(q2),q5=q4*q;
  z[0]=add(z[0],mul(f.coefficient*g*q5,f.direction));I qt[2],gt[2],v1[2];
  for(int i=0;i<2;i++){I h=dot(d,w[i+1]);v1[i]=dot(f.axis,w[i+1]);
   qt[i]=-I(2)*f.iv*h;gt[i]=der*v1[i];z[i+1]=add(z[i+1],mul(f.coefficient*(gt[i]*q5+g*I(5)*q4*qt[i]),f.direction));}
  for(int k=0;k<3;k++){int i=aa[k]-1,j=bb[k]-1;
   I gg=second*v1[i]*v1[j]+der*dot(f.axis,w[k+3]);
   I qs=-I(2)*f.iv*(dot(w[i+1],w[j+1])+dot(d,w[k+3]));
   I qq=I(5)*q4*qs+I(20)*q3*qt[i]*qt[j];
   I val=gg*q5+I(5)*q4*(gt[i]*qt[j]+gt[j]*qt[i])+g*qq;
   z[k+3]=add(z[k+3],mul(f.coefficient*val,f.direction));}
 }return z;
}
J actual(const Cell&c){
 J z=parallel(raw_shape(hull(c)));
 if(phase){J y=z;for(const auto&g:newer)linearGaussian(z,y,g);
  for(auto&v:y)v=mul(scale1,v);
  if(!last.empty())throw 35;
  for(auto&v:y)v=mul(scale2,v);z=y;
 }else for(auto&v:z)v=mul(scale0,v);
 for(const auto&f:groups)z=corrected(z,f);return z;
}
using Key=pair<int,unsigned int>;
const I Rreq=I(477)/I(500),Dreq=I(477)/I(50);
struct Bounds{V xyz;double focal;bool valid,bad;};
map<Key,Bounds> cache;
int depth(unsigned int code){int value=0;while(code>1){value++;code>>=1;}return value;}
Cell resolve(Key k){
 Cell c=patches[k.first];int n=depth(k.second);
 for(int i=0;i<n;i++)for(int j=0;j<6;j++){auto d=divide(c.nets[j],i%2);c.nets[j]=((k.second>>(n-1-i))&1)?d.second:d.first;}
 return c;
}
Bounds bound(Key k){
 auto it=cache.find(k);if(it!=cache.end())return it->second;
 Bounds b{};try{
  J w=actual(resolve(k));b.xyz=w[0];V C=cross(w[1],w[2]);I jac=rt(norm2(C));if(lo(jac)<=0)throw 42;
  V n=mul(inv(jac),C);I g=norm2(w[1]),h=norm2(w[2]),f=dot(w[1],w[2]);I e=dot(w[3],n),b12=dot(w[4],n),b22=dot(w[5],n);
  double s=1e100;b.bad=false;for(int sig:{-1,1}){
   I t=I(sig)*Rreq,x=g+t*e,y=f+t*b12,z=h+t*b22,det=x*z-sq(y);
   s=min(s,min(lo(x),lo(det)));if(hi(x)<0||hi(z)<0||hi(det)<0)b.bad=true;}b.focal=s;b.valid=true;
 }catch(int){b.valid=false;b.focal=-1.e90;}
 cache.emplace(k,b);return b;
}
vector<Key> roots;
Key child(Key p,int side){return {p.first,2*p.second+(unsigned)side};}
void focus(Key k,bool keep){
 auto b=bound(k);int d=depth(k.second);evaluations++;
 if(keep&&b.valid){roots.push_back(k);keep=false;}
 if(b.valid&&b.bad){rejected++;open_cells<<"bad "<<k.first<<" "<<k.second<<"\n";return;}
 if(b.valid&&b.focal>0){win++;min_margin=min(min_margin,b.focal);return;}
 if(d>=depthcap||evaluations>=6000000){if(keep)uncovered++;pending++;open_cells<<k.first<<" "<<k.second<<"\n";return;}
 focus(child(k,0),keep);focus(child(k,1),keep);
}
I diameter2(const Bounds&a,const Bounds&b){return norm2(sub(a.xyz,b.xyz));}
double span(const V&v){return max(v[0].r,max(v[1].r,v[2].r));}
long long all_pairs=0, unresolved_pairs=0;double upper_terminal=0;
void compare(Key x,Key y){
 auto a=bound(x),b=bound(y);visited++;
 if(a.valid&&b.valid){I dd=diameter2(a,b);
  if(hi(dd)<lo(sq(Dreq))){all_pairs++;upper_terminal=max(upper_terminal,hi(dd));return;}}
 int dx=depth(x.second),dy=depth(y.second);
 if((dx>=depthcap&&dy>=depthcap)||visited>35000000){
  unresolved_pairs++;open_pairs<<x.first<<" "<<x.second<<" "<<y.first<<" "<<y.second<<"\n";return;
 }
 bool split=dy>=depthcap||(dx<depthcap&&(!a.valid||(b.valid&&span(a.xyz)>=span(b.xyz))));
 if(split){compare(child(x,0),y);compare(child(x,1),y);}else{compare(x,child(y,0));compare(x,child(y,1));}
}
int main(int argc,char**argv){
 if(argc!=2)return 2;phase=atoi(argv[1]);read_parameters();nets();ifstream f("all-terminal-scale-factors.txt");scale0=readI(f);scale1=readI(f);scale2=readI(f);if(!f)return 3;
 ifstream fi("new-groups.txt");for(auto&arr:groups){int n;fi>>n;
  for(int j=0;j<n;j++){Term a;fi>>a.degree;a.center=readV(fi);a.axis=readV(fi);a.direction=readV(fi);a.coefficient=readI(fi);I radius=readI(fi);a.iv=inv(sq(radius));arr.push_back(a);}}
 if(!fi)return 5;open_cells.open("undecided-local-cells.txt");open_pairs.open("undecided-diameter-pairs.txt");
 for(int i=0;i<(int)patches.size();i++){focus({i,1},true);if(i%512==0)cout<<"FOCAL "<<phase<<" "<<i<<" "<<win<<" "<<pending<<endl;}
 if(!phase){for(size_t i=0;i<roots.size();i++){for(size_t j=i;j<roots.size();j++)compare(roots[i],roots[j]);if(i%768==0)cout<<"D PAIR "<<i<<" "<<visited<<" "<<unresolved_pairs<<endl;}}
 ofstream out("whole-changed-physical-endpoint-interval-prices.txt");out<<win<<" "<<pending<<" "<<roots.size()<<" "<<visited<<" "<<all_pairs<<" "<<unresolved_pairs<<" "<<cache.size()<<" "<<uncovered<<" "<<rejected<<" "<<(long long)floor(min(1.,min_margin)*1e15-3)<<"\n";
}
