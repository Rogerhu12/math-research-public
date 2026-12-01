"""Continue the returned C180 coefficient bodies with a complete three-rim image and two moving material endpoints."""
import argparse
import json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from r940c_restore_both_ends_and_native_contacts_of_a_returned_periodic_cartesian_family import (
    saved,Carried,Rule,current_training)
from r940c_distances_between_three_moving_spatial_marker_rims import RimPhase,compare,summary,RADIUS
from r940c_move_a_measured_material_packet_and_the_unlabelled_marker_rims_on_the_same_spatial_candidate import proposals
from r940c_the_returned_material_winding_and_the_carried_native_spatial_contacts import inspect_rule,ID
from r940c_measured_closed_ring_requests_for_a_periodic_bend_and_a_common_spatial_field import pooled,specification
from r940c_true_reference_pose_and_diameter_separation_on_both_moving_spatial_endpoints import diameter_upper
from r940c_continue_the_actual_strong_force_return_with_timed_cartesian_hermite_corrections import (
    measured,SCIENCE,STACK,listify,score,keeps_earned)
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra

TRAIN=(37,80,.371,10)
CHECK=(69,112,.633,14)
HELD=(103,144,.271,18)


def diameter(readers,carried,q,original,branch):
    model=carried.model
    same_reference=not model.initial_free or not np.any(q[:20])
    d,pair,x=pooled(readers,carried.op,model,q,same_reference)
    single=carried.diameter(q)
    unchanged=not model.initial_free or np.array_equal(q[:20],branch['q'][:20])
    if unchanged:single=max(single,carried.prior_diameter)
    if single>d:d,pair=single,carried.prior_diameter_labels
    return float(d),pair,x


def curve_pair(original,carried,beta,N):
    return tuple(RimPhase(original.world.mer,original.op.pose,carried.op,carried.model,b,N) for b in (0.,beta))


def rim_read(pairs,q):
    rows=[summary(compare(a,b,q)) for a,b in pairs]
    eligible=[p['raw_gap'] for v in rows if v['positive_regularity_coefficients_in_floating_model'] for p in v['pairs']]
    return rows,max(eligible,default=None)


def loss(r):
    return score({**r,'ratio':r['floating_lower_divided_by_full_D_upper']})+.009*max(0.,
        -(r['rim_gap'] if r['rim_gap'] is not None else RADIUS*-1.)/RADIUS)


def sweep(readers,carried,branch,q,pairs):
    d,di,initial=diameter(readers,carried,q,readers[0].parent,branch)
    old=carried.measure(q,d)
    rules=[inspect_rule(r,carried.op,carried.model,q,d,z) for r,z in zip(readers,initial,strict=True)]
    rims,gap=rim_read(pairs,q)
    low=max(x['lower'] for x in rules);upper=diameter_upper(carried.model,q)
    return dict(eta=max([old['eta'],*[x['eta'] for x in rules]]),
        curvature=max([old['curvature'],*[x['curvature'] for x in rules]]),
        ball=max([old['ball'] if old['ball'] is not None else -np.inf,*[x['ball'] for x in rules]]),
        ratio=low/d,D=d,pooled_diameter_labels=di,analytic_initial_diameter_upper_evaluated=upper,
        floating_lower_divided_by_full_D_upper=low/upper,rim_gap=gap,marker_rows=rims,
        initial_and_moving_material_poses_free=carried.model.initial_free,grid_rows=rules,carried=old)


def preview(records,packets,q0,dq,D,model,pairs):
    e=k=0.;b=-np.inf
    for z,g,ref,B,ix in records:
        y=z+B@dq;E,K,_,_,N=spectra(y,g)
        e=max(e,float(np.max(abs(E))));k=max(k,float(.1*D*np.max(abs(K))))
        ij=np.asarray(ix,int).reshape(-1,2)
        if len(ij):
            a,h=ij.T;delta=y[h,0]-y[a,0]
            proj=np.maximum(abs(np.einsum('ij,ij->i',N[a],delta)),abs(np.einsum('ij,ij->i',N[h],delta)))
            b=max(b,float(np.max(.2*D*proj-np.einsum('ij,ij->i',delta,delta))))
    best=0.
    for beta,x,y,B,F in packets:
        registered=registration(x+B@dq,y+F@dq,14)
        best=max(best,float(registered['lower']))
    q=q0+dq
    _,gap=rim_read(pairs,q)
    return dict(eta=e,curvature=k,ball=b,ratio=best/D,floating_lower_divided_by_full_D_upper=best/diameter_upper(model,q),
                rim_gap=gap)


def current_passes(r,base):
    if not (np.isfinite(loss(r)) and keeps_earned(r,base)):return False
    if base['floating_lower_divided_by_full_D_upper']>=.3 and r['floating_lower_divided_by_full_D_upper']<.3:return False
    if base['rim_gap'] is not None and base['rim_gap']>0 and (r['rim_gap'] is None or r['rim_gap']<=0.):return False
    return loss(r)<loss(base)-1.e-10


