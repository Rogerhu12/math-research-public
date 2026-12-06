"""Recover a selected true fine-history phase field and its own canonical material metric."""
from copy import copy
from hashlib import sha256
import io
import json
from pathlib import Path, PurePosixPath
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import amplitude_H150_fine_history_from_own_coarse_fields_4f20805d as fine
import amplitude_H060_first5_F2p5_fixed_phase_correction_4f20805d as correction
import read_H010_H080_actual_fine_free_phase_prefixes_4f20805d as reader
import amplitude_canonical_D150_F5_history_4f20805d as diameter
import amplitude_D150_complete_material_control_replay_4f20805d as diameter_rows
import amplitude_H060_half0_actual_equator_rows_and_material_phase_midpoints_4f20805d as equator

history, native, source = fine.history, fine.native, fine.source
survey, radial, require = correction.survey, correction.radial, correction.require


def registered(a, pair, revision):
    raw = reader.pinned(pair[0], revision, pair[1])
    return json.loads(raw)


def safe_member(name):
    path = PurePosixPath(name)
    require(not path.is_absolute() and '..' not in path.parts, 'Invalid original archive member')
    return path


def copy_bytes(a, name, raw, expected):
    safe_member(name)
    require(sha256(raw).hexdigest() == expected, 'Changed source member ' + name)
    path = a.out / name
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        require(radial.sha(path) == expected, 'Conflicting saved source member ' + name)
    else:
        path.write_bytes(raw)
    return path


def field_arrays(z, point):
    node = point['node_contract']
    actual = source.numerical(z, point, node)
    require(set(actual['forces']) == {'G3','G5'}, 'Incomplete measured point forces')
    field = point['field']
    x = fine.get_array(z, field['member'], field['npz_sha256'], 'x')
    gradients = {}
    for tag in ('G3','G5'):
        record = point[tag+'_force']
        gradients[tag] = fine.get_array(z, record['member'], record['npz_sha256'], 'g')
        require(gradients[tag].shape == (3009,) and
                radial.digest(gradients[tag]) == record['g_payload_sha256'],
                'Changed original source gradient ' + tag)
    require(x.shape == (3009,) and radial.digest(x) == field['x_sha256'], 'Changed original equilibrium')
    return x, gradients


