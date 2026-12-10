"""Read original H020 scientific work and the separately registered spline-cache execution.

The old complete scientific readback is retained. Only its actual-job script
binding and execution-layer evidence are adapted for the real outer producer.
Optional cache observations do not decide scientific acceptance.
"""
import argparse
from contextlib import contextmanager
from hashlib import sha256
import inspect
import json
from pathlib import Path, PurePosixPath
import re
from types import FunctionType
from unittest.mock import patch

import contact_H020_continue_both_physical_trials_with_the_recovered_original_K36_reference_4f20805d as wrapper
import read_H020_soft_free295_total_secants_after_verified_native_restore_4f20805d as original

HERE=Path(__file__).resolve()
BASE=wrapper.BASE
ENTRY=["scripts/contact_H020_continue_both_physical_trials_with_the_recovered_original_K36_reference_4f20805d.py","ab1f5eb8df12d704c926e33ea969343e7ca5fef0216546878b6c27dc07ab52bb"]
READER=wrapper.READER
PREVIOUS=['scripts/read_H020_soft_free295_saved_candidates_and_live_decision_gradients_4f20805d.py',
          '2eabcb539fdf2ecced73210e0e234046c79e945548d7bafb9407d4b0117ab94c']
BASE_READER=['scripts/read_H020_soft_free295_minimum_work_groups_with_exact_six_step_history_4f20805d.py',
             'a9b5da561f2cf395dacaa2cf5856de401ca8c6fef35d93440bb863f6597dd9cf']
SCHEMA='q151-H020-full-shifted-direction-readback-v1'
ROLE='The original 0aed numeric entry owns the model, candidates and source audits; the execution wrapper is registered separately.'
BOUND_SHA='78a450a19c8a373eab5055bbf6dc2509f5717a0569155c0f2fcee6a2e0911f0f'
BASE_RUN_SHA='889e7424c84a0b87538958ed20bc776b7bfd9f4f52c479240a2d1b291f1264c8'
OLD_RUN_SHA='9a4c431516ddf7a33fb5e5a5ec8749aafc046ffb54068b5958e31420c2ffe684'
CURRENT_RUN_SHA='794c06fba3f793c91bacf94fd51c97db62d1f9f95c482971ecd9b77b7eefc85e'
adapter=original.adapter
check=adapter.check


def self_ref():
    return [HERE.relative_to(BASE).as_posix(),adapter.digest(HERE)]


def checked_source(function,expected):
    text=inspect.getsource(function).rstrip()+'\n'
    check(sha256(text.encode()).hexdigest()==expected,'Different signed reader function')
    return text


def single(text,before,after):
    check(text.count(before)==1,'Different exact original readback boundary')
    result=text.replace(before,after)
    check(result.replace(after,before)==text,'Nonlocal original readback change')
    return result


def registration(ref):
    q=adapter.signed(ref)
    check(q['schema']==SCHEMA and q['entry']==self_ref() and
          q['execution_wrapper']==ENTRY and q['delegate_reader']==READER and
          q['producer']==wrapper.DELEGATE and q['numerical_producer_role']==ROLE and
          wrapper.module_ref(wrapper)==ENTRY and wrapper.module_ref(original)==READER and
          wrapper.module_ref(original.original)==PREVIOUS and
          wrapper.module_ref(original.original.previous_reader)==BASE_READER,
          'Different actual wrapper or original scientific readback source')
    r,p=wrapper.registered(q['execution_plan'])
    jobref,task=wrapper.actual_job(q['execution_plan'],r)
    check(q['physical_request']==r['numerical_request'] and q['physical_job']==jobref and
          q['original_reader']==p['inner_reader'],'Different numerical plan or actual wrapper job')
    return q,r,p,jobref,task


def attempt(arc,case):
    prefix='q151-extension-%d-'%arc['run_id']
    suffix='-'+case
    name=arc['archive_name']
    check(name.startswith(prefix) and name.endswith(suffix),'Different real archive name')
    value=name[len(prefix):-len(suffix)]
    check(value.isdigit() and int(value)>0 and str(int(value))==value,'Different real run attempt')
    return int(value)


def safe_reference(row):
    check(isinstance(row,list) and len(row)==3 and isinstance(row[0],str) and
          not PurePosixPath(row[0]).is_absolute() and '..' not in PurePosixPath(row[0]).parts and
          type(row[1]) is int and 0<row[1]<100000 and isinstance(row[2],str) and
          re.fullmatch('[0-9a-f]{64}',row[2]) is not None,'Invalid whole execution reference')


