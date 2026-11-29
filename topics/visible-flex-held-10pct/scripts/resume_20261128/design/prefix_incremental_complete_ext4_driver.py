#!/usr/bin/env python3
"""Original full material Newton chain with explicit incremental page storage.

The actual ordinary-disk owner, immutable command and full literal initializer
gates are retained. The original complete partial/CSR assembly, QR arithmetic,
residual/refinement, strict BVP/metric gates, integral row adapter, dead-array
lifetime, one-shot initial RHS matcher and optional read-only captures remain.

Only the explicit factor storage class and its full phase scheduling estimate
are selected in the original full-J entry. Both are separately named sources.
The former full-warm RAM-policy label is not reused. No retained matrix, tmpfs
credit, truncated direction or altered original model is introduced.
"""
import datetime
import hashlib
import inspect
import json
from pathlib import Path
import sys
import textwrap
import time
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'analytic')]
import prefix_complete_ext4_stage_rhs_driver as old_rhs
import complete_incremental_active_page_factor as active
import incremental_complete_jacobian_memory_budget as selected_budget

SCHEMA = 'ordinary-ext4-original-full-J-incremental-active-pages-v1'
ordinary = old_rhs.ordinary
integral = ordinary.integral
event = integral.previous
qr = event.previous.original
storage_driver = qr.storage_driver
EXPECTED = {
    old_rhs: 'ad313e462c1dfe04014656bedc8529d4b83b3dbb33d48d6c00186b6c7a4246f0',
    ordinary: 'c9ed631a35985d98184fda4d5448f5eab55e4f1adb82b085612eb8998e5035c4',
    integral: 'ef4906f66d024aefcabce211d2d4ba5333e64dd3fe99b0e638957401fe89dbad',
    event: 'b231215d60dacc791ea0be3b340569ca45ce7f903897c860efa1b5621e272c5a',
    qr: '14c28771e75c5a4ae4830046aa6a358e77d33225209984736ea856f0df9a3324',
    storage_driver: '3fa5cdd8df4615d66c244cedeb3966094c928a1ae53239c14a13863f276490f5',
    active: '7633d6864621e97cb2df968e27172f89733e4337ba7c1e7ddb11d5294b2d27fc',
    selected_budget: '8593fa9cb7259a6fbfdb7af13ade51138d40a695699b9e1cec2499c69e36c4f3',
}
DERIVATIONS = {}


def sha(path):
    return ordinary.sha(path)


def ref(path):
    return ordinary.reference(path)


def sources():
    for module, expected in EXPECTED.items():
        if sha(module.__file__) != expected:
            raise ValueError('An explicit complete execution dependency changed: ' + module.__file__)
    return {str(Path(module.__file__).resolve()): digest for module, digest in EXPECTED.items()}


def derive(label, source, edits, namespace):
    changed = source
    for before, after in edits:
        if changed.count(before) != 1:
            raise ValueError('The exact frozen execution anchor changed: ' + label)
        changed = changed.replace(before, after)
    inverse = changed
    for before, after in reversed(edits):
        if inverse.count(after) != 1:
            raise ValueError('The declared execution-source selection is ambiguous: ' + label)
        inverse = inverse.replace(after, before)
    if inverse != source:
        raise ValueError('An undeclared original execution-body change was introduced')
    scope = dict(namespace)
    exec(compile(changed, '<original-full-stage-incremental-' + label + '>', 'exec'), scope)
    DERIVATIONS[label] = dict(
        original_body_sha256=hashlib.sha256(source.encode()).hexdigest(),
        selected_body_sha256=hashlib.sha256(changed.encode()).hexdigest(),
        exact_metadata_or_provider_changes=[dict(before=a, after=b) for a, b in edits],
        inverse_restores_the_entire_original_body=True)
    return scope


def install_resource_choices(record):
    """Owned module references only; no model, matrix or allocation call."""
    sources()
    choices = ((qr, 'assembly', active.disk_policy, active),
               (qr, 'budget', selected_budget.original, selected_budget),
               (storage_driver, 'budget', selected_budget.original, selected_budget))
    if any(getattr(module, name) is not before for module, name, before, _ in choices):
        raise ValueError('The original complete resource namespaces are already modified')
    installed = []
    try:
        for module, name, before, after in choices:
            setattr(module, name, after)
            installed.append((module, name, before, after))
    except BaseException:
        for module, name, before, after in reversed(installed):
            if getattr(module, name) is after:
                setattr(module, name, before)
        raise
    record['actual_owned_resource_selections'] = [dict(
        namespace=module.__name__, attribute=name,
        original_source=ref(before.__file__), selected_source=ref(after.__file__))
        for module, name, before, after in installed]
    record['resource_choices_installed'] = True

    def restore():
        errors = []
        for module, name, before, after in reversed(installed):
            if getattr(module, name) is after:
                setattr(module, name, before)
            else:
                errors.append(module.__name__ + '.' + name + ': owned selection changed')
        restored = all(getattr(module, name) is before for module, name, before, _ in installed)
        record['actual_owned_resource_choices_restored'] = restored and not errors
        record['resource_restore_errors'] = errors
        if not restored or errors:
            raise RuntimeError('The actual owned complete resource choices did not restore')
    return restore