def original_point(a, p, temporary):
    case = p['archive']
    revision = case['source_commit']
    fine_plan = registered(a, case['request'], revision)
    coarse = registered(a, fine_plan['coarse_physical'], revision)
    execution = registered(a, fine_plan['coarse_execution'], revision)
    job = registered(a, case['job'], revision)
    reader.pinned(case['execution'][0], revision, case['execution'][1])
    require(job['script'] == Path(case['execution'][0]).name and case['request'][1] in job['args']
            and case['archive_name'].endswith('-'+job['name'])
            and fine_plan['size'] == coarse['size'] == p['size']
            and fine_plan['h_mm'] == coarse['h_mm'] == p['h_mm']
            and fine_plan['phase_step_degrees'] == 2.5 and fine_plan['scheduled_controls'] == 145
            and coarse['degrees'] == history.schedule(5.),
            'Different completed fine history or shell')
    archive = temporary / 'actual_fine_history.zip'
    source.archive.archive_download(case, archive)
    try:
        with ZipFile(archive) as z:
            require(len(z.namelist()) == len(set(z.namelist())), 'Ambiguous source archive')
            csv_spec = p['csv']
            raw = source.stored(z, 'phase_history.csv', csv_spec['sha256'])[0]
            require(len(raw) == csv_spec['bytes'], 'Different original fine table')
            rows = reader.table(raw)
            reader.check_rows(rows, reader.schedule(2.5), 72)
            require(len(rows) == 145, 'The source fine history is not complete')
            selected = p['selected']
            i = selected['index']
            row, parent_row = rows[i], rows[i-1]
            require(int(row['index']) == i and float(row['degree']) == selected['degree']
                    and row['leg'] == selected['leg']
                    and row['document_sha256'] == selected['document_sha256']
                    and parent_row['document_sha256'] == selected['parent_document_sha256'],
                    'Different measured peak or chronological predecessor')
            doc_raw, _ = source.stored(z, row['document'], row['document_sha256'])
            parent_raw, _ = source.stored(z, parent_row['document'], parent_row['document_sha256'])
            point, parent_point = json.loads(doc_raw), json.loads(parent_raw)
            identity_raw, _ = source.stored(z, 'history_identity.json')
            material_raw, _ = source.stored(z, 'source.json')
            identity, material = json.loads(identity_raw), json.loads(material_raw)
            parent = dict(index=i-1, degree=float(parent_row['degree']), field=parent_point['field'],
                          node_contract=parent_point['node_contract'],
                          document_sha256=parent_row['document_sha256'])
            control = point['control']
            require(control == dict(degree=float(row['degree']), target_mm=None),
                    'Different actual phase constraint')
            node = history.nested.signature(dict(task=identity['contract'],index=i,control=control,actual_parent=parent))
            require(point['actual_previous_parent'] == parent and point['node_contract'] == node
                    and parent_point['source_stationarity_both'] and parent_point['index'] == i-1
                    and parent_point['degree'] == float(parent_row['degree'])
                    and point['contract'] == parent_point['contract'] == material['contract'] == identity['contract']
                    and point['control'] == control and point['source_stationarity_both']
                    and point['same_fixed_material_dictionary_for_every_control']
                    and not point['uncomputed_tail_reused']
                    and (point['h_mm'],point['size'],point['scale'],point['n_coeff']) ==
                        (p['h_mm'],p['size'],p['scale'],3009)
                    and identity['expected_degrees'] == reader.schedule(2.5)
                    and material['h_mm'] == p['h_mm'] and material['size'] == p['size'],
                    'Different actual phase branch, material or source owner')
            require(all(float(row[k]) == point['G5'][name] for k,name in reader.METRICS.items()),
                    'The original table does not describe this field')
            require(all(point[tag]['stationarity_pass'] and point[tag]['constraint_pose_pass']
                        and point[tag]['stationarity_gate'] == radial.GATE for tag in ('G3','G5')),
                    'The original point was not accepted by both sources')
            x, gradients = field_arrays(z, point)
            parent_x, parent_gradients = field_arrays(z, parent_point)
            del parent_gradients
            references = material['target_thickness_references']
            retained = {}
            for label, record in references.items():
                expected_label = {'full':'full_F5','retained':'retained_canonical_F15'}[label]
                if p['size'] == 'D150':
                    expected_label += '_D150'
                require(record['identity']['label'] == expected_label
                        and record['identity']['h_mm'] == p['h_mm'] and record['assessment']['identified'],
                        'Different own canonical reference')
                prefix = 'thickness_reference_cache/' + expected_label + '/'
                reference_raw, _ = source.stored(z, prefix+'reference.json')
                require(json.loads(reference_raw) == record, 'Reference header differs from the original material')
                copy_bytes(a, prefix+'reference.json', reference_raw, sha256(reference_raw).hexdigest())
                array_raw, _ = source.stored(z, prefix+'whitening.npz', record['npz_sha256'])
                copy_bytes(a, prefix+'whitening.npz', array_raw, record['npz_sha256'])
                retained[prefix+'reference.json'] = dict(bytes=len(reference_raw),
                    sha256=sha256(reference_raw).hexdigest(), array_sha256=record['npz_sha256'],
                    H_sha256=record['identity']['H_sha256'])
                del array_raw
            if p['size'] == 'D150':
                audit = material['D150_homothety']
                audit_raw, _ = source.stored(z, audit['document'], audit['sha256'])
                copy_bytes(a, audit['document'], audit_raw, audit['sha256'])
            root = a.out/'selected_original'
            root.mkdir(exist_ok=True)
            for name, content in [('point_result.json',doc_raw),('parent_point_result.json',parent_raw),
                                  ('history_identity.json',identity_raw),('material_source.json',material_raw)]:
                copy_bytes(a, 'selected_original/'+name, content, sha256(content).hexdigest())
            local_arrays=root/'field_and_two_sources.npz'
            if local_arrays.exists():
                with np.load(local_arrays,allow_pickle=False) as zold:
                    require(np.array_equal(zold['x'],x) and np.array_equal(zold['parent_x'],parent_x)
                            and all(np.array_equal(zold[k],gradients[k]) for k in ('G3','G5')),
                            'Different restored original field or gradients')
            else:
                survey.checkpoint(local_arrays,x=x,parent_x=parent_x,G3=gradients['G3'],G5=gradients['G5'])
            provenance = dict(archive=case, table=csv_spec, point_document=row['document'],
                point_document_sha256=row['document_sha256'], actual_parent=parent,
                original_field=point['field'], original_forces={k:point[k+'_force'] for k in ('G3','G5')},
                own_references=retained, selected_degree=selected['degree'], leg=selected['leg'],
                original_fine_control_index=i, new_history_points=0,
                source_field_recomputed=False, accepted_natural_tensor_integrations=0)
            radial.save(root/'ownership.json',provenance)
    finally:
        archive.unlink(missing_ok=True)
    return coarse, execution, point, x, gradients, material, provenance


