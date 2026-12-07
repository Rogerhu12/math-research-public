"""Receive the measured 295-degree short steps and continue a partially integrated material source."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
from zipfile import ZipFile

import numpy as np

import contact_H020_soft_free295_shorter_steps_from_both_measured_4096_trials_4f20805d as steps

check, raw, digest, save = steps.check, steps.raw, steps.digest, steps.save
BASE = steps.BASE
STEP_FOLDER = 'peak_field/measured_short_steps/'


def member(z, name):
    data = z.read(name)
    return data, dict(member=name, bytes=len(data), sha256=sha256(data).hexdigest())


def read_doc(z, name):
    data, evidence = member(z, name)
    return json.loads(data), evidence


def read_arrays(z, name):
    data, evidence = member(z, name)
    with np.load(BytesIO(data), allow_pickle=False) as content:
        meta = json.loads(content['metadata'].item())
        arrays = {k: content[k].copy() for k in content.files if k != 'metadata'}
    signatures = {k:raw(v) for k,v in arrays.items()}
    check(signatures == meta['payload'], 'Different saved short-step material arrays')
    evidence['raw_arrays'] = signatures
    return meta, arrays, evidence


def group(z, name, short, frame, original_source):
    meta, arrays, evidence = read_arrays(z, name)
    key = meta['identity']
    states = key['state_sha256']
    n = len(states)
    token, total = meta['done'], key['schedule_length']
    check(set(arrays) == {'U','G','area','lo','hi','valid'} and
          arrays['U'].shape == (n,2) and arrays['G'].shape == (n,1935) and
          arrays['area'].shape == arrays['valid'].shape == (n,) and arrays['lo'].shape == arrays['hi'].shape == (n,3)
          and isinstance(token,int) and 0 <= token <= total and key['material_rows_per_tile'] > 0 and
          key['scalar'] == '20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e',
          'Different complete or partial Koiter source')
    actual, q = key['group'], key['source']
    if name.startswith(STEP_FOLDER):
        check(n == 2 and q == original_source and total == 2218 and actual['frame'] == frame and
              actual['request'] == short and [v[0] for v in actual['points']] == states and
              len(actual['alphas']) == 2 and actual['alphas'][0] == 2*actual['alphas'][1] > 0,
              'Different 4096-angle shorter candidate or material frame')
        evidence.update(parent=actual['parent'], direction=actual['direction'], projected=actual['projected'],
                        material_gradient=actual['gradient'], alphas=actual['alphas'], points=actual['points'])
    else:
        rule = 'g%dt%d' % (q['order'],q['nt'])
        check(n == 1 and actual['source'] == rule and actual['field'] == states[0] and
              name == 'peak_field/scalar_sources/'+rule+'/'+states[0]+'/actual_tiles.npz' and
              actual['operator'] == frame['operator'] and actual['script'] == frame['script'] and
              actual['physical_schedule']['coefficient_count'] == 1935,
              'Different source of the current physical state')
    evidence.update(fields=states, source_rule='g%dt%d'%(q['order'],q['nt']), done=token, total=total,
                    remaining=total-token, valid=arrays['valid'].tolist())
    return evidence


def history(z, names, short, original):
    position = [original['initial_x_sha256'],original['initial_d_sha256']]
    parents = [position]
    received = []
    for i, name in enumerate(sorted(x for x in names if re.fullmatch(STEP_FOLDER+r'accepted_[0-9]{3}\.json',x))):
        move, record = read_doc(z,name)
        check(name == STEP_FOLDER+'accepted_%03d.json'%i and move['parent'] == position and
              move['request'] == short and move['operator'] == original['operator'] and move['source'] == 'g5t4096'
              and move['step_file'] == 'accepted_%03d.npz'%i and move['observation']['accepted'] is True and
              [move['observation']['x'],move['observation']['d']] == move['endpoint'] and
              move['step_key'] == dict(request=short,parent=position,endpoint=move['endpoint'],source='g5t4096'),
              'Different accepted short-step chain')
        meta, arrays, vector = read_arrays(z,STEP_FOLDER+move['step_file'])
        check(meta['identity']==move['step_key'] and set(arrays)=={'s','y','delta'} and
              all(v.shape==(1931,) and np.isfinite(v).all() for v in arrays.values()),
              'Different saved two-spring secant or reference displacement')
        key = move['group_key']
        check(key['request']==short and key['parent']==position and key['points'][move['index']]==move['endpoint'] and
              key['alphas']==move['group_alphas'] and key['direction']==raw(arrays['delta']) and
              re.fullmatch(r'trials_%03d_[0-9]{2}\.npz'%i, move['group_file']) is not None and
              STEP_FOLDER+move['group_file'] in names, 'Different measured material decision')
        received.append(dict(record=record, vector=vector, material_group=move['group_file'], observation=move['observation']))
        position=move['endpoint'];parents.append(position)
    return parents, received


def run(a):
    check(digest(a.checkpoint)==a.checkpoint_sha256, 'Different stopped-short-step registration')
    p=json.loads(a.checkpoint.read_bytes()); arc=p['archive']
    check(digest(Path(steps.__file__))==p['producer'][1] and Path(steps.__file__).resolve()==(BASE/p['producer'][0]).resolve()
          and digest(a.resume)==a.resume_sha256 and digest(a.trial_registration)==a.trial_registration_sha256
          and digest(a.plan)==a.plan_sha256, 'Different short-step implementation or original material requests')
    job=steps.read_signed(p['producer_job'])
    check(job['script']==Path(steps.__file__).name and arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name']
          and all(job['args'][job['args'].index(flag)+1]==val for flag,val in [
              ('--plan-sha256',a.plan_sha256),('--resume-sha256',a.resume_sha256),('--trial-registration-sha256',a.trial_registration_sha256)]),
          'Different signed source producer')
    old=json.loads(a.resume.read_bytes()); original=steps.read_signed(old['original_registration'])
    prior=steps.read_signed(old['measured_cursor'])
    bank=next(v for v in prior['source_groups'] if v['member'].endswith('/candidates.npz'))
    tile=next(v for v in prior['source_groups'] if v['member'].endswith('/actual_tiles.npz'))
    frame=bank['identity']['frame']
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    path=a.grid_dir/'short_step_checkpoint.zip'
    steps.original.owner.previous.transport.archive_download(arc,path)
    check(path.stat().st_size==arc['archive_bytes'] and digest(path)==arc['archive_sha256'],'Different actual short-step archive')
    with ZipFile(path) as z:
        names=set(z.namelist())
        check(len(names)==len(z.namelist()),'Duplicate measured material member')
        proof,proof_member=read_doc(z,'short_step_request.json')
        check(proof==dict(source=p['producer'][1],plan=a.resume_sha256,physical_plan=a.plan_sha256),
              'Different physical short-step source')
        stop,stop_member=read_doc(z,'failure_small.json') if 'failure_small.json' in names else ({},None)
        kept,kept_member=read_doc(z,'retained_short_step_state.json') if 'retained_short_step_state.json' in names else ({},None)
        response,response_member=read_doc(z,'actual_4096_held_correction.json') if 'actual_4096_held_correction.json' in names else ({},None)
        info=dict(archive=arc, proof=proof_member, stop=stop, stop_member=stop_member, retained=kept, retained_member=kept_member,
                  response_member=response_member, reported_stage=response.get('stage'), new_equilibria=0, new_source_integrations=0)
        if 'peak_field/progress.json' not in names:
            save(a.out/'actual_295_short_step_material_cursor.json',dict(info,scope='No current physical pointer in the archive',resume=False))
            return 0
        ptr,pm=read_doc(z,'peak_field/progress.json')
        obs=ptr['observed']
        check(ptr['rule']==obs['source_rule']=='g5t4096' and obs['operator_identity']==original['operator']==frame['operator'] and
              [obs['x_sha256'],obs['d_sha256']]==[ptr['x_sha256'],ptr['d_sha256']],'Different 295-degree replay field')
        st=steps.received.state_array(z,'peak_field/'+ptr['file'],ptr)
        data,gr=member(z,'peak_field/saved_g5_'+ptr['x_sha256']+'.npz')
        with np.load(BytesIO(data),allow_pickle=False) as f:
            gm=json.loads(f['metadata'].item());g=f['gradient']
            check(g.shape==(1935,) and raw(g)==gm['g'] and gm['owner']==frame['operator'] and gm['x']==ptr['x_sha256'],
                  'Different current 4096-angle complete material force')
            gr['raw_sha256']=raw(g)
        for item in (bank,tile):
            _,retained=member(z,item['member'])
            check((retained['bytes'],retained['sha256'])==(item['bytes'],item['sha256']),'Different two finished reference trial fields')
        parents,accepted=history(z,names,a.resume_sha256,original)
        here=[ptr['x_sha256'],ptr['d_sha256']]
        records=[group(z,n,a.resume_sha256,frame,tile['identity']['source']) for n in sorted(names)
                 if re.fullmatch(STEP_FOLDER+r'trials_[0-9]{3}_[0-9]{2}\.npz',n) or
                 re.fullmatch(r'peak_field/scalar_sources/g[35]t[0-9]+/[a-f0-9]{64}/actual_tiles\.npz',n)]
        for row in records:
            if 'parent' in row:
                number=int(Path(row['member']).stem.split('_')[1])
                check(number<len(parents) and row['parent']==parents[number],'Different shorter trial parent')
        pending=[v['member'] for v in records if v['remaining'] and
                 (('parent' in v and v['parent']==parents[-1]) or (v.get('fields')==[here[0]]))]
        stop_trace=stop.get('traceback','')
        continuing=bool(stop.get('type')=='TimeoutError' and pending and here in parents[-2:] and
                        any(token in stop_trace for token in ('in short_steps','physical_source_group','in shells','in evaluate')))
        completed=next((read_doc(z,n) for n in ('measured_original_4096_reference_trials.json',) if n in names),(None,None))
        info.update(pointer=pm,current=obs,current_state=st,gradient=gr,accepted_short_steps=accepted,source_groups=records,
                    incomplete_at_current=pending, resume=continuing,complete_original_evaluations=completed[0],
                    complete_original_evaluations_member=completed[1],original_reference_tiles=[tile['done'],tile['total']])
        save(a.out/'actual_295_short_step_material_cursor.json',info)
    if continuing:
        return steps.run(a)
    return 0


if __name__=='__main__':
    import traceback
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','out','cache','grid-dir','trial-registration','resume','checkpoint'):
        cli.add_argument('--'+k,type=Path,required=True)
    for k in ('plan-sha256','trial-registration-sha256','resume-sha256','checkpoint-sha256'):
        cli.add_argument('--'+k,required=True)
    cli.add_argument('--minutes',type=float,default=270.);cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=cli.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        save(a.out/'actual_short_step_receive_or_continuation_stop.json',dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-4500:]))
        raise
