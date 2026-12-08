"""Continue the actual return-105 field and change only future radius updates.

An existing legacy direction, its saved points and incomplete material cursor
are completed under the original rules. Subsequent directions retain the same
generator, line search, source integrals, shell secants and contact tangent;
their post-acceptance radius uses the separately registered model-quality rule.
"""
import argparse
from copy import copy
from hashlib import sha256
from io import BytesIO
import importlib
import inspect
import json
import os
from pathlib import Path
import traceback
from zipfile import ZipFile

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-H040-return105-explicit-model-quality-epoch-v1'
ORIGIN = 'H040_return105_model_quality_epoch_origin.json'
RESTORED = 'H040_return105_model_quality_epoch_restored.json'
STOP = 'H040_return105_model_quality_epoch_stop.json'
LEGACY = ['scripts/contact_H040_return105_positive_material_search_after_the_measured_direction_mismatch_4f20805d.py',
          '43df6036e512a8caae16ee80115024f6333529a6c0e916ad04428e6fa74e8132']
HELPER = ['scripts/contact_H040_return105_measured_model_quality_radius_4f20805d.py', 'be5a44fa9dc1a4c91d97f971148afdc6f2789293cce3fddb684ac1d323163441']
POLICY = ['parameters/contact_H040_return105_measured_model_quality_radius_policy_4f20805d.json', 'c2a3ee0e1273e3c7cd4aab89dcc7baf5fede7d1c7e9de994f7327e9ccf460ebd']
NATIVE = ['scripts/access_H040_fixed_sync105_original_native_cycle_from_fixed_git_4f20805d.py', '840c2c43a9d00c29ef012ea9739542c664b44adbbeade090eb74ef9108df5aed']


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def encoded(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False)+'\n').encode()


def save(path, record):
    data=encoded(record)
    check(len(data)<100000, 'Oversize continuation receipt')
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp=path.with_suffix('.tmp')
    tmp.write_bytes(data)
    tmp.replace(path)


def fixed(ref):
    path=(BASE/ref[0]).resolve()
    check(path.is_relative_to(BASE) and digest(path)==ref[1], 'Different signed source '+ref[0])
    return path


def signed(ref):
    return json.loads(fixed(ref).read_bytes())


def imported(ref):
    path=fixed(ref)
    module=importlib.import_module(path.stem)
    check(Path(module.__file__).resolve()==path, 'Different imported physical source')
    return module


def settings(ref):
    q=signed(ref)
    entry=[HERE.relative_to(BASE).as_posix(),digest(HERE)]
    check(q['schema']==SCHEMA and q['entry']==entry and q['legacy_worker']==LEGACY and
          q['helper']==HELPER and q['policy']==POLICY and q['native_access']==NATIVE,
          'Different actual quality producer, policy or original input access')
    legacy,quality=imported(LEGACY),imported(HELPER)
    quality.policy()
    parent,root=signed(q['received']),signed(q['root_received'])
    arc=q['archive']
    check(isinstance(arc,dict) and q['expected_parent_execution']==
          [arc['run_id'],arc['job_id'],arc['source_commit']] and
          parent['source_read_complete'] is True and parent['source_reader_error'] is None and
          parent['physical_archive']==parent['read_archive']==arc and
          parent['accepted_prefix_matches'] is True and
          root['source_read_complete'] is True and root['source_reader_error'] is None,
          'Different received actual source field or archive')
    check(parent['original_endpoint']==root['original_endpoint'] and parent['original_x']==root['original_x'] and
          parent['fixed_d']==root['fixed_d'] and
          parent['accepted_steps'][:len(root['accepted_steps'])]==root['accepted_steps'],
          'Different original accepted material prefix')
    epoch=dict(schema=SCHEMA,entry=entry,helper=HELPER,policy=POLICY,legacy_worker=LEGACY,
               root_received=q['root_received'],root_archive=root['physical_archive'],native_access=NATIVE,
               new_directions_only=True,new_material_integrations_for_radius=0)
    if q['previous_quality_origin'] is not None:
        previous=signed(q['previous_quality_origin'])
        check(previous['epoch']==epoch, 'Different resumed quality epoch')
    else:
        check(q['root_received']==q['received'], 'A new quality epoch needs its actual starting receipt')
    return q,legacy,quality,parent,epoch


def actual_job(ref):
    path=Path(ref[0]).with_name(Path(ref[0]).stem+'_job.json')
    data=(BASE/path).read_bytes()
    job=json.loads(data)
    expected=['--plan','{task}/'+ref[0],'--plan-sha256',ref[1],
              '--cache','{cache}','--grid-dir','{grid}','--out','{out}',
              '--minutes','270','--tile-rings','4','--kernel-cache-mib','0']
    check(job['script']==HERE.name and job['args']==expected and 1<=len(job['name'])<=80,
          'Different actual quality-epoch job')
    return [path.as_posix(),sha256(data).hexdigest()],job