def physical_model(a, p, coarse, execution, material, temporary):
    frame = execution['archived_material_frame']
    native.install(a,[frame['parameter'],frame['parameter_sha256']],temporary,coarse['first_point'])
    module = diameter if p['size'] == 'D150' else history
    plan, docs, _, _, _ = module.incoming(a,coarse,temporary)
    physical_prepare = native.bind(native.prepare,history=native.proxy(native.history))
    if p['size'] == 'D150':
        a.D150_parameters = coarse
        event = registered(a,execution['zero_face_event']['execution_parameter'],p['archive']['source_commit'])
        a.D150_control_replay = event['complete_control_replay']
        def prepare_H(*args):
            result = physical_prepare(*args)
            fine.harmonic.observe(args[0],args[2],result[0])
            return result
        inherited = native.proxy(diameter.inherited,prepared_model=prepare_H)
        with patch.object(diameter,'inherited',inherited):
            result = diameter_rows.prepare(a,plan,docs,temporary,p['h_mm'],
                                           module=diameter,implementation=diameter.prepared_model)
    else:
        result = physical_prepare(a,plan,docs,temporary,p['h_mm'])
        fine.harmonic.observe(a,docs,result[0])
    model,solver,lower,rules,chart = result[:5]
    require(model.size == 3009 and model.h == p['h_mm'] and model.scale == p['scale']
            and [r.meta for r in rules] == material['physical_rules']
            and chart == material['fixed_dictionary_chart']
            and model.target_thickness_references == material['target_thickness_references'],
            'Restored peak and natural metric do not share one physical space')
    return model,solver,lower,rules


