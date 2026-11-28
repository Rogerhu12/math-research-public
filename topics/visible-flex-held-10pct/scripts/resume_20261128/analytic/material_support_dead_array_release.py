#!/usr/bin/env python3
"""Release two provably dead arrays in the unchanged full support provider.

The original angle product is no longer read once both trigonometric arrays
exist. The original sine array is no longer read after phi_p is computed.
Only these two local references are deleted at their last uses. All original
arithmetic, inverse iterations, full physical parameter columns, quadrature,
returned fields and cache behavior remain. No radial/angular regrouping,
projection, discarded derivative, or changed scientific gate is introduced.
"""
import argparse
import hashlib
import inspect
import json
import linecache
from pathlib import Path
import textwrap


EXPECTED_PROVIDER_MODULE_SHA = '1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def derive(original):
    before = textwrap.dedent(inspect.getsource(original))
    edits = (
        ('    co, si = np.cos(angle), np.sin(angle)\n',
         '    co, si = np.cos(angle), np.sin(angle)\n    del angle\n'),
        ('    phi_p = -(weight / m)[:, None] * si / rho[None, :]\n',
         '    phi_p = -(weight / m)[:, None] * si / rho[None, :]\n    del si\n'))
    after = before
    for old, new in edits:
        if after.count(old) != 1:
            raise RuntimeError('The original complete support-provider lifetime anchor changed')
        after = after.replace(old, new)
    restored = after
    for old, new in reversed(edits):
        if restored.count(new) != 1:
            raise RuntimeError('The explicit dead-reference release is ambiguous')
        restored = restored.replace(new, old)
    if restored != before:
        raise RuntimeError('An undeclared arithmetic edit was introduced')
    # A source check also prevents moving these del statements before a later
    # read if the source is ever changed without the frozen hash being checked.
    for name in ('angle', 'si'):
        suffix = after.split('    del '+name+'\n', 1)[1]
        import ast
        tree = ast.parse('def _later():\n'+''.join('    '+line+'\n' for line in suffix.splitlines()))
        if any(isinstance(node, ast.Name) and node.id == name and isinstance(node.ctx, ast.Load)
               for node in ast.walk(tree)):
            raise RuntimeError('The released array has a later original read: '+name)
    namespace = dict(original.__globals__)
    filename = str(Path(__file__).resolve())+'::unchanged_support_fields_two_dead_references'
    linecache.cache[filename] = (len(after), None, after.splitlines(keepends=True), filename)
    exec(compile(after, filename, 'exec'), namespace)
    modified = namespace[original.__name__]
    record = dict(adapter_sha256=sha(__file__),
        original_provider_module_sha256=EXPECTED_PROVIDER_MODULE_SHA,
        original_function_sha256=hashlib.sha256(before.encode()).hexdigest(),
        executed_function_sha256=hashlib.sha256(after.encode()).hexdigest(),
        exact_insertions=[new[len(old):] for old, new in edits],
        deleting_only_two_local_last_use_references=True,
        original_arithmetic_text_recovered_exactly=True,
        later_reads_of_released_names=False,
        original_quadrature_or_inverse_iterations_or_grouping_changed=False,
        all_original_physical_parameter_columns_and_return_fields_retained=True,
        logical_dead_array_reduction_formula='2 * parameter_count * theta_count * 8 bytes',
        logical_reduction_is_not_observed_RSS_or_cgroup_credit=True,
        original_acceptance_gates_changed=False)
    modified._held10_support_dead_array_release = record
    return modified, record


def install(module):
    """Install before constructing the new original material-core objects."""
    if sha(module.__file__) != EXPECTED_PROVIDER_MODULE_SHA:
        raise RuntimeError('The actual full support/material provider source differs')
    original = module._support_fields
    if getattr(original, '_held10_support_dead_array_release', None) is not None:
        raise RuntimeError('Do not install the same lifetime adapter twice')
    modified, record = derive(original)
    module._support_fields = modified
    record = dict(record, actual_module=str(Path(module.__file__).resolve()),
                  installed_before_new_core_construction=True)
    def restore():
        if module._support_fields is not modified:
            raise RuntimeError('The actual support provider changed before restoration')
        module._support_fields = original
    return record, restore


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe', action='store_true')
    args = parser.parse_args()
    if not args.describe:
        parser.error('Import install(module), or use --describe for this explicit scope.')
    print(json.dumps(dict(scope=__doc__, adapter_sha256=sha(__file__),
        original_provider_module_sha256=EXPECTED_PROVIDER_MODULE_SHA,
        matrix_or_BVP_executed=False), indent=2))


if __name__ == '__main__':
    main()
