"""Reuse original shoulder spline values in the existing H020 material calls.

When the original K36 geometry is required, verify all the retained native inputs. The signed numerical producer, model and
candidate owners remain the original 0aed implementation. Actual job and
wrapper evidence are registered separately and verified by the reader.
"""
import argparse
from contextlib import ExitStack, contextmanager
from copy import copy
from hashlib import sha256
import inspect
import json
import os
from pathlib import Path
import sys
import traceback
from types import FunctionType
from unittest.mock import patch

import contact_H020_soft_free295_total_secants_with_verified_native_restore_context_4f20805d as delegate
import reuse_original_H040_shoulder_spline_coefficients_in_the_existing_scalar_traversal_4f20805d as coefficients

HERE=Path(__file__).resolve()
BASE=delegate.BASE
SHOULDER_BATCH=["scripts/verify_live_64_angle_shoulder_batches_with_original_chart_guards_4f20805d.py","3cb759251e49d37379ae3ba3a594eba91da4331c935a529ed162950d33a2e93c"]
SCHEMA='q151-H020-original-material-spline-cache-v1'
DELEGATE=['scripts/contact_H020_soft_free295_total_secants_with_verified_native_restore_context_4f20805d.py',
          '0aed8add10f2c63fd179d677e26f1dbc3b77a81139a97841e6e289776a4733f5']
BASE_REQUEST=['parameters/contact_H020_soft_free295_continue_thirteen_steps_and_432_paired_material_tiles_4f20805d.json',
              '0d05a577c6c42aaa684b87953219158608a1d839538576a5c3bb72aff2df022d']
READER=['scripts/read_H020_soft_free295_total_secants_after_verified_native_restore_4f20805d.py',
        'dc424cd9d8cf2069f971b5ed49cf45fd1b5e3c1c895cfabf7e87894f40e4dd5f']
PAIRED=delegate.PAIRED
NUMERIC=['scripts/contact_H020_soft_free295_original_4096_trials_and_resumable_material_sums_4f20805d.py',
         '2cf49d23e24fe5c0d64658bc743b2829e68998618f9d503880ae840d96c9fae3']
STREAM=['scripts/contact_parent_stream_rule_4f20805d.py',
        '20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e']
SHELLS=['scripts/contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d.py',
        'b4579b5744e82cf60c4d1790c5ff9199602f740c562b67a5335665fd951a8f8e']
COEFFICIENTS=['scripts/reuse_original_H040_shoulder_spline_coefficients_in_the_existing_scalar_traversal_4f20805d.py',
              '07d0593563780e9ccbc213a4eb0d1e5e71724adf78c124a2c12c891fa20a7e64']
FUTURE_READER='read_H020_original_material_work_and_spline_value_reuse_4f20805d'
FOLDER='peak_field/original_material_spline_cache'
SCOPE='Original paired_group and numerical_support scalar sweep called by the existing H020 search'
PAIRED_BODY_SHA256='7733243967d203b9972d60386f7ec7514e75c7503312b226ba1e49691e802c3b'
NUMERIC_BODY_SHA256='327c5a241b03ce8fb083ba5038897500a132d9856cd3a610240e89ac2b61cc09'
TRANSLATE_BODY_SHA256='02fb52cf2159f7ce99e491c0ea2c1f2bc03594cb97d72f16afede6c738132348'
SEARCH_FROM='    tensor,multipliers,contact=tools\n'
SEARCH_TO='    sweep=candidate_source.spline_sweep(sweep)\n'+SEARCH_FROM
PAIR_FROM='            valid,pieces=paired_group(high,points,x,key,anchor,loc,group_file,guard,packed,unpack,sweep,tensor)\n'
PAIR_TO='            valid,pieces=candidate_source.spline_paired(high,points,x,key,anchor,loc,group_file,guard,packed,unpack,sweep,tensor)\n'
check=delegate.check


