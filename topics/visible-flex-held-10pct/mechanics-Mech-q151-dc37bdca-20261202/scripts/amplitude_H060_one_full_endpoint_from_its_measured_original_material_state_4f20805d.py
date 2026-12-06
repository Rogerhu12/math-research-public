"""Continue one H150/.6 full-amplitude field from its actual signed source state."""
from copy import copy
from io import BytesIO
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np

import amplitude_H060_three_measured_full_amplitude_fields_on_own_material_space_4f20805d as producer
import amplitude_H010_fixed_peak_fields_from_measured_gradients_with_longer_krylov_search_4f20805d as search

shared, radial, require = producer.shared, producer.radial, producer.require
bind, translate = search.bind, search.translate


def restore_original(a, p, idx, members, tmp):
    require(not a.resume, 'This entry uses its registered original archive; a later run needs its own signed receipt')
    archive = p['physical_archive']
    require(archive == idx['archive'] == members['archive'], 'Different original material archive')
    path = tmp/'H060_original_full_fields.zip'
    shared.received.source.archive_download(archive, path)
    degree = p['degree']
    item = idx['controls'][str(degree)]
    prefix = 'fields/a%d_i00/' % degree
    with ZipFile(path) as z:
        names = [n for n in z.namelist() if not n.endswith('/')]
        require(len(names) == len(set(names)) and set(names) == set(members['outputs']) and
                all(not Path(n).is_absolute() and '..' not in Path(n).parts for n in names),
                'Different or unsafe original archive membership')
        def take(name, write=True):
            ref = members['outputs'][name]
            data = z.read(name)
            require(len(data) == ref['bytes'] and hashlib.sha256(data).hexdigest() == ref['sha256'],
                    'Different original member '+name)
            if write:
                dest = a.out/name
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data)
            return data
        ident = json.loads(take('curve_identity.json'))
        require(ident['contract'] == idx['contract'] == p['source_contract'] ==
                shared.half.screen.signature(ident['inputs']) and
                ident['inputs']['plan'] == p['original_plan']['sha256'] and
                ident['inputs']['body'] == 'H060' and ident['inputs']['h_mm'] == .6 and
                ident['inputs']['reference'] == p['old_natural_reference'] and
                sorted(ident['inputs']['selected_controls']) == [[45,0],[60,0],[90,0]] and
                item['degree'] == degree and item['index'] == 0 and
                item['original_x'] == p['original_x'] and
                item['contract'] == shared.half.screen.signature([idx['contract'],degree,0,item['original_x']]),
                'Different original wall, full control or material identity')
        for name in names:
            if name.startswith('curve_sources/') or name.startswith(prefix):
                take(name)
        for tag, total in (('G3',328),('G5',556)):
            ref = idx['sources'][tag]
            require(ref['completed'] == ref['total'] == total and
                    ref['sha256'] == members['outputs'][ref['member']]['sha256'],
                    'Different complete three-row source')
            with np.load(a.out/ref['member'],allow_pickle=False) as bank:
                require(int(bank['done']) == total and str(bank['contract']) == ref['contract'] and
                        bank['added_work'].shape == (3,60) and bank['missing_old_g'].shape == (3,2985),
                        'Different original physical source bank')
            require((a.out/('curve_sources/'+tag+'_complete.json')).is_file(),
                    'Missing original complete source ownership')
        if degree == 60:
            current = item['current']
            require(current and current['iteration'] == current['accepted_history_rows'] == 80 and
                    current['source'] == 'G3' and not item['qualified'] and
                    current['x'] == p['current']['x'] and current['g'] == p['current']['g'] and
                    current['member']['sha256'] == p['current']['npz_sha256'] and
                    current['progress']['sha256'] == p['current']['progress_sha256'],
                    'Different actual sixtieth-degree eightieth field')
            progress = json.loads(take(current['progress']['member'],False))
            with np.load(BytesIO(take(current['member']['member'],False)),allow_pickle=False) as field:
                require(str(field['contract']) == progress['contract'] == item['contract'] and
                        int(field['iteration']) == progress['field']['iteration'] == len(progress['history']) == 80 and
                        field['x'].shape == field['g'].shape == (3045,) and
                        radial.digest(field['x']) == current['x'] == progress['field']['x_sha256'] and
                        radial.digest(field['g']) == current['g'] == progress['field']['g_sha256'] and
                        float(field['energy_N_mm'])/1000. == current['energy_J'] and
                        prefix+progress['field']['member'] == current['member']['member'] and
                        progress['field']['sha256'] == current['member']['sha256'] and
                        progress['source'] == 'G3' and
                        all(len(row['real_actions']) <= 3 for row in progress['history']),
                        'Different original accepted iterate or search history')
            source = item['saved_source_cursors']['G3']
            require(source['complete'] and source['completed'] == source['total'] == 328 and
                    source['current_saved_gradient_matches'] and source['x'] == current['x'],
                    'Incomplete same-field source at the original current state')
            with np.load(BytesIO(take(source['member']['member'],False)),allow_pickle=False) as data:
                require(int(data['done']) == 328 and str(data['contract']) == source['contract'] and
                        data['gradient'].shape == (3045,) and radial.digest(data['gradient']) == current['g'],
                        'Different current full G3 gradient')
        else:
            require(degree == 90 and item['current'] is None and p['current'] is None and
                    not item['qualified'] and not (a.out/prefix/'correction/progress.json').exists(),
                    'The original ninety-degree control already has a different saved corrector')
        radial.save(a.out/'original_full_endpoint_resume.json',dict(
            archive=archive,original_index=p['control_index'],original_members=p['member_index'],
            degree=degree,original_x=item['original_x'],current=item['current'],
            retained_source_bank_controls=[[45,0],[60,0],[90,0]],
            source_contract=idx['contract'],control_contract=item['contract'],
            old_natural_reference=p['old_natural_reference'],original_actions=3,maximum_actions=24,
            previously_accepted_45_response=idx['controls']['45']['response'],
            scope='Only this full-amplitude control is continued; the accepted 45-degree field and all other accepted amplitudes are reused.'))
    path.unlink(missing_ok=True)
    return ident


