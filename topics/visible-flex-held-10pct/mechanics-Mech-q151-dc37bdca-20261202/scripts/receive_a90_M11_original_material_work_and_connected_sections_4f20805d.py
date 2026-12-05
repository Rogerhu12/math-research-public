"""Read the original M11 numerical archive, its true source fields and resumable blocks."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import tempfile
from zipfile import ZipFile

import numpy as np
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archive_source

require = archive_source.require


def registered(spec):
    return archive_source.original(archive_source.BASE / spec[0], spec[1])


def compact(data, keys):
    return {key: data[key] for key in keys if key in data}


def read_report(archive, plan, request, pair):
    names = set(archive.namelist())
    require(len(names) == len(archive.namelist()), 'Duplicate numerical member')
    checksums = {}

    def original_sha(name):
        if name not in checksums:
            digest = hashlib.sha256()
            with archive.open(name) as f:
                while chunk := f.read(4 * 1024 * 1024):
                    digest.update(chunk)
            checksums[name] = digest.hexdigest()
        return checksums[name]

    def document(name):
        data = archive.read(name)
        checksums[name] = archive_source.digest(data)
        return json.loads(data)

    def sibling(name, filename):
        require(Path(filename).name == filename and filename not in ('', '.', '..'), 'Invalid shard name')
        return str(Path(name).parent / filename)

    def record(name):
        return dict(member=name, bytes=archive.getinfo(name).file_size, sha256=original_sha(name))

    contract = archive_source.digest(json.dumps([plan['producer_request'][1], plan['producer_entry'][1],
                        request['pair'], request['middle_G5_checkpoint']], sort_keys=True).encode())
    identity = document('identity.json')
    require(identity == {'contract': contract, 'request_sha256': plan['producer_request'][1]},
            'Different M11 execution identity')
    result = dict(source_commit=plan['source_commit'], run_id=plan['run_id'], job_id=plan['job_id'],
                  artifact_id=plan['archive_id'], archive_bytes=plan['archive_bytes'],
                  archive_sha256=plan['archive_sha256'], physical_contract=contract, h_mm=plan['h_mm'],
                  degree=plan['degree'], physical_columns=4524, fixed_C_S_columns=4516,
                  original_M9_pair=request['pair'], reference_matrices=[], section_cursors=[],
                  latest_states=[], embedded_M9_work={}, shared_middle=None, branches={},
                  measured_pair_comparison=None, critical_thickness=None)
    if 'incomplete.json' in names:
        result['stopping_record'] = document('incomplete.json')
    for name in sorted(names):
        if name.startswith('reference_matrices/') and name.endswith('/index.json'):
            reg = document(name)
            for label, matrix in reg['matrices'].items():
                first = 0
                for part in matrix['upper_parts']:
                    require(first == part['first'] < part['last'] <= matrix['dimension'] and
                            original_sha(sibling(name, part['file'])) == part['sha256'], 'Reference shards changed')
                    first = part['last']
                require(first == matrix['dimension'], 'Incomplete matrix referenced as complete')
                result['reference_matrices'].append(dict(**record(name), label=label, dimension=first,
                     upper_parts=len(matrix['upper_parts']), matrix_sha256=matrix['matrix_sha256'],
                     audit=compact(reg['audit'], ('old_sha256','new_sha256','reference_h_mm','retained','added',
                                                 'maximum_three_action_relative','relative_rectangular_skew'))))
        elif name.startswith('reference_matrices/') and name.endswith('/M11_physical_coordinates.json'):
            coord = document(name)
            npz_name = str(Path(name).with_suffix('.npz'))
            require(coord['contract'] == contract and original_sha(npz_name) == coord['sha256'],
                    'Different physical reference coordinates')
            result['coordinate_arrays'] = dict(index=record(name), data=record(npz_name),
                                                natural_sha256=coord['natural_sha256'])
        elif name.startswith('points/') and name.endswith('/index.json') and '/states/blocks/' in name:
            cursor = document(name)
            if cursor.get('schema') != 'q151-source-fold-blocks-v1':
                continue
            require(0 <= cursor['completed'] <= cursor['total'], 'Invalid source cursor')
            parts = 0
            for pieces in cursor['members'].values():
                end = 0
                for part in pieces:
                    require(part['start'] == end and part['stop'] >= end and
                            original_sha(sibling(name, part['file'])) == part['sha256'],
                            'Source accumulator or slice differs from its index')
                    end = part['stop']
                    parts += 1
            result['section_cursors'].append(dict(**record(name), phase=cursor['phase'], parts=parts,
                      contract_sha256=cursor['contract_sha256'], completed=cursor['completed'],total=cursor['total']))
        elif name.startswith('points/') and name.endswith('/progress.json'):
            state = document(name)
            if 'checkpoint_sha256' not in state:
                continue
            pointer = Path(state['checkpoint_file'])
            require(pointer.parts == ('states', state['checkpoint_sha256']+'.npz'), 'Changed checkpoint member')
            member = str(Path(name).parent / pointer)
            require(original_sha(member) == state['checkpoint_sha256'], 'Different latest numerical checkpoint')
            with np.load(io.BytesIO(archive.read(member)), allow_pickle=False) as payload:
                metadata = json.loads(str(payload['metadata']))
                x = np.ascontiguousarray(payload['x'], dtype='<f8')
            require(x.shape == (4524,) and archive_source.digest(x.tobytes()) == metadata['x_sha256'] == state['x_sha256']
                    and metadata['profile_contract'] == contract and metadata['h_mm'] == plan['h_mm'],
                    'The latest source state is in different physical coordinates')
            obs = state.get('latest_observation') or {}
            result['latest_states'].append(dict(**record(name), state=member,
                **compact(state, ('checkpoint_sha256','x_sha256','order','mode','C_mm','h_mm','status','parent')),
                latest_observation=compact(obs, ('energy_J','projected_inf','force_N','k_N_per_mm','source_blocks'))))
    work = {}
    if 'M9_fields_in_M11.json' in names:
        work = document('M9_fields_in_M11.json')
        for tag, axis in work.items():
            fields = {}
            coverage = axis['source']
            require(tag in plan['source_blocks'] and coverage['completed_blocks'] == plan['source_blocks'][tag] and
                    set(axis['fields']) == {'saddle','middle','minimum'}, 'Incomplete reported force source')
            idx = 'points/M9_embeddings/'+tag+'/states/blocks/embedded_incremental_material_work/index.json'
            require(original_sha(idx) == coverage['index_sha256'], 'Different embedded force accumulator')
            for label, field in axis['fields'].items():
                parent = field['parent']
                if label == 'middle':
                    if tag == 'G5':
                        require(parent['state'] == request['middle_G5_checkpoint'], 'Different M9 middle field')
                else:
                    old = pair['roots'][label]
                    require(parent['state'] == old['source_levels'][tag]['state_sha256'] and
                            parent['producer'] == old['source'], 'Different measured M9 root')
                require(parent['h_mm'] == plan['h_mm'] and parent['source_order'] == int(tag[1:])
                        and field['reused_gradient_count'] == 3744 and field['new_virtual_works'] == 780
                        and len(set(field['original_force_witness_indices'])) == 7,
                        'Different stored field or added virtual work')
                fields[label] = dict(**{k:v for k,v in field.items() if k != 'parent'},
                         parent=compact(parent, ('producer','h_mm','C_mm','state','old_x','M11_x','index','source_order')))
            result['embedded_M9_work'][tag] = dict(source=coverage, fields=fields)
    if 'nested_M11_connected_pair.json' not in names:
        result['status'] = 'no_M11_pair_table_in_original_archive'
        return result
    body = document('nested_M11_connected_pair.json')
    require(body['contract'] == contract and body['h_mm'] == plan['h_mm'] and body['angle_deg'] == 90
            and body['original_pair'] == request['pair'] and body['critical_h_mm'] is None,
            'Different comparison, source or wall')
    result['original_pair_table'] = record('nested_M11_connected_pair.json')
    result['status'] = body.get('status', 'incomplete_in_original_archive')
    result['native_source'] = compact(body['native'], ('new_size','old_fixed_rank','new_fixed_rank','added_rank',
            'retained_indices_sha256','whitening_infinity','control_and_pose_max','fixed_basis_sha256',
            'lift_sha256','natural_reference'))
    native = result['native_source']
    require((native['new_size'],native['old_fixed_rank'],native['new_fixed_rank'],native['added_rank']) ==
            (4524,3736,4516,780), 'Different fixed section')
    if 'same_field_measurements' in body:
        require(body['same_field_measurements'] == work, 'Different tabulated source work')

    def measured(step, expected_parent):
        if step.get('status') != 'measured':
            return dict(status=step.get('status'), order=step.get('order'), stage=step.get('stage'))
        report = step['measurement']
        require(step['parent_state'] == expected_parent, 'Different M11 continuation parent')
        prior = expected_parent
        for key, order in (('G3',3),('G5',5)):
            row = report['by_rule'][key]
            state = archive_source.read_state(archive, row, order, report['C_mm'], plan)
            parent = step[key+'_solver_parent']
            index_name = str(Path(row['state']).parent/'blocks/full_section/index.json')
            index = document(index_name)
            obs = state['latest_observation']
            require(state['parent'] == parent and parent['state_sha256'] == prior and state['M'] == 11
                    and state['profile_contract'] == contract and state['status'] == 'solved' and
                    state['source_block_coverage']['full_section']['index_sha256'] == original_sha(index_name)
                    and index['completed'] == index['total'] == plan['source_blocks'][key]
                    and row['k_N_per_mm'] == obs['k_N_per_mm'] and row['force_N'] == obs['force_N']
                    and row['source_observables']['energy_J'] == obs['energy_J'],
                    'The linked M11 state or its full tangent differs from its source')
            prior = row['state_sha256']
        require(prior == step['G5_state'], 'Different fine-source state')
        return dict(status='measured', parent=step['parent_state'], G5_state=prior,
                    C_mm=report['C_mm'], reaction_sign=report['measured_reaction_sign'],
                    slope_sign=report['measured_slope_sign'], force_interval_N=report['measured_force_interval_N'],
                    slope_interval_N_per_mm=report['measured_slope_interval_N_per_mm'],
                    by_rule={k:compact(q,('state','state_sha256','x_sha256','force_N','relaxed_force_N','k_N_per_mm',
                        'section_g_inf','fixed_section_positive','minimum_fixed_eigenvalue','source_observables'))
                        for k,q in report['by_rule'].items()})

    middle = body.get('shared_middle')
    if middle:
        result['shared_middle'] = measured(middle, request['middle_G5_checkpoint'])
    for role, hist in body['branches'].items():
        require(role in ('saddle','minimum') and middle['G5_state'] == hist['from_M11_checkpoint'],
                'Different M11 shared middle')
        linked = {middle['G5_state']}
        out = dict(status=hist.get('status'), steps=[], qualified_root=None,
                   interval_mm=hist.get('observed_opposite_sign_interval_mm'))
        for step in hist['steps']:
            if step.get('status') == 'measured':
                require(step['parent_state'] in linked, 'Unlinked M11 branch section')
            obs = measured(step, step.get('parent_state'))
            accepted = step.get('continuation_accepted')
            obs['continuation_accepted'] = accepted
            if accepted:
                require(step['oriented_increment']>0 and step['correction_ratio']<=1, 'Unaccepted continuation')
                linked.add(step['G5_state'])
            out['steps'].append(obs)
        root = hist.get('accepted_root')
        if root:
            sign = -1 if role=='saddle' else 1
            require(root['source_state'] in linked and root['from_same_M11_middle'] == middle['G5_state'] and
                    root['fixed_section'] == 4516 and root['radial_sign'] == sign and
                    any(s.get('G5_state')==root['source_state'] and s.get('measurement')==root['measurement']
                        for s in hist['steps'] if s.get('continuation_accepted')),
                    'Root differs from its measured connected section')
            out['qualified_root'] = dict(state=root['source_state'], measurement=root['measurement'], accuracy=root['accuracy'])
        result['branches'][role] = out
    comparison = body['M9_M11_comparison']
    if comparison is not None:
        require(set(result['branches']) == {'saddle','minimum'} and all(
            r['qualified_root'] for r in result['branches'].values()), 'Missing measured root in source comparison')
        for tag in ('G3','G5'):
            measured_roots = {k:v['qualified_root']['measurement']['by_rule'][tag]['source_observables']
                              for k,v in result['branches'].items()}
            difference = measured_roots['saddle']['energy_J']-measured_roots['minimum']['energy_J']
            require(comparison[tag]['barrier']['M11_J'] == difference and
                    comparison[tag]['barrier']['M9_J'] == pair['barrier'][tag]['saddle_minus_well_J'],
                    'Invalid original or adjacent-space barrier')
        result['measured_pair_comparison'] = comparison
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--grid-dir', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--registration', required=True)
    parser.add_argument('--sha256', required=True)
    args = parser.parse_args()
    plan = json.loads(archive_source.original(archive_source.BASE / args.registration, args.sha256))
    registered(plan['archive_reader'])
    registered(plan['producer_entry'])
    request = json.loads(registered(plan['producer_request']))
    require(request['operators'][plan['producer_entry'][0]] == plan['producer_entry'][1] and
            (request['angle_deg'],request['h_mm'],request['old_M'],request['new_M']) == (90,.00218,9,11),
            'Different measured adjacent-space request')
    pair = json.loads(registered(request['pair']))
    args.grid_dir.mkdir(parents=True, exist_ok=True)
    args.out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.grid_dir) as temp:
        path = Path(temp)/'archive.zip'
        archive_source.archive_download(plan, path)
        with ZipFile(path) as archive:
            result = read_report(archive,plan,request,pair)
    output = args.out/'M11_original_pair_and_checkpoint_readback.json'
    archive_source.save(output,result)
    print(json.dumps(dict(status=result['status'],sha256=archive_source.digest(output.read_bytes()),
          complete_work_sources=list(result['embedded_M9_work']),shared_middle=(result['shared_middle'] or {}).get('G5_state'),
          branches={k:v['status'] for k,v in result['branches'].items()},pair_compared=result['measured_pair_comparison'] is not None,
          latest_sources=[(x['member'],x['completed'],x['total']) for x in result['section_cursors']
                          if x['completed']<x['total']]),allow_nan=False),flush=True)


if __name__ == '__main__':
    main()
