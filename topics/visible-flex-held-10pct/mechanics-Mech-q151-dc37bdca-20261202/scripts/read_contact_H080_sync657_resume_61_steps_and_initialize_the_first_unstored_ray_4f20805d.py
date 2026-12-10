"""Audit the one-time radius choice, same-ray steps and original radius feedback."""
import argparse
import math
import numpy as np
from hashlib import sha256
import inspect
import json
from pathlib import Path
import re

import read_H080_sync657_saved_positive32_with_verified_reduction_replay_4f20805d as original
import contact_H080_sync657_resume_61_steps_and_initialize_the_first_unstored_ray_4f20805d as execution

HERE = Path(__file__).resolve()
BASE = original.BASE
BRIDGE_SCHEMA = 'q151-read-H080-sync657-local-scale-and-same-ray-audit-v1'
OUTER = ["scripts/contact_H080_sync657_resume_61_steps_and_initialize_the_first_unstored_ray_4f20805d.py","57819f5c3f71f1fa09fa9201d304031d9c3d4d5d6822f9fa47f12a096c259afd"]
READER = execution.READER
ORIGINAL_RUN_SHA256 = 'c341d961af1f0521a9e772bdcc69119202203ade7928b2ccf2b35d110e457f82'
JOB_FROM = "    check(execution==[arc[k] for k in ('run_id','job_id','source_commit')] and\n          arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and\n          job['script']==Path(p['entry'][0]).name and job['name']==p['case'],\n          'Different actual physical job or archive identity')\n    required=['--plan','{task}/'+q['physical_plan'][0],'--plan-sha256',q['physical_plan'][1],\n        '--cache','{cache}','--grid-dir','{grid}','--out','{out}','--tile-rings','4',\n        '--minutes','270','--kernel-cache-mib','0']\n    args=job['args']\n    check(args==required or (args[:len(required)]==required and len(args)==len(required)+4 and\n          args[len(required)]=='--resume' and args[len(required)+2]=='--resume-sha256'),\n          'Different original physical CLI')\n"
JOB_TO = '    verify_actual_wrapper_job(q,p,job,execution,arc)\n'
ARCHIVE_FROM = '        bank=Archive(z)\n'
ARCHIVE_TO = ('        bank=Archive(z)\n'
              '        wrapper_audit=verify_wrapper_archive(bank,q,p,job,binding)\n'
              '        cache_observation=optional_cache_observation(bank,q,p,binding,core)\n'
              '        ray_audit=audit_ray_directions(bank,q,p,wrapper_audit,core,a.out)\n')
ACTUAL_FROM = '    core.save(a.out/OUT,received)\n'
ACTUAL_TO = ("    received['execution_wrapper']=wrapper_audit\n"
             "    received['numerical_producer_role']='Original numerical source and paired decisions; new same-ray proposals identified separately'\n"
             "    received['direction_extension_audit']=ray_audit\n"
             "    received['spline_cache_observations']=cache_observation\n"
             '    core.save(a.out/OUT,received)\n')
RESTORE_FROM = '    core.save(a.out/RESTORE,receipt)\n'
RESTORE_TO = ("    receipt['execution_wrapper']=wrapper_audit\n"
              "    receipt['same_ray_epoch']=ray_audit['boundary']\n"
              '    core.save(a.out/RESTORE,receipt)\n')
check = original.check
signed = original.signed


def actual():
    return [HERE.relative_to(BASE).as_posix(), sha256(HERE.read_bytes()).hexdigest()]


def verified_registration(q, p):
    check(q['execution_bridge_schema'] == BRIDGE_SCHEMA and q['execution_wrapper'] == OUTER and
          execution.self_ref() == OUTER and q['delegate_reader'] == READER and
          execution.module_ref(original) == READER and q['producer'] == execution.DELEGATE and
          q['physical_plan'] == execution.REQUEST,
          'Different actual execution wrapper or original numerical reader')
    registration, numerical, prior = execution.registered_request(q['execution_plan'])
    check(numerical == p, 'Different original numerical request under the execution wrapper')
    return registration, prior


