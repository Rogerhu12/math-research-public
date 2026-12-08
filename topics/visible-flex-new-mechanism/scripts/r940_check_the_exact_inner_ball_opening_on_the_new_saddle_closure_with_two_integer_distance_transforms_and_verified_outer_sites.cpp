// Integer two-sided opening test for the double-offset saddle. Distances
// on this lattice are exact squared Euclidean distances to the named sites.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cmath>
#include <iostream>
#include <fstream>
#include <stdexcept>
#include <vector>
using I=long long;using V=std::array<int,3>;using Bytes=std::vector<unsigned char>;
const int N=301,H=2000,E=1733,B=98000,L=97200,r=48200,A=192000,INF=100000000;
const size_t Z=size_t(N)*N*N;
size_t idx(int a,int b,int c){return (size_t(a)*N+b)*N+c;}
I sq(I n){return n*n;}
I floorDiv(I a,I b){return a>=0?a/b:-((-a+b-1)/b);}
I ceilDiv(I a,I b){return -floorDiv(-a,b);}
I root(I a){I k=std::sqrt(double(a));while(sq(k+1)<=a)++k;while(sq(k)>a)--k;return k;}
I lowerD(int n){return root(sq(H)*n);}I upperD(int n){I a=lowerD(n);return a+(sq(a)!=sq(H)*n);}
void oneline(int*f,int stride){
 int site[N],starts[N],val[N],top=-1;
 for(int j=0;j<N;j++){val[j]=f[j*stride];if(val[j]>=INF)continue;
  int beg=-100000000;while(top>=0){int k=site[top];beg=ceilDiv(I(val[j])+sq(j)-val[k]-sq(k),2*(j-k));if(beg>starts[top])break;--top;}
  ++top;site[top]=j;starts[top]=top?beg:-100000000;
 }
 if(top<0)return;int u=0;for(int j=0;j<N;j++){while(u<top&&starts[u+1]<=j)++u;int k=site[u];f[j*stride]=val[k]+sq(j-k);}
}
std::vector<int> edt(const Bytes&b){
 std::vector<int> f(Z);for(size_t k=0;k<Z;k++)f[k]=b[k]?0:INF;
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)oneline(f.data()+idx(i,j,0),1);
 for(int i=0;i<N;i++)for(int k=0;k<N;k++)oneline(f.data()+idx(i,0,k),N);
 for(int j=0;j<N;j++)for(int k=0;k<N;k++)oneline(f.data()+idx(0,j,k),N*N);
 return f;
}
int scale(int j){return (j-N/2)*H;}
I rad2(int i,int j,int k){return sq(scale(i))+sq(scale(j))+sq(scale(k));}
bool above(int n,I cut){return sq(H)*n>=sq(cut);}
bool below(int n,I cut){return sq(H)*n<=sq(cut);}
int main(int argc,char**argv){
 if(argc<5)return 2;Bytes safe(Z),pos(Z),lowSite(Z);std::ifstream body(argv[1],std::ios::binary);long ns=0,np=0;
 for(int i=0;i<195;i++)for(int j=0;j<195;j++)for(int k=0;k<195;k++){unsigned char a=0;body.read((char*)&a,1);if(!body||(a!=0&&a!=1&&a!=3))throw std::runtime_error("invalid exact core cell");
  auto n=idx(i+53,j+53,k+53);pos[n]=(a&1)!=0;safe[n]=(a&2)!=0;np+=pos[n];ns+=safe[n];}
 if(ns!=1297196||np!=1453517||body.peek()!=EOF)throw std::runtime_error("incomplete exact core");
 int nLow=0;for(int j=4;j<argc;j++){std::ifstream f(argv[j],std::ios::binary);if(!f)throw std::runtime_error("missing directed low cells");int z[7];while(f.read((char*)z,sizeof(z))){if(z[3]!=600)throw std::runtime_error("unexpected weak-cell side");if(z[4]>=75000)continue;
    V a{};for(int d=0;d<3;d++)a[d]=int(floorDiv(z[d]+H/2,H))+N/2;lowSite[idx(a[0],a[1],a[2])]=1;++nLow;}if(!f.eof())throw std::runtime_error("truncated weak-cell file");}
 if(nLow<1)throw std::runtime_error("no target cells");auto wl=edt(lowSite);lowSite.clear();auto a=edt(safe),b=edt(pos);pos.clear();
 Bytes gi(Z),go(Z),mask(Z);long cntG[2]={};for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int k=0;k<N;k++){auto u=idx(i,j,k);I ds=rad2(i,j,k);
  gi[u]=above(b[u],L+E)||ds>=sq(A+L);go[u]=above(a[u],L-E);cntG[0]+=gi[u];cntG[1]+=go[u];}
 // Every stored tiny exact source ball contains an actual hard exterior
 // center b0. All lattice points within B-L of b0 are true Gamma points.
 std::ifstream sites(argv[2]);I X,Y,VZ,er;long extra=0;std::array<I,3>M{-672071,-15809357,13798040};
 while(sites>>X>>Y>>VZ>>er){std::array<I,3> row{X,Y,VZ};V g{};for(int d=0;d<3;d++)g[d]=floorDiv(row[d]-M[d]+100*H/2,100*H)+N/2;
   for(int i=g[0]-1;i<=g[0]+1;i++)for(int j=g[1]-1;j<=g[1]+1;j++)for(int k=g[2]-1;k<=g[2]+1;k++){
    if(std::min({i,j,k})<0||std::max({i,j,k})>=N||er>(B-L)*100)continue;
    V coords{i,j,k};I dd=0;for(int d=0;d<3;d++)dd+=sq(M[d]+100*scale(coords[d])-row[d]);
    if(dd<=sq((B-L)*100-er)){auto n=idx(i,j,k);if(!gi[n]){gi[n]=1;++extra;}}}}
 if(!sites.eof())throw std::runtime_error("error reading physical points");
 b.clear();b.shrink_to_fit();auto di=edt(gi);auto dout=edt(go);Bytes ti(Z),to(Z);
 long cls[6]={};for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int k=0;k<N;k++){auto q=idx(i,j,k);I sqr=rad2(i,j,k);
  bool ci=sqr<=sq(A+L-r)&&(above(dout[q],r+E)||below(a[q],L-r));
  bool co=sqr<=sq(A+L-r+E)&&above(di[q],r-E);
  ti[q]=(sqr<=sq(A+L-2*r)&&above(dout[q],2*r+E))||safe[q];
  to[q]=sqr<=sq(A+L-2*r+E)&&above(di[q],2*r-E);
  if(ci&&!co)throw std::runtime_error("inconsistent closed-body windows");if(ti[q]&&!to[q])throw std::runtime_error("inconsistent inner-center windows");
  mask[q]=ci|(co<<1)|(ti[q]<<2)|(to[q]<<3)|(gi[q]<<4)|(go[q]<<5);
  cls[0]+=ci;cls[1]+=co;cls[2]+=ti[q];cls[3]+=to[q];}
 auto dtin=edt(ti),dtout=edt(to);long nTest=0,excluded=0;int best=-1000000,cap=0;V w{},qmax{};
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int k=0;k<N;k++){auto u=idx(i,j,k);
  // Every genuine r-offset of a retained active low cube lies within
  // r+E+sqrt(3)*.006 of one of the registered low-locus lattice sites.
  if(!below(wl[u],r+2*E+1040)||!(mask[u]&2))continue;++nTest;
  int upper=upperD(dtin[u])+E-r;if(upper>cap){cap=upper;qmax={i,j,k};}
  if(!(mask[u]&1))continue;int lower=lowerD(dtout[u])-E-r;if(lower>best){best=lower;w={i,j,k};}if(lower>0)++excluded;
 }
 std::ofstream output(argv[3],std::ios::binary);output.write((char*)mask.data(),mask.size());if(!output)throw std::runtime_error("mask write failed");
 auto display=[](V a){for(int j:a)std::cout<<" "<<scale(j);};
 std::cout<<"new_closing_mask_301 loaded_weak_children "<<nLow<<" true_gamma_sites "<<cntG[0]+extra<<" possible_gamma_cells "<<cntG[1]<<" extra_real_hard "<<extra<<" inner_outer_C_T";for(int i=0;i<4;i++)std::cout<<" "<<cls[i];
 std::cout<<" paired_region "<<nTest<<" certified_opening_obstructions "<<excluded<<" best_lower_excess "<<best<<" at";display(w);
 std::cout<<" whole_local_upper_excess "<<cap<<" at";display(qmax);std::cout<<std::endl;
}