def verify_returned_storage_records(out):
    """Read original scalar trace receipts; never repeat any matrix audit."""
    trace = out.with_name(out.name + '-csr-prefactor-mapped.jsonl')
    if not trace.is_file():
        raise ValueError('The delegated original complete QR trace is missing')
    counts = dict(returned_complete_factors=0, complete_solve_trace_returns=0,
                  complete_factor_passes_at_last_return=0)
    with trace.open() as stream:
        for line in stream:
            row = json.loads(line)
            if row.get('event') not in ('complete_adopted_CSR_and_QR_mapped_return',
                                       'complete_mapped_solve_return_or_exception'):
                continue
            factor = row['factor_component_storage']
            actual = row['original_QR_stats']
            policy = factor.get('active_page_policy', {})
            records = actual['nodes'] - 2
            if (policy.get('source_sha256') != EXPECTED[active]
                    or actual.get('complete_incremental_active_page_source_sha256') != EXPECTED[active]
                    or factor.get('complete_records_mapped') != records
                    or factor.get('complete_arrays_mapped') != 4*records+6
                    or factor.get('original_QR_constructor_returned') is not True
                    or factor.get('complete_record_inventory_verified') is not True
                    or factor.get('complete_endpoint_inventory_verified') is not True
                    or row['CSR_storage'].get('second_complete_CSR_copy_created') is not False):
                raise ValueError('A returned complete factor does not have the actual new storage identity')
            if row['event'] == 'complete_adopted_CSR_and_QR_mapped_return':
                counts['returned_complete_factors'] += 1
            else:
                passes = policy['complete_factor_passes_returned']
                if (policy['record_forward_releases'] != passes*records
                        or policy['record_backward_releases'] != passes*records
                        or policy['endpoint_pass_releases'] != passes):
                    raise ValueError('The returned complete original solve has an incomplete page-pass receipt')
                counts['complete_solve_trace_returns'] += 1
                counts['complete_factor_passes_at_last_return'] = passes
    return dict(trace=ref(trace), **counts, zero_J_original_return_is_allowed=True,
        only_actual_returned_storage_receipts_checked=True,
        no_scientific_acceptance_or_RSS_improvement_inferred=True)


