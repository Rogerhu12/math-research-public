#!/usr/bin/env python3
"""Same-field full coordinate Hessian needed by the R99 geometry transfer.

Consume a genuinely complete R98 own-fixed time receipt and reuse its exact
source/atlas, complete original tail, whole mean and positive target frames.
Only new full spatial two-jet bounds are evaluated; no BVP, native, mean,
angular integration or old geometry certificate is rerun.  The scalar H2,
gamma and B2 are not supplied by samples or by normal-curvature summaries.

Independent v2 source binding. The mathematical report schema and all
scientific checks/formulas are inherited unchanged. The predecessor
source SHA256 is ce42c94743feec1d921b1037b96059f53c91932cab96633e691cd4ff630dafe8.
"""
import os
for _name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[_name] = '1'

import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import resource
import sys
import time
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import qr_fixed_complete_time_bounds_v2 as time_api
import rational_spatial_hessian_bounds as hessian

SCHEMA = 'genuine-own-fixed-complete-coordinate-spatial-Hessian-v1'
TIME_SOURCE_SHA = '7746ffb2ace96fd78e3cf7b0ae8a302503dbb391cbcde231a402a8843a67d560'
HESSIAN_ALGEBRA_SHA = 'bf1febbd9de77b1ac8bc20ed0233c64026ae8859f65ab462bf6f2f59dbd0a910'
PREFIX_SOURCE_SHA = time_api.PREFIX_SOURCE_SHA
CORE_ALGEBRA_SHA = time_api.CORE_ALGEBRA_SHA
SCALAR_KEYS = ('coordinate_Hessian_Frobenius_upper','inverse_metric_operator_upper',
               'normalized_coordinate_second_upper')
prefix_api,bounds = time_api.prefix_api,time_api.bounds
sha,ref,encode,write,module = time_api.sha,time_api.ref,time_api.encode,time_api.write,time_api.module
checked,read_bound = time_api.checked,time_api.read_bound


