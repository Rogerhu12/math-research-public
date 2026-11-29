#!/usr/bin/env python3
"""Assemble a complete same-g own/own finite C2 pair, over the whole time range.

Both inputs must already have genuine complete prefix/cut and full-tail pair
certificates.  This reader checks their exact common covers and original
maxima, their entire source/mean/physical-H identities, and both actual atlas
definitions.  It adds the previously excluded cylinder, canonical disks and
held-frame difference.  No core, quadrature, interval enclosure, BVP, native
flow, Jacobian, mean table or numerical point is regenerated.

The result concerns the existing declared true-integral Cartesian maps.  A
finite Gauss position query is not substituted for that mathematical field.
One finite pair is not a Cauchy estimate or a continuous exact isometry.
"""
import argparse
import copy
from fractions import Fraction as Q
import gzip
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import resource
import sys
import time

HERE = Path(__file__).resolve().parent
ANALYTIC = HERE.parent/'analytic'
SCRIPTS = HERE.parents[1]
TOPIC = SCRIPTS.parent
REPO = TOPIC.parents[1]
SCHEMA = 'genuine-own-fixed-complete-closed-same-atlas-finite-C2-pair-v1'
SOURCE_KIND = 'accepted_original_support_qr_anchor_fixed_metric_actual_dn_physical_height'
FIXED_KIND = 'original_r53_literal_fixed_metric_qr_anchor_actual_dn_v1'
PREFIX_SCHEMA = 'genuine-QR-fixed-problem-complete-prefix-cut-same-material-theta-C2-v1'
TAIL_SCHEMA = 'genuine-QR-fixed-problem-complete-tail-finite-C2-pair-v1'
BACKGROUND_DEFINITION = 'e764e2cc370f0b7a8a55324f2744702017c16690195f45db92ca66b9781bae56'
PINS = {
    'tail/complete_closed_pair_c2_bounds.py':
        '407dcc7917117e5ba6c7e941ed61153e5e2dbba7c0c4db31a6490da5a9d08942',
    'tail/qr_fixed_complete_tail_c2.py':
        '9fb2d61fbdb5d339d8958ede8eb43a1ee21ad23230125fcd7e253062c145cce8',
    'analytic/qr_fixed_complete_prefix_c2.py':
        '44d8eec55efe5b41772aa11b798bb709ad34345c185ab7c040c3a331adcf8d69',
    'analytic/prefix_physical_theta_c2_bounds.py':
        'f45298d263a09cca3b015b8f61fdfed2033167180867d667574cdd018cae560c',
    'analytic/qr_fixed_actual_cartesian_prefix.py':
        '3e341d44b6c4a3976b266f7791e5a542447e39a3bfe6260bd7a6a92779224a0b',
    'analytic/qr_fixed_support_actual_model.py':
        'b91f99d95856ba918adb1a23f9155376d7994213381dfb0f37517358f68a477c',
    'analytic/qr_fixed_support_actual_acceptance.py':
        'c6725635805af27b9ef31ff7f0be2f2169dc58126d17711488d0803417f5284f',
    'analytic/qr_fixed_actual_prefix_continuous.py':
        'eb5ceef73221e761bf8de9d80e0e60454c2db19e794909a09f6859bcc157e323',
    'analytic/qr_fixed_actual_closed_map.py':
        'ea1bd53b8a5ff8c23f68d1c08e49f47f688345050556ccd04277d31afd2afbc5',
    'tail/qr_fixed_geometry_entry.py':
        'f7d03306323bf11f5ab83e2e22926932c7aff0322621ec94d413383c286fdef0',
    'tail/universal_threefold_marker.py':
        '06c97cc20934e08b217dfa04891145e61e1f926c35a8a1c88eee05cd1c8c1060',
    'tail/actual_closed_map_v2.py':
        '3742d3041daad388cc26d63fb7e4300732459f076327938a39ef92b7f3603ee5',
}
OLD_PAIR_SHA = 'efcbcf6694c7327ca7ffe062aa883dd1226b75a884d9a3fb1f7249946ba11d33'
BACKGROUND_PROOF_SHA = '6c85383d7e1f84a7c498fd904b6ee443582fe8557e10ca973f776c06b59b8ed2'
SOURCE_KEYS = ('role', 'source_kind', 'source_run', 'raw', 'physical',
    'final_height_binding', 'final_packet', 'runtime', 'baseline', 'port',
    'native_manifest', 'mean_nodes', 'origin_repo', 'accepted_gate_provenance')
COMPONENTS = ('upper_prefix_and_cut', 'lower_reflected_prefix_and_cut',
    'central_cylinder', 'upper_complete_finite_tail', 'lower_reflected_complete_finite_tail',
    'upper_deep_collar', 'lower_reflected_deep_collar',
    'upper_rotational_inner_annulus', 'lower_reflected_rotational_inner_annulus',
    'upper_cartesian_marker_disk', 'lower_cartesian_marker_disk')


def ref(path):
    path = Path(path).resolve()
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda:stream.read(1024*1024), b''):
            digest.update(chunk)
    return dict(path=str(path), sha256=digest.hexdigest())


def read(path):
    return json.loads(Path(path).read_text())


def literal(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise TypeError('Require a finite literal numeric definition')
    return Q.from_float(value) if isinstance(value, float) else Q(value)


def canonical_sha(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'),
                                    allow_nan=False).encode()).hexdigest()


