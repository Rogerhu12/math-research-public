"""Read one real return-105 continuation ZIP with its own signed-vector evidence.

The original current-field, source, face, decision and accepted-prefix checks
remain in force. Exact target equality remains first; the unchanged signed
binary64 compatibility class handles only the same mismatches as before.
"""
import argparse
from fractions import Fraction
from hashlib import sha256
import inspect
import json
from pathlib import Path
import sys
import traceback
from unittest.mock import patch

import read_H040_fixed_sync_return105_material_decisions_with_strict_binary64_source_audit_4f20805d as strict

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-return105-continuation-with-same-archive-target-evidence-v1'
STRICT = ['scripts/read_H040_fixed_sync_return105_material_decisions_with_strict_binary64_source_audit_4f20805d.py',
          'bfb3ae94e4e6b77449f3f8c035f10b1078ded8ac296fc740dbc39ef613786cd7']
COMPACT = ['scripts/receive_H040_fixed_sync_return105_current_field_and_measured_material_search_after_397_tiles_4f20805d.py',
           '1e20393309d5b9aa881a6fc2601382eb852b1fc0e99133301c78c7b861e0aa60']
PREVIOUS = ['scripts/read_H040_fixed_sync_return105_actual_stop_and_material_field_changes_after_tile_1722_4f20805d.py',
            'aab24adb3512f240e1607736c89bd824f920297602906a1f11a03a2e3410e6ba']
EVIDENCE = 'H040_return105_current_archive_signed_vector_evidence.json'
AUDIT = 'H040_return105_current_archive_target_compatibility_audit.json'
LOG = 'positive_source_trials.jsonl'
original = strict.original
physical = strict.physical
check = strict.check


def entry():
    return [str(HERE.relative_to(BASE)), strict.digest(HERE)]


def baseline_from_receipt(prior):
    """Use the actual signed predecessor, retaining the original prefix shape."""
    current = prior['current']
    direction = prior['latest_direction']
    trial = direction['trials'][-1]
    steps = prior['accepted_steps']
    check(prior['source_read_complete'] is True and prior['accepted_prefix_matches'] is True and
          len(steps) > 0 and [s['i'] for s in steps] == list(range(len(steps))) and
          steps[-1]['x'] == current['x'] == direction['parent_x'] and
          current['d'] == direction['d'] == trial['d'] and direction['i'] == len(steps) and
          0 <= trial['uniform']['done'] <= trial['uniform']['total'] == 2218 and
          trial['decision'] is None, 'Different received return-105 continuation predecessor')
    return {'persisted': {'actual_updates': [original.compact.fields(s, 'i x d alpha residual shift')
                                            for s in steps]},
            'directions': [direction]}


def collect_evidence(z, p, document):
    """Read only this already byte-verified physical ZIP; no source evaluations."""
    names = z.namelist()
    check(len(names) == len(set(names)), 'Duplicate current physical archive member')
    document['central_directory'] = dict(member_count=len(names),
        sorted_names_sha256=sha256(strict.encoded(sorted(names))).hexdigest(),
        log_present=(LOG in names), jsonl_names=sorted(n for n in names if n.endswith('.jsonl')))
    document['trial_log'] = None
    if LOG in names:
        data = z.read(LOG)
        document['trial_log'] = dict(member=LOG, bytes=len(data), sha256=sha256(data).hexdigest(),
            use='Actual presence and bytes only; no unrecorded runtime slope is inferred.')
    name = 'return105_direction_history/21/direction.npz'
    m, arrays, ref = physical.bank(z, name, dict(x=(657,), d=(2,), gradient=(650,), delta=(650,)))
    check(m['i'] == 21 and (m['x'], m['d'], m['gradient'], m['delta']) ==
          tuple(physical.raw(arrays[k]) for k in ('x', 'd', 'gradient', 'delta')),
          'Different same-archive i21 direction identity')
    for key in ('delta', 'gradient'):
        v = arrays[key]
        check(v.dtype.kind == 'f' and v.dtype.itemsize == 8 and v.shape == (650,) and
              strict.np.isfinite(v).all(), 'Different signed binary64 i21 array')
    products = [strict.exact(x) * strict.exact(y)
                for x, y in zip(arrays['delta'], arrays['gradient'], strict=True)]
    document['original_arrays'] = dict(direction=ref, payload=m['payload'],
        arrays={k:dict(shape=list(v.shape), dtype=v.dtype.str, raw_sha256=physical.raw(v))
                for k, v in arrays.items()})
    document['exact_scalar_inputs'] = dict(terms=len(products),
        vector_pair=dict(member=ref, names=['delta', 'gradient'],
                         raw_sha256=[physical.raw(arrays['delta']), physical.raw(arrays['gradient'])]),
        dot=strict.rational(sum(products, Fraction())),
        sum_absolute_products=strict.rational(sum((abs(v) for v in products), Fraction())),
        scope='Exact rational summaries of these saved binary64 vectors; no material integration.')
    document['evidence_read_complete'] = True


