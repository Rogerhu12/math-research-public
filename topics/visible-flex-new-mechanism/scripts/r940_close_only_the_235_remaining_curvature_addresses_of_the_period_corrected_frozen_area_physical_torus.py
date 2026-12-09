"""Replay only the 235 retained curvature addresses of the 128/256 world."""
from pathlib import Path
import subprocess
import numpy as np
from flint import arb,ctx
from complete_geometric_coverage_of_the_frozen_metric_world import actual
from restricted_area_focal_replay import PART
from reprice_specific_failed_trial_contacts_and_area import ab
from certify_dynamic_full_step import strings,NET
from direct_positive_harmonic_torus import direct_diameter,DEN
from constant_area_parallel_repair import report

def main():
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f,K0,K,j=actual(lambda name:np.load(p/name));dn,dd=direct_diameter(K[0])
    S=np.load(p/'complete_area_scales_on_the_selected_frozen_reference_world_in_raw_initial_units.npz')
    C=np.loadtxt(p/'continuous-new-full-step-slab-counts.txt',dtype=np.int64,ndmin=2)
    rem=np.loadtxt(p/'remaining-full-step-focal.txt',dtype=np.int64,ndmin=2)
    if (S['raw_D'].tolist()!=[dn,dd] or not np.array_equal(C[:,1],S['lower']) or
        C.shape[0]!=332 or C[:,-1].sum()!=0 or C[:,5].sum()!=235 or C[2,5]!=235 or
        rem.shape!=(235,4) or not np.all(rem[:,0]==2)):raise ArithmeticError('different material, diameter, or retained boxes')
    lo=arb(str(S['raw_A0'][0])).lower();A,B,F=[ab(x) for x in S['area'][2,2::2]];vals=[]
    def blossom(x,y):return (1-x)*(1-y)*A+(x*(1-y)+y*(1-x))*B+x*y*F
    for m in range(128):
        x=arb(m)/128;y=arb(m+1)/128
        up=max(z.upper() for z in (blossom(x,x),blossom(x,y),blossom(y,y)))
        v=int(((lo/up).sqrt()*2**32).lower().floor().unique_fmpz());vals.append(max(v,int(S['lower'][2])))
    Path('phase-local-scale.txt').write_text('\n'.join(map(str,[1]*256+vals))+'\n')
    (o/'world-time-spline-sites.bin').write_bytes((K[:4].astype('<f8')/DEN).tobytes())
    cpp=PART
    for old,new in [('bins[2][128]','bins[3][128]'),('t<0||t>1','t!=2'),('total!=12739','total!=235'),
                    ('phase_id=0;phase_id<2','phase_id=2;phase_id<3')]:
        if cpp.count(old)!=1:raise ArithmeticError('incompatible retained-address interface')
        cpp=cpp.replace(old,new)
    Path('retained.cpp').write_text('#include <map>\n'+''.join(strings())+NET+cpp)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','retained.cpp','-o','retained'],check=True)
    try:subprocess.run(['./retained',str(dn),str(dd)],check=True)
    finally:(o/'world-time-spline-sites.bin').unlink(missing_ok=True)
    counts=np.loadtxt(o/'retained-focal-refinement-counts.txt',ndmin=2,dtype=np.int64)
    if counts.shape!=(1,5) or counts[0,:2].tolist()!=[2,235]:raise ArithmeticError('wrong coverage')
    rec=dict(raw_D=[int(dn),int(dd)],phase=2,retained=235,counts=counts.tolist(),previous_far=int(C[:,6].sum()),
             whole_focal_remaining=int(counts[0,-1]),initial_physical_scale_bounds=S['frozen_A'].tolist(),raw_A0=S['raw_A0'].tolist())
    print('third slab only on all five physical clock layers',rec,flush=True)
    report(o,'complete_restricted_third_slab_of_the_same_frozen_area_and_five_clock_physical_torus.json',rec)
if __name__=='__main__':main()
