"""Refine only the retained addresses of the new 24/256 physical torus."""
from pathlib import Path
import subprocess
import numpy as np
from flint import arb,ctx
from whole_24_physical_world_geometry import actual
from restricted_area_focal_replay import PART
from reprice_specific_failed_trial_contacts_and_area import ab
from certify_dynamic_full_step import strings,NET
from direct_positive_harmonic_torus import direct_diameter,DEN
from constant_area_parallel_repair import report

def main():
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f,K0,K,j=actual(lambda name:np.load(p/name));dn,dd=direct_diameter(K[0])
    S=np.load(p/'complete_area_scales_of_the_24_of_256_full_cartesian_torus_in_raw_initial_units.npz')
    C=np.loadtxt(p/'continuous-new-full-step-slab-counts.txt',dtype=np.int64,ndmin=2)
    rem=np.loadtxt(p/'remaining-full-step-focal.txt',dtype=np.int64,ndmin=2)
    ids,count=np.unique(rem[:,0],return_counts=True)
    if (S['raw_D'].tolist()!=[dn,dd] or not np.array_equal(C[:,1],S['lower']) or
        C.shape[0]!=332 or C[:,-1].sum()!=0 or rem.shape!=(3688,4) or
        ids.tolist()!=[0,2] or count.tolist()!=[1795,1893] or not np.array_equal(C[ids,5],count)):
        raise ArithmeticError('different physical net, diameter or retained addresses')
    base=arb(str(S['raw_A0'][0])).lower();lines=[str(len(ids))]
    for phase in ids:
        A,B,F=[ab(x) for x in S['area'][phase,2::2]];vals=[]
        def blossom(x,y):return (1-x)*(1-y)*A+(x*(1-y)+y*(1-x))*B+x*y*F
        for m in range(128):
            x=arb(m)/128;y=arb(m+1)/128;up=max(z.upper() for z in (blossom(x,x),blossom(x,y),blossom(y,y)))
            v=int(((base/up).sqrt()*2**32).lower().floor().unique_fmpz());vals.append(max(v,int(S['lower'][phase])))
        lines.append(str(phase)+' '+' '.join(map(str,vals)))
    Path('phase-local-scale.txt').write_text('\n'.join(lines)+'\n')
    (o/'world-time-spline-sites.bin').write_bytes((K[:max(ids)+2].astype('<f8')/DEN).tobytes())
    cpp=PART
    edits=[('long long bins[2][128];','map<int,array<long long,128>> bins;'),
      ('for(auto &row:bins)for(auto &v:row){sc>>v;if(v<=0)throw runtime_error("missing scale");}',
       'int count,sid;sc>>count;for(int j=0;j<count;j++){sc>>sid;if(bins.count(sid))throw runtime_error("duplicate phase");for(auto &v:bins[sid]){sc>>v;if(v<=0)throw runtime_error("missing scale");}}'),
      ('t<0||t>1','!bins.count(t)'),('total!=12739','total!=stoll(argv[3])'),
      ('for(phase_id=0;phase_id<2;phase_id++){','for(const auto &entry:bins){phase_id=entry.first;'),
      ('local>=14||extra_budget>=8000','local>=17||extra_budget>=12000')]
    for a,b in edits:
        if cpp.count(a)!=1:raise ArithmeticError('incompatible retained-address kernel '+a)
        cpp=cpp.replace(a,b)
    Path('retained.cpp').write_text('#include <map>\n'+''.join(strings())+NET+cpp)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','retained.cpp','-o','retained'],check=True)
    try:subprocess.run(['./retained',str(dn),str(dd),str(len(rem))],check=True)
    finally:(o/'world-time-spline-sites.bin').unlink(missing_ok=True)
    cc=np.loadtxt(o/'retained-focal-refinement-counts.txt',ndmin=2,dtype=np.int64)
    if not np.array_equal(cc[:,:2],np.column_stack((ids,count))):raise ArithmeticError('incomplete address replay')
    rr=dict(raw_D=list(map(int,(dn,dd))),old_far=int(C[:,6].sum()),old_focal=int(C[:,2].sum()),counts=cc.tolist(),remaining=int(cc[:,-1].sum()))
    print('full Cartesian 24/256 retained focal coverage',rr,flush=True)
    report(o,'retained_focal_boxes_of_the_24_of_256_whole_world_update_with_both_periodic_material_labels.json',rr)
if __name__=='__main__':main()