def verify_actual_wrapper_job(q, p, job, bound_execution, archive):
    registration, _ = verified_registration(q, p)
    check(bound_execution == [archive[k] for k in ('run_id', 'job_id', 'source_commit')] and
          archive['archive_name'] == 'q151-extension-' + str(archive['run_id']) + '-1-' + job['name'] and
          job == execution.expected_job(q['execution_plan'], registration) and
          job['name'] == p['case'],
          'Different real wrapper job, CLI, original case or official archive identity')


def verify_wrapper_archive(bank, q, p, job, binding):
    registration, prior = verified_registration(q, p)
    bound = {key: binding['original_execution'][key]
             for key in ('run_id', 'attempt', 'source_commit', 'case')}
    name = execution.origin_name(bound)
    proof = bank.document(name)
    master = proof['workflow_request']
    path = Path(master[0]) if isinstance(master, list) and len(master) == 3 else None
    check(path is not None and len(path.parts) == 2 and path.parts[0] == 'parameters' and
          path.suffix == '.json' and path.name not in ('.', '..') and
          type(master[1]) is int and 0 < master[1] < 100000 and
          isinstance(master[2], str) and re.fullmatch(r'[0-9a-f]{64}', master[2]) is not None,
          'Different recorded actual workflow request identity')
    _,boundary = execution.inherited_directions(registration,prior)
    expected = dict(schema=execution.SCHEMA + '/execution', entry=OUTER,
        request=q['execution_plan'], delegate_worker=execution.DELEGATE,
        delegate_request=execution.REQUEST, delegate_reader=READER,
        paired_helper=execution.PAIR, coefficient_helper=execution.COEFFICIENTS,
        execution=bound, workflow_request=master, job=job,
        continued=registration['continued'], restored_state=execution.restoration_identity(prior),
        scope=execution.SCOPE, delegate_run_body_sha256=execution.RUN_BODY_SHA256,
        uniform_pair_body_sha256=execution.UNIFORM_BODY_SHA256,
        numerical_owner_unchanged=True, current_and_pending_work_relabelled=False,
        new_proposal_owner=OUTER, same_ray_epoch=boundary)
    check(proof == expected, 'Different actual wrapper-to-delegate execution evidence')
    mark = bank.document(original.producer.ORIGIN)
    inherited = mark['continued']
    check(isinstance(inherited, dict) and inherited['receipt'] == registration['continued'] and
          inherited['archive'] == prior['archive'] and inherited['restored_members'] == prior['members'] and
          inherited['inventory_sha256'] == prior['inventory_sha256'],
          'Different actual original continuation restored by the delegate')
    return dict(entry=OUTER, request=q['execution_plan'], evidence=bank.ref(name),
        actual_job=q['physical_job'], actual_execution=bound,
        numerical_delegate=execution.DELEGATE, numerical_request=execution.REQUEST,
        continued=registration['continued'], restored_state=execution.restoration_identity(prior),
        paired_helper=execution.PAIR, coefficient_helper=execution.COEFFICIENTS,
        original_evaluate_identity_retained=True, numerical_owner_unchanged=True,
        original_pair_arithmetic_and_tile_order_unchanged=True,
        performance_statistics_required_for_scientific_acceptance=False)


