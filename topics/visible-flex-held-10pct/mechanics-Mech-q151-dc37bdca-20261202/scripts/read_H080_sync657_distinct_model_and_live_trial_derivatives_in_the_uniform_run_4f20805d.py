"""Audit the true cache execution wrapper and the unchanged H080 numerical owner."""
import argparse
from hashlib import sha256
import inspect
import json
from pathlib import Path
import re

import read_H080_sync657_saved_positive32_with_verified_reduction_replay_4f20805d as original
import contact_H080_sync657_continue_original_uniform_work_with_spline_reuse_and_reduction_audit_4f20805d as execution

HERE = Path(__file__).resolve()
BASE = original.BASE
BRIDGE_SCHEMA = 'q151-read-H080-sync657-original-uniform-spline-cache-v1'
OUTER = ["scripts/contact_H080_sync657_continue_original_uniform_work_with_spline_reuse_and_reduction_audit_4f20805d.py","6f6c095a06453a5c1bc705f8a9e77de1198fbb3a44c77d35c3e5584164885be3"]
READER = execution.READER
ORIGINAL_RUN_SHA256 = 'c341d961af1f0521a9e772bdcc69119202203ade7928b2ccf2b35d110e457f82'
JOB_FROM = "    check(execution==[arc[k] for k in ('run_id','job_id','source_commit')] and\n          arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and\n          job['script']==Path(p['entry'][0]).name and job['name']==p['case'],\n          'Different actual physical job or archive identity')\n    required=['--plan','{task}/'+q['physical_plan'][0],'--plan-sha256',q['physical_plan'][1],\n        '--cache','{cache}','--grid-dir','{grid}','--out','{out}','--tile-rings','4',\n        '--minutes','270','--kernel-cache-mib','0']\n    args=job['args']\n    check(args==required or (args[:len(required)]==required and len(args)==len(required)+4 and\n          args[len(required)]=='--resume' and args[len(required)+2]=='--resume-sha256'),\n          'Different original physical CLI')\n"
JOB_TO = '    verify_actual_wrapper_job(q,p,job,execution,arc)\n'
ARCHIVE_FROM = '        bank=Archive(z)\n'
ARCHIVE_TO = ('        bank=Archive(z)\n'
              '        wrapper_audit=verify_wrapper_archive(bank,q,p,job,binding)\n'
              '        cache_observation=optional_cache_observation(bank,q,p,binding,core)\n')
ACTUAL_FROM = '    core.save(a.out/OUT,received)\n'
ACTUAL_TO = ("    received['execution_wrapper']=wrapper_audit\n"
             "    received['numerical_producer_role']='Unchanged delegated numerical source'\n"
             "    received['spline_cache_observations']=cache_observation\n"
             '    core.save(a.out/OUT,received)\n')