PRIOR_WRAPPER=["scripts/contact_H020_continue_original_material_work_with_spline_value_reuse_4f20805d.py","0d8500e6036f1626a0e5c0c74b441743c832f7a36528de3515a0358a04eed8ea"]
PRIOR_READER=["scripts/read_H020_original_material_work_and_spline_value_reuse_4f20805d.py","c8964ade94e0c3f95bf3e2f8007fc35a8a315571d5769fcd4fe47f4c0e81579e"]
REJOIN=["scripts/rejoin_H020_verified_K36_frame_at_the_original_four_material_windows_4f20805d.py","2ca2ba49cea79fdac7f1b46f1552ac48d84390f2fc76f47968391ed37e182c8b"]
INSTALL=["scripts/load_the_six_registered_H020_original_archives_from_preserved_bytes_4f20805d.py","eae353ece26d932978463262d58a36464b27577bed6c9c1f058b57e3077118ee"]
FRAME=["scripts/recover_H020_staged_reference_on_the_native_K12_dispatch_4f20805d.py","5f2eb0fcc268d77751fe1c1d4ce34e3efb340dc9647e3dc5de7d88f82110840d"]
ORIGINAL_PAIR=["scripts/continue_H020_free295_two_original_physical_material_points_at_1540_of_2218_tiles_4f20805d.py","d5a3ecbdc996564ccdecbdec736d17ac1e68e7e20b46a5f3de88a09c69984ed5"]
ADVANCED='retained_i14_physical_pair_receipt.json'
NEXT_READER='read_H020_joint_trial_work_with_the_recovered_original_K36_reference_4f20805d'
TRANSFER='H020_original_1859_and_1931_operator_transfer.json'
NATIVE='H020_original_filestores_verified_and_placed.json'


def supply_verified_material(out,folder,standard,key,anchor,grid,inputs):
    from zipfile import ZipFile
    from hashlib import sha256
    w=delegate.module(ORIGINAL_PAIR)
    if (folder/'work.npz').relative_to(out).as_posix()!=w.WORK:return
    a,b=inputs['actual'],inputs['restore']
    r,t=w.doc(a),w.doc(b)
    check(r['archive_read_complete'] and r['archive']==t['archive'] and
          t['actual']==[Path(a[0]).name,*w.report_member(BASE/a[0],BASE)[1:]] and
          t['current_accepted_steps']==14 and t['material_only'] is True and
          not t['optimizer_decision_present'] and not t['approved_for_acceptance'] and
          t['original_archive']==w.ARCHIVE and t['original_receipt']==w.RECEIVED and
          t['original_table']==w.PAGE and t['target']==w.WORK and
          t['owner']['paired']==anchor and t['owner']['group']==key and
          t['total']==2218 and 1540<=t['done']<=2218 and
          standard.relative_to(out).as_posix()==w.STANDARD,
          'Different signed original i14 two-point group')
    path=folder/'work.npz'
    meta,original=w.arrays(path.read_bytes())
    check(meta['done']==1540 and meta['identity']==t['owner'] and
          w.report_member(path,out)==r['actual_material']['original_cursor']['member'] and
          not standard.exists(),'Must first restore the original measured 1540-tile entry')
    storage=w.module(w.frame.STORAGE)
    archive=storage.archive_to(t,grid/'signed_i14_points')
    with ZipFile(archive) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate i14 material member')
        data=w.member(z,t['work'])
    m,v=w.arrays(data)
    check(m['identity']==meta['identity'] and m['done']==t['done'] and m['payload']==t['work_payload']
          and set(v)==set(original) and all(v[k].shape==old.shape and v[k].dtype==old.dtype for k,old in original.items()),
          'Different current accumulator')
    tmp=path.with_suffix('.additional')
    tmp.write_bytes(data)
    check(tmp.read_bytes()==data,'Different compensated work')
    tmp.replace(path)
    write(out/ADVANCED,
          dict(material=inputs,member=t['work'],cursor=t['done'],accepted_prefix=14,
               new_decisions=0,new_material_integrals=0,restored_prefix=1540),immutable=True)


def transfer_request(r):
    t=r['retained_originals']
    check(set(t)=={'frame','archives','construction','installation','provider','older_wrapper','older_reader'} and
          t['construction']==REJOIN and t['installation']==INSTALL and t['provider']==FRAME and
          t['older_wrapper']==PRIOR_WRAPPER and t['older_reader']==PRIOR_READER,
          'Changed signed reference input provider')
    for ref in (REJOIN,INSTALL,FRAME,PRIOR_WRAPPER,PRIOR_READER):
        delegate.local(ref)
    return t


@contextmanager
def retained_sources(a,r):
    sources=transfer_request(r)
    frame=delegate.module(FRAME)
    operator=delegate.module(REJOIN)
    installer=delegate.module(INSTALL)
    storage=frame.module(frame.STORAGE)
    observed=installer.install(a,sources['archives'],storage)
    write(a.out/NATIVE,dict(request=sources,placements=observed),immutable=True)
    with operator.original_coordinates(sources['frame'],frame.open_reference,a.out):
        yield