def load_module(name, path):
    path = Path(path).resolve()
    if name in sys.modules:
        value = sys.modules[name]
        if Path(value.__file__).resolve() != path:
            raise ValueError('Use a fresh process for the actual frozen source providers')
        return value
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    sys.modules[name] = value
    spec.loader.exec_module(value)
    return value


def pin_sources():
    answer = {}
    for name, digest in PINS.items():
        item = ref(HERE.parent/name)
        if item['sha256'] != digest:
            raise ValueError('An exact complete-pair provider needs an explicit new version: '+name)
        answer[name] = item
    return answer


class Inputs:
    """Streaming identity checks; scientific coefficients are never rederived."""
    def __init__(self):
        self.references = {}

    def check(self, item):
        path = Path(item['path']).resolve()
        if str(path) != item['path']:
            raise ValueError('An actual source reference is not its absolute recorded path')
        old = self.references.get(str(path))
        if old is not None and old != item['sha256']:
            raise ValueError('The same path is being assigned different scientific bytes')
        if old is None and ref(path)['sha256'] != item['sha256']:
            raise ValueError('A bound complete-pair input changed: '+str(path))
        self.references[str(path)] = item['sha256']
        return path

    def json(self, item):
        return read(self.check(item))

    def file(self, path):
        item = ref(path)
        return self.json(item), item

    def finish(self):
        for path, digest in self.references.items():
            if ref(path)['sha256'] != digest:
                raise ValueError('A complete-pair input changed during collection: '+path)


def sources(args, inputs):
    # Genuine acceptance precedes any import of a frozen geometry provider.
    sys.path.insert(0, str(ANALYTIC))
    reader = load_module('qr_fixed_actual_cartesian_prefix', ANALYTIC/'qr_fixed_actual_cartesian_prefix.py')
    continuous = load_module('_closed_pair_own_continuous', ANALYTIC/'qr_fixed_actual_prefix_continuous.py')
    result = []
    for path in (args.left_source_run, args.right_source_run):
        record, physical, view, provenance = reader.accepted_fixed(path)
        del physical
        if (record['model_kind'] != FIXED_KIND or provenance['source_kind'] != SOURCE_KIND
                or record['core_settings'] != record['fixed_problem']['core_settings']):
            raise ValueError('Only two genuine own returns of the unchanged fixed problem are supported')
        context = continuous.FixedActualContext('complete-closed-finite-pair')
        context.capture(path, record, view, provenance)
        source = dict(role='own_accepted_QR_fixed_metric_return', source_kind=SOURCE_KIND,
            source_run=ref(path), raw=ref(Path(path).resolve().parent/record['raw_return']['file']),
            physical=view['physical'], final_height_binding=view['height_reference'],
            final_packet=view['packet'], runtime=provenance['runtime_tail_configuration'],
            baseline=provenance['base_tail_configuration'], port=provenance['actual_source_port'],
            native_manifest=provenance['native_manifest'], mean_nodes=record['mean_nodes'],
            origin_repo=str(Path(record['fixed_problem']['original_repository']).resolve()),
            accepted_gate_provenance=provenance, record=record, view=view, context=context)
        for name in ('source_run', 'raw', 'physical', 'final_height_binding', 'final_packet',
                     'runtime', 'baseline', 'port', 'native_manifest'):
            inputs.check(source[name])
        result.append(source)
    if result[0]['record']['fixed_problem'] != result[1]['record']['fixed_problem']:
        raise ValueError('The complete fixed problems differ; independent own labels do not establish same g')
    return reader, result


def metadata(source):
    return {key:copy.deepcopy(source[key]) for key in SOURCE_KEYS}


def prefix_cover(value, inputs, algebra):
    if (value.get('schema') != PREFIX_SCHEMA
            or value.get('status') != 'complete_true_integral_prefix_cut_same_theta_finite_pair_certified'
            or value.get('finite_pair_C2_certified') is not True
            or value.get('same_physical_material_theta') is not True
            or value.get('same_computational_psi_substituted') is not False
            or value.get('no_rigid_phase_height_or_core_center_alignment') is not True
            or value.get('all_complete_planar_height_and_zero_modes_retained') is not True
            or value.get('reflected_prefix_has_identical_component_bounds') is not True
            or value.get('cylinder_tail_marker_and_phase_frame_not_in_this_report') is not True):
        raise ValueError('Require the genuinely complete prefix/cut finite pair at the same physical theta')
    own_source = str(ANALYTIC/'qr_fixed_complete_prefix_c2.py')
    if value['source_hashes'].get(own_source) != PINS['analytic/qr_fixed_complete_prefix_c2.py']:
        raise ValueError('The complete prefix pair was not returned by this explicit reviewed producer')
    for path, digest in value['source_hashes'].items():
        inputs.check(dict(path=path, sha256=digest))
    maximum = {key:Q(0) for key in algebra.SIX}
    cursor, count, grid = Q(0), 0, [Q(0)]
    with inputs.check(value['complete_common_spans']).open() as stream:
        for line in stream:
            row = json.loads(line)
            left, right = Q(row['left_exact']), Q(row['right_exact'])
            if row['ordinal'] != count or left != cursor or right <= left:
                raise ValueError('The already certified prefix cover has a gap or duplicate')
            if set(row['physical']) != {str(key) for key in algebra.SIX}:
                raise ValueError('A completed prefix span omitted a physical two-jet')
            for key in maximum:
                maximum[key] = max(maximum[key], algebra.nonnegative(row['physical'][str(key)], 'prefix span'))
            cursor = right; count += 1; grid.append(right)
    if (count < 1 or count != value['total_common_spans'] or count != value['completed_spans']
            or value['physical_s_range'] != ['0', str(cursor)]
            or value['last_right_exact'] != str(cursor)
            or hashlib.sha256(('\n'.join(map(str, grid))+'\n').encode()).hexdigest()
                != value['exact_common_grid_sha256']
            or {key:Q(value['physical_C2_component_bounds'][str(key)]['upper_exact']) for key in maximum}
                != maximum):
        raise ValueError('The saved complete prefix maximum or physical domain changed')
    expected = dict(position=maximum[0, 0],
        gradient_frobenius_squared=maximum[1, 0]**2+maximum[0, 1]**2,
        hessian_frobenius_squared=maximum[2, 0]**2+2*maximum[1, 1]**2+maximum[0, 2]**2)
    if {key:Q(value['grouped_derivative_bounds'][key]['upper_exact']) for key in expected} != expected:
        raise ValueError('The complete derivative Frobenius convention changed')
    return maximum, cursor


