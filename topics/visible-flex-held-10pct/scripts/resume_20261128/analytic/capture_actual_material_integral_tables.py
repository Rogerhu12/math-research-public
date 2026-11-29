#!/usr/bin/env python3
"""Read the already constructed original material core's complete small tables.

The caller invokes this only after a genuine original initial/domain return.
No factory, core, field, integral, inverse, quadrature or Jacobian method is
called. Ordinary capture errors are for the optional caller to record while
continuing its original solve. No surrounding acceptance is inferred.

API: capture_actual_material_tables(core, output, *, context_refs).
The JSON output and its adjacent .npz must both be new external scratch files.
Only the existing arrays are copied; all physical columns and complex parts
are retained. The immutable context must identify the actual command/state.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import importlib.util
import inspect
import json
import os
from pathlib import Path
import tempfile


HERE = Path(__file__).resolve().parent
RULE_HELPER = HERE / 'actual_binary_gauss12_rule.py'
RULE_SHA = 'db07ca7878830cf2259dbf2859a3ea47b6808210f3dc4140f0b231d0f3df8287'
SCHEMA = 'actual_original_material_complete_integral_tables_capture_v1'
ARRAY_NAMES = (
    'coefficients', '_gx', '_gw', '_kp', '_transition_grid', '_omega_grid',
    '_omega_end', '_beta_all', '_integration_grid', '_position_grid', '_origin',
)
SCALAR_NAMES = (
    'period', 'halfperiod', 'homotopy', 'curvature_blend', 'halfwidth',
    'transition', 'target_curvature', 'k', 'beta', 'support_amplitude', 'q',
    'reflection_roundoff',
)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def helper():
    if sha(RULE_HELPER) != RULE_SHA:
        raise ValueError('The frozen actual-source binary capture helper changed')
    spec = importlib.util.spec_from_file_location('_material_table_binary_capture', RULE_HELPER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def array_record(value):
    import numpy as np
    if (not isinstance(value, np.ndarray) or value.dtype.hasobject
            or value.dtype.kind not in ('f', 'c')
            or value.dtype.itemsize != (8 if value.dtype.kind == 'f' else 16)
            or not np.isfinite(value).all()):
        raise TypeError('A complete existing finite float64/complex128 array is required')
    data = value.tobytes(order='C')
    return dict(dtype=value.dtype.str, shape=list(value.shape),
                original_strides=list(value.strides), bytes=len(data),
                literal_C_bytes_sha256=hashlib.sha256(data).hexdigest(),
                complete_complex_parts_retained=value.dtype.kind == 'c')


def capture_actual_material_tables(core, output, *, context_refs):
    """Capture existing constructor outputs, with no original numerical calls.

    Reading and copying arrays does not assert that their values equal any
    true-integral or ideal-quadrature reference. All such comparisons remain
    separate mathematical responsibilities. The caller owns optional failure
    handling and must not make this metadata operation a new solver gate.
    """
    import numpy as np
    H = helper()
    output = H.scratch_output(output)
    data_path = H.scratch_output(output.with_suffix('.npz'))
    if type(core).__name__ != 'MaterialFlattenedSupportCore':
        raise TypeError('Read the actual original material instance')
    material = Path(inspect.getfile(type(core))).resolve()
    original = Path(inspect.getfile(type(core.original))).resolve()
    if (sha(material) != H.MATERIAL_SHA256 or sha(original) != H.SUPPORT_SHA256
            or type(core.original).__name__ != 'PlanarSupportCore'):
        raise ValueError('The actual original material/support source changed')
    if not isinstance(context_refs, dict) or not context_refs:
        raise ValueError('Immutable actual execution and state references are required')
    context = {str(key): H.ref(H.checked_ref(value)) for key, value in context_refs.items()}
    p, nt, ng = int(core._p), int(core.transition_cells), int(core.integration_cells)
    if p < 1 or int(core.base_mode) != 3 or int(core.quadrature_order) != 12:
        raise ValueError('This capture covers the actual complete threefold GL12 core')
    originals = {name: getattr(core, name) for name in ARRAY_NAMES}
    metadata = {name: array_record(value) for name, value in originals.items()}
    shapes = {
        'coefficients': (p,), '_gx': (12,), '_gw': (12,), '_kp': (p,),
        '_transition_grid': (nt+1,), '_omega_grid': (nt+1, p+1),
        '_omega_end': (p+1,), '_beta_all': (p+1,), '_origin': (p+1,),
    }
    for name, shape in shapes.items():
        if originals[name].shape != shape:
            raise ValueError('The complete original constructor array shape differs: '+name)
    integration = originals['_integration_grid']
    position = originals['_position_grid']
    if (integration.ndim != 1 or len(integration) < ng+1
            or len(integration) > ng+6 or position.shape != (len(integration), p+1)
            or position.dtype.kind != 'c' or originals['_origin'].dtype.kind != 'c'
            or not np.all(np.diff(integration) > 0)
            or not np.all(np.diff(originals['_transition_grid']) > 0)):
        raise ValueError('The full original integration/grid table contract differs')
    # Exact stored bytes, not a reconstruction from a summary or from a finite
    # coefficient formula. The endpoint is already part of the complete table.
    if (originals['_omega_end'].tobytes(order='C')
            != originals['_omega_grid'][-1].tobytes(order='C')):
        raise ValueError('The current original omega endpoint and table differ')
    if (core.original.coefficients.tobytes(order='C')
            != originals['coefficients'].tobytes(order='C')):
        raise ValueError('The original support and material physical columns differ')
    arrays = {name: np.array(value, dtype=value.dtype, order='C', copy=True)
              for name, value in originals.items()}
    for name, value in arrays.items():
        if (array_record(value)['literal_C_bytes_sha256']
                != metadata[name]['literal_C_bytes_sha256']):
            raise ValueError('An exact complete array copy changed: '+name)
    literal_settings = {name: H._binary64_scalar(getattr(core, name)) for name in SCALAR_NAMES}
    descriptor, temporary_name = tempfile.mkstemp(prefix=data_path.name+'.pending-', dir=data_path.parent)
    temporary = Path(temporary_name)
    try:
        with os.fdopen(descriptor, 'wb') as stream:
            np.savez(stream, **arrays)
            stream.flush()
            os.fsync(stream.fileno())
        os.link(temporary, data_path)  # Exclusive; retain any older actual capture.
    finally:
        temporary.unlink(missing_ok=True)
    directory = os.open(data_path.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)
    # A failed optional JSON write never removes this genuinely returned data.
    # Its role remains an unindexed capture until a successful separate receipt.
    record = dict(schema=SCHEMA, captured_utc=datetime.now(timezone.utc).isoformat(),
        source=H.ref(__file__), binary_capture_helper=H.ref(RULE_HELPER),
        material_source=H.ref(material), original_support_source=H.ref(original),
        context_refs=context, actual_class_module=type(core).__module__,
        actual_class_name=type(core).__name__, actual_instance_id=id(core),
        actual_original_instance_id=id(core.original), base_mode=int(core.base_mode),
        physical_parameter_count=p, quadrature_order=int(core.quadrature_order),
        transition_cells=nt, integration_cells=ng,
        literal_setting_binary64=literal_settings, complete_array_metadata=metadata,
        complete_arrays=H.ref(data_path), total_copied_array_bytes=sum(v.nbytes for v in arrays.values()),
        all_physical_columns_and_complex_components_retained=True,
        source_mean_or_query_cache_captured=False,
        original_constructor_tables_recomputed=False,
        original_array_mutation_performed=False,
        additional_core_factory_inverse_integral_Jacobian_or_BVP_calls=0,
        independently_reconstructed_beta_or_center=False,
        actual_point_or_cumulative_or_center_error_paid=False,
        surrounding_BVP_acceptance_inferred=False)
    return H.write_atomic(output, record)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe', action='store_true', required=True)
    parser.parse_args()
    H = helper()
    print(json.dumps(dict(schema=SCHEMA, source=H.ref(__file__),
        binary_capture_helper=H.ref(RULE_HELPER),
        API='capture_actual_material_tables(core, output, context_refs=immutable_actual_refs)',
        existing_array_names=ARRAY_NAMES, literal_scalar_names=SCALAR_NAMES,
        optional_caller_must_preserve_original_numerical_exception_and_continue_on_metadata_error=True,
        actual_instance_or_array_capture_executed=False,
        numerical_core_or_field_calls=0), indent=2))


if __name__ == '__main__':
    main()
