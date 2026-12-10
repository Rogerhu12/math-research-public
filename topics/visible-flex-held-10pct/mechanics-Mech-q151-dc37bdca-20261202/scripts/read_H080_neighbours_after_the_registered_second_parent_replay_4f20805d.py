"""Read a continued physical field and verify its two distinct parent-replay records."""
import argparse
import inspect
import json
from pathlib import Path
import numpy as np

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io
import read_H080_neighbours_after_exact_parent_force_replay_recovery_4f20805d as previous_reader

HERE=Path(__file__).resolve()
ORIGINAL=['scripts/read_H080_neighbour_equilibrium_in_explicit_physical_coordinates_4f20805d.py',
          '0e1350b26f25c08f5b9f4267d57ade9a738282ccc459cd4ff3c4d3ff217a6673']
PHYSICAL=["scripts/contact_H080_neighbours_resume_the_registered_second_parent_and_its_paired_work_4f20805d.py","969f09b16ada954be8f359c0e2bba6a152d793a8f934f96a6ddaf86cdaab218c"]
PREVIOUS_READER=["scripts/read_H080_neighbours_after_exact_parent_force_replay_recovery_4f20805d.py","a807271f17a161b168a7c7a31bc4ec56b89d5a8cb148f2c80bbd2bb41c0b058a"]


def close(a,b,allowance):
    return abs(float(a)-float(b))<=float(allowance)+np.finfo(float).tiny


