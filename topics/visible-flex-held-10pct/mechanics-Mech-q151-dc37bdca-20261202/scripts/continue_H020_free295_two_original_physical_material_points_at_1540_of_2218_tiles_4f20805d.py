"""Continue only the two saved physical material sums from the verified 607 archive.

A physical source stream and the original compensated work cursor suffice here.
There is no new allowed-coordinate vector, total projection or step decision.
"""
import argparse
from contextlib import nullcontext
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import time
import traceback
from types import SimpleNamespace
from unittest.mock import patch
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np

import assemble_the_original_H020_free295_K12_to_K36_natural_frame_4f20805d as frame

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H020-free295-two-stored-physical-points-material-only-v1'
CASE='H020-free295-i14-group01-two-saved-points-1540-to-2218'
SUMMARY='H020_free295_i14_original_pair_material_receipt.json'
PREFIX='peak_field/paired_295_scaled_gradient_epoch/14/01'
WORK=PREFIX+'/work.npz'
STANDARD='peak_field/measured_short_steps/trials_014_81.npz'
require,doc,module=frame.require,frame.doc,frame.module

ARCHIVE={"run_id":48473397361,"job_id":148903013558,"source_commit":"3837ed3545a4540cd8651005cdeb4094b55da7b1","archive_id":16386897924,"archive_name":"q151-extension-48473397361-1-H020-free295-13steps-952tiles-original-spline-value-reuse","archive_bytes":4359411,"archive_sha256":"7c0b411985d84431311943f18a2a9b143e43c0bf9c6460d5b9588b1507fc1593"}
RECEIVED=["results/runs/48516460140/extension-1-read-H020-original-spline-values-after-607/output/actual_H020_soft_free295_scaled_gradient_epoch_field_and_work.json","152f1ab0a48aaa0e08ca62df678f18dae654e0a68118f985e52fee61d266666c"]
PAGE=["results/runs/48516460140/extension-1-read-H020-original-spline-values-after-607/output/H020_paired_paired_search_0008.json","cba8c68513dd4682c73feb85f65aa2641e0f2b26ac3dd907614dbd29a49e6e09"]
FRAME=["scripts/assemble_the_original_H020_free295_K12_to_K36_natural_frame_4f20805d.py","48542cb87e8c183e802b716116b9f1ea13d9474b78fc8a73ca006cb4c8589db8"]
FRAME_REQUEST=["parameters/assemble_the_original_H020_free295_K12_to_K36_natural_frame_4f20805d.json","d89bfe3b36b3741f9ac63ec35878700462bc189a4681e227a5011c6c01d8d830"]
FINE=["scripts/contact_measured_finer_pad_field_4f20805d.py","a6abc1f00d4c2716b803d5faa2406ad0a34490c7e3b5054d57d6efaf2a949817"]
PHASE_REQUEST=["parameters/access_H020_original_839_phase_summary_through_the_verified_restore_context_4f20805d.json","8fdfa3e9559ada6062ea638e9a81df786d7460c5558f8e7f1b75ff2887fa1995"]
WINDOWS_PLAN=["parameters/contact_H020_soft_free295_same_signed_membrane_windows_and_4096_correction_4f20805d.json","f05ed15e70c1c6bfe688a2d5ec0c4a4427e91f4b747e12410c2726f2fa514fde"]
REFERENCE=["results/runs/47509241740/extension-1-contact-H020-soft-free-out295-K36-actual-membrane-hotspots-1931/output/reference/identity.json","18802762767f802fe8d4a4bd7137f0506e8f6b2f342b01a146c913cb66766f1d"]
PAIR=["scripts/contact_H020_soft_free295_paired_material_work_and_measured_projected_residual_directions_4f20805d.py","3867619f6faa00c34432fa9c00d5593217248a6e8088d895fd00849830c1d6d6"]
TILES=["scripts/contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d.py","b4579b5744e82cf60c4d1790c5ff9199602f740c562b67a5335665fd951a8f8e"]
RAYS=["scripts/H020_measured_total_secants_from_accepted_and_rejected_rays_4f20805d.py","a6b485368de86233290664820b2f774c853b60745e931182185a0b57cdeb4651"]
SPLINE=["scripts/reuse_original_H040_shoulder_spline_coefficients_in_the_existing_scalar_traversal_4f20805d.py","07d0593563780e9ccbc213a4eb0d1e5e71724adf78c124a2c12c891fa20a7e64"]
SCALAR=["scripts/contact_H020_soft_free295_original_4096_trials_and_resumable_material_sums_4f20805d.py","2cf49d23e24fe5c0d64658bc743b2829e68998618f9d503880ae840d96c9fae3"]
REJOIN=["scripts/rejoin_H020_verified_K36_frame_at_the_original_four_material_windows_4f20805d.py","2ca2ba49cea79fdac7f1b46f1552ac48d84390f2fc76f47968391ed37e182c8b"]
TENSOR=["scripts/contact_H060_fixed_free80_paired_material_differences_after_three_measured_8192_trials_4f20805d.py","9012c6ed0871d467670c2100ae6b7cf89d668409588bd79196f0e4d63300f2b8"]
GEOMETRY=["parameters/contact_H020_true_phase_out295_K16_same_space_fine_pads_4f20805d.json","3c5f5bc2708cb39f0fea0aaccd9f07e94fbd5f68eaa82a2045ebb0a539783ed4"]
SCREEN=["results/runs/47509241740/extension-1-contact-H020-soft-free-out295-K36-actual-membrane-hotspots-1931/output/screen/identity.json","f52c59523ce83f79ba511d36e3f2b68d6c1d5f8285b65ceac29fd776f48cb04c"]
PROGRESS1931=["results/runs/47509241740/extension-1-contact-H020-soft-free-out295-K36-actual-membrane-hotspots-1931/output/field/progress.json","31b59e409c322b86d25d39248db2816ba1910e67add5f7604815f2138f7604d2"]
SHELL_RULE=["scripts/contact_source_predict_correct_4f20805d.py","63fde1f4b2b64c24c1277cbde94dffcaf826dcf879f5e51b9025087ae676ce63"]
INNER=["parameters/contact_H020_soft_free295_scaled_gradient_epoch_from_the_six_accepted_material_steps_4f20805d.json","d41e02916cea3993bb0a8d4bbf420bdd5ff7f1393e5d965ab5d2ec46e32f17c2"]
INPUTS=dict(ARCHIVE=ARCHIVE,RECEIVED=RECEIVED,PAGE=PAGE,FRAME=FRAME,FRAME_REQUEST=FRAME_REQUEST,FINE=FINE,PHASE_REQUEST=PHASE_REQUEST,WINDOWS_PLAN=WINDOWS_PLAN,REFERENCE=REFERENCE,PAIR=PAIR,TILES=TILES,RAYS=RAYS,SPLINE=SPLINE,SCALAR=SCALAR,REJOIN=REJOIN,TENSOR=TENSOR,GEOMETRY=GEOMETRY,SCREEN=SCREEN,PROGRESS1931=PROGRESS1931,SHELL_RULE=SHELL_RULE,INNER=INNER)


