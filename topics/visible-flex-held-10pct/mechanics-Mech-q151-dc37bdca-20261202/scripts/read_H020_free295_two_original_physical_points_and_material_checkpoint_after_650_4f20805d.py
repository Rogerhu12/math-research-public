"""Verify the two i14 physical material accumulators from 650 without re-evaluation.

The old reduced operator is deliberately absent. A usable material checkpoint does
not certify contact reproduction, pose, equilibrium, selection or acceptance.
"""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from math import fsum, isfinite
import os
import traceback
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import continue_H020_free295_two_original_physical_material_points_at_1540_of_2218_tiles_4f20805d as w

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H020-read-650-two-physical-material-points-v1'
CASE='read-H020-i14-original-material-pair-after-650'
ACTUAL='actual_H020_free295_two_original_i14_physical_material_sums.json'
RESTORE='restore_H020_free295_two_original_i14_physical_material_sums.json'
STOP='H020_original_i14_material_pair_stop.json'
CONTACT='H020_two_trial_contact_endpoints.npz'
LOADED='H020_original_two_point_frozen_sources.json'
check,raw,save=w.require,w.raw,w.save

WORKER=["scripts/continue_H020_free295_two_original_physical_material_points_at_1540_of_2218_tiles_4f20805d.py","d5a3ecbdc996564ccdecbdec736d17ac1e68e7e20b46a5f3de88a09c69984ed5"]
PLAN=["parameters/continue_H020_free295_two_original_physical_material_points_at_1540_of_2218_tiles_4f20805d.json","f72e821a845af9b8fa19910a1cec2f6c52a409c265f245306a58788e6b592f2f"]
JOB=["parameters/continue_H020_free295_two_original_physical_material_points_at_1540_of_2218_tiles_4f20805d_job.json","c3e166d3637ddc0b0d6d0154da0907c2c44391c1ac247c66e9553b3936acb6f0"]
METADATA=["scripts/read_actual_completed_job_failure_context_4f20805d.py","b3f57e2e7e3a797064ef3fc61943e9395f9103aa43428f87237c03ed163e2d80"]
EXECUTION=[48538448940,149124026544,"3a8b6053b03f31328b2a734e543de767992d4cfd"]

def ref(path):
    return [path.resolve().relative_to(BASE).as_posix(),sha256(path.read_bytes()).hexdigest()]


def registration(a):
    request=ref(a.plan)
    q=w.doc(request)
    entry=ref(HERE)
    check(a.plan_sha256==request[1] and q==dict(schema=SCHEMA,entry=entry,physical_entry=WORKER,
          physical_plan=PLAN,physical_job=JOB,reader_case=CASE,expected_execution=EXECUTION,
          archive=q['archive'],step_conclusions=q['step_conclusions']) and
          os.environ['CASE']==CASE and ref(w.HERE)==WORKER and w.frame.entry()==w.FRAME and
          w.doc(PLAN)==dict(schema=w.SCHEMA,entry=WORKER,case=w.CASE,inputs=w.INPUTS),
          'Different physical pair reader or producer')
    expected_args=['--plan','{task}/'+PLAN[0],'--plan-sha256',PLAN[1],'--cache','{cache}',
                   '--grid-dir','{grid}','--out','{out}','--minutes','270','--tile-rings','4','--kernel-cache-mib','0']
    check(w.doc(JOB)==dict(name=w.CASE,script=w.HERE.name,args=expected_args),'Different actual worker job')
    arc=q['archive']
    check(set(arc)=={'run_id','job_id','source_commit','archive_id','archive_bytes','archive_name','archive_sha256'}
        and [arc[k] for k in ('run_id','job_id','source_commit')]==EXECUTION
        and arc['archive_bytes']>0 and arc['archive_id']>0 and len(arc['archive_sha256'])==64,
        'Different official physical archive')
    job=w.module(METADATA).metadata('/actions/jobs/'+str(arc['job_id']),os.environ['HELD10_GH_TOKEN'])
    steps={str(row['number']):row['conclusion'] for row in job['steps'] if row['number'] in (7,10,11,12)}
    check([job['run_id'],job['id'],job['head_sha']]==EXECUTION and job['name']==w.CASE
          and job['status']=='completed' and steps==q['step_conclusions'] and
          steps['7'] in ('success','failure') and steps['10']==steps['11']=='success' and
          steps['12'] in ('success','failure') and
          arc['archive_name']=='q151-extension-%d-%d-%s'%(job['run_id'],job['run_attempt'],w.CASE),
          'Official job, artifact attempt or step result differs')
    execution=dict(entry=WORKER,plan=PLAN,job=JOB,case=w.CASE,source_commit=job['head_sha'],
                   run_id=job['run_id'],attempt=job['run_attempt'])
    reader=dict(entry=entry,plan=request,case=CASE,source_commit=os.environ['GITHUB_SHA'],
                run_id=int(os.environ['GITHUB_RUN_ID']),attempt=int(os.environ['GITHUB_RUN_ATTEMPT']))
    return q,execution,reader


