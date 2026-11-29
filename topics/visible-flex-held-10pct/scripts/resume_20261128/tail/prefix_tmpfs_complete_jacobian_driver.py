#!/usr/bin/env python3
"""Run frozen ef490 with additional full-residency tmpfs resource gates.

Usage: this_entry --tmpfs-root /tmp/fresh-private-root -- <original ef490 args>
The original outdir must be a fresh direct child of that root.  The original
arguments, complete model/Jacobian/QR arithmetic and scientific gates are not
edited.  No filesystem, swap, memory-limit or source setting is changed.
"""
import argparse
import json
from pathlib import Path
import sys
import zipfile

HERE = Path(__file__).resolve().parent
DESIGN = HERE.parent/'design'
ANALYTIC = HERE.parent/'analytic'
sys.path[:0] = [str(HERE), str(DESIGN), str(ANALYTIC), str(HERE.parent)]
import tmpfs_complete_prefix_budget as joint
import prefix_complete_jacobian_integral_driver as original
import complete_streamed_jacobian_memory_budget as budget
import complete_streamed_csr_disk_policy_v2 as assembly
import complete_factor_mmap as allocator

SCHEMA = 'original-integral64-complete-prefix-with-additional-tmpfs-joint-gates-v1'
EXPECTED = {
    DESIGN/'prefix_complete_jacobian_integral_driver.py':
        'ef4906f66d024aefcabce211d2d4ba5333e64dd3fe99b0e638957401fe89dbad',
    DESIGN/'prefix_complete_jacobian_event_driver.py':
        'b231215d60dacc791ea0be3b340569ca45ce7f903897c860efa1b5621e272c5a',
    DESIGN/'prefix_complete_jacobian_lifetime_driver.py':
        '898f87f9001d932a30ed67156af58b15bb08074e380a6a78179d196f387fa50c',
    DESIGN/'prefix_complete_jacobian_qr_driver.py':
        '14c28771e75c5a4ae4830046aa6a358e77d33225209984736ea856f0df9a3324',
    DESIGN/'prefix_complete_jacobian_budget_driver.py':
        '3fa5cdd8df4615d66c244cedeb3966094c928a1ae53239c14a13863f276490f5',
    DESIGN/'complete_streamed_jacobian_memory_budget.py':
        '650469736ff577aa6aecf89519b1148a0d29f32c9a33450c8173c34ab5f9438a',
    ANALYTIC/'complete_streamed_csr_disk_policy_v2.py':
        'ef3c5344c1ccaebd22e895d7d5ecc2b1303831974648ce0166e019ba90e56576',
    ANALYTIC/'material_core_integral_row_batches.py':
        'eef095afe2bf520158455c05806c123d633c64cebdc057634182934f8c38c5d8',
}