def raw(v):
    return sha256(np.ascontiguousarray(v).tobytes()).hexdigest()


def save(path,record):
    data=(json.dumps(record,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n').encode()
    require(len(data)<100000,'Oversize material receipt')
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_name(path.name+'.partial')
    tmp.write_bytes(data)
    tmp.replace(path)


def member(bank,item):
    name,n,h=item
    parts=Path(name)
    require(parts.as_posix()==name and not parts.is_absolute() and '..' not in parts.parts and
            parts.suffix in ('.npz','.json') and
            0<n<(100000 if parts.suffix=='.json' else 5000000) and
            bank.getinfo(name).file_size==n,'Different expected source member '+name)
    data=bank.read(name)
    require(sha256(data).hexdigest()==h,'Different original member '+name)
    return data


def arrays(data):
    with np.load(BytesIO(data),allow_pickle=False) as f:
        require(len(set(f.files))==len(f.files),'Repeated original array')
        meta=json.loads(f['metadata'].item())
        values={k:f[k].copy() for k in f.files if k!='metadata'}
    require(meta['payload']=={k:raw(v) for k,v in values.items()},'Different saved array payload')
    return meta,values


def vector(v,n):
    return v.shape==(n,) and v.dtype==np.dtype('<f8') and np.isfinite(v).all()


def verify_points(meta,values,trial):
    result=[]
    require(set(values)=={'x0','d0','x1','d1'},'Different two-point bank')
    key=meta['owner']['trial']
    require(key['points']==trial['points'] and key['alphas']==trial['alphas'] and
            len(key['points'])==len(key['alphas'])==2,'Different pair in this group')
    for j,expected in enumerate(trial['points']):
        x,d=values['x'+str(j)],values['d'+str(j)]
        require(vector(x,1935) and vector(d,2) and [raw(x),raw(d)]==expected,
                'Different actual physical point')
        result.append((x,d))
    return result


def checked_document(z,item):
    value=json.loads(member(z,item['source']))
    require(value==item['stored'],'Saved JSON differs from 631 readback')
    return value


def original_pair(z,out,report):
    names=z.namelist()
    require(len(names)==len(set(names)) and STANDARD not in names and
            not any(v.startswith(PREFIX+'/decision_') or v==PREFIX+'/selection_result.json'
                    for v in names),'Duplicate or already decided material trial')
    page=doc(PAGE)
    require(page['case']=='H020_free295' and page['category']=='paired_search' and
            page['first']==8 and [r['iteration'] for r in page['rows']]==[12,13,14],
            'Different measured search page')
    previous,row=page['rows'][-2:]
    require(len(previous['trials'])==len(row['trials'])==2 and
            row['namespace']=='peak_field/paired_295_scaled_gradient_epoch',
            'Different actual search prefix')
    prior=previous['trials'][1]
    chosen=checked_document(z,prior['selection_result'])
    require(chosen['selected_index']==0 and chosen['points_member']==prior['points_member'] and
            chosen['native_work']==prior['source']['member'] and prior['points'][0]==row['parent'],
            'Different accepted parent selection')
    accepted=next(r['observation'] for r in chosen['candidates'] if r['index']==0)
    require(accepted['selected'] and accepted['accepted'] and accepted['armijo_eligible'] and
            [accepted['x'],accepted['d']]==row['parent'],'Different accepted physical point')
    pm,vals=arrays(member(z,prior['points_member']))
    x,d=verify_points(pm,vals,prior)[0]
    pm_parent=pm['owner']['trial']
    prior_meta,prior_arrays=arrays(member(z,prior['source']['member']))
    require(prior_meta['done']==2218 and prior_meta['identity']['paired']==pm['owner'] and
            prior_meta['identity']['group']==pm_parent and prior_arrays['valid'][0] and
            raw(prior_arrays['G'][0])==accepted['shell_gradient_sha256'],
            'Different accepted material gradient')
    choice=checked_document(z,row['choice'])
    direction,values=arrays(member(z,row['direction']))
    delta=values['delta']
    supplied=direction['owner']
    model,inputs=arrays(member(z,choice['inputs']))
    state=model['owner'];g=inputs['g']
    require(vector(g,1931) and vector(delta,1931) and
            raw(delta)==row['delta']==choice['delta']==raw(inputs['delta']) and
            raw(g)==choice['projected_sha256']==supplied['projected']==state['projected']==accepted['projected_sha256']
            and supplied['iteration']==state['iteration']==14 and
            supplied['parent']==state['parent']==row['parent'] and
            state['frame']==supplied['frame'] and state['matrix_sha256']==choice['matrix_sha256'] and
            choice['policy']==state['implementation']==RAYS and state['producer']==choice['producer']
            and state['boundary']==choice['source'] and state['base_matrix_sha256']==choice['base_matrix_sha256'],'Different original measured model or direction')
    slope=choice['actual_slope_Nmm']
    rejected,trial=row['trials']
    declined=checked_document(z,rejected['selection_result'])
    require(declined['selected_index'] is None and len(declined['candidates'])==2 and
            rejected['alphas']==[1.,.5] and rejected['source']['done']==2218 and
            np.isfinite(slope) and slope<0 and all(not c['observation']['armijo_eligible'] and
            not c['observation']['accepted'] and c['observation']['slope_Nmm']==slope for c in declined['candidates']),
            'Different completed rejections or signed slope')
    policy=checked_document(z,trial['selection_policy'])
    pm,values=arrays(member(z,trial['points_member']))
    points=verify_points(pm,values,trial)
    anchor=pm['owner'];key=anchor['trial'];src=trial['source']
    require(policy['points_member']==trial['points_member'] and policy['iteration']==14 and
            policy['group']==1 and policy['selector']==checked_document(z,rejected['selection_policy'])['selector']
            and anchor['parent']==supplied and key['parent']==row['parent'] and
            key['frame']==supplied['frame'] and key['frame']['source']=='g5t4096' and
            key['direction']==row['delta'] and key['projected']==raw(g) and
            trial['points_member'][0]==PREFIX+'/points.npz' and src['member'][0]==WORK and
            (src['done'],src['total'],src['remaining'])==(1540,2218,678),
            'Different pending physical pair')
    body=member(z,src['member'])
    wm,prior_work=arrays(body)
    ident=wm['identity']
    require(ident['paired']==anchor and ident['group']==key and
            ident['state_sha256']==[r[0] for r in trial['points']] and
            ident['schedule_length']==2218 and
            wm['done']==1540 and raw(prior_work['work'])==src['compensated_work_sha256'] and
            prior_work['work'].shape==(2,2,2) and prior_work['G'].shape==(2,1935),
            'Different original compensated cursor')
    report.update(accepted_parent=row['parent'],accepted_points=prior['points_member'],
        accepted_selection=prior['selection_result']['source'],original_owner=ident,
        original_cursor=src,original_payload=wm['payload'],original_choice=row['choice']['source'],
        model=choice['inputs'],original_direction=row['direction'],original_slope_Nmm=slope,
        decision_parent_projection_hash=raw(g),parent_point_index=0,
        original_policy=trial['selection_policy']['source'],points_member=trial['points_member'],
        proposed_armijo_rhs_Nmm=[1.e-4*t*slope for t in trial['alphas']])
    report['retained_inputs']=[]
    for original in (prior['points_member'],prior['source']['member'],row['direction'],choice['inputs'],
                     trial['points_member'],src['member']):
        source=member(z,original)
        target=out/'original_607'/original[0]
        target.parent.mkdir(exist_ok=True,parents=True)
        tmp=target.with_suffix('.partial')
        tmp.write_bytes(source)
        require(tmp.read_bytes()==source,'Failed to preserve original physical evidence')
        tmp.replace(target)
        report['retained_inputs'].append(report_member(target,out))
    return x,d,points,key,anchor,body,prior_arrays['G'][0].copy(),prior_arrays['U'][0].copy()


def report_member(path,out):
    data=path.read_bytes()
    require(0<len(data)<5000000,'Oversize material member')
    return [path.relative_to(out).as_posix(),len(data),sha256(data).hexdigest()]


def cursor(out,report):
    path=out/WORK
    meta,data=arrays(path.read_bytes())
    require(meta['identity']==report['original_owner'] and 1540<=meta['done']<=2218 and
            set(data)=={'work','U','G','lo','hi','area','valid'} and
            data['U'].shape==(2,2) and data['G'].shape==(2,1935) and
            data['work'].shape==(2,2,2) and data['valid'].shape==(2,),
            'Different original material accumulator or cursor')
    if meta['done']==1540:
        require(report_member(path,out)==report['original_cursor']['member'],'Changed 1540-tile prefix')
    report.update(actual_cursor=meta['done'],remaining=2218-meta['done'],
        new_material_tiles=meta['done']-1540,actual_work=report_member(path,out),
        actual_payload=meta['payload'],valid=data['valid'].tolist(),
        shell_gradient_hashes=[raw(g) for g in data['G']])
    if (out/STANDARD).is_file():
        standard=out/STANDARD
        smeta,sdata=arrays(standard.read_bytes())
        require(smeta['identity']=={k:v for k,v in meta['identity'].items() if k!='paired'} and
                smeta['done']==meta['done']==2218 and
                smeta['payload']=={k:v for k,v in meta['payload'].items() if k!='work'},
                'Different completed material group')
        report['standard_group']=report_member(standard,out)
    return meta,data


def phase_input():
    spec=doc(PHASE_REQUEST)
    table=doc(GEOMETRY)
    info=spec['original_summary']
    local=BASE/info['path']
    if local.is_file() and local.stat().st_size==info['bytes']:
        body=frame.signed_file([info['path'],info['sha256']]).read_bytes()
    else:
        body,_=module(spec['exact_git_reader']).exact_git_member(info)
    require(sha256(body).hexdigest()==info['sha256'],'Different registered summary bytes')
    source=json.loads(body)
    from hashlib import sha1
    require(spec['geometry_plan']==GEOMETRY and spec['archive']==table['anchor'] and
            len(body)==info['bytes'] and sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==info['git_blob']
            and info['sha256']==table['anchor']['summary_sha256'] and source['target_allowed']==839
            and source['producer_sha256']==table['anchor']['producer_sha256'] and
            source['plan_sha256']==table['anchor']['producer_plan_sha256'] and
            source['endpoint']==table['anchor']['endpoint'],'Wrong original direct phase summary')
    return table,source


def chart(a,root,guard,report):
    from contact_cycle_4f20805d import FreeShell
    from contact_material_footprint_ritz_4f20805d import Footprints
    rejoin=module(REJOIN)
    table,source=phase_input()
    plan=rejoin.doc('assembly_plan')
    history=rejoin.doc('progress')
    reg=rejoin.doc('windows_plan')['signed_windows']
    require(plan==doc(frame.TERMINAL) and history==doc(frame.PROGRESS)
            and reg==doc(WINDOWS_PLAN)['signed_windows'] and
            [plan['geometry_plan'],plan['geometry_plan_sha256']]==GEOMETRY and plan['anchor']['theta_deg']==295,
            'Different registered K36 geometry, field or four-window request')
    for name,h in plan['implementations'].items():
        frame.signed_file(['scripts/'+name,h])
    # The original direct-phase function accesses only gap and end from
    # the physical parameters. Both are part of the signed native contract.
    bulk,geom=module(FINE).reconstruct_shell(table,source,root,root,dict(H0=None),
                                            a.cache,a.grid_dir,guard)
    phase={}
    for label in source['basis']['appended_order']:
        measured=float(bulk.enrichment_coeff[label][-1])
        previous=source['basis']['added_native'][label]['orthogonal_complement_norm']
        phase[label]=dict(registered_K16_norm=previous,reconstructed_norm=measured,
                          difference=measured-previous)
    report.update(reconstructed_coefficients={name:raw(value) for name,value in bulk.enrichment_coeff.items()},
                  reconstructed_native_columns=[raw(v) for v in bulk.basis.extra],
                  direct_phase_norms=phase,bitwise_equality_with_previous_runner_not_established=True)
    for k in (20,24,28,32,36):
        guard()
        stem='contact_H020_phase_'+('' if k==20 else 'K%d_'%k)+'radial_chart_4f20805d'
        radial=module(['scripts/'+stem+'.py',plan['implementations'][stem+'.py']])
        other=FreeShell(a.cache,16,128,k,8,.2,grid_dir=a.grid_dir)
        other._geom=bulk._geom
        bulk,kept,added=radial.enrich_radial_chart(bulk,other)
        require(len(added)==204 and len(kept)+204==bulk.size==51*k+27,'Wrong physical K%d chart'%k)
    require((bulk.size,bulk.M,bulk.K,len(bulk.basis.extra))==(1863,8,36,27)
            and bulk._reference is None,'Unexpected K36 basis or attached reference')
    saved=a.grid_dir/'registered512'
    for ref in (SCREEN,REFERENCE):
        local=saved/Path(ref[0]).parent.name/Path(ref[0]).name
        local.parent.mkdir(parents=True,exist_ok=True)
        local.write_bytes(frame.signed_file(ref).read_bytes())
    probe=SimpleNamespace(out=saved,plan_sha256=frame.TERMINAL[1])
    foot,owner,model,errors=rejoin.checked_windows(probe,plan,bulk,Footprints,history,reg)
    require(foot.size==72 and owner==doc(REFERENCE)['owner']==doc(SCREEN)['owner'] and
            model==rejoin.doc('appended')['model_contract']==doc(PROGRESS1931)['model_contract'],'Different original patch or numerical identity')
    report.update(window_owner=owner,window_checks=errors,physical_chart_source=GEOMETRY,
                  registered_append=rejoin.REGISTRATIONS['appended'],
                  native_coordinate_count=bulk.size,physical_coefficients=bulk.size+foot.size)
    return bulk,geom,foot


def resume_pair(a,bulk,geom,foot,guard,report,inputs):
    from contact_material_phase_on_pressure_footprints_4f20805d import PhasePressureStream
    ShellRule=module(SHELL_RULE).ShellRule
    x,d,points,key,anchor,body=inputs[:6]
    paired=module(PAIR)
    source=module(SCALAR)
    tiles=module(TILES)
    packed,unpack,sweep=source.numerical_support()
    require(packed is tiles.packed and unpack is tiles.unpack and
            'actual_tile' in sweep.__globals__,'Different physical scalar support')
    tensor,_,contact=paired.components(TENSOR)
    def record(v):
        with (a.grid_dir/'material_tangent.jsonl').open('a',encoding='utf8') as out:
            out.write(json.dumps(v)+'\n')
    stream=PhasePressureStream(bulk,foot,record,SimpleNamespace(geometry=geom),None,
                               'source',4096,None,32,5,a.grid_dir,0,a.tile_rings,guard)
    high=ShellRule(stream,'g5t4096')
    try:
        schedule=source.schedule_signature(stream)
        require(schedule==key['frame']['schedule'] and len(stream.schedule)==2218
                and stream.size==1935,'Different signed 4096 schedule or material dimension')
        report['schedule']=schedule
        path=a.out/WORK
        standard=a.out/STANDARD
        path.parent.mkdir(exist_ok=True,parents=True)
        standard.parent.mkdir(exist_ok=True,parents=True)
        require(not path.exists() and not standard.exists(),'Nonempty material output')
        start=path.with_suffix('.partial')
        start.write_bytes(body)
        start.replace(path)
        cursor(a.out,report)
        context=nullcontext()
        try:
            found,reason=module(SPLINE).coefficient_cache(stream)
        except (AttributeError,ValueError,TypeError,OSError) as error:
            found,reason=None,type(error).__name__
        if found is not None:
            geometry,cache=found
            context=patch.object(geometry,'rep',cache)
        report.update(stage='resume exact paired checkpoint',spline_cache_activated=found is not None)
        save(a.out/SUMMARY,report)
        try:
            with context:
                valid,parts=paired.paired_group(high,points,x,key,anchor,path.parent,
                                                standard,guard,packed,unpack,sweep,tensor)
        finally:
            if found is not None:
                report.update(rep_hits=getattr(cache,'hits',None),rep_misses=getattr(cache,'misses',None))
            _,data=cursor(a.out,report)
            save(a.out/SUMMARY,report)
        require(report['actual_cursor']==2218 and 'standard_group' in report and
                np.array_equal(valid,data['valid']) and high.traversals==0,
                'Incomplete paired sums or an additional scalar traversal')
        report.update(stage='original material pair committed',material_pair_complete=True,
            membrane_bending_difference_Nmm=[v if ok else None for ok,v in zip(valid,parts,strict=True)],
            shell_energy_parts_Nmm=data['U'].tolist(),other_material_traversals=high.traversals)
        save(a.out/SUMMARY,report)
    finally:
        stream.close()
    return contact,parts,data


def verify_receipt(readback):
    epoch=readback['epoch_source']['stored']
    current=readback['current_field']
    actual=current['actual']
    page=doc(PAGE)
    accepted=page['rows'][-2]['trials'][1]['selection_result']['stored']
    record=next(v['observation'] for v in accepted['candidates'] if v['index']==0)
    inner=doc(INNER)
    return (readback['archive_read_complete'] is True and readback['archive_bytes_verified'] is True
        and readback['archive']==ARCHIVE and readback['case']==page['case']=='H020_free295'
        and readback['prefix']['current']==len(readback['accepted_updates'])==14
        and readback['prefix']['received_bytes_match'] is True and current['stationary'] is False
        and readback['current_x_d']==page['rows'][-1]['parent']==readback['accepted_updates'][-1]['endpoint']
        ==[actual['x_sha256'],actual['d_sha256']]==[record['x'],record['d']]
        and current['gradient'][3]==record['shell_gradient_sha256']
        and actual['source_rule']=='g5t4096' and actual['proper_pose'] is True
        and actual['constraint_residual']<1.e-7 and readback['worker']==page['rows'][-1]['choice']['stored']['producer']
        and readback['paired_search']['tables'][-1]==[Path(PAGE[0]).name,69739,PAGE[1]]
        and readback['execution_wrapper']['stored']['coefficient_helper']==SPLINE
        and epoch['producer_plan']==INNER and epoch['original_worker']==inner['original_worker']==PAIR
        and inner['paired_work_source']==TENSOR and epoch['standard_group_base']==80
        and epoch['epoch']==inner['epoch']==page['rows'][-1]['namespace']
        and epoch['acceptance']['projected_inf']==2.e-5 and epoch['acceptance']['armijo_factor']==1.e-4)


def physical_work(a,bulk,foot,inputs,contact,parts,data,report):
    from math import fsum
    from contact_cycle_4f20805d import Contact
    from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
    x,d,points,key,_,_,parent_g,parent_u=inputs
    report['stage']='same physical contact endpoints after saved material pair'
    save(a.out/SUMMARY,report)
    theta=float(np.deg2rad(295.))
    original=Contact(bulk,96,3072,10.)
    shell=augmented_shell(bulk,foot)
    cp=augmented_contact(original,shell,foot)
    ctrl=SimpleNamespace(shell=shell,cp=cp,theta=theta,p=SimpleNamespace(penalty=128.),stiffness=1.)
    observed={}
    def endpoint(name,xx,dd,gs,energy_parts):
        u,g,gd,torque,stats=cp.value(xx,theta,dd,ctrl.p.penalty)
        require(vector(g,1935) and vector(gd,2) and np.isfinite([u,torque]).all(),
                'Nonfinite physical contact response')
        observed[name+'_contact_gradient']=g.copy()
        observed[name+'_travel_gradient']=gd.copy()
        total=gs+g
        fingers=gd+ctrl.stiffness*dd
        observed[name+'_unprojected_physical_gradient']=total
        observed[name+'_two_travel_totals']=fingers
        potential=float((sum(energy_parts)+u+.5*ctrl.stiffness*(dd@dd))/1000.)
        return dict(x=raw(xx),d=raw(dd),contact_Nmm=float(u),contact_gradient=raw(g),
                    shell_gradient=raw(gs),unprojected_physical_gradient=raw(total),two_travel_totals=raw(fingers),
                    total_potential_J=potential,active_areas_mm2=[float(f['active_area_mm2']) for f in stats['fingers']],
                    contact_travel_gradient=raw(gd),drive_torque_Nmm=float(torque),
                    signed_force_N=(-gd).tolist(),spring_Nmm=.5*float(dd@dd),
                    travel_total=(gd+ctrl.stiffness*dd).tolist())
    parent=endpoint('parent',x,d,parent_g,parent_u)
    report.update(parent_contact=parent,trial_observations=[])
    for j,(tx,td) in enumerate(points):
        if not data['valid'][j]:
            report['trial_observations'].append(dict(index=j,valid=False))
            continue
        now=endpoint('trial%d'%j,tx,td,data['G'][j],data['U'][j])
        cm,ends=contact(ctrl,x,tx,d,td)
        require(np.allclose(ends,[parent['contact_Nmm']/1000*1000,now['contact_Nmm']/1000*1000],rtol=2e-7,atol=2e-12),
                'Different paired contact endpoints')
        spring=float(.5*ctrl.stiffness*np.longdouble(td-d)@np.longdouble(td+d))
        difference=fsum([*parts[j],cm,spring])
        bound=1.e-4*key['alphas'][j]*report['original_slope_Nmm']
        require(np.isfinite([cm,spring,difference,bound]).all() and bound<0,
                'Invalid signed pair contributions')
        actual=dict(index=j,valid=True,alpha=key['alphas'][j],contact=now,paired_end_contacts_Nmm=ends,
            membrane_difference_Nmm=float(parts[j][0]),bending_difference_Nmm=float(parts[j][1]),
            contact_difference_Nmm=cm,spring_difference_Nmm=spring,
            difference_Nmm=difference,armijo_rhs_Nmm=bound,work_inequality_only=bool(difference<=bound),
            ordinary_subtraction_J=now['total_potential_J']-parent['total_potential_J'],
            old_allowed_projection=None,proper_pose=None,constraint_residual=None,accepted=None)
        report['trial_observations'].append(actual)
        save(a.out/SUMMARY,report)
    file=a.out/'H020_two_trial_contact_endpoints.npz'
    stage=file.with_suffix('.partial')
    with stage.open('wb') as dest:
        np.savez_compressed(dest,**observed)
    with np.load(stage,allow_pickle=False) as check:
        payload={k:raw(v) for k,v in observed.items()}
        require({k:raw(check[k]) for k in check.files}==payload,'Contact payload readback discrepancy')
    stage.replace(file)
    report.update(contact_arrays=report_member(file,a.out),contact_payload=payload,
        stage='material and physical work observations complete without an optimizer decision')
    save(a.out/SUMMARY,report)


def registration(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    q=doc(ref)
    entry=[HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()]
    require(q==dict(schema=SCHEMA,entry=entry,case=CASE,inputs=INPUTS) and
            os.environ['CASE']==CASE and a.minutes==270 and a.tile_rings==4 and a.kernel_cache_mib==0 and
            Path(os.environ['GITHUB_WORKSPACE']).joinpath(os.environ['TASK']).resolve()==BASE,
            'Different pair-only execution')
    job=a.plan.with_name(a.plan.stem+'_job.json')
    jr=[job.resolve().relative_to(BASE).as_posix(),sha256(job.read_bytes()).hexdigest()]
    require(doc(jr)==dict(name=CASE,script=HERE.name,args=[
        '--plan','{task}/'+ref[0],'--plan-sha256',ref[1],'--cache','{cache}',
        '--grid-dir','{grid}','--out','{out}','--minutes','270','--tile-rings','4','--kernel-cache-mib','0']),
        'Different trajectory-free job or scalar stream')
    return dict(entry=entry,plan=ref,job=jr,case=CASE,source_commit=os.environ['GITHUB_SHA'],
                run_id=int(os.environ['GITHUB_RUN_ID']),attempt=int(os.environ['GITHUB_RUN_ATTEMPT']))


def run(a):
    a.out.mkdir(exist_ok=True,parents=True)
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    who=registration(a)
    require(frame.entry()==FRAME,'Different original K36 source registry')
    storage=module(frame.STORAGE)
    root,manifest,_=frame.registrations(doc(FRAME_REQUEST))
    require(all(storage.digest(a.cache/k)==h for k,h in root['geometry'].items()) and
            root['contact']==[48,1536,128.,1.] and
            (root['h_mm'],root['gap'],root['end'])==(.2,'compliant','free'),
            'Different frozen shape or physical fixture')
    report=dict(schema=SCHEMA,execution=who,inputs=INPUTS,stage='verified original requests',
                case=CASE,previous_accepted=14,source='g5t4096',new_accepted_steps=0,
                new_direction_count=0,previous_material_tiles=1540,target_material_tiles=2218,
                material_pair_complete=False,current_reference_recovered=False,
                old_projection_recovered=False,new_optimizer_decisions=0,selected_index=None,
                checkpoint_owner_scope='The stored physical points and compensated cursor retain their original identity.',
                allowed_coordinates_reconstructed=False,operator_replayed=False,
                stationary=None,adjacent_verified=None,scientific_thresholds_changed=False)
    save(a.out/SUMMARY,report)
    readback=doc(RECEIVED)
    require(verify_receipt(readback),'Different completed material readback')
    path=storage.archive_to(dict(archive=ARCHIVE),a.grid_dir/'original607')
    with ZipFile(path) as z:
        checked_document(z,readback['epoch_source'])
        checked_document(z,readback['execution_wrapper'])
        inputs=original_pair(z,a.out,report)
        require(inputs[3]['frame']['operator']==readback['current_field']['actual']['operator_identity'],
                'Different registered operator for the stored physical points')
    report['stage']='verified original i14 trial points and 1540-tile compensated prefix'
    save(a.out/SUMMARY,report)
    begin=time.monotonic()
    def guard():
        if time.monotonic()-begin>=60*a.minutes:
            raise TimeoutError('Preserve latest committed paired material tile')
    from contact_resume_4f20805d import freeze
    from contact_F15_native_frame_replay_4f20805d import loaded_sources
    with TemporaryDirectory(prefix='original_295_material_') as tmp:
        preloaded=[Path(f).stem for f in root['model'] if Path(f).stem in sys.modules]
        frozen,_=freeze(Path(tmp),manifest)
        sys.path.insert(0,str(frozen.resolve()))
        try:
            from contact_cycle_4f20805d import FreeShell,Contact,Experiment
            from q151_geometry import Q151Geometry
            import ritz_tangent
            loaded=loaded_sources(frozen,root['model'],(FreeShell,Contact,Experiment,Q151Geometry),preloaded)
            require(loaded['actual_files_match_signed'] and
                    all(storage.digest(frozen/k)==h for k,h in root['model'].items()),
                    'Different loaded physical model')
            save(a.out/'H020_original_two_point_frozen_sources.json',loaded)
            bulk,geom,foot=chart(a,root,guard,report)
            contact,parts,data=resume_pair(a,bulk,geom,foot,guard,report,inputs)
            guard()
            physical_work(a,bulk,foot,inputs,contact,parts,data,report)
            return 0
        finally:
            sys.path.remove(str(frozen.resolve()))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for arg in ('cache','out','plan','grid-dir'):
        cli.add_argument('--'+arg,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--minutes',type=float,required=True)
    cli.add_argument('--tile-rings',type=int,required=True)
    cli.add_argument('--kernel-cache-mib',type=float,required=True)
    args=cli.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        save(args.out/'H020_original_i14_material_pair_stop.json',
             dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-4500:]))
        raise