class Bank:
    def __init__(self,source):
        self.source=source
        names=source.namelist()
        check(len(names)==len(set(names)),'Duplicate physical archive member')
        self.names=set(names)
        self.index={}

    def get(self,name,item=None):
        n=self.source.getinfo(name).file_size
        check(0<n<(100000 if name.endswith('.json') else 5000000),'Oversize member')
        data=self.source.read(name)
        actual=[name,len(data),sha256(data).hexdigest()]
        check(len(data)==n and (item is None or actual==item),'Different registered member '+name)
        self.index[name]=actual
        return data

    def document(self,name):
        return json.loads(self.get(name))


def old_pair(b,r,readback):
    page=w.doc(w.PAGE)
    previous,current=page['rows'][-2:]
    prior=previous['trials'][1]
    trial=current['trials'][1]
    choice=current['choice']['stored']
    selected=prior['selection_result']['stored']
    accepted=next(v['observation'] for v in selected['candidates'] if v['index']==0)
    original=trial['source']
    assets=[prior['points_member'],prior['source']['member'],current['direction'],choice['inputs'],
            trial['points_member'],original['member']]
    retained=[['original_607/'+name,n,h] for name,n,h in assets]
    check(r['retained_inputs']==retained and r['accepted_points']==assets[0]
          and r['accepted_selection']==prior['selection_result']['source'] and
          r['original_choice']==current['choice']['source'] and r['original_direction']==assets[2]
          and r['model']==assets[3] and r['points_member']==assets[4] and
          r['original_policy']==trial['selection_policy']['source'] and
          r['original_cursor']==original and r['parent_point_index']==selected['selected_index']==0,
          'Different retained original inputs')
    pre,pw,direction,model,points,work=[w.arrays(b.get(item[0],item)) for item in retained]
    x,d=w.verify_points(*pre,prior)[0]
    actual=w.verify_points(*points,trial)
    slope=choice['actual_slope_Nmm']
    parent=direction[0]['owner']
    anchor=points[0]['owner']
    key=anchor['trial']
    old=work[0]['identity']
    check(pw[0]['done']==2218 and pw[0]['identity']['paired']==pre[0]['owner']
          and pw[1]['valid'][0] and selected['native_work']==assets[1] and
          accepted['selected'] and accepted['accepted'] and accepted['armijo_eligible'] and
          raw(pw[1]['G'][0])==accepted['shell_gradient_sha256']==readback['current_field']['gradient'][3]
          ==parent['material']==key['gradient'] and
          [raw(x),raw(d)]==r['accepted_parent']==readback['current_x_d']==key['parent']==parent['parent']
          ==model[0]['owner']['parent']==current['parent'] and
          raw(model[1]['g'])==choice['projected_sha256']==key['projected']==accepted['projected_sha256']
          ==parent['projected']==r['decision_parent_projection_hash'] and
          model[0]['owner']['matrix_sha256']==choice['matrix_sha256'] and
          raw(direction[1]['delta'])==raw(model[1]['delta'])==current['delta']==key['direction']==choice['delta']
          and slope==r['original_slope_Nmm']<0 and parent['iteration']==14,
          'Different original accepted point, direction or measured model')
    check(old==r['original_owner'] and old['paired']==anchor and old['group']==key
          and key['frame']==parent['frame']==model[0]['owner']['frame']==pre[0]['owner']['trial']['frame']
          and key['frame']['source']=='g5t4096' and key['frame']['schedule']==r.get('schedule',key['frame']['schedule'])
          and key['frame']['operator']==readback['current_field']['actual']['operator_identity']
          and anchor['parent']==parent and work[0]['payload']==r['original_payload']
          and work[0]['done']==original['done']==1540 and old['schedule_length']==original['total']==2218
          and original['member'][0]==w.WORK and raw(work[1]['work'])==original['compensated_work_sha256']
          and old['state_sha256']==[raw(xx) for xx,dd in actual],
          'Different original operator, schedule, proposed pair or 1540-tile identity')
    return dict(parent=(x,d,pw[1]['G'][0],pw[1]['U'][0]),points=actual,key=key,
                arrays=work[1],slope=slope,files=retained)