def write_audit(path, report, large_fields=('strict_compatibility_checks',)):
    """Keep oversized complete evidence in the artifact, with one small receipt."""
    body = strict.encoded(report)
    if len(body) < 100000:
        return strict.write(path, report)
    full = path.with_name(path.stem + '_full.npz')
    strict.np.savez_compressed(full, document_utf8=strict.np.frombuffer(body, dtype=strict.np.uint8))
    summary = {k:v for k,v in report.items() if k not in large_fields}
    summary.update({k:[] for k in large_fields if k in report})
    summary['external_record_counts'] = {k:len(report[k]) for k in large_fields if k in report}
    summary['complete_evidence'] = dict(file=full.name, bytes=full.stat().st_size,
        sha256=strict.digest(full), document_bytes=len(body), document_sha256=sha256(body).hexdigest(),
        encoding='UTF-8 JSON stored as the uint8 document_utf8 array; allow_pickle=False.',
        destination='Numerical artifact only; this JSON is its small repository receipt.')
    return strict.write(path, summary)

def run(a):
    p = physical.signed([str(a.plan), a.plan_sha256])
    own = entry()
    check(p['schema'] == SCHEMA and p['entry'] == own and p['compatibility_reader'] == STRICT and
          p['producer'] == strict.WORKER and p['physical_reader'] == strict.PHYSICAL and
          p['compact_reader'] == COMPACT and p['previous_reader'] == PREVIOUS,
          'Different same-archive return-105 read request')
    for ref, module in [(STRICT, strict), (strict.UPSTREAM, original),
                        (strict.PHYSICAL, physical), (COMPACT, original.compact),
                        (PREVIOUS, physical.earlier)]:
        check(strict.fixed(ref) == Path(module.__file__).resolve(), 'Different imported source reader')
    strict.fixed(strict.WORKER)
    strict.fixed(strict.REPLAY)
    check((sys.float_info.radix, sys.float_info.mant_dig, sys.float_info.min_exp, sys.float_info.max_exp) ==
          (2, 53, -1021, 1024), 'Different Python binary64 format')
    check(p['archive'] and p['run_id'] and p['job_id'] and p['source_commit'],
          'A completed physical archive and its true execution are required')
    prior_ref = p['previous_measured_run']
    prior_path = strict.fixed([prior_ref['path'], prior_ref['sha256']])
    check(prior_path.stat().st_size == prior_ref['bytes'], 'Different signed predecessor size')
    prior = json.loads(prior_path.read_bytes())
    baseline = baseline_from_receipt(prior)
    predecessor = dict(source=prior_ref, accepted_count=len(baseline['persisted']['actual_updates']),
        current_x=prior['current']['x'], current_d=prior['current']['d'],
        direction=prior['latest_direction']['source'],
        i=prior['latest_direction']['i'],
        trial=prior['latest_direction']['trials'][-1]['source'],
        uniform=prior['latest_direction']['trials'][-1]['uniform'])
    a.out.mkdir(parents=True, exist_ok=True)
    request = [str(a.plan.resolve().relative_to(BASE)), a.plan_sha256]
    evidence = dict(schema=SCHEMA, entry=own, request=request, archive=p['archive'],
        evidence_origin='Read inside the original physical reader after its whole-ZIP bytes and SHA256 check.',
        source_integrations_performed=0, equilibrium_solves_performed=0,
        evidence_read_complete=False, central_directory=None, error=None)
    audit = strict.Compatibility(evidence)
    before = inspect.getsource(physical.verify_search)
    needle = "target==1.e-4*alpha*m['slope_Nmm']"
    replacement = "target_audit.compatible(z,it,alpha,m,v,dec)"
    check(before.count(needle) == 1, 'Different original target comparison')
    after = before.replace(needle, replacement)
    check(after.replace(replacement, needle) == before, 'Unexpected original science-reader change')
    scope = dict(physical.verify_search.__globals__, target_audit=audit)
    exec(compile(after, str(HERE) + '::same_archive_target_compatibility', 'exec'), scope)
    verified_search = scope['verify_search']
    def with_evidence(z, *args):
        try:
            collect_evidence(z, p, evidence)
            strict.write(a.out / EVIDENCE, evidence)
            return verified_search(z, *args)
        except Exception as exc:
            evidence['error'] = dict(type=type(exc).__name__, message=str(exc))
            strict.write(a.out / EVIDENCE, evidence)
            raise
    returned, error = False, None
    try:
        with patch.object(physical, 'verify_search', with_evidence), \
             patch.object(original, 'baseline_from_receipt', baseline_from_receipt):
            original.run(a)
        returned = True
    except Exception as exc:
        error = dict(type=type(exc).__name__, message=str(exc), trace=traceback.format_exc())
        raise
    finally:
        evidence_ref = strict.write(a.out / EVIDENCE, evidence)
        report = dict(schema=SCHEMA, entry=own, request=request, physical_archive=p['archive'],
            predecessor=predecessor, in_archive_evidence=evidence_ref,
            compatibility_implementation=STRICT, original_readers=[strict.UPSTREAM, strict.PHYSICAL, COMPACT],
            material_worker=strict.WORKER, native_solver=strict.REPLAY,
            adapted_reader_returned=returned, error=error,
            source_patch=dict(before=needle, after=replacement),
            predecessor_patch='Use the actual signed received prefix and current pending trial; keep compact.receive prefix comparison.',
            old_files_modified=False, physical_armijo_modified=False,
            stationarity_tolerance_modified=False, convergence_threshold_modified=False,
            **audit.report())
        audit_ref = write_audit(a.out / AUDIT, report)
        output = a.out / strict.OUTPUT
        if output.is_file():
            summary = json.loads(output.read_bytes())
            check(summary.get('physical_archive') == p['archive'], 'Different output archive before annotation')
            summary['floating_point_source_audit'] = dict(schema=SCHEMA, entry=own, request=request,
                compatibility_implementation=STRICT, in_archive_evidence=evidence_ref, audit=audit_ref,
                original_readers=[strict.UPSTREAM, strict.PHYSICAL, COMPACT],
                adapted_reader_returned=returned, error=error, exact_target_mismatches=len(audit.rows),
                compatible_target_checks=audit.completed_compatibility_checks,
                unrecorded_runtime_slope_reproduced=False, physical_decisions_modified=False)
            summary['received_predecessor'] = predecessor
            summary['document_generators'] = list(summary.get('document_generators', [])) + [STRICT, own]
            strict.write(output, summary)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'out', 'grid-dir'):
        cli.add_argument('--' + name, required=True, type=Path)
    cli.add_argument('--plan-sha256', required=True)
    run(cli.parse_args())
