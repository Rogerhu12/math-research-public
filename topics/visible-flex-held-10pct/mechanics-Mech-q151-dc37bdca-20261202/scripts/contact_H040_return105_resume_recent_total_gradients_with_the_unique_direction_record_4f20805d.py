"""Continue the real return-105 field with recent TOTAL-gradient proposals.

The original pending direction and all its material work keep their source and
quality records. Only future unsaved directions may use the separately signed
inverse-BFGS proposal. Acceptance remains the original positive-source search.
"""
import argparse
from copy import copy
from hashlib import sha256
from io import BytesIO
import inspect
import json
import os
from pathlib import Path
import traceback
from types import FunctionType
from zipfile import ZipFile

import contact_H040_return105_continue_with_model_quality_for_new_directions_4f20805d as original

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H040-return105-recent-total-proposal-epoch-v1'
ORIGIN='H040_return105_recent_total_gradient_epoch_origin.json'
RESTORED='H040_return105_recent_total_gradient_epoch_restored.json'
STOP='H040_return105_recent_total_gradient_epoch_stop.json'
QUALITY=['scripts/contact_H040_return105_continue_with_model_quality_for_new_directions_4f20805d.py',
         '9faae73d22bd97a7567bde46cba8cb4265bc758c6287142172366ea8d0ff2be4']
READER=['scripts/read_H040_return105_actual_quality_epoch_and_original_material_sources_4f20805d.py',
        '6dbfd214867e127c0226489c44c4ddb1e7f307a19a46f1cc815b2b180d055fac']
HELPER=['scripts/propose_H040_return105_recent_total_gradients_at_the_unique_new_direction_record_4f20805d.py','88a6b6a4e537571ab54e554624e44a16044026318cb616839beaf6ce8289cfab']
POLICY=['parameters/contact_H040_return105_recent_total_gradient_policy_4f20805d.json','0db517aea70ed17b647af097f2c387f570bbb111b6527d755829408e8de0fce5']
LEGACY,NATIVE=original.LEGACY,original.NATIVE
check,digest,save,encoded,fixed,signed,imported=(original.check,original.digest,original.save,
    original.encoded,original.fixed,original.signed,original.imported)


def source_pair(receipt_ref,source):
    return [Path(receipt_ref[0]).with_name(source['file']).as_posix(),source['sha256']]


def checked_readback(ref,receipt_ref,source):
    check(ref==source_pair(receipt_ref,source),'Different actual producer readback location')
    path=fixed(ref)
    check(path.stat().st_size==source['bytes']<100000,'Different producer readback size')
    return json.loads(path.read_bytes())


def settings(ref):
    q=signed(ref)
    own=[HERE.relative_to(BASE).as_posix(),digest(HERE)]
    check(q['schema']==SCHEMA and q['entry']==own and q['quality_worker']==QUALITY and
          q['quality_reader']==READER and q['helper']==HELPER and q['policy']==POLICY and
          q['native_access']==NATIVE and Path(original.__file__).resolve()==fixed(QUALITY),
          'Different actual total-gradient producer or original sources')
    helper=imported(HELPER)
    helper.policy()
    base,legacy,quality,base_parent,quality_epoch=original.settings(q['quality_request'])
    parent=helper.expand_receipt(q['received'])
    root=helper.expand_receipt(q['root_received'])
    arc=q['archive']
    check(isinstance(arc,dict) and q['expected_parent_execution']==[arc['run_id'],arc['job_id'],arc['source_commit']] and
          parent['source_read_complete'] is True and parent['source_reader_error'] is None and
          parent['direct_reader_error'] is None and parent['accepted_prefix_matches'] is True and
          parent['physical_archive']==parent['read_archive']==arc and
          root['source_read_complete'] is True and root['source_reader_error'] is None and
          root['accepted_prefix_matches'] is True and
          parent['original_endpoint']==root['original_endpoint'] and parent['original_x']==root['original_x'] and
          parent['fixed_d']==root['fixed_d'] and
          parent['accepted_steps'][:len(root['accepted_steps'])]==root['accepted_steps'],
          'Different actual current field or immutable accepted prefix')
    ancestry=checked_readback(q['quality_readback'],q['root_received'],root['actual_quality_producer']['source'])
    check(ancestry['schema']=='q151-return105-real-quality-producer-and-material-readback-v1' and
          ancestry['entry']==READER and ancestry['physical_worker']==QUALITY and
          ancestry['physical_request']==q['quality_request'] and ancestry['archive']==root['physical_archive'] and
          ancestry['epoch']==quality_epoch and ancestry['quality_records_verified'] is True and
          ancestry['adapted_reader_returned'] is True and ancestry['error'] is None,
          'Different signed original quality-epoch readback')
    check(root['accepted_steps'][:len(base_parent['accepted_steps'])]==base_parent['accepted_steps'],
          'Different original quality accepted prefix')
    epoch=dict(schema=SCHEMA,entry=own,helper=HELPER,policy=POLICY,native_access=NATIVE,
        legacy_worker=LEGACY,root_received=q['root_received'],root_archive=root['physical_archive'],
        original_quality_request=q['quality_request'],original_quality_readback=q['quality_readback'],
        original_quality_epoch=quality_epoch,new_directions_only=True,new_material_integrations_for_proposal=0)
    previous=None
    if q['previous_readback'] is None:
        check(q['received']==q['root_received'],'A first total-gradient epoch needs its real root field')
    else:
        source=parent['actual_total_gradient_producer']['source']
        previous=checked_readback(q['previous_readback'],q['received'],source)
        check(previous['proposal_epoch']==epoch and previous['archive']==arc and
              previous['adapted_reader_returned'] is True and previous['error'] is None and
              previous['total_records_verified'] is True,'Different resumed total-gradient epoch')
    return dict(q=q,legacy=legacy,helper=helper,quality=quality,parent=parent,root=root,base=base,
                quality_epoch=quality_epoch,epoch=epoch,ancestry=ancestry,previous=previous)


