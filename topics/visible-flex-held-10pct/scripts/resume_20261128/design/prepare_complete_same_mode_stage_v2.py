#!/usr/bin/env python3
"""Retain the same-M preparation and serialize its full nodal input in C order.

Actual accepted original raw files can store Y in Fortran order; the frozen
tmpfs header gate explicitly requires C-order binary64. This layer copies the
four complete nodal fields without changing any value, node or parameter.
The original saved cubic/physical files and accepted-source gates remain intact.
No field, RHS, geometry, boundary or Jacobian is evaluated here.
"""
import hashlib
import inspect
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prepare_complete_same_mode_stage as previous

EXPECTED = 'f1eba9813821b989834cf614dd5e00fff5efde43042587a2b9d96151eb6345f0'
if previous.sha(previous.__file__) != EXPECTED:
    raise ValueError('The frozen original complete same-M preparation changed')


def c_order_complete_initializer(path, destination, modes):
    import numpy as np
    path, destination = Path(path), Path(destination)
    before = previous.reference(path)
    with np.load(path, allow_pickle=False) as source:
        values = {name: np.ascontiguousarray(source[name])
                  for name in ('x', 'y', 'p', 'pscale')}
    x, y, p, scale = (values[name] for name in ('x', 'y', 'p', 'pscale'))
    if (x.ndim != 1 or len(x) < 2 or y.shape != (3*modes+1, len(x))
            or p.shape != (modes,) or scale.shape != (modes-1,)
            or x[0] != 0. or x[-1] != 1. or not np.all(np.diff(x) > 0)
            or not np.all(scale > 0)
            or any(value.dtype != np.dtype('float64') or not value.flags.c_contiguous
                   or not np.all(np.isfinite(value)) for value in values.values())):
        raise ValueError('The complete finite literal nodal identity is required')
    if destination.exists():
        raise FileExistsError('The complete C-order initializer must be new')
    np.savez_compressed(destination, **values)
    fields = {}
    with np.load(destination, allow_pickle=False) as output:
        for name, value in values.items():
            returned = output[name]
            old = value.tobytes(order='C')
            new = returned.tobytes(order='C')
            if (old != new or returned.shape != value.shape
                    or returned.dtype != value.dtype or not returned.flags.c_contiguous):
                raise ValueError('A complete original nodal field changed during storage normalization')
            fields[name] = dict(shape=list(value.shape), dtype=value.dtype.str,
                C_order_byte_sha256=hashlib.sha256(old).hexdigest(), all_values_bitwise_equal=True)
    if previous.reference(path) != before:
        raise ValueError('The source initializer changed during storage copying')
    identity = dict(kind='complete_literal_nodal_C_order_storage_only_copy',
        source=before, result=previous.reference(destination), complete_fields=fields,
        original_saved_cubic_and_physical_files_not_modified=True,
        any_node_state_parameter_rescaled_or_recomputed=False,
        accepted_at_new_target_lambda=False)
    return destination, identity


SOURCE = inspect.getsource(previous.main)
ANCHOR = "    config = dict(source['core_settings'], homotopy=args.target_lambda)\n"
INSERT = ("    initial_path, storage_identity = _held10_c_order_complete_initializer(\n"
          "        initial_path, record_dir/'literal-initial.npz', source['modes'])\n"
          "    initializer['source_initializer_before_storage_copy'] = initializer['raw']\n"
          "    initializer['raw'] = reference(initial_path)\n"
          "    initializer['complete_storage_identity'] = storage_identity\n")
OLD_FILES = "    for path in (Path(__file__), Path(original.__file__), args.template_command,\n"
NEW_FILES = ("    for path in (Path(__file__), _held10_prepared_source, Path(original.__file__),\n"
             "                 Path(storage_identity['source']['path']), args.template_command,\n")
if SOURCE.count(ANCHOR) != 1 or SOURCE.count(OLD_FILES) != 1:
    raise ValueError('The exact original storage/source-binding anchors changed')
EXECUTED = SOURCE.replace(ANCHOR, INSERT+ANCHOR).replace(OLD_FILES, NEW_FILES)
if EXECUTED.replace(INSERT+ANCHOR, ANCHOR).replace(NEW_FILES, OLD_FILES) != SOURCE:
    raise ValueError('An undeclared same-mode preparation edit was introduced')
NAMESPACE = dict(previous.main.__globals__)
NAMESPACE.update(__file__=str(Path(__file__).resolve()), __doc__=__doc__,
    _held10_c_order_complete_initializer=c_order_complete_initializer,
    _held10_prepared_source=Path(previous.__file__).resolve())
exec(compile(EXECUTED, str(Path(__file__).resolve())+'::complete_C_order_initializer', 'exec'), NAMESPACE)
main = NAMESPACE['main']


if __name__ == '__main__':
    main()
