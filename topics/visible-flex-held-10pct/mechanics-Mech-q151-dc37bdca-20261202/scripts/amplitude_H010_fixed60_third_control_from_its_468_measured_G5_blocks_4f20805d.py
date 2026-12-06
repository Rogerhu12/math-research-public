"""Finish the original H010/60 i3 material read at its saved 81st source field."""
from copy import copy
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

import amplitude_H010_fixed_peak_fields_from_measured_gradients_with_longer_krylov_search_4f20805d as peaks


shared, require, radial = peaks.shared, peaks.require, peaks.radial


def restore_468(a, tmp, idx, diagnosis, chosen, new_plan, p, receipt):
    state = receipt['latest_partial_source']
    if a.resume:
        child = copy(a)
        child.plan_sha = new_plan
        identity = peaks.bind(peaks.curve.restore, __file__=__file__)(child, tmp)
        require(identity['contract'] == idx['contract'], 'Different resumed material curve')
        return identity
    manifest = peaks.curve.inputs.document(a,p['source_manifest'])
    source = p['archive']
    require(tuple(chosen) == (3,) and diagnosis['degree'] == 60 and receipt['archive'] == source
            and manifest['solver_step'] == manifest['source_recovery'] == 'success'
            and manifest['run_id'] == str(source['run_id']) and manifest['source_sha'] == source['source_commit']
            and manifest['script_sha256'] == p['original_producer'] and p['original_plan'][1] in manifest['job']['args'],
            'Different original third-control source')
    archive = tmp/'actual_269_material_fields.zip'
    shared.received.source.archive_download(source,archive)
    try:
        with ZipFile(archive) as z:
            require(len(z.namelist())==len(set(z.namelist())), 'Duplicate original material checkpoint')
            names = [n for n in manifest['outputs'] if n=='curve_identity.json' or n.startswith(('curve_sources/','fields/'))]
            for name in names:
                parts = Path(name)
                require(not parts.is_absolute() and '..' not in parts.parts,'Invalid material checkpoint name')
                record=manifest['outputs'][name]
                b,proof=peaks.archive.raw(z,name,record['sha256'])
                require(proof['bytes']==record['bytes'],'Changed original field or source member')
                peaks.archive.store(a.out/name,b)
        identity=json.loads((a.out/'curve_identity.json').read_bytes())
        require(identity['contract']==idx['contract']==peaks.archive.signature(identity['inputs'])
                and identity['inputs']['plan']==a.plan_sha and idx['selected_controls']==[0,2,3,4,5,24],
                'Different original six-control bank')
        zone=a.out/'fields'/'i03'
        rec=json.loads((zone/'correction'/'progress.json').read_bytes())
        current=state['field']
        actual=rec['field']
        require(rec['source']=='G3' and rec['contract']==diagnosis['controls']['3']['contract'] and
                current['iteration']==actual['iteration']==len(rec['history'])==81 and
                actual['x_sha256']==current['x_sha256'] and actual['g_sha256']==current['g_sha256'] and
                actual['sha256']==state['field_file_sha256'] and current['projected_inf']<=radial.GATE and
                not (zone/'material_midpoint_responses.json').is_file(),'Different measured 81st field')
        with np.load(zone/actual['member'],allow_pickle=False) as bank:
            require(bank['x'].shape==bank['g'].shape==(3045,) and str(bank['contract'])==rec['contract'] and
                    radial.digest(bank['x'])==current['x_sha256'] and radial.digest(bank['g'])==current['g_sha256'],
                    'Different third-control displacement or force')
        for tag,n,total in [('G3',328,328),('G5',468,556)]:
            row=state['source_counts'][tag];path=a.out/row['member']
            original=manifest['outputs'][row['member']]
            require(original['sha256']==row['sha256'] and original['bytes']==row['bytes'] and
                    original['npy_raw_payload_sha256']['contract.npy']==row['contract_payload_sha256'] and
                    (row['completed'],row['total'])==(n,total) and path.name==tag+'-128-'+current['x_sha256']+'.npz',
                    'Different partial material source or target')
            with np.load(path,allow_pickle=False) as data:
                require(int(data['done'])==n and data['gradient'].shape==(3045,) and
                        np.isfinite(data['gradient']).all() and radial.digest(data['gradient'])==row['gradient_sha256']
                        and (tag!='G3' or row['gradient_sha256']==current['g_sha256']), 'Different original source sum')
        radial.save(a.out/'third_control_original_source_resume.json',dict(source=source,control=3,
            previous_iteration=81,previous_x=current['x_sha256'],completed_G3=328,completed_G5=468,remaining_G5=88))
        return identity
    finally:
        archive.unlink(missing_ok=True)


def run(a,p,tmp):
    require(radial.sha(Path(peaks.__file__))==p['current_solver'],'Different material solver')
    receipt=shared.document(a,p['receipt'])
    controls=shared.document(a,p['original_plan'])
    require(controls['priority']==[3,4,0] and controls['degree']==60 and
            receipt['remaining_of_original_six']==[2,3,5,24] and receipt['latest_partial_source']['control']==3 and
            not receipt['latest_partial_source']['stationary_on_both_sources'],'Different accepted selection or third field')
    def recover(child,folder,idx,diag,chosen,plan_sha):
        return restore_468(child,folder,idx,diag,chosen,plan_sha,p,receipt)
    execute=peaks.bind(peaks.run,recover=recover)
    return execute(a,dict(controls,priority=[3]),tmp)


if __name__=='__main__':
    peaks.bind(shared.held.joint.main,run=run)()