def tail_cover(value, inputs, algebra):
    if (value.get('schema') != TAIL_SCHEMA
            or value.get('status') != 'two_genuine_QR_same_metric_complete_tail_finite_C2_difference_enclosed'
            or value.get('complete') is not True
            or value.get('exact_radial_spectral_comparison_complete') is not True
            or value.get('exact_common_R_partition_consumed_both_complete_maps') is not True
            or value.get('comparison_complete_for_declared_two_finite_maps') is not True
            or value.get('identical_background_canceled_symbolically') is not True
            or value.get('absolute_Delta_Z_cut_bounded') is not True
            or value.get('cylinder_and_marker_differences_included') is not False
            or value.get('exact_cut_seam_corrections_included') is not False
            or value.get('rigid_or_height_alignment_performed') is not False
            or value['same_true_background_definition_sha256'] != BACKGROUND_DEFINITION
            or value['source'] != ref(HERE/'qr_fixed_complete_tail_c2.py')
            or value['original_exact_comparison']['sha256'] != OLD_PAIR_SHA):
        raise ValueError('Require the original complete physical-R Cartesian tail pair, including both disks')
    inputs.check(value['source']); inputs.check(value['original_exact_comparison'])
    maximum = {key:Q(0) for key in algebra.SIX}
    first2 = second2 = cursor = Q(0)
    count = 0
    with gzip.open(inputs.check(value['common_span_certificate']), 'rt') as stream:
        for line in stream:
            row = json.loads(line)
            left, right = map(Q, row['R_exact'])
            if row['common_span'] != count or left != cursor or right <= left:
                raise ValueError('The complete common physical-radius partition changed')
            if set(row['derivative_bounds_exact']) != {str(a)+','+str(b) for a,b in algebra.SIX}:
                raise ValueError('A complete tail comparison omitted a polar two-jet')
            for key in maximum:
                maximum[key] = max(maximum[key], algebra.nonnegative(
                    row['derivative_bounds_exact'][str(key[0])+','+str(key[1])], 'tail span'))
            first2 = max(first2, algebra.nonnegative(row['disk_first_Frobenius_squared_upper_exact'], 'tail gradient'))
            second2 = max(second2, algebra.nonnegative(row['disk_second_Frobenius_squared_upper_exact'], 'tail Hessian'))
            cursor = right; count += 1
    zlo, zhi = map(Q, value['literal_finite_cut_heights']['Delta_Z_cut_interval_exact'])
    if zlo != zhi:
        raise ValueError('The declared finite cut zero modes must be literal exact values')
    b0 = Q(value['absolute_position_difference_upper']['upper_exact'])
    b1 = Q(value['disk_first_derivative_operator_upper']['upper_exact'])
    b2 = Q(value['disk_second_derivative_bilinear_upper']['upper_exact'])
    if (count < 1 or count != value['common_spans'] or value['domain_R_exact'] != ['0',str(cursor)]
            or {key:Q(value['derivative_bounds_exact'][str(key[0])+','+str(key[1])]) for key in maximum} != maximum
            or Q(value['position_difference_relative_to_Delta_Z_cut']['upper_exact']) != maximum[0,0]
            or b0 != maximum[0,0]+abs(zlo) or min(b0,b1,b2) < 0
            or b1*b1 < first2 or b2*b2 < second2
            or Q(value['absolute_C2_norm_upper']['upper_exact']) != max(b0,b1,b2)):
        raise ValueError('The inherited absolute height or complete Cartesian C2 maximum changed')
    return dict(position=b0, first=b1, second=b2), cursor, zlo