def geometric_frame(a,p,model,temporary,contract):
    folder = a.out/'material_midpoint_arrays'
    folder.mkdir(exist_ok=True)
    if p['size'] == 'D150':
        frame, rows, error, independent, magnitude = survey.frame_data(model,folder,contract)
        return frame,rows,dict(method='new_D150_scaled_geometry',native_error=error.tolist(),
                              independent=independent.tolist(),magnitude=magnitude.tolist())
    spec = p['midpoint_frame']
    path, manifest = history.manifest_for(a,spec['source'])
    require(radial.sha(path) == spec['manifest_sha256'], 'Different accepted geometric frame producer')
    names = list(spec['members']) + ['archived_frame_replay.json','explicit_native_coordinate_frame.json']
    require(all(name in manifest['outputs'] for name in names),'Missing original physical frame observations')
    root, proof = survey.archived.archive.fetch_members(a,spec['source'],names,temporary)
    require(all(proof['members'][name] == digest for name,digest in spec['members'].items())
            and all(proof['members'][name] == manifest['outputs'][name]['sha256'] for name in names),
            'Different original midpoint geometry')
    owner = json.loads((root/'refinement_identity.json').read_bytes())
    require(owner['source']['native_gauge'] == radial.digest(model.gauge),
            'The original H150 frame does not describe the current rigid-pose conditions')
    old_stage=json.loads((root/'archived_frame_replay.json').read_bytes())
    old_view=json.loads((root/'explicit_native_coordinate_frame.json').read_bytes())
    current_stage=json.loads((a.out/'archived_frame_replay.json').read_bytes())
    current_view=json.loads((a.out/'explicit_native_coordinate_frame.json').read_bytes())
    harmonic=json.loads((a.out/'archived_harmonic_control_replay.json').read_bytes())
    require(owner['source']['native_harmonic_rows'] ==
                old_stage['stages']['canonical_39']['physical_harmonics_sha256']
            and old_stage['target_h_mm']==.6 and current_stage['target_h_mm']==model.h,
            'Different historical source of the actual equator rows')
    for stage in (old_stage,current_stage):
        require(stage['all_original_natural_component_and_whitening_gates_returned']
                and stage['independent_native_and_source_audit']['passed']
                and stage['current_restorer_sha256']==old_stage['current_restorer_sha256']
                and stage['transport']['archive_raw_members_checked']==53
                and all(stage['transport'][k]==old_stage['transport'][k] for k in
                        ('producer','manifest_sha256','capture_sha256','npz_sha256','grid_sha256'))
                and stage['stages']['canonical_39']['installed_gauge_sha256']==radial.digest(model.gauge),
                'Different observed material arrays, source charts or gauge')
    direct,offset=equator.physical_rows(model)
    row_error=float(np.max(abs(direct-model.observables)))
    offset_error=float(np.max(abs(offset-model.natural_observables)))
    degrees=list(range(0,181,5))
    require(current_view['complete_raw_labels_deg']==old_view['complete_raw_labels_deg']==degrees
            and all(current_view[k]==old_view[k] for k in
                    ('bulk_columns','geometry_contract','fixed_chart_sha256','frozen_parameter'))
            and len(current_view['actual_native_seed_controls']) ==
                len(old_view['actual_native_seed_controls']) == 37,
            'Different 37 original material displacement examples')
    seed_error=0.
    for now,old in zip(current_view['actual_native_seed_controls'],old_view['actual_native_seed_controls'],strict=True):
        degree=old['degree']
        require(now['degree']==degree,'Different original material seed phase')
        angle=np.deg2rad(2*degree)
        rotate=np.array([[np.cos(angle),np.sin(angle)],[-np.sin(angle),np.cos(angle)]])
        observed=rotate@(offset+direct@model.phase_seed(float(degree)))
        seed_error=max(seed_error,float(np.max(abs(observed-np.asarray(old['C_S_mm'])))),
            float(np.max(abs(np.asarray(now['C_S_mm'])-old['C_S_mm']))),
            float(np.max(abs(np.asarray(now['gauge_rows'])-old['gauge_rows']))))
    first_error=max(float(max(map(abs,row['difference_mm'])))
                    for row in harmonic['first_loaded_field'].values())
    require(harmonic['coordinate_capture']==old_stage['transport']['capture_sha256']
            and len(harmonic['raw_material_examples'])==37
            and max(row_error,offset_error,seed_error,first_error,
                    harmonic['max_abs_control_difference_mm'],harmonic['max_abs_gauge_row_difference'])<1.e-8,
            'Actual same-source equator rows differ beyond the original physical gate')
    row_replay=dict(original_rows_sha256=owner['source']['native_harmonic_rows'],
        current_rows_sha256=radial.digest(model.observables),direct_rows_sha256=radial.digest(direct),
        original_native_members=53,original_seed_count=37,source_stage_sha256=proof['members']['archived_frame_replay.json'],
        source_native_view_sha256=proof['members']['explicit_native_coordinate_frame.json'],
        independent_row_error=row_error,offset_error_mm=offset_error,seed_error_mm=seed_error,
        first_field_error_mm=first_error,physical_gate=1.e-8,h_mm=model.h)
    radial.save(a.out/'selected_original'/'physical_equator_replay.json',row_replay)
    with np.load(root/'material_midpoint_arrays/native_chart.npz',allow_pickle=False) as z:
        require(str(z['contract']) == owner['contract'] and int(z['rank']) == 36
                and np.array_equal(z['centers'],survey.angles.interpolants(model)),
                'Different original canonical midpoint centers')
        frame={k:z[k].copy() for k in ('centers','projection','transform','inverse','values')}
        frame.update(rank=int(z['rank']),floor=float(z['floor']))
        rows=z['rows'].copy()
        proof_arrays={k:z[k].copy() for k in ('error','independent','absmax')}
    # Only the caller's bookkeeping contract changes; the accepted geometric arrays are copied verbatim.
    survey.checkpoint(folder/'native_chart.npz',contract=contract,**frame,rows=rows,**proof_arrays)
    return frame,rows,dict(method='same_H150_accepted_geometric_arrays',source=spec['source'],
                           source_manifest=spec['manifest_sha256'],members=proof['members'],
                           original_geometric_contract=owner['contract'],geometric_svd_recomputed=False,
                           physical_row_replay=row_replay)
