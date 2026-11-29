#!/usr/bin/env python3
"""Generate one explicitly independent reference for the original Gauss12 call.

No core is constructed. The actual current NumPy build executes leggauss(12)
once, matching the frozen material constructor's call expression and parameter.
The reference remains distinct from an actual object's _gx/_gw capture. Only
literal equality with a later genuine capture can transfer the rule result.
The already executed ideal Peano certificate is consumed, never regenerated.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import importlib.util
import inspect
import io
import json
import os
from pathlib import Path
import resource
import sys
import time
from contextlib import redirect_stdout


HERE = Path(__file__).resolve().parent
RULE_HELPER_SHA = 'db07ca7878830cf2259dbf2859a3ea47b6808210f3dc4140f0b231d0f3df8287'
MATERIAL_SHA = '1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20'
CANDIDATE_SHA = 'bb2b727983a75f516ca82c8e3be6ae3c60223cd897956ba5b38ac03ebd450e83'
SCHEMA = 'independent_current_build_binary_Gauss12_reference_v1'


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        while data := stream.read(1048576):
            h.update(data)
    return h.hexdigest()


def ref(path):
    path = Path(path).resolve()
    return dict(path=str(path), sha256=digest(path), bytes=path.stat().st_size)


def load_rule_helper():
    path = HERE/'actual_binary_gauss12_rule.py'
    if digest(path) != RULE_HELPER_SHA:
        raise ValueError('The separately frozen actual-capture/rule helper changed')
    spec = importlib.util.spec_from_file_location('_independent_rule_reference_helper', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def original_call_context(candidate_path):
    if digest(candidate_path) != CANDIDATE_SHA:
        raise ValueError('Use the actual already recorded original execution context')
    data = json.loads(Path(candidate_path).read_text())
    argv = data['actual_command']
    if not argv or Path(argv[0]).resolve() != Path(sys.executable).resolve():
        raise ValueError('This reference must use the original command interpreter')
    if argv.count('--core-config') != 1:
        raise ValueError('Require the exact original core-configuration argument')
    config = Path(argv[argv.index('--core-config')+1]).resolve()
    bound = data['actual_bound_source_and_input_hashes']
    if bound.get(str(config)) != digest(config):
        raise ValueError('The original literal configuration changed')
    settings = json.loads(config.read_text())
    if type(settings.get('quadrature_order')) is not int or settings['quadrature_order'] != 12:
        raise ValueError('Use the actual configured original quadrature order 12')
    materials = [Path(path).resolve() for path, sha in bound.items() if sha == MATERIAL_SHA]
    if len(materials) != 1 or digest(materials[0]) != MATERIAL_SHA:
        raise ValueError('The original actual material implementation is not uniquely bound')
    text = materials[0].read_text()
    statement = 'self._gx, self._gw = np.polynomial.legendre.leggauss(self.quadrature_order)'
    if text.count(statement) != 1:
        raise ValueError('The exact original rule-generation statement changed')
    return dict(actual_prior_execution_context=ref(candidate_path),
        original_material_source=ref(materials[0]), literal_core_configuration=ref(config),
        original_constructor_statement=statement, original_quadrature_order=12,
        current_interpreter_equals_original_command_interpreter=True,
        current_numpy_build_is_not_a_retrospective_capture_of_the_prior_process=True,
        prior_BVP_or_core_object_reconstructed=False)


def loaded_build_identity(np):
    paths = {Path(np.__file__).resolve(),
             Path(inspect.getsourcefile(np.polynomial.legendre.leggauss)).resolve()}
    selected = []
    for name, module in sorted(sys.modules.items()):
        path = getattr(module, '__file__', None)
        if not path:
            continue
        if (name in ('numpy.polynomial.polyutils', 'numpy.linalg._linalg',
                     'numpy.linalg.linalg', 'numpy.linalg._umath_linalg',
                     'numpy._core._multiarray_umath', 'numpy.core._multiarray_umath')
                or (name.startswith('numpy.') and ('_umath_linalg' in name))):
            value = Path(path).resolve()
            if value.is_file():
                paths.add(value)
                selected.append(dict(module=name, file=str(value)))
    # Read loaded shared-object identities, not binary data into the report.
    libraries = set()
    maps_error = None
    try:
        for line in Path('/proc/self/maps').read_text().splitlines():
            fields = line.split(maxsplit=5)
            if len(fields) != 6 or not fields[5].startswith('/'):
                continue
            path = Path(fields[5])
            label = str(path).lower()
            if ('.so' in label and any(word in label for word in
                    ('numpy', 'openblas', 'lapack', 'libblas', 'libgfortran', 'libquadmath', '/libm.'))
                    and path.is_file()):
                libraries.add(path.resolve())
    except OSError as error:
        maps_error = type(error).__name__+': '+str(error)
    config_output = io.StringIO()
    with redirect_stdout(config_output):
        np.__config__.show()
    return dict(python_version=sys.version, interpreter=ref(sys.executable),
        numpy_version=np.__version__, source_and_extension_files=[ref(p) for p in sorted(paths)],
        selected_module_paths=selected, actual_loaded_numeric_libraries=[ref(p) for p in sorted(libraries)],
        loaded_library_observation_error=maps_error,
        numpy_build_configuration=config_output.getvalue(),
        relevant_thread_environment={key:os.environ.get(key) for key in
            ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS')},
        leggauss_function_source_sha256=hashlib.sha256(
            inspect.getsource(np.polynomial.legendre.leggauss).encode()).hexdigest(),
        no_assertion_of_future_bitwise_determinism=True)


def require_literal_actual_match(actual_capture_path, reference_path):
    """Only a genuine later object capture can authorize use for that object."""
    helper = load_rule_helper()
    reference_path = Path(reference_path).resolve()
    data = json.loads(reference_path.read_text())
    if (data.get('schema') != SCHEMA
            or data.get('leggauss_calls') != 1
            or data.get('actual_core_object_capture') is not False
            or data.get('original_core_or_field_constructed') is not False):
        raise ValueError('The independent reference identity or scope differs')
    if digest(helper.checked_ref(data['reference_source'])) != digest(__file__):
        raise ValueError('The bound standalone reference source changed')
    capture, actual_nodes, actual_weights, coefficients = helper.read_capture(actual_capture_path)
    for key in ('gx','gw'):
        if capture[key] != data[key]:
            raise ValueError('Actual object rule does not match the independent literal reference: '+key)
    if len(actual_nodes) != 12 or len(actual_weights) != 12:
        raise AssertionError('Every original rule entry is required')
    return dict(schema='actual_object_rule_bound_to_independent_binary_reference_v1',
        actual_capture=ref(actual_capture_path), reference=ref(reference_path),
        actual_object_context_refs=capture['context_refs'],
        all_twelve_nodes_and_weights_literal_bytes_equal=True,
        field_coefficients_and_parameter_units_inherited_from_actual_capture_only=True,
        reference_supplies_only_rule_moments_and_kernel_perturbation=True,
        actual_finite_core_point_or_accumulation_error_paid=False,
        surrounding_field_accepted=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--original-execution-context', type=Path, required=True)
    parser.add_argument('--ideal-report', type=Path, required=True)
    parser.add_argument('--outdir', type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    helper = load_rule_helper()
    context = original_call_context(args.original_execution_context)
    ideal, intervals = helper.read_ideal(args.ideal_report)
    output = args.outdir.resolve()
    if output == helper.REPO or helper.REPO in output.parents:
        raise ValueError('All regenerable rule arrays and certificates remain outside Git')
    output.mkdir(parents=True, exist_ok=False)
    import numpy as np
    # The only quadrature generation in this execution. No original module,
    # class, factory, field, or model is imported or evaluated.
    gx, gw = np.polynomial.legendre.leggauss(12)
    literal_x, literal_w = helper._binary64_array(gx), helper._binary64_array(gw)
    raw_x, raw_w = helper.decode_array(literal_x,12), helper.decode_array(literal_w,12)
    nodes, weights = [(x+1)/2 for x in raw_x], [w/2 for w in raw_w]
    certificate = helper.exact_rule_certificate(nodes,weights,ideal,intervals)
    build = loaded_build_identity(np)
    report = dict(schema=SCHEMA, computed_utc=datetime.now(timezone.utc).isoformat(),
        reference_source=helper.ref(__file__), capture_and_rule_helper=helper.ref(helper.__file__),
        original_call_context=context, observed_current_build=build,
        ideal_certificate=helper.ref(args.ideal_report), gx=literal_x, gw=literal_w,
        leggauss_calls=1, original_constructor_or_rule_cache_invoked=False,
        actual_core_object_capture=False, original_core_or_field_constructed=False,
        original_Jacobian_BVP_or_ideal_kernel_called=False,
        actual_scope='independent current-build reference; actual object equality remains to be observed',
        rule_certificate=certificate,
        actual_core_rule_transfer_requires_future_complete_literal_capture_equality=True,
        finite_core_affine_point_libm_sum_cumsum_centre_error_paid=False,
        seconds=time.monotonic()-start,
        maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    path=output/'report.json'
    reference=helper.write_atomic(path,report)
    print(json.dumps(dict(status='independent_binary_Gauss12_reference_executed',
        report=reference, seconds=report['seconds'],maximum_rss_KiB=report['maximum_rss_KiB'],
        actual_core_object_capture=False, leggauss_calls=1),allow_nan=False),flush=True)


if __name__=='__main__':
    main()
