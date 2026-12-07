"""Receive the actual H.4 soft/free 270-degree source, two spring coordinates, and measured surface peaks."""
import argparse
from io import BytesIO
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import read_H040_soft_free270_actual_2447_field_and_its_4096_trial_integrals_4f20805d as original

ROOT=original.BASE
check=original.check

def registered(spec):
    return original.signed(ROOT/spec[0],spec[1])


def original_member(z,name):
    path=Path(name)
    check(not path.is_absolute() and '..' not in path.parts,'Invalid numerical member')
    raw=z.read(name)
    check(len(raw)<100000,'Original scientific record exceeds publication size: '+name)
    doc=json.loads(raw)
    return doc,dict(member=name,bytes=len(raw),sha256=original.sig(raw))


def read_saved_state(z,src_plan,previous):
    # State and force observations survive independently of publication of the displacement comparison.
    # Reuse the original state/array/partial-integral verifier, with the source identity pinned to its genuine predecessor.
    body=inspect.getsource(original.read)
    edits=[
        ("report=result['space_report']", "report=result.get('space_report')"),
        ("check(report['source']==contract['parent'] and report['full_allowed']==[2435,2447]\n"
         "          and report['current_operator']==ob['operator_identity'] and",
         "check(contract==parent['model_contract'] and parent['observed']['operator_identity']==ob['operator_identity'] and\n"
         "          (not report or all(key not in report or report[key]==value for key,value in\n"
         "              (('source',contract['parent']),('full_allowed',[2435,2447]),('current_operator',ob['operator_identity'])))) and"),
        ("report['status']=='adjacent displacement space measured' and ob['projected_inf']<=2e-5",
         "ob['projected_inf']<=2e-5")]
    for old,new in edits:
        check(body.count(old)==1,'Different archived-state reading interface')
        body=body.replace(old,new)
    scope=dict(original.read.__globals__,parent=previous['current']['pointer'])
    exec(compile(body,str(Path(original.__file__))+'::stored_source_state','exec'),scope)
    return scope['read'](z,src_plan)


