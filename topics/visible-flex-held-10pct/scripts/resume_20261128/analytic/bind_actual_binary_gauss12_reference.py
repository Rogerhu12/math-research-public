#!/usr/bin/env python3
"""Bind a genuine original core's literal rule to the paid binary reference.

Read-only verification of all twelve actual nodes/weights and immutable object
context. No core, leggauss, integral, field, Jacobian, or ideal kernel call.
Only the already paid rule certificate is transferred; physical coefficients,
point arithmetic and surrounding solver acceptance retain their actual roles.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
from pathlib import Path
import resource
import time


HERE = Path(__file__).resolve().parent
REFERENCE_SOURCE_SHA = '9c1e36960aa361a1d5266da47fec7c2537e3c3a935eec0f8ca0e80cba62080ae'
HELPER_SOURCE_SHA = 'db07ca7878830cf2259dbf2859a3ea47b6808210f3dc4140f0b231d0f3df8287'
REFERENCE_REPORT_SHA = '7f7216d7c76e681b7d452f463424e0f4a988db9942e62c87c1d71eda1e3bfda3'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def reference(path):
    path = Path(path).resolve(strict=True)
    return dict(path=str(path), sha256=sha(path), bytes=path.stat().st_size)


def load_reference_source():
    path = HERE / 'standalone_binary_gauss12_reference.py'
    helper = HERE / 'actual_binary_gauss12_rule.py'
    if sha(path) != REFERENCE_SOURCE_SHA or sha(helper) != HELPER_SOURCE_SHA:
        raise ValueError('The actual capture, matching and paid reference implementations changed')
    spec = importlib.util.spec_from_file_location('_frozen_paid_binary_Gauss12_reference', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--capture', type=Path, required=True)
    parser.add_argument('--capture-sha256', required=True)
    parser.add_argument('--reference', type=Path, required=True)
    parser.add_argument('--outdir', type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    if sha(args.capture) != args.capture_sha256 or sha(args.reference) != REFERENCE_REPORT_SHA:
        raise ValueError('Use the named genuine object capture and previously paid independent report')
    module = load_reference_source()
    match = module.require_literal_actual_match(args.capture, args.reference)
    capture = json.loads(args.capture.read_text())
    paid = json.loads(args.reference.read_text())
    certificate = paid['rule_certificate']
    if (certificate['actual_finite_core_error_paid'] is not False
            or certificate['original_affine_node_rounding_paid'] is not False
            or certificate['actual_core_point_values_paid'] is not False
            or certificate['original_einsum_or_cumsum_paid'] is not False):
        raise ValueError('The paid rule-only scope changed')
    outdir = args.outdir.resolve()
    outdir.mkdir(parents=True, exist_ok=False)
    report = dict(
        schema='genuine_original_core_literal_Gauss12_paid_reference_binding_v1',
        computed_utc=datetime.now(timezone.utc).isoformat(), source=reference(__file__),
        reference_matching_source=reference(HERE / 'standalone_binary_gauss12_reference.py'),
        original_capture_helper=reference(HERE / 'actual_binary_gauss12_rule.py'),
        actual_capture=reference(args.capture), paid_reference=reference(args.reference),
        actual_object_match=match,
        actual_object_identity=dict(
            captured_utc=capture['captured_utc'],
            actual_class_module=capture['actual_class_module'],
            actual_class_name=capture['actual_class_name'],
            base_mode=capture['base_mode'], quadrature_order=capture['quadrature_order'],
            integration_cells=capture['integration_cells'],
            transition_cells=capture['transition_cells'],
            physical_parameter_count=capture['physical_parameter_count'],
            complete_physical_coefficients_C_bytes_sha256=
                capture['complete_physical_coefficients']['literal_C_bytes_sha256'],
            complete_settings_and_parameters_inherited_only_from_actual_capture=True),
        paid_rule_certificate=certificate,
        certificate_is_literal_copy_of_bound_reference=True,
        actual_twelve_nodes_and_weights_match=True,
        new_leggauss_core_integral_field_Jacobian_BVP_or_ideal_kernel_calls=0,
        actual_finite_core_point_affine_accumulation_centre_error_paid=False,
        original_supplied_jets_identified_as_derivatives_of_finite_position=False,
        surrounding_solver_or_field_acceptance_inferred=False,
        seconds=time.monotonic()-started,
        maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    helper = module.load_rule_helper()
    path = outdir / 'report.json'
    helper.write_atomic(path, report)
    print(json.dumps(dict(status='actual_core_rule_matches_paid_binary_reference',
        report=reference(path), actual_capture=reference(args.capture),
        physical_parameter_count=capture['physical_parameter_count'],
        actual_twelve_nodes_and_weights_match=True,
        seconds=report['seconds'], maximum_rss_KiB=report['maximum_rss_KiB'],
        core_or_integral_or_rule_generation_called=False), allow_nan=False), flush=True)


if __name__ == '__main__':
    main()
