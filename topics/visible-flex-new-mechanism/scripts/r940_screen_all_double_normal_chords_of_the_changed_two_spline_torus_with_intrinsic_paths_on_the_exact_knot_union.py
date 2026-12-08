"""Cover all physical double-foot pairs of the joint world field after its exact-knot focal check."""
from pathlib import Path
import subprocess
import union_world
import pairs
import path_region

INSERT=r'''
long long solved_by_true_path=0;
double true_path_threshold=0;
bool short_material_block(const Block&a,const Block&b){
    if(max({a.ni,a.nj,b.ni,b.nj})>12)return false;
    auto x=shortest(a.i,a.ni,b.i,b.ni,n),y=shortest(a.j,a.nj,b.j,b.nj,m);
    if(x.second>32||y.second>32)return false;
    spline_path_bounds::Cell A{double(a.i),double(a.i+a.ni),double(a.j),double(a.j+a.nj)};
    spline_path_bounds::Cell B{double(b.i),double(b.i+b.ni),double(b.j),double(b.j+b.nj)};
    if(max({a.ni,a.nj,b.ni,b.nj})<=4)return spline_path_bounds::upper_length(A,B,true_path_threshold,8)<true_path_threshold;
    int ix=int(round((A.x0+A.x1-B.x0-B.x1)/(2*n))),iy=int(round((A.y0+A.y1-B.y0-B.y1)/(2*m)));
    B.x0+=ix*n;B.x1+=ix*n;B.y0+=iy*m;B.y1+=iy*m;
    return spline_path_bounds::arc(A,B,1)<true_path_threshold;
}
'''
def main():
    out=Path('world');out.mkdir(exist_ok=True)
    parent=Path('previous')
    statuses=[list(map(int,s.split()[:6])) for s in (parent/'actual-knot-union-focal-slab-counts.txt').read_text().splitlines()]
    if len(statuses)!=68 or any(any(z[3:6]) for z in statuses):
        raise ArithmeticError('the exact same 68-slab positive focal verification is incomplete')
    upper=int((parent/'actual-knot-union-diameter-and-radius.txt').read_text().split()[0])
    members=('latest-complete-log-metric-torus-fields.npz','actual-diameter-torus-shape-registration-and-target.npz')
    paths=[parent/name for name in members if (parent/name).exists()]
    if len(paths)!=1:raise ArithmeticError('one physical control set required')
    union_world.dump_controls(paths[0])
    if (out/'physical-seven-time-controls.bin').read_bytes()!=(parent/'physical-seven-time-controls.bin').read_bytes():
        raise ArithmeticError('the focal and remote control fields differ')
    p=path_region.SOURCE.split('void halve(')[0]+'\n}\n'
    extra=pairs.EXTRA.replace('void search_pair(int a,int b,int t){',INSERT+'\nvoid search_pair(int a,int b,int t){')
    extra=extra.replace('if(near_pair(A,B)){near++;return;}','if(near_pair(A,B)){near++;return;} if(short_material_block(A,B)){solved_by_true_path++;return;}')
    extra=extra.replace('if(!(ifstream("previous/certified-spline-radius.txt")>>radius_upper))throw 77;',
                        f'r=I({upper})/1000000;radius_upper=r.h;true_path_threshold=(PI*r).l;')
    extra=extra.replace('for(int t=0;t<64;t++)','for(int t=0;t<68;t++)')
    extra=extra.replace('window_table();hierarchy','solved_by_true_path=0;spline_path_bounds::table(early,late);window_table();hierarchy')
    extra=extra.replace('<<" fine "<<finevis','<<" true short paths "<<solved_by_true_path<<" fine "<<finevis')
    # A common piecewise affine coordinate maps the unequal material cells onto the indexed torus.
    # The tangent speeds in each visited open cell use its own exact parameter widths.
    Path('compound_pairs.cpp').write_text(union_world.base_cpp()+p+extra)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','compound_pairs.cpp','-o','compound_pairs'],check=True)
    subprocess.run(['./compound_pairs'],check=True)
if __name__=='__main__':main()