def main(parent,reference,out,parent_run,parent_artifact,parent_digest):
    out.mkdir(parents=True,exist_ok=True)
    state=dict(fixed_metric=ID,physical_parent_run=parent_run,physical_parent_artifact=parent_artifact,
        physical_parent_archive_sha256=parent_digest,reference_source_run=46625469817,
        continuous_fixed_metric_reach_and_material_verified=False,complete=False,branches=[],rules=[TRAIN,CHECK,HELD])
    coeff={};timer={};dirty=False
    def checkpoint():
        nonlocal dirty
        at=perf_counter_ns();frame=STACK[-1] if STACK else None
        try:
            tail=max(0,at-timer['at']-frame[0]) if frame is not None and frame is timer.get('frame') else 0
            state.update(science=SCIENCE,new_exclusive_scientific_ns=sum(v['exclusive_ns'] for v in SCIENCE.values())+tail)
            if dirty:
                f=out/'saved.tmp.npz';np.savez_compressed(f,**coeff);f.replace(out/'continued-rim-positions.npz');dirty=False
            f=out/'summary.tmp';f.write_text(json.dumps(state,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        finally:
            if frame is not None:frame[0]+=perf_counter_ns()-at
    @measured('C_full_current_cartesian_solution_including_three_continuous_angular_envelopes_both_ends_and_all_observation_construction')
    def execute():
        nonlocal dirty
        timer.update(at=perf_counter_ns(),frame=STACK[-1])
        original,src,branches=saved(parent,reference)
        state['previous_exclusive_ns']=src['new_exclusive_scientific_ns']
        state['previous_accepted']=src['accepted']
        for branch in branches:
            key=str(branch['index']);q0=branch['q']
            b=dict(parent_index=branch['index'],parent_roles=branch['roles'],inherited_accepted=branch['inherited_accepted'],
                   field=specification(branch['op'],branch['model']),previews=[],actual=[],accepted=[],complete=False)
            state['branches'].append(b);coeff['parent_'+key]=q0;dirty=True
            readers=[]
            try:
                carried=Carried(original,branch);r=Rule(original,TRAIN);readers.append(r)
                d,_,_=diameter(readers,carried,q0,original,branch)
                records,packets,all0,sites=current_training(r,carried,q0,d)
                seed=carried.measure(q0,d)
                b.update(training_sites=sites,inherited_phases=len(carried.groups),inherited_Gram_peak=seed['eta'])
                phases=(np.pi,.6*np.pi)
                designs=[curve_pair(original,carried,t,48) for t in phases]
                offers,trace=proposals(records,packets,all0,d,carried.model,q0,designs)
                b['solver']=trace;checkpoint()
                scores=[]
                for tag,delta in offers:
                    if not np.all(np.isfinite(delta)) or np.max(abs(delta))==0:continue
                    if tag=='current_frame_and_second_form':delta*=min(1.,.10/np.max(abs(delta)))
                    for gain in (.10,.35,.7,1.):
                        dx=gain*delta;q=q0+dx
                        z,_,_=diameter(readers,carried,q,original,branch)
                        pre=preview(records,packets,q0,dx,z,carried.model,designs)
                        n=len(scores);scores.append((q,pre))
                        b['previews'].append(dict(index=n,source=tag,gain=gain,measure=pre))
                if not scores:
                    b.update(complete=True,reason='no nonzero finite proposal on this returned branch');checkpoint();continue
                short=[min(range(len(scores)),key=lambda i:loss(scores[i][1])),
                       max(range(len(scores)),key=lambda i:(scores[i][1]['floating_lower_divided_by_full_D_upper'],-loss(scores[i][1]))),
                       max(range(len(scores)),key=lambda i:((scores[i][1]['rim_gap'] if scores[i][1]['rim_gap'] is not None else -1.e30),-loss(scores[i][1])))]
                b['shortlist']=list(dict.fromkeys(short));checkpoint()
                readers.append(Rule(original,CHECK))
                audits=[curve_pair(original,carried,t,160) for t in (*phases,1.4*np.pi)]
                base=sweep(readers,carried,branch,q0,audits);b['base']=base;checkpoint()
                best=None
                for i in b['shortlist']:
                    q=scores[i][0];z=sweep(readers,carried,branch,q,audits)
                    ok=current_passes(z,base);name='candidate_'+key+'_'+str(i);coeff[name]=q;dirty=True
                    b['actual'].append(dict(index=i,measurement=z,spatial_array=name,finite_improvement=ok))
                    if ok and (best is None or loss(z)<best[0]):best=loss(z),i
                    checkpoint()
                # Always preserve the best genuine nonstationary alternative on the new
                # grid, including a fully recorded failure if it fails the joint comparison.
                selected=best[1] if best else min(b['actual'],key=lambda v:loss(v['measurement']))['index']
                readers.append(Rule(original,HELD))
                fine=[curve_pair(original,carried,t,240) for t in (*phases,1.4*np.pi,.32*np.pi)]
                q=scores[selected][0];base=sweep(readers,carried,branch,q0,fine);end=sweep(readers,carried,branch,q,fine)
                ok=current_passes(end,base);b.update(parent_independent=base,
                    independent=dict(index=selected,measurement=end,spatial_array='candidate_'+key+'_'+str(selected),finite_improvement=ok))
                if ok:b['accepted']=[dict(index=selected,spatial_array='candidate_'+key+'_'+str(selected))]
                b['complete']=True;checkpoint()
            finally:
                for r in readers:r.close()
        state['complete']=True
    try:execute()
    except Exception as err:state['error']=type(err).__name__+' '+str(err);raise
    finally:
        checkpoint()
        print(json.dumps(dict(complete=state['complete'],branches=[dict(parent=b['parent_index'],accepted=b['accepted'],
            end={k:b.get('independent',{}).get('measurement',{}).get(k) for k in
                ('eta','curvature','ball','D','ratio','floating_lower_divided_by_full_D_upper','rim_gap')}) for b in state['branches']],
            new_exclusive_scientific_ns=state['new_exclusive_scientific_ns']),default=listify,allow_nan=False))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('parent',type=Path);p.add_argument('reference',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--parent-run',type=int,required=True);p.add_argument('--parent-artifact',type=int,required=True);p.add_argument('--parent-digest',required=True)
    a=p.parse_args();main(a.parent,a.reference,a.output,a.parent_run,a.parent_artifact,a.parent_digest)
