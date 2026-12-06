"""Compare the accepted H010/90 controls 0 and 4 in their adjacent 3009-coordinate material space."""
from pathlib import Path
from zipfile import ZipFile
import json

import numpy as np
import amplitude_H010_fixed30_two_actual_intermediate_material_fields_4f20805d as middle

archive, shared, curve, radial = middle.archive, middle.shared, middle.curve, middle.radial
require = middle.require
IDS = (0, 4)


def inputs(a, p, tmp):
    receipt = curve.inputs.document(a, p['measured'])
    original = curve.inputs.document(a, receipt['original_control_index'])
    plan = curve.inputs.document(a, original['curve_plan'])
    sweep = receipt['original_bank']
    require(sweep == original['selected_controls'] == [0,2,3,4,5,24] and
            receipt['selected_priority'] == [3,4,0] and set(receipt['stationary_controls']) == set(IDS) and
            (plan['body'],plan['h_mm'],plan['degree']) == ('H010',.1,90) and
            receipt['physical_archive'] == p['archive'] and receipt['contract'] == original['contract'],
            'Different H010 fixed-amplitude branch or source bank')
    path = tmp/'measured_90.zip'
    shared.received.source.archive_download(p['archive'],path)
    data = {}
    rows = {}
    with ZipFile(path) as z:
        require(len(set(z.namelist())) == len(z.namelist()),'Duplicate original archive member')
        ref = receipt['original_identity']
        payload, seen = archive.raw(z,ref['member'],ref['sha256'])
        ident = json.loads(payload)
        base = ident['inputs']
        require(ref == seen and receipt['contract'] == ident['contract'] == archive.signature(base) and
                base['old_reference'] == original['natural_reference'] and
                base['midpoint_transform'] == original['midpoint_transform'] and
                base['plan'] == original['producer_plan'][1] and
                (base['coarse_coefficients'],base['fine_coefficients'],base['fine_fixed_directions']) == (2985,3045,3037),
                'Different physical material basis or original source identity')
        for i in IDS:
            key = str(i)
            current = receipt['controls'][key]['current']
            source = p['fine'][key]
            fine = curve.inputs.document(a,source)
            row = fine['original_2985_parent']
            field = fine['actual_field']
            physical, _ = archive.raw(z,'fields/i%02d/material_midpoint_responses.json'%i,source['sha256'])
            require(json.loads(physical) == fine and receipt['controls'][key]['qualified'] and fine['source_stationarity'] and
                    fine['contract'] == archive.signature([ident['contract'],i,row['x_sha256']]) and
                    fine['degree'] == row['degree'] == 90 and row['i'] == i and fine['h_mm'] == .1 and
                    row['x_sha256'] == base['original_fields'][key] == original['control_files'][key]['original_x'] and
                    abs(fine['target_C_mm']-plan['C0_mm']*(1-i/24.))<1e-10 and
                    field['iteration'] == current['iteration'] == {0:87,4:82}[i] and
                    field['x_sha256'] == current['x'] and field['g_sha256'] == current['g'],
                    'Different corrected fine field or previous control')
            tag = current['member']
            field_data, seen = archive.arrays(z,tag['member'],tag['sha256'])
            with field_data:
                require(seen == tag and seen['sha256'] == field['sha256'] and
                        tag['member'] == 'fields/i%02d/'%i + field['member'] and
                        str(field_data['contract']) == fine['contract'] and int(field_data['iteration']) == field['iteration'] and
                        field_data['x'].shape == field_data['g'].shape == (3045,) and
                        radial.digest(field_data['x']) == current['x'] and radial.digest(field_data['g']) == current['g'],
                        'Different saved 3045 field or gradient')
            rows[i] = row
            data[i] = dict(g={},origin={},source={},row=row,fine=fine,controls=dict(degree=90,target_mm=fine['target_C_mm']))
        originals = archive.original_fields(plan,tmp,rows)
        for i in IDS:
            data[i]['x'] = np.r_[originals[i][0],np.zeros(24)]
        for rule_tag,rule in zip(middle.TAGS,base['source_rules'],strict=True):
            proof = curve.inputs.document(a,p['banks'][rule_tag])
            source = receipt['source_banks'][rule_tag]
            bank, seen = archive.arrays(z,source['member'],source['sha256'])
            cert = json.loads(z.read('curve_sources/'+rule_tag+'_complete.json'))
            owners = cert['sources']
            expected = archive.signature([receipt['contract'],rule,[base['original_fields'][str(i)] for i in sweep],
                                          [owners[str(i)]['original_source'] for i in sweep]])
            with bank:
                require(all(proof[k] == source[k] for k in ('sha256','bytes','member','completed','total','contract')) and
                        original['sources'][rule_tag]['sha256'] == seen['sha256'] == source['sha256'] and
                        source['completed'] == source['total'] == int(bank['done']) == {'G3':328,'G5':556}[rule_tag] and
                        source['contract'] == cert['contract'] == str(bank['contract']) == expected and
                        bank['added_work'].shape == (6,60) and bank['missing_old_g'].shape == (6,2985),
                        'Different original six-row source or material-force bank')
                for i in IDS:
                    j = sweep.index(i)
                    state, row = data[i], rows[i]
                    owner, checked = owners[str(i)], proof['fields'][str(i)]
                    old_g = originals[i][1].get(rule_tag,bank['missing_old_g'][j])
                    full = np.r_[old_g,bank['added_work'][j]]
                    energy = bank['energy'][j]/1000.
                    require(owner['original_field'] == checked['original_x'] == row['x_sha256'] and
                            owner['original_source'] == row[rule_tag] and owner['source_rule'] == rule and
                            owner['original_source_document'] == checked['original_source_document'] == row['original_document'] and
                            owner['completed_blocks'] == source['total'] and owner['shared_source_sha256'] == seen['sha256'] and
                            owner['shared_source_member'] == seen['member'] and radial.digest(old_g) == checked['old_g'] and
                            radial.digest(full) == checked['full_g'] == owner['gradient_3045_sha256'] and np.isfinite(full).all() and
                            np.array_equal(energy,checked['measured_same_field_energy_J']) and
                            np.array_equal(energy,[owner['measured_same_field_energies_J'][k] for k in ('membrane_J','bending_J')]),
                            'Different original field, source derivative or same-field energy')
                    obs = {k:state['fine']['original_2985_to_3045'][rule_tag][k]['first'] for k in curve.METRICS}
                    require(np.allclose(energy,[obs['membrane_J'],obs['bending_J']],rtol=1e-8,atol=1e-12) and
                            bank['min_area'][j]>0, 'Different original energy or orientation')
                    obs.update(owner['measured_same_field_energies_J'])
                    obs['min_area_ratio'] = float(bank['min_area'][j])
                    state['source'][rule_tag] = obs
                    state['g'][rule_tag] = full[:3009].copy()
                    state['origin'][rule_tag] = dict(original_published_field=row['x_sha256'],measured_original_source=owner,
                        embedded_3009_x=radial.digest(state['x']),embedded_3045_x=radial.digest(np.r_[state['x'],np.zeros(36)]),
                        retained_3009_gradient_sha256=radial.digest(state['g'][rule_tag]))
    path.unlink()
    return data,base,plan


def run(a,p,tmp):
    solve = middle.translation.translated(middle.run,[
        ('off,A=model.projected_equator(np.deg2rad(30.));D=solver.control(30,True)[6]',
         'off,A=model.projected_equator(np.deg2rad(90.));D=solver.control(90,True)[6]'),
        ('degree=30,h_mm=.1','degree=90,h_mm=.1'),
        ("'H010_fixed30_two_intermediate_material_responses.json'","'H010_fixed90_two_intermediate_material_responses.json'"),
    ],IDS=IDS,inputs=inputs,restore=shared.held.native.bind(middle.restore,__file__=__file__))
    return solve(a,p,tmp)


if __name__ == '__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