def field_identity(source, pdef, tdef, height, inputs, reader):
    """Bind inherited certificates to this entire immutable actual field."""
    if {key:tdef[key] for key in SOURCE_KEYS} != metadata(source):
        raise ValueError('A complete tail comparison belongs to a different actual fixed return')
    context = source['context']
    table, cut = inputs.json(pdef['table_report']), inputs.json(pdef['cut_report'])
    context.require_report(table); context.require_report(cut)
    for key in ('defining_jets','angular_tables','cut_data','geometry_bundle'):
        inputs.check(pdef[key])
    if (pdef['table_status'] != table['status'] or pdef['cut_status'] != cut['status']
            or table['status'] != 'complete_angular_three_jet_interval_tables'
            or table['defining_jets'] != pdef['defining_jets']
            or table['angular_tables'] != pdef['angular_tables']
            or table['oracle'] != pdef['core_oracle']
            or cut['cut_definition'] != pdef['cut_definition']
            or cut['cut_data'] != pdef['cut_data']
            or cut['defining_jets'] != table['defining_jets']
            or Path(cut['table_report']).resolve() != Path(pdef['table_report']['path'])
            or cut['table_report_sha256'] != pdef['table_report']['sha256']
            or dict(path=cut['geometry_bundle'], sha256=cut['geometry_bundle_sha256']) != pdef['geometry_bundle']
            or pdef['geometry_bundle'] != tdef['geometry_bundle']):
        raise ValueError('The complete literal prefix/cut and tail are different finite maps')
    for report in (table, cut):
        for path,digest in report['source_hashes'].items():
            inputs.check(dict(path=path,sha256=digest))
    problem, settings = source['record']['fixed_problem'], source['record']['core_settings']
    oracle = table['oracle']
    if (table['source_run_sha256'] != source['source_run']['sha256']
            or Path(table['source_run']).resolve() != Path(source['source_run']['path'])
            or table['physical_sha256'] != source['physical']['sha256']
            or table['modes'] != source['record']['modes'] or table['mean_nodes'] != source['mean_nodes']
            or table['source_mean_gauss_order'] != 6 or table['homotopy'] != 1
            or table.get('right_sector_endpoint_gram_equals_left_exactly') is not True
            or oracle['queried_core_kind'] != 'true-R53-material-support'
            or oracle['true_period'] != '2*pi/3' or oracle['zero_phase_specialization'] is not True
            or oracle['source_field_relabelled'] is not False
            or not oracle['phase_controls_exact']
            or any(Q(x) != 0 for x in oracle['phase_controls_exact'])
            or list(map(Q,oracle['anchor_support_exact']))
                != list(map(literal,source['record']['returned_support_coefficients']))
            or len(oracle['anchor_support_exact']) != source['record']['modes']):
        raise ValueError('Require the entire genuine true-integral core and frozen literal mean')
    for name,key in (('homotopy_exact','homotopy'),('S_exact','halfwidth'),
                     ('b_exact','transition'),('k_exact','target_curvature')):
        if Q(oracle[name]) != literal(settings[key]):
            raise ValueError('A true-core material parameter changed')
    rho = 1-sum((abs((1-9*(j+1)**2)*Q(x))
                 for j,x in enumerate(oracle['anchor_support_exact'])),Q(0))
    if rho <= 0 or Q(oracle['rho_lower_exact']) != rho:
        raise ValueError('The same complete true inverse-angle bound is required')
    bundle = inputs.json(tdef['geometry_bundle'])
    index, manifest, mean = [inputs.json(bundle[key]) for key in
                             ('canonical_node_index','shared_R_manifest','mean_chain')]
    summary = inputs.json(tdef['tail_certificate_summary'])
    if (bundle.get('all_stages_exported') is not True or bundle.get('complete_finite_C2_stage_chain') is not True
            or bundle['status'] != 'accepted_new_tail_shared_R_representation_exported'
            or bundle['geometry_schema'] != 'actual-m3-native-tail-geometry-v2'
            or summary['geometry_bundle'] != tdef['geometry_bundle']
            or summary['source'] != tdef['actual_summary_producer']
            or summary.get('all_finite_stages_audited') is not True
            or summary.get('finite_tail_to_its_own_deep_disk_C2') is not True
            or bundle['accepted_packet'] != source['final_packet']
            or tdef['accepted_packet'] != source['final_packet']
            or tdef['shared_R_manifest'] != bundle['shared_R_manifest']
            or tdef['original_mean_chain'] != bundle['mean_chain']
            or tdef['canonical_node_index'] != bundle['canonical_node_index']
            or tdef['spectrum'] != bundle['spectrum'] or tdef['spectrum_contract'] != bundle['spectrum_contract']
            or index.get('all_stages_exported') is not True
            or index.get('all_finite_stage_adjacencies_verified') is not True
            or index['manifest'] != bundle['shared_R_manifest']
            or index['spectrum_contract'] != bundle['spectrum_contract']
            or manifest['spectrumContract'] != bundle['spectrum_contract']
            or manifest['input'] != bundle['mean_chain'] or manifest['existingCheckpoint'] != source['final_packet']
            or mean['checkpoint'] != source['final_packet'] or mean['all_stage_input_maximum_difference'] != 0):
        raise ValueError('A complete original stage/mean/common-two-jet identity changed')
    unused_packet, unused_modes, binding_validation = reader.validate_bundle_binding(
        bundle,source['record'],source['view'],source['accepted_gate_provenance'])
    del unused_packet, unused_modes
    for key in ('background_record','packet_spectrum_validator','complete_spectrum_source','full_height_helper'):
        inputs.check(binding_validation[key])
    for path,digest in binding_validation['actual_geometry_provider_sources'].items():
        inputs.check(dict(path=path,sha256=digest))
    for key in ('source','spectrum_contract'):
        inputs.check(bundle[key])
    for item in bundle['representation_sources'].values():
        inputs.check(item)
    S = index['finite_stage_count']
    if (type(S) is not int or S < 1 or S != tdef['finite_stage_count']
            or len(manifest['files']) != S or {x['stage'] for x in manifest['files']} != set(range(S))
            or len(summary['stages']) != S or {x['stage'] for x in summary['stages']} != set(range(S))
            or len(mean['mean_chain']) != S+1):
        raise ValueError('The complete finite-chain inventory is missing or duplicated')
    # Hash every already certified stage and receipt, but do not parse its
    # polynomial arrays or repeat any enclosure/native computation.
    for item in manifest['files']:
        inputs.check(item)
    for item in summary['stages']:
        inputs.check(item['certificate'])
    for item in summary['mathematical_sources'].values():
        inputs.check(item)
    inputs.check(summary['source']); inputs.check(summary['normalization'])
    for item in tdef['actual_component_certificate_summaries']:
        inputs.check(item)
    constants = inputs.json(summary['constants'])
    definition = {key:constants[key] for key in ('parameters','cells','checkpoint_sha256','factory_sha256')}
    if (canonical_sha(definition) != BACKGROUND_DEFINITION
            or any(constants['parameters'].get(key) != x for key,x in problem['physical_tail_parameters'].items())
            or any(manifest['physicalParameters'].get(key) != x for key,x in problem['physical_tail_parameters'].items())):
        raise ValueError('The two fields must retain the literal complete R58 background')
    Rc, a = (literal(problem['physical_tail_parameters'][key]) for key in ('rCut','rCuff'))
    c = Q(index['cut_node']['R_exact_binary'])
    mu = Q(index['cut_node']['mean_perturbation_exact_binary'])
    deep = inputs.json(summary['deep_collar']['certificate'])
    inputs.check(tdef['actual_deep_proof_producer'])
    if (c != Rc or not 0 < a < Rc or Q(tdef['original_mu_cut_exact']) != mu
            or mu != literal(mean['mean_chain'][0][0])
            or deep['source'] != tdef['actual_deep_proof_producer']
            or deep['C2_outer_match_exact'] is not True or deep['C2_inner_zero_two_jet_exact'] is not True
            or Q(deep['cuff_R_exact']) != a or deep['true_background_definition_sha256'] != BACKGROUND_DEFINITION
            or tdef['own_collar_R_exact'] != [deep['inner_R_exact'],deep['outer_R_exact']]
            or not a < Q(deep['inner_R_exact']) < Q(deep['outer_R_exact']) < Rc):
        raise ValueError('A nonidentity cut-radius map or different complete deep collar needs its own comparison')
    if (height['table_report'] != pdef['table_report'] or height['literal_defining_jets'] != pdef['defining_jets']
            or height['source_run'] != source['source_run'] or height['physical'] != source['physical']
            or height['source_kind'] != source['source_kind']
            or height['final_physical_height_binding'] != source['final_height_binding']
            or height['mean_nodes'] != source['mean_nodes'] or height['source_mean_gauss_order'] != 6
            or Q(height['exact_entire_tail_cut_mean']) != mu
            or Q(height['exact_background_cut_height_zb']) != Q(height['exact_finite_prefix_cut_height'])+mu):
        raise ValueError('The absolute cut and pole height came from another mean or finite field')
    return dict(bundle=bundle,index=index,S=S,Rc=Rc,a=a,mu=mu,
        zcut=Q(height['exact_finite_prefix_cut_height']),background=definition,
        summary=summary,field_definition=pdef,deep=deep,binding_validation=binding_validation)


