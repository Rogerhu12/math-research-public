"""Read the true return-105 model-quality producer and unchanged material checks.

Both the actual outer producer and the original inner restart marker are
verified. All material-source, face, accepted-prefix and Armijo checks still
come from the signed original readers; no material evaluations are performed.
"""
import argparse
from fractions import Fraction
from hashlib import sha256
import importlib
import inspect
import json
import math
from pathlib import Path
import re
import sys
import traceback
from unittest.mock import patch

import read_H040_fixed_sync_return105_continued_field_with_in_archive_binary64_evidence_4f20805d as core

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-return105-real-quality-producer-and-material-readback-v1'
CORE = ['scripts/read_H040_fixed_sync_return105_continued_field_with_in_archive_binary64_evidence_4f20805d.py',
        'e8b624abe0c03a104759f4df6759c580cb9d255a36bc4d69752c21cbf455c2cc']
WORKER = ['scripts/contact_H040_return105_continue_with_model_quality_for_new_directions_4f20805d.py',
          '9faae73d22bd97a7567bde46cba8cb4265bc758c6287142172366ea8d0ff2be4']
OUTER_AUDIT = 'H040_return105_actual_quality_producer_and_records.json'
strict, original, physical = core.strict, core.original, core.physical
check = strict.check


def entry():
    return [str(HERE.relative_to(BASE)), strict.digest(HERE)]


def module(ref):
    path = strict.fixed(ref)
    result = importlib.import_module(path.stem)
    check(Path(result.__file__).resolve() == path, 'Different imported quality producer')
    return result