def collect(z,plan,request,previous,src_plan):
    # The archive being read changed. The execution identity inside each accumulator is still the original scalar source operator.
    actual=read_saved_state(z,dict(src_plan,archive=plan['archive']),previous)
    inventory=actual['source_members']
    for name,record in previous['source_members'].items():
        if name.startswith(('new_material_work/','new_natural_frame/')):
            check(inventory[name]==record,'Different registered 2447 material frame: '+name)
    old=previous['current']['pointer']
    check(request['expected_x']==old['x_sha256'] and request['expected_endpoint']==old['state_sha256']
          and request['expected_material_gradient']==previous['current']['source_gradient']['raw'],'Different incoming 2447 field')
    first=next(c for c in previous['scalar_cursors'] if c['member']==request['active_tiles'])
    check((first['done'],first['total'])==(531,2218),'Different incoming scalar integral')
    result=dict(original_archive=plan['archive'],producer=plan['producer'],request=plan['producer_request'],
                incoming_material_archive=previous['original_archive'],incoming_state=old['state_sha256'],incoming_x=old['x_sha256'],
                incoming_4096_trial=first,original_stops={},primary_stationarity=None,current=None,
                scalar_cursors=actual['scalar_cursors'],active_direction=None,original_documents={},
                displacement_comparison_available=False,independent_face_grids=[],new_equilibria=0,new_source_integrations=0)
    physical=registered(request['physical_plan'])
    result['previous_2435_field']=physical['parent_result']
    direction=actual['search']
    if direction:
        meta=direction['metadata']
        result['active_direction']=dict(member=direction['member'],file=inventory[direction['member']],payload=meta['payload'],
            search=meta['search'],quadratic=meta['quadratic'],radius=meta['radius'],at=meta['at'],
            projected_inf=direction['projected_inf'],slope_Nmm=direction['slope_Nmm'])
    names=set(z.namelist())
    for name in sorted(names):
        if name.startswith('failure') and name.endswith('.json') or name in ('retained_270_source_stop.json','incomplete.json'):
            doc,ref=original_member(z,name)
            result['original_stops'][name]=dict(member=ref,details=doc)
    report=actual.get('space_report')
    if report is not None:
        record,ref=original_member(z,'actual_peak_displacement_comparison.json')
        result['original_documents'][ref['member']]=ref
        check(record==report,'Changed 270-degree space comparison')
    now=actual['current']
    if now is None:
        if 'peak_field/terminal.json' in names:
            terminal,ref=original_member(z,'peak_field/terminal.json')
            result['original_documents'][ref['member']]=ref
            result['terminal_stage_without_progress']=terminal.get('stage')
        result['stage']='original 2447 progress absent'
        return result
    ptr=now['pointer'];obs=ptr['observed']
    check(ptr['origin']==old['origin'] and ptr['model_contract']==old['model_contract'] and
          obs['operator_identity']==old['observed']['operator_identity'] and ptr['rule']=='g5t4096',
          'Different 270-degree fixture or space at the reported state')
    result.update(stage=report.get('status') if report else 'current field without displacement comparison',current=dict(x=ptr['x_sha256'],d=ptr['d_sha256'],endpoint=ptr['state_sha256'],
                  endpoint_member='peak_field/'+ptr['file'],gradient=now['source_gradient'],observed=obs,
                  origin=ptr['origin'],operator=obs['operator_identity']))
    term=actual.get('terminal')
    if term is None:return result
    stored,ref=original_member(z,'peak_field/terminal.json')
    check(stored==term and term['endpoint']==ptr['file'] and term['final']==obs,'Different stored terminal source')
    result['original_documents'][ref['member']]=ref
    result['stage']=term['stage']
    result['primary_stationarity']=bool(actual['independently_accepted_field'])
    if not result['primary_stationarity']:return result
    check(term['full_allowed']==2447 and term['endpoint_sha256']==ptr['state_sha256'] and obs['proper_pose'] and
          obs['projected_inf']<=2e-5 and obs['constraint_residual']<1e-7 and
          len(obs['finger_travel_mm'])==len(obs['finger_N'])==2,'Different measured primary equilibrium')
    arrays={}
    shapes={'shell_gradient':(2451,),'contact_gradient':(2451,),'contact_travel_gradient':(2,),
            'spring_gradient':(2,),'projected_total':(2447,)}
    check(set(term['gradient_arrays'])==set(shapes),'Different terminal material, pad and spring force set')
    for key,shape in shapes.items():
        item=term['gradient_arrays'][key]
        name='peak_field/'+item['path']
        check(inventory[name]['sha256']==item['npz_sha256'] and item['shape']==list(shape),'Different terminal force owner')
        with np.load(BytesIO(z.read(name)),allow_pickle=False) as f:
            g=f['values'].copy()
        check(g.shape==shape and np.isfinite(g).all() and original.raw(g)==item['raw_sha256'],'Different terminal force: '+key)
        arrays[key]=g
    check(np.allclose(arrays['spring_gradient'],obs['finger_travel_mm'],rtol=0,atol=1e-12) and
          np.allclose(arrays['projected_total'][-2:],arrays['contact_travel_gradient']+arrays['spring_gradient'],rtol=0,atol=2e-8)
          and abs(float(np.max(abs(arrays['projected_total'])))-obs['projected_inf'])<2e-8,
          'Different two spring equations or projected total force')
    if now['source_gradient'] is not None:
        check(now['source_gradient']['raw']==term['gradient_arrays']['shell_gradient']['raw_sha256'],
              'Different saved material force at final x')
    result.update(gradient_arrays=term['gradient_arrays'],source_axes=term.get('source_axes',{}),
                  previous_coordinates=[2439,2433,2],current_coordinates=[2451,2445,2])
    fields=('endpoint','observed','original_field','old_face','actual_face','comparison')
    result['displacement_comparison_available']=bool(report and report.get('status')=='adjacent displacement space measured'
                                                     and all(k in report for k in fields))
    if not result['displacement_comparison_available']:
        result['comparison_missing_fields']=[k for k in fields if not report or k not in report]
        return result
    check(term['endpoint_sha256']==report['endpoint'] and report['observed']==obs,'Different terminal and displacement report')
    earlier=registered(physical['parent_result'])
    before,face=report['old_face'],report['actual_face']
    check(before==earlier['face'] and earlier['endpoint_sha256']==report['original_field'] and
          before['grid']==face['grid']==[48,512] and report['status']=='adjacent displacement space measured',
          'Different previous endpoint or face sampling')
    for key in ('middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain'):
        delta=report['comparison'][key]
        check(delta['parent']==before['envelope'][key] and delta['current']==face['envelope'][key] and
              abs(delta['current']-delta['parent'])==delta['absolute_difference'],'Different measured face comparison')
    result.update(stage=report['status'],face_grid=face['grid'],previous_and_current=report['comparison'],
                  current_envelope=face['envelope'],current_peaks=face['coordinates'])
    return result


def main(a):
    plan=original.signed(a.plan,a.plan_sha256)
    request=registered(plan['producer_request']);job=registered(plan['producer_job'])
    check(original.sig((ROOT/plan['producer'][0]).read_bytes())==plan['producer'][1] and job['script']==Path(plan['producer'][0]).name
          and job['args'][:4]==['--plan','{task}/'+plan['producer_request'][0],'--plan-sha256',plan['producer_request'][1]]
          and plan['archive']['archive_name']=='q151-extension-'+str(plan['archive']['run_id'])+'-1-'+job['name'] and
          request['thickness_mm']==.4 and original.sig(Path(original.__file__).read_bytes())==request['reader'][1],
          'Different 270-degree continuation entry, source or physical request')
    previous=registered(request['published_recovery']);src_plan=registered(request['reader_plan'])
    check(previous['original_archive']==src_plan['archive']==request['archive'] and src_plan['worker']==request['producer'],
          'Different registered preceding source')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        target=Path(tmp)/'original.zip'
        original.transport.archive_download(plan['archive'],target)
        with ZipFile(target) as z:result=collect(z,plan,request,previous,src_plan)
    original.write(a.out,'actual_H040_soft_free_270_after_the_archived_531_tile_trial.json',result)
    print('H040/270',result['stage'],result['primary_stationarity'],len(result['scalar_cursors']),flush=True)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for flag in ('plan','out','grid-dir'):cli.add_argument('--'+flag,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True);main(cli.parse_args())