def source_contract():
    for path, expected in EXPECTED.items():
        if joint.sha(path) != expected:
            raise ValueError('The frozen delegated resource source changed: '+str(path))
    qr = original.previous.previous.original
    if (qr.budget is not budget or qr.assembly is not assembly
            or qr.allocator is not allocator or qr.storage_driver.budget is not budget
            or qr.storage_driver.assembly is not assembly
            or qr.storage_driver.allocator is not allocator):
        raise ValueError('The actual original complete resource module identities differ')
    if (assembly.AdoptedBeforeQRMappedBlockQR.__init__.__globals__
            ['CompleteCSRBeforeQRStore'] is not assembly.adopt_store_for_before_qr):
        raise ValueError('The same-CSR original adoption callback identity differs')
    contract = assembly.contract()
    sources = {str(path.resolve()): value for path, value in EXPECTED.items()}
    sources.update(contract['frozen_dependency_hashes'])
    for path in (Path(__file__), Path(joint.__file__)):
        sources[str(path.resolve())] = joint.sha(path)
    # Bind actual loaded repository source dependencies without retaining any
    # module/model object in the receipt.  No package directory is copied.
    for module in tuple(sys.modules.values()):
        filename = getattr(module, '__file__', None)
        if filename:
            path = Path(filename).resolve()
            if HERE.parent in path.parents and path.suffix == '.py' and path.is_file():
                sources[str(path)] = joint.sha(path)
    return dict(schema=SCHEMA, source_hashes=sources,
        storage_owner_contracts={
            'mapped-complete-J-partials': dict(
                entry_sha256=EXPECTED[DESIGN/'prefix_complete_jacobian_budget_driver.py'],
                provider_sha256=EXPECTED[ANALYTIC/'complete_streamed_csr_disk_policy_v2.py'],
                original_batch_source_sha256=assembly.original_partials.EXPECTED_ORIGINAL),
            'complete-jacobian-storage': dict(
                entry_sha256=EXPECTED[ANALYTIC/'complete_streamed_csr_disk_policy_v2.py']),
            'mapped-factor-storage': dict(
                entry_sha256=EXPECTED[DESIGN/'prefix_complete_jacobian_qr_driver.py'],
                helper_sha256=EXPECTED[ANALYTIC/'complete_streamed_csr_disk_policy_v2.py'])},
        original_code_identity=contract['code_identity'],
        original_mathematics_and_resource_gates_retained=True,
        additional_budget_schema=joint.SCHEMA,
        extra_journal_capacity_bytes=joint.JOURNAL_ALLOWANCE,
        no_core_or_Jacobian_or_BVP_run_by_source_description=True)


def option(args, key, default=None):
    if args.count(key) > 1 or any(value.startswith(key+'=') for value in args):
        raise ValueError('Use exactly one separate original option value: '+key)
    if key not in args:
        if default is not None:
            return default
        raise ValueError('The complete literal-restart entry requires '+key)
    index = args.index(key)
    if index+1 == len(args):
        raise ValueError('Missing original option value: '+key)
    return args[index+1]


def initial_context(args):
    """Read only NPY headers, not scientific arrays or a reconstructed model."""
    import numpy as np
    from numpy.lib import format as fmt
    path = Path(option(args, '--literal-nodal-restart')).resolve(strict=True)
    if Path(option(args, '--raw-restart')).resolve(strict=True) != path:
        raise ValueError('The complete original raw and literal restarts must coincide')
    headers = {}
    with zipfile.ZipFile(path) as archive:
        for name in ('x.npy', 'y.npy', 'p.npy', 'pscale.npy'):
            with archive.open(name) as stream:
                version = fmt.read_magic(stream)
                if version == (1, 0):
                    shape, order, dtype = fmt.read_array_header_1_0(stream)
                elif version == (2, 0):
                    shape, order, dtype = fmt.read_array_header_2_0(stream)
                else:
                    raise ValueError('Use the actual supported original binary64 NPY header')
            if dtype != np.dtype('float64') or order:
                raise ValueError('The actual complete restart must have original C-order binary64 arrays')
            headers[name] = list(shape)
    k = int(option(args, '--modes'))
    n = 3*k+1
    if len(headers['x.npy']) != 1:
        raise ValueError('The full literal radial grid header is invalid')
    m = headers['x.npy'][0]
    if headers != {'x.npy': [m], 'y.npy': [n, m], 'p.npy': [k], 'pscale.npy': [k-1]}:
        raise ValueError('Full state, parameters, scale and radial headers disagree')
    if int(option(args, '--rhs-block')) != 8:
        raise ValueError('This entry retains the original complete radial block eight')
    memory = budget.memory()
    baseline = max(float(option(args, '--memory-baseline-mib', '180.7109375')),
                   memory['current_process_rss_bytes']/budget.MIB)
    estimate = budget.budget(n, m, k, baseline_mib=baseline,
        misc_mib=float(option(args, '--memory-misc-mib', '64')),
        external_mib=float(option(args, '--memory-external-margin-mib', '512')),
        jacobian_block=8, assembly_block=int(option(args, '--assembly-block', '16')),
        max_nodes=int(option(args, '--max-nodes')),
        minimum_disk_reserve_mib=float(option(args, '--storage-disk-margin-mib', '128')))
    return estimate, dict(literal_restart=joint.ref(path), NPY_headers=headers,
        no_array_values_loaded_or_core_constructed=True,
        original_nodes_option_not_used_to_truncate_actual_restart=True,
        initial_estimate_is_replaced_at_every_original_actual_pre_J_budget=True)


