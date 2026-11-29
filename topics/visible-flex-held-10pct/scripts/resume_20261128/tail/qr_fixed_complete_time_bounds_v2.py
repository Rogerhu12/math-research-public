#!/usr/bin/env python3
"""Complete R98 time constants of one genuine own fixed closed Cartesian map.

Inherit the genuinely completed same-field prefix/cut/cylinder component;
stream every actual shared-R finite stage and its own full deep collar;
explicitly include the inner rotational annulus and the fixed Cartesian
marker disks. No BVP/native/mean/old-tail regeneration is invoked.

The exact global constants describe the true-integral map. They do not turn
the finite Gauss query's returned jets into derivatives of its finite queried
position, or turn a sampled metric maximum into an endpoint metric theorem.

Independent v2 source binding. The mathematical report schema and all
scientific checks/formulas are inherited unchanged. The predecessor
source SHA256 is 8ea02d051debad7535e608f3f75fd1adcb6796022b8fc0e2f5dd24e31f75565f.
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
import qr_fixed_prefix_time_bounds_v2 as prefix_api
import rational_time_jet_bounds as bounds
import rational_tail_time_bounds as tail_bounds

REPO, SCRIPTS, ANALYTIC = prefix_api.REPO, prefix_api.SCRIPTS, prefix_api.ANALYTIC
SCHEMA = 'genuine-own-fixed-complete-closed-map-rational-R98-time-bounds-v1'
PREFIX_SOURCE_SHA = '0660f44385999865aa210da6ac5d438324fed0435f9ad49f6e91934933fd9118'
CORE_ALGEBRA_SHA = '2fe82629e52bc916e2624403b111ca021290c8f57aa55791b9a2ff8511b3e3af'
GEOMETRY_ENTRY_SHA = 'f7d03306323bf11f5ab83e2e22926932c7aff0322621ec94d413383c286fdef0'
FIXED_ATLAS_SHA = 'ea1bd53b8a5ff8c23f68d1c08e49f47f688345050556ccd04277d31afd2afbc5'
MARKER_SHA = '06c97cc20934e08b217dfa04891145e61e1f926c35a8a1c88eee05cd1c8c1060'
SCALAR_KEYS = prefix_api.SCALAR_KEYS
KINDS = ('finite_shared_R_stage','own_deep_C2_collar','inner_rotational_annulus')
TAIL_COMPONENTS = (
    'upper_complete_finite_tail','lower_reflected_complete_finite_tail',
    'upper_deep_collar','lower_reflected_deep_collar',
    'upper_rotational_inner_annulus','lower_reflected_rotational_inner_annulus',
    'upper_cartesian_marker_disk','lower_cartesian_marker_disk')
REQUIRED_COMPONENTS = prefix_api.COMPLETE_COMPONENTS+TAIL_COMPONENTS
sha, ref, encode, write, module = (getattr(prefix_api,name)
    for name in ('sha','ref','encode','write','module'))


def read(path):
    return json.loads(Path(path).read_text())


def read_bound(path):
    path = Path(path).resolve()
    content = path.read_bytes()
    return json.loads(content),dict(path=str(path),sha256=hashlib.sha256(content).hexdigest())


def checked(item):
    path = Path(item['path']).resolve()
    if ref(path) != item:
        raise ValueError('An actual bound input changed: '+str(path))
    return path


def read_prefix_component(path, source, agreement, gate):
    """Inherit complete genuine scalar receipts, never an incomplete prefix."""
    path = Path(path).resolve()
    value,reference = read_bound(path)
    if (value.get('schema') != prefix_api.SCHEMA
            or value.get('status') != 'actual_prefix_cut_cylinder_R98_time_constants_certified'
            or value.get('prefix_cut_cylinder_time_constants_certified') is not True
            or value.get('whole_surface_time_constants_certified') is not False
            or value.get('exact_full_coverage_checked') is not True
            or value.get('all_bound_inputs_rechecked') is not True
            or value.get('all_actual_modes_and_final_finite_mean_retained') is not True
            or value.get('old_angular_table_relabelled') is not False
            or value.get('complete_components') != list(prefix_api.COMPLETE_COMPONENTS)
            or value.get('pending_components') != list(prefix_api.PENDING_COMPONENTS)
            or value.get('actual_source') != gate.source_metadata(source)
            or value.get('fixed_problem') != agreement['fixed_problem']):
        raise ValueError('Require a genuinely completed prefix component of this identical own fixed field')
    sources = value['source_hashes']
    if (sources.get(str(Path(prefix_api.__file__).resolve())) != PREFIX_SOURCE_SHA
            or sources.get(str(Path(bounds.__file__).resolve())) != CORE_ALGEBRA_SHA):
        raise ValueError('The actual prefix time proof used a different mathematical entry')
    for filename,digest in sources.items():
        checked(dict(path=filename,sha256=digest))
    identity = value['field_definition']
    for name in ('table_report','cut_report','defining_jets','angular_tables','cut_data','geometry_bundle'):
        checked(identity[name])
    settings = agreement['fixed_problem']['core_settings']
    settings_q = {name:Q.from_float(float(settings[key])) for name,key in (
        ('homotopy','homotopy'),('halfwidth','halfwidth'),
        ('transition','transition'),('curvature','target_curvature'))}
    if settings_q['homotopy'] != 1 or Q.from_float(float(settings['curvature_blend'])) != 1:
        raise ValueError('The complete held time family requires the actual lambda-one circle')
    coefficients = [Q.from_float(float(x)) for x in source['record']['returned_support_coefficients']]
    if len(coefficients) != source['record']['modes']:
        raise ValueError('The entire actual support must enter the time-bound core')
    core = bounds.true_core_bounds(coefficients,**settings_q)
    if encode(core) != value['true_core_bounds']:
        raise ValueError('The inherited time bounds used another true support or normalization')
    phase,held,h = (Q(value[key]) for key in
        ('phase_end_exact','held_width_exact','cylinder_half_length_exact'))
    if (min(phase,held,h) <= 0
            or settings_q['halfwidth']-(phase+held)/2 != Q(value['strict_circle_window_margin_exact'])
            or Q(value['strict_circle_window_margin_exact']) <= 0):
        raise ValueError('The actual affine phase, complete held sweep or positive cylinder changed')
    rows_path = checked(value['actual_span_records'])
    peak = {key:Q(0) for key in SCALAR_KEYS}
    cursor, count, grid = Q(0),0,[Q(0)]
    with rows_path.open() as stream:
        for line in stream:
            row = json.loads(line)
            left,right = Q(row['left']),Q(row['right'])
            if (row['index'] != count or left != cursor or right <= left
                    or Q(row['true_target_radius_lower']) <= 0
                    or Q(row['material_chart_rho_lower']) <= 0
                    or set(row['time_constants']) != set(SCALAR_KEYS)):
                raise ValueError('A complete prefix time receipt has a gap or invalid frame')
            for key in SCALAR_KEYS:
                bound = Q(row['time_constants'][key])
                if bound < 0:
                    raise ValueError('An inherited time majorant is negative')
                peak[key] = max(peak[key],bound)
            count += 1; cursor = right; grid.append(right)
    if (count != value['total_spans'] or count != value['completed_spans']
            or value['physical_s_range'] != ['0',str(cursor)]
            or hashlib.sha256(('\n'.join(map(str,grid))+'\n').encode()).hexdigest()
                != value['exact_common_grid_sha256']
            or encode(peak) != value['prefix_time_constants']):
        raise ValueError('The complete prefix maximum differs from its exact covered journal')
    cylinder = prefix_api.cylinder_bounds(core,phase,settings_q['curvature'],h)
    combined = {key:max(peak[key],cylinder[key]) for key in SCALAR_KEYS}
    if (encode(cylinder) != value['cylinder_time_constants']
            or encode(combined) != value['combined_prefix_cut_cylinder_time_constants']):
        raise ValueError('The actual cylinder or completed component maximum changed')
    return value,core,combined,reference


def read_definition(path, source, prefix, tail):
    """Bind the same reviewed complete map and unchanged canonical R67 cap."""
    path = Path(path).resolve()
    value,reference = read_bound(path)
    expected_bundle = prefix['field_definition']['geometry_bundle']
    status = value.get('status')
    if status == 'own_fixed_actual_complete_closed_map_defined':
        adapter = module('_actual_R98_own_geometry_contract',HERE/'qr_fixed_geometry_entry.py',GEOMETRY_ENTRY_SHA)
        state = dict(context=source['context'],provenance=source['accepted_gate_provenance'],view=source['view'])
        adapter.require_own(state,value,'definition')
        atlas,node_ref = value['complete_atlas_definition'],value['full_node_check']
        if (value['source_run'] != source['source_run']
                or value.get('full_source_height_identity_checked') is not True
                or value.get('source_tail_is_own_fixed_actual') is not True
                or value.get('actual_new_finite_closed_map_constructed') is not True
                or value.get('full_saved_spectrum_and_entire_mean_retained') is not True
                or value['complete_finite_stage_count'] != tail.S
                or value['modes'] != source['record']['modes']
                or Q.from_float(float(value['cut_width'])) != Q(prefix['field_definition']['cut_definition']['cut_width_exact'])
                or Q.from_float(float(value['cylinder_half_length'])) != Q(prefix['cylinder_half_length_exact'])
                or value.get('canonical_r67_marker') is not True or value['marker_strength'] != 0
                or atlas['source'] != value['own_fixed_atlas_source']
                or atlas['canonical_R67_marker_source'] != value['canonical_marker_source']):
            raise ValueError('The extended own-map definition lost its genuine complete field binding')
        saved_marker_metadata = value['canonical_marker_metadata']
    elif status == 'own_fixed_actual_complete_map_constructed':
        atlas,node_ref = value['definition'],value['verified_node_index']
        if value.get('complete_field_constructed') is not True or value.get('nonlinear_solves_executed') != 0:
            raise ValueError('The direct own-map entry did not return its genuine complete definition')
        saved_marker_metadata = None
    else:
        raise ValueError('Unknown actual own fixed complete-map definition schema')
    if (value['geometry_bundle'] != expected_bundle
            or value['geometry_bundle'] != tail.summary['geometry_bundle']):
        raise ValueError('The inherited time component and complete actual atlas differ')
    if (atlas['source_kind'] != source['source_kind']
            or atlas['source_model_kind'] != source['record']['model_kind']
            or atlas['actual_fixed_source'] != source['accepted_gate_provenance']
            or atlas['source']['sha256'] != FIXED_ATLAS_SHA
            or atlas['complete_cut_width_exact'] != prefix['field_definition']['cut_definition']['cut_width_exact']
            or atlas['cylinder_half_length_exact'] != prefix['cylinder_half_length_exact']
            or atlas['canonical_R67_marker'] is not True
            or atlas['full_tail_mean_retained'] is not True
            or atlas['complete_saved_spectrum_retained'] is not True):
        raise ValueError('The complete true-integral atlas or canonical cap source changed')
    actual_tail = atlas['actual_complete_tail']
    if (actual_tail['source_kind'] != source['source_kind']
            or actual_tail['source_run'] != source['source_run']
            or actual_tail['fixed_problem'] != source['record']['fixed_problem']
            or actual_tail['full_height_binding'] != source['final_height_binding']
            or actual_tail['full_height_packet'] != source['final_packet']
            or actual_tail['raw_height_substituted'] is not False
            or actual_tail['numerical_field_arrays_changed'] is not False):
        raise ValueError('The declared complete atlas uses another actual physical-H tail')
    for item in (value['geometry_bundle'],node_ref,atlas['source'],
                 atlas['canonical_R67_marker_source'],atlas['original_atlas_source']):
        checked(item)
    if node_ref['sha256'] != tail.bundle['canonical_node_index']['sha256']:
        raise ValueError('The defined map and entire native stage chain have different common nodes')
    marker_path = checked(atlas['canonical_R67_marker_source'])
    if sha(marker_path) != MARKER_SHA:
        raise ValueError('A new cap design needs an explicit genuine time-map contract')
    marker = module('_actual_R98_original_canonical_marker',marker_path,MARKER_SHA)
    canonical = marker.UniversalThreefoldMarker(float(tail.cuff)/2)
    canonical_metadata = canonical.metadata()
    if saved_marker_metadata is not None and canonical_metadata != saved_marker_metadata:
        raise ValueError('The actual complete map changed a canonical radius, amplitude or full rational marker')
    return dict(original_definition_status=status,atlas=atlas,
        input_reference=reference,
        canonical_marker_metadata=canonical_metadata,
        canonical_metadata_origin=('same_literal_cuff_and_reviewed_deterministic_canonical_constructor'
            if saved_marker_metadata is None else 'same_actual_saved_complete_definition_metadata'),
        original_definition_relabelled_or_rewritten=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('source-run','prefix-time','tail-certificate','complete-definition','outdir'):
        parser.add_argument('--'+name,type=Path,required=True)
    args = parser.parse_args()
    out = args.outdir.resolve()
    if out == REPO or REPO in out.parents:
        raise ValueError('All actual continuous bound journals stay outside git')
    if sha(prefix_api.__file__) != PREFIX_SOURCE_SHA or sha(bounds.__file__) != CORE_ALGEBRA_SHA:
        raise ValueError('The reviewed prefix time component requires a new explicit source version')
    gate = module('_actual_complete_R98_own_gate',prefix_api.PAIR_GATE,prefix_api.PAIR_GATE_SHA)
    source,duplicate,agreement,algebra,roots = gate.accepted_pair(SimpleNamespace(
        left_source_run=args.source_run.resolve(),right_source_run=args.source_run.resolve(),
        left_coupling_summary=None))
    del duplicate
    if source['role'] != 'own_accepted_QR_fixed_metric_return':
        raise ValueError('Only the actual own fixed map is supported by this complete time entry')
    if any(out == root or root in out.parents for root in roots):
        raise ValueError('The complete time result cannot be inside a preserved source tree')
    prefix,core,prefix_constants,prefix_reference = read_prefix_component(args.prefix_time,source,agreement,gate)
    certificate_snapshot,certificate_reference = read_bound(args.tail_certificate)
    tail = gate.complete_tail_class(algebra)(source,args.tail_certificate.resolve(),roots)
    if tail.summary != certificate_snapshot:
        raise ValueError('The complete tail certificate changed during actual source validation')
    if tail.summary['geometry_bundle'] != prefix['field_definition']['geometry_bundle']:
        raise ValueError('The complete finite tail is not the same prefix/cut field')
    # The literal c=Rc gate in CompleteTail is essential: the reviewed atlas
    # r(R)=R+(c-Rc)S(...) is then the identity on its whole repair strip.
    if tail.outer != Q(tail.nodes[0]['R_exact_binary']):
        raise ValueError('A nonidentity physical radius chart requires its own time bounds')
    definition = read_definition(args.complete_definition,source,prefix,tail)
    phase = Q(prefix['phase_end_exact'])
    curvature = core['curvature']
    center = core['held_circle_center_norm_upper']
    background = Path(source['origin_repo'])/'topics/visible-flex-held-10pct/results/R58-q060-valley-background-height-and-curvature.md'
    # Original validate_inputs has already checked the exact DEFINITION_SHA,
    # all literal physical/calibration parameters and original normalization.
    background_bound = dict(source=ref(background),definition_sha256=algebra.DEFINITION_SHA,
        meridional_curvature_upper_exact='8',arclength_radius_second_upper_exact='8',
        derivation='|R_ss|=|kappa_mer|*|w|/sqrt(1+w*w)<=8',
        same_background_identity_validated_by_original_complete_tail_gate=True,
        background_height_and_full_zero_mean_time_derivatives_exactly_zero=True)
    out.mkdir(parents=True,exist_ok=False)
    started = time.monotonic()
    pending = list(TAIL_COMPONENTS)
    report = dict(schema=SCHEMA,status='actual_complete_closed_map_time_bounds_running',source=ref(__file__),
        source_run=source['source_run'],actual_source=gate.source_metadata(source),
        fixed_problem=agreement['fixed_problem'],geometry_bundle=tail.summary['geometry_bundle'],
        actual_complete_definition=definition['input_reference'],
        actual_complete_atlas_definition=definition['atlas'],
        actual_definition_status=definition['original_definition_status'],
        actual_definition_relabelled_or_rewritten=False,
        prefix_time_component=prefix_reference,complete_original_tail_certificate=certificate_reference,
        complete_tail_identity=tail.identity(),phase_end_exact=str(phase),
        held_width_exact=prefix['held_width_exact'],
        cut_width_exact=prefix['field_definition']['cut_definition']['cut_width_exact'],
        cylinder_half_length_exact=prefix['cylinder_half_length_exact'],
        canonical_marker_metadata=definition['canonical_marker_metadata'],
        canonical_marker_metadata_origin=definition['canonical_metadata_origin'],
        affine_phase_definition='alpha(t)=phase_end*t',
        background_arclength_bound=background_bound,
        coordinate_norm='Maximum of coordinate position, Jacobian Frobenius and symmetric Hessian Frobenius on the prefix/common-arclength and Cartesian tail/disk charts; physical-R charts are also bounded.',
        normalized_norm='Operator of Dpartial_t^p X times the same actual g inverse square root.',
        true_integral_field_is_definition=True,finite_GL_position_derivatives_substituted=False,
        complete_components=list(prefix_api.COMPLETE_COMPONENTS),pending_components=pending,
        required_components=list(REQUIRED_COMPONENTS),whole_surface_time_constants_certified=False,
        all_declared_chart_domains_covered=False,
        complete_native_stages=0,complete_native_spans=0,completed_time_spans=0,
        endpoint_metric_operator_error_certified=False,metric_error_input=None,
        source_math_or_cap_design_changed=False,old_field_bounds_reused=False,
        BVP_or_native_called=False,temporal_interpolation_executed=False,C2_limit_proved=False,
        source_hashes=prefix_api.loaded_mathematical_sources(roots))
    for path in (Path(__file__),Path(tail_bounds.__file__),Path(bounds.__file__),Path(prefix_api.__file__),
                 prefix_api.PAIR_GATE,Path(algebra.__file__),HERE/'qr_fixed_geometry_entry.py',background):
        report['source_hashes'][str(path.resolve())] = sha(path)
    write(out/'summary.json',report)
    peaks = {kind:{key:Q(0) for key in SCALAR_KEYS} for kind in KINDS}
    counts = {kind:0 for kind in KINDS}
    cursor,inner_seen,deep_seen = Q(0),False,False
    records = out/'complete-tail-time-spans.jsonl'
    try:
        with records.open('x') as stream:
            for span in tail.spans():
                if span.left != cursor or not span.left < span.right:
                    raise ValueError('The actual full-tail iterator has a radial gap or overlap')
                metadata = dict(span.provenance)
                kind = metadata['kind']
                left,right,polynomials = span.left,span.right,span.polys
                if kind == 'inner_rotational_disk':
                    if inner_seen or left != 0 or right != tail.Ri or polynomials:
                        raise ValueError('The complete inner rotational region changed')
                    inner_seen = True
                    # This is a genuine annulus outside the Cartesian cuff
                    # disk, not an omitted subregion of the deep collar.
                    kind,left = 'inner_rotational_annulus',tail.cuff
                    metadata.update(kind=kind,original_region_exact=[str(span.left),str(span.right)],
                        actual_cartesian_disk_handled_separately=True)
                elif kind == 'own_deep_C2_collar':
                    if deep_seen or left != tail.Ri or right != tail.R0:
                        raise ValueError('The exact own-deep collar coverage changed')
                    deep_seen = True
                elif kind != 'finite_shared_R_stage':
                    raise ValueError('Unknown actual complete-tail chart component')
                result = tail_bounds.complete_fourier_span(polynomials,tail.keys,left,right,
                    curvature=curvature,phase_end=phase,held_center_norm=center,algebra=algebra,
                    arclength_radius_second_upper=Q(8),background_only=(kind=='inner_rotational_annulus'))
                for key in SCALAR_KEYS:
                    peaks[kind][key] = max(peaks[kind][key],result[key])
                counts[kind] += 1
                row = dict(index=report['completed_time_spans'],kind=kind,
                    left_exact=str(left),right_exact=str(right),actual_span=metadata,
                    time_constants={key:result[key] for key in SCALAR_KEYS},
                    coordinate_chart_constants={key:result[key] for key in
                        ('physical_R_coordinate_C2_time_second','common_arclength_coordinate_C2_time_second',
                         'Cartesian_annulus_coordinate_C2_time_second')},
                    recomputable_complete_majorant_sha256=hashlib.sha256(json.dumps(encode(result),
                        sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest())
                stream.write(json.dumps(encode(row),separators=(',',':'),allow_nan=False)+'\n')
                stream.flush();os.fsync(stream.fileno())
                cursor = span.right
                report.update(completed_time_spans=report['completed_time_spans']+1,
                    complete_native_stages=tail.completed_stages,
                    complete_native_spans=tail.completed_native_spans,
                    actual_completed_component_counts=counts,seconds=time.monotonic()-started)
                if report['completed_time_spans']%128 == 0:
                    report['partial_component_maxima'] = peaks
                    write(out/'summary.json',report)
                    print(json.dumps(dict(completed_time_spans=report['completed_time_spans'],
                        native_stages=tail.completed_stages,seconds=report['seconds'])),flush=True)
        expected_spans = sum(row['spans'] for row in tail.proofs.values())
        if (not inner_seen or not deep_seen or cursor != tail.outer
                or tail.completed_stages != tail.S or tail.completed_native_spans != expected_spans
                or counts['finite_shared_R_stage'] != expected_spans
                or counts['inner_rotational_annulus'] != 1 or counts['own_deep_C2_collar'] != 1):
            raise ValueError('The entire actual native, deep and inner-annulus inventory is incomplete')
        disk = tail_bounds.fixed_cartesian_disk(tail.cuff,curvature=curvature,
            phase_end=phase,held_center_norm=center)
        components = {}
        for key in prefix_api.COMPLETE_COMPONENTS:
            components[key] = dict(prefix_constants)
        for kind,names in (
            ('finite_shared_R_stage',TAIL_COMPONENTS[0:2]),
            ('own_deep_C2_collar',TAIL_COMPONENTS[2:4]),
            ('inner_rotational_annulus',TAIL_COMPONENTS[4:6])):
            for name in names:
                components[name] = dict(peaks[kind])
        for name in TAIL_COMPONENTS[6:8]:
            components[name] = {key:disk[key] for key in SCALAR_KEYS}
        if set(components) != set(REQUIRED_COMPONENTS) or len(components) != 11:
            raise ArithmeticError('The complete declared physical atlas inventory is not covered')
        global_bounds = {key:max(item[key] for item in components.values()) for key in SCALAR_KEYS}
        # Compare the actual input snapshots, not freshly generated references.
        for key in ('prefix_time_component','actual_complete_definition','complete_original_tail_certificate'):
            checked(report[key])
        for key in ('source_run','raw','physical','final_height_binding','final_packet',
                    'runtime','baseline','port','native_manifest'):
            gate.checked_path(source[key])
        for path,digest in report['source_hashes'].items():
            if sha(path) != digest:
                raise ValueError('A bound time-proof mathematical source changed during the full cover')
        report.update(status='actual_complete_closed_map_R98_time_constants_certified',
            complete_components=list(REQUIRED_COMPONENTS),pending_components=[],
            whole_surface_time_constants_certified=True,all_declared_chart_domains_covered=True,
            complete_native_stages=tail.completed_stages,complete_native_spans=tail.completed_native_spans,
            actual_complete_time_span_records=ref(records),component_time_constants=components,
            global_time_constants_exact=global_bounds,
            R98_constants=dict(M2_exact=str(global_bounds['coordinate_C2_time_second']),
                Mg2_exact=str(global_bounds['normalized_jacobian_time_second']),
                Vg1_exact=str(global_bounds['normalized_jacobian_time_first'])),
            actual_Cartesian_disk_bound=disk,
            radial_component_partition_exact=dict(Cartesian_disks=['0',str(tail.cuff)],
                inner_rotational_annuli=[str(tail.cuff),str(tail.Ri)],
                own_deep_collars=[str(tail.Ri),str(tail.R0)],
                complete_finite_tails=[str(tail.R0),str(tail.outer)]),
            all_field_data_checked_at_consumption=True,
            all_main_proof_receipts_and_sources_rechecked_at_completion=True,
            seconds=time.monotonic()-started,
            maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        report.pop('partial_component_maxima',None)
        write(out/'summary.json',report)
        print(json.dumps(dict(status=report['status'],summary=ref(out/'summary.json'),
            native_stages=tail.completed_stages,native_spans=tail.completed_native_spans,
            complete_components=len(REQUIRED_COMPONENTS))),flush=True)
    except BaseException as error:
        report.update(status='actual_complete_closed_map_time_bound_execution_incomplete',
            actual_exception_type=type(error).__name__,actual_exception=str(error),
            seconds=time.monotonic()-started)
        if records.exists():
            report['actual_partial_time_span_records'] = ref(records)
        write(out/'summary.json',report)
        raise


if __name__ == '__main__':
    main()
