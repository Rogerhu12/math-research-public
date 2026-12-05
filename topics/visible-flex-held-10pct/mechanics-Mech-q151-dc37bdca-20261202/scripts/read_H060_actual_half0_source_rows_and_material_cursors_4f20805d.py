"""Read the stored material integrals, accepted field and stopping record of the H.6 zero-phase midpoint."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import tempfile
from zipfile import ZipFile

import numpy as np

from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download, require, original

BASE = Path(__file__).resolve().parents[1]


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def signature(value):
    return digest(json.dumps(value, sort_keys=True).encode())


def array_digest(value):
    return digest(np.ascontiguousarray(value, dtype='<f8').tobytes())


def document(archive, name, evidence):
    data = archive.read(name)
    evidence[name] = dict(bytes=len(data), sha256=digest(data))
    return json.loads(data)


def source_cursor(archive, name, rule, contract, plan, evidence):
    tag = 'G'+str(rule['order'])
    count = {3:328, 5:556}[rule['order']]
    expect = signature([contract,rule,plan['joint_x_sha256'],plan['original_embedded_2985_x_sha256'],
                        plan['current_'+tag+'_sha256']])
    raw = archive.read(name)
    shapes = {'work':(36,), 'energy':(2,), 'witness':(2,), 'peaks':(3,5)}
    if tag == 'G3':
        shapes.update(cross15=(15,36),action=(3045,))
    with np.load(io.BytesIO(raw),allow_pickle=False) as z:
        blocks=int(z['done'])
        require(0 <= blocks <= count and str(z['contract']) == expect and
                all(z[k].shape==shape and np.isfinite(z[k]).all() for k,shape in shapes.items()),
                'Stored source does not belong to this midpoint '+tag)
        out=dict(blocks=blocks, total=count, remaining_blocks=count-blocks, contract=expect,
                 sha256=digest(raw), raw_array_sha256={k:array_digest(z[k]) for k in shapes},
                 cumulative_energy_Nmm=z['energy'].tolist(), cumulative_virtual_work=z['work'].tolist(),
                 exterior_location_rows=z['peaks'].tolist())
    evidence[name]=dict(bytes=len(raw),sha256=digest(raw))
    return out


def read_case(archive, plan, request):
    names=set(archive.namelist())
    evidence={}
    result=dict(archive=plan['archive_id'], archive_sha256=plan['archive_sha256'],
                producer_run=plan['run_id'], producer_job=plan['original_job_id'],
                stop=None, equator=None, cursor_by_source={}, accepted_correction=None,
                stored_response=None, members=evidence)
    def read(name):
        return document(archive,name,evidence)
    for name in ('incomplete.json','failure.json'):
        if name in names:
            result.setdefault('original_stopping_records',{})[name]=read(name)
    if 'physical_equator_rows_at_material_midpoints.json' in names:
        eq=read('physical_equator_rows_at_material_midpoints.json')
        require(eq['physical_shape']==[2,3009] and eq['source_native_arrays_count']==53 and
                eq['registered_seed_angles']==list(range(0,181,5)) and eq['geometric_row_gate']==1.e-8,
                'Changed physical equator readback')
        result['equator']=eq
    if 'identity.json' not in names:
        result['stop']='No emitted midpoint identity in this archive'
        return result
    identity=read('identity.json')
    rules=identity['source_rules']
    require(identity['old_x_sha256']==plan['old_x_sha256'] and
            identity['measured_x_sha256']==plan['joint_x_sha256'] and
            identity['original_C_mm']==plan['target_C_mm'] and [r['order'] for r in rules]==[3,5] and
            len(identity['new_material_angles_deg'])==36,'Different original coefficient field or rule')
    contract=signature([plan['source_plan'][1],plan['source_frame_contract'],plan['source_point_contract'],
                        plan['joint_x_sha256'],plan['original_embedded_2985_x_sha256'],
                        request['midpoint_members'],rules])
    require(contract==identity['contract'],'Different original midpoint contract')
    result.update(contract=contract,measured_x=plan['joint_x_sha256'])
    for rule in rules:
        tag='G'+str(rule['order'])
        name='sources/'+tag+'_increment.npz'
        if name in names:
            result['cursor_by_source'][tag]=source_cursor(archive,name,rule,contract,plan,evidence)
    for name, key in [('measured_exterior_peak_locations.json','measured_peaks'),
                      ('starting_midpoint_source_projection.json','initial_projection')]:
        if name in names:
            value=read(name)
            require(value['contract']==contract,'Different measured source document '+name)
            for tag, details in value.get('source',value.get('actual_source',{})).items():
                item=result['cursor_by_source'][tag]
                require(details['sha256']==item['sha256'] and details['blocks']==item['blocks']==item['total'],
                        'Incomplete or unrelated integrated field '+tag)
            result[key]=value
    if 'correction/progress.json' in names:
        rec=read('correction/progress.json')
        require(rec['contract']==contract and rec['source'] in ('G3','G5'),'Wrong accepted iterate source')
        field=rec['field']
        name=field['member']
        require(name=='correction/'+field['x_sha256']+'.npz','Changed accepted field label')
        raw=archive.read(name)
        require(digest(raw)==field['sha256'],'Changed accepted field file')
        with np.load(io.BytesIO(raw),allow_pickle=False) as z:
            require(str(z['contract'])==contract and int(z['iteration'])==field['iteration'] and
                    z['x'].shape==z['g'].shape==(3045,) and array_digest(z['x'])==field['x_sha256'] and
                    array_digest(z['g'])==field['g_sha256'] and np.isfinite(z['energy_N_mm']) and
                    np.isfinite(z['x']).all() and np.isfinite(z['g']).all(),'Invalid original accepted iterate')
            result['accepted_correction']=dict(source=rec['source'],field=field,energy_N_mm=float(z['energy_N_mm']),
                    steps=len(rec['history']),last_steps=rec['history'][-3:],reported_stop=rec.get('stop'))
        evidence[name]=dict(bytes=len(raw),sha256=digest(raw))
    name='H060_half0_material_midpoint_responses.json'
    if name in names:
        value=read(name)
        require(value['contract']==contract and value['degree']==0 and value['h_mm']==.6 and
                value['physical_coefficients']==3045 and value['target_C_mm']==plan['target_C_mm'],
                'Different stored response')
        expected = all(s['qualified'] for s in value['measured_sources'].values())
        require(set(value['measured_sources'])=={'G3','G5'} and
                value['source_stationarity_on_resolved_section'] is expected and
                value['full_3037_source_stationarity'] is (expected if value['measured_fixed_directions']==3037 else None),
                'Different reported operator dimension')
        result['stored_response']=value
    return result


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--plan',type=Path,required=True)
    ap.add_argument('--plan-sha',required=True)
    ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args()
    p=json.loads(original(BASE/a.plan,a.plan_sha))
    for name,sha in p['source_programs'].items():
        original(BASE/name,sha)
    request=json.loads(original(BASE/p['source_plan'][0],p['source_plan'][1]))
    job=json.loads(original(BASE/p['source_job'][0],p['source_job'][1]))
    require(p['source_plan'][1] in job['args'] and job['name'] in p['archive_name'] and
            request['fixed_amplitude_mm']==p['target_C_mm'] and request['phase_degree']==0 and
            request['h_mm']==.6 and request['joint_result']==p['source_point'] and
            request['joint_reference']==p['source_reference'],'Changed registered calculation')
    a.out.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory() as temp:
        path=Path(temp)/'original.zip'
        archive_download(p,path)
        with ZipFile(path) as archive:
            result=read_case(archive,p,request)
    (a.out/'actual_H060_half0_saved_material_sources_and_stop.json').write_text(
        json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf8')


if __name__=='__main__':
    main()
