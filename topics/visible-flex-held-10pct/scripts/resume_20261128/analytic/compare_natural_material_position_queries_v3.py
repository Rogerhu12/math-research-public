#!/usr/bin/env python3
"""Compare genuine natural finite queries to the paid true-position oracle.

This consumer never constructs or evaluates an original material core. It
reads a successful optional natural-return capture, retains every physical
position column, and compares at the same exact binary64 material argument.
The true period is enclosed independently of the original binary period;
all possible true sectors are covered. Current paid reference: initial M40.
No capture, matching reference, or numerical success is fabricated by help.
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
OBSERVER=HERE/'observe_actual_material_position_queries_v2.py'
OBSERVER_SHA='076e32c5004e27240856b663373cf5a2f2749fd03486a53d3cd885a04cefe8d8'
ORACLE=HERE/'paid_true_material_position_oracle.py'
ORACLE_SHA='d1b395d4ffe6b3d6a0d7b3e4df6eedd4d468c4c8092497999abdc4f672b98b13'
HELPER=HERE/'actual_binary_gauss12_rule.py'
HELPER_SHA='db07ca7878830cf2259dbf2859a3ea47b6808210f3dc4140f0b231d0f3df8287'
CAPTURE_SCHEMA='actual_original_material_evaluate_positions_and_complete_supplied_columns_v2'
SCHEMA='natural_finite_material_positions_fixed_literal_u_true_period_posterior_v3'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ref(path):
    path=Path(path).resolve(strict=True)
    return dict(path=str(path),sha256=sha(path),bytes=path.stat().st_size)


def checked_ref(value):
    if not isinstance(value,dict) or not {'path','sha256'}<=set(value):
        raise ValueError('An explicit immutable path/SHA source reference is required')
    path=Path(value['path']).resolve(strict=True)
    if sha(path)!=value['sha256'] or ('bytes' in value and path.stat().st_size!=value['bytes']):
        raise ValueError('A captured or paid source changed: '+str(path))
    return path


def load(name,path,wanted):
    if sha(path)!=wanted:
        raise ValueError('The frozen position observation or reference implementation changed')
    spec=importlib.util.spec_from_file_location(name,path)
    obj=importlib.util.module_from_spec(spec)
    sys.modules[name]=obj
    try:
        spec.loader.exec_module(obj)
    except BaseException:
        if sys.modules.get(name) is obj:
            sys.modules.pop(name)
        raise
    return obj


def exact_float(value):
    # Called only on already checked binary64 array scalars. No numerical
    # source query or independent material coordinate transformation occurs.
    return Q.from_float(float(value))


def all_true_sector_fractions(u,period,maximum_sectors=8):
    """Cover fixed literal u without assuming a binary and true sector agree."""
    if not isinstance(u,Q) or isinstance(u,bool):
        raise TypeError('The actual material argument must be an exact rational')
    lo,hi=period
    if not (isinstance(lo,Q) and isinstance(hi,Q) and 0<lo<=hi):
        raise ValueError('A paid positive exact true-period interval is required')
    if type(maximum_sectors) is not int or not 1<=maximum_sectors<=64:
        raise ValueError('Use an explicit finite verifier capacity, never a truncation')
    qlo,qhi=sorted((u/lo,u/hi))
    first,last=qlo.numerator//qlo.denominator,qhi.numerator//qhi.denominator
    if last-first+1>maximum_sectors:
        raise ValueError('The paid period interval leaves too many possible sectors; no branch was omitted')
    result=[]
    for k in range(first,last+1):
        a,b=max(Q(0),qlo-k),min(Q(1),qhi-k)
        if a<=b:
            result.append(dict(integer_sector=k,rotation_sector=k%3,
                fraction_interval=(a,b)))
    if not result:
        raise ArithmeticError('The complete true-period reduction produced no branch')
    return (qlo,qhi),result


def complete_hull(branches):
    if not branches or len({len(row) for row in branches})!=1:
        raise ValueError('All possible true branches must contain every position column')
    return [tuple((min(branch[j][axis][0] for branch in branches),
                   max(branch[j][axis][1] for branch in branches))
                  for axis in range(2)) for j in range(len(branches[0]))]


def read_actual_capture(path):
    """Read the actual source's complete metadata and selected literal arrays."""
    import numpy as np
    H=load('_natural_position_literal_reader',HELPER,HELPER_SHA)
    path=Path(path).resolve(strict=True)
    data=json.loads(path.read_text())
    expected=dict(
        all_physical_position_columns_and_three_cartesian_components_retained=True,
        observed_arguments_are_actual_flattened_cache_theta=True,
        original_sector_or_local_intermediates_observed=False,
        original_sector_or_local_or_rotation_recomputed=False,
        boundary_multiples_used_only_to_select_already_returned_rows=True,
        supplied_Ft_or_Ftt_captured=False,
        finite_position_derivative_consistency_claimed=False,
        supplied_physical_position_columns_claimed_derivatives_of_float_function=False,
        actual_output_or_cache_mutated=False,
        additional_numeric_core_inverse_phase_integral_field_or_J_calls=0,
        continuous_or_true_position_error_paid=False,
        surrounding_BVP_acceptance_inferred=False)
    if data.get('schema')!=CAPTURE_SCHEMA or any(data.get(k)!=v for k,v in expected.items()):
        raise ValueError('Use the genuine complete natural-return capture contract')
    if sha(checked_ref(data['source']))!=OBSERVER_SHA or sha(OBSERVER)!=OBSERVER_SHA:
        raise ValueError('The actual natural observer identity changed')
    if sha(checked_ref(data['binary_capture_helper']))!=HELPER_SHA:
        raise ValueError('The complete original binary-rule capture implementation changed')
    original=data['original_evaluate']
    if (sha(checked_ref(original['material_source']))!=H.MATERIAL_SHA256
            or original['actual_class']!='MaterialFlattenedSupportCore'
            or original['function_qualname']!='MaterialFlattenedSupportCore.evaluate'
            or sha(checked_ref(data['original_support_source']))!=H.SUPPORT_SHA256):
        raise ValueError('Use the actually returned original material/support source')
    context=data['immutable_execution_inputs']
    if not isinstance(context,dict) or not context:
        raise ValueError('The actual immutable execution context is absent')
    for item in context.values():
        checked_ref(item)
    rule_path=checked_ref(data['actual_core_rule'])
    rule,nodes,weights,coefficients=H.read_capture(rule_path)
    if rule['context_refs']!=context:
        raise ValueError('The actual return and original core rule have different execution contexts')
    p,n,s=data['physical_parameter_count'],data['actual_evaluated_argument_count'],data['selected_actual_point_count']
    if (type(p) is not int or p<1 or type(n) is not int or n<1
            or type(s) is not int or not 1<=s<=data['maximum_observed_points']<=32
            or len(coefficients)!=p or rule['physical_parameter_count']!=p
            or data['complete_physical_coefficient_C_bytes_sha256']
                !=rule['complete_physical_coefficients']['literal_C_bytes_sha256']):
        raise ValueError('All physical parameters and actual selected points are required')
    period=H.decode_scalar(data['literal_period_binary64'])
    halfperiod=H.decode_scalar(data['literal_halfperiod_binary64'])
    if not 0<halfperiod<period:
        raise ValueError('The captured original binary periods are inconsistent')
    array_path=checked_ref(data['complete_arrays'])
    names=('complete_evaluated_material_arguments','selected_indices','selected_material_arguments',
           'actual_returned_positions','actual_supplied_physical_position_columns')
    with np.load(array_path,allow_pickle=False) as pack:
        if set(pack.files)!=set(names):
            raise ValueError('The genuine complete natural query archive differs')
        arrays={name:pack[name] for name in names}
    shapes=dict(complete_evaluated_material_arguments=(n,),selected_indices=(s,),
        selected_material_arguments=(s,),actual_returned_positions=(s,3),
        actual_supplied_physical_position_columns=(s,p,3))
    for name,array in arrays.items():
        meta=data['complete_array_metadata'][name]
        integer=name=='selected_indices'
        if (array.shape!=shapes[name] or array.dtype.hasobject or array.dtype.itemsize!=8
                or array.dtype.kind!=('i' if integer else 'f')
                or not np.isfinite(array).all() or array.dtype.str!=meta['dtype']
                or list(array.shape)!=meta['shape']
                or hashlib.sha256(array.tobytes(order='C')).hexdigest()!=meta['literal_C_bytes_sha256']):
            raise ValueError('A complete observed literal array changed: '+name)
    indices=arrays['selected_indices']
    if (indices.tolist()!=data['selected_actual_indices']
            or any(not 0<=int(i)<n for i in indices)
            or any(int(a)>=int(b) for a,b in zip(indices,indices[1:]))
            or arrays['selected_material_arguments'].tobytes(order='C')
                !=arrays['complete_evaluated_material_arguments'][indices].tobytes(order='C')):
        raise ValueError('Selected actual arguments no longer refer to the original queried rows')
    theta=data['complete_actual_call_array_identities']['theta']
    if (theta['shape']!=[n] or theta['literal_C_bytes_sha256']
            !=data['complete_array_metadata']['complete_evaluated_material_arguments']['literal_C_bytes_sha256']):
        raise ValueError('The complete captured argument array does not match the actual return')
    for key,shape in [('returned_F',[n,3]),('cached_complete_supplied_position_columns',[p,n,3])]:
        value=data['complete_actual_call_array_identities'][key]
        if value['shape']!=shape or value['complete_array_read_without_full_copy'] is not True:
            raise ValueError('The source did not bind the complete original returned column shape')
    return H,data,rule,coefficients,arrays


