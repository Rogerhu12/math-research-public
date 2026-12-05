"""Measure the H.6 30-degree fixed-amplitude path in the joined physical displacement space."""
import hashlib
import inspect
import json
from pathlib import Path
import shutil
import time
from types import SimpleNamespace

import numpy as np

import amplitude_H060_fixed_curve_archived_source_fields_4f20805d as parent
import amplitude_H060_fixed_curve_shared_material_work_4f20805d as work
import amplitude_H060_half0_actual_equator_rows_and_material_phase_midpoints_4f20805d as ring
import amplitude_H060_five_half_fields_private_mapped_resume_4f20805d as transport
import amplitude_actual_source_short_krylov_search_4f20805d as krylov

source=ring.previous
joint=source.held.joint
radial,nested,require=joint.radial,joint.nested,joint.require
PRIORITY=(13,11,1,23,6,18,0,2,3,4,5,7,8,9,10,14,15,16,17,19,20,21,22)


def real_fixed_point(corrected):
    text=inspect.getsource(joint.point)
    substitutions=[
        ("abs(row['target_mm']-.5*shell.natural_C)<1e-8,'Different half section'",
         "row['target_mm']==records['original']['target_mm'] and row['target_mm']>0,'Different fixed section'"),
        ("observables=records['original']['G3']", "observables=parent_states['G3'][idx][2]['constraint_and_strain_observables']"),
        ("dict(records['original'][lab])", "dict(info['constraint_and_strain_observables'])")]
    for old,new in substitutions:
        require(text.count(old)==1,'Different registered source point adapter')
        text=text.replace(old,new)
    env=dict(joint.point.__globals__,corrector=corrected)
    exec(compile(text,joint.__file__+'::actual_full_30_curve','exec'),env)
    return env['point']


def resume(a,contract,tmp):
    if not a.resume:
        return
    rid,attempt,case,_,_=a.resume.split('/')
    mf=a.base/'results'/'runs'/rid/('extension-'+attempt+'-'+case)/'run.json'
    m=json.loads(mf.read_bytes())
    require(m['script_sha256']==radial.sha(Path(__file__)) and a.plan_sha in m['job']['args']
            and 'curve_identity.json' in m['outputs'],'Different full-curve calculation')
    names=['curve_identity.json',*(n for n in m['outputs'] if n.startswith(('embedded_sources/','fields/')))]
    root,proof=source.native.archive.fetch_members(a,a.resume,names,tmp)
    require(proof['receipt_sha256']==radial.sha(mf) and json.loads((root/'curve_identity.json').read_bytes())['contract']==contract,
            'Different fixed curve resume source')
    for name in names[1:]:
        dest=a.out/joint.survey.history.safe(name)
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(root/name,dest)


def small_result(doc):
    def comparison(key):
        passed=[];failed={};zero={}
        for name,r in doc[key].items():
            if r['zero_denominator']:
                zero[name]=r['abs_difference']
            elif r['passes_2pct']:
                passed.append(name)
            else:
                failed[name]=dict(relative=r['relative_to_second'],absolute=r['abs_difference'])
        return dict(passing=passed,exceeding=failed,zero_reference_absolute=zero)
    return dict(x=doc['field']['x_sha256'],C=doc['controls']['target_mm'],same_original_x=doc['same_original_x'],
                iterations=doc['G3_correction_iterations'],stationary=doc['source_stationarity_pass'],
                material=comparison('old_to_new_at_G5'),quadrature=comparison('source_rules_observables'),
                G5={name:doc['source']['G5'][name] for name in
                    ('total_J','membrane_J','bending_J','C_reaction_N','quadrature_mid_abs',
                     'quadrature_exterior_abs','quadrature_interior_abs')})


def measured_intervals(summary,midpoint):
    """Adjacent controls with two actually stationary positive-amplitude fields."""
    rows={12:dict(C=midpoint['C_mm'],U=midpoint['responses']['total_J']['joint_G5'],
                  r=midpoint['responses']['C_reaction_N']['joint_G5'])}
    for index,row in summary['results'].items():
        if row['stationary']:
            rows[int(index)]=dict(C=row['C'],U=row['G5']['total_J'],r=row['G5']['C_reaction_N'])
    return [dict(i_from_full=[i,i+1],C_mm=[row['C'],rows[i+1]['C']],G5_endpoint_force_N=[row['r'],rows[i+1]['r']],
                 G5_energy_change_J=rows[i+1]['U']-row['U'],
                 G5_energy_secant_N=1000*(rows[i+1]['U']-row['U'])/(rows[i+1]['C']-row['C']))
            for i,row in sorted(rows.items()) if i+1 in rows]


