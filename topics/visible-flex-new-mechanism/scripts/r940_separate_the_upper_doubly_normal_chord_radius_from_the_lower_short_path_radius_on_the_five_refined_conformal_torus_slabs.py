"""Recheck just the five changing focal slabs with distinct upper chord radius and lower intrinsic-path radius."""
from pathlib import Path
import subprocess
import numpy as np
from flint import arb,ctx
from cover_released_conformal import source,edit
from conformal_weighted_area import actual,DEN
from constant_area_parallel_repair import report

def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,ts,maps,proof=actual()
    bank=np.load(p/'slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz')
    counts=bank['counts'];ix=counts[counts[:,5]>0,0].astype(int)
    if ix.tolist()!=[0,1,2,327,328]:raise ArithmeticError('unexpected original focal remainder')
    tree=proof['diameter_tree'];Dlo=(arb(int(tree['sq'])).sqrt()/2**24-2*arb(float(tree['rounding']))).lower()
    scale=2**42;params=[];n,d=map(int,bank['raw_cap'])
    for j in ix:
        # upper[j]/2^32 bounds sqrt(A(Y_0)/A(Y_t)) for this whole slab.
        rmin=(Dlo*(2**32)/(10*int(bank['upper'][j]))).lower();l=int(float(rmin)*scale)-2
        if not 0<arb(l)/scale<rmin:raise ArithmeticError('path radius lower')
        params.append([int(j),int(bank['lower'][j]),*map(int,bank['b_boxes'][j]),format(float(bank['wmin'][j]),'.17g'),l])
    Path('chosen-full-step-slabs.txt').write_text('\n'.join(' '.join(map(str,v)) for v in params)+'\n')
    cpp=source()
    cpp=edit(cpp,'path_limit=(PI*r*I(wmin)).l;',r'''
        long long small;if(!(choose>>small)||small<=0)throw runtime_error("missing true lower radius");
        I path_radius=I(ldexp(double(small),-42));
        if(path_radius.h>r.l)throw runtime_error("inconsistent tube radii");
        path_limit=(PI*path_radius*I(wmin)).l;
    ''')
    cpp=edit(cpp,r'''for(int i=0;i<n*m;i++){
            auto q=net(early[i],late[i]);int d[3]={0,0,0},fuel=0;stablechase(q,d,t,i,0,0,fuel);
        }''','/* The focal proof is performed separately at each actual time radius. */')
    Path('lower-path-five.cpp').write_text(cpp)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','lower-path-five.cpp','-o','lower-path-five'],check=True)
    file=o/'world-time-spline-sites.bin';(K.astype('<f8')/DEN).tofile(file)
    try:subprocess.run(['./lower-path-five',str(n),str(d)],check=True)
    finally:file.unlink(missing_ok=True)
    rows=np.loadtxt(o/'continuous-new-full-step-slab-counts.txt',dtype=np.int64,ndmin=2)
    if not np.array_equal(rows[:,0],ix):raise ArithmeticError('incomplete shorter-path incidence bank')
    print('rigorous two-foot cover on the five changed focal slabs using the separate true lower path radii',rows[:,[0,6,10,12]].tolist(),flush=True)
    report(o,'two_foot_closure_on_the_five_changed_focal_slabs_using_unconditional_lower_intrinsic_path_thresholds.json',
           dict(initial_diameter_lower=str(Dlo),denominator=scale,lower_path_ticks=[v[-1] for v in params],
                double_foot_checks=rows[:,[0,6,7,8,9,10,11,12]].tolist(),unresolved=int(rows[:,-1].sum())))
if __name__=='__main__':main()
