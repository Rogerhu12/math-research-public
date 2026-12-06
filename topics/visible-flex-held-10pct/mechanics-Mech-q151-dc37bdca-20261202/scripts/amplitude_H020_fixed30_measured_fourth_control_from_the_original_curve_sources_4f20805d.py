"""Resolve the H150/0.2 mm, 30 degree fixed-amplitude control i4 from its saved material sources."""
from copy import copy
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

import amplitude_H020_fixed30_from_preserved_fields_in_own_material_space_4f20805d as curve
import read_H010_45_selected_fixed_amplitude_material_sources_and_responses_4f20805d as archive

shared, radial, require = curve.shared, curve.radial, curve.require
INDEX = 4


def read_initial_state(a, plan, physical, tmp):
    source = tmp / 'original_245_curve.zip'
    shared.received.source.archive_download(plan['archive'], source)
    with ZipFile(source) as z:
        require(len(set(z.namelist())) == len(z.namelist()), 'Duplicate original curve member')
        def document(name):
            entry = plan['members'][name]
            raw, proof = archive.raw(z, name, entry['sha256'])
            require(proof['bytes'] == entry['bytes'], 'Changed curve member size')
            return json.loads(raw)

        identity = document('curve_identity.json')
        original = document('original_fixed_curve_fields.json')['original_fields']
        summary = document('H020_30_actual_fixed_curve_material_comparison.json')
        inputs = identity['inputs']
        i = str(INDEX)
        row = original[i]
        require(shared.half.screen.signature(inputs) == identity['contract'] == summary['contract'] and
                inputs['plan'] == plan['original_plan'][1] and
                (inputs['body'], inputs['degree'], inputs['h_mm']) == ('H020', 30, .2) and
                (inputs['coarse_coefficients'], inputs['fine_coefficients'], inputs['fine_fixed_directions'])
                == (2985, 3045, 3037) and INDEX in summary['pending'] and i not in summary['results'] and
                row['x_sha256'] == inputs['original_fields'][i] == plan['original_x_sha256'] and
                row['preceding_csv_x_sha256'] == original[str(INDEX - 1)]['x_sha256'],
                'Different material curve, control or incoming field')
        point = curve.inputs.document(a, row['original_document'])
        x, saved = archive.original_fields(physical, tmp, {INDEX: row})[INDEX]
        require(point['field']['x_sha256'] == radial.digest(x) == row['x_sha256'] and
                (point['degree'], point['h_mm'], point['size'], point['index']) == (30, .2, 'H150', INDEX) and
                point['source_stationarity_both'] and point['chain_source_qualified'] and
                abs(point['control']['target_mm'] - physical['C0_mm']*(1.-INDEX/24.)) < 1.e-10 and
                abs(row['C_mm']-point['control']['target_mm']) < 1.e-8,
                'Original physical control or material parent changed')
        indices = [j for j in range(25) if j != 12]
        bank_row = indices.index(INDEX)
        observations, gradients, owners = {}, {}, {}
        for rule, tag in zip(inputs['source_rules'], ('G3', 'G5'), strict=True):
            count = 328 if tag == 'G3' else 556
            ledger = document('curve_sources/'+tag+'_complete.json')
            cursor = document('curve_sources/'+tag+'.json')
            sig = shared.half.screen.signature([identity['contract'], rule,
                [original[str(j)]['x_sha256'] for j in indices], [original[str(j)][tag] for j in indices]])
            owner = ledger['sources'][i]
            member = 'curve_sources/'+tag+'.npz'
            require(ledger['contract'] == cursor['contract'] == sig and cursor['amplitude_indices'] == indices and
                    cursor['total_blocks'] == cursor['completed_blocks'] == owner['completed_blocks'] == count and
                    owner['source_rule'] == rule and owner['original_field'] == row['x_sha256'] and
                    owner['original_source'] == row[tag] and owner['original_source_document'] == row['original_document'] and
                    owner['shared_source_member'] == member and
                    owner['shared_source_sha256'] == plan['members'][member]['sha256'],
                    'Different integration source or row '+tag)
            bank, proof = archive.arrays(z, member, owner['shared_source_sha256'])
            with bank:
                require(proof['bytes'] == plan['members'][member]['bytes'] and str(bank['contract']) == sig and
                        int(bank['done']) == count and bank['added_work'].shape == (24, 60) and
                        bank['missing_old_g'].shape == (24, 2985), 'Changed signed force array '+tag)
                old_g = saved[tag] if tag in saved else bank['missing_old_g'][bank_row]
                g = np.r_[old_g, bank['added_work'][bank_row]]
                require(g.shape == (3045,) and np.isfinite(g).all() and
                        radial.digest(g) == owner['gradient_3045_sha256'], 'Changed same-field force '+tag)
                obs = dict(point[tag])
                obs['maximum_surface_abs'] = max(obs['quadrature_exterior_abs'], obs['quadrature_interior_abs'])
                base_energy = bank['energy'][bank_row] / 1000.
                require(np.allclose(base_energy, [obs['membrane_J'], obs['bending_J']], rtol=1.e-8, atol=1.e-12) and
                        np.array_equal(base_energy, [owner['measured_same_field_energies_J'][k]
                            for k in ('membrane_J','bending_J')]), 'Changed source energy '+tag)
                obs.update(owner['measured_same_field_energies_J'])
                obs['min_area_ratio'] = float(bank['min_area'][bank_row])
                require(obs['min_area_ratio'] > 0 and abs(obs['min_area_ratio']-point[tag]['min_area_ratio']) < 1.e-8,
                        'Changed source material area '+tag)
                observations[tag], gradients[tag], owners[tag] = obs, g, owner
    source.unlink()
    return identity, row, point, x, gradients, observations, owners


