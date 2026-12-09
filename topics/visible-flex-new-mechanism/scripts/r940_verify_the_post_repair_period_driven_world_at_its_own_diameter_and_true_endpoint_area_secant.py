"""Certify the physical torus selected after localized curvature repair."""
from pathlib import Path
import subprocess
import numpy as np
from flint import arb,ctx
from supported_world_step import receiver
from measured_class_world_step import cap_cache,hashlib
from whole_24_physical_world_geometry import find_contacts
from sharp_secant import sharp_diameter
from earlier_correlated_area_focal_proof import ratio_bound
from direct_positive_harmonic_torus import DEN
from integrated_area_bernstein_movie import enclose
from certify_complete_areas_and_material_motion import moments,gauss10
from actual_between_site_two_contacts import dlower
from certify_dynamic_full_step import strings,NET,MAIN
from forward_bounds import I
from constant_area_parallel_repair import report

def main():
    ctx.prec=177;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f,base,K,frame,i,seed=receiver(lambda n:np.load(p/n))
    cap=cap_cache[hashlib.sha256(K[0].astype('<i8').tobytes()).hexdigest()]
    loD=arb(cap['lower']).lower();D,tree=sharp_diameter(K,loD,cap['upper'])
    gs=gauss10();A=moments(I(K[0]/DEN),gs,4);A1=moments(I(K[1]/DEN),gs,4)
    fixed=moments(I(base[0]/DEN),gs,3)
    table,lo,up=enclose(K,A,o);j1,j2=ratio_bound(K[0],K[1]-K[0],A[0])
    a=max(arb(0),(A1[1]/A[0]-1+arb(j2)).upper())
    sec=int(((arb(1)/(1+a)).sqrt()*2**32).lower().floor().unique_fmpz())
    lo[0]=max(int(lo[0]),sec)
    Dphys=(arb(D[0])/D[1]*(fixed[1]/A[0]).sqrt()).upper()
    np.savez_compressed(o/'area_enclosures_and_sharp_initial_diameter_of_the_post_repair_period_world.npz',
        area=table,lower=lo,upper=up,raw_D=D,raw_A0=np.array(list(map(str,A))),frozen_A=np.array(list(map(str,fixed))),J=np.array([j1,j2]))
    jmeta=dict(checked=frame['held'],step=int(frame['tested_steps'][i]))
    rows=find_contacts(K,f,jmeta,table,A,loD)
    bad=any(arb(x['ratio'])>1 for x in rows)
    result=dict(physical_seed=seed,trial_index=i,diameter=D,raw_lower=str(loD),physical_D=str(Dphys),
                area_secant_coefficient=str(a),fresh_diameter_tree=tree,contacts=rows,strict_negative=bad)
    if not bad:
        target=o/'world-time-spline-sites.bin'
        target.write_bytes((K.astype('<f8')/DEN).tobytes())
        Path('chosen-full-step-slabs.txt').write_text(''.join(f'{k} {int(w)}\n' for k,w in enumerate(lo)))
        Path('cover.cpp').write_text(''.join(strings())+NET+MAIN)
        subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','cover.cpp','-o','cover'],check=True)
        try:subprocess.run(['./cover',str(D[0]),str(D[1])],check=True)
        finally:target.unlink(missing_ok=True)
        C=np.loadtxt(o/'continuous-new-full-step-slab-counts.txt',dtype=np.int64,ndmin=2)
        if not np.array_equal(C[:,0],np.arange(len(K)-1)) or not np.array_equal(C[:,1],lo):
            raise ArithmeticError('wrong physical time scale or incomplete full-slab coverage')
        result.update(counts=C.sum(0).tolist(),focal_remaining=int(C[:,5].sum()),far_remaining=int(C[:,-1].sum()))
    print('actual post-repair selected body, directed initial diameter and complete tube status',seed,str(Dphys),bad,result.get('focal_remaining'),result.get('far_remaining'),flush=True)
    report(o,'complete_directed_geometry_of_the_selected_post_repair_period_driven_physical_torus.json',result)
if __name__=='__main__':main()