class Producer:
    def __init__(self, p, request):
        self.p, self.request = p, request
        self.worker = module(WORKER)
        self.q, self.legacy, self.helper, self.parent, self.epoch = self.worker.settings(p['producer_plan'])
        self.job_ref, self.job = self.worker.actual_job(p['producer_plan'])
        self.native = module(self.worker.NATIVE)
        self.native_contract = self.native.cycle_contract()
        check(p['producer'] == WORKER == self.q['entry'] and p['producer_job'] == self.job_ref and
              [p['previous_measured_run']['path'], p['previous_measured_run']['sha256']] == self.q['received'],
              'Different true quality producer, job or received predecessor')
        self.inner = self.worker.inner_request(self.q)
        self.legacy_ref = self.worker.LEGACY
        arc = p['archive']
        check((arc['run_id'], arc['job_id'], arc['source_commit']) ==
              (p['run_id'], p['job_id'], p['source_commit']), 'Different actual quality execution')
        pattern = 'q151-extension-' + str(arc['run_id']) + r'-([1-9][0-9]*)-' + re.escape(self.job['name'])
        match = re.fullmatch(pattern, arc['archive_name'])
        check(match is not None, 'Different actual quality archive name')
        self.attempt = int(match.group(1))
        self.root = self.worker.signed(self.q['root_received'])
        self.old_directions = {r['i'] for r in self.root['directions']}
        self.report = dict(schema=SCHEMA, entry=entry(), request=request, archive=arc,
            physical_worker=WORKER, physical_request=p['producer_plan'], physical_job=p['producer_job'],
            original_inner_worker=self.legacy_ref, actual_inner_request=self.inner,
            received=self.q['received'], root_received=self.q['root_received'], epoch=self.epoch,
            actual_outer_marker=None, restored_receipt=None, actual_outer_stop=None,
            native_access=self.worker.NATIVE, native_cycle_delivery=None,
            quality_directions=[], quality_trials=[], quality_records_verified=False,
            source_integrations_performed=0, equilibrium_solves_performed=0,
            unshifted_matrix_reconstructed=False, runtime_norm_reproduced=False)

    def doc(self, z, name):
        data, ref = physical.blob(z, name)
        check(len(data) < 100000, 'Oversize saved quality JSON')
        return json.loads(data), ref

    def opened(self, z, result):
        names = z.namelist()
        check(len(names) == len(set(names)), 'Duplicate real quality archive member')
        if self.worker.STOP in names:
            stop, ref = self.doc(z, self.worker.STOP)
            self.report['actual_outer_stop'] = dict(source=ref, record=stop)
        if self.native.DELIVERY in names:
            delivery, dref = self.doc(z, self.native.DELIVERY)
            registered = self.native_contract
            check(delivery['schema'] == self.native.SCHEMA and delivery['entry'] == self.worker.NATIVE and
                  delivery['request'] == self.native.REQUEST and
                  all(delivery[k] == registered[k] for k in
                      ('source_registration','source_reader','actual_consumer','native_source',
                       'original_manifest','immutable_member')) and
                  delivery['original_output_spec'] == dict(bytes=registered['immutable_member']['bytes'],
                      sha256=registered['immutable_member']['sha256']) and
                  type(delivery['archive_access_count']) is int and delivery['archive_access_count'] > 0 and
                  type(delivery['member_read_count']) is int and delivery['member_read_count'] >= 0 and
                  delivery['delivered_members'] == (['cycle.json'] if delivery['member_read_count'] else []) and
                  delivery['old_zip_recovered'] is False and delivery['old_zip_hash_verified'] is False and
                  delivery['independent_captured_frame_anchor_bypassed'] is False and
                  delivery['new_integrations_in_transport'] == delivery['new_equilibria_in_transport'] == 0 and
                  delivery['read_from'] in ('working_tree_matching_the_fixed_git_blob','git_show_fixed_commit') and
                  delivery['manifest_read_from'] in ('working_tree_matching_the_fixed_git_blob','git_show_fixed_commit'),
                  'Different actual original native-cycle delivery record')
            self.report['native_cycle_delivery'] = dict(source=dref,record=delivery,
                member_supplied=(delivery['member_read_count'] > 0), original_zip_recovered=False)
        mark, ref = self.doc(z, self.worker.ORIGIN)
        expected = dict(schema=self.worker.SCHEMA, entry=self.q['entry'], request=self.p['producer_plan'],
            job=self.job_ref, epoch=self.epoch, parent_archive=self.q['archive'], received=self.q['received'],
            legacy_worker=self.legacy_ref, legacy_request_template=self.q['legacy_request'],
            native_access=self.worker.NATIVE,
            actual_inner_request=self.inner,
            actual_inner_request_sha256=sha256(self.worker.encoded(self.inner)).hexdigest(),
            numerical_change='Only post-acceptance radius updates of new quality directions.',
            execution=dict(run_id=self.p['run_id'], source_commit=self.p['source_commit'],
                           attempt=self.attempt, case=self.job['name']))
        check(mark == expected, 'Different actual outer quality origin')
        self.report['actual_outer_marker'] = dict(source=ref, record=mark)
        if self.worker.RESTORED in names:
            restored, rref = self.doc(z, self.worker.RESTORED)
            current = self.parent['current']
            check(restored['archive'] == self.q['archive'] and restored['received'] == self.q['received'] and
                  restored['epoch'] == self.epoch and restored['accepted_state_copied_exactly'] is True and
                  restored['accepted_count'] == len(self.parent['accepted_steps']) and
                  restored['state_member'] == current['accepted_state_member'] and
                  restored['source_field'] == [current['x'], current['d']] and
                  restored['radius'] == current['accepted_state_member']['radius'] and
                  restored['previous_quality_origin'] == self.q['previous_quality_origin'],
                  'Different actual accepted-field restoration receipt')
            self.report['restored_receipt'] = dict(source=rref, record=restored)
        result['actual_quality_producer'] = dict(marker=self.report['actual_outer_marker'],
            restored=self.report['restored_receipt'], outer_worker=WORKER, inner_worker=self.legacy_ref)

    def records(self, z, marker, result):
        names = set(z.namelist())
        restored = self.report['restored_receipt']
        check(restored is not None and restored['record']['inner_marker'] == marker,
              'Missing or different original inner marker restoration')
        history = {s['i']:s for s in result['persisted']['actual_updates']}
        qualities, seen = {}, set()
        for name in sorted(n for n in names if n.startswith(physical.HISTORY) and n.endswith('/quality_direction.json')):
            it = int(Path(name).parts[-2])
            check(name == physical.HISTORY + str(it) + '/quality_direction.json' and
                  it not in self.old_directions and it not in qualities,
                  'Quality policy was attached to a pre-existing legacy direction')
            m, v, direction_ref = physical.bank(z, physical.HISTORY + str(it) + '/direction.npz',
                dict(x=(657,), d=(2,), gradient=(650,), delta=(650,)))
            q, qref = self.doc(z, name)
            owner = {k:m[k] for k in ('i','x','d','gradient','energy_Nmm','radius','operator','W','A','H0','delta','mode')}
            expected_ref = dict(member=direction_ref['member'], bytes=direction_ref['bytes'],
                                sha256=direction_ref['sha256'])
            check(q['schema'] == self.helper.SCHEMA and q['epoch'] == self.epoch and q['owner'] == owner and
                  q['direction_member'] == expected_ref and q['new_direction_in_epoch'] is True and
                  q['new_material_integrations'] == 0 and q['unshifted_matrix_shape'] == [650,650] and
                  re.fullmatch('[0-9a-f]{64}', q['unshifted_matrix_sha256']) is not None and
                  (q['curvature_Nmm'] is None or math.isfinite(q['curvature_Nmm'])) and
                  math.isfinite(q['selected_norm']) and q['selected_norm'] >= 0 and
                  q['generated_shift'] == m['shift'], 'Different actual quality direction or saved model work')
            qualities[it] = (q, qref)
            seen.add(name)
            self.report['quality_directions'].append(dict(i=it, source=qref, direction=direction_ref,
                owner=owner, unshifted_matrix_sha256=q['unshifted_matrix_sha256'],
                curvature_Nmm=q['curvature_Nmm'], selected_norm=q['selected_norm'],
                matrix_payload_reconstructed=False))
        for name in sorted(n for n in names if n.startswith(physical.HISTORY) and '/quality_trial_' in n):
            it = int(Path(name).parts[-2])
            t, tref = self.doc(z, name)
            check(it in qualities and name == physical.HISTORY + str(it) + '/quality_trial_' +
                  float(t['alpha']).hex() + '.json', 'Quality trial has no matching new direction')
            q, qref = qualities[it]
            owner, alpha = q['owner'], t['alpha']
            decision_name = physical.HISTORY + str(it) + '/decision_' + float(alpha).hex() + '.json'
            decision, decision_ref = self.doc(z, decision_name)
            check(t['schema'] == self.helper.SCHEMA + '/trial' and t['epoch'] == self.epoch and
                  (t['i'],t['parent_x'],t['parent_d'],t['delta']) == (it,owner['x'],owner['d'],owner['delta']) and
                  (t['trial_x'],t['trial_d'],alpha) == (decision['x'],decision['d'],decision['alpha']) and
                  t['quality_direction_sha256'] == qref['sha256'] and
                  t['curvature_Nmm'] == q['curvature_Nmm'] and
                  t['parent_energy_Nmm'] == decision['parent_Nmm'] and
                  t['trial_energy_Nmm'] == decision['measured_Nmm'] and
                  type(t['original_accepted']) is bool and t['original_accepted'] == decision['accepted'] and
                  math.isfinite(t['actual_slope_Nmm']) and
                  decision['armijo_work_Nmm'] == 1.e-4 * alpha * t['actual_slope_Nmm'] and
                  t['radius_before'] == owner['radius'] and t['new_material_integrations'] == 0,
                  'Different true quality trial and original Armijo decision')
            model = self.helper.scalar_model(alpha, t['actual_slope_Nmm'], t['curvature_Nmm'],
                                              t['parent_energy_Nmm'], t['trial_energy_Nmm'])
            check(t['model'] == model, 'Different saved model-quality scalar arithmetic')
            committed = it in history and (history[it]['x'],history[it]['d'],history[it]['alpha']) == (
                t['trial_x'],t['trial_d'],alpha)
            if committed:
                check(t['original_accepted'] is True and t['radius_after'] is not None and
                      math.isfinite(t['radius_after']) and 1.e-8 <= t['radius_after'] <= 100.,
                      'Committed quality step lacks its actual radius update')
            if not t['original_accepted']:
                check(t['radius_after'] is None, 'A rejected original trial changed the saved radius')
            policy_replayed = False
            if t['radius_after'] is not None:
                check(t['original_accepted'] is True and t['radius_update_norm'] is not None and
                      math.isfinite(t['radius_update_norm']) and t['radius_update_norm'] >= 0 and
                      t['radius_update_mode'] == owner['mode'],
                      'Missing actual norm or mode from the saved radius update')
                expected_radius, expected_reason = self.helper.quality_radius(
                    self.helper.policy(), t['radius_update_mode'], alpha,
                    t['radius_update_norm'], t['radius_before'], model)
                check((t['radius_after'],t['radius_reason']) == (expected_radius,expected_reason),
                      'Different radius policy result from its actual recorded inputs')
                policy_replayed = True
            else:
                check(t['radius_update_norm'] is None and t['radius_update_mode'] is None,
                      'A pending radius record claims completed update inputs')
            if committed and it == max(history):
                check(t['radius_after'] == result['persisted']['accepted_state_member']['radius'],
                      'Different saved accepted-state radius after the quality update')
            seen.add(name)
            self.report['quality_trials'].append(dict(i=it,alpha=alpha,source=tref,decision=decision_ref,
                original_accepted=t['original_accepted'],committed_in_history=committed,model=model,
                actual_slope_Nmm=t['actual_slope_Nmm'],radius_before=t['radius_before'],
                radius_after=t['radius_after'],radius_reason=t['radius_reason'],
                radius_update_norm=t['radius_update_norm'],radius_update_mode=t['radius_update_mode'],
                radius_policy_replayed_from_recorded_inputs=policy_replayed))
        actual_names = {n for n in names if n.startswith(physical.HISTORY) and
                        Path(n).name.startswith('quality_')}
        check(seen == actual_names, 'Unmatched saved quality metadata')
        self.report['quality_records_verified'] = True