def encoded(value):
    return (json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()


def self_ref():
    return [HERE.relative_to(BASE).as_posix(),delegate.digest(HERE)]


def module_ref(module):
    path=Path(module.__file__).resolve()
    return [path.relative_to(BASE).as_posix(),delegate.digest(path)]


def body(function):
    return inspect.getsource(function).rstrip()+'\n'


def write(path,value,immutable=False):
    data=encoded(value)
    check(len(data)<100000,'Oversized whole execution-layer JSON')
    path.parent.mkdir(parents=True,exist_ok=True)
    if immutable and path.is_file():
        check(path.read_bytes()==data,'Changed original cache-execution evidence')
        return
    temp=path.with_name(path.name+'.partial')
    try:
        temp.write_bytes(data)
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def relative_hint(path,root):
    try:
        return Path(path).relative_to(root).as_posix() if path is not None else None
    except (OSError,TypeError,ValueError):
        return None


def execution():
    return dict(run_id=int(os.environ['GITHUB_RUN_ID']),
        run_attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),source_commit=os.environ['GITHUB_SHA'],
        case=os.environ['CASE'])


def execution_key(actual):
    check(type(actual['run_id']) is int and actual['run_id']>0 and
          type(actual['run_attempt']) is int and actual['run_attempt']>0,
          'Different actual wrapper execution')
    return '%s_%s'%(actual['run_id'],actual['run_attempt'])


def proof_name(actual):
    return FOLDER+'/executions/'+execution_key(actual)+'.json'


def observation_prefix(actual):
    return FOLDER+'/observations/'+execution_key(actual)+'/'


def expected_job(ref,registration):
    return dict(name=registration['case'],script=HERE.name,args=[
        '--plan','{task}/'+ref[0],'--plan-sha256',ref[1],
        '--cache','{cache}','--grid-dir','{grid}','--out','{out}',
        '--minutes','270','--tile-rings','4','--kernel-cache-mib','0'])


def registered(ref):
    r=delegate.signed(ref)
    check(r['schema']==SCHEMA and r['entry']==self_ref() and
          r['delegate_worker']==DELEGATE and r['base_numerical_request']==BASE_REQUEST and
          r['delegate_reader']==READER and r['paired_helper']==PAIRED and
          r['numerical_support']==NUMERIC and r['coefficient_helper']==COEFFICIENTS and
          r['scope']==SCOPE and module_ref(delegate)==DELEGATE and
          module_ref(coefficients)==COEFFICIENTS,'Different material-cache execution registration')
    for value in (READER,PAIRED,NUMERIC,STREAM,SHELLS):
        delegate.local(value)
    nr=r['numerical_request']
    check(isinstance(nr,list) and len(nr)==2,'Bind a complete numerical continuation request')
    p=delegate.signed(nr)
    old=delegate.signed(BASE_REQUEST)
    permitted={'received','parent_reader','parent_reader_request'}
    check({k:v for k,v in p.items() if k not in permitted}==
          {k:v for k,v in old.items() if k not in permitted} and p['entry']==DELEGATE and
          all(isinstance(p[k],list) and len(p[k])==2 for k in permitted),
          'Changed original numerical settings outside the actual continuation sources')
    check(p['parent_reader']==READER or Path(p['parent_reader'][0]).stem in (FUTURE_READER,NEXT_READER),
          'Different current-field reader')
    for key in permitted:
        delegate.local(p[key])
    check(isinstance(r['case'],str) and 1<=len(r['case'])<=80 and
          all(c.isalnum() or c in '_-' for c in r['case']) and r['case'][0].isalnum(),
          'Invalid actual job case')
    transfer_request(r)
    delegate.local(ORIGINAL_PAIR)
    if r.get('advanced_pair') is not None:
        check(set(r['advanced_pair'])=={'actual','restore'},'Different physical material binding')
        for member in r['advanced_pair'].values():delegate.local(member)
    return r,p


def actual_job(ref,r):
    path=Path(ref[0]).with_name(Path(ref[0]).stem+'_job.json')
    data=(BASE/path).read_bytes()
    task=json.loads(data)
    check(task==expected_job(ref,r),'Different real wrapper job or original numerical CLI')
    return [path.as_posix(),sha256(data).hexdigest()],task


