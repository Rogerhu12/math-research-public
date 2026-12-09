"""Join the two physical control movies across one real, independently certified blend.

The old complete tube covers the prefix.  The changed 24/256 world
covers every tail blend with index at least 2.  Comparing their absolute
physical radii and testing the new connector is essential.
"""
from pathlib import Path
from contextlib import chdir
import subprocess
import numpy as np
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from complete_geometric_coverage_of_the_frozen_metric_world import actual
from direct_positive_harmonic_torus import SH,DEN,direct_diameter
from actual_between_site_two_contacts import dlower
from sharp_world_diameter_and_persistent_focal_points import DIAM
from time_dependent_material_clocks_of_frozen_section import signed,range0
from one_embedded_registered_section_as_reference import reference
from joint_true_area_material_torus import area_and_gradient
from certify_complete_areas_and_material_motion import moments,gauss10
from area_of_full_step_and_unique_equal_area_endpoint import motion_interval
from certify_dynamic_full_step import strings,NET,MAIN
from integrated_area_bernstein_movie import enclose
from forward_bounds import I
from constant_area_parallel_repair import report
import spline,json

def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);read=lambda name:np.load(p/name)
    f,K0,K,_=actual(read)
    change=read('all_cartesian_control_shape_update_of_the_actual_five_clock_fixed_reference_movie.npz')
    cand=K+change['increment'];ts=f['time'];old=read('whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    last=json.loads((p/'retained_focal_boxes_of_the_24_of_256_whole_world_update_with_both_periodic_material_labels.json').read_text())
    if last['counts'][1][-1]!=0 or last['counts'][0][0]!=0 or last['old_far']!=62783891:raise ArithmeticError('incorrect suffix tube receipt')
    cert=json.loads((p/'complete_restricted_third_slab_of_the_same_frozen_area_and_five_clock_physical_torus.json').read_text())
    if cert['whole_focal_remaining']!=0 or cert['previous_far']!=62796766:raise ArithmeticError('incorrect prefix tube receipt')
    gs=gauss10();Aold=moments(I(K[0]/DEN),gs,3);Anew=moments(I(cand[0]/DEN),gs,3)
    Astar=moments(I(K0[0]/DEN),gs,2);dn,dd=direct_diameter(cand[0]);dp,dq=direct_diameter(K[0])
    # At this raw prefix diameter, the previous physical tail tube is at least D0/10.
    admissible=min(arb(dp)/dq,arb(dn)/dd*(Aold[0]/Anew[1]).sqrt().lower())
    Q=2**24;highest=int((admissible*Q).lower().floor().unique_fmpz());dl,endpoint=dlower(K[0])
    if arb(highest)/Q<=dl:raise ArithmeticError('retained suffix radius requires too small a true initial diameter')
    raw=sorted({min(highest,int(np.ceil((float(dl.mid())+a)*Q))) for a in (.0001,.0007,.0025)}|{highest})
    core=spline.CPP.replace('int main(int argc,char**argv){','int original_spline_main(int argc,char**argv){')
    core=core.replace('constexpr int n=81,m=73;',f'constexpr int n={SH[0]},m={SH[1]};')
    Path('sharp.cpp').write_text(core+DIAM);(o/'world-time-spline-sites.bin').write_bytes((K[:1]/DEN).astype('<f8').tobytes())
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','sharp.cpp','-o','sharp'],check=True)
    try:subprocess.run(['./sharp',*map(str,raw)],check=True)
    finally:(o/'world-time-spline-sites.bin').unlink(missing_ok=True)
    caps=np.loadtxt(o/'directed-actual-initial-diameter-caps.txt',dtype=np.int64,ndmin=2)
    ok=[int(r[0]) for r in caps if r[-1]==0]
    if not ok:
        report(o,'true_prefix_diameter_prevents_transfer_of_the_existing_suffix_bound.json',dict(lower=str(dl),admissible=str(admissible),caps=caps.tolist()));return
    num=ok[0];D=arb(num)/Q
    if D*(Anew[1]/Aold[0]).sqrt()>arb(dn)/dd:raise ArithmeticError('insufficient physical scale transfer')
    Path('connector.cpp').write_text(''.join(strings())+NET+MAIN)
    program=Path('connector').resolve();subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','connector.cpp','-o',str(program)],check=True)
    trials=[];chosen=None
    for cut in (1,2,3,5,8):
        CC=np.stack((K[cut],cand[cut+1]));wd=Path('connector_'+str(cut)).resolve();wd.mkdir(exist_ok=True)
        with chdir(wd):
            w=Path('world');w.mkdir(exist_ok=True);tab,lo,hi=enclose(CC,Aold,w)
            b=(w/'world-time-spline-sites.bin');b.write_bytes((CC/DEN).astype('<f8').tobytes())
            Path('chosen-full-step-slabs.txt').write_text('0 '+str(int(lo[0]))+'\n')
            try:subprocess.run([str(program),str(num),str(Q)],check=True)
            finally:b.unlink(missing_ok=True)
            row=np.loadtxt(w/'continuous-new-full-step-slab-counts.txt',dtype=np.int64,ndmin=2)[0]
        trials.append([cut,*row.tolist()])
        print('single transition between entire already certified physical time domains',trials[-1],flush=True)
        if row[5]==0 and row[-1]==0:chosen=cut;break
    if chosen is None:
        report(o,'all_tested_new_single_phase_splices_and_their_true_diameter_transfer.json',dict(new_raw_cap=[num,Q],trials=trials));return
    mixed=cand.copy();mixed[:chosen+1]=K[:chosen+1]
    c=read('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    g=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    u=read('new_time_dependent_positive_material_clocks_of_the_frozen_embedded_metric_world.npz')
    h=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz');ix=int(h['shear_parent'])
    end=moments(I(mixed[-1]/DEN),gs,2);sl=(Aold[0]/end[1]).sqrt().lower();su=(Aold[1]/end[0]).sqrt().upper()
    marks,ids=signed(mixed,f,c,ix,list(u['layers']),sl,su,D,old['motion_weights'])
    abs0=(arb(motion_interval(mixed,old['motion_weights'],f['registered_shift'][-1],sl,su,D)[2])*(Astar[0]/Aold[1]).sqrt().lower()).lower()
    BA=Basis(points((79,87),.413),*SH,1);ar=area_and_gradient(K0[0]/DEN,BA)
    q=points((47,53),.417);mc=c['chart'][ix]/int(c['chart_denominator'])
    H=reference(K0,f,float(g['section']),c['time'],mc,q,g['layers']/int(g['denominator']),ar,BA)[0]
    cost=[]
    for t in np.unique(np.r_[np.linspace(0,1,91),ts[::4],ts[:12],1.]):
        layers=[mix(u['nodes'],t,z)/int(u['denominator']) for z in u['layers']]
        gg=reference(mixed,f,t,c['time'],mc,q,layers,ar,BA)[0];cost.append(range0(gg,H))
    price=np.array(cost);final=dict(transition=chosen,raw_D=[num,Q],raw_diameter_lower=str(dl),physical_D_upper=str((D*(Astar[1]/Aold[0]).sqrt()).upper()),
        suffix_raw_D=[int(dn),int(dd)],prefix_A=list(map(str,Aold)),suffix_A=list(map(str,Anew)),spectrum=[price[:,0].min(),price[:,1].max()],
        signed=marks,ids=ids,unmarked_lower=str(abs0),trials=trials,caps=caps.tolist())
    np.savez_compressed(o/'single_certified_transition_from_the_interval_certified_old_initial_torus_to_the_actual_24_of_256_physical_tail.npz',
        initial_prefix_last=chosen,raw_D=np.array([num,Q]),metric_prices=price)
    print('one complete same-area thick physical torus with a globally certified single changed transition',final,flush=True)
    report(o,'the_entire_glued_period_corrected_torus_its_absolute_initial_diameter_and_both_material_motions.json',final)
if __name__=='__main__':main()
