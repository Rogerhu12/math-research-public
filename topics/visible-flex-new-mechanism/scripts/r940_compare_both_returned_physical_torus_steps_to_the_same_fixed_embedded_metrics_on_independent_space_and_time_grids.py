"""Re-evaluate one selected integrable world and its parent on new space, time, shape and harmonic sets against two independent frozen targets."""
import json
from pathlib import Path
import numpy as np
from flint import ctx,arb
from selected_embedded_reference import load_world,material,frame,bank,costs,old_reference
from embedded_affine_candidate import target
from affine_conformal_rows import Basis,points,SH,DEN,mix
from after_positive_chart_physics import hot_sites
from real_quadratic_world_trial import get_coeff,sample_H,period_record
from next_anisotropic_torus import price
from spatial_quadratic_world import apply_movie
from off_knot_physical_rows import preserved
from constant_area_parallel_repair import report

def paths(K,ts,p):
    a=p/'world_changes_steered_by_the_actual_anchored_chart_and_all_off_knot_contact_rows.npz'
    b=p/'integrable_coarse_physical_control_updates_of_the_registered_quadratic_torus.npz'
    if a.exists()==b.exists():raise ArithmeticError('exactly one physical direction required')
    if a.exists():
        z=np.load(a);reader=json.loads((p/'true_off_knot_physical_update_on_the_actual_quadratic_registered_torus.json').read_text())
        def evaluate(gain):return apply_movie(K,get_coeff(ts,z['controls_times'],z['direction'],gain))
        kind='integrable_quadratic'
    else:
        from large_periodic_world_loads import Projector
        from full_periodic_world_driver import ticks
        z=np.load(b);pp=Projector();reader=json.loads((p/'actual_full_spatial_torus_response_and_finite_geometry_guarded_spectral_steps.json').read_text())
        def evaluate(gain):return pp.world(K,ticks(ts,z['nodes'],z['direction'],gain))
        kind='integrable_periodic'
    return kind,evaluate,reader

def main():
    ctx.prec=186;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,ts,g,prior=load_world();g['material_map']=lambda q,t:material(q,t,g)
    kind,world,source=paths(K,ts,p);initial_proof=g['proof']
    sec=np.load(p/'one_equal_area_physical_reference_for_the_selected_true_quadratic_torus.npz')
    M=sec['physical_tensor'].astype(float)/int(sec['denominator']);tref=float(sec['time'])
    q=np.vstack((g['q'],points((51,59),.827)));area=Basis(points((101,111),.281),*SH,1)
    g['BA']=area;g['q']=q;h16=old_reference(g,q);g['Hinv']=np.linalg.inv(np.linalg.cholesky(h16))
    T,Z=frame(K,ts,tref,g,q,area);newH=target(T,Z,M)[0]
    # The new target always comes from the original accepted quadratic world,
    # even when a different full physical family is under test.
    short=np.unique(np.r_[ts[::5],ts[[0,1,2,139,140,168,-1]],(np.arange(51)+.673)/51])
    full=np.unique(np.r_[ts,prior,sec['held'],(np.arange(109)+.481)/109])
    bh=(37,43);B=Basis(points(bh,.217),*SH,1);ht=np.unique(np.r_[short,ts[::3],ts[[0,140,-1]]])
    # The period routine requires an unshifted grid for its derivative layout.
    # A common flat translation of the uniform grid requires no change in its
    # periodic difference operator; here use the original zero origin.
    B=Basis(points(bh),*SH,1)
    HG=period_record(sample_H(K,ts,ht,B,bh),ht,ts)
    field=bank(K,ts,g,q,area,full);old=costs(field,h16);new=costs(field,newH);del field
    peak=full[np.unique(np.r_[np.argsort(-old[:,0])[:7],np.argsort(-old[:,1])[:7],np.argsort(-new.max(1))[:4]])]
    short=np.unique(np.r_[short,peak])
    step=source['trials'] if kind=='integrable_periodic' else source['trial_worlds']
    gains=[float(z['gain']) for z in step]
    sel=source['selected'];refgain=gains[int(sel)] if sel is not None else .125
    gains=np.unique(np.r_[refgain,refgain/2,refgain/4,.03125]).tolist()
    ranks=[];proposals=[]
    for gain in gains:
        Y=world(gain);w=bank(Y,ts,g,q,area,short)
        a,b=costs(w,h16),costs(w,newH);h=period_record(sample_H(Y,ts,ht,B,bh),ht,ts)
        ranks.append((float(a.max()),len(proposals)));proposals.append(dict(gain=gain,short_h16=float(a.max()),short_static=float(b.max()),harmonic=h))
    # Re-evaluate the returned gain as well as the strongest new physical gain.
    selected={min(ranks)[1],gains.index(refgain)}
    proof_weights=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    allq=np.vstack((g['BG'].x,points((61,67),.317)))
    _,ii=np.unique(np.rint(allq*1e8).astype(np.int64),axis=0,return_index=True)
    g['BG']=Basis(allq[np.sort(ii)],*SH,2)
    checks=np.unique(np.r_[short,ts[::3],ts[[0,1,2,3,207,208,227,230,231,-1]]]);base_geom=price(K,ts,checks,g,())[0]
    geom0=float(base_geom[:,2:4].max());out=dict(material=q,times=full,inherited=old,alternative=new,period_times=ht,geometry_times=checks,initial_geometry=base_geom)
    accepted=[]
    for j in sorted(selected):
        v=proposals[j];Y=world(v['gain'])
        w=bank(Y,ts,g,q,area,full);aa,bb=costs(w,h16),costs(w,newH);del w
        geom=price(Y,ts,checks,g,())[0]
        proof=preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],proof_weights,initial_proof)
        D=float(arb(proof['initial_physical_diameter']).upper());gr=float(geom[:,2:4].max()*D/g['D']);sg=[float(arb(r['lower']).lower()) for r in proof['signed']]
        v.update(full_h16=float(aa.max()),full_static=float(bb.max()),full_geometry=gr,signs=sg,D=D,image=proof['image_motion'])
        out['current_h16_'+str(j)]=aa;out['current_static_'+str(j)]=bb;out['physical_geom_'+str(j)]=geom
        if aa.max()<old.max()-1e-6 and gr<1 and min(sg)>.3 and arb(proof['image_motion'])>0 and all(v['harmonic'][l]<HG[l]-1e-6 for l in (0,1)):
            accepted.append((float(aa.max()),j,proof))
    chosen=min(accepted,key=lambda z:z[0]) if accepted else None
    np.savez_compressed(o/'independent_registered_spatial_spectrum_of_the_actual_post_chart_world_step.npz',**out)
    result=dict(kind=kind,previous_selected=sel,initial_h16=float(old.max()),initial_static=float(new.max()),initial_harmonic=HG,
        parent_geometry=geom0,materials=len(q),full_times=len(full),spatial_geometry=len(ii),actual_geometry_times=len(checks),trials=proposals,
        selected=None if chosen is None else chosen[1],proof=None if chosen is None else chosen[2])
    report(o,'independent_space_and_time_replay_of_the_two_fixed_metrics_and_actual_physical_focal_constraints.json',result)
    print('independent complete fixed-target material spectrum, periods and physical incidences',kind,old.max(),new.max(),geom0,proposals,result['selected'],flush=True)
if __name__=='__main__':main()