def audit_second(b,p,report,original,worker):
    base,prior,evidence,pending=worker.settings(p)
    state=prior['current']['source'][2]
    seed=worker.SEED+'/'
    records=[]
    origin=b.doc(io.ORIGIN)
    source=seed+'registration.json'
    if source not in b.names:
        io.require(report['current'] is None or report['current']['accepted_new_steps']<=worker.INDEX,
                   'New fields without registered replay inputs')
        if report['current'] is not None:
            spec=io.doc(p[worker.EXTRA])
            io.require(report['current']['source']==spec['state'],
                       'Different field before the second-parent recovery was installed')
            for ref in (spec['state'],spec['direction'],spec['work']):
                b.npz(ref[0])
                io.require(b.read[ref[0]]==ref, 'Changed inherited work without the second-parent registration')
            io.require(not any(name.startswith('search/step_0002/') and name!=spec['work'][0] and
                           name.endswith(('/tiles.npz','/work.npz','/decision.json')) for name in b.names),
                       'Additional material without the second-parent registration')
        return dict(available=False,original_parent=prior['current']['source'],replays=[],
                    scientific_acceptance=None)
    reg=b.doc(source)
    io.require(reg['policy']==p[worker.EXTRA] and reg['original_archive']==prior['original_archive'] and
               reg['original_state']==prior['current']['source'] and reg['original_work']==pending,
               'Different replay-input provenance')
    work=b.npz(seed+'original_work.npz')
    direction=b.npz(seed+'original_direction.npz')
    io.require(b.read[seed+'original_work.npz']==reg['work'] and reg['work'][1:]==pending['member'][1:] and
               b.read[seed+'original_direction.npz']==reg['direction'],
               'Different protected original replay input')
    worker.verify_work(work,pending)
    dm=worker.verify_direction(direction,prior,pending)
    spec=io.doc(p[worker.EXTRA])
    current_dir=b.npz('search/directions/2.npz')
    io.require(b.read['search/directions/2.npz']==spec['direction'], 'Different actual direction container')
    io.require(b.read['search/directions/2.npz'][1:]==reg['direction'][1:],
               'Changed original pending direction bytes')
    saved=b.npz(prior['current']['source'][0])
    io.require(all(worker.raw(saved[k])==value for k,value in zip(
        ('x','d','gs','gc','physical','travel','gd'),
        (evidence['source_binding']['expected_saved_raw'][key] for key in
        ('x','d','shell_gradient','saved_contact','saved_physical','saved_travel','saved_contact_travel')))),
        'Different signed accepted-state payloads')
    io.require(b.read[prior['current']['source'][0]]==prior['current']['source'],
               'Changed exact original second parent')
    frame,Q=original.coordinates(b)
    qualified=[]
    for name in sorted(b.names):
        if not (name.startswith(worker.REPLAYS+'/') and name.endswith('/readback.json')):
            continue
        doc=b.doc(name)
        folder=name.rsplit('/',1)[0]+'/'
        io.require(doc['schema']==worker.POLICY and doc['entry']==PHYSICAL and
                   doc['policy']==p[worker.EXTRA] and doc['anchor_state']==prior['current']['source'] and
                   all(doc['coordinates'][k]==frame[k]==prior['coordinates'][k] for k in doc['coordinates']) and
                   doc['saved_observation']==prior['current']['actual'] and
                   doc['historical_empirical_force_allowance'] is None and doc['saved_arrays_replaced'] is False and doc['original_trial_acceptance_unchanged'] is True,
                   'Different same-point replay evidence owner')
        producer=doc['producer']
        request=io.doc(producer['plan'])
        io.require(request['entry']==PHYSICAL and request.get(worker.EXTRA)==p[worker.EXTRA] and
                   io.producer(producer['plan'],producer['run_id'],producer['source_commit'],producer['run_attempt'])==producer,
                   'Different actual replay producer')
        io.require(folder==worker.REPLAYS+'/%s_%s/'%(producer['run_id'],producer['run_attempt']),
                   'Different replay-execution directory')
        f=b.npz(folder+'forces.npz')
        io.require(b.read[folder+'forces.npz']==doc['forces'] and set(f)==set(doc['force_payload']) and
                   all(worker.raw(v)==doc['force_payload'][k] for k,v in f.items()),
                   'Different saved replay arrays')
        for k in ('x','d','gs','gc','gd','physical','travel'):
            io.require(worker.raw(f[k])==worker.raw(saved[k]),'Changed original replay array '+k)
        repeated={}
        mapping={'contact':'gc','contact_travel':'gd','physical':'physical','travel':'travel'}
        for prefix in ('live','repeated'):
            io.require(f[prefix+'_physical'].shape==(3027,) and f[prefix+'_travel'].shape==(2,) and
                       f[prefix+'_projected'].shape==(3023,) and
                       all(np.isfinite(f[prefix+'_'+k]).all() for k in (*mapping,'projected')) and
                       worker.raw(f['gs']+f[prefix+'_contact'])==worker.raw(f[prefix+'_physical']) and
                       worker.raw(f[prefix+'_contact_travel']+f['d'])==worker.raw(f[prefix+'_travel']),
                       'Different same-point force arithmetic')
            ob=doc[prefix+'_observation']
            io.require(ob['x_sha256']==worker.raw(f['x']) and ob['d_sha256']==worker.raw(f['d']) and
                       ob['shell_gradient']==worker.raw(f['gs']) and ob['contact_gradient']==worker.raw(f[prefix+'_contact'])
                       and ob['physical_total']==worker.raw(f[prefix+'_physical']) and
                       ob['travel_total']==worker.raw(f[prefix+'_travel']) and ob['operator_identity']==frame['operator'],
                       'Different same-point observation')
            original.stationarity(ob)
        for k in (*mapping,'projected'):
            repeated[k]=worker.raw(f['live_'+k])==worker.raw(f['repeated_'+k])
        io.require(repeated==doc['repeated'],'Different actual repeated-force comparison')
        ci=max(worker.norminf(f['gc']),worker.norminf(f['live_contact']))
        cl=max(worker.norm2(f['gc']),worker.norm2(f['live_contact']))
        comparisons=dict(
            contact=worker.vector_comparison(f['gc'],f['live_contact'],evidence['differences']['contact'],ci,cl),
            physical=worker.vector_comparison(f['physical'],f['live_physical'],evidence['differences']['physical'],
                         worker.norminf(f['gs'])+ci,worker.norm2(f['gs'])+cl))
        io.require(comparisons==doc['comparison'],'Different measured same-point comparison')
        live=(doc['energy']['live_Nmm'],None,doc['live_observation'])
        repeated_energy=(doc['energy']['repeated_Nmm'],None,doc['repeated_observation'])
        energies=worker.energy_comparison(prior['current']['actual'],live,repeated_energy)
        io.require(energies==doc['energy'] and energies['prior_diagnostic_energy'] is None and
                   live[0]/1000==live[2]['total_potential_J'] and
                   repeated_energy[0]/1000==repeated_energy[2]['total_potential_J'],
                   'Different actual ordinary energy replay')

        delta=f['live_physical']-f['physical']
        dt=f['live_travel']-f['travel']
        computed=np.r_[Q.T@delta,dt]
        allowance=np.r_[8*np.finfo(float).eps*Q.shape[0]*(np.abs(Q).T@np.abs(delta)),np.zeros(2)]
        measured=f['projected_difference']
        info=doc['projected_force_difference']
        io.require(measured.shape==(3023,) and worker.raw(measured)==info['sha256'] and
                   worker.norminf(measured)==info['infinity_norm'] and worker.norm2(measured)==info['l2'] and
                   np.all(np.abs(computed-measured)<=allowance+np.finfo(float).tiny),
                   'Different propagated replay difference in the real Q')
        checks=dict(material_traversals_unchanged=doc['material_traversals']==0,
                    saved_shell_unchanged=worker.raw(f['live_shell_gradient'])==worker.raw(f['gs'])==worker.raw(f['repeated_shell_gradient']),
                    travel_total_exact=worker.raw(f['live_travel'])==worker.raw(f['travel']),
                    contact_travel_exact=worker.raw(f['live_contact_travel'])==worker.raw(f['gd']),
                    replay_repeated_exact=all(repeated.values()),
                    contact_compatible=comparisons['contact']['compatible'],physical_compatible=comparisons['physical']['compatible'],
                    energy_compatible=energies['compatible'],energy_repeat_exact=energies['repeated_exact'],
                    original_pose=bool(live[2]['proper_pose'] and live[2]['constraint_residual']<1e-7),
                    same_operator=live[2]['operator_identity']==frame['operator'])
        io.require(checks==doc['checks'] and doc['qualified'] is bool(all(checks.values())),
                   'Different registered-parent replay qualification')
        bound=doc['original_scale_difference']
        io.require((bound['supported'] and bound['original_scale_bound']==max(bound['groups'].values())) or
                   (not bound['supported'] and bound['original_scale_bound'] is None),
                   'Different reported original-scale propagation')
        direction_name=folder+'direction.json'
        direction_summary=None
        direction_passed=False
        if direction_name in b.names:
            dr=b.doc(direction_name)
            dlt=direction['delta']
            disp=direction['displacement']
            io.require(dr['schema']==worker.POLICY and dr['anchor_state']==prior['current']['source'] and
                       dr['direction']==b.read['search/directions/2.npz'] and
                       dr['original_owner']==dm['owner'] and dr['original_pending']==pending and
                       dr['protected_input']==reg and dr['points']==pending['owner']['points'] and
                       dr['original_slope_Nmm']==dm['slope_Nmm'] and
                       dr['original_direction_and_Armijo_slope_retained'] is True,
                       'Different original direction/slope recovery proof')
            expected_owner=dict(state=state,operator=frame['operator'],gradient=worker.raw(f['live_projected']),
                                physical=worker.raw(f['live_physical']),fingers=worker.raw(f['live_travel']),index=worker.INDEX)
            io.require(dr['live_owner']==expected_owner,'Different live replay force owner')
            old=float(f['physical']@disp+f['travel']@dlt[-2:])
            now=float(f['live_physical']@disp+f['live_travel']@dlt[-2:])
            de=float(delta@disp+dt@dlt[-2:])
            old_allow=8*np.finfo(float).eps*len(disp)*(np.abs(f['physical'])@np.abs(disp)+
                                                                       np.abs(f['travel'])@np.abs(dlt[-2:]))
            now_allow=8*np.finfo(float).eps*len(disp)*(np.abs(f['live_physical'])@np.abs(disp)+
                                                                       np.abs(f['live_travel'])@np.abs(dlt[-2:]))
            de_allow=8*np.finfo(float).eps*len(disp)*(np.abs(delta)@np.abs(disp)+np.abs(dt)@np.abs(dlt[-2:]))
            io.require(close(old,dr['saved_dot_Nmm'],old_allow) and close(now,dr['live_dot_Nmm'],now_allow) and
                       close(de,dr['delta_dot_Nmm'],de_allow) and
                       dr['qualified'] is bool(all(dr['checks'].values())),
                       'Different measured saved/live directional-work comparison')
            eps=np.finfo(float).eps
            dcheck=Q@dlt[:-2]
            dallow=8*eps*Q.shape[1]*(np.abs(Q)@np.abs(dlt[:-2]))+np.finfo(float).tiny
            io.require(np.all(np.abs(dcheck-disp)<=dallow),'Different original physical displacement')
            io.require(not dr['qualified'] or (np.isfinite(dr['live_dot_Nmm']) and dr['live_dot_Nmm']<0),
                       'Qualified original pending direction is not a live descent')
            direction_passed=bool(dr['qualified'])
            direction_summary=dict(source=b.read[direction_name],original_owner=dm['owner'],live_owner=expected_owner,
                                   original_slope_Nmm=dm['slope_Nmm'],live_dot_Nmm=dr['live_dot_Nmm'],
                                   delta_dot_Nmm=dr['delta_dot_Nmm'],points=dr['points'],
                                   original_direction_and_Armijo_slope_retained=True,qualified=direction_passed)
        accepted_after_anchor=bool(report['current'] and report['current']['accepted_new_steps']>worker.INDEX)
        if doc['qualified'] and direction_passed:
            qualified.append(b.read[name])
        records.append(dict(source=b.read[name],forces=doc['forces'],producer=producer,qualified=doc['qualified'],
                            comparison=comparisons,energy=energies,repeated=repeated,
                            material_traversals=doc['material_traversals'],
                            projected_force_difference=info,
                            original_scale_difference=dict(supported=bound['supported'],
                                original_scale_bound=bound['original_scale_bound'],groups=bound.get('groups')),
                            direction=direction_summary))
    io.require(not (report['current'] and report['current']['accepted_new_steps']>worker.INDEX) or qualified,
               'New accepted fields lack the actual parent-replay recovery proof')
    # Check progress at this exact index, including runs that stopped midway through the next tile group.
    source=pending['member'][0]
    prefix='search/step_0002/'
    if report['current']:
        io.require(source in b.names, 'Missing registered second-parent work')
        live_work=b.npz(source)
        meta=json.loads(live_work['metadata'].item())
        io.require(meta['identity']['group']==pending['owner'] and
                   pending['done']<=meta['done']<=pending['total'], 'Different protected material owner or cursor')
        advanced=(meta['done']>pending['done'] or any(n.startswith(prefix) and n!=source
                   and n.endswith(('/tiles.npz','/work.npz','/decision.json')) for n in b.names))
        io.require(not advanced or qualified, 'Additional paired work lacks a qualified parent and direction')
        if not advanced:
            io.require(b.read[source]==pending['member'],'Changed original partial without material progress')
    refs=original.pages(io.OUTPUT_FOR_REPLAY,'H080_second_parent_replay',records)
    return dict(available=True,schema=worker.POLICY,original_parent=prior['current']['source'],
                original_pending=pending,protected_input=reg,original_readback=spec['accepted_readback'],
                source_stop=spec['failed_stop'],source_manifest=spec['failed_manifest'],empirical_force_allowance=None,records=refs,
                qualified_replays=len(qualified),current_execution=origin,
                recovery_exception_applies_only_to_state=state,
                old_saved_direction_and_Armijo_slope_preserved=True,
                future_trial_acceptance_unchanged=True,scientific_acceptance=None)