def check_new_proposal(bank,core,ray,ref,i,issuer,audit,first):
    # The unchanged reader separately validates the journal, actual force at
    # the parent, signed model, projected work, decisions and radius update.
    # Recalling 2bc would substitute this machine's eigenvalue estimate.
    meta,a = original.named_arrays(bank.get(ref[0],ref))
    tag = meta['same_ray_proposal']
    saved = tag['selection']
    model = meta['positive32_coupled_model']
    mm,m = original.named_arrays(bank.relative(core.FOLDER,model['matrix']))
    H,g,v,b = m['matrix'],a['g'],a['delta'],a['original_shifted_delta']
    check(set(a)=={'x','d','g','delta','original_shifted_delta'} and
          tag['issuer']==issuer and tag['shift_role']==execution.POLICY['shift_role'] and
          meta['i']==i and i>=issuer['boundary'] and
          b.shape==v.shape==g.shape==(652,) and H.shape==(652,652) and
          all(x.dtype==np.float64 for x in (H,g,v,b)) and
          saved['schema']==ray.SCHEMA and saved['original_direction']==core.DIRECTION==ray.DIRECTION and
          saved['matrix']==model['matrix_sha256']==original.raw(H) and
          saved['gradient']==model['g']==original.raw(g) and saved['candidate']==model['delta']==original.raw(v)
          and saved['original_delta']==original.raw(b) and
          saved['original_shift']==model['shift']==meta['shift'] and
          saved['radius']==model['radius']==meta['radius'] and
          saved['actual_work_Nmm'] is None and saved['accepted'] is None and
          mm['owner']['shift_method']==core.DIRECTION,'Different new signed step or 2bc evidence')

    # The prior last accepted radius remains archived unchanged. A local
    # initialization belongs only to this one new direction, never another.
    prior = bank.document(core.FOLDER+'/accepted_updates/'+str(i-1)+'.json')
    incoming = prior['next_radius']
    check(tag['original_solve_radius']==incoming and prior['i']==i-1,
          'Different input radius for original 2bc proposal')
    expected = None
    if i==first:
        rule = original.producer.module(execution.INITIALIZE)
        quality = json.loads(signed(core.POLICY))
        def get(name):
            return bank.get(core.FOLDER+'/'+name)
        expected = rule.initialize(get,i,meta['plan'],b,incoming,saved,quality)
    check(tag['local_initialization']==expected and
          meta['radius']==(expected['selected_radius'] if expected is not None else incoming),
          'Different local TOTAL scale or more than one initialization')

    def reductions(d, prefix):
        n = float(np.linalg.norm(d))
        sl = float(d@g)
        cv = float(d@(H@d))
        audit.reduction(i,prefix+'step norm',652,saved[prefix+'norm'],n,n)
        audit.reduction(i,prefix+'step slope',652,saved[prefix+'slope_Nmm'],sl,float(abs(d)@abs(g)))
        recorded = saved[prefix+'curvature_Nmm']
        if math.isfinite(cv):
            audit.reduction(i,prefix+'step curvature',652,recorded,cv,float(abs(d)@(abs(H)@abs(d))))
        else:
            check(recorded is None,'Different nonfinite model curvature')
        check(n>0 and sl<0,'Not an original or selected descent step')

    reductions(b,'original_')
    reductions(v,'')
    n,sl,cv,R = (saved[k] for k in ('original_norm','original_slope_Nmm','original_curvature_Nmm','radius'))
    k = saved['multiplier']
    check(math.isfinite(k) and k>=1. and saved['inverse_multiplier']==1./k and
          original.raw(k*b)==original.raw(v) and
          all(saved[name]==model[name] for name in ('norm','slope_Nmm','curvature_Nmm')),
          'Different recorded multiplier, step or numerical model scalars')
    # Verify the policy in the arithmetic of the recorded reductions.
    bound = optimum = None
    if cv is not None and n < R:
        bound = R/n
        if cv > 0:
            optimum = -sl/cv
    check(saved['length_cap']==(ray.finite(bound) if bound is not None else None) and
          saved['convex_ray_minimum']==(ray.finite(optimum) if optimum is not None else None),
          'Different stored one-dimensional model or saved radius')
    if saved['extrapolated'] is True:
        cap = min(bound,optimum) if optimum is not None else bound
        check(cap is not None and math.isfinite(cap) and 1.<k<=cap and
              n<saved['norm']<=R and saved['slope_Nmm']<0 and
              -(saved['slope_Nmm']+.5*saved['curvature_Nmm'])>max(0.,-(sl+.5*cv)),
              'Changed actual ray minimum, signed descent or model selection')
        for _ in range(8):
            if cap==k:break
            cap=math.nextafter(cap,1.)
        check(cap==k,'Different inward rounding within the selected radius')
    else:
        check(saved['extrapolated'] is False and k==1. and original.raw(b)==original.raw(v),
              'The retained original proposal changed')
    # Recheck branch membership on independently reduced scalar products.
    # Do not require the second machine to reproduce the last bits of k.
    _,replayed = ray.proposal(H,g,b,meta['shift'],R)
    check(replayed['selection']==saved['selection'] and
          replayed['extrapolated']==saved['extrapolated'] and
          (replayed['convex_ray_minimum'] is None)==(saved['convex_ray_minimum'] is None),
          'Inconsistent original or extended model selection')
    return dict(i=i,source=ref,original_delta=original.raw(b),committed_delta=original.raw(v),
                model=model['matrix'],selection=saved['selection'],extended=saved['extrapolated'],
                original_solve_radius=incoming, local_initialization=expected,
                multiplier=k,replayed_multiplier=replayed['multiplier'],shift=meta['shift'],
                original_norm=n,radius=R,norm=model['norm'],issuer=issuer)


