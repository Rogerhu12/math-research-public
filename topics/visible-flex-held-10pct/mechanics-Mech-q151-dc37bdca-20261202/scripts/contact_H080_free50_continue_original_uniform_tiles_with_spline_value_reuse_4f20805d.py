"""Reuse original spline coefficients only during the original free50 uniform scalar sweep.

This wrapper keeps the 770647 numerical producer, radius epoch, saved models,
directions, ordinary potential differences and all scientific checks unchanged.
Its actual job and optional cache observations have separate explicit evidence.
"""
import argparse
from contextlib import contextmanager
from copy import copy
from hashlib import sha256
import inspect
import json
import os
from pathlib import Path, PurePosixPath
import re
import sys
from types import MethodType
from unittest.mock import patch

import contact_H080_free50_continue_the_saved_radius_search_with_the_measured_K32_reference_4f20805d as delegate
import reuse_original_H040_shoulder_spline_coefficients_in_the_existing_scalar_traversal_4f20805d as coefficients

HERE=Path(__file__).resolve()
BASE=delegate.BASE
SCHEMA='q151-H080-free50-original-uniform-spline-cache-v1'
DELEGATE=['scripts/contact_H080_free50_continue_the_saved_radius_search_with_the_measured_K32_reference_4f20805d.py',
          '770647ac97c5eef7782bac9998d6d6fe32aeeca657c2d108d541c9a141d18c1e']
READER=['scripts/read_H080_free50_saved_radius_search_and_measured_K32_reference_4f20805d.py',
        'ed4cd18ff3070a11979f1fb59384ab3acf78e7c739883244d1ee51be7bac323c']
BASE_REQUEST=['parameters/contact_H080_free50_continue_58_accepted_steps_and_2067_trial_tiles_4f20805d.json',
              'e3017cc917f467a50eecd752ccd6f2ce3a1553edcbfde6ba557df77c2ba17597']
COEFFICIENTS=['scripts/reuse_original_H040_shoulder_spline_coefficients_in_the_existing_scalar_traversal_4f20805d.py',
              '07d0593563780e9ccbc213a4eb0d1e5e71724adf78c124a2c12c891fa20a7e64']
PHYSICAL=delegate.PHYSICAL
ACCUMULATOR=['scripts/contact_H040_soft_free_actual_4096_source_8192_partial_4f20805d.py',
             '800cce448e0590644166c9ee758ce953cb2e4b9105f409ce02b7cac0e4516a8f']
STREAM=['scripts/contact_parent_stream_rule_4f20805d.py',
        '20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e']
RADIAL_BODY='c9f8d71627e3ef2b45fcc60056aef72c851528b5359965de98adecaf9ec5882e'
ACCUMULATOR_BODY='a0e9209cb653fd1bd2a67dd9d50405b468e97027533b5487fd13526c54c9bfa0'
FOLDER='H080_free50_original_uniform_spline_cache'
SCOPE='The original resumable uniform scalar evaluate installed by 6cc2 radial and 800c accumulator'
ROLE='770647 owns the unchanged numerical and radius policy; this wrapper records only actual execution and original spline-value reuse.'
check=delegate.check


def entry():
    return [HERE.relative_to(BASE).as_posix(),delegate.digest(HERE)]


def module_ref(module):
    path=Path(module.__file__).resolve()
    return [path.relative_to(BASE).as_posix(),delegate.digest(path)]


def body(function):
    return inspect.getsource(function).rstrip()+'\n'


def encoded(value):
    return (json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()


def write(path,value,immutable=False):
    data=encoded(value)
    check(len(data)<100000,'Oversize execution-layer JSON')
    path.parent.mkdir(parents=True,exist_ok=True)
    if immutable and path.is_file():
        check(path.read_bytes()==data,'Changed actual execution evidence')
        return
    temp=path.with_name(path.name+'.partial')
    try:
        temp.write_bytes(data)
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def execution():
    value=dict(run_id=int(os.environ['GITHUB_RUN_ID']),run_attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),
               source_commit=os.environ['GITHUB_SHA'],case=os.environ['CASE'])
    check(value['run_id']>0 and value['run_attempt']==1,
          'The unchanged free50 archive contract requires its original first attempt')
    return value


