"""Diameter bounds for one complete conformally transformed material torus, with refinement restricted to surviving patch pairs."""
from pathlib import Path
import subprocess
import numpy as np
from flint import arb
from complete_static_harmonic_torus_reach import strings
from endpoint_conformal_proof import DEN

CPP=r'''
namespace pairdiam {
struct Patch{P raw;array<V,36> image;V hull;};
struct Group{V hull;int first,last,left=-1,right=-1;};
vector<Patch> patches;vector<Group> cells;vector<int> indices;V pole;double cutoff2;
long long visits=0,comparisons=0,divisions=0,unknown=0;int deepest=0;
V transform(const V&v){
    I xx=length_sq(v),w=1-2*dot3(pole,v)+length_sq(pole)*xx;
    if(!(w.l>0))throw runtime_error("unverified conformal denominator");
    return scalev(I(1)/w,subv(v,scalev(xx,pole)));
}
Patch assemble(const P&p){
    Patch x;x.raw=p;int n=0;
    for(const auto&r:p)for(const V&v:r){V q=transform(v);x.image[n++]=q;if(n==1)x.hull=q;else cover(x.hull,q);}
    return x;
}
double max_distance(const V&a,const V&b){return length_sq(subv(a,b)).h;}
int build_group(int a,int b){
    V hull=patches[indices[a]].hull;for(int i=a+1;i<b;i++)cover(hull,patches[indices[i]].hull);
    int here=cells.size();cells.push_back({hull,a,b});
    if(b-a<=3)return here;
    int ax=0;for(int j=1;j<3;j++)if(hull[j].h-hull[j].l>hull[ax].h-hull[ax].l)ax=j;
    int h=(a+b)/2;auto midpoint=[&](int i){return mid(patches[i].hull[ax]);};
    nth_element(indices.begin()+a,indices.begin()+h,indices.begin()+b,[&](int i,int j){return midpoint(i)<midpoint(j);});
    int l=build_group(a,h),r=build_group(h,b);cells[here].left=l;cells[here].right=r;return here;
}
double span(const Patch&p,int ax){
    double best=0;for(int i=0;i<6;i++)for(int j=0;j<6;j++){
        int a=6*i+j,b=ax?6*i+5-j:6*(5-i)+j;best=max(best,max_distance(p.image[a],p.image[b]));
    }return best;
}
void patch_pair(const Patch&a,const Patch&b,int depth){
    ++comparisons;if(max_distance(a.hull,b.hull)<=cutoff2)return;
    bool covered=true;
    for(const auto&x:a.image){
        if(max_distance(x,b.hull)<=cutoff2)continue;
        for(const auto&y:b.image)if(max_distance(x,y)>cutoff2){covered=false;break;}
        if(!covered)break;
    }
    if(covered)return;
    if(depth>=43||divisions>=800000){++unknown;return;}
    ++divisions;deepest=max(deepest,depth+1);
    double widths[4]={span(a,0),span(a,1),span(b,0),span(b,1)};
    int ax=max_element(widths,widths+4)-widths;P u,v;
    if(ax<2){divideP(a.raw,u,v,ax);patch_pair(assemble(u),b,depth+1);patch_pair(assemble(v),b,depth+1);}
    else{divideP(b.raw,u,v,ax-2);patch_pair(a,assemble(u),depth+1);patch_pair(a,assemble(v),depth+1);}
}
void group_pair(int i,int j){
    ++visits;auto&a=cells[i];auto&b=cells[j];
    if(max_distance(a.hull,b.hull)<=cutoff2)return;
    if(a.left<0&&b.left<0){
        for(int k=a.first;k<a.last;k++)for(int l=(i==j?k:b.first);l<b.last;l++)patch_pair(patches[indices[k]],patches[indices[l]],0);
        return;
    }
    if(i==j){group_pair(a.left,a.left);group_pair(a.left,a.right);group_pair(a.right,a.right);}
    else if(a.left>=0&&(b.left<0||a.last-a.first>=b.last-b.first)){group_pair(a.left,j);group_pair(a.right,j);}
    else{group_pair(i,b.left);group_pair(i,b.right);}
}
int run(){
    setup();is_chart=false;ifstream params("adaptive-diameter-input.txt");long long den,z[3],cap;
    if(!(params>>den>>z[0]>>z[1]>>z[2])||den<=0)throw runtime_error("wrong diameter data");
    for(int j=0;j<3;j++)pole[j]=I(double(z[j]))/I(double(den));
    auto raw=loadphase(0);V all=raw[0][0][0];
    for(const auto&p:raw){patches.push_back(assemble(p));for(const auto&r:p)for(const V&v:r)cover(all,v);}
    I bound_w=1-2*dot3(pole,all)+length_sq(pole)*length_sq(all);
    if(bound_w.l<=0)throw runtime_error("pole on full hull");
    indices.resize(patches.size());iota(indices.begin(),indices.end(),0);build_group(0,indices.size());
    ofstream output("world/adaptive-initial-diameter-comparisons.txt");
    while(params>>cap){
        I squared=sq(I(ldexp(double(cap),-38)));
        if(!(1>(squared*length_sq(pole)*bound_w).h))throw runtime_error("separate convexity of the chord guard");
        cutoff2=squared.l;visits=comparisons=divisions=unknown=0;deepest=0;group_pair(0,0);
        output<<cap<<" "<<visits<<" "<<comparisons<<" "<<divisions<<" "<<unknown<<" "<<deepest<<endl;
        cout<<"initial conformal diameter whole-pair hierarchy "<<cap<<" "<<visits<<" "<<comparisons<<" "<<divisions<<" "<<unknown<<" "<<deepest<<endl;
        if(unknown==0)break;
    }return 0;
}}
int main(){return pairdiam::run();}
'''

def refine(K,maps,old_upper,true_lower,out):
    denominator=int(maps['denominator']);center=maps['centers'][0]
    if max(abs(int(v)) for v in [denominator,*center])>=2**52:
        raise ArithmeticError('conformal map coefficients exceed exact binary64 integers')
    lo=float(true_lower.lower());scale=2**38
    caps=[int(np.ceil((lo+step)*scale)) for step in [3e-8,3e-7,2e-6,1e-5,5e-5]]
    caps=[v for v in caps if arb(v)/scale<old_upper]
    if not caps:return old_upper,[]
    Path('adaptive-diameter-input.txt').write_text(' '.join(map(str,[denominator,*center,*caps]))+'\n')
    Path('adaptive-diameter.cpp').write_text(strings()[0]+CPP)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','adaptive-diameter.cpp','-o','adaptive-diameter'],check=True)
    src=out/'world-time-spline-sites.bin';(K[:1].astype('<f8')/DEN).tofile(src)
    try:subprocess.run(['./adaptive-diameter'],check=True)
    finally:src.unlink(missing_ok=True)
    rows=np.loadtxt(out/'adaptive-initial-diameter-comparisons.txt',dtype=np.int64,ndmin=2)
    if list(rows[:,0])!=caps[:len(rows)] or np.any(rows[:,4]<0):raise ArithmeticError('unbound diameter counts')
    upper=old_upper
    for tick,vis,cells,splits,left,depth in rows:
        if left==0:upper=min(upper,(arb(int(tick))/scale).upper())
    if not upper>=true_lower.lower():raise ArithmeticError('incompatible lower and upper true material diameters')
    return upper,rows.tolist()