def install_hooks(guard):
    """External resource hooks preserve all contract-checked code objects."""
    assembly.contract()
    changes = []
    state = dict(installed=False, restored=False, restoration_conflicts=[],
        exact_original_return_objects_preserved=True,
        no_blocking_gate_before_original_collect_and_trim=True,
        all_protected_numerical_code_objects_original=True)

    def replace(namespace, name, value):
        before = namespace[name]
        namespace[name] = value
        changes.append((namespace, name, before, value))

    class_changes = []
    def restore():
        if state['restored']:
            raise RuntimeError('Owned tmpfs resource hooks were already restored')
        for cls, name, before, installed in reversed(class_changes):
            if getattr(cls, name) is not installed:
                state['restoration_conflicts'].append(cls.__name__+'.'+name)
            else:
                setattr(cls, name, before)
        for namespace, name, before, installed in reversed(changes):
            if namespace.get(name) is not installed:
                state['restoration_conflicts'].append(name)
            else:
                namespace[name] = before
        state['restored'] = not state['restoration_conflicts']
        assembly.contract()
        if not state['restored']:
            raise RuntimeError('A tmpfs resource hook was changed by another owner')

    try:
        old_budget, old_memory = budget.budget, budget.memory
        def actual_budget(*args, **kwargs):
            value = old_budget(*args, **kwargs)
            guard.bind_estimate(value)
            guard.gate('actual_current_mesh_pre_J')
            return value
        def memory():
            value = old_memory()
            guard.observe_original_memory(value)
            return value
        replace(budget.__dict__, 'budget', actual_budget)
        replace(budget.__dict__, 'memory', memory)

        old_trim = allocator.collect_and_trim
        def trimmed(*args, **kwargs):
            value = old_trim(*args, **kwargs)
            guard.gate('after_original_collect_and_trim')
            return value
        # The original mapped methods and the declared factor body also carry
        # frozen aliases.  Only aliases to the exact same original function are
        # replaced; no method, arithmetic body or code-identity target is edited.
        trim_namespaces = [allocator.__dict__, assembly.mapped.__dict__,
            assembly._FACTOR_INIT.__globals__, assembly._ASSEMBLED_INIT.__globals__]
        seen = set()
        for namespace in trim_namespaces:
            if id(namespace) not in seen and namespace.get('collect_and_trim') is old_trim:
                seen.add(id(namespace))
                replace(namespace, 'collect_and_trim', trimmed)
        state['actual_original_trim_aliases_hooked'] = len(seen)

        pair = assembly.original_partials._FullPartialPair
        original_pair_create = pair.create
        def pair_create(self):
            n, _, m = self.shapes[0]
            k = self.shapes[1][1]
            guard.check_dimensions(n, m, k, midpoint=True)
            guard.check_directory(self.directory.parent, 'mapped-complete-J-partials')
            guard.gate('before_complete_partial_allocation')
            value = original_pair_create(self)
            guard.gate('after_complete_partial_allocation')
            return value
        # Class dictionaries are read-only mapping proxies, hence the small
        # attribute wrapper below.  It retains functions/classes, never a store.
        def replace_method(cls, name, function):
            before = getattr(cls, name)
            setattr(cls, name, function)
            class_changes.append((cls, name, before, function))
        replace_method(pair, 'create', pair_create)

        original_CSR_init = assembly.AssembledCSRStore.__init__
        def CSR_init(self, n, m, k, directory, **kwargs):
            guard.check_dimensions(n, m, k)
            guard.check_directory(directory, 'complete-jacobian-storage')
            guard.gate('before_complete_CSR_allocation')
            value = original_CSR_init(self, n, m, k, directory, **kwargs)
            guard.gate('after_complete_CSR_allocation')
            return value
        replace_method(assembly.AssembledCSRStore, '__init__', CSR_init)

        original_factor_init = assembly.ReclaimedCompleteFactorStore.__init__
        def factor_init(self, factor, directory, **kwargs):
            guard.check_directory(directory, 'mapped-factor-storage')
            guard.gate('before_complete_factor_allocation')
            value = original_factor_init(self, factor, directory, **kwargs)
            guard.gate('after_complete_factor_allocation')
            return value
        replace_method(assembly.ReclaimedCompleteFactorStore, '__init__', factor_init)

        adoption = assembly.AdoptedBeforeQRMappedBlockQR.__init__.__globals__
        old_adopt = adoption['CompleteCSRBeforeQRStore']
        def adopt(*args, **kwargs):
            callback = kwargs.get('before_factorization')
            if not callable(callback):
                raise ValueError('The actual original before-QR resource callback must remain present')
            def recursive_gate(observed):
                guard.gate('before_original_recursive_QR_gate')
                value = callback(observed)
                guard.gate('after_original_recursive_QR_gate')
                return value
            kwargs['before_factorization'] = recursive_gate
            return old_adopt(*args, **kwargs)
        replace(adoption, 'CompleteCSRBeforeQRStore', adopt)
        assembly.contract()
        state['installed'] = True
        state['global_alias_hooks'] = len(changes)
        state['storage_boundary_method_hooks'] = len(class_changes)

    except BaseException:
        restore()
        raise
    return state, restore


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tmpfs-root', type=Path)
    parser.add_argument('--poll-seconds', type=float, default=5.)
    parser.add_argument('--describe', action='store_true')
    parser.add_argument('original_arguments', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    contract = source_contract()
    if args.describe:
        print(json.dumps(contract, indent=2, allow_nan=False), flush=True)
        return
    if args.tmpfs_root is None:
        parser.error('--tmpfs-root is required')
    rest = args.original_arguments
    if not rest or rest[0] != '--':
        parser.error('Pass the unchanged original arguments after --')
    rest = rest[1:]
    out = Path(option(rest, '--outdir'))
    estimate, initial = initial_context(rest)
    actual_command = list(sys.argv)
    delegated = [str(Path(original.__file__).resolve()), *rest]
    guard = joint.JointBudget(args.tmpfs_root, out, memory_reader=budget.memory,
        initial_estimate=estimate, source_hashes=contract['source_hashes'],
        actual_command=actual_command, delegated_command=delegated,
        input_references=initial, storage_owner_contracts=contract['storage_owner_contracts'],
        poll_seconds=args.poll_seconds)
    restore = None
    hook_state = None
    status = 'additional_resource_entry_started'
    exception = None
    previous_argv = sys.argv
    try:
        guard.gate('initial_full_tmpfs_residency_before_original_entry')
        hook_state, restore = install_hooks(guard)
        guard.record('additional_owned_resource_hooks_installed', hook_state=hook_state,
                     original_code_identity=assembly.contract()['code_identity'])
        sys.argv = delegated
        value = original.main()
        status = 'delegated_original_entry_returned_no_scientific_acceptance_inferred'
        return value
    except BaseException as error:
        status = 'delegated_or_additional_resource_entry_interrupted_or_failed'
        exception = type(error).__module__+'.'+type(error).__qualname__+': '+str(error)[:2048]
        raise
    finally:
        sys.argv = previous_argv
        try:
            if restore is not None:
                restore()
        finally:
            restored = restore is None or hook_state['restored']
            guard.finish(status, hooks_restored=restored, exception=exception)
            print(json.dumps(dict(schema=SCHEMA, status=status,
                resource_receipt=str(guard.directory/'execution.json'),
                sha256=joint.sha(guard.directory/'execution.json'),
                accepted_BVP_inferred=False)), flush=True)


if __name__ == '__main__':
    main()