def run(a, plan, tmp):
    require(plan['control'] == [30, INDEX] and
            all(radial.sha(a.base/name) == digest for name,digest in plan['operators'].items()),
            'Different selected control or solver')
    p = shared.document(a, plan['original_plan'])
    physical = shared.document(a, p['own_material_plan'])
    require(all(radial.sha(a.base/name) == digest for cfg in (p,physical) for name,digest in cfg['operators'].items()) and
            (p['body'],p['h_mm'],p['degree']) == ('H020',.2,30), 'Different native material calculation')
    a.tmp = tmp
    prior = shared.held.native.bind(curve.restore, __file__=__file__)(a,tmp)
    identity, row, point, x, gradients, observations, owners = read_initial_state(a,plan,p,tmp)
    _, model, frame, rules, off, A, D, W, remainder, reference = curve.model_and_frames(a,physical,tmp)
    inputs = identity['inputs']
    require(physical['accepted_joint_matrix_sha256'] == inputs['old_reference'] and
            reference['material_chart']['transformation_sha256'] == inputs['midpoint_transform'] and
            [rule.meta for rule in rules] == inputs['source_rules'] and
            W.shape == (3045,3039) and D.shape == (3045,3037), 'Different original H020 material coordinates')
    original_C = point['control']['target_mm']
    embedded = np.r_[x,np.zeros(60)]
    require(np.max(abs(off+A@embedded-[original_C,0.])) < 1.e-8, 'Changed fixed C/S embedding')
    own = shared.half.screen.signature([identity['contract'],INDEX,row['x_sha256']])
    require(prior is None or (prior['contract'] == own and prior['plan'] == a.plan_sha),
            'Different saved i4 correction')
    radial.save(a.out/'curve_identity.json',dict(contract=own,plan=a.plan_sha,original_curve=identity['contract'],
        body=p['body'],degree=p['degree'],h_mm=p['h_mm'],index=INDEX,target_C_mm=original_C,
        parent=row,physical_coefficients=model.size,fixed_directions=D.shape[1],
        measured_natural_border=physical['natural_archive'],reference=inputs['old_reference'],
        transform=inputs['midpoint_transform'],source_owners=owners,original_archive=plan['archive']))
    branch = copy(a)
    branch.out = a.out/'fields'/'i04'
    branch.out.mkdir(parents=True,exist_ok=True)
    result = branch.out/'material_midpoint_responses.json'
    cache = None
    stop = None
    try:
        try:
            cache = shared.correct.transport.MappedSampleCache(model,dict(contract=own,size=3045),
                parent=a.grid_dir,audit_path=a.out/'mapped_samples.json')
            cache.original = model.uncached_sample
            model.sample_cache = cache
        except OSError as exc:
            radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc)))
        measured = json.loads(result.read_bytes()) if result.is_file() else None
        if measured is None or not measured['source_stationarity']:
            try:
                shared.correct_field(branch,model,off,A,D,W,np.r_[x,np.zeros(24)],gradients,
                    dict(controls=point['control'],source=observations),owners,rules,own,remainder)
            except TimeoutError as exc:
                stop = str(exc)
        measured = json.loads(result.read_bytes()) if result.is_file() else None
        progress = json.loads((branch.out/'correction'/'progress.json').read_bytes())
        require(progress['contract'] == own, 'Different corrected source')
        record = dict(degree=30,index=INDEX,target_C_mm=original_C,source_curve_contract=identity['contract'],
            original_x_sha256=row['x_sha256'],stationary=False,stop=stop,current=progress['field'],
            current_source=progress['source'],original_source_blocks_recomputed=0,
            selected_controls=[[30,INDEX]])
        if measured is not None:
            require(measured['contract'] == own and measured['physical_coefficients'] == 3045 and
                    measured['measured_fixed_directions'] == 3037, 'Different measured field')
            if measured['source_stationarity']:
                require(measured['actual_field'] == progress['field'], 'Different completed displacement')
                for tag in ('G3','G5'):
                    obs = point[tag]
                    obs['maximum_surface_abs'] = max(obs['quadrature_exterior_abs'], obs['quadrature_interior_abs'])
                measured['original_2985_to_3045'] = {tag:shared.held.joint.comparisons(point[tag],measured['measured_sources'][tag])
                    for tag in ('G3','G5')}
                measured.pop('held_and_midpoint_comparison',None)
                measured.update(displacement_spaces=[2985,3045],original_2985_parent=row,
                    scope='One H150/0.2 mm field, 30 degrees, fixed amplitude control 4 of 0..24.')
                radial.save(result,measured)
                record.update(curve.short_result(measured,dict(path=str(result.relative_to(a.out)),sha256=radial.sha(result))))
        radial.save(a.out/'H020_fixed30_i04_measured_material_response_and_cursor.json',record)
    finally:
        model.sample_cache=None
        if cache is not None:
            cache.close()


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