def key(actual):
    return '%d_%d'%(actual['run_id'],actual['run_attempt'])


def proof_name(actual):
    return FOLDER+'/executions/'+key(actual)+'.json'


def observation_prefix(actual):
    return FOLDER+'/observations/'+key(actual)+'/'


def expected_job(ref,r):
    return dict(name=r['case'],script=HERE.name,args=[
        '--plan','{task}/'+ref[0],'--plan-sha256',ref[1],
        '--cache','{cache}','--grid-dir','{grid}','--out','{out}',
        '--tile-rings','4','--minutes','270'])


def actual_job(ref,r):
    path=Path(ref[0]).with_name(Path(ref[0]).stem+'_job.json')
    data=(BASE/path).read_bytes()
    task=json.loads(data)
    check(task==expected_job(ref,r),'Different actual cache-wrapper job or numerical CLI')
    return [path.as_posix(),sha256(data).hexdigest()],task


def registered(ref):
    r=delegate.signed(ref)
    check(r['schema']==SCHEMA and r['entry']==entry() and r['delegate_worker']==DELEGATE and
          r['delegate_reader']==READER and r['base_numerical_request']==BASE_REQUEST and
          r['physical_source']==PHYSICAL and r['accumulator']==ACCUMULATOR and
          r['coefficient_helper']==COEFFICIENTS and r['scope']==SCOPE and
          module_ref(delegate)==DELEGATE and module_ref(coefficients)==COEFFICIENTS,
          'Different original uniform-cache execution source')
    for source in (READER,PHYSICAL,ACCUMULATOR,STREAM):
        delegate.local(source)
    check(isinstance(r['numerical_request'],list) and len(r['numerical_request'])==2,
          'Bind the complete actual numerical continuation request')
    p=delegate.signed(r['numerical_request'])
    baseline=delegate.signed(BASE_REQUEST)
    check(delegate.original.stable_plan(p)==delegate.original.stable_plan(baseline) and
          p['entry']==DELEGATE and p['schema']==delegate.OUTER_SCHEMA,
          'Changed numerical source, model, radius policy or physical settings')
    check(isinstance(r['case'],str) and re.fullmatch('[A-Za-z0-9][A-Za-z0-9_-]{0,79}',r['case']),
          'Invalid actual execution case')
    return r,p


@contextmanager
def numerical_job_binding(ref,r,p):
    """Bind the real current and immediate predecessor jobs while preserving numeric owners."""
    original=delegate.job_registration
    jobref,task=actual_job(ref,r)
    rows=[(r['numerical_request'],(jobref,task))]
    previous=delegate.signed(p['received'])
    evidence=previous.get('spline_value_reuse_execution')
    if evidence is not None:
        stored=evidence['stored']
        before_ref=stored['request']
        before=delegate.signed(before_ref)
        check(before['schema']==SCHEMA and before['entry']==entry() and
              before['delegate_worker']==DELEGATE and before['delegate_reader']==READER and
              before['scope']==SCOPE and
              before['numerical_request']==p['previous_outer_request']==previous['producer_request'] and
              previous['producer']==DELEGATE and stored['entry']==entry() and
              stored['numerical_request']==before['numerical_request'] and
              stored['numerical_entry']==DELEGATE,
              'Different inherited cache wrapper or numerical parent')
        oldjob,oldtask=actual_job(before_ref,before)
        check(stored['job']==oldjob==previous['producer_job'] and stored['task']==oldtask and
              stored['execution']['run_id']==previous['archive']['run_id'] and
              stored['execution']['source_commit']==previous['archive']['source_commit'] and
              stored['execution']['case']==oldtask['name'],
              'Different actual previous cache-wrapper execution')
        check(before['numerical_request']!=r['numerical_request'],'Repeated current and previous numerical request')
        rows.append((before['numerical_request'],(oldjob,oldtask)))
    def bound(wanted):
        for numeric,result in rows:
            if wanted==numeric:
                return result
        return original(wanted)
    with patch.object(delegate,'job_registration',bound):
        yield jobref,task