def atlas_definition(path, source, field, inputs, reader):
    value, reference = inputs.file(path)
    status = value.get('status')
    if status == 'own_fixed_actual_complete_closed_map_defined':
        geo = load_module('_complete_closed_pair_geometry_contract',HERE/'qr_fixed_geometry_entry.py')
        geo.require_own(dict(context=source['context'],provenance=source['accepted_gate_provenance'],
                            view=source['view']),value,'definition')
        atlas, node = value['complete_atlas_definition'],value['full_node_check']
        saved_marker = value['canonical_marker_metadata']
        if (value['source_run'] != source['source_run']
                or value.get('full_source_height_identity_checked') is not True
                or value.get('source_tail_is_own_fixed_actual') is not True
                or value.get('actual_new_finite_closed_map_constructed') is not True
                or value.get('full_saved_spectrum_and_entire_mean_retained') is not True
                or value['complete_finite_stage_count'] != field['S'] or value['modes'] != source['record']['modes']
                or literal(value['cut_width']) != Q(atlas['complete_cut_width_exact'])
                or literal(value['cylinder_half_length']) != Q(atlas['cylinder_half_length_exact'])
                or value['canonical_r67_marker'] is not True or value['marker_strength'] != 0
                or value['own_fixed_atlas_source'] != atlas['source']
                or value['canonical_marker_source'] != atlas['canonical_R67_marker_source']):
            raise ValueError('The completed own atlas lost its actual source/cylinder/cap identity')
    elif status == 'own_fixed_actual_complete_map_constructed':
        atlas, node = value['definition'],value['verified_node_index']
        saved_marker = None
        if value.get('complete_field_constructed') is not True or value.get('nonlinear_solves_executed') != 0:
            raise ValueError('The direct own atlas was not actually constructed')
    else:
        raise ValueError('Require an actual complete own-map definition from one reviewed producer')
    if (value['geometry_bundle'] != field['field_definition']['geometry_bundle']
            or atlas['source_kind'] != source['source_kind'] or atlas['source_model_kind'] != FIXED_KIND
            or atlas['actual_fixed_source'] != source['accepted_gate_provenance']
            or atlas['source']['sha256'] != PINS['analytic/qr_fixed_actual_closed_map.py']
            or atlas['original_atlas_source']['sha256'] != PINS['tail/actual_closed_map_v2.py']
            or atlas['complete_cut_width_exact'] != field['field_definition']['cut_definition']['cut_width_exact']
            or atlas['full_tail_mean_retained'] is not True or atlas['complete_saved_spectrum_retained'] is not True
            or atlas['source_record_relabelled_or_rewritten'] is not False
            or atlas['canonical_R67_marker'] is not True
            or node['sha256'] != field['bundle']['canonical_node_index']['sha256']):
        raise ValueError('The complete prefix/cut/tail pair is not the recorded complete atlas')
    actual = atlas['actual_complete_tail']
    if (actual['source_kind'] != source['source_kind'] or actual['source_run'] != source['source_run']
            or actual['fixed_problem'] != source['record']['fixed_problem']
            or actual['full_height_binding'] != source['final_height_binding']
            or actual['full_height_packet'] != source['final_packet']
            or actual['raw_height_substituted'] is not False or actual['numerical_field_arrays_changed'] is not False
            or actual['actual_producer'] != field['bundle']['source']
            or actual['actual_representation_sources'] != field['bundle']['representation_sources']
            or actual['original_finite_tail_methods_source'] != atlas['original_atlas_source']
            or actual['validation'] != field['binding_validation']):
        raise ValueError('The closed map uses a different actual full physical-H tail')
    for item in (node,atlas['source'],atlas['original_atlas_source'],atlas['canonical_R67_marker_source']):
        inputs.check(item)
    marker_path = inputs.check(atlas['canonical_R67_marker_source'])
    if ref(marker_path)['sha256'] != PINS['tail/universal_threefold_marker.py']:
        raise ValueError('A different marker design needs an explicit complete-pair contract')
    marker = load_module('_complete_closed_pair_canonical_marker',marker_path)
    canonical = marker.UniversalThreefoldMarker(float(field['a'])/2).metadata()
    if (Q(canonical['radius_exact_binary']) != field['a']/2
            or saved_marker is not None and canonical != saved_marker
            or canonical['boundary_cartesian_two_jet_exactly_zero'] is not True):
        raise ValueError('The actual fixed cap radius/amplitude/rational function changed')
    h = Q(atlas['cylinder_half_length_exact'])
    if not 0 < h <= literal(.005):
        raise ValueError('Require the same positive recorded short-cylinder domain')
    return dict(reference=reference,atlas=atlas,node_index=node,canonical_marker=canonical,h=h)


