"""Read unchanged free50 fields and the separate original-uniform spline-cache execution."""
import argparse
from hashlib import sha256
import inspect
from pathlib import Path, PurePosixPath
import re
from unittest.mock import patch

import contact_H080_free50_continue_original_uniform_tiles_with_spline_value_reuse_4f20805d as wrapper
import read_H080_free50_saved_radius_search_and_measured_K32_reference_4f20805d as original

HERE=Path(__file__).resolve()
BASE=wrapper.BASE
ENTRY=['scripts/contact_H080_free50_continue_original_uniform_tiles_with_spline_value_reuse_4f20805d.py',
       'b05d2e931656533071c38332f04a08ae57b4bfb0ec3e3b635b4b7c52b5214ef3']
READER=wrapper.READER
RECENT=original.READER
READ_CASE_SHA='d7c928d387351baf07df023a20f0567a1088fdeb2669a2e04c2550dc8b609d6f'
check=wrapper.check


def entry():
    return [HERE.relative_to(BASE).as_posix(),wrapper.delegate.digest(HERE)]


def reference(item):
    check(isinstance(item,list) and len(item)==3 and isinstance(item[0],str) and
          not PurePosixPath(item[0]).is_absolute() and '..' not in PurePosixPath(item[0]).parts and
          type(item[1]) is int and 0<item[1]<100000 and
          isinstance(item[2],str) and re.fullmatch('[0-9a-f]{64}',item[2]),
          'Invalid whole execution-layer reference')


def registered(ref):
    p=wrapper.delegate.signed(ref)
    check(p['entry']==entry() and p['execution_wrapper']==ENTRY and
          p['delegate_reader']==READER and p['numerical_producer_role']==wrapper.ROLE and
          p['producer']==wrapper.DELEGATE and p['original_recent_reader']==RECENT and
          wrapper.module_ref(wrapper)==ENTRY and wrapper.module_ref(original)==READER and
          wrapper.module_ref(original.original)==RECENT,
          'Different execution wrapper or original scientific reader')
    r,q=wrapper.registered(p['execution_plan'])
    jobref,task=wrapper.actual_job(p['execution_plan'],r)
    check(p['producer_request']==r['numerical_request'] and p['producer_job']==jobref,
          'Different numeric request or actual execution job')
    return p,r,q,jobref,task


def observations(b,proof):
    prefix=wrapper.observation_prefix(proof['execution'])
    names=sorted(n for n in b.names if n.startswith(prefix) and n.endswith('.json'))
    counts=dict(records=0,active=0,inactive=0,hits=0,misses=0,bypassed=0,
                evicted_radial_slices=0,original_miss_time_ns=0,lookup_time_ns=0)
    errors=0
    for name in names:
        try:
            row,item=b.doc(name)
            reference(item)
            check(re.fullmatch(re.escape(prefix)+r'uniform_[0-9]{5,}\.json',name) is not None and
                  row['schema']==wrapper.SCHEMA+'/observation' and row['entry']==ENTRY and
                  row['request']==proof['request'] and row['execution']==proof['execution'] and
                  row['numerical_request']==proof['numerical_request'] and row['numerical_entry']==wrapper.DELEGATE and
                  row['physical_source']==wrapper.PHYSICAL and row['accumulator']==wrapper.ACCUMULATOR and
                  row['scalar_source']==wrapper.STREAM and row['coefficient_helper']==wrapper.COEFFICIENTS and
                  row['scope']==wrapper.SCOPE and row['paired_work_Nmm'] is None and
                  row['ordinary_potential_difference_unchanged'] is True and
                  row['performance_evidence_is_a_scientific_gate'] is False,
                  'Different optional scalar-cache observation')
            cache=row['cache']
            check(type(cache['active']) is bool,'Different optional activity flag')
            values={}
            if cache['active']:
                for key in ('hits','misses','bypassed','evicted_radial_slices',
                            'original_miss_time_ns','lookup_time_ns'):
                    value=cache[key]
                    check(type(value) is int and value>=0,'Different optional cache counter')
                    values[key]=value
            counts['records']+=1
            counts['active' if cache['active'] else 'inactive']+=1
            for key,value in values.items():
                counts[key]+=value
        except Exception:
            errors+=1
    return dict(available=errors==0,source_count=len(names),invalid_or_unreadable_count=errors,
                totals=counts,observation_root=prefix,performance_is_not_a_scientific_gate=True,
                wall_clock_speedup_measured=False,paired_work_Nmm=None)