def audit_ray_directions(bank,q,p,wrapper,core,out):
    registration,prior = verified_registration(q,p)
    retained,boundary = execution.inherited_directions(registration,prior)
    proof = bank.document(wrapper['evidence'][0])
    check(proof['same_ray_epoch']==boundary and proof['new_proposal_owner']==OUTER,
          'Different direction scope')
    issuer = execution.ray_origin(proof)
    ray = original.producer.module(execution.RAY)
    prefix = core.FOLDER+'/surface_search/'
    committed = {}
    for name in bank.names:
        if name.startswith(prefix) and name.endswith('/direction.npz'):
            i = int(Path(name).parent.name)
            check(name==prefix+str(i)+'/direction.npz' and i not in committed,
                  'Different saved direction name')
            committed[i] = bank.ref(name)
    check(committed and sorted(committed)==list(range(48,max(committed)+1)) and
          all(committed.get(i)==ref for i,ref in retained.items()),
          'Changed committed predecessor direction(s)')
    audits = original.ReductionAudit(core,out)
    results = [check_new_proposal(bank,core,ray,committed[i],i,issuer,audits,boundary['first_eligible_index'])
               for i in sorted(committed) if i not in retained]
    return dict(boundary=boundary,retained_direction_count=len(retained),
                new_directions=len(results),extended=sum(r['extended'] for r in results),
                replayed_2bc_solve=False,prior_committed_directions_byte_identical=True,
                direction_pages=original.pages(core,out,'H080_new_ray_journal',results,
                                              execution.POLICY_SCHEMA+'/direction-audit'),
                reduction_pages=original.pages(core,out,'H080_new_ray_reductions',audits.rows,
                                              execution.POLICY_SCHEMA+'/reduction-audit'))


