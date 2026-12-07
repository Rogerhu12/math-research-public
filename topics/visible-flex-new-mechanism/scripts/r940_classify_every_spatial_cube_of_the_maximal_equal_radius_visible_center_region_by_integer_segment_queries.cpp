#include <array>
#include <vector>
#include <algorithm>
#include <fstream>
#include <iostream>
#include <cmath>
#include <cstdint>
#include <limits>
using I=long long;
using W=__int128_t;
using V=std::array<I,3>;
using std::vector;
struct Ball { V b; I e; };
struct Node { V mid; I span,maxe; int begin,end,l=-1,r=-1; };
V O{800000,-19650000,5250000},M{-672071,-15809357,13798040};
V sub(V a,V b){for(int j=0;j<3;j++)a[j]-=b[j];return a;}
I dot(V a,V b){I v=0;for(int j=0;j<3;j++)v+=a[j]*b[j];return v;}
I root(I a){I v=std::sqrt((long double)a);while((W)v*v>a)--v;while((W)(v+1)*(v+1)<=a)++v;return v;}
vector<Node> tree;vector<Ball> sites;
int build(int begin,int end){
 V low=sites[begin].b,high=low;I e=0;
 for(int i=begin;i<end;i++){e=std::max(e,sites[i].e);for(int j=0;j<3;j++){low[j]=std::min(low[j],sites[i].b[j]);high[j]=std::max(high[j],sites[i].b[j]);}}
 V m,r;int axis=0;
 for(int j=0;j<3;j++){m[j]=(low[j]+high[j])/2;r[j]=std::max(high[j]-m[j],m[j]-low[j]);if(r[j]>r[axis])axis=j;}
 int k=(int)tree.size();tree.push_back({m,root(dot(r,r))+1,e,begin,end});
 if(end-begin>12){int h=(begin+end)/2;std::nth_element(sites.begin()+begin,sites.begin()+h,sites.begin()+end,[axis](auto &a,auto &b){return a.b[axis]<b.b[axis];});int l=build(begin,h),r=build(h,end);tree[k].l=l;tree[k].r=r;}
 return k;
}
// The comparison is exact, including the interior closest point on the segment.
bool hits(V a,I aa,V b,I rr){I ab=dot(a,b),bb=dot(b,b),r2=rr*rr;if(ab<=0)return bb<r2;if(ab>=aa)return bb-2*ab+aa<r2;return (W)(bb-r2)*aa<(W)ab*ab;}
bool blocks(int k,V a,I aa,I d,int sg){
 const Node& z=tree[k];if(!hits(a,aa,z.mid,d+z.span+(sg>0?z.maxe:0)))return false;
 if(z.l<0){for(int i=z.begin;i<z.end;i++)if(hits(a,aa,sites[i].b,d+sg*sites[i].e))return true;return false;}
 return blocks(z.l,a,aa,d,sg)||blocks(z.r,a,aa,d,sg);
}
int main(int argc,char**argv){
 if(argc!=4)return 2;std::ifstream in(argv[1]);int n;in>>n;
 for(int i=0;i<n;i++){Ball q;in>>q.b[0]>>q.b[1]>>q.b[2]>>q.e;if(!in||q.e<0||q.e>85000)return 3;q.b=sub(q.b,O);sites.push_back(q);}build(0,n);
 I h=std::stoll(argv[2]),rad=19200000,R=4900000,dh=root(3*(h/2)*(h/2))+1;
 if(h%2||h<10000)return 4;
 int w=(rad+dh)/h+1,N=2*w+1;std::ofstream f(argv[3],std::ios::binary);I c1=0,c2=0;
 for(int i=-w;i<=w;i++)for(int j=-w;j<=w;j++)for(int k=-w;k<=w;k++){V dx{i*h,j*h,k*h},v;for(int t=0;t<3;t++)v[t]=M[t]+dx[t]-O[t];I dd=dot(dx,dx),aa=dot(v,v);unsigned char bits=0;
  if(dd<=(rad+dh)*(rad+dh)&&!blocks(0,v,aa,2*R-dh,-1)){bits=1;++c1;if(dd<=rad*rad&&!blocks(0,v,aa,2*R,1)){bits=3;++c2;}}
  f.put((char)bits);
 }
 if(!f)return 5;std::cout<<"Integer inner vertices "<<c2<<" outer cells "<<c1<<" axis "<<N<<" half diagonal "<<dh<<"\n";
}
