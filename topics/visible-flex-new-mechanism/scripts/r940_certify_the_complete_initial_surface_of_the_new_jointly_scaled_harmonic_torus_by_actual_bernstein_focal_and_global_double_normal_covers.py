"""Directed continuous focal and double-foot cover of the actual initial world.

The initial time-dependent scale equals exactly 1. The real dyadic spline
and its exact positive control diameter determine all radius comparisons.
"""
from pathlib import Path
import json,subprocess
import numpy as np
import spline
import spatial_double_pairs as pairs
import intrinsic_path_rectangles as path_region
from direct_positive_harmonic_torus import SH,DEN,direct_diameter
from constant_area_parallel_repair import report
SHORT=r'''
long long bypath=0;
double path_limit=0;
bool close_path(const Block&a,const Block&b){
    if(max({a.ni,a.nj,b.ni,b.nj})>12)return false;
    auto x=shortest(a.i,a.ni,b.i,b.ni,n),y=shortest(a.j,a.nj,b.j,b.nj,m);
    if(x.second>32||y.second>32)return false;
    spline_path_bounds::Cell A{double(a.i),double(a.i+a.ni),double(a.j),double(a.j+a.nj)};
    spline_path_bounds::Cell B{double(b.i),double(b.i+b.ni),double(b.j),double(b.j+b.nj)};
    if(max({a.ni,a.nj,b.ni,b.nj})<=4)return spline_path_bounds::upper_length(A,B,path_limit,8)<path_limit;
    int ix=int(round((A.x0+A.x1-B.x0-B.x1)/(2*n))),iy=int(round((A.y0+A.y1-B.y0-B.y1)/(2*m)));
    B.x0+=ix*n;B.x1+=ix*n;B.y0+=iy*m;B.y1+=iy*m;
    return spline_path_bounds::arc(A,B,1)<path_limit;
}
'''
MAIN=r'''
int main(int argc,char**argv){
    setup();is_chart=false;long long num=stoll(argv[1]),den=stoll(argv[2]);
    r=I(double(num))/(I(double(den))*I(10));
    radius_upper=r.h;path_limit=(PI*r).l;early=loadphase(0);late=early;
    ofstream left("world/initial-unresolved-focal-cells.txt");
    for(int i=0;i<n*m;i++){Slab q{{early[i],late[i]}};chase(q,{0,0,0},1600000,0,i,0,0,left);}
    left.close();
    cout<<"complete initial regularity and both focal matrices "<<tested<<" "<<certified<<" "<<pending<<" "<<setprecision(17)<<min_det<<endl;
    unresolved.open("world/initial-unresolved-double-foot-cells.txt");
    tiles.resize(n*m);for(int i=0;i<n*m;i++)tiles[i]=spatial(early[i],late[i]);
    spline_path_bounds::table(early,late);window_table();hierarchy(0,0,n,m);search_pair(0,0,0);unresolved.close();
    cout<<"complete initial double-foot and injectivity cover "<<visit<<" "<<disjoint<<" "<<station<<" "<<near<<" "<<bypath<<" "<<finevis<<" "<<openpairs<<endl;
    ofstream f("world/initial-static-coverage-counts.txt");f<<setprecision(17)<<tested<<" "<<certified<<" "<<pending<<" "<<min_det<<" "<<visit<<" "<<disjoint<<" "<<station<<" "<<near<<" "<<bypath<<" "<<finevis<<" "<<openpairs<<endl;
}
'''
def strings():
    base=spline.CPP.replace('constexpr int n=81,m=73;','constexpr int n=77,m=87;')
    base=base.replace('int main(int argc,char**argv){','int old_spline_main(int argc,char**argv){')
    base=base.replace('if(depth[d]>=7||level>=16||tested>=maxcalls)',
                      'if(depth[d]>=10||level>=18||tested>=maxcalls)')
    paths=path_region.SOURCE.split('void halve(')[0]+'\n}\n'
    ext=pairs.EXTRA.split('int main(){')[0]
    ext=ext.replace('void search_pair(int a,int b,int t){',SHORT+'\nvoid search_pair(int a,int b,int t){')
    ext=ext.replace('if(near_pair(A,B)){near++;return;}','if(near_pair(A,B)){near++;return;} if(close_path(A,B)){bypath++;return;}')
    return base,paths,ext

def main():
    out=Path('world');out.mkdir(exist_ok=True);p=Path('previous')
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    c=np.load(p/'actual_world_scale_path_and_complete_shared_positive_torus_tensor.npz')
    if c['squared_scale'][0]!=2**32:raise ArithmeticError('initial physical scale is not one')
    C=f['world'][0];n,d=direct_diameter(C)
    if [n,d]!=f['D'].tolist() or [n,d]!=c['D'].tolist():raise ArithmeticError('wrong physical denominator')
    (out/'world-time-spline-sites.bin').write_bytes((C.astype('<f8')/DEN).tobytes())
    source=''.join(strings())+MAIN
    Path('initial_full.cpp').write_text(source)
    subprocess.run(['g++','-std=c++17','-O3','-ffp-contract=off','-fno-fast-math','initial_full.cpp','-o','initial_full'],check=True)
    subprocess.run(['./initial_full',str(n),str(d)],check=True)
    data=(out/'initial-static-coverage-counts.txt').read_text().split()
    # The world controls already live in the defining parent; retain only
    # the independent cover and its unresolved addresses in this artifact.
    (out/'world-time-spline-sites.bin').unlink()
    report(out,'initial_static_reach_of_the_jointly_scaled_six_section_harmonic_family.json',
           dict(numerator=n,denominator_for_diameter=d,coverage=data,
                full_reach_at_initial_only=int(data[2])==0 and int(data[-1])==0))
if __name__=='__main__':main()