def optional_cache_observation(bank, q, p, binding, core):
    bound = {key: binding['original_execution'][key]
             for key in ('run_id', 'attempt', 'source_commit', 'case')}
    prefix = execution.observation_prefix(bound)
    names = sorted(name for name in bank.names
                   if re.fullmatch(re.escape(prefix) + r'uniform_[0-9]{5,}\.json', name))
    totals = dict(hits=0, misses=0, bypassed=0, evicted_radial_slices=0,
                  original_miss_time_ns=0, lookup_time_ns=0)
    active = inactive = valid = returned = raised = peak = 0
    errors = []
    first = last = None
    for name in names:
        try:
            row = bank.document(name)
            sequence = int(Path(name).stem.split('_')[1])
            check(name == prefix + 'uniform_' + str(sequence).zfill(5) + '.json' and sequence > 0 and
                  row['schema'] == execution.SCHEMA + '/observation' and row['execution'] == bound and
                  row['execution_wrapper'] == OUTER and row['execution_request'] == q['execution_plan'] and
                  row['numerical_delegate'] == execution.DELEGATE and
                  row['numerical_request'] == execution.REQUEST and row['paired_helper'] == execution.PAIR and
                  row['coefficient_helper'] == execution.COEFFICIENTS and row['sequence'] == sequence and
                  row['scope'] == execution.SCOPE and row['numerical_values_modified'] is False and
                  row['performance_evidence_is_a_scientific_gate'] is False,
                  'Different recorded optional cache scope')
            check(row['outcome'] in ('returned', 'raised'), 'Different cache call outcome')
            if row['outcome'] == 'returned':
                check(row['exception_type'] is None and isinstance(row['uniform_owner'], dict) and
                      row['uniform_owner']['entry'] == execution.PAIR and
                      row['uniform_owner']['source_epoch']['entry'] == execution.DELEGATE and
                      row['uniform_owner']['source_epoch']['plan'] == execution.REQUEST and
                      row['uniform_owner']['parent'] == row['point']['parent'] and
                      row['uniform_owner']['trial'] == row['point']['trial'],
                      'Different actual paired-call observation')
                cp = row['checkpoint']
                bank.relative(core.FOLDER, [cp['path'], cp['bytes'], cp['sha256']])
            sample = row['cache']
            check(type(sample.get('active')) is bool, 'Invalid optional cache activity')
            if sample['active']:
                check(sample['geometry_sha256'] == execution.coefficients.GEOMETRY_SHA and
                      sample['spline_sha256'] == execution.coefficients.SPLINE_SHA and
                      type(sample['peak_array_bytes']) is int and sample['peak_array_bytes'] >= 0 and
                      type(sample['live_radial_slices']) is int and 0 <= sample['live_radial_slices'] <= 2 and
                      isinstance(sample['first_misses'], list) and len(sample['first_misses']) <= 3,
                      'Different original coefficient-cache scope')
                for key in totals:
                    check(type(sample[key]) is int and sample[key] >= 0,
                          'Invalid optional coefficient counter')
                for key in totals:
                    totals[key] += sample[key]
                active += 1
                peak = max(peak, sample['peak_array_bytes'])
            else:
                inactive += 1
            valid += 1
            returned += row['outcome'] == 'returned'
            raised += row['outcome'] == 'raised'
            reference = bank.ref(name)
            if first is None:
                first = reference
            last = reference
        except (OSError, ValueError, TypeError, KeyError, IndexError) as exc:
            if len(errors) < 8:
                errors.append(dict(member=name, type=type(exc).__name__, reason=str(exc)[:500]))
    return dict(available=bool(valid), actual_execution=bound, scope=execution.SCOPE,
        recorded_calls=len(names), verified_observations=valid, active_calls=active, inactive_calls=inactive,
        returned_calls=returned, raised_calls=raised, totals=totals,
        peak_cached_array_bytes=peak if active else None,
        first_source=first, last_source=last, observation_errors=errors,
        elapsed_time_or_speedup_inferred=False, performance_evidence_is_a_scientific_gate=False)