def sums(b,r,pair,folder):
    observed=dict(original_owner=r['original_owner'],original_cursor=r['original_cursor'])
    for name in (w.WORK,w.STANDARD):
        if name in b.names:
            path=folder/name
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(b.get(name))
    meta,values=w.cursor(folder,observed)
    done=meta['done']
    old=pair['arrays']
    check(type(done) is int and set(old)==set(values)
          and all(v.dtype==old[k].dtype and v.shape==old[k].shape for k,v in values.items())
          and all(np.isfinite(v).all() for v in values.values())
          and not np.any(values['valid'] & ~old['valid']),
          'Invalid material checkpoint or revived invalid state')
    reported=r.get('actual_cursor')
    if reported is not None:
        check(1540<=reported<=done,'Physical receipt leads the actual atomic cursor')
        if reported==done:
            for key,value in observed.items():
                if key!='standard_group' or key in r:
                    check(r[key]==value,'Different committed '+key)
    check('standard_group' not in r or r['standard_group']==observed.get('standard_group'),
          'Missing registered complete standard group')
    parts=None
    if done==2218:
        parts=[list(map(fsum,v.T)) if valid else None
               for v,valid in zip(values['work'],values['valid'],strict=True)]
    if r['material_pair_complete']:
        check(done==reported==2218 and parts==r['membrane_bending_difference_Nmm']
              and r['shell_energy_parts_Nmm']==values['U'].tolist() and r['other_material_traversals']==0
              and r['standard_group']==observed['standard_group'],
              'Different completed material observation')
    observed.update(reported_cursor=reported,unreported_committed_tiles=done-(reported or 1540),
        both_points_valid=bool(values['valid'].all()),membrane_bending_difference_Nmm=parts,
        shell_energy_parts_Nmm=values['U'].tolist(),summary_material_pair_complete=r['material_pair_complete'])
    return observed,values


def endpoint_arrays(name,x,d,gs,u,row,arrays,expected):
    check(row['x']==raw(x) and row['d']==raw(d) and row['shell_gradient']==raw(gs),
          'Different physical point for '+name)
    contact=name+'_contact_gradient'
    travel=name+'_travel_gradient'
    total=name+'_unprojected_physical_gradient'
    fingers=name+'_two_travel_totals'
    expected.update((contact,travel,total,fingers))
    g,gd=arrays[contact],arrays[travel]
    check(w.vector(arrays[total],1935) and w.vector(arrays[fingers],2),
          'Different stored physical gradient or finger total shape and dtype')
    check(w.vector(g,1935) and w.vector(gd,2) and raw(g)==row['contact_gradient']
          and raw(gd)==row['contact_travel_gradient'] and
          raw(gs+g)==raw(arrays[total])==row['unprojected_physical_gradient'] and
          raw(gd+d)==raw(arrays[fingers])==row['two_travel_totals']
          and row['signed_force_N']==(-gd).tolist() and row['travel_total']==(gd+d).tolist(),
          'Different saved contact gradients or physical total for '+name)
    # This is a readback check on two products and a sum. Only the stored spring
    # scalar enters reconstruction of the reported ordinary endpoint potential.
    spring=row['spring_Nmm']
    check(abs(spring-.5*float(d@d))<=8*np.finfo(float).eps*abs(spring) and
          row['total_potential_J']==float((sum(u)+row['contact_Nmm']+spring)/1000.),
          'Different endpoint energies')


def compare_parent(row,pair,readback):
    saved=readback['current_field']['actual']
    d=pair['parent'][1]
    measured=dict(contact_J=row['contact_Nmm']/1000.,finger_J=row['spring_Nmm']/1000.,
        finger_N=row['signed_force_N'],finger_travel_mm=d.tolist(),
        drive_torque_Nm=row['drive_torque_Nmm']/1000.,total_potential_J=row['total_potential_J'])
    previous={key:saved[key] for key in measured}
    differences={key:(np.asarray(value)-np.asarray(saved[key])).tolist() for key,value in measured.items()}
    return dict(original_parent=readback['current_x_d'],registered_631=previous,
        measured_650=measured,measured_minus_registered=differences,
        registered_contact_gradient=None,registered_contact_travel_gradient=None,
        registered_active_areas_mm2=None,measured_active_areas_mm2=row['active_areas_mm2'],
        old_projection_recovered=False,
        purpose='Reproduction report only. The measured endpoints do not establish an acceptance or equilibrium.')


