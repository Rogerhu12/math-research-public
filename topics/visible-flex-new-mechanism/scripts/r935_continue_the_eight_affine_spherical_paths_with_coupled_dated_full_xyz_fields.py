"""Continue the eight actual spherical fits on their common octic metric and refine their actual initial diameter."""
from r935_reopen_the_two_actual_time_legs_in_the_sphere_control_directions_at_dated_extrema import Path as Reopened,named as named_grid,directions,update
from r935_refine_true_endpoint_diameter_by_pairs_of_shrinking_material_cells import improve
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
from time import monotonic_ns
import numpy as np
from scipy.linalg import solve
from r935_continue_the_two_returned_octic_states_by_free_positive_temporal_numerators import OcticWorld
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import Jacobi
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_coupled_threefold_and_thirteenfold_position_clocks_on_two_physical_legs import block,expand
from r935_the_bounded_high_order_response_of_the_two_actual_secondary_bodies import read
from r935_two_native_label_charts_and_saved_secondary_contacts_at_their_original_loads import history
from r935_affine_reproduction_and_normalized_spherical_controls_for_the_returned_octic_paths import (
    AveragedPath,all_time_gram)
from r935_directed_endpoints_of_the_two_affine_reproducing_spherical_paths import End,both_ends
from r935_reopen_thin_material_tangents_and_retain_all_previous_octic_contacts import retained_grid,chord_seed,reopen