def run(args):
    ref = [args.plan.resolve().relative_to(BASE).as_posix(), args.plan_sha256]
    q = json.loads(signed(ref))
    p = json.loads(signed(q['physical_plan']))
    registration,_prior=verified_registration(q, p)
    execution.load_previous_inventory(args.grid_dir,registration['continued'])
    check(q['entry'] == actual(), 'Different execution-wrapper reader entry')
    body = inspect.getsource(original.run).rstrip() + '\n'
    check(sha256(body.encode()).hexdigest() == ORIGINAL_RUN_SHA256,
          'Different exact original complete numerical reader')
    pairs = ((JOB_FROM, JOB_TO), (ARCHIVE_FROM, ARCHIVE_TO),
             (ACTUAL_FROM, ACTUAL_TO), (RESTORE_FROM, RESTORE_TO))
    pairs = pairs + tuple(tuple(e) for e in [
    [
        "            work=data['paired_totals']['32']['paired_work_Nmm'];slope=model['slope_Nmm']",
        "            work=data['paired_totals']['32']['paired_work_Nmm']\n            # A resumed worker evaluates the derivative in the held direction again.\n            # A model creation is not a trial execution. Compare BOTH to the same\n            # archived 652-component arrays, preserving the derivative each used.\n            slope=decision['slope_Nmm']\n            model_slope=model['slope_Nmm']\n            redo=float(da['delta']@parent['projected_total'])\n            scale=float(abs(da['delta'])@abs(parent['projected_total']))\n            reductions.reduction(i,'decision delta.T @ g',652,slope,redo,scale,alpha)\n            reductions.reduction(i,'decision versus model delta.T @ g',652,slope,model_slope,scale,alpha)\n            check(decision['i']==i and decision['alpha']==alpha and decision['delta']==raw(da['delta']),\n                  'Changed trial owner, step length or direction')"
    ],
    [
        "            # The archived slope, norm and curvature remain the inputs to the",
        "            proposed=quality.scalar_model(alpha,model_slope,model['curvature_Nmm'],0.,work)\n            original_reason=(quality.quality_radius(policy,core.MODE,alpha,model['norm'],dm['radius'],proposed)[1]\n                             if ok else None)\n            reductions.exact(i,'decision versus proposal '+float(alpha).hex(),dict(\n                descending=model_slope<0 and slope<0,\n                armijo=(work<=1.e-4*alpha*model_slope)==(work<=1.e-4*alpha*slope),\n                prediction_branch=prediction_branch(proposed,policy)==prediction_branch(prediction,policy),\n                radius_branch=reason==original_reason))\n            # The trial slope, saved norm and curvature remain the inputs to the"
    ],
    [
        "            slope=model['slope_Nmm'];work=trial['paired_totals']['32']['paired_work_Nmm']",
        "            recorded=bank.document(root+'/surface_search/'+str(i)+'/decision_'+float(alpha).hex()+'.json')\n            slope=recorded['slope_Nmm'];work=trial['paired_totals']['32']['paired_work_Nmm']\n            check(recorded['source_record']==row['source_record'] and recorded['trial']==row['trial'] and\n                  recorded['delta']==row['delta'] and not recorded['accepted'],'Different length source')\n            reductions.reduction(i,'length slope versus model',652,slope,model['slope_Nmm'],\n                                 float(abs(da['delta'])@abs(parent['projected_total'])),alpha)"
    ]
])
    changed = body
    for before, after in pairs:
        check(changed.count(before) == 1, 'Different original reader execution-binding anchor')
        changed = changed.replace(before, after)
    inverse = changed
    for before, after in reversed(pairs):
        check(inverse.count(after) == 1, 'Different exact execution-binding inverse')
        inverse = inverse.replace(after, before)
    check(inverse == body, 'Changed original numerical audit code')
    scope = dict(original.run.__globals__, actual=actual,
        verify_actual_wrapper_job=verify_actual_wrapper_job,
        verify_wrapper_archive=verify_wrapper_archive,
        optional_cache_observation=optional_cache_observation, audit_ray_directions=audit_ray_directions)
    exec(compile(changed, str(HERE) + '::unchanged_numerical_reader_with_true_execution_binding',
                 'exec'), scope)
    try:
        return scope['run'](args)
    except Exception:
        (args.out / original.RESTORE).unlink(missing_ok=True)
        raise


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'grid-dir', 'out'):
        cli.add_argument('--' + key, type=Path, required=True)
    cli.add_argument('--plan-sha256', required=True)
    run(cli.parse_args())