@contextmanager
def numerical_job_binding(ref,r):
    """Bind the real wrapper job without relabelling the original numeric entry."""
    original=delegate.job
    jobref,task=actual_job(ref,r)
    numerical=r['numerical_request']
    def bound(wanted):
        return (jobref,task) if wanted==numerical else original(wanted)
    readers=tuple(delegate._scope['PARENT_READERS'])
    if FUTURE_READER not in readers:
        readers=readers+(FUTURE_READER,)
    if NEXT_READER not in readers:
        readers=readers+(NEXT_READER,)
    with patch.object(delegate,'job',bound),patch.dict(delegate._scope,job=bound,PARENT_READERS=readers):
        yield jobref,task


def master_job(ref,r,task):
    check((Path(os.environ['GITHUB_WORKSPACE'])/os.environ['TASK']).resolve()==BASE and os.environ['CASE']==r['case'],
          'Different actual workflow task or case')
    name=os.environ.get('REQUEST','extension_jobs_4f20805d.json')
    check(Path(name).name==name and name.endswith('.json'),'Different workflow request filename')
    file=BASE/'parameters'/name
    data=file.read_bytes()
    check([row for row in json.loads(data)['jobs'] if row['name']==r['case']]==[task],
          'The real wrapper is not the unique actual job')
    return [file.relative_to(BASE).as_posix(),len(data),sha256(data).hexdigest()]


class Calls:
    def __init__(self,output,proof,paired):
        self.output,self.proof,self.paired=output,proof,paired
        self.counter=0
        fn=paired.paired_group
        try:
            self.paired_eligible=(module_ref(paired)==PAIRED and fn.__globals__ is vars(paired) and
                Path(fn.__code__.co_filename).resolve()==delegate.local(PAIRED) and
                sha256(body(fn).encode()).hexdigest()==PAIRED_BODY_SHA256)
        except (AttributeError,OSError,TypeError,ValueError):
            self.paired_eligible=False
        self.original_pair=fn

    @contextmanager
    def scope(self,kind,rule,identity,eligible):
        self.counter+=1
        sequence=self.counter
        stack=ExitStack()
        cache=None
        angles=None
        reason='Original callable or compiled scalar identity was unavailable'
        outcome='raised'
        failure=None
        try:
            try:
                if eligible:
                    found,reason=coefficients.coefficient_cache(rule.stream)
                    if found is not None:
                        geometry,cache=found
                        stack.enter_context(patch.object(geometry,'rep',cache))
                        angles=stack.enter_context(delegate.module(SHOULDER_BATCH).verified_geometry(rule.stream))
            except (AttributeError,OSError,TypeError,ValueError) as error:
                stack.close()
                cache=None
                reason=type(error).__name__+': '+str(error)
            yield
            outcome='returned'
        except BaseException as error:
            failure=type(error).__name__
            raise
        finally:
            stack.close()
            try:
                record=dict(schema=SCHEMA+'/observation',execution=self.proof['execution'],
                    wrapper=self.proof['entry'],request=self.proof['request'],
                    numerical_entry=DELEGATE,numerical_request=self.proof['numerical_request'],
                    sequence=sequence,kind=kind,scope=SCOPE,identity=identity,
                    outcome=outcome,exception_type=failure,paired_helper=PAIRED,
                    numerical_support=NUMERIC,coefficient_helper=COEFFICIENTS,
                    shoulder_geometry=angles,
                    cache=cache.stats() if cache is not None else dict(active=False,reason=reason),
                    numerical_values_modified=False,performance_evidence_is_a_scientific_gate=False)
                write(self.output/(observation_prefix(self.proof['execution'])+
                      '%s_%05d.json'%(kind,sequence)),record)
            except Exception:
                pass

    def pair(self,high,points,x,key,anchor,folder,standard,guard,packed,unpack,sweep,tensor):
        scalar=getattr(sweep,'__globals__',{}).get('actual_tile')
        identity=dict(group=key,anchor=anchor,folder=relative_hint(folder,self.output),
                      standard=relative_hint(standard,self.output),
                      original_actual_tile_retained=bool(scalar is not None))
        eligible=self.paired_eligible and scalar is not None
        if self.advanced is not None:
            supply_verified_material(self.output,folder,standard,key,anchor,self.grid,self.advanced)
        with self.scope('paired',high,identity,eligible):
            return self.original_pair(high,points,x,key,anchor,folder,standard,guard,packed,unpack,sweep,tensor)

    def sweep(self,original):
        # The original numerical_support has already compiled this exact scalar
        # evaluator and sweep in the actual frozen runtime. Keep actual_tile
        # itself unchanged for paired_group's explicit __globals__ lookup.
        scalar=getattr(original,'__globals__',{}).get('actual_tile')
        eligible=False
        try:
            numeric=sys.modules.get(Path(NUMERIC[0]).stem)
            eligible=(numeric is not None and module_ref(numeric)==NUMERIC and
                sha256(body(numeric.numerical_support).encode()).hexdigest()==NUMERIC_BODY_SHA256 and
                original.__name__=='shells' and
                original.__code__.co_filename==str(numeric.HERE)+'::physical_source_group' and
                scalar is not None and scalar.__name__=='evaluate' and
                scalar.__code__.co_filename==str(numeric.HERE)+'::actual_tile')
        except (AttributeError,OSError,TypeError,ValueError):
            pass
        if not eligible:
            return original

        def cached(rule,states,identity,checkpoint,guard):
            details=dict(group=identity,checkpoint=relative_hint(checkpoint,output),
                         original_actual_tile_retained=True)
            with cache_scope('scalar',rule,details,True):
                return original_sweep(rule,states,identity,checkpoint,guard)

        namespace=dict(original.__globals__,original_sweep=original,cache_scope=self.scope,
                       output=self.output,relative_hint=relative_hint)
        result=FunctionType(cached.__code__,namespace,'shells',cached.__defaults__,cached.__closure__)
        check(result.__globals__['actual_tile'] is scalar,'Changed original scalar evaluator object')
        return result