def run(cfg,files,out,pair):
    start=monotonic_ns();excluded=0;cost={}
    doc=dict(identity=cfg['identity'],pair=pair,source=cfg['source'],status='restoring',branches=[],
        qualified=False,physical_clock='R=diag(-1,-1,1); Y0(1-S5(2u),n) then R Y1(S5(2u-1),R n); S5(t)=10t^3-15t^4+6t^5')
    def io(fn):
        nonlocal excluded
        t=monotonic_ns()
        try:return fn()
        finally:excluded+=monotonic_ns()-t
    def pay(label,fn):
        before=monotonic_ns();old=excluded
        try:return fn()
        finally:
            row=cost.setdefault(label,[0,0]);row[0]+=1;row[1]+=monotonic_ns()-before-(excluded-old)
    def save():
        fee=monotonic_ns()-start-excluded
        doc['exclusive_science_ns']=fee;doc['costs']={**cost,'other numerical and active work':[1,fee-sum(v[1] for v in cost.values())]}
        def write():
            p=out/'summary.tmp';p.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n');p.replace(out/'summary.json')
        io(write)
    def say(*args):io(lambda:print(*args,flush=True))
    io(lambda:out.mkdir(parents=True,exist_ok=True));save()
    try:
        parent,prev,clocks,old,donor=io(lambda:[json.loads(p.read_text()) for p in files])
        pin=cfg["eight"][pair]
        if (parent["exclusive_science_ns"]!=pin["fee"] or sum(r[1] for r in parent["costs"].values())!=pin["fee"] or
            parent["source"]!=cfg["source"] or parent["fixed_metric_sha256"]!=cfg["original"]["metric"] or
            [b["accepted"] for b in parent["branches"]]!=[5,6,5,6] or parent["pair"]!=pair):
            raise ValueError("different returned fit archive or branch accounts")
        doc["eight_parent"]=pin
        docs=(prev,clocks,old,donor)
        for k,p in zip(('source','coupled','original','donor'),docs,strict=True):
            if p['exclusive_science_ns']!=cfg[k]['fee']:raise ValueError('different exclusive ledger in '+k)
        if (prev['parent_cost_ns']!=clocks['exclusive_science_ns'] or clocks['original_fee']!=old['exclusive_science_ns']
            or clocks['donor_fee']!=donor['exclusive_science_ns'] or any(
              d['fixed_metric_sha256']!=cfg['original']['metric'] for d in (prev,clocks,old)) or
            [x['accepted'] for x in prev['branches']]!=cfg['source']['updates'] or
            [x['accepted'] for x in clocks['branches']]!=cfg['coupled']['updates']):
            raise ValueError('the four true returned states, their ancestry, or the original metric disagree')
        w=pay('restore the fixed octic middle, its original and transferred Cartesian fields',lambda:OcticWorld(old,donor))
        w.fields.extend([{int(k):[Jacobi(r['alpha'],r['co']) for r in v] for k,v in f.items()}
                         for f in clocks['all_new_polar_fields']])
        w.dimension+=18
        grids=[pay('build physical evaluation charts',lambda g=g:w.chart(g)) for g in cfg['grids']]
        named,req=pay('restore earlier dated measurements and add neighbors of the new eight-state extrema',
            lambda:named_grid(w,parent,grids[-1],cfg['history_stride'],cfg['neighborhood_angle']))
        for grid in [named,*grids]:
            for side,c in enumerate(grid[:2]):c.patch_leg=side
        doc.update(fixed_metric_sha256=w.digest,previous_history_labels=named[0].labels,previous_history_requests=req)
        save()
        for idx,b in enumerate(parent['branches']):
            keep=b['choice']['protect_original_first_velocity']
            path=pay('restore the unchanged material representation and all actual time coefficients',lambda:Reopened(b))
            q=path.seed.copy()
            st=dict(source_branch=b['source_branch'],source_choice=b['choice'],parent_updates=b['accepted'],
                sites=path.axes,source_velocity=path.slope,coefficients=q,accepted=0,trials=[],
                status='restored',eight_index=idx,original_endpoint=b['endpoint'])
            doc['branches'].append(st);save()
            parent_D=Q(b['endpoint']['diameter_upper']) if keep else None
            def observation(y):
                return [read(g,None,y,keep,cfg['train_loads'],cfg,whole=parent_D,piece=path.piece) for g in grids[:2]]+[
                    history(named,req,None,y,keep,cfg,whole=parent_D,piece=path.piece)]
            def merit(obs,goal):
                vals=[x['score'] for x in obs]
                return max(vals)+.16*np.mean(vals)+cfg['retention']*max(0.,goal-min(x['metrics'][3] for x in obs))
            try:
                obs=pay('actual resulting spacetime shape and dates of old peaks',lambda:observation(q))
                goal=min(.3,min(v['metrics'][3] for v in obs));score=merit(obs,goal)
                st.update(started_metrics=[v['metrics'] for v in obs],score=score);save()
                for step in range(cfg['visits']):
                    n,fields=pay('whole material spatial Riesz directions and simultaneous temporal controls',
                        lambda:directions(path,grids[1],named,req,obs[-1],keep,step,cfg))
                    st['latest_direction_fields']=fields
                    def equations():
                        out=[read(g,None,q,keep,cfg['train_loads'],cfg,step,None,piece=path.piece) for g in grids[:2]]
                        out.append(history(named,req,None,q,keep,cfg,step,None,piece=path.piece))
                        A,h=reopen(path,grids[0],named,req,q,keep,step,None,cfg)
                        return A+sum(v[1] for v in out),h+sum(v[2] for v in out)
                    A,h=pay('same physical two-jet and doubly ordered contact equations on all open directions',equations)
                    scale=np.maximum(.015,np.sqrt(np.maximum(0,np.diag(A))))
                    d=solve(A/scale[:,None]/scale[None,:]+cfg['ridge']**2*np.eye(len(h)),h/scale,assume_a='pos')/scale
                    d=d[1:];d*=min(1.,cfg['trust']/max(1.e-12,np.max(abs(d))))
                    winner=None
                    for size in cfg['scales']:
                        trial=update(path,q,size*d)
                        rec=dict(visit=step,gain=size);st['trials'].append(rec)
                        try:
                            res=pay('actual finite changes of all spatial and temporal controls',lambda:observation(trial))
                            val=merit(res,goal);rec.update(score=val,metrics=[o['metrics'] for o in res])
                            margin_ok=not keep or all(v['metrics'][1]<=max(1.,base['metrics'][1])+1.e-10 and
                                    v['metrics'][2]>=min(0.,base['metrics'][2])-1.e-10 for v,base in zip(res,obs,strict=True))
                            if margin_ok and val<score and min(o['metrics'][3] for o in res)>=cfg['material_retention']*goal:
                                score=val;winner=(trial,res,rec)
                        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:rec['error']=repr(ex)
                    if winner is not None:
                        q,obs,rec=winner;rec['accepted']=True;st.update(coefficients=q,score=score,accepted=st['accepted']+1)
                    save()
                ends=[End(w,path.axes[s],path.lam,path.degree,q[s,-1]) for s in (0,1)]
                z=[path.piece(c,None,q,keep,1.,None,None) for c in grids[-1][:2]]
                cert=b['endpoint'] if not st['accepted'] else pay('two complete updated endpoints and O(3) material registration',lambda:both_ends(*ends,*z,cfg))
                if keep:
                    assert np.array_equal(q[0,-1],path.seed[0,-1])
                    current=Q(cert['diameter_upper']);D0=min(current,parent_D)
                    cert=dict(cert,diameter_upper=str(D0),lower_ratio=str(Q(cert['lower_ratio'])*current/D0),
                              image_gap=str(max(Q(0),(Q(cert['terminal_chord_lower'])-D0)/2)))
                cert=pay('new exact shrinking cell pair diameter of the actual initial surface',
                          lambda:improve(ends[0],cert,obs[0]['anchor']['diameter_material'],cfg))
                D=Q(cert['diameter_upper'])
                held=pay('independent full-radius physical rows',lambda:read(grids[-1],None,q,keep,cfg['held_loads'],cfg,whole=D,piece=path.piece))
                saved=pay('all old pairs and extreme labels on the final positions at the new full radius',
                          lambda:history(named,req,None,q,keep,cfg,whole=D,piece=path.piece))
                times=pay('all native time Gram Bernstein coefficients at finite independent tags',lambda:[
                    all_time_gram(path,c,q,keep,cfg['time_bisections']) for c in grids[-1][:2]])
                st.update(status='returned',endpoint=cert,whole=held,history=saved,finite_tag_time_hulls=times,
                          image_witness=bool(keep and b['image_witness'] and prev['branches'][b['source_branch']]['protected_first_velocity']) or Q(cert['image_gap'])>0)
                save();say('REOPENED_SPHERICAL_PATH_RETURN',b['source_branch'],b['choice']['name'],st['accepted'],held['metrics'],
                           saved['metrics'],cert['lower_ratio'],cert['diameter_upper'],st['image_witness'])
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                st.update(status='physical evaluation failed with current coefficients retained',error=repr(e));save()
        doc['status']='completed physical proposals';save()
    except Exception as e:
        doc.update(status='interrupted with all fitted states retained',error=repr(e));raise
    finally:save();say('REOPENED_SPHERICAL_PATH_EXCLUSIVE_NS',doc['exclusive_science_ns'])


if __name__=='__main__':
    a=argparse.ArgumentParser()
    for name in ('config','returned','source','coupled','original','donor','out'):a.add_argument('--'+name,type=Path,required=True)
    a.add_argument('--pair',type=int,required=True)
    v=a.parse_args();run(json.loads(v.config.read_text()),[v.returned,v.source,v.coupled,v.original,v.donor],v.out,v.pair)