def complete_time_contract(path):
    value,reference = read_bound(path)
    if (value.get('schema') != time_api.SCHEMA
            or value.get('status') != 'actual_complete_closed_map_R98_time_constants_certified'
            or value.get('source') != ref(time_api.__file__)
            or value.get('whole_surface_time_constants_certified') is not True
            or value.get('all_declared_chart_domains_covered') is not True
            or value.get('all_field_data_checked_at_consumption') is not True
            or value.get('all_main_proof_receipts_and_sources_rechecked_at_completion') is not True
            or value.get('complete_components') != list(time_api.REQUIRED_COMPONENTS)
            or value.get('required_components') != list(time_api.REQUIRED_COMPONENTS)
            or value.get('pending_components') != []
            or value.get('true_integral_field_is_definition') is not True
            or value.get('finite_GL_position_derivatives_substituted') is not False):
        raise ValueError('Require the truly complete same-atlas R98 receipt, not a prepared or partial result')
    sources = value['source_hashes']
    for filename,digest in sources.items():
        checked(dict(path=filename,sha256=digest))
    for path,digest in ((Path(time_api.__file__),TIME_SOURCE_SHA),
                       (Path(prefix_api.__file__),PREFIX_SOURCE_SHA),
                       (Path(bounds.__file__),CORE_ALGEBRA_SHA)):
        if sources.get(str(path.resolve())) != digest or sha(path) != digest:
            raise ValueError('The completed mathematical time-source contract changed: '+str(path))
    for key in ('source_run','geometry_bundle','actual_complete_definition','prefix_time_component',
                'complete_original_tail_certificate','actual_complete_time_span_records'):
        checked(value[key])
    if (set(value['R98_constants']) != {'M2_exact','Mg2_exact','Vg1_exact'}
            or any(Q(v) < 0 for v in value['R98_constants'].values())):
        raise ValueError('The completed exact time constants are missing')
    return value,reference


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--complete-time',type=Path,required=True)
    parser.add_argument('--outdir',type=Path,required=True)
    args = parser.parse_args()
    if sha(time_api.__file__) != TIME_SOURCE_SHA or sha(hessian.__file__) != HESSIAN_ALGEBRA_SHA:
        raise ValueError('The reviewed whole-time producer or exact Hessian algebra requires an explicit new version')
    time_value,time_reference = complete_time_contract(args.complete_time)
    gate = module('_actual_complete_H2_own_gate',prefix_api.PAIR_GATE,prefix_api.PAIR_GATE_SHA)
    source,duplicate,agreement,algebra,roots = gate.accepted_pair(SimpleNamespace(
        left_source_run=checked(time_value['source_run']),
        right_source_run=checked(time_value['source_run']),left_coupling_summary=None))
    del duplicate
    out = args.outdir.resolve()
    if (source['role'] != 'own_accepted_QR_fixed_metric_return'
            or any(out == root or root in out.parents for root in roots)
            or out == time_api.REPO or time_api.REPO in out.parents):
        raise ValueError('Require a genuine own return and scratch-only output')
    prefix,core,unused,prefix_reference = time_api.read_prefix_component(
        checked(time_value['prefix_time_component']),source,agreement,gate)
    del unused
    certificate_path = checked(time_value['complete_original_tail_certificate'])
    certificate_snapshot,certificate_reference = read_bound(certificate_path)
    tail = gate.complete_tail_class(algebra)(source,certificate_path,roots)
    if (tail.summary != certificate_snapshot
            or prefix_reference != time_value['prefix_time_component']
            or certificate_reference != time_value['complete_original_tail_certificate']
            or source['source_run'] != time_value['source_run']
            or gate.source_metadata(source) != time_value['actual_source']
            or agreement['fixed_problem'] != time_value['fixed_problem']
            or tail.summary['geometry_bundle'] != time_value['geometry_bundle']
            or tail.summary['geometry_bundle'] != prefix['field_definition']['geometry_bundle']
            or tail.outer != Q(tail.nodes[0]['R_exact_binary'])):
        raise ValueError('The complete temporal, spatial and final-physical-H fields differ')
    definition = time_api.read_definition(checked(time_value['actual_complete_definition']),source,prefix,tail)
    if (definition['atlas'] != time_value['actual_complete_atlas_definition']
            or definition['canonical_marker_metadata'] != time_value['canonical_marker_metadata']
            or definition['input_reference'] != time_value['actual_complete_definition']):
        raise ValueError('The exact complete atlas or fixed canonical marker changed')
    for key in ('phase_end_exact','held_width_exact','cylinder_half_length_exact'):
        if time_value[key] != prefix[key]:
            raise ValueError('A whole-time parameter differs from the original same-field component: '+key)
    original = module('_actual_H2_complete_prefix_reader',prefix_api.PREFIX_READER,prefix_api.PREFIX_READER_SHA)
    field = original.load_field(source,checked(prefix['field_definition']['table_report']),
        checked(prefix['field_definition']['cut_report']),agreement['fixed_problem'])
    if (field['identity'] != prefix['field_definition']
            or time_value['cut_width_exact'] != field['identity']['cut_definition']['cut_width_exact']):
        raise ValueError('The full physical prefix/cut definition is not the completed time field')
    angular = prefix_api.new_fourth(field,core,original)
    # The original exact span algebra is reused. Angular 0..3 tables and
    # finite mean are read unchanged, not reconstructed or reintegrated.
    polynomials = original.RadialPolynomials(field,algebra)
    background = dict(time_value['background_arclength_bound'])
    expected_background = Path(source['origin_repo'])/'topics/visible-flex-held-10pct/results/R58-q060-valley-background-height-and-curvature.md'
    if (background['source'] != ref(expected_background)
            or background['definition_sha256'] != algebra.DEFINITION_SHA
            or Q(background['meridional_curvature_upper_exact']) != 8
            or background.get('same_background_identity_validated_by_original_complete_tail_gate') is not True):
        raise ValueError('The exact complete R58 true background contract is required')
    # The full original CompleteTail validator, not this string, has already
    # paid DEFINITION_SHA, every literal parameter and the normalization gate.
    w,K = Q(41,100),Q(8)
    out.mkdir(parents=True,exist_ok=False)
    started = time.monotonic()
    components = {}
    report = dict(schema=SCHEMA,status='actual_complete_coordinate_Hessian_running',source=ref(__file__),
        actual_complete_time_bounds=time_reference,source_run=source['source_run'],
        actual_source=gate.source_metadata(source),fixed_problem=agreement['fixed_problem'],
        geometry_bundle=time_value['geometry_bundle'],actual_complete_definition=definition['input_reference'],
        actual_complete_atlas_definition=definition['atlas'],
        canonical_marker_metadata=definition['canonical_marker_metadata'],
        phase_end_exact=time_value['phase_end_exact'],held_width_exact=time_value['held_width_exact'],
        cut_width_exact=time_value['cut_width_exact'],cylinder_half_length_exact=time_value['cylinder_half_length_exact'],
        R98_constants=time_value['R98_constants'],
        true_integral_field_is_definition=True,finite_GL_position_derivatives_substituted=False,
        coordinate_norm='Vector Hessian Frobenius with the complete mixed-entry factor 2; the same prefix, physical-R, common-arclength and Cartesian charts as the completed R98 atlas.',
        normalized_second_definition='sup |D2_coord X[v,v]| for a g-unit vector v in each fixed declared chart; no covariant/normal-only substitution.',
        original_complete_time_source_relabelled_or_rewritten=False,
        background=dict(source=ref(expected_background),definition_sha256=algebra.DEFINITION_SHA,
            true_slope_upper_exact=str(w),true_principal_curvature_upper_exact=str(K),
            complete_original_parameter_normalization_gate_reused=True),
        all_declared_chart_domains_covered=False,complete_components=[],
        pending_components=list(time_api.REQUIRED_COMPONENTS),
        actual_complete_spatial_Hessian_certified=False,
        geometry_transfer_or_temporal_interpolation_executed=False,
        BVP_native_mean_angular_integration_or_old_certificate_recomputed=False,
        source_hashes=prefix_api.loaded_mathematical_sources(roots))
    for path in (Path(__file__),Path(hessian.__file__),Path(time_api.__file__),Path(prefix_api.__file__),
                 Path(bounds.__file__),Path(algebra.__file__),prefix_api.PAIR_GATE,
                 prefix_api.PREFIX_READER,prefix_api.PAIR_ALGEBRA,expected_background):
        report['source_hashes'][str(path.resolve())] = sha(path)
    write(out/'summary.json',report)
    prefix_records = out/'complete-prefix-Hessian-spans.jsonl'
    tail_records = out/'complete-tail-Hessian-spans.jsonl'
    try:
        prefix_peak = {key:Q(0) for key in SCALAR_KEYS}
        prefix_cursor,prefix_count = Q(0),0
        with checked(prefix['actual_span_records']).open() as rows, prefix_records.open('x') as stream:
            for line in rows:
                row = json.loads(line)
                left,right = Q(row['left']),Q(row['right'])
                if row['index'] != prefix_count or left != prefix_cursor or left >= right:
                    raise ValueError('The inherited exact full prefix cover changed')
                complete = prefix_api.span_bounds(field,polynomials.span(left,right),angular,
                    left,right,algebra,original)
                if Q(row['material_chart_rho_lower']) != complete['inverse_chart']['rho_lower']:
                    raise ValueError('The actual shared material chart or interval changed')
                result = hessian.prefix_hessian(complete['physical_theta'],Q(row['true_target_radius_lower']))
                for key in SCALAR_KEYS:
                    prefix_peak[key] = max(prefix_peak[key],result[key])
                saved = dict(index=prefix_count,left_exact=str(left),right_exact=str(right),
                    spatial_second_bounds=result,
                    original_time_span_sha256=hashlib.sha256(line.encode()).hexdigest())
                stream.write(json.dumps(encode(saved),separators=(',',':'),allow_nan=False)+'\n')
                stream.flush();os.fsync(stream.fileno())
                prefix_count += 1;prefix_cursor=right
                report.update(completed_prefix_spans=prefix_count,seconds=time.monotonic()-started)
                if prefix_count%32 == 0:
                    write(out/'summary.json',report)
                    print(json.dumps(dict(prefix_spans=prefix_count,total=prefix['total_spans'])),flush=True)
        if prefix_count != prefix['total_spans'] or prefix_cursor != field['end']:
            raise ValueError('The original full prefix/cut Hessian cover is incomplete')
        for name in prefix_api.COMPLETE_COMPONENTS[:2]:
            components[name] = dict(prefix_peak)
        components['central_cylinder'] = {key:value for key,value in
            hessian.cylinder_hessian(core['kappa_material_derivatives'][0]).items() if key in SCALAR_KEYS}
        peaks = {kind:{key:Q(0) for key in SCALAR_KEYS} for kind in time_api.KINDS}
        counts = {kind:0 for kind in time_api.KINDS}
        cursor,count,inner_seen,deep_seen = Q(0),0,False,False
        with tail_records.open('x') as stream:
            for span in tail.spans():
                if span.left != cursor or not span.left < span.right:
                    raise ValueError('The actual full-tail coordinate cover has a gap or overlap')
                provenance = dict(span.provenance)
                kind,left,right = provenance['kind'],span.left,span.right
                if kind == 'inner_rotational_disk':
                    if inner_seen or left != 0 or right != tail.Ri or span.polys:
                        raise ValueError('The actual inner disk/annulus partition changed')
                    inner_seen=True;kind='inner_rotational_annulus';left=tail.cuff
                elif kind == 'own_deep_C2_collar':
                    if deep_seen or left != tail.Ri or right != tail.R0:
                        raise ValueError('The actual full deep collar is incomplete')
                    deep_seen=True
                elif kind != 'finite_shared_R_stage':
                    raise ValueError('Unknown whole-tail chart component')
                result = hessian.complete_tail_hessian(span.polys,tail.keys,left,right,algebra=algebra,
                    background_slope_upper=w,background_curvature_upper=K,
                    background_only=(kind=='inner_rotational_annulus'))
                for key in SCALAR_KEYS:
                    peaks[kind][key] = max(peaks[kind][key],result[key])
                saved = dict(index=count,kind=kind,left_exact=str(left),right_exact=str(right),
                    actual_span=provenance,spatial_second_bounds=result)
                stream.write(json.dumps(encode(saved),separators=(',',':'),allow_nan=False)+'\n')
                stream.flush();os.fsync(stream.fileno())
                cursor=span.right;count+=1;counts[kind]+=1
                report.update(completed_tail_spans=count,complete_native_stages=tail.completed_stages,
                    complete_native_spans=tail.completed_native_spans,seconds=time.monotonic()-started)
                if count%128 == 0:
                    write(out/'summary.json',report)
                    print(json.dumps(dict(tail_spans=count,native_stages=tail.completed_stages)),flush=True)
        expected = sum(row['spans'] for row in tail.proofs.values())
        if (not inner_seen or not deep_seen or cursor != tail.outer
                or tail.completed_stages != tail.S or tail.completed_native_spans != expected
                or counts['finite_shared_R_stage'] != expected
                or counts['inner_rotational_annulus'] != 1 or counts['own_deep_C2_collar'] != 1
                or time_value['complete_native_stages'] != tail.S
                or time_value['complete_native_spans'] != expected):
            raise ValueError('The complete actual same-time field inventory was not covered')
        for kind,names in (('finite_shared_R_stage',time_api.TAIL_COMPONENTS[0:2]),
                           ('own_deep_C2_collar',time_api.TAIL_COMPONENTS[2:4]),
                           ('inner_rotational_annulus',time_api.TAIL_COMPONENTS[4:6])):
            for name in names:
                components[name] = dict(peaks[kind])
        disk = hessian.canonical_disk_hessian(definition['canonical_marker_metadata'])
        for name in time_api.TAIL_COMPONENTS[6:8]:
            components[name] = {key:disk[key] for key in SCALAR_KEYS}
        if set(components) != set(time_api.REQUIRED_COMPONENTS) or len(components) != 11:
            raise ArithmeticError('The complete Cartesian/annular/common-seam atlas was not covered')
        global_bounds = {key:max(row[key] for row in components.values()) for key in SCALAR_KEYS}
        if global_bounds['normalized_coordinate_second_upper'] > (
                global_bounds['coordinate_Hessian_Frobenius_upper']*
                global_bounds['inverse_metric_operator_upper']):
            raise ArithmeticError('The normalized complete Hessian exceeds its other valid product bound')
        for item in (time_reference,prefix_reference,certificate_reference,definition['input_reference'],
                     prefix['actual_span_records'],time_value['actual_complete_time_span_records']):
            checked(item)
        for key in ('table_report','cut_report','defining_jets','angular_tables','cut_data','geometry_bundle'):
            original.check(field['identity'][key])
        for key in ('source_run','raw','physical','final_height_binding','final_packet',
                    'runtime','baseline','port','native_manifest'):
            gate.checked_path(source[key])
        for filename,digest in report['source_hashes'].items():
            if sha(filename) != digest:
                raise ValueError('An actual spatial-bound mathematical provider changed during the cover')
        report.update(status='actual_complete_same_atlas_spatial_Hessian_certified',
            actual_complete_spatial_Hessian_certified=True,all_declared_chart_domains_covered=True,
            complete_components=list(time_api.REQUIRED_COMPONENTS),pending_components=[],
            component_bounds=components,global_bounds=global_bounds,
            R99_constants=dict(H2_exact=str(global_bounds['coordinate_Hessian_Frobenius_upper']),
                gamma_exact=str(global_bounds['inverse_metric_operator_upper']),
                B2_exact=str(global_bounds['normalized_coordinate_second_upper'])),
            complete_prefix_records=ref(prefix_records),complete_tail_records=ref(tail_records),
            completed_prefix_spans=prefix_count,completed_tail_spans=count,
            complete_native_stages=tail.completed_stages,complete_native_spans=tail.completed_native_spans,
            all_actual_saved_modes_and_entire_height_mean_retained=True,
            actual_background_spatial_height_derivatives_retained=True,
            same_physical_material_atlas_as_complete_time_receipt=True,
            all_field_data_checked_at_consumption=True,
            all_main_proof_receipts_and_sources_rechecked_at_completion=True,
            seconds=time.monotonic()-started,maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        write(out/'summary.json',report)
        print(json.dumps(dict(status=report['status'],summary=ref(out/'summary.json'),
            complete_components=11)),flush=True)
    except BaseException as error:
        report.update(status='actual_complete_spatial_Hessian_execution_incomplete',
            actual_exception_type=type(error).__name__,actual_exception=str(error),
            seconds=time.monotonic()-started)
        for path,key in ((prefix_records,'actual_partial_prefix_records'),(tail_records,'actual_partial_tail_records')):
            if path.exists():report[key]=ref(path)
        write(out/'summary.json',report)
        raise


if __name__ == '__main__':
    main()