def changed_function(fn, replacements, additions):
    before = inspect.getsource(fn)
    after = before
    for old, new in replacements:
        check(after.count(old) == 1, 'Different original source adaptation point')
        after = after.replace(old, new)
    reverse = after
    for old, new in reversed(replacements):
        check(reverse.count(new) == 1, 'Ambiguous source adaptation')
        reverse = reverse.replace(new, old)
    check(reverse == before, 'Unexpected source adaptation')
    scope = dict(fn.__globals__, **additions)
    exec(compile(after, str(HERE) + '::' + fn.__module__ + '.' + fn.__name__, 'exec'), scope)
    return scope[fn.__name__], dict(original_function=fn.__module__ + '.' + fn.__name__,
        original_source_sha256=sha256(before.encode()).hexdigest(),
        adapted_source_sha256=sha256(after.encode()).hexdigest(),
        replacements=[dict(before=x,after=y) for x,y in replacements])


def run(a):
    p = physical.signed([str(a.plan), a.plan_sha256])
    own = entry()
    check(p['schema'] == SCHEMA and p['entry'] == own and p['continuation_reader'] == CORE and
          p['producer'] == WORKER and p['physical_reader'] == strict.PHYSICAL and
          p['compact_reader'] == core.COMPACT and p['previous_reader'] == core.PREVIOUS,
          'Different actual quality read request')
    for ref, imported in [(CORE,core),(core.STRICT,strict),(strict.UPSTREAM,original),
                          (strict.PHYSICAL,physical),(core.COMPACT,original.compact),
                          (core.PREVIOUS,physical.earlier)]:
        check(strict.fixed(ref) == Path(imported.__file__).resolve(), 'Different imported signed reader')
    strict.fixed(strict.WORKER)
    strict.fixed(strict.REPLAY)
    check(p['producer_plan'] and p['producer_job'] and p['previous_measured_run'] and p['archive'] and
          p['run_id'] and p['job_id'] and p['source_commit'], 'Actual completed outer producer binding is required')
    check((sys.float_info.radix,sys.float_info.mant_dig,sys.float_info.min_exp,sys.float_info.max_exp) ==
          (2,53,-1021,1024), 'Different Python binary64 format')
    request = [str(a.plan.resolve().relative_to(BASE)),a.plan_sha256]
    producer = Producer(p,request)
    prior_ref = p['previous_measured_run']
    prior_path = strict.fixed([prior_ref['path'],prior_ref['sha256']])
    check(prior_path.stat().st_size == prior_ref['bytes'], 'Different received predecessor bytes')
    prior = json.loads(prior_path.read_bytes())
    core.baseline_from_receipt(prior)
    a.out.mkdir(parents=True,exist_ok=True)
    evidence = dict(schema=SCHEMA,entry=own,request=request,archive=p['archive'],
        evidence_origin='Actual outer producer ZIP, after the original whole-archive byte check.',
        source_integrations_performed=0,equilibrium_solves_performed=0,
        evidence_read_complete=False,central_directory=None,error=None)
    audit = strict.Compatibility(evidence)
    verify, verify_patch = changed_function(physical.verify_search,
        [("target==1.e-4*alpha*m['slope_Nmm']", "target_audit.compatible(z,it,alpha,m,v,dec)")],
        dict(target_audit=audit))
    def with_evidence(z,marker,model,initial,shape,source,result,out):
        core.collect_evidence(z,p,evidence)
        strict.write(a.out/core.EVIDENCE,evidence)
        verify(z,marker,model,initial,shape,source,result,out)
        producer.records(z,marker,result)
    physical_run, physical_patch = changed_function(physical.run, [
        ("plan=signed(p['producer_plan'])", "plan=quality_contract.inner"),
        ("+'-1-'+job['name']", "+'-'+str(quality_contract.attempt)+'-'+job['name']"),
        ("with ZipFile(pack) as z:\n", "with ZipFile(pack) as z:\n                quality_contract.opened(z,result)\n"),
        ("script=p['producer'][1]", "script=quality_contract.legacy_ref[1]")],
        dict(quality_contract=producer,verify_search=with_evidence))
    upstream_run, upstream_patch = changed_function(original.run,
        [("registered = physical_reader.signed(p['producer_plan'])", "registered = quality_inner")],
        dict(quality_inner=producer.inner,baseline_from_receipt=core.baseline_from_receipt))
    returned,error=False,None
    try:
        with patch.object(physical,'run',physical_run):
            upstream_run(a)
        returned=True
    except Exception as exc:
        error=dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc())
        raise
    finally:
        evidence_ref=strict.write(a.out/core.EVIDENCE,evidence)
        producer.report.update(adapted_reader_returned=returned,error=error,
            code_adaptations=[verify_patch,physical_patch,upstream_patch])
        producer_ref=core.write_audit(a.out/OUTER_AUDIT,producer.report,
            ('quality_directions','quality_trials'))
        arithmetic=dict(schema=SCHEMA,entry=own,request=request,physical_archive=p['archive'],
            actual_quality_producer=producer_ref,in_archive_evidence=evidence_ref,
            compatibility_implementation=core.STRICT,adapted_reader_returned=returned,error=error,
            old_files_modified=False,physical_armijo_modified=False,
            stationarity_tolerance_modified=False,convergence_threshold_modified=False,**audit.report())
        audit_ref=core.write_audit(a.out/core.AUDIT,arithmetic)
        output=a.out/strict.OUTPUT
        if output.is_file():
            summary=json.loads(output.read_bytes())
            check(summary.get('physical_archive')==p['archive'], 'Different actual outer output archive')
            summary['floating_point_source_audit']=dict(schema=SCHEMA,entry=own,request=request,
                compatibility_implementation=core.STRICT,in_archive_evidence=evidence_ref,audit=audit_ref,
                adapted_reader_returned=returned,error=error,exact_target_mismatches=len(audit.rows),
                compatible_target_checks=audit.completed_compatibility_checks,
                unrecorded_runtime_slope_reproduced=False,physical_decisions_modified=False)
            summary['actual_quality_producer']=dict(source=producer_ref,worker=WORKER,
                request=p['producer_plan'],job=p['producer_job'],
                original_inner_worker=producer.legacy_ref,records_verified=producer.report['quality_records_verified'],
                outer_stop=producer.report['actual_outer_stop'],
                native_cycle_delivery=producer.report['native_cycle_delivery'])
            summary['document_generators']=list(summary.get('document_generators',[]))+[core.STRICT,CORE,own]
            strict.write(output,summary)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','out','grid-dir'):
        cli.add_argument('--'+name,required=True,type=Path)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