def run(a, p, tmp):
    require(p['degree'] in (60,90) and p['original_actions'] == 3 and p['maximum_actions'] == 24 and
            all(radial.sha(a.base/name) == value for name,value in p['operators'].items()),
            'Different selected angle or original source implementation')
    idx = producer.inputs.document(a,p['control_index'])
    members = producer.inputs.document(a,p['member_index'])
    physical = producer.inputs.document(a,p['original_plan'])
    require((physical['body'],physical['size'],physical['h_mm'],physical['scale']) == ('H060','H150',.6,1) and
            idx['body'] == 'H060' and idx['h_mm'] == .6 and
            idx['original_producer_plan'] == p['original_plan'] and
            physical['joint_matrix'] == p['old_natural_reference'] and
            sorted(idx['selected_controls']) == [[45,0],[60,0],[90,0]],
            'Different original H060 material space')
    child = copy(a)
    child.plan = a.base/p['original_plan']['path']
    child.plan_sha = p['original_plan']['sha256']
    original_search = shared.correct.krylov.krylov
    def krylov(q,x,D,projected,inverse,deadline):
        path = q.args.out/'current_physical_hessian_actions.json'
        report = dict(rule=q.rule.meta,state_sha256=radial.digest(x),
                      projected_inf=float(np.max(np.abs(projected))),
                      projected_l2=float(np.linalg.norm(projected)),previous_limit=3,
                      maximum_actions=24,relative_residual_target=.25,completed_actions=[])
        def save(log):
            report['completed_actions'] = log
            radial.save(path,report)
        solve = translate(original_search,[
            ('for j in range(3):','for j in range(24):'),
            ('log.append(record)','log.append(record)\n        save(log)'),
            ('if j==2 or relative<=.25:','save(log)\n        if j==23 or relative<=.25:')],save=save)
        save([])
        return solve(q,x,D,projected,inverse,deadline)
    correction = SimpleNamespace(**vars(shared.correct))
    correction.krylov = SimpleNamespace(krylov=krylov)
    inherited = SimpleNamespace(**vars(shared))
    def correct_selected(case,model,off,A,D,W,x,g,point,record,rules,contract,remainder):
        require(case.out.name == 'a%d_i00'%p['degree'] and
                point['controls']['degree'] == p['degree'] and
                point['controls']['target_mm'] == physical['C0_mm'] and
                contract == idx['controls'][str(p['degree'])]['contract'] and
                D.shape == (3045,3037) and W.shape == (3045,3039) and
                np.max(abs(A@D)) < 1e-8,
                'Different physical endpoint or constrained material directions')
        return bind(shared.correct_field,correct=correction)(
            case,model,off,A,D,W,x,g,point,record,rules,contract,remainder)
    inherited.correct_field = correct_selected
    original_restore = ("    restore=shared.held.native.bind(original.restore,__file__=__file__)\n"
                        "    prev=restore(a,tmp)")
    field_loop = "        for i,data in sorted(fields.items()):"
    execute = translate(producer.peak.run,[
        (original_restore,"    prev=restore_selected(a,tmp)"),
        (field_loop,field_loop+"\n            if i != selected_degree:\n                continue")],
        reader=SimpleNamespace(recover=producer.recover,evaluate=producer.peak.reader.evaluate),
        frames=producer.frames,shared=inherited,selected_degree=p['degree'],
        restore_selected=lambda case,temp:restore_original(case,p,idx,members,temp),__file__=__file__)
    try:
        return execute(child,physical,tmp)
    finally:
        summary=a.out/'measured_selected_fixed_control_peaks.json'
        if summary.is_file():
            doc=json.loads(summary.read_bytes())
            doc['requested_full_control']=[p['degree'],0]
            doc['original_three_control_contract']=idx['contract']
            doc['original_signed_state_index']=p['control_index']
            doc['previous_action_limit']=3
            doc['action_limit']=24
            doc['linear_relative_residual_target']=.25
            doc['accepted_45_reused_from_original']=idx['controls']['45']['response']
            radial.save(summary,doc)


if __name__ == '__main__':
    bind(shared.held.joint.main,run=run)()