def require_same_true_target(oracle,H,capture,rule,coefficients):
    old_path=checked_ref(oracle.report['actual_capture'])
    previous,old_nodes,old_weights,old_coefficients=H.read_capture(old_path)
    if (coefficients!=old_coefficients
            or capture['complete_physical_coefficient_C_bytes_sha256']
                !=oracle.report['actual_coefficient_C_bytes_sha256']):
        raise ValueError('A new coefficient vector needs a new paid true reference; no old bound is transferred')
    for key in ('base_mode','physical_parameter_count','quadrature_order','integration_cells',
                'transition_cells','literal_setting_binary64'):
        if rule[key]!=previous[key]:
            raise ValueError('The complete physical or finite construction setting differs: '+key)
    for key in ('material_source','original_support_source'):
        if rule[key]['sha256']!=previous[key]['sha256']:
            raise ValueError('The complete actual physical source differs: '+key)
    # This first consumer deliberately requires the same actual rule bits.
    # A true-field oracle could be reused for a separately proved rule-change
    # contract, but no such broader provenance substitution is made here.
    for key in ('gx','gw','complete_physical_coefficients','original_physical_coefficients'):
        if rule[key]['binary64_big_endian_words']!=previous[key]['binary64_big_endian_words']:
            raise ValueError('Retain the complete literal original construction input: '+key)
    return dict(original_paid_capture=ref(old_path),actual_natural_core_rule=capture['actual_core_rule'],
        all_physical_coefficients_equal=True,all_literal_settings_and_actual_rule_bits_equal=True,
        captured_column_indices_compared_to_canonical_true_physical_targets=True,
        alternate_generic_provider_parameterization_identity_inferred=False,
        solver_scaling_or_gauge_chain_rule_applied=False,
        original_finite_position_partial_calls_not_recomputed=True,
        actual_original_binary_period_used_only_as_finite_output_provenance=True)