def workflow(ref,r,task):
    check((Path(os.environ['GITHUB_WORKSPACE'])/os.environ['TASK']).resolve()==BASE and os.environ['CASE']==r['case'],
          'Different actual task or case')
    name=os.environ.get('REQUEST','extension_jobs_4f20805d.json')
    check(Path(name).name==name and name.endswith('.json'),'Different actual workflow-request name')
    path=BASE/'parameters'/name
    data=path.read_bytes()
    check([row for row in json.loads(data)['jobs'] if row['name']==r['case']]==[task],
          'The wrapper is not the unique actual job')
    return [path.relative_to(BASE).as_posix(),len(data),sha256(data).hexdigest()]


def inventory(archive):
    members=[]
    for name in sorted(n for n in archive.namelist() if n.startswith(FOLDER+'/') and n.endswith('.json')):
        path=PurePosixPath(name)
        check(not path.is_absolute() and '..' not in path.parts and path.as_posix()==name and
              path.suffix=='.json','Invalid retained optional-cache member')
        data=archive.read(name)
        check(len(data)<100000,'Oversize retained cache observation')
        members.append([name,len(data),sha256(data).hexdigest()])
    return members


def inventory_summary(members):
    return dict(count=len(members),bytes=sum(row[1] for row in members),
                references_sha256=sha256(encoded(members)).hexdigest())


def carry_observations(z,folder,p,inner,root,previous,frozen,old_epoch,epoch,legacy):
    delegate.restore_epoch(z,folder,p,inner,root,previous,frozen,old_epoch,epoch,legacy)
    refs=inventory(z)
    expected=previous.get('spline_value_reuse_inventory',inventory_summary([]))
    check(inventory_summary(refs)==expected,'Different inherited original-cache evidence')
    for name,size,digest in refs:
        data=z.read(name)
        path=folder/name
        if path.is_file():
            check(path.read_bytes()==data,'Changed restored execution-layer evidence')
        else:
            delegate.original.write_exact(path,data)


