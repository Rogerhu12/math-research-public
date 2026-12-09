"""All-time geometry for the selected physical update only.

The registered material shears are positive diffeomorphisms. Geometry
is evaluated on the actual 333 raw image control nets and the directed
lower area-normalization scale of each of their closed interpolation slabs.
"""
from pathlib import Path
import subprocess
import numpy as np
from reprice_specific_failed_trial_contacts_and_area import known
from certify_dynamic_full_step import strings,NET,MAIN
from direct_positive_harmonic_torus import DEN,direct_diameter
from constant_area_parallel_repair import report
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    b=np.load(p/'released_initial_world_tori_and_their_exact_area_normalized_tails.npz')
    a=np.load(p/'all_world_mode_updates_of_the_changed_start_equal_area_movie_against_its_initial_metric.npz')
    h=np.load(p/'free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    areas=np.load(p/'complete_raw_area_and_scale_of_the_selected_free_initial_world.npz')
    K,sel=known(f,v,b,a,h);dn,dd=direct_diameter(K[0])
    lo=areas['lower'];ids=np.arange(len(K)-1)
    if [dn,dd]!=areas['D'].tolist() or int(areas['denominator'])!=2**32 or not np.array_equal(areas['time'],f['time']) or len(lo)!=len(ids):
        raise ArithmeticError('different area-normalized movie')
    (o/'world-time-spline-sites.bin').write_bytes((K.astype('<f8')/DEN).tobytes())
    Path('chosen-full-step-slabs.txt').write_text(''.join(f'{j} {int(r)}\n' for j,r in zip(ids,lo)))
    Path('cover.cpp').write_text(''.join(strings())+NET+MAIN)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','cover.cpp','-o','cover'],check=True)
    try:subprocess.run(['./cover',str(dn),str(dd)],check=True)
    finally:(o/'world-time-spline-sites.bin').unlink(missing_ok=True)
    rr=np.loadtxt(o/'continuous-new-full-step-slab-counts.txt',ndmin=2,dtype=np.int64)
    if not np.array_equal(rr[:,0],ids) or not np.array_equal(rr[:,1],lo):raise ArithmeticError('incomplete slab list')
    print('complete released physical world coverage',sel,[dn,dd],rr.sum(0).tolist(),flush=True)
    report(o,'whole_dynamic_area_normalized_selected_free_initial_sheared_shape_coverage.json',
           dict(selected=sel,diameter=[dn,dd],intervals=len(ids),counts=rr.sum(0).tolist(),
                focal_remaining=int(rr[:,5].sum()),pairs_remaining=int(rr[:,-1].sum())))
if __name__=='__main__':main()