def contacts(b,r,pair,material,values,readback):
    check(r['material_pair_complete'] and material['actual_cursor']==2218
          and r['contact_arrays'][0]==CONTACT,'No complete material and contact handoff')
    body=b.get(CONTACT,r['contact_arrays'])
    with np.load(BytesIO(body),allow_pickle=False) as bank:
        check(len(set(bank.files))==len(bank.files),'Repeated contact array')
        arrays={k:bank[k].copy() for k in bank.files}
    check({k:raw(v) for k,v in arrays.items()}==r['contact_payload'],'Different physical endpoint array')
    expected=set()
    parent=r['parent_contact']
    endpoint_arrays('parent',*pair['parent'],parent,arrays,expected)
    compare=compare_parent(parent,pair,readback)
    observations=r['trial_observations']
    check(len(observations)==2,'Incomplete pair of physical observations')
    d=pair['parent'][1]
    for i,(tx,td) in enumerate(pair['points']):
        row=observations[i]
        if not values['valid'][i]:
            check(row==dict(index=i,valid=False),'Changed invalid material record')
            continue
        endpoint_arrays('trial%d'%i,tx,td,values['G'][i],values['U'][i],row['contact'],arrays,expected)
        alpha=pair['key']['alphas'][i]
        cm=row['contact_difference_Nmm']
        ends=row['paired_end_contacts_Nmm']
        p0=parent['contact_Nmm']/1000*1000
        p1=row['contact']['contact_Nmm']/1000*1000
        check(len(ends)==2 and np.allclose(ends,[p0,p1],rtol=2e-7,atol=2e-12) and isfinite(cm),
              'Different recorded contact work endpoints')
        spring=float(.5*np.longdouble(td-d)@np.longdouble(td+d))
        parts=material['membrane_bending_difference_Nmm'][i]
        change=fsum([*parts,cm,spring])
        rhs=1.e-4*alpha*pair['slope']
        check(row['index']==i and row['valid'] is True and row['alpha']==alpha
              and row['spring_difference_Nmm']==spring and
              [row['membrane_difference_Nmm'],row['bending_difference_Nmm']]==parts and
              row['difference_Nmm']==change and row['armijo_rhs_Nmm']==rhs<0 and
              row['work_inequality_only'] is bool(change<=rhs) and
              row['ordinary_subtraction_J']==row['contact']['total_potential_J']-parent['total_potential_J'] and
              all(row[key] is None for key in ('old_allowed_projection','proper_pose','constraint_residual','accepted')),
              'Different measured work, sign or unresolved determination')
    check(set(arrays)==expected,'Unexpected endpoint arrays')
    return dict(parent=parent,parent_comparison=compare,trials=observations,
                original_slope_Nmm=pair['slope'],contact_member=r['contact_arrays'],
                contact_payload=r['contact_payload'],contact_work_evidence='Registered signed observations, without contact re-evaluation',
                old_projection_recovered=False,selection=None)


