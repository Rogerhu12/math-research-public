#!/usr/bin/env python3
"""Pay the actual full center normalization residual, keeping position debt.

Read the existing original complex endpoint and real-projected origin. For
each complete physical column compute a strict bound on |D*c_hat-P_hat|,
D=-3/2+i*sqrt(3)/2. No original expm1, division, phase, core or integral is
reevaluated. The full true-center error still needs the independent complete
true-position endpoint error. A zero value is never assigned to that debt.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
import resource
import sys
import time


HERE=Path(__file__).resolve().parent
POSTERIOR_SOURCE=HERE/'actual_material_inverse_average_48_table_posterior.py'
POSTERIOR_SHA='1c58093bf85957aabd95ace988dcad6776e7fad4e1b8d5dccd6bcc729bb316bb'
ELEMENTARY_SOURCE=HERE/'material_core_elementary_forward_bounds.py'
ELEMENTARY_SHA='2e530cfebd375df62744c16d0722f9df36ce9903f5db00ee96cae9922171622b'
PREDECESSOR=HERE/'actual_material_center_normalization_residual.py'
PREDECESSOR_SHA='7af6dea8955a86ffa812a587bc23b67bea0893da5b8dfd034cf13bcd32843a54'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ref(path):
    path=Path(path).resolve(strict=True)
    return dict(path=str(path),sha256=sha(path),bytes=path.stat().st_size)


def load(name,path,wanted):
    if sha(path)!=wanted:
        raise ValueError('A proven complete source changed: '+str(path))
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    sys.modules[name]=module
    try:
        spec.loader.exec_module(module)
    except BaseException:
        if sys.modules.get(name) is module:
            sys.modules.pop(name)
        raise
    return module


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--capture',type=Path,required=True)
    parser.add_argument('--actual-tables',type=Path,required=True)
    parser.add_argument('--outdir',type=Path,required=True)
    args=parser.parse_args()
    started=time.monotonic()
    if sha(PREDECESSOR)!=PREDECESSOR_SHA:
        raise ValueError('Preserve the actual import-failure source unchanged')
    C=load('_actual_center_table_reader',POSTERIOR_SOURCE,POSTERIOR_SHA)
    P=load('_actual_center_exact_norms',C.POINT_SOURCE,C.POINT_SHA)
    H=P.load('_actual_center_binary_inputs',HERE/'actual_binary_gauss12_rule.py',P.CAPTURE_HELPER_SHA)
    if sha(args.capture)!=P.ACTUAL_CAPTURE_SHA:
        raise ValueError('Use the named actual initial M40 object; later p needs its own capture')
    capture,nodes,weights,coefficients=H.read_capture(args.capture)
    table,arrays=C.read_actual_tables(args.actual_tables,H,capture,nodes,weights,coefficients)
    E=load('_paid_center_residual_formula',ELEMENTARY_SOURCE,ELEMENTARY_SHA)
    origin,position,grid=arrays['_origin'],arrays['_position_grid'],arrays['_integration_grid']
    if (origin.shape!=(41,) or position.shape!=(len(grid),41)
            or origin.dtype.kind!='c' or position.dtype.kind!='c'
            or any(float(v.imag)!=0 for v in origin)
            or Q.from_float(float(grid[0]))!=0
            or Q.from_float(float(grid[-1]))!=H.decode_scalar(table['literal_setting_binary64']['period'])):
        raise ValueError('Read the complete original endpoint and real-projected origin at its literal period')
    out=args.outdir.resolve()
    owner=C.EXECUTION_ROOT/'execution-root-owner.json'
    if C.EXECUTION_ROOT not in out.parents or sha(owner)!=C.EXECUTION_OWNER_SHA:
        raise ValueError('Keep complete scientific output in this owned ordinary-ext4 root')
    out.mkdir(parents=True,exist_ok=False)
    rows=[]
    residuals=[]
    normalization=[]
    multiplier=None
    for j,(value,endpoint) in enumerate(zip(origin,position[-1])):
        c=Q.from_float(float(value.real))
        pr,pi=Q.from_float(float(endpoint.real)),Q.from_float(float(endpoint.imag))
        # Here endpoint_error=0 selects ONLY the already proved algebraic
        # residual component relative to the literal P_hat/D. It does not
        # assert P_hat equals the unknown true position integral.
        result=E.centre_from_actual_residual(c,pr,pi,Q(0),root_bits=96)
        delta=Q(result['complete_centre_residual_upper_exact'])
        component=Q(result['centre_error_upper_exact'])
        low=Q(result['sqrt3_lower_exact'])
        multiplier=1/low
        rows.append(dict(column=j,role='geometry' if j==0 else 'physical_a_'+str(j),
            literal_real_origin_exact=str(c),literal_endpoint_complex_exact=[str(pr),str(pi)],
            complete_center_equation_residual_upper_exact=str(delta),
            original_normalization_component_upper_exact=str(component),
            true_center_error_contract='normalization_component + endpoint_error/sqrt(3)',
            actual_true_position_endpoint_error_assigned_zero=False))
        residuals.append(delta);normalization.append(component)
    def summary(values):
        return dict(geometry=P.upper_decimal(values[0]),first_physical_q=P.upper_decimal(values[1]),
            highest_physical_column=P.upper_decimal(values[-1]),
            maximum_physical_column=P.upper_decimal(max(values[1:])),
            complete_41_column_Frobenius=P.upper_decimal(P.sqrt_upper(sum((v*v for v in values),Q(0)))))
    record=dict(schema='actual_M40_complete_center_equation_residual_and_conditional_transfer_v1',
        computed_utc=datetime.now(timezone.utc).isoformat(),source=ref(__file__),
        actual_import_failure_predecessor=ref(PREDECESSOR),
        predecessor_failure=dict(tool_chunk='4bdc95',exit_code=1,reason='dataclass module absent from sys.modules during original helper import',center_arithmetic_started=False),
        exact_residual_formula_source=ref(ELEMENTARY_SOURCE),actual_table_reader_source=ref(POSTERIOR_SOURCE),
        actual_capture=ref(args.capture),actual_tables=ref(args.actual_tables),
        actual_table_arrays=table['complete_arrays'],actual_context_refs=table['context_refs'],
        execution_root_owner=ref(owner),
        complete_coefficient_C_bytes_sha256=capture['complete_physical_coefficients']['literal_C_bytes_sha256'],
        all_geometry_and_physical_columns=41,physical_columns=40,
        true_rotation_denominator='-3/2+i*sqrt(3)/2',true_rotation_denominator_absolute='sqrt(3)',
        literal_original_period_exact=str(Q.from_float(float(grid[-1]))),
        sqrt3_lower_exact=result['sqrt3_lower_exact'],sqrt3_upper_exact=result['sqrt3_upper_exact'],
        all_complete_column_residuals=rows,
        outward_scalar_summary=dict(actual_center_equation_residual=summary(residuals),
            actual_normalization_component=summary(normalization),
            true_endpoint_error_multiplier_upper=P.upper_decimal(multiplier)),
        full_true_center_error_contract='For full complex Euclidean endpoint errors E_j at TRUE 2*pi/3: |c_hat_j-c_true_j| <= normalization_j + E_j/sqrt(3); use displayed rational upper multiplier if needed',
        complete_Frobenius_contract='||c_hat-c_true||_F <= ||normalization||_2 + ||E||_2/sqrt(3)',
        endpoint_error_must_include_true_period_collar=True,
        actual_true_endpoint_error_is_available=False,
        true_center_error_without_position_debt_paid=False,
        original_reflection_real_projection_is_included_in_actual_residual=True,
        original_core_phase_integral_expm1_or_complex_division_calls=0,
        old_reference_points_ranges_or_ideal_kernels_recomputed=False,
        original_libm_accuracy_assumptions=False,final_accepted_parameter_or_BVP_acceptance_inferred=False,
        seconds=time.monotonic()-started,maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    H.write_atomic(out/'report.json',record)
    print(json.dumps(dict(status='complete_actual_center_residual_component_returned',report=ref(out/'report.json'),
        scalar_summary=record['outward_scalar_summary'],seconds=record['seconds'],
        maximum_rss_KiB=record['maximum_rss_KiB']),allow_nan=False),flush=True)


if __name__=='__main__':
    main()
