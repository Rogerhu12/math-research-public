"""Verify the eight changed pieces of the fifth released-start movie.

The other 324 pieces already satisfy the directed radius transfer.
Every material point of every new prefix slab is checked against its
own absolute scale and the diameter of the new physical starting shape.
"""
from pathlib import Path
import json
import subprocess
import numpy as np
from flint import arb,ctx
from integrated_area_bernstein_movie import enclose
from certify_dynamic_full_step import strings,NET,MAIN
from direct_positive_harmonic_torus import DEN,direct_diameter
from constant_area_parallel_repair import report

def rebuilt(f,v,bank,ix):
    K=f['world']+v['world_increment']
    cut=int(bank['prefix']);ts=f['time']
    if not np.array_equal(bank['time'],ts):raise ValueError('different time domains')
    s=np.minimum(ts[:cut+1]/ts[cut],1.)
    fade=1-s**2*(3-2*s)
    raw=K[:cut+1]+np.rint(fade[:,None,None,None]*(bank['initial'][ix]-K[0])).astype(np.int64)
    if not np.array_equal(raw[0],bank['initial'][ix]) or not np.array_equal(raw[-1],K[cut]):
        raise ArithmeticError('incorrect end of changed interval')
    return raw

def main():
    ctx.prec=180;o=Path('world');o.mkdir(exist_ok=True);p=Path('previous')
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    b=np.load(p/'released_initial_world_tori_and_their_exact_area_normalized_tails.npz')
    rec=json.loads((p/'directed_tail_radius_transfers_after_changed_initial_efficiency.json').read_text())['records']
    ix=5;raw=rebuilt(f,v,b,ix);r=rec[ix];n,d=direct_diameter(raw[0])
    if r['untransferred_tail'] or r['transferred_tail']!=324 or r['initial_diameter_upper']!=[int(n),int(d)]:
        raise ArithmeticError('wrong transfer or starting diameter')
    areas,lower,upper=enclose(raw,[arb(w) for w in r['initial_area']],o)
    ids=np.arange(len(lower))
    (o/'world-time-spline-sites.bin').write_bytes((raw.astype('<f8')/DEN).tobytes())
    Path('chosen-full-step-slabs.txt').write_text(''.join(f'{j} {int(s)}\n' for j,s in zip(ids,lower)))
    Path('prefix.cpp').write_text(''.join(strings())+NET+MAIN)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','prefix.cpp','-o','prefix-proof'],check=True)
    try:subprocess.run(['./prefix-proof',str(n),str(d)],check=True)
    finally:(o/'world-time-spline-sites.bin').unlink(missing_ok=True)
    a=np.loadtxt(o/'continuous-new-full-step-slab-counts.txt',ndmin=2,dtype=np.int64)
    if not np.array_equal(a[:,0],ids) or not np.array_equal(a[:,1],lower):raise ArithmeticError('wrong cover')
    np.savez_compressed(o/'changed_start_true_area_prefix_scale_enclosures.npz',area=areas,
             lower=lower,upper=upper,denominator=2**32)
    print('complete true area restored-start movie',ix,[n,d],a.sum(0).tolist(),r['transferred_tail'],r['motion'],flush=True)
    report(o,'eight_changed_equal_area_spline_slabs_and_the_remaining_directed_radius_tests.json',
        dict(world=ix,diameter=[int(n),int(d)],counts=a.tolist(),focal_remaining=int(a[:,5].sum()),
             pairs_remaining=int(a[:,-1].sum()),transferred_tail=r['transferred_tail'],motion=r['motion']))
if __name__=='__main__':main()