def observations(book,proof):
    prefix=wrapper.observation_prefix(proof['execution'])
    names=sorted(name for name in book.names if name.startswith(prefix) and name.endswith('.json'))
    groups={kind:dict(records=0,active_records=0,inactive_records=0,
                     hits=0,misses=0,evicted_radial_slices=0,bypassed=0)
            for kind in ('paired','scalar')}
    failures=0
    signature=sha256()
    sources=[]
    for name in names:
        try:
            value,item=book.doc(name)
            safe_reference(item)
            check(re.fullmatch(re.escape(prefix)+r'(paired|scalar)_[0-9]{5,}\.json',name) is not None,
                  'Different optional cache observation name')
            kind=value['kind']
            check(value['schema']==wrapper.SCHEMA+'/observation' and kind in groups and
                  value['execution']==proof['execution'] and value['wrapper']==ENTRY and
                  value['request']==proof['request'] and value['numerical_entry']==wrapper.DELEGATE and
                  value['numerical_request']==proof['numerical_request'] and
                  value['paired_helper']==wrapper.PAIRED and value['numerical_support']==wrapper.NUMERIC and
                  value['coefficient_helper']==wrapper.COEFFICIENTS and value['scope']==wrapper.SCOPE and
                  value['numerical_values_modified'] is False and
                  value['performance_evidence_is_a_scientific_gate'] is False,
                  'Different optional cache observation provenance')
            cache=value['cache']
            check(type(cache['active']) is bool,'Different optional cache activity flag')
            row=groups[kind]
            row['records']+=1
            row['active_records' if cache['active'] else 'inactive_records']+=1
            if cache['active']:
                for key in ('hits','misses','evicted_radial_slices','bypassed'):
                    count=cache[key]
                    check(type(count) is int and count>=0,'Different optional cache count')
                    row[key]+=count
            signature.update(wrapper.encoded(item))
            sources.append(item)
        except Exception:
            failures+=1
    return dict(available=failures==0,source_count=len(names),verified_count=len(sources),
                invalid_or_unreadable_count=failures,verified_source_reference_sha256=signature.hexdigest(),
                groups=groups,observation_root=prefix,
                source_references_available_in_actual_archive=True,
                performance_is_not_a_scientific_gate=True,
                wall_clock_speedup_measured=False,new_integrations=0,new_equilibria=0)


def audit_advanced_material(book,r):
    name=wrapper.ADVANCED
    if name not in book.names:return None
    data,ref=book.doc(name)
    safe_reference(ref)
    selected=r['advanced_pair']
    t=wrapper.delegate.signed(selected['restore'])
    a=wrapper.delegate.signed(selected['actual'])
    check(data==dict(material=selected,member=t['work'],cursor=t['done'],accepted_prefix=14,
               new_decisions=0,new_material_integrals=0,restored_prefix=1540) and
          t['archive']==a['archive'] and a['archive_read_complete'] is True and
          a['actual_material']['actual_work']==t['work'] and a['actual_material']['actual_cursor']==t['done']
          and not t['optimizer_decision_present'] and not t['approved_for_acceptance'],
          'Different independently advanced material point pair')
    return dict(source=ref,advance=data)