class UniformCalls:
    def __init__(self,out,proof):
        self.out,self.proof=out,proof
        self.count=0

    def wrap_radial(self,radial):
        try:
            eligible=(Path(radial.__globals__['__file__']).resolve()==delegate.local(PHYSICAL) and
                      sha256(body(radial).encode()).hexdigest()==RADIAL_BODY)
        except (AttributeError,KeyError,OSError,TypeError,ValueError):
            eligible=False

        def prepare(folder,ctrl,x,d,rule,origin):
            result=radial(folder,ctrl,x,d,rule,origin)
            if not eligible:
                return result
            stream=rule.stream
            current=stream.evaluate
            function=getattr(current,'__func__',None)
            try:
                scalar=sys.modules.get(Path(ACCUMULATOR[0]).stem)
                matched=(scalar is not None and module_ref(scalar)==ACCUMULATOR and
                         sha256(body(scalar.accumulator).encode()).hexdigest()==ACCUMULATOR_BODY and
                         function is not None and getattr(current,'__self__',None) is stream and
                         function.__name__=='evaluate' and
                         function.__code__.co_filename==str(radial.__globals__['HERE'])+':independent_scalar' and
                         callable(function.__globals__.get('begin')) and
                         callable(function.__globals__.get('write')))
            except (AttributeError,KeyError,OSError,TypeError,ValueError):
                matched=False
            if not matched:
                return result
            calls=self

            def evaluate(this,value):
                calls.count+=1
                sequence=calls.count
                cache=None
                geometry=None
                old_rep=None
                reason=None
                outcome='raised'
                failure=None
                try:
                    try:
                        found,reason=coefficients.coefficient_cache(this)
                        if found is not None:
                            geometry,cache=found
                            old_rep=geometry.rep
                            geometry.rep=cache
                    except (AttributeError,OSError,TypeError,ValueError) as error:
                        if geometry is not None and old_rep is not None:
                            geometry.rep=old_rep
                        cache=None
                        reason=type(error).__name__+': '+str(error)
                    answer=function(this,value)
                    outcome='returned'
                    return answer
                except BaseException as error:
                    failure=type(error).__name__
                    raise
                finally:
                    if geometry is not None and old_rep is not None:
                        geometry.rep=old_rep
                    # Only this actual scalar invocation uses the wrapper. The
                    # original compiled evaluator is restored before rectangles.
                    if this is stream and getattr(this.evaluate,'__func__',None) is evaluate:
                        this.evaluate=current
                    try:
                        name=observation_prefix(calls.proof['execution'])+'uniform_%05d.json'%sequence
                        ref=str(Path(folder).relative_to(calls.out))
                        record=dict(schema=SCHEMA+'/observation',entry=entry(),
                            request=calls.proof['request'],execution=calls.proof['execution'],
                            numerical_request=calls.proof['numerical_request'],numerical_entry=DELEGATE,
                            scope=SCOPE,sequence=sequence,material_folder=ref,
                            x=radial.__globals__['raw'](value),source_rule=stream.rule,
                            scalar_source=STREAM,accumulator=ACCUMULATOR,physical_source=PHYSICAL,
                            coefficient_helper=COEFFICIENTS,outcome=outcome,exception_type=failure,
                            cache=cache.stats() if cache is not None else dict(active=False,reason=reason),
                            paired_work_Nmm=None,ordinary_potential_difference_unchanged=True,
                            performance_evidence_is_a_scientific_gate=False)
                        write(calls.out/name,record)
                    except Exception:
                        pass

            stream.evaluate=MethodType(evaluate,stream)
            return result
        return prepare

    def radius_factory(self,fn,epoch):
        original_factory=delegate.radius_corrector(fn,epoch)
        def bind(original,search):
            corrected=original_factory(original,search)
            radial=corrected.__globals__.get('radial')
            if not callable(radial):
                return corrected
            return delegate.cloned(corrected,radial=self.wrap_radial(radial))
        return bind


def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    r,p=registered(ref)
    check((a.minutes,a.tile_rings,a.kernel_cache_mib)==(270.,4,0.),
          'Different original runtime controls')
    jobref,task=actual_job(ref,r)
    actual=execution()
    master=workflow(ref,r,task)
    proof=dict(schema=SCHEMA+'/execution',entry=entry(),request=ref,execution=actual,
        job=jobref,task=task,workflow_request=master,numerical_entry=DELEGATE,
        numerical_request=r['numerical_request'],delegate_reader=READER,
        received=p['received'],physical_archive=p['archive'],previous_outer_request=p['previous_outer_request'],
        physical_source=PHYSICAL,accumulator=ACCUMULATOR,scalar_source=STREAM,
        coefficient_helper=COEFFICIENTS,scope=SCOPE,numerical_producer_role=ROLE,
        original_scalar_and_accumulation_unchanged=True,paired_work_Nmm=None,
        numerical_owner_unchanged=True,scientific_acceptance_changed=False)
    a.out.mkdir(parents=True,exist_ok=True)
    write(a.out/proof_name(actual),proof,immutable=True)
    calls=UniformCalls(a.out,proof)
    child=copy(a)
    child.plan=BASE/r['numerical_request'][0]
    child.plan_sha256=r['numerical_request'][1]
    with numerical_job_binding(ref,r,p):
        call=delegate.cloned(delegate.run,radius_corrector=calls.radius_factory,restore_epoch=carry_observations)
        return call(child)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=parser.parse_args()
    try:
        run(args)
    except Exception as error:
        import traceback
        write(args.out/'H080_free50_spline_cache_execution_stop.json',
              dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-6000:]))
        raise
