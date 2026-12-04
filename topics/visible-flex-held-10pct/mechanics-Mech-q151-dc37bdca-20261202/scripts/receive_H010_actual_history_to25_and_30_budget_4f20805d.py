"""Read a signed H150 loading prefix, its consecutive physical parents and the unresolved next field."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np


def require(test, message):
    if not test:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def receive(base, plan_path, manifest_path, archive_path, out):
    plan = json.loads(plan_path.read_bytes())
    if 'source_history_receipt' in plan:
        reg = plan['source_history_receipt']
        h = reg['h_mm']
        last = reg['last_accepted_index']
        status = reg['stop_status']
        stem = reg['result_stem']
    else:
        reg = plan['corrector_numeric_resume']['archived_budget_force']
        h, last, status = .1, 5, 'G3_iteration_budget'
        stem = 'H010_actual_history_to25_and_30_budget_4f20805d'
    require((h, last, status, stem) in (
        (.2, 7, 'correcting', 'H020_actual_history_to35_and_40_budget_4f20805d'),
        (.1, 5, 'G3_iteration_budget', 'H010_actual_history_to25_and_30_budget_4f20805d'),
        (.1, 6, 'G3_iteration_budget', 'H010_actual_history_to30_and_35_budget_4f20805d'),
        (.4, 8, 'G3_line_search_stalled', 'H040_actual_history_to40_and_45_boundary_stop_4f20805d'),
        (.8, 8, 'G3_line_search_stalled', 'H080_actual_history_to40_and_45_boundary_stop_4f20805d')),
        'Unexpected material or scope of the loading prefix')
    manifest_bytes = (manifest_path or (base / reg['run_relative'])).read_bytes()
    require(digest(manifest_bytes) == reg['manifest_sha256'], 'Different run manifest')
    manifest = json.loads(manifest_bytes)
    with archive_path.open('rb') as stream:
        archive_sha = hashlib.file_digest(stream, 'sha256').hexdigest()
    run, attempt, case, artifact_id, expected_sha = reg['producer'].split('/')
    require(archive_sha == expected_sha and archive_path.stat().st_size == reg['archive_bytes']
            and str(manifest['run_id']) == run and str(manifest['attempt']) == attempt
            and manifest['case'] == case and manifest['source_sha'] == reg['source_commit'],
            'Different physical source archive')
    fields, comparisons = [], []
    with ZipFile(archive_path) as archive:
        def member(name, expected=None):
            raw = archive.read(name)
            registered = manifest['outputs'][name]
            require(len(raw) == registered['bytes'] and digest(raw) == registered['sha256']
                    and (expected is None or registered['sha256'] == expected), 'Different member ' + name)
            return raw

        def document(name, expected=None):
            return json.loads(member(name, expected))

        def numerical(record, key, name, raw_hash):
            raw = member(record['member'], record['npz_sha256'])
            with np.load(io.BytesIO(raw), allow_pickle=False) as values:
                value = values[key]
            require(value.shape == (3009,) and np.isfinite(value).all() and
                    digest(np.ascontiguousarray(value).tobytes()) == raw_hash ==
                    manifest['outputs'][record['member']]['npy_raw_payload_sha256'][name], 'Different ' + name)
            return value

        summary = document('path_summary.json', reg['summary_sha256'])
        identity = document('history_identity.json', reg['history_identity_sha256'])
        rows = summary['actual_rows']
        require([v['degree'] for v in rows] == list(range(0, 5*last+1, 5)) and
                rows[0]['field']['analytic_undeformed_A'] and summary['contract'] == identity['contract']
                and summary['stop']['index'] == last+1 and not summary['full_control_history_complete'],
                'Unexpected phase history')
        next_point_published = "document" in summary["stop"]
        for index in range(1, last+1+int(next_point_published)):
            anchor = rows[index] if index < len(rows) else summary['stop']
            point = document(anchor['document'], anchor['document_sha256'])
            folder = str(Path(anchor['document']).parent)
            progress = document(folder + '/progress.json')
            previous = {k: rows[index-1][k] for k in ['index','degree','field','node_contract','document_sha256']}
            field = point['field']
            require(point['size'] == 'H150' and point['h_mm'] == h and point['index'] == index and
                    point['control'] == dict(degree=5*index, target_mm=None) and point['contract'] == summary['contract']
                    and point['actual_previous_parent'] == previous == progress['actual_previous_parent']
                    and point['node_contract'] == progress['contract'] and field == progress['field'],
                    'Different physical control, parent or field')
            numerical(field, 'x', 'x.npy', field['x_sha256'])
            witness = progress['sample_witness']
            require(witness['x_sha256'] == field['x_sha256'], 'Different material witness')
            member(witness['file'], witness['sha256'])
            forces = {}
            for level in ['G3', 'G5']:
                fr = point[level+'_force']
                require(fr['x_sha256'] == field['x_sha256'] and fr['contract'] == point['node_contract'],
                        'Different source gradient owner')
                own_doc = str(Path(fr['member']).with_suffix('.json'))
                require(document(own_doc) == fr, 'Different source gradient registration')
                numerical(fr, 'g', 'g.npy', fr['g_payload_sha256'])
                forces[level] = fr['g_payload_sha256']
            station = [point[v]['projected_inf'] for v in ['G3','G5']]
            retained = [point[v]['old_L1_reference_projected_inf'] for v in ['G3','G5']]
            require(bool(max(station + retained) <= 2e-5) == point['source_stationarity_both'] ==
                    (index < len(rows)) and all(point[v]['constraint_pose_pass'] for v in ['G3','G5']),
                    'Incorrect stationarity scope')
            fields.append(dict(index=index, degree=5*index, accepted=index<len(rows), status=point['G3_status'],
                node=point['node_contract'], previous_x=previous['field']['x_sha256'], field=field, forces=forces,
                projected_inf_G3_G5=station, retained_projected_inf_G3_G5=retained,
                G5={k:point['G5'][k] for k in ['C_mm','C_over_C0','S_mm','torque_Nm','total_J','membrane_J',
                    'bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs']}))
            for quantity, c in point['source_quadrature']['all_observables'].items():
                coarse, fine = c['coarse'], c['fine']
                source = point['G3']
                expected_coarse = max(source['quadrature_exterior_abs'], source['quadrature_interior_abs']) if quantity == 'maximum_surface_abs' else source[quantity]
                require(coarse == expected_coarse and fine == point['G5'][quantity] and c['absolute_difference'] == abs(coarse-fine),
                        'Changed G3/G5 observation ' + quantity)
                relative = abs(fine-coarse)/abs(fine) if fine else None
                require(relative == c['relative_to_abs_fine'], 'Changed relative difference')
                if relative is not None:
                    require(c['passes_fine_2pct'] == (relative <= .02), 'Changed relative comparison')
                comparisons.append(dict(index=index,degree=5*index,accepted=index<len(rows),quantity=quantity,
                                    coarse=coarse,fine=fine,absolute_difference=c['absolute_difference'],
                                    relative_to_abs_fine=relative,passes_fine_2pct=c['passes_fine_2pct']))
        if 'numeric_cache' in reg:
            cache_reg = reg['numeric_cache']
            folder = str(Path(summary['stop']['document']).parent)
            receipt = document(folder+'/corrector_resume_cache.json', cache_reg['receipt_sha256'])
            owner = receipt['owner']
            record = receipt['array']
            cache_file = folder + '/' + record['name']
            require(receipt['iteration'] == field['iteration'] == reg['iteration'] and
                    owner['physical_state_sha256'] == field['x_sha256'] == reg['x_sha256'] and
                    owner['actual_previous_parent'] == previous and owner['node_contract'] == progress['contract'] and
                    owner['source_layout'] == progress['G3_numeric_layout'] and owner['coefficient_count'] == 3009 and
                    owner['reduced_dimension'] == 3002 and receipt['has_BFGS_inverse'] and
                    record['gradient_sha256'] == forces['G3'] and record['sha256'] == cache_reg['npz_sha256'],
                    'Different saved iteration, gradient, inverse frame or predecessor')
            cache_bytes = member(cache_file, cache_reg['npz_sha256'])
            hashes = manifest['outputs'][cache_file]['npy_raw_payload_sha256']
            shapes = {'gradient.npy': (3009,), 'inverse.npy': (3002, 3002)}
            with ZipFile(io.BytesIO(cache_bytes)) as data:
                for name, shape in shapes.items():
                    with data.open(name) as payload:
                        version = np.lib.format.read_magic(payload)
                        require(version == (1, 0), 'Unexpected numeric payload version')
                        actual_shape, fortran, dtype = np.lib.format.read_array_header_1_0(payload)
                        require(actual_shape == shape and not fortran and dtype == np.dtype('float64'),
                                'Unexpected saved numeric coordinate array')
                        measured = hashlib.file_digest(payload, 'sha256').hexdigest()
                        require(measured == hashes[name] == record[name.split('.')[0]+'_sha256'],
                                'Different saved numeric payload')
            fields[-1]['measured_iteration_cache'] = dict(owner=owner, array=record,
                numeric_filter='Exact field and source for the gradient; the saved inverse also requires the same reduced basis.',
                used_as_deformed_stability_spectrum=False)
        if not next_point_published:
            index = last + 1
            require(summary['stop'] == {'status': 'point_in_progress', 'index': index}
                    and status == 'correcting', 'Unexpected in-progress source control')
            folder = f'points/cycle_{index:03d}'
            progress = document(folder + '/progress.json', reg['progress_sha256'])
            previous = {k: rows[-1][k] for k in ['index','degree','field','node_contract','document_sha256']}
            field = progress['field']
            require(progress['actual_previous_parent'] == previous == progress['original']['parent']
                    and progress['original']['index'] == index and progress['original']['physical_degree'] == 5*index
                    and progress['status'] == status and field['iteration'] == reg['iteration'],
                    'Different actual unfinished control or chronological parent')
            numerical(field, 'x', 'x.npy', field['x_sha256'])
            witness = progress['sample_witness']
            require(witness['x_sha256'] == field['x_sha256'], 'Different unfinished physical witness')
            member(witness['file'], witness['sha256'])
            last_step = progress['history'][-1]
            require(last_step['iteration'] == field['iteration'] and last_step['full_inf'] > 2e-5
                    and folder+'/point_result.json' not in manifest['outputs']
                    and not any(name.startswith(folder+'/forces/G5/') for name in manifest['outputs'])
                    and document('incomplete.json')['status'] == 'time_budget',
                    'Unexpected completed field or stopping reason')
            fields.append(dict(index=index,degree=5*index,accepted=False,status=status,
                node=progress['contract'], previous_x=previous['field']['x_sha256'],field=field,
                signed_G3_iteration=last_step, completed_G5_at_this_iteration=False,
                current_BFGS_inverse_published=folder+'/corrector_resume_cache.npz' in manifest['outputs']))
    accepted = [v for v in comparisons if v['accepted']]
    require(len(accepted) == 10*last and all(v['passes_fine_2pct'] for v in accepted)
            and fields[-1]['field']['x_sha256'] == reg['x_sha256'] and
            fields[-1]['field']['iteration'] == reg['iteration'] and fields[-1]['status'] == status,
            'Different accepted sequence or unresolved next state')
    report = dict(source=reg['producer'],manifest_sha256=reg['manifest_sha256'],archive_bytes=reg['archive_bytes'],
        geometry='H150',wall_mm=h,displacement_space='fixed canonical F5, 3009 physical coefficients',
        path='outgoing positive-C, 5-degree controls, own natural A',analytic_start=rows[0],fields=fields,
        accepted_source_axis=dict(passing=len(accepted),applicable=len(accepted),maximum=max(accepted,key=lambda q:q['relative_to_abs_fine'])),
        unfinished=summary['stop'],full_control_history_complete=False,
        phase_step_convergence_assessed=False,adjacent_displacement_space_convergence_assessed=False)
    out.mkdir(parents=True,exist_ok=True)
    (out/(stem+'.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
    with (out/(stem+'.csv')).open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(comparisons[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(comparisons)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--plan',type=Path,required=True)
    parser.add_argument('--manifest',type=Path)
    parser.add_argument('--archive',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    receive(args.base,args.plan,args.manifest,args.archive,args.out)