def describe():
    return dict(schema=SCHEMA,source=ref(__file__),source_dependencies=pin_sources(),
        genuine_own_own_only=True, required_actual_inputs=[
            'left_source_run','right_source_run','complete_prefix_cut_pair',
            'complete_Cartesian_tail_pair','left_complete_definition','right_complete_definition',
            'one_explicit_common_rational_phase_end','one_explicit_common_held_width'],
        complete_components=list(COMPONENTS),existing_complete_covers_and_bounds_reused=True,
        no_core_mean_interval_quadrature_BVP_native_or_Jacobian_recomputed=True,
        finite_pair_is_not_Cauchy_or_exact_isometry=True,actual_pair_certified_by_describe=False)


def certify(args):
    started = time.monotonic()
    pins = pin_sources()
    algebra = load_module('_complete_closed_pair_exact_bounds',HERE/'complete_closed_pair_c2_bounds.py')
    inputs = Inputs()
    prefix,prefix_ref = inputs.file(args.prefix_pair)
    tail,tail_ref = inputs.file(args.tail_pair)
    p_bounds,end = prefix_cover(prefix,inputs,algebra)
    t_bounds,Rc,dz = tail_cover(tail,inputs,algebra)
    reader,pair = sources(args,inputs)
    problem = pair[0]['record']['fixed_problem']
    agreement = prefix['pair']
    if (tail['same_metric_source_contract'] != agreement or agreement['fixed_problem'] != problem
            or agreement['pairing'] != 'two_own_accepted_returns_of_the_identical_complete_fixed_problem'
            or agreement.get('original_literal_anchor_problem_reconstructed_and_equal') is not True
            or tail['frozen_complete_problem_sha256'] != canonical_sha(problem)
            or agreement['source_mean_nodes'] != problem['mean_nodes']
            or agreement['source_mean_gauss_order'] != 6
            or prefix['left_source'] != metadata(pair[0]) or prefix['right_source'] != metadata(pair[1])):
        raise ValueError('The complete inherited pair must be these same two genuine fixed-problem fields')
    fields = [field_identity(source,prefix[side+'_definition'],tail['inputs'][side],
                tail['literal_finite_cut_heights'][side],inputs,reader)
              for side,source in zip(('left','right'),pair)]
    definitions = [atlas_definition(path,source,field,inputs,reader)
        for path,source,field in zip((args.left_complete_definition,args.right_complete_definition),pair,fields)]
    if (any(field['Rc'] != Rc for field in fields)
            or fields[0]['background'] != fields[1]['background']
            or fields[0]['a'] != fields[1]['a']
            or definitions[0]['h'] != definitions[1]['h']
            or definitions[0]['canonical_marker'] != definitions[1]['canonical_marker']
            or definitions[0]['atlas']['canonical_R67_marker_source'] != definitions[1]['atlas']['canonical_R67_marker_source']
            or fields[1]['zcut']-fields[0]['zcut'] != dz
            or fields[1]['mu']-fields[0]['mu'] != Q(tail['Delta_original_mu_cut_exact'])):
        raise ValueError('The actual background, fixed cap, cylinder or absolute height comparison changed')
    for side,field in zip(('left','right'),fields):
        cd = field['field_definition']['cut_definition']
        height = tail['literal_finite_cut_heights'][side]
        if (Q(cd['prefix_end_exact']) != end or Q(height['physical_prefix_end_exact']) != end
                or Q(cd['cut_width_exact']) != Q(prefix['cut_width_exact'])
                or Q(height['center_width_exact']) != Q(prefix['center_width_exact'])
                or Q(cd['R_exact']) != Rc
                or not 0 < Q(prefix['center_width_exact']) < end-Q(prefix['cut_width_exact']) < end):
            raise ValueError('The common physical prefix and disjoint center/cut strips differ')
    settings = problem['core_settings']
    k,S,b,lam,blend = (literal(settings[key]) for key in
        ('target_curvature','halfwidth','transition','homotopy','curvature_blend'))
    omega,held = Q(args.phase_end),Q(args.held_width)
    if (lam != 1 or blend != 1 or min(k,S,b,omega,held) <= 0
            or (omega+held)/2 >= S):
        raise ValueError('Require the same true terminal core and unchanged complete held phase sweep')
    core = prefix['true_core_pair']
    if (Q(core['same_target_curvature']) != k or Q(core['same_halfwidth']) != S
            or Q(core['same_transition']) != b or Q(core['same_homotopy']) != 1
            or core['true_integral_core_and_fixed_threefold_center'] is not True
            or core['numerical_Gauss_position_error_included'] is not False
            or len(core['core_derivative_differences']) != 4):
        raise ValueError('The inherited whole true-core difference uses another material origin/window')
    background_path = Path(pair[0]['origin_repo'])/'topics/visible-flex-held-10pct/results/R58-q060-valley-background-height-and-curvature.md'
    background = ref(background_path)
    if background['sha256'] != BACKGROUND_PROOF_SHA:
        raise ValueError('The bound true-background arclength proof changed')
    inputs.check(background)
    cap_difference = dz+fields[1]['mu']-fields[0]['mu']
    exact = algebra.assemble(p_bounds,core['core_derivative_differences'][:3],t_bounds,
        cap_height_difference=cap_difference,cut_radius=Rc,cuff_radius=fields[0]['a'],
        curvature=k,phase_end=omega,arclength_radius_second_upper=Q(8))
    # These eleven labels describe the actual pieces of each closed map.
    # A collar's internal radii are allowed to differ; its comparison uses
    # the complete common-R bound on the union, never a rescaled local knot.
    h,a = definitions[0]['h'],fields[0]['a']
    own_collars = [[Q(x) for x in tail['inputs'][side]['own_collar_R_exact']]
                   for side in ('left','right')]
    common_domains = dict(
        finite_tail=[min(row[1] for row in own_collars),Rc],
        deep_collar=[min(row[0] for row in own_collars),max(row[1] for row in own_collars)],
        inner_annulus=[a,max(row[0] for row in own_collars)])
    covered = {}
    for name in COMPONENTS:
        if 'prefix_and_cut' in name:
            derivative = dict(exact['prefix_cut_six'])
            domain = dict(signed_s_exact=([-h-end,-h] if name.startswith('lower') else [h,h+end]),
                          physical_theta='all modulo 2*pi')
        elif name == 'central_cylinder':
            derivative = dict(exact['cylinder_six'])
            domain = dict(signed_s_exact=[-h,h],physical_theta='all modulo 2*pi')
        elif 'cartesian_marker_disk' in name:
            derivative = dict(exact['complete_marker_disk_six'])
            domain = dict(physical_Cartesian_disk_radius_exact=[Q(0),a])
        else:
            derivative = dict(exact['complete_tail_common_arclength_six'])
            key = ('deep_collar' if 'deep_collar' in name else
                   'inner_annulus' if 'inner_annulus' in name else 'finite_tail')
            domain = dict(common_physical_R_union_exact=common_domains[key],
                actual_left_right_deep_collar_radii_exact=own_collars,
                common_arclength_used=True,physical_theta='all modulo 2*pi')
        derivative[0,0] += exact['held_frame_translation_difference_upper']
        covered[name] = dict(domain=domain,held_six_jets=derivative,
            all_phase_coordinate_norms=algebra.norms(derivative),
            reflected_norms_unchanged=name.startswith('lower'))
    roots = {REPO,*(Path(source['record']['repository']).resolve() for source in pair),
             *(Path(source['origin_repo']).resolve() for source in pair)}
    out = args.outdir.resolve()
    if any(out == root or root in out.parents for root in roots):
        raise ValueError('All actual finite-pair receipts stay outside Git')
    result = dict(schema=SCHEMA,status='complete_closed_same_material_atlas_finite_C2_pair_certified',
        source=ref(__file__),source_dependencies=pins,
        source_hashes={item['path']:item['sha256'] for item in pins.values()},
        left_actual_source=metadata(pair[0]),right_actual_source=metadata(pair[1]),
        fixed_problem=problem,frozen_complete_problem_sha256=canonical_sha(problem),
        inherited_same_metric_contract=agreement,
        prefix_cut_pair_certificate=prefix_ref,complete_tail_pair_certificate=tail_ref,
        left_complete_definition=definitions[0]['reference'],right_complete_definition=definitions[1]['reference'],
        left_atlas_definition=definitions[0]['atlas'],right_atlas_definition=definitions[1]['atlas'],
        left_geometry_bundle=fields[0]['field_definition']['geometry_bundle'],
        right_geometry_bundle=fields[1]['field_definition']['geometry_bundle'],
        canonical_marker_metadata=definitions[0]['canonical_marker'],
        cut_width_exact=prefix['cut_width_exact'],center_width_exact=prefix['center_width_exact'],
        cylinder_half_length_exact=str(definitions[0]['h']),
        phase_end_exact=str(omega),held_width_exact=str(held),time_interval_exact=['0','1'],
        phase_definition='alpha(t)=Omega*t with the one recorded exact rational Omega',
        strict_circle_window_margin_exact=str(S-(omega+held)/2),
        fixed_circular_curvature_exact=str(k),
        complete_components=list(COMPONENTS),pending_components=[],
        complete_component_coverage=algebra.encode(covered),
        common_material_atlas=dict(
            center_and_prefix_coordinate='signed s, physical material theta; the identical cylinder half length is inserted on both sides',
            tail_seam_coordinate='the same true-background arclength extension, R_s=-1/sqrt(1+w^2), through each exact physical cut',
            tail_arclength_radius_domain_exact=[str(fields[0]['a']/2),str(Rc)],
            regular_pole_charts='the same physical Cartesian x,y on each reflected disk',
            Cartesian_disk_radius_domain_exact=['0',str(fields[0]['a'])],
            positive_overlap_radius_interval_exact=[str(fields[0]['a']/2),str(fields[0]['a'])],
            physical_s_prefix_domain_exact=['0',str(end)],
            angular_domain='all real theta modulo 2*pi; finitely many translated angle charts',
            tail_internal_knots_are_not_material_coordinate_changes=True,
            own_deep_collar_intervals=[tail['inputs'][side]['own_collar_R_exact'] for side in ('left','right')],
            both_cut_radius_reparameterizations_exactly_identity=True,
            original_common_two_jets_and_regular_pole_coverage_inherited=True),
        same_background=dict(definition_sha256=BACKGROUND_DEFINITION,proof=background,
            radius_arclength_first_upper_exact='1',radius_arclength_second_upper_exact='8'),
        inherited_complete_prefix_spans=prefix['completed_spans'],
        inherited_complete_tail_spans=tail['common_spans'],
        complete_bounds=algebra.encode(exact),
        whole_closed_surface_finite_C2_pair_certified=True,
        complete_same_g_spatial_atlas_covered=True,
        uniform_in_entire_recorded_time_interval=True,
        no_rigid_phase_height_or_core_center_alignment=True,
        true_integral_field_is_definition=True,
        finite_GL_position_or_independently_supplied_jets_substituted=False,
        component_proof_intervals_recomputed=False,
        BVP_native_Jacobian_core_mean_or_quadrature_calls=0,
        literal_original_anchor_reconstruction_reused_from_two_complete_pair_certificates=True,
        genuine_accepted_source_gates_rechecked=True,
        all_original_stage_file_hashes_and_complete_proof_journals_rechecked=True,
        Cauchy_sequence_proved=False,C2_limit_proved=False,metric_or_reach_certificate=False,
        strict_isometry_existence_proved=False,readme_completion_claimed=False)
    result['source_hashes'][str(Path(__file__).resolve())] = result['source']['sha256']
    inputs.finish()
    if pin_sources() != pins:
        raise ValueError('A complete-pair proof provider changed during collection')
    result.update(all_consumed_references_rechecked_at_completion=True,
        checked_file_reference_count=len(inputs.references),seconds=time.monotonic()-started,
        maximum_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    out.mkdir(parents=True,exist_ok=False)
    (out/'summary.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(dict(status=result['status'],summary=ref(out/'summary.json'),
        all_phase_coordinate_C2_upper=result['complete_bounds']['all_phase_coordinate_C2_upper'])),flush=True)
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command',required=True)
    commands.add_parser('describe')
    command = commands.add_parser('certify')
    for name in ('left-source-run','right-source-run','prefix-pair','tail-pair',
                 'left-complete-definition','right-complete-definition','outdir'):
        command.add_argument('--'+name,type=Path,required=True)
    command.add_argument('--phase-end',required=True)
    command.add_argument('--held-width',required=True)
    args = parser.parse_args()
    if args.command == 'describe':
        print(json.dumps(describe(),indent=2,allow_nan=False));return 0
    return certify(args)


if __name__ == '__main__':
    raise SystemExit(main())