def inner_request(q):
    p=signed(q['legacy_request'])
    check(set(p)=={'observed_stop','previous_worker','later_archive'},
          'Different original material continuation parameter structure')
    return dict(p,later_archive=q['archive'])


def checked_parent(a,q,legacy,parent,epoch):
    arc=q['archive']
    path=a.grid_dir/'same_return105_search.zip'
    legacy.physical.download(arc,path)
    check(path.stat().st_size==arc['archive_bytes'] and digest(path)==arc['archive_sha256'],
          'Different physical parent archive')
    current=parent['current']
    state=current['accepted_state_member']
    check(state['member']=='accepted_material_field.npz', 'Different accepted field location')
    with ZipFile(path) as z:
        names=z.namelist()
        check(len(names)==len(set(names)), 'Duplicate material checkpoint member')
        body=z.read(state['member'])
        check([len(body),sha256(body).hexdigest()]==state['bytes_sha256'],
              'Different accepted original state')
        with legacy.np.load(BytesIO(body),allow_pickle=False) as f:
            meta=json.loads(f['metadata'].item())
            arrays=[f[k].copy() for k in ('x','d','secant_s','secant_y')]
        x,d,steps,ys=arrays
        history=parent['accepted_steps']
        narrow=[{k:row[k] for k in ('i','x','d','alpha','residual','shift')} for row in history]
        check(meta['payload']==state['payload']==[legacy.raw(v) for v in arrays] and
              meta['history']==narrow and meta['radius']==state['radius'] and
              x.shape==(657,) and d.shape==(2,) and legacy.np.array_equal(d,legacy.np.zeros(2)) and
              steps.shape==ys.shape==(len(history),650) and
              [legacy.raw(x),legacy.raw(d)]==[current['x'],current['d']] and
              all(legacy.np.isfinite(v).all() for v in arrays),
              'Different current coordinates, accepted shell secants, radius or retained history')
        old_origin=q['previous_quality_origin']
        if old_origin is None:
            check(ORIGIN not in names, 'Legacy donor unexpectedly claims this quality epoch')
        else:
            data=z.read(ORIGIN)
            check(sha256(data).hexdigest()==old_origin[1] and json.loads(data)==signed(old_origin) and
                  json.loads(data)['epoch']==epoch, 'Different actual prior quality producer')
        retained=[n for n in names if
                  ((Path(n).parts[:1] in ((legacy.HISTORY,),('material_fields',))) and
                   Path(n).suffix in ('.npz','.json')) or n=='accepted_material_field.npz']
        pending=legacy.HISTORY+'/'+str(len(history))+'/direction.npz'
        quality=legacy.HISTORY+'/'+str(len(history))+'/quality_direction.json'
        return dict(archive=arc,received=q['received'],accepted_count=len(history),
                    state_member=state,source_field=[current['x'],current['d']],radius=meta['radius'],
                    retained_material_members=len(retained),pending_direction=pending if pending in names else None,
                    pending_has_quality=quality in names,previous_quality_origin=old_origin,
                    legacy_pending_radius_preserved=bool(pending in names and quality not in names))


def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    q,legacy,quality,parent,epoch=settings(ref)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    proof=checked_parent(a,q,legacy,parent,epoch)
    jobref,job=actual_job(ref)
    inner=inner_request(q)
    child=copy(a)
    child.plan=a.grid_dir/'registered_quality_inner_request.json'
    save(child.plan,inner)
    child.plan_sha256=digest(child.plan)
    mark=dict(schema=SCHEMA,entry=q['entry'],request=ref,job=jobref,epoch=epoch,
              parent_archive=q['archive'],received=q['received'],
              legacy_worker=LEGACY,legacy_request_template=q['legacy_request'],native_access=NATIVE,
              actual_inner_request=inner,actual_inner_request_sha256=child.plan_sha256,
              numerical_change='Only post-acceptance radius updates of new quality directions.',
              execution=dict(run_id=int(os.environ['GITHUB_RUN_ID']),source_commit=os.environ['GITHUB_SHA'],
                             attempt=int(os.environ.get('GITHUB_RUN_ATTEMPT','1')),case=os.environ['CASE']))
    check(mark['execution']['case']==job['name'], 'Different actual workflow case')
    save(a.out/ORIGIN,mark)
    original_restore=legacy.later_files
    restored=[]
    def restore(args,spec,marker):
        check(spec==q['archive'], 'Different actual continued material archive')
        original_restore(args,spec,marker)
        state=proof['state_member'];path=args.out/state['member']
        check([path.stat().st_size,digest(path)]==state['bytes_sha256'],
              'Original restore changed the accepted current field')
        save(args.out/RESTORED,dict(proof,inner_marker=marker,epoch=epoch,
                                  accepted_state_copied_exactly=True))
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
                   quality_class=quality.search_class(legacy,epoch))
    exec(compile(body,str(HERE)+'::retained_original_search','exec'),namespace)
    native=imported(NATIVE)
    with native.original_cycle_access(a.out):
        result=namespace['run'](child)
    check(restored, 'The verified current material archive was not restored')
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        save(args.out/STOP,dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