def run(a):
    q=io.doc([a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256])
    p=io.doc(q['physical_plan'])
    io.FIXED={r['path']:r for r in p['fixed_sources']}
    io.CACHE=a.grid_dir/'fixed_source'
    io.require(p['entry']==PHYSICAL,'Different registered-parent physical producer')
    io.require(io.module(PREVIOUS_READER) is previous_reader, 'Different original first-parent reader')
    worker=io.module(PHYSICAL)
    original=io.module(ORIGINAL)
    source=inspect.getsource(original.run)
    anchor="            report['archive_read_complete']=True"
    io.require(source.count(anchor)==1,'Different original readback completion boundary')
    def replay_audits(b,p,report):
        first_plan=io.doc(io.doc(p[worker.EXTRA])['failed_request'])
        report['same_point_recovery']=previous_reader.audit(b,first_plan,report,original,worker.previous)
        report['accepted_parent_recovery']=audit_second(b,p,report,original,worker)
    replacement="            replay_audits(b,p,report)\n"+anchor
    scope=dict(original.run.__globals__,HERE=HERE,replay_audits=replay_audits)
    io.OUTPUT_FOR_REPLAY=a.out
    try:
        exec(compile(source.replace(anchor,replacement),str(HERE)+'::original_coordinate_readback','exec'),scope)
        return scope['run'](a)
    except Exception:
        target=a.out/original.RESTORE
        if target.exists():
            target.unlink()
        raise
    finally:
        del io.OUTPUT_FOR_REPLAY


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan',type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    run(a)