RESTORE_FROM = '    core.save(a.out/RESTORE,receipt)\n'
RESTORE_TO = ("    receipt['execution_wrapper']=wrapper_audit\n"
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
    expected = dict(schema=execution.SCHEMA + '/execution', entry=OUTER,
        request=q['execution_plan'], delegate_worker=execution.DELEGATE,
        delegate_request=execution.REQUEST, delegate_reader=READER,
        paired_helper=execution.PAIR, coefficient_helper=execution.COEFFICIENTS,
        execution=bound, workflow_request=master, job=job,
        continued=registration['continued'], restored_state=execution.restoration_identity(prior),
        scope=execution.SCOPE, delegate_run_body_sha256=execution.RUN_BODY_SHA256,
        uniform_pair_body_sha256=execution.UNIFORM_BODY_SHA256,
        numerical_owner_unchanged=True, current_and_pending_work_relabelled=False)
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
    verified_registration(q, p)
    check(q['entry'] == actual(), 'Different execution-wrapper reader entry')
    body = inspect.getsource(original.run).rstrip() + '\n'
    check(sha256(body.encode()).hexdigest() == ORIGINAL_RUN_SHA256,
          'Different exact original complete numerical reader')
    pairs = ((JOB_FROM, JOB_TO), (ARCHIVE_FROM, ARCHIVE_TO),
             (ACTUAL_FROM, ACTUAL_TO), (RESTORE_FROM, RESTORE_TO))
    # Only the readback of separately evaluated derivative scalars changes.
    # Each decision, exact work comparison, radius and next length must still match.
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
    check(inverse == body, 'Non-invertible numerical replay edits')
    scope = dict(original.run.__globals__, actual=actual,
        verify_actual_wrapper_job=verify_actual_wrapper_job,
        verify_wrapper_archive=verify_wrapper_archive,
        optional_cache_observation=optional_cache_observation)
    # The two historical endpoint documents are the only catalog pointers
    # opened by this numerical replay. Resolve their complete original bodies in memory.
    import subprocess
    archive_refs=[{"pointer":["results/runs/48312529361/extension-1-receive-H080-sync657-original-558-successful-reader-JSON/output/original_558_reader/actual_H080_soft_sync90_657_recent_total_gradient_field_and_models.json","35e87dc7fd3228167758573f4e1d29b2d0486e07d8cf6693ee3d955bf76d3565"],"ref":"39cd8ae504ec8a6217318ee3f61ef0d752f12755","path":"topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/results/runs/48312529361/extension-1-receive-H080-sync657-original-558-successful-reader-JSON/output/original_558_reader/actual_H080_soft_sync90_657_recent_total_gradient_field_and_models.json","bytes":73038,"sha256":"9e024573a2cde82570ad30de6667139fd6e764ca9d0afa8b230abd03926f612f","git_blob":"b5890de6399060e5f561549189ee8498ec537201"},{"pointer":["results/runs/48312529361/extension-1-receive-H080-sync657-original-558-successful-reader-JSON/output/original_558_reader/restore_H080_soft_sync90_657_middle_membrane_work.json","bd317d95531efb1287a13b97175eb32254c387c8543b54f62065443c5d3b548e"],"ref":"39cd8ae504ec8a6217318ee3f61ef0d752f12755","path":"topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/results/runs/48312529361/extension-1-receive-H080-sync657-original-558-successful-reader-JSON/output/original_558_reader/restore_H080_soft_sync90_657_middle_membrane_work.json","bytes":2114,"sha256":"811e5fb6cc3b0160179c14a457a1b3ab40ed871bf388eac4a98fbaeb722bbfcd","git_blob":"cdc77021a74b6dc8004c9dcbb3b13009a9f07d1d"}]
    def supplied(ref):
        for row in archive_refs:
            if ref!=[row['pointer'][0],row['sha256']]:
                continue
            path=BASE/ref[0]
            contents=path.read_bytes()
            if sha256(contents).hexdigest()==ref[1]:
                return signed(ref)
            info=json.loads(signed(row['pointer']))
            check(info['schema']=='q151-exact-git-historical-complete-output-pointer-v1' and
                  info['original']=={k:v for k,v in row.items() if k!='pointer'},
                  'Different signed endpoint location')
            git=['git','-C',str(BASE)]
            rev=row['ref']
            if subprocess.run([*git,'cat-file','-e',rev+'^{commit}'],stderr=subprocess.DEVNULL).returncode:
                subprocess.run([*git,'fetch','--no-tags','--no-write-fetch-head','--depth=1',
                                '--filter=blob:none','origin',rev],check=True)
            spec=rev+':'+row['path']
            check(subprocess.check_output([*git,'rev-parse',spec],text=True).strip()==row['git_blob'],
                  'Different archived endpoint blob')
            data=subprocess.check_output([*git,'cat-file','blob',spec])
            check(len(data)==row['bytes']<100000 and sha256(data).hexdigest()==ref[1],
                  'Different endpoint bytes')
            return data
        return signed(ref)
    scope['signed']=supplied
    exec(compile(changed, str(HERE) + '::separate_proposal_and_decision_dots',
                 'exec'), scope)
    try:
        return scope['run'](args)
    except Exception as exc:
        import traceback
        failed={'type':type(exc).__name__,'where':[[Path(b.filename).name,b.lineno,b.name]
            for b in traceback.extract_tb(exc.__traceback__)[-10:]],'read_complete':False}
        if isinstance(exc,(ValueError,KeyError,AssertionError)):failed['reason']=str(exc)[:240]
        for b,_ in traceback.walk_tb(exc.__traceback__):
            if b.f_code.co_name=='run' and 'reductions' in b.f_locals:
                loc=b.f_locals
                failed['observed_checks']=loc['reductions'].rows[-8:]
                if 'decision' in loc and 'prediction' in loc:
                    failed['decision']=loc['decision']
                    failed['computed']={n:loc.get(n) for n in ('i','alpha','slope','work','prediction','radius','reason','ok')}
        (args.out/'H080_original_decision_stop.json').write_text(
            json.dumps(failed,default=str,allow_nan=False,ensure_ascii=False)+'\n',encoding='utf-8')
        (args.out / original.RESTORE).unlink(missing_ok=True)
        raise


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'grid-dir', 'out'):
        cli.add_argument('--' + key, type=Path, required=True)
    cli.add_argument('--plan-sha256', required=True)
    run(cli.parse_args())