def run(a,p,tmp):
    for name,expected in p['operators'].items():
        require(radial.sha(a.base/'scripts'/name)==expected,'Changed physical or numerical operator '+name)
    require(tuple(p['priority'])==PRIORITY and set(PRIORITY)==set(parent.TARGETS),'Different actual control indices')
    ap=json.loads(parent.bound(a,p['model_reference']).read_bytes())
    root,point,original,x,_,witness=source.checked_source(a,ap,tmp)
    model,solver,rules,_,I=source.original_model(a,ap,tmp,root,point,original,x,witness)
    del witness,x
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    oldsolver=radial.PathSolver(model.legacy,opts)
    csolver=radial.PathSolver(model.canonical,opts)
    require(model.size==model.canonical.size==3009 and model.legacy.size==2985 and model.h==.6
            and model.scale==1. and np.array_equal(model.canonical_indices,np.arange(15,39))
            and solver.control(30,True)[6].shape==(3009,3001),'Different H.6 fixed section')
    equator={}
    for name,shell in [('canonical',model.canonical),('joined',model)]:
        rows,off=ring.physical_rows(shell)
        err=max(np.max(abs(rows-shell.observables)),np.max(abs(off-shell.natural_observables)))
        require(err<1e-8,'Different two physical equatorial rings or reference offset')
        equator[name]=dict(row_sha256=radial.digest(shell.observables),direct=radial.digest(rows),max_error=float(err))
    replay=json.loads((a.out/'archived_frame_replay.json').read_bytes())
    native_frame=json.loads((a.out/'explicit_native_coordinate_frame.json').read_bytes())
    require(replay['target_h_mm']==.6 and replay['all_original_natural_component_and_whitening_gates_returned']
            and replay['independent_native_and_source_audit']['passed'] and
            replay['transport']['archive_raw_members_checked']==53 and
            native_frame['complete_raw_labels_deg']==list(range(0,181,5)), 'Wrong archived physical native frame')
    canonical_rows,canonical_offset=ring.physical_rows(model.canonical)
    seed_errors=[]
    for seed in native_frame['actual_native_seed_controls']:
        degree=seed['degree']
        theta=np.deg2rad(2*degree)
        rotation=np.array([[np.cos(theta),np.sin(theta)],[-np.sin(theta),np.cos(theta)]])
        cs=rotation@(canonical_offset+canonical_rows@model.canonical.phase_seed(degree))
        seed_errors.append(float(np.max(abs(cs-np.asarray(seed['C_S_mm'])))))
    require(len(seed_errors)==37 and max(seed_errors)<1e-8,'Changed canonical material seed controls')
    equator['canonical']['max_37_seed_error_mm']=max(seed_errors)
    schedule,fields,records,bank=parent.original_fields(a,p,tmp)
    half=json.loads(parent.bound(a,ap['previous_formal']).read_bytes())
    midpoint=next(r for r in half['rows'] if r['degree']==30)
    require(midpoint['old_x']==schedule[12]['x_sha256'] and
            all(max(v[n] for n in ('full_inf','legacy_inf','canonical_inf'))<=radial.GATE
                for v in midpoint['source_residuals'].values()),'Different previously measured half amplitude')
    terminal=parent.bound(a,p['original_zero_connections'])
    zero_spec=p['canonical_zero_comparison']
    zero_bytes=(a.base/zero_spec['path']).read_bytes()
    zero_oid=hashlib.sha1(b'blob '+str(len(zero_bytes)).encode()+b'\0'+zero_bytes).hexdigest()
    require(len(zero_bytes)==zero_spec['bytes'] and zero_oid==zero_spec['git_blob'],
            'Changed four genuine fixed C=S=0 source comparisons')
    require(float(schedule[24]['target_C_mm'])==0 and float(schedule[12]['C_over_C0'])==.5
            and all(fields[i].size==2985 and records[i]['original']['material_ring_q']==
                    model.legacy.grid.q[model.legacy.rings].tolist() for i in parent.TARGETS),
            'Different path endpoint or original material rings')
    identity=dict(plan=a.plan_sha,old_space=I['inputs']['old_H'],canonical_space=I['inputs']['canonical_H'],
                  archived_material_chart=I['contract'],source_rules=[r.meta for r in rules],
                  rows=equator,original_fields={str(i):[radial.digest(fields[i]),records[i]['source']['sha256']]
                                               for i in parent.TARGETS},archive_ids=[v['archive_id'] for v in p['original_segments']],
                  joined_reference=radial.digest(model._reference),degree=30,h_mm=.6,physical=3009,fixed_directions=3001)
    # The integrals own the registered rows, source rules and fields. Tiny cross-worker replays of direct
    # equator contractions are recorded separately, as in the physical native-coordinate reconstruction.
    identity['rows']={n:dict(native_rings=model.rings.tolist(),gate=1e-8) for n in equator}
    contract=nested.signature(identity)
    resume(a,contract,tmp)
    radial.save(a.out/'curve_identity.json',dict(contract=contract,inputs=identity,measured_equator=equator))
    actual=dict(original_zero=dict(i=24,source=p['original_zero_connections'][0],sha256=radial.sha(terminal),
                    original_field=schedule[24]['x_sha256'],canonical_comparison=dict(**zero_spec,
                    sha256=hashlib.sha256(zero_bytes).hexdigest(),response_count=7),
                    joined_field_accepted_on_this_section=None,
                    scope='Existing F15/canonical F5 zero endpoint, all seven reported responses; the present 3009 joined-coordinate field at i24 was not corrected here'),
                existing_joint_midpoint=dict(i=12,source=ap['previous_formal'][0],row=midpoint),
                input_count=25,new_controls=list(parent.TARGETS),degree=30,h_mm=.6,contract=contract,
                corrected_path_continuation_between_distinct_C_established=False,
                original_parent_chain_preserved=True,results={},pending=list(PRIORITY))
    summary=a.out/'H060_30_full_fixed_curve_adjacent_material.json'
    radial.save(summary,actual)
    states={}
    for rule in rules:
        label='G'+str(rule.meta['order'])
        states[label]=work.evaluate(a,model,rule,fields,records,bank[label],contract)
    stationary={}
    for i in parent.TARGETS:
        y=np.r_[fields[i],np.zeros(24)]
        measured={}
        for label in ('G3','G5'):
            g,can,info=states[label][i]
            row=records[i]['row']
            old_read=radial.assess(model.legacy,oldsolver,row,fields[i],g)
            old_obs=records[i]['original'][label]
            old_lift=oldsolver.control(30,True)[5]
            old_S=float(old_lift[:,-1]@g)
            require(old_read['constraint_pose_pass'] and old_read['stationarity_pass']
                    and abs(old_read['C_reaction_N']-old_obs['C_reaction_N'])<1e-7
                    and abs(old_read['torque_Nm']-old_obs['torque_Nm'])<1e-8
                    and ('S_constraint_reaction_N' not in old_obs or abs(old_S-old_obs['S_constraint_reaction_N'])<1e-7),
                    'Old field and source do not replay their own registered force/torque at i'+str(i))
            info['legacy_replay']=dict(projected_inf=old_read['projected_inf'],C_reaction_N=old_read['C_reaction_N'],
                                       S_reaction_N=old_S,torque_Nm=old_read['torque_Nm'])
            joint_g=np.r_[g,can[2970+model.canonical_indices]]
            current=joint.source_at(None,solver,oldsolver,csolver,records[i]['row'],y,
                previous=(info['constraint_and_strain_observables'],dict(gradient=joint_g,canonical=can,record=info)))
            measured[label]=current
        stationary[i]=all(v['all_three_stationarity_pass'] for v in measured.values())
        out=a.out/'embedded_sources'/('i%02d.json'%i)
        radial.save(out,dict(contract=contract,parent=records[i]['source'],source=measured,
                            stationary=stationary[i],fixed_target_mm=records[i]['row']['target_mm']))
    actual['embedded_stationarity_by_i']=stationary
    radial.save(summary,actual)
    cache=None
    adapter,finish=krylov.adapter(a)
    spec=dict(original_corrector_sha256=transport.numeric.ORIGINAL_SHA256,
              adapter_sha256=radial.sha(Path(transport.numeric.__file__)),only_actual_same_state_resume=True,reserve_free_GiB=.6)
    corrected,execution=adapter.adapted_corrector(dict(execution_entry_sha256=radial.sha(Path(__file__)),
                                                  execution_parameter_sha256=a.plan_sha),spec)
    corrected.correct=transport.retain_last_trial(corrected.correct)
    solve=real_fixed_point(corrected)
    try:
        try:
            cache=transport.mapped.MappedSampleCache(model,dict(contract=contract,size=3009),
                parent=tmp,audit_path=a.out/'mapped_samples.json')
            cache.original=model.uncached_sample
            model.sample_cache=cache
        except OSError as exc:
            radial.save(a.out/'sample_cache_unavailable.json',dict(reason=str(exc)))
        previous=[i for i in PRIORITY if (a.out/'fields'/('i%02d'%i)/'result.json').is_file()]
        remaining=[i for i in PRIORITY if i not in previous]
        order=previous+[i for i in remaining if stationary[i]]+[i for i in remaining if not stationary[i]]
        actual['correction_order']=order
        for i in order:
            if time.monotonic()>=a.deadline:
                raise TimeoutError('Saved all embedded sources and individually completed fixed-amplitude sections')
            folder=a.out/'fields'/('i%02d'%i)
            try:
                d=solve(a,folder,i,30,contract,model,solver,oldsolver,csolver,rules,records[i],fields[i],states)
            except TimeoutError as exc:
                actual.setdefault('stopped',{})[str(i)]=str(exc)
                radial.save(summary,actual)
                if time.monotonic()>=a.deadline:
                    raise
                continue
            actual['results'][str(i)]=dict(**small_result(d),document=str((folder/'result.json').relative_to(a.out)),
                                          sha256=radial.sha(folder/'result.json'))
            actual['pending']=[j for j in PRIORITY if str(j) not in actual['results'] or
                                not actual['results'][str(j)]['stationary']]
            actual['stationary_positive_adjacent_samples']=measured_intervals(actual,midpoint)
            radial.save(summary,actual)
    finally:
        finish()
        model.sample_cache=None
        if cache is not None:
            cache.close()


if __name__=='__main__':
    source.native.bind(joint.main,run=run)()