def audit_archive(b,z,p,q,r,jobref,task):
    arc=p['archive']
    actual=dict(run_id=arc['run_id'],run_attempt=1,source_commit=arc['source_commit'],case=task['name'])
    check(arc['archive_name']=='q151-extension-%d-1-%s'%(arc['run_id'],task['name']),
          'Different actual original-contract archive')
    name=wrapper.proof_name(actual)
    proof,item=b.doc(name)
    reference(item)
    master=proof['workflow_request']
    reference(master)
    check(PurePosixPath(master[0]).parent.as_posix()=='parameters' and
          PurePosixPath(master[0]).suffix=='.json','Different workflow-request source')
    expected=dict(schema=wrapper.SCHEMA+'/execution',entry=ENTRY,request=p['execution_plan'],execution=actual,
        job=jobref,task=task,workflow_request=master,numerical_entry=wrapper.DELEGATE,
        numerical_request=p['producer_request'],delegate_reader=READER,
        received=q['received'],physical_archive=q['archive'],previous_outer_request=q['previous_outer_request'],
        physical_source=wrapper.PHYSICAL,accumulator=wrapper.ACCUMULATOR,scalar_source=wrapper.STREAM,
        coefficient_helper=wrapper.COEFFICIENTS,scope=wrapper.SCOPE,numerical_producer_role=wrapper.ROLE,
        original_scalar_and_accumulation_unchanged=True,paired_work_Nmm=None,
        numerical_owner_unchanged=True,scientific_acceptance_changed=False)
    check(proof==expected,'Different real original-uniform wrapper execution')
    refs=wrapper.inventory(z)
    prefix=wrapper.observation_prefix(actual)
    inherited=[row for row in refs if row[0]!=name and not row[0].startswith(prefix)]
    previous=wrapper.delegate.signed(q['received'])
    check(wrapper.inventory_summary(inherited)==previous.get('spline_value_reuse_inventory',
                                                            wrapper.inventory_summary([])),
          'Different retained complete cache-evidence bytes')
    evidence=dict(source=item,stored=proof,actual_outer_job_verified=True,
                  numerical_producer_role=wrapper.ROLE,original_scientific_reader=READER,
                  inherited_evidence_verified=True,observations=observations(b,proof))
    return evidence,wrapper.inventory_summary(refs)


def adapted_case(p,r,q,jobref,task):
    fn=original.original.read_case
    before=inspect.getsource(fn).rstrip()+'\n'
    check(sha256(before.encode()).hexdigest()==READ_CASE_SHA,'Different original complete free50 readback')
    edits=[
        ("            b = old.fields.prior.Members(z)",
         "            b = old.fields.prior.Members(z)\n            cache_execution,cache_inventory=cache_archive(b,z,p,q)"),
        ("            return out",
         "            out['spline_value_reuse_execution']=cache_execution\n            out['spline_value_reuse_inventory']=cache_inventory\n            out['numerical_producer_role']=CACHE_ROLE\n            return out")]
    body=before
    for old,new in edits:
        check(body.count(old)==1,'Different exact free50 reader boundary')
        body=body.replace(old,new)
    inverse=body
    for old,new in reversed(edits):
        check(inverse.count(new)==1,'Ambiguous optional cache readback boundary')
        inverse=inverse.replace(new,old)
    check(inverse==before,'Changed an original scientific readback function')
    def audit(b,z,actual_p,actual_q):
        check(actual_p==p and actual_q==q,'Different delegated free50 reader request')
        return audit_archive(b,z,p,q,r,jobref,task)
    scope=dict(fn.__globals__,cache_archive=audit,CACHE_ROLE=wrapper.ROLE)
    exec(compile(body,str(HERE)+'::original_science_and_uniform_cache_execution','exec'),scope)
    return scope['read_case']


def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p,r,q,jobref,task=registered(ref)
    read=adapted_case(p,r,q,jobref,task)
    with wrapper.numerical_job_binding(p['execution_plan'],r,q), \
            patch.object(original.original,'read_case',read),patch.object(original,'HERE',HERE):
        return original.run(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
