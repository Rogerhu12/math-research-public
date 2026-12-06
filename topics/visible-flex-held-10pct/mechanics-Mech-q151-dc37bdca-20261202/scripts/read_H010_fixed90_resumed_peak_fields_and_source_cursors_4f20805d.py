"""Read the three resumed 90-degree controls of the 0.1 mm shell from the original archive."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import amplitude_H010_fixed_peak_fields_from_measured_gradients_with_longer_krylov_search_4f20805d as solver
import read_H010_45_selected_fixed_amplitude_material_sources_and_responses_4f20805d as reader

require = reader.require
PRIORITY = [3, 4, 0]


def save(path, record):
    data = (json.dumps(record, indent=2, sort_keys=True) + '\n').encode()
    require(len(data) < 100000, 'Recovered numerical record exceeds its text size limit')
    reader.store(path, data)


def current_sources(z, names, folder, current, rules):
    result = {}
    for tag, total in (('G3', 328), ('G5', 556)):
        rule = next(rule for rule in rules if rule['order'] == int(tag[1]))
        name = folder + 'sources/%s-%d-%s.npz' % (tag, rule['nt'], current['x'])
        result[tag] = dict(member=name, total=total, available=name in names)
        if name not in names:
            continue
        bank, source = reader.arrays(z, name)
        with bank:
            done = int(bank['done'])
            gradient = bank['gradient']
            require(0 <= done <= total and gradient.shape == (3045,) and np.isfinite(gradient).all()
                    and np.isfinite(bank['energy']).all() and np.isfinite(bank['peak']).all(),
                    'Invalid saved force cursor')
            result[tag].update(source, completed=done, remaining=total-done,
                               contract=str(bank['contract']), gradient_sha256=reader.digest(gradient),
                               x_sha256=current['x'], source_rule=rule)
    return result


def receive(a, p, tmp):
    archive = p['archive']
    resumed = reader.curve.inputs.document(a, p['resumed_plan'])
    old = reader.curve.inputs.document(a, resumed['control_index'])
    original_states = reader.curve.inputs.document(a, resumed['measured_searches'])
    job = p['resumed_job']
    window = reader.original.registered(old['producer_plan'])
    physical = reader.curve.inputs.document(a, window['original_curve_plan'])
    require(job['script'] == Path(solver.__file__).name and archive['archive_name'].endswith('-1-' + job['name'])
            and job['args'][job['args'].index('--plan-sha') + 1] == p['resumed_plan']['sha256']
            and job['args'][job['args'].index('--plan') + 1] == p['resumed_plan']['path']
            and resumed['priority'] == PRIORITY and resumed['original_actions'] == 3 and resumed['maximum_actions'] == 24
            and all(reader.curve.radial.sha(a.base / k) == v for k, v in resumed['operators'].items())
            and old['selected_controls'] == window['selected_controls'] == [0, 2, 3, 4, 5, 24]
            and old['recovered_stationary_controls'] == [24] and original_states['original_physical_archive'] == old['archive']
            and old['curve_plan'] == window['original_curve_plan']
            and (physical['body'], physical['h_mm'], physical['degree']) == ('H010', .1, 90),
            'Different H010 90-degree field bank or resumed computation')
    diagnosis = {row['index']: row for row in original_states['controls']}
    old_guard = "summary['selection']['selected_original_controls']==list(ids)"
    resumed_guard = ("summary['new_controls']==[3,4,0] and summary['original_full_curve_contract']==contract and "
                     "summary['previous_action_limit']==3 and summary['action_limit']==24 and "
                     "summary['original_search_and_state']==resumed['measured_searches']")
    # The resumed producer records its three actual controls under new_controls.
    # The original source bank and all six column identities are still checked by the original reader.
    recovered = solver.translate(reader.received, [(old_guard, resumed_guard)], resumed=resumed)
    source = tmp / 'H010_90_resumed.zip'
    reader.original.archived.archive_download(archive, source)
    with ZipFile(source) as z:
        names = set(z.namelist())
        require(len(names) == len(z.namelist()) and
                all(not Path(name).is_absolute() and '..' not in Path(name).parts for name in names),
                'Invalid archive member name')
        if 'curve_identity.json' in names and 'original_fixed_curve_fields.json' not in names:
            result=dict(stage='restored_identity_without_registered_curve_table', archive=archive,
                        resumed_plan=p['resumed_plan'], prior=old['archive'], new_equilibria=0,
                        new_source_integrations=0, stationary_controls=[], unresolved_requested_controls=PRIORITY,
                        original_stops={leaf:json.loads(z.read(leaf)) for leaf in ('incomplete.json','failure_small.json') if leaf in names},
                        saved_members={name:dict(bytes=z.getinfo(name).file_size) for name in sorted(names)
                                       if name.endswith('.json') and '/' not in name})
            save(a.out/'H010_fixed90_resumed_controls_and_source_cursors.json',result)
            return
        params = dict(archive=archive, original_window=old['producer_plan'])
        data = recovered(a, params, physical, window, z, tmp)
        if data['stage'] != 'measured_material_inputs':
            save(a.out / 'H010_fixed90_resumed_controls_and_source_cursors.json', data)
            return
        identity = json.loads(z.read('curve_identity.json'))
        require(data['contract'] == old['contract'] and data['natural_reference'] == old['natural_reference']
                and data['midpoint_transform'] == old['midpoint_transform'], 'Different restored H010 material frame')
        output = dict(physical_archive=archive, resumed_plan=p['resumed_plan'], original_control_index=resumed['control_index'],
                      starting_fields=resumed['measured_searches'], selected_priority=PRIORITY, original_bank=old['selected_controls'],
                      contract=data['contract'], original_identity=data['original_identity'], summary=data.get('original_summary'),
                      stops=data.get('original_stops'), per_control_stops=data.get('summary_stops'),
                      reused_half=old['reused_midpoint'], previously_accepted_controls=[12,24],
                      source_banks={}, controls={}, stationary_controls=[], new_equilibria=0, new_source_integrations=0)
        for tag in ('G3', 'G5'):
            bank=data['sources'].get(tag)
            require(bank and bank['completed'] == old['sources'][tag]['completed'] == bank['total']
                    and bank['contract'] == old['sources'][tag]['contract'] and bank['sha256'] == old['sources'][tag]['sha256'],
                    'Different original source bank from the resumed computation')
            save(a.out / (tag + '_original_six_control_source_bank.json'), bank)
            output['source_banks'][tag] = {k:v for k,v in bank.items() if k!='fields'}
        for i in PRIORITY:
            key=str(i)
            folder='fields/i%02d/' % i
            item=data['controls'][key]
            prior=diagnosis[i]
            require(item['contract'] == prior['contract'] and item['original_x'] == prior['original_coefficient_sha256']
                    and prior['saved_corrector']['iteration'] == 80, 'Different original 80th iterate')
            item['starting_state']=prior['saved_corrector']
            prev=folder+'previous_source_search.json'
            if prev in names:
                previous=json.loads(z.read(prev))
                require(previous['iteration']==80 and previous['source_x']==prior['saved_corrector']['x'] and
                        previous['source_g']==prior['saved_corrector']['g'], 'Different restored starting force')
                item['previous_source_search']=previous
            c=item['current']
            if c:
                require(c['iteration']>=80, 'Restored field predates its measured parent')
                item['source_cursors']=current_sources(z,names,folder,c,identity['inputs']['source_rules'])
            for leaf in ('current_physical_hessian_actions.json','current_physical_field.json'):
                member=folder+leaf
                if member in names:
                    doc,ref=reader.raw(z,member)
                    if len(doc)<100000:
                        reader.store(a.out/('i%02d_' % i+leaf),doc)
                    item[leaf]=ref
            if item['qualified']:
                require(c and set(item['sources'])=={'G3','G5'} and all(
                    item['sources'][tag]['x']==c['x'] and item['sources'][tag]['qualified'] and
                    item['sources'][tag]['projected_inf']<=2e-5 and item['sources'][tag]['completed_blocks']==n
                    for tag,n in (('G3',328),('G5',556))), 'Unqualified measured response')
                output['stationary_controls'].append(i)
            if item['original_response']:
                name=item['original_response']['member']
                raw,_=reader.raw(z,name,item['original_response']['sha256'])
                require(len(raw)<100000,'Original material response exceeds the publication limit')
                reader.store(a.out/('i%02d_material_midpoint_responses.json' % i),raw)
            member='i%02d_measured_material_state.json' % i
            save(a.out/member,item)
            output['controls'][key]=dict(document=member, sha256=reader.curve.radial.sha(a.out/member),
                                         qualified=item['qualified'],current=c)
        output['unresolved_requested_controls']=[i for i in PRIORITY if i not in output['stationary_controls']]
        save(a.out/'H010_fixed90_resumed_controls_and_source_cursors.json',output)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for flag in ('grid-dir','out','request'):
        parser.add_argument('--'+flag,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    args=parser.parse_args()
    args.base=reader.original.BASE
    parameters=reader.original.registered([str(args.request),args.request_sha])
    require(all(reader.curve.radial.sha(args.base / k) == v for k,v in parameters['operators'].items()),
            'Different registered archive reader')
    args.grid_dir.mkdir(parents=True,exist_ok=True)
    args.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=args.grid_dir) as directory:
        receive(args,parameters,Path(directory))