def archive_execution(book,q,p,r,jobref,task):
    arc=q['archive']
    actual=dict(run_id=arc['run_id'],run_attempt=attempt(arc,task['name']),
                source_commit=arc['source_commit'],case=task['name'])
    name=wrapper.proof_name(actual)
    if name not in book.names:
        check(adapter.ORIGIN not in book.names,
              'Numerical origin exists without its real execution-wrapper evidence')
        return dict(available=False,stage='stopped before execution-wrapper evidence',
                    entry=ENTRY,request=q['execution_plan'],execution=actual,
                    numerical_entry=wrapper.DELEGATE,numerical_request=q['physical_request'],
                    numerical_producer_role=ROLE,observations=None)
    value,item=book.doc(name)
    safe_reference(item)
    master=value['workflow_request']
    safe_reference(master)
    check(Path(master[0]).parent.as_posix()=='parameters' and Path(master[0]).suffix=='.json',
          'Different actual workflow-request reference')
    expected=dict(schema=wrapper.SCHEMA+'/execution',entry=ENTRY,request=q['execution_plan'],
        execution=actual,job=jobref,task=task,workflow_request=master,
        numerical_entry=wrapper.DELEGATE,numerical_request=q['physical_request'],
        delegate_reader=READER,received=p['received'],parent_reader=p['parent_reader'],
        parent_reader_request=p['parent_reader_request'],paired_helper=wrapper.PAIRED,
        numerical_support=wrapper.NUMERIC,coefficient_helper=wrapper.COEFFICIENTS,scope=wrapper.SCOPE,
        original_scalar_and_accumulator_unchanged=True,numerical_owner_unchanged=True)
    check(value==expected,'Different real cache wrapper, delegate, CLI or received field')
    native={}
    for source in (wrapper.NATIVE,wrapper.TRANSFER):
        if source not in book.names:
            native[source]=None
            continue
        v,ref=book.doc(source)
        safe_reference(ref)
        t=wrapper.transfer_request(r)
        if source==wrapper.NATIVE:
            expected=wrapper.delegate.module(wrapper.INSTALL)
            check(v['request']==t and v['placements']==[dict(archive_id=x['archive_id'],
                  sha256=x['archive_sha256'],bytes=x['archive_bytes'],target=expected.PATHS.get(x['archive_id']))
                  for x in expected.FIXED.values()],'Different K36 original archive placements')
        else:
            check(v['input']==t['frame'] and v['source']['helper']==wrapper.REJOIN and
                  v['earlier_equilibrium_repeated'] is False and v['original_zip_available'] is False,
                  'Different physical operator inputs')
            if v.get('contract_matches'):
                expected=wrapper.delegate.module(wrapper.REJOIN)
                current=expected.doc('appended')['model_contract']
                check(v['raw_1931']==v['expected_1931']=={k:current[k] for k in ('A','W','H0')} and
                      v['raw_1859']==wrapper.delegate.signed(t['frame']['report'])['terminal_raw'],
                      'Different restored raw operator')
        native[source]=ref
    return dict(available=True,source=item,stored=value,numerical_producer_role=ROLE,
                original_transfer_records=native,advanced_pair=audit_advanced_material(book,r),
                actual_outer_job_verified=True,original_scientific_reader_retained=READER,
                observations=observations(book,value))


def adapted_body(source):
    # This body has already received the original direction audit from 2eab.
    before="            book = c['legacy'].prior.Members(z)"
    after=before+"\n            cache_evidence=cache_archive(book,q,p)\n            proof['execution_wrapper']=cache_evidence\n            proof['numerical_producer_role']=CACHE_ROLE"
    source=single(source,before,after)
    before="            if adapter.ORIGIN not in book.names:"
    after="            partial['execution_wrapper']=cache_evidence\n            partial['numerical_producer_role']=CACHE_ROLE\n"+before
    source=single(source,before,after)
    before="        core.write_receipt(a.out, out, c['legacy'])"
    after="        out['execution_wrapper']=cache_evidence\n        out['numerical_producer_role']=CACHE_ROLE\n"+before
    return single(source,before,after)


@contextmanager
def original_readback_bridge(q,r,p,jobref,task):
    historical=original.original
    base=historical.previous_reader
    checked_source(base.run,BASE_RUN_SHA)
    checked_source(original.run,CURRENT_RUN_SHA)
    original_bound=base.bound
    bound_source=checked_source(original_bound,BOUND_SHA)
    before="manifest['script_sha256'] == q['producer'][1]"
    after="manifest['script_sha256'] == q['execution_wrapper'][1]"
    bound_source=single(bound_source,before,after)
    bound_scope=dict(original_bound.__globals__)
    exec(compile(bound_source,str(HERE)+'::actual_wrapper_manifest','exec'),bound_scope)
    original_run=historical.run
    run_source=checked_source(original_run,OLD_RUN_SHA)
    before='        scope.update(bound=bound, direction_finish=finish)'
    after="        body=cache_reader_body(body)\n        scope.update(bound=bound,direction_finish=finish,cache_archive=cache_archive,CACHE_ROLE=CACHE_ROLE)"
    run_source=single(run_source,before,after)
    def audit(book,registered_q,registered_p):
        check(registered_q==q and registered_p==p,'Different registered scientific readback')
        return archive_execution(book,q,p,r,jobref,task)
    scope=dict(original_run.__globals__,cache_reader_body=adapted_body,cache_archive=audit,CACHE_ROLE=ROLE)
    exec(compile(run_source,str(HERE)+'::original_science_and_actual_cache_execution','exec'),scope)
    with patch.object(base,'bound',bound_scope['bound']),patch.object(historical,'run',scope['run']):
        yield


def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    q,r,p,jobref,task=registration(ref)
    with wrapper.numerical_job_binding(q['execution_plan'],r), \
            original_readback_bridge(q,r,p,jobref,task),patch.object(original,'HERE',HERE):
        return original.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