def adapted_candidate(calls):
    base=delegate.SavedCandidate
    original=base.translate
    check(sha256(body(original).encode()).hexdigest()==TRANSLATE_BODY_SHA256,
          'Different exact numerical source translation')
    class CachedCandidate(base):
        def translate(self,source):
            transformed=original(self,source)
            check(transformed.count(SEARCH_FROM)==transformed.count(PAIR_FROM)==1,
                  'Different existing search call boundary')
            changed=transformed.replace(SEARCH_FROM,SEARCH_TO).replace(PAIR_FROM,PAIR_TO)
            check(changed.replace(PAIR_TO,PAIR_FROM).replace(SEARCH_TO,SEARCH_FROM)==transformed,
                  'Nonlocal numerical search change')
            return changed
        def spline_sweep(self,sweep):
            return calls.sweep(sweep)
        def spline_paired(self,*args,**kwargs):
            return calls.pair(*args,**kwargs)
    return CachedCandidate


def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    r,p=registered(ref)
    check((a.minutes,a.tile_rings,a.kernel_cache_mib)==(270.,4,0.),
          'Different original numerical runtime settings')
    jobref,task=actual_job(ref,r)
    master=master_job(ref,r,task)
    actual=execution()
    proof=dict(schema=SCHEMA+'/execution',entry=self_ref(),request=ref,execution=actual,
        job=jobref,task=task,workflow_request=master,numerical_entry=DELEGATE,
        numerical_request=r['numerical_request'],delegate_reader=READER,
        received=p['received'],parent_reader=p['parent_reader'],parent_reader_request=p['parent_reader_request'],
        paired_helper=PAIRED,numerical_support=NUMERIC,coefficient_helper=COEFFICIENTS,scope=SCOPE,
        original_scalar_and_accumulator_unchanged=True,numerical_owner_unchanged=True)
    a.out.mkdir(parents=True,exist_ok=True)
    write(a.out/proof_name(actual),proof,immutable=True)
    calls=Calls(a.out,proof,delegate.module(PAIRED))
    calls.advanced=r.get('advanced_pair')
    calls.grid=a.grid_dir
    candidate=adapted_candidate(calls)
    method=delegate.run
    namespace=dict(method.__globals__,SavedCandidate=candidate)
    call=FunctionType(method.__code__,namespace,method.__name__,method.__defaults__,method.__closure__)
    child=copy(a)
    child.plan=BASE/r['numerical_request'][0]
    child.plan_sha256=r['numerical_request'][1]
    with numerical_job_binding(ref,r),retained_sources(a,r):
        return call(child)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=parser.parse_args()
    try:
        raise SystemExit(run(a))
    except Exception as error:
        write(a.out/delegate.STOP,dict(type=type(error).__name__,error=str(error),
            trace=traceback.format_exc(),actual_wrapper=self_ref(),numerical_entry=DELEGATE))
        raise