def actual_job(ref):
    fn=FunctionType(original.actual_job.__code__,
                    dict(original.actual_job.__globals__,HERE=HERE,BASE=BASE),
                    original.actual_job.__name__,original.actual_job.__defaults__,original.actual_job.__closure__)
    return fn(ref)


def inner_request(context):
    return original.inner_request(dict(context['base'],archive=context['q']['archive']))


def expected_marker(ref,context,jobref,job,execution):
    q=context['q'];inner=inner_request(context)
    return dict(schema=SCHEMA,entry=q['entry'],request=ref,job=jobref,epoch=context['epoch'],
        original_quality_epoch=context['quality_epoch'],parent_archive=q['archive'],received=q['received'],
        previous_readback=q['previous_readback'],quality_worker=QUALITY,
        quality_request=q['quality_request'],quality_readback=q['quality_readback'],
        legacy_worker=LEGACY,native_access=NATIVE,actual_inner_request=inner,
        actual_inner_request_sha256=sha256(encoded(inner)).hexdigest(),
        numerical_change='Recent signed total-gradient inverse-BFGS proposals for future unsaved directions only.',
        scientific_acceptance_changed=False,execution=execution)


def checked_parent(a,context):
    q,legacy,parent=context['q'],context['legacy'],context['parent']
    arc=q['archive'];path=a.grid_dir/'same_return105_search.zip'
    legacy.physical.download(arc,path)
    check(path.stat().st_size==arc['archive_bytes'] and digest(path)==arc['archive_sha256'],
          'Different actual continued material ZIP')
    current=parent['current'];state=current['accepted_state_member'];history=parent['accepted_steps']
    check(state['member']=='accepted_material_field.npz','Different accepted state location')
    with ZipFile(path) as z:
        names=z.namelist()
        check(len(names)==len(set(names)),'Duplicate actual material archive member')
        data=z.read(state['member'])
        check([len(data),sha256(data).hexdigest()]==state['bytes_sha256'],'Different accepted original field')
        with legacy.np.load(BytesIO(data),allow_pickle=False) as f:
            m=json.loads(f['metadata'].item());arrays=[f[k].copy() for k in ('x','d','secant_s','secant_y')]
        x,d,steps,ys=arrays
        narrow=[{k:r[k] for k in ('i','x','d','alpha','residual','shift')} for r in history]
        check(m['payload']==state['payload']==[legacy.raw(v) for v in arrays] and m['history']==narrow and
              m['radius']==state['radius'] and x.shape==(657,) and d.shape==(2,) and
              legacy.np.array_equal(d,legacy.np.zeros(2)) and steps.shape==ys.shape==(len(history),650) and
              [legacy.raw(x),legacy.raw(d)]==[current['x'],current['d']] and
              all(legacy.np.isfinite(v).all() for v in arrays),
              'Different original accepted coordinates, shell secants, radius or history')
        ancestral=context['ancestry']['actual_outer_marker']
        original_data=z.read(original.ORIGIN)
        check(len(original_data)==ancestral['source']['bytes'] and
              sha256(original_data).hexdigest()==ancestral['source']['sha256'] and
              json.loads(original_data)==ancestral['record'] and
              ancestral['record']['epoch']==context['quality_epoch'],
              'Different retained original quality producer')
        # This is an explicitly retained ancestor, never this execution's origin.
        old_dest=a.out/original.ORIGIN
        if old_dest.exists():check(old_dest.read_bytes()==original_data,'Different retained ancestor marker')
        else:old_dest.write_bytes(original_data)
        if context['previous'] is None:
            check(ORIGIN not in names,'First total epoch unexpectedly contains a total producer')
        else:
            previous=context['previous']['actual_outer_marker'];body=z.read(ORIGIN)
            check(len(body)==previous['source']['bytes'] and sha256(body).hexdigest()==previous['source']['sha256'] and
                  json.loads(body)==previous['record'] and previous['record']['epoch']==context['epoch'],
                  'Different actual previous total-gradient producer')
        pending=legacy.HISTORY+'/'+str(len(history))+'/direction.npz'
        new_models=[]
        for n in names:
            p=Path(n)
            if n.startswith(legacy.HISTORY+'/') and p.name.startswith(context['helper'].MODEL):
                info=z.getinfo(n)
                body=z.read(n)
                new_models.append(dict(member=n,bytes=info.file_size,sha256=sha256(body).hexdigest()))
        return dict(archive=arc,received=q['received'],accepted_count=len(history),state_member=state,
                    source_field=[current['x'],current['d']],radius=m['radius'],
                    pending_direction=pending if pending in names else None,
                    pending_has_old_quality=(legacy.HISTORY+'/'+str(len(history))+'/quality_direction.json') in names,
                    pending_has_total_quality=(legacy.HISTORY+'/'+str(len(history))+'/'+context['helper'].DIRECTION) in names,
                    retained_quality_origin=ancestral['source'],retained_total_models=new_models,
                    previous_readback=q['previous_readback'])


