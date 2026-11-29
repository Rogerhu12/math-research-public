#!/usr/bin/env python3
"""Read an actual core's binary Gauss12 rule; never regenerate a quadrature.

capture_actual_core_rule(core, output, context_refs=...) is a read-only hook for
an already constructed original MaterialFlattenedSupportCore. It reads the
literal _gx/_gw and complete physical parameter bytes, without evaluate(),
summary(), factory(), leggauss(), or any integration call. Its fresh output
belongs in scratch and does not imply that a field or solver was accepted.

The CLI consumes that capture and the already executed ideal-rule certificate.
It computes all six exact moment defects and a uniform ideal-to-binary kernel
perturbation. Optional R102 input only reuses bound columns from the identical
original support function; a different window's material bounds are excluded.
No floating rule capture or positive execution of this CLI is asserted merely
because this source exists. The R106 point-value/rounding debts remain separate.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from fractions import Fraction as Q
import hashlib
import inspect
import json
import math
import os
from pathlib import Path
import struct
import tempfile


REPO = Path(__file__).resolve().parents[5]
MATERIAL_SHA256 = '1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20'
SUPPORT_SHA256 = 'a529904e265ddc95635c6c6601ea173eb0e1383a75e458d3eaee024fe7078ead'
IDEAL_REPORT_SHA256 = '864e5d833cf0fd6b22bd45993376e2cac5f8062494696ec8dfe76362cf296c85'
IDEAL_CORE_SHA256 = '375d1245ca02b7de3b2ba4fab021bb9561a664d0d40202e7e019d34399401a25'
IDEAL_SOURCE_SHA256 = 'f546943a4550f000bc75448751665a3ba010f0bdceb523c2373f7bd153badc13'
R102_REPORTS = {
    '7db6e114eadcb833bbb892d1c4b00756033dbd189118ba8ca1d40ead7ddd99fb':
        'actual_lambda0128_M24_original_support',
    'fe12e619648ca5abdbdb1450bada7fe690707dd4e0ece981666f6f00ccd624cb':
        'actual_lambda0256_M32_return_metric_failed_original_support',
}
CAPTURE_SCHEMA = 'actual_original_material_core_binary_Gauss12_capture_v1'
RULE_SCHEMA = 'R106_actual_binary_Gauss12_moment_and_kernel_certificate_v1'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ref(path):
    path = Path(path).resolve()
    return {'path': str(path), 'sha256': sha(path)}


def checked_ref(value):
    if not isinstance(value, dict) or set(value) != {'path', 'sha256'}:
        raise ValueError('An exact path/SHA reference is required')
    path = Path(value['path']).resolve()
    if value != ref(path):
        raise ValueError('A literal capture input or source changed: '+str(path))
    return path


def read(path):
    return json.loads(Path(path).read_text())


def fraction(value):
    if isinstance(value, list) and len(value) == 2:
        return Q(int(value[0]), int(value[1]))
    return Q(value)


def pair(value):
    value = Q(value)
    return [str(value.numerator), str(value.denominator)]


def scratch_output(path):
    path = Path(path).resolve()
    if path == REPO or REPO in path.parents:
        raise ValueError('Literal rule and derived scientific arrays stay outside the repository')
    if not path.parent.is_dir() or path.exists():
        raise ValueError('Use a fresh output in an existing scratch directory')
    return path


def write_atomic(path, value):
    """Create exclusively after a complete JSON write and fsync, same filesystem."""
    path = scratch_output(path)
    data = (json.dumps(value, indent=2, allow_nan=False)+'\n').encode()
    descriptor, temporary = tempfile.mkstemp(prefix=path.name+'.pending-', dir=path.parent)
    temporary = Path(temporary)
    try:
        with os.fdopen(descriptor, 'wb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.link(temporary, path)  # Exclusive; never overwrite a prior capture.
    finally:
        temporary.unlink(missing_ok=True)
    directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)
    return ref(path)


def _binary64_array(values):
    # Only this capture path imports NumPy. No constructor or numeric method is
    # called; values must already be the actual core's complete float64 array.
    import numpy as np
    if (not isinstance(values, np.ndarray) or values.ndim != 1
            or values.dtype.kind != 'f' or values.dtype.itemsize != 8):
        raise ValueError('Capture the original one-dimensional float64 array')
    if not np.isfinite(values).all():
        raise ValueError('A finite literal binary rule/parameter array is required')
    data = values.tobytes(order='C')
    return dict(dtype=values.dtype.str, shape=list(values.shape),
        original_strides=list(values.strides),
        original_C_contiguous=bool(values.flags.c_contiguous),
        captured_in_C_order=True, literal_C_bytes_sha256=hashlib.sha256(data).hexdigest(),
        binary64_big_endian_words=[struct.pack('>d', float(value)).hex() for value in values])


def _binary64_scalar(value):
    value = float(value)
    if not math.isfinite(value):
        raise ValueError('Literal core settings must be finite')
    return struct.pack('>d', value).hex()


def decode_array(value, expected_length=None):
    dtype = value.get('dtype')
    if dtype not in ('<f8', '>f8') or value.get('captured_in_C_order') is not True:
        raise ValueError('The literal float64 byte order is missing')
    words = value.get('binary64_big_endian_words')
    if not isinstance(words, list) or not words or value.get('shape') != [len(words)]:
        raise ValueError('The complete literal array length differs')
    if expected_length is not None and len(words) != expected_length:
        raise ValueError('The complete requested physical array is required')
    exact, raw = [], []
    for word in words:
        if not isinstance(word, str) or len(word) != 16 or word != word.lower():
            raise ValueError('Each binary64 word needs exactly 16 lowercase hexadecimal digits')
        blob = bytes.fromhex(word)
        if len(blob) != 8 or blob.hex() != word:
            raise ValueError('Malformed literal binary64 word')
        number = struct.unpack('>d', blob)[0]
        if not math.isfinite(number):
            raise ValueError('Non-finite literal rule input')
        exact.append(Q.from_float(number))
        raw.append(blob[::-1] if dtype == '<f8' else blob)
    if hashlib.sha256(b''.join(raw)).hexdigest() != value.get('literal_C_bytes_sha256'):
        raise ValueError('The literal array bytes do not match their capture')
    return exact


def decode_scalar(word):
    blob = bytes.fromhex(word)
    if len(blob) != 8 or blob.hex() != word:
        raise ValueError('Malformed literal scalar')
    value = struct.unpack('>d', blob)[0]
    if not math.isfinite(value):
        raise ValueError('Non-finite literal scalar')
    return Q.from_float(value)


def capture_actual_core_rule(core, output, *, context_refs):
    """Call only on a genuine already-constructed instance, without evaluating it.

    context_refs names immutable current command/source/parameter snapshots.
    This hook neither discovers live jobs nor labels the surrounding field as
    accepted. An eventual controller must also bind its actual execution.
    """
    if type(core).__name__ != 'MaterialFlattenedSupportCore':
        raise TypeError('This narrow capture requires the actual original material class')
    material = Path(inspect.getfile(type(core))).resolve()
    original = Path(inspect.getfile(type(core.original))).resolve()
    if (sha(material) != MATERIAL_SHA256 or sha(original) != SUPPORT_SHA256
            or type(core.original).__name__ != 'PlanarSupportCore'):
        raise ValueError('The actual physical-core source differs')
    if not isinstance(context_refs, dict) or not context_refs:
        raise ValueError('Bind immutable actual execution/input context, not an invented rule')
    context = {str(key): ref(checked_ref(value)) for key, value in context_refs.items()}
    if int(core.quadrature_order) != 12 or int(core.base_mode) != 3:
        raise ValueError('R106 uses the complete original threefold Gauss12 core')
    settings = {key: _binary64_scalar(getattr(core, key)) for key in
        ('homotopy', 'curvature_blend', 'halfwidth', 'transition', 'target_curvature', 'k')}
    data = dict(schema=CAPTURE_SCHEMA,
        captured_utc=datetime.now(timezone.utc).isoformat(),
        capture_source=ref(__file__), material_source=ref(material),
        original_support_source=ref(original), context_refs=context,
        actual_class_module=type(core).__module__, actual_class_name=type(core).__name__,
        actual_original_class_module=type(core.original).__module__,
        actual_original_class_name=type(core.original).__name__,
        base_mode=int(core.base_mode), quadrature_order=int(core.quadrature_order),
        integration_cells=int(core.integration_cells), transition_cells=int(core.transition_cells),
        physical_parameter_count=int(core._p), literal_setting_binary64=settings,
        gx=_binary64_array(core._gx), gw=_binary64_array(core._gw),
        complete_physical_coefficients=_binary64_array(core.coefficients),
        original_physical_coefficients=_binary64_array(core.original.coefficients),
        quadrature_regenerated=False, numeric_core_or_integral_methods_called=0,
        surrounding_BVP_acceptance_inferred=False, finite_core_error_paid=False)
    # Validate the actual arrays before committing the durable capture.
    if len(decode_array(data['gx'], 12)) != len(decode_array(data['gw'], 12)):
        raise AssertionError('Complete actual rule lengths changed')
    a = decode_array(data['complete_physical_coefficients'], data['physical_parameter_count'])
    if a != decode_array(data['original_physical_coefficients'], len(a)):
        raise ValueError('A different physical parameterization needs a separate capture contract')
    return write_atomic(output, data)


def read_capture(path):
    data = read(path)
    if (data.get('schema') != CAPTURE_SCHEMA or data.get('base_mode') != 3
            or data.get('quadrature_order') != 12
            or data.get('numeric_core_or_integral_methods_called') != 0
            or data.get('quadrature_regenerated') is not False):
        raise ValueError('Require an actual original-core binary Gauss12 capture')
    if sha(checked_ref(data['capture_source'])) != sha(__file__):
        raise ValueError('Use these exact capture implementation bytes; a frozen source tree may differ in path')
    if (sha(checked_ref(data['material_source'])) != MATERIAL_SHA256
            or sha(checked_ref(data['original_support_source'])) != SUPPORT_SHA256):
        raise ValueError('The original actual source binding changed')
    if not data.get('context_refs'):
        raise ValueError('The actual immutable execution context is absent')
    for value in data['context_refs'].values():
        checked_ref(value)
    x, w0 = decode_array(data['gx'], 12), decode_array(data['gw'], 12)
    if (any(not -1 < value < 1 for value in x)
            or any(a >= b for a, b in zip(x, x[1:])) or any(value <= 0 for value in w0)):
        raise ValueError('The literal ordered interior nodes/positive weights are required')
    coefficients = decode_array(data['complete_physical_coefficients'], data['physical_parameter_count'])
    if coefficients != decode_array(data['original_physical_coefficients'], len(coefficients)):
        raise ValueError('The complete physical parameter identity differs')
    return data, [(value+1)/2 for value in x], [value/2 for value in w0], coefficients


def read_ideal(path):
    if sha(path) != IDEAL_REPORT_SHA256:
        raise ValueError('Use the already executed complete ideal certificate without rerunning it')
    data = read(path)
    if (data['algorithm_core_sha256'] != IDEAL_CORE_SHA256
            or hashlib.sha256(data['algorithm_core'].encode()).hexdigest() != IDEAL_CORE_SHA256
            or sha(checked_ref(data['standalone_source'])) != IDEAL_SOURCE_SHA256):
        raise ValueError('The real V8 algorithm/source receipt changed')
    roots = []
    for value in data['root_enclosures']['positive_roots']:
        a,b,c,d = [fraction(value[key]) for key in ('xlo','xhi','wlo','whi')]
        if not 0 < a < b < 1 or not 0 < c <= d:
            raise ValueError('The paid ideal root/weight intervals are invalid')
        roots.append((a,b,c,d))
    if len(roots) != 6 or any(a[1] >= b[0] for a,b in zip(roots,roots[1:])):
        raise ValueError('All twelve ordered real roots must be represented')
    full = [(-b,-a,c,d) for a,b,c,d in reversed(roots)]+roots
    nodes = [((a+1)/2,(b+1)/2,c,d) for a,b,c,d in full]
    return data, nodes


def exact_rule_certificate(nodes, weights, ideal, ideal_intervals):
    if (len(nodes) != 12 or len(weights) != 12 or len(ideal_intervals) != 12
            or any(not 0 < u < 1 for u in nodes)
            or any(a >= b for a,b in zip(nodes,nodes[1:]))
            or any(w <= 0 for w in weights)):
        raise ValueError('Every exact rule comparison retains all twelve ordered nodes and weights')
    moments = [Q(1,j+1)-sum((w*u**j for u,w in zip(nodes,weights)),Q(0))
               for j in range(6)]
    perturbation = Q(0)
    discrepancies = []
    for index,(u,w,(ulo,uhi,wlo,whi)) in enumerate(zip(nodes,weights,ideal_intervals)):
        du=max(abs(u-ulo),abs(u-uhi));dw=max(abs(w-wlo),abs(w-whi))
        perturbation += (dw+5*whi*du)/120
        discrepancies.append(dict(index=index,normalized_node_error_upper=pair(du),
                                  normalized_weight_error_upper=pair(dw)))
    ideal_upper = fraction(ideal['result']['exact_rational_upper'])
    ideal_lower = fraction(ideal['result']['exact_rational_lower_from_evaluations'])
    return dict(schema=RULE_SCHEMA, exact_signed_moment_defects=[pair(v) for v in moments],
        maximum_absolute_moment_defect=pair(max(map(abs,moments))),
        normalized_absolute_weight_sum=pair(sum(map(abs,weights),Q(0))),
        ideal_to_binary_absolute_kernel_perturbation_upper=pair(perturbation),
        actual_binary_absolute_kernel_upper=pair(ideal_upper+perturbation),
        actual_binary_absolute_kernel_lower=pair(max(Q(0),ideal_lower-perturbation)),
        complete_ordered_node_weight_comparisons=discrepancies,
        normalized_first_node=pair(nodes[0]),normalized_last_node=pair(nodes[-1]),
        exact_rational_arithmetic=True, display_floats_are_certificate_endpoints=False,
        original_affine_node_rounding_paid=False, actual_core_point_values_paid=False,
        original_einsum_or_cumsum_paid=False, actual_finite_core_error_paid=False)


def _trim_zero(values):
    result=list(values)
    while len(result)>1 and result[-1]==0:
        result.pop()
    return result


def reuse_R102_bound_columns(path, capture, coefficients):
    """Reuse only already paid scalar columns of exactly the same support.

    Base kappa0 derivatives do not depend on the candidate window order. Thus
    the r6 row's A7 is lawful here, while its flattened-material/window/TV/tail
    columns cannot be relabelled as r4. No recurrence is rerun in this reader.
    """
    digest=sha(path)
    if digest not in R102_REPORTS:
        raise ValueError('This narrow reader only knows the two actually paid R102 reports')
    data=read(path)
    old=[fraction(v) for v in data['complete_support_coefficients_exact']]
    if _trim_zero(old)!=_trim_zero(coefficients):
        raise ValueError('The complete original support function changed')
    rows={row['r']:row for row in data['window_cases']}
    base4=list(map(fraction,rows[4]['base_material_curvature_derivative_bounds_exact']))
    base6=list(map(fraction,rows[6]['base_material_curvature_derivative_bounds_exact']))
    base8=list(map(fraction,rows[8]['base_material_curvature_derivative_bounds_exact']))
    if (len(base4)!=7 or len(base6)!=9 or len(base8)!=11
            or base4!=base6[:7] or base6!=base8[:9]):
        raise ValueError('The complete original unwindowed derivative prefixes differ')
    settings={key:decode_scalar(value) for key,value in capture['literal_setting_binary64'].items()}
    keys=('homotopy','curvature_blend','halfwidth','transition','target_curvature')
    same_material=all(settings[key]==Q.from_float(float(data['source_settings'][key])) for key in keys)
    if settings['curvature_blend']!=1 or settings['k']!=settings['target_curvature']:
        same_material=False
    result=dict(report=ref(path), original_report_role=R102_REPORTS[digest],
        complete_original_support_equal_after_only_trailing_zero_extension=True,
        exact_base_A0_through_A7=list(map(pair,base6[:8])),
        A7_origin='window_cases[r=6].base_material_curvature_derivative_bounds_exact[7]',
        A7_is_original_unwindowed_support_bound=True,
        r4_r6_r8_base_prefixes_exactly_equal=True,
        hypothetical_r6_material_or_window_bounds_reused=False,
        full_current_r4_material_settings_match=same_material,
        parameter_Q_and_weighted_product_bounds_evaluated=False,
        actual_point_or_floating_errors_paid=False)
    if same_material:
        fields=('unit_window_derivative_bounds_exact',
                'protected_curvature_derivative_bounds_exact',
                'transition_curvature_derivative_bounds_exact',
                'complement_curvature_derivative_bounds_exact')
        result['same_r4_bound_columns']={key:rows[4][key] for key in fields}
        result['same_r4_true_beta_upper_exact']=rows[4]['true_beta_upper_exact']
        result['same_r4_transition_endpoint_count']=rows[4]['number_of_transition_endpoints']
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rule-capture',type=Path,required=True)
    parser.add_argument('--ideal-report',type=Path,required=True)
    parser.add_argument('--r102-report',type=Path)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    scratch_output(args.out)
    captured,nodes,weights,coefficients=read_capture(args.rule_capture)
    ideal,intervals=read_ideal(args.ideal_report)
    result=exact_rule_certificate(nodes,weights,ideal,intervals)
    report=dict(schema=RULE_SCHEMA,source=ref(__file__),actual_rule_capture=ref(args.rule_capture),
        ideal_report=ref(args.ideal_report),result=result,
        evaluated_utc=datetime.now(timezone.utc).isoformat(),
        kernel_recomputed=False,legendre_or_quadrature_regenerated=False,
        source_model_or_BVP_calls=0,field_accepted=False,complete_surface=False)
    if args.r102_report:
        report['R102_reuse']=reuse_R102_bound_columns(args.r102_report,captured,coefficients)
    outcome=write_atomic(args.out,report)
    print(json.dumps(dict(report=outcome,
        maximum_absolute_moment_defect=result['maximum_absolute_moment_defect'],
        actual_binary_absolute_kernel_upper=result['actual_binary_absolute_kernel_upper'],
        actual_finite_core_error_paid=False),allow_nan=False))


if __name__=='__main__':
    main()