def audit(b,q,execution,reader,folder):
    result=dict(schema=SCHEMA,reader=reader,execution=execution,archive=q['archive'],
        step_conclusions=q['step_conclusions'],prior_archive=w.ARCHIVE,prior_readback=w.RECEIVED,
        paired_table=w.PAGE,accepted_prefix=14,new_decisions=0,new_accepted_steps=0,
        new_material_tiles_by_reader=0,new_contact_calls_by_reader=0,
        old_projection_recovered=False,stationary=None,adjacent_verified=None,accepted=None,
        actual_material=None,physical_observations=None,producer_stop=None)
    failed=q['step_conclusions']['7']=='failure'
    if STOP in b.names:
        check(failed,'Successful job has a physical stop')
        result['producer_stop']=b.document(STOP)
    if w.SUMMARY not in b.names:
        check(failed and w.WORK not in b.names and w.STANDARD not in b.names and CONTACT not in b.names,
              'Missing authoritative receipt for a saved material pair')
        result['stage']='No physical receipt was committed'
        return result,None
    r=b.document(w.SUMMARY)
    check(r['schema']==w.SCHEMA and r['case']==w.CASE and r['execution']==execution and
          r['inputs']==w.INPUTS and r['source']=='g5t4096' and r['previous_accepted']==14 and
          (r['previous_material_tiles'],r['target_material_tiles'])==(1540,2218) and
          r['new_accepted_steps']==r['new_direction_count']==r['new_optimizer_decisions']==0
          and not r['scientific_thresholds_changed'] and not r['current_reference_recovered']
          and not r['old_projection_recovered'] and not r['allowed_coordinates_reconstructed']
          and not r['operator_replayed'] and
          all(r[k] is None for k in ('selected_index','stationary','adjacent_verified')),
          'Different physical execution, handoff or solver scope')
    result['stage']=r['stage']
    if w.WORK not in b.names:
        check(failed and w.STANDARD not in b.names and CONTACT not in b.names and
              not r['material_pair_complete'] and 'actual_cursor' not in r,
              'Missing committed material cursor')
        return result,None
    source=w.doc(w.RECEIVED)
    check(w.verify_receipt(source),'Earlier receipt changed')
    pair=old_pair(b,r,source)
    loaded=b.document(LOADED)
    check(loaded['actual_files_match_signed'] is True,'Different loaded physical sources')
    material,values=sums(b,r,pair,folder)
    done=material['actual_cursor']
    check(done==1540 or 'schedule' in r,'New material without a signed schedule')
    result.update(actual_material=material,original_pair=pair['key'],source_model=b.index[LOADED],
                  retained_607=pair['files'],native_chart_observations={k:r[k] for k in
                  ('window_owner','window_checks','reconstructed_coefficients','reconstructed_native_columns',
                   'direct_phase_norms','bitwise_equality_with_previous_runner_not_established',
                   'spline_cache_activated','rep_hits','rep_misses') if k in r})
    if 'parent_contact' in r:
        result['parent_comparison']=compare_parent(r['parent_contact'],pair,source)
    if 'contact_arrays' in r:
        result['physical_observations']=contacts(b,r,pair,material,values,source)
    else:
        check(failed,'No verified physical observations in successful execution')
        if CONTACT in b.names:
            b.get(CONTACT)
            result['contact_file_without_commit']=b.index[CONTACT]
    if not failed:
        check(done==2218 and r['material_pair_complete'] and 'standard_group' in material and
              result['physical_observations'] is not None and result['producer_stop'] is None,
              'Successful producer did not deliver both material and endpoint records')
    state=('continue original compensated pair' if done<2218 else
           'emit standard material group from complete sums' if 'standard_group' not in material else
           'retain completed sums for original endpoint verification' if result['physical_observations'] is None else
           'complete physical inputs for a separate registered solver check')
    receipt=dict(schema=SCHEMA,producer=execution,reader=reader,archive=q['archive'],
        step_conclusions=q['step_conclusions'],original_archive=w.ARCHIVE,original_receipt=w.RECEIVED,
        original_table=w.PAGE,summary=b.index[w.SUMMARY],source_model=b.index[LOADED],
        retained_607=pair['files'],target=w.WORK,work=material['actual_work'],
        work_payload=material['actual_payload'],done=done,total=2218,remaining=2218-done,
        current_parent=source['current_x_d'],original_model=r['model'],original_direction=r['original_direction'],
        original_slope_Nmm=pair['slope'],original_policy=r['original_policy'],
        points=r['points_member'],owner=material['original_owner'],
        standard_group=material.get('standard_group'),contact_arrays=r.get('contact_arrays'),
        contact_payload=r.get('contact_payload'),status=state,
        current_accepted_steps=14,material_only=True,old_projection_recovered=False,
        optimizer_decision_present=False,approved_for_acceptance=False)
    return result,receipt


def run(a):
    q,execution,reader=registration(a)
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    storage=w.module(w.frame.STORAGE)
    path=storage.archive_to(q,a.grid_dir/'original650')
    with ZipFile(path) as source,TemporaryDirectory(dir=a.grid_dir) as tmp:
        bank=Bank(source)
        result,receipt=audit(bank,q,execution,reader,Path(tmp))
        result['verified_members']=list(bank.index.values())
    result['archive_read_complete']=True
    if receipt is not None:
        result['restore_status']=receipt['status']
        # The actual report is published before its digest-bearing continuation record.
    save(a.out/ACTUAL,result)
    if receipt is not None:
        receipt['actual']=w.report_member(a.out/ACTUAL,a.out)
        save(a.out/RESTORE,receipt)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    args=cli.parse_args()
    try:
        run(args)
    except Exception as exc:
        save(args.out/'H020_two_physical_points_readback_stop.json',
             dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-4500:]))
        raise