def compare(capture_path,paid_report,outdir,*,maximum_sectors=8):
    started=time.monotonic()
    H,capture,rule,coefficients,arrays=read_actual_capture(capture_path)
    O=load('_natural_position_paid_true_oracle',ORACLE,ORACLE_SHA)
    oracle=O.PaidTrueMaterialPosition(paid_report)
    identity=require_same_true_target(oracle,H,capture,rule,coefficients)
    C,P,S,K=oracle.C,oracle.P,oracle.S,oracle.K
    out=Path(outdir).resolve()
    owner=C.EXECUTION_ROOT/'execution-root-owner.json'
    if C.EXECUTION_ROOT not in out.parents or sha(owner)!=C.EXECUTION_OWNER_SHA:
        raise ValueError('Place complete new posterior data in the owned ordinary-ext4 root')
    out.mkdir(parents=True,exist_ok=False)
    H.write_atomic(out/'input-binding.json',dict(schema=SCHEMA,source=ref(__file__),
        actual_capture=ref(capture_path),actual_arrays=capture['complete_arrays'],
        true_oracle_source=ref(ORACLE),paid_position_report=ref(paid_report),
        canonical_true_target_binding=identity,execution_root_owner=ref(owner)))
    p=len(coefficients)
    maxima=[Q(0)]*(p+1)
    rows=[]
    true_period=(2*oracle.L[0],2*oracle.L[1])
    for i,value in enumerate(arrays['selected_material_arguments']):
        u=exact_float(value)
        quotient,branches=all_true_sector_fractions(u,true_period,maximum_sectors)
        enclosed=[oracle.enclose_fraction_interval(*branch['fraction_interval'],
                    sector=branch['rotation_sector']) for branch in branches]
        boxes=complete_hull(enclosed)
        if len(boxes)!=p+1:
            raise ValueError('The paid oracle must cover geometry and all physical columns')
        literal=[arrays['actual_returned_positions'][i]]
        literal.extend(arrays['actual_supplied_physical_position_columns'][i])
        errors=[]
        for j,(actual,box) in enumerate(zip(literal,boxes)):
            x,y,z=map(exact_float,actual)
            dx=max(abs(x-box[0][0]),abs(x-box[0][1]))
            dy=max(abs(y-box[1][0]),abs(y-box[1][1]))
            error=P.sqrt_upper(dx*dx+dy*dy+z*z)
            errors.append(error);maxima[j]=max(maxima[j],error)
        rows.append(dict(selected_point=i,actual_original_query_index=int(arrays['selected_indices'][i]),
            actual_material_argument_exact=str(u),true_quotient_interval_exact=list(map(str,quotient)),
            all_possible_true_branches=[dict(integer_sector=b['integer_sector'],rotation_sector=b['rotation_sector'],
                true_fraction_interval_exact=list(map(str,b['fraction_interval']))) for b in branches],
            complete_true_position_enclosures=list(map(S.encode_complex,boxes)),
            complete_original_position_error_upper_bounds_exact=list(map(str,errors)),
            all_three_actual_cartesian_components_included=True,
            all_physical_position_columns_included=True))
    columns=H.write_atomic(out/'complete-selected-query-posterior.json',dict(schema=SCHEMA,
        actual_capture=ref(capture_path),paid_position_report=ref(paid_report),rows=rows,
        complete_columnwise_selected_query_maxima_exact=list(map(str,maxima))))
    summary=dict(geometry=P.upper_decimal(maxima[0]),first_physical_q=P.upper_decimal(maxima[1]),
        highest_physical_column=P.upper_decimal(maxima[-1]),
        maximum_physical_column=P.upper_decimal(max(maxima[1:])),
        complete_physical_column_norm=P.upper_decimal(P.sqrt_upper(sum((v*v for v in maxima[1:]),Q(0)))),
        complete_geometry_and_physical_column_norm=P.upper_decimal(P.sqrt_upper(sum((v*v for v in maxima),Q(0)))))
    record=dict(schema=SCHEMA,computed_utc=datetime.now(timezone.utc).isoformat(),source=ref(__file__),
        input_binding=ref(out/'input-binding.json'),actual_capture=ref(capture_path),
        observer_source=ref(OBSERVER),true_oracle_source=ref(ORACLE),
        paid_position_report=ref(paid_report),complete_selected_query_posterior=columns,
        canonical_true_target_binding=identity,selected_actual_queries=len(rows),
        complete_geometry_and_physical_columns=p+1,true_period_interval_exact=list(map(str,true_period)),
        actual_binary_period_word=capture['literal_period_binary64'],
        fixed_literal_u_used=True,binary_period_fraction_substituted=False,
        all_possible_true_sectors_retained=True,sector_rotation_uses_exact_threefold_symmetry=True,
        supplied_physical_position_columns_compared_to_true_physical_columns=True,
        finite_position_derivative_consistency_claimed=False,supplied_Ft_or_Ftt_compared=False,
        error_scope='Only every captured selected actual query, geometry and all supplied physical position columns',
        complete_column_norm_uses_per_column_selected_query_maxima=True,
        full_query_matrix_Frobenius_claimed=False,uncaptured_points_error_claimed=False,
        surrounding_BVP_or_lambda_one_acceptance_inferred=False,
        original_core_inverse_integral_field_RHS_Jacobian_or_BVP_calls=0,
        old_reference_points_or_kernel_recomputed=0,outward_error_summary=summary,
        execution_root_owner=ref(owner),seconds=time.monotonic()-started,
        maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    report=H.write_atomic(out/'report.json',record)
    return dict(status='actual_selected_finite_positions_compared_to_canonical_true_integral_target',
        report=report,outward_error_summary=summary,seconds=record['seconds'],
        maximum_rss_KiB=record['maximum_rss_KiB'])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe',action='store_true')
    parser.add_argument('--actual-capture',type=Path)
    parser.add_argument('--paid-position-report',type=Path)
    parser.add_argument('--outdir',type=Path)
    parser.add_argument('--maximum-possible-sectors',type=int,default=8)
    args=parser.parse_args()
    if args.describe:
        for path,wanted in [(OBSERVER,OBSERVER_SHA),(ORACLE,ORACLE_SHA),(HELPER,HELPER_SHA)]:
            if sha(path)!=wanted:
                raise ValueError('A declared exact source changed')
        print(json.dumps(dict(schema=SCHEMA,source=ref(__file__),observer=ref(OBSERVER),oracle=ref(ORACLE),
            literal_reader=ref(HELPER),actual_capture_required=True,current_paid_reference='initial_M40_only',
            actual_input_or_oracle_object_opened=False,original_numeric_calls=0,
            posterior_executed=False,zero_fake_positive_input=True),indent=2))
        return
    if args.actual_capture is None or args.paid_position_report is None or args.outdir is None:
        parser.error('Supply the genuine natural capture, complete paid position report and new owned output directory.')
    print(json.dumps(compare(args.actual_capture,args.paid_position_report,args.outdir,
        maximum_sectors=args.maximum_possible_sectors),allow_nan=False),flush=True)


if __name__=='__main__':
    main()