def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    c=settings(ref);q,legacy,helper,quality=c['q'],c['legacy'],c['helper'],c['quality']
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    proof=checked_parent(a,c);jobref,job=actual_job(ref);inner=inner_request(c)
    child=copy(a);child.plan=a.grid_dir/'registered_total_gradient_inner_request.json'
    save(child.plan,inner);child.plan_sha256=digest(child.plan)
    execution=dict(run_id=int(os.environ['GITHUB_RUN_ID']),source_commit=os.environ['GITHUB_SHA'],
                   attempt=int(os.environ.get('GITHUB_RUN_ATTEMPT','1')),case=os.environ['CASE'])
    check(execution['case']==job['name'],'Different actual total-gradient workflow case')
    save(a.out/ORIGIN,expected_marker(ref,c,jobref,job,execution))
    restored=[];original_restore=legacy.later_files
    def restore(args,spec,marker):
        check(spec==q['archive'],'Different actual continued archive at the original restoration')
        original_restore(args,spec,marker)
        state=proof['state_member'];path=args.out/state['member']
        check([path.stat().st_size,digest(path)]==state['bytes_sha256'],'Original restoration changed the accepted field')
        for item in proof['retained_total_models']:
            path=args.out/item['member']
            check(path.stat().st_size==item['bytes'] and digest(path)==item['sha256'],
                  'Original restoration changed a committed or uncommitted total model')
        save(args.out/RESTORED,dict(proof,inner_marker=marker,epoch=c['epoch'],
            original_quality_epoch=c['quality_epoch'],accepted_state_copied_exactly=True,
            retained_models_copied_exactly=True))
        restored.append(True)
    body=inspect.getsource(legacy.run)
    for old,new in (
        ("search=MaterialSearch(a.out,model,rows,original['trial_x'],marker)",
         "search=quality_class(a.out,model,rows,original['trial_x'],marker)"),
        ('    env=dict(physical.after.__globals__,search=search)',
         '    body=quality.transformed_body(body)\n    env=dict(physical.after.__globals__,search=search)')):
        check(body.count(old)==1,'Different original retained-search construction')
        body=body.replace(old,new)
    namespace=dict(legacy.run.__globals__,quality=quality,later_files=restore,
        quality_class=helper.search_class(legacy,quality,c['quality_epoch'],c['epoch']))
    exec(compile(body,str(HERE)+'::retained_original_search','exec'),namespace)
    native=imported(NATIVE)
    with native.original_cycle_access(a.out):
        result=namespace['run'](child)
    check(restored,'The actual accepted material archive was not restored')
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=parser.parse_args()
    try:
        run(args)
    except Exception as exc:
        save(args.out/STOP,dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