def run_original_integral():
    """Actual ef490 call with explicit, temporary complete resource choices."""
    out = Path(ordinary.option(sys.argv, '--outdir')).resolve()
    if not out.parent.is_dir() or ordinary.filesystem_magic(out.parent) != 0xEF53:
        raise ValueError('This full phase policy requires an actual ordinary ext4 owner root')
    receipt = out.parent / 'incremental-complete-resource-execution.json'
    if receipt.exists():
        raise FileExistsError(receipt)
    before_argv = sys.argv
    started = time.monotonic()
    record = dict(schema=SCHEMA, status='starting_original_integral_full_Newton_entry',
        source=ref(__file__), source_hashes=sources(), actual_provider_argv=list(sys.argv),
        delegated_original_integral_argv=[str(Path(integral.__file__).resolve()), *sys.argv[1:]],
        source_derivations=DERIVATIONS, complete_storage_contract=active.contract(),
        original_scientific_arguments_changed=False,
        original_complete_partial_CSR_and_all_unknowns_retained=True,
        original_full_warm_RAM_policy_selected=False,
        actual_incremental_active_page_RAM_policy_selected=True,
        old_nonlinear_miscellaneous_external_allowances_retained=True,
        all_original_complete_arrays_and_refinement_checks_retained=True,
        actual_ordinary_filesystem_magic=ordinary.filesystem_magic(out.parent),
        tmpfs_or_logical_mapped_RAM_credit_bytes=0,
        numerical_original_entry_called=False, accepted_BVP_inferred=False,
        resource_choices_installed=False, actual_owned_resource_choices_restored=False,
        started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())

    def save():
        temporary = receipt.with_suffix('.json.tmp')
        temporary.write_text(json.dumps(record, indent=2, allow_nan=False)+'\n')
        temporary.replace(receipt)

    restore = None
    save()
    try:
        restore = install_resource_choices(record)
        sys.argv = [str(Path(integral.__file__).resolve()), *before_argv[1:]]
        record['numerical_original_entry_called'] = True
        save()
        result = integral.main()
        record['returned_storage_trace_check'] = verify_returned_storage_records(out)
        record['status'] = 'original_complete_Newton_entry_returned_with_incremental_storage'
        record['actual_original_return_value'] = result
        return result
    except BaseException as error:
        record.update(status='original_complete_Newton_entry_interrupted_or_failed',
            actual_exception=dict(type=type(error).__name__, message=str(error)))
        raise
    finally:
        try:
            if restore is not None:
                restore()
        finally:
            sys.argv = before_argv
            record.update(seconds=time.monotonic()-started,
                finished_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
            save()


def build_entry():
    """Reuse actual ordinary/RHS/observer bodies with named provider views.

    These API views are defined by this file. Their __file__ points to this
    real source; no synthetic pathname, copied fake module or old identity is
    supplied. Their predecessor is the actual unchanged b231 entry.
    """
    sources()
    provider = SimpleNamespace(__file__=__file__, main=run_original_integral,
                               previous=event)
    stage_edits = [
        ("kind='ordinary_ext4_fresh_complete_material_stage_entry'",
         "kind='ordinary_ext4_fresh_complete_incremental_material_stage_entry'"),
        ("delegated_original_integral_command=[sys.executable, '-u', str(Path(integral.__file__).resolve()), *scientific],",
         "delegated_original_integral_command=[sys.executable, '-u', str(Path(_frozen_integral.__file__).resolve()), *scientific],\n"
         "        actual_integral_resource_provider=dict(source=reference(integral.__file__), in_process=True, callable='run_original_integral'),"),
        ('original_full_RAM_disk_and_scientific_gates_unchanged=True,',
         'original_complete_system_and_scientific_gates_unchanged=True,\n'
         '        original_full_warm_RAM_policy_unchanged=False,\n'
         '        explicit_incremental_budget_source=reference(_selected_budget.__file__),\n'
         '        explicit_incremental_storage_source=reference(_selected_storage.__file__),\n'
         '        original_full_partial_CSR_disk_capacity_and_all_allowances_retained=True,'),
        ("status='ordinary_fresh_complete_stage_metadata_ready_no_BVP'",
         "status='ordinary_incremental_complete_stage_metadata_ready_no_BVP'"),
    ]
    stage_namespace = dict(ordinary.main.__globals__)
    stage_namespace.update(__file__=__file__, __doc__=__doc__, integral=provider,
        EXPECTED_INTEGRAL=sha(__file__), _selected_budget=selected_budget,
        _selected_storage=active, _frozen_integral=integral)
    stage_main = derive('ordinary_owner_and_complete_literal_input',
        inspect.getsource(ordinary.main), stage_edits, stage_namespace)['main']
    stage = SimpleNamespace(__file__=__file__, main=stage_main, integral=provider,
        sha=ordinary.sha, option=ordinary.option)
    observer_edits = [
        ("previous_path = HERE/'prefix_complete_ext4_stage_driver.py'",
         'previous_path = Path(_incremental_entry_file)'),
        ("previous = importlib.import_module('prefix_complete_ext4_stage_driver')",
         'previous = _incremental_ordinary_provider'),
    ]
    observer_namespace = dict(old_rhs._NAMESPACE)
    observer_namespace.update(__file__=__file__, __doc__=__doc__,
        EXPECTED_PREVIOUS=sha(__file__), _incremental_entry_file=__file__,
        _incremental_ordinary_provider=stage)
    core_main = derive('unchanged_optional_core_observer', old_rhs._DERIVED,
        observer_edits, observer_namespace)['main']
    rhs_namespace = dict(old_rhs.main.__globals__)
    rhs_namespace.update(__file__=__file__, __doc__=__doc__, ordinary=stage,
                         core_main=core_main)
    return derive('unchanged_one_shot_RHS_and_existing_table_capture',
        textwrap.dedent(inspect.getsource(old_rhs.main)), [], rhs_namespace)['main']


def describe():
    build_entry()
    return dict(schema=SCHEMA, scope=__doc__, source=ref(__file__), source_hashes=sources(),
        source_derivations=DERIVATIONS, actual_storage_contract=active.description(),
        same_complete_original_scientific_arguments_and_gates=True,
        ordinary_ext4_only=True, previous_waiter_or_numerical_entry_touched=False,
        complete_partial_CSR_factor_disk_capacity_retained=True,
        old_full_warm_RAM_phase_formula_reused=False,
        old_full_nonlinear_miscellaneous_external_allowances_retained=True,
        cleanup_after_true_join_uses_original_owner_entry_sha256=EXPECTED[qr],
        no_matrix_core_QR_J_native_or_BVP_called=True)


def main():
    if sys.argv[1:] == ['--describe']:
        print(json.dumps(describe(), indent=2, allow_nan=False))
        return 0
    return build_entry()()


if __name__ == '__main__':
    sys.exit(main())
