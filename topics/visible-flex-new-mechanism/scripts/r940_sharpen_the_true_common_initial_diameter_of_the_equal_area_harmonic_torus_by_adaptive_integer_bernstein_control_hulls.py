"""Bracket the new actual initial diameter using its complete quintic image.

The lower endpoint is the stored directed true chord. Coarse intervals use
the tensor Bernstein hull of actual patches. Only cells whose hulls still
meet another beyond the proposed upper bound are subdivided. Quantization
and midpoint roundoff are charged for every level.
"""
from pathlib import Path
from math import comb,isqrt
import json,subprocess
import numpy as np
from flint import arb,ctx
from direct_positive_harmonic_torus import DEN,SH
from constant_area_parallel_repair import report
Q=2**28
CPP=r'''
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
using namespace std;
using V=array<long long,3>;using Net=array<V,36>;
struct Box{V lo,hi;int a,b,left,right;};
vector<Net> nets;vector<V> low,high;vector<int> indices,flag;vector<Box> nodes;
long long threshold,visits,done,pointchecks;
int tree(int a,int b){
 Box box{low[indices[a]],high[indices[a]],a,b,-1,-1};
 for(int j=a+1;j<b;j++)for(int i=0;i<3;i++){
   box.lo[i]=min(box.lo[i],low[indices[j]][i]);box.hi[i]=max(box.hi[i],high[indices[j]][i]);
 }
 int id=nodes.size();nodes.push_back(box);
 if(b-a>3){
  int k=0;for(int i=1;i<3;i++)if(box.hi[i]-box.lo[i]>box.hi[k]-box.lo[k])k=i;
  int c=(a+b)/2;auto center=[&](int j){return low[j][k]+high[j][k];};
  nth_element(indices.begin()+a,indices.begin()+c,indices.begin()+b,[&](int u,int v){return center(u)<center(v);});
  int l=tree(a,c),r=tree(c,b);nodes[id].left=l;nodes[id].right=r;
 }
 return id;
}
long long maxbox(V a,V b,V c,V d){
 long long s=0;for(int i=0;i<3;i++){long long k=max(abs(a[i]-d[i]),abs(b[i]-c[i]));s+=k*k;}return s;
}
void search(int i,int j){
 visits++;const auto &a=nodes[i],&b=nodes[j];
 if(maxbox(a.lo,a.hi,b.lo,b.hi)<=threshold){done++;return;}
 if(a.left<0&&b.left<0){
  for(int u=a.a;u<a.b;u++)for(int v=(i==j?u:b.a);v<b.b;v++){
   int m=indices[u],n=indices[v];if(flag[m]&&flag[n])continue;
   if(maxbox(low[m],high[m],low[n],high[n])<=threshold)continue;
   bool bad=false;for(auto x:nets[m]){for(auto y:nets[n]){
    pointchecks++;long long d=0;for(int k=0;k<3;k++){auto q=x[k]-y[k];d+=q*q;}
    if(d>threshold){bad=true;break;}
   }if(bad)break;}
   if(bad)flag[m]=flag[n]=1;
  }
 }else if(i==j){search(a.left,a.left);search(a.left,a.right);search(a.right,a.right);}
 else if((a.b-a.a>=b.b-b.a&&a.left>=0)||b.left<0){search(a.left,j);search(a.right,j);}
 else{search(i,b.left);search(i,b.right);}
}
int main(int argc,char**argv){
 ifstream in("diam-hulls.bin",ios::binary);int n=stoi(argv[1]);long long t=stoll(argv[2]);
 threshold=t*t;nets.resize(n);in.read((char*)nets.data(),sizeof(Net)*n);if(!in)throw runtime_error("missing hulls");
 low.resize(n);high.resize(n);indices.resize(n);flag.assign(n,0);iota(indices.begin(),indices.end(),0);
 for(int i=0;i<n;i++){
  low[i]=high[i]=nets[i][0];for(auto p:nets[i])for(int d=0;d<3;d++){
   if(abs(p[d])>800000000LL)throw runtime_error("integer diameter range");
   low[i][d]=min(low[i][d],p[d]);high[i][d]=max(high[i][d],p[d]);
  }
 }
 tree(0,n);search(0,0);ofstream f("diam-flags.bin",ios::binary);f.write((char*)flag.data(),4*n);
 cout<<visits<<" "<<done<<" "<<pointchecks<<" "<<accumulate(flag.begin(),flag.end(),0)<<endl;
}
'''
def initial(K):
    W=np.array([[sum((-1)**j*comb(6,j)*sum(comb(a,i)*(3-r-j)**(5-i) for i in range(a+1))
                 for j in range(4-r)) for r in range(-2,4)] for a in range(6)],dtype=np.int64)
    if W.min()<0 or np.any(W.sum(1)!=120):raise ArithmeticError('nonpartition')
    if int(abs(K).max())*14400>=2**62:raise ArithmeticError('extraction overflow')
    U=np.stack([sum(w*np.roll(K,-r,axis=0) for w,r in zip(ww,range(-2,4))) for ww in W],axis=2)
    V=np.stack([sum(w*np.roll(U,-r,axis=1) for w,r in zip(ww,range(-2,4))) for ww in W],axis=3)
    d=14400*(DEN//Q);return ((V+d//2)//d).reshape(-1,6,6,3)

def split(b,axis):
    c=np.moveaxis(b,axis,1);tab=c;left=[];right=[]
    for k in range(6):
        left.append(tab[:,0]);right.append(tab[:,-1])
        if k<5:tab=(tab[:,:-1]+tab[:,1:]+1)//2
    return [np.moveaxis(np.stack(a,axis=1),1,axis) for a in (left,list(reversed(right)))]

def main():
    ctx.prec=180;out=Path('world');out.mkdir(exist_ok=True);p=Path('previous')
    K=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')['world'][0]
    a=json.loads((p/'directed_reference_and_equal_area_endpoint_for_the_actual_full_step_harmonic_torus.json').read_text())
    d=arb(a['true_initial_chord']);base=int(float(d.upper())*Q)+4
    if not arb(base)/Q>d:raise ArithmeticError('lower witness seed')
    panels=initial(K);lev=np.zeros(len(panels),int);records=[]
    Path('diam-hulls.cpp').write_text(CPP);subprocess.run(['g++','-O3','-std=c++17','diam-hulls.cpp','-o','diam-hulls'],check=True)
    for it in range(10):
        # Start with a strict six-decimal-width bracket. Every split costs
        # at most five additional units per coordinate after both axes.
        threshold=base+248;depth=int(lev.max());margin=2+18*depth
        panels.astype('<i8').tofile('diam-hulls.bin')
        row=subprocess.check_output(['./diam-hulls',str(len(panels)),str(threshold-margin)],text=True).strip()
        bad=np.fromfile('diam-flags.bin',dtype='<i4')>0
        records.append([it,len(panels),int(bad.sum()),row]);print('actual initial whole control-hull diameter check',records[-1],flush=True)
        if not bad.any():break
        if it==9:raise ArithmeticError('adaptive diameter not closed')
        children=[x for y in split(panels[bad],1) for x in split(y,2)]
        panels=np.concatenate([panels[~bad],*children]);lev=np.r_[lev[~bad],np.tile(lev[bad]+1,4)]
    print('closed diameter bracket of current actual material torus',str(d),threshold,Q,flush=True)
    report(out,'actual_common_initial_torus_diameter_within_one_micro_unit.json',
        dict(lower=str(d),upper=[int(threshold),Q],witness=a['material_chord_labels'],records=records))
if __name__=='__main__':main()
