"""Read the measured 30-degree response and the source progress on each original 0.6-mm control."""
import argparse
import ast
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import read_H060_first_full_fixed_curve_source_stop_and_actual_arrays_4f20805d as prior

source,require=prior.source,prior.source.require


def document(spec):
    return json.loads(source.original(source.BASE/spec[0],spec[1]))


def original_summaries(spec):
    body=source.original(source.BASE/spec[0],spec[1]).decode()
    tree=ast.parse(body)
    wanted={'small_result','measured_intervals'}
    functions=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in wanted]
    require(len(functions)==2 and {f.name for f in functions}==wanted,'Different original summary functions')
    scope={}
    exec(compile(ast.Module(body=functions,type_ignores=[]),spec[0],'exec'),scope)
    return scope['small_result'],scope['measured_intervals']


def read_field(z, i, row, proof, identity, received, small):
    path=f'fields/i{i:02d}/result.json'
    raw=z.read(path)
    require(row['document']==path and sha256(raw).hexdigest()==row['sha256'],
            'Different original measured point document')
    d=json.loads(raw)
    x=d['field']['x_sha256']
    inputs=identity['inputs']
    original=inputs['original_fields'][str(i)]
    expected=sha256(json.dumps(dict(space=identity['contract'],original=original[0],degree=30,
                                    target=d['controls']['target_mm']),sort_keys=True).encode()).hexdigest()
    require(d['degree']==d['controls']['degree']==30 and d['contract']==expected and
            d['parent']['sha256']==original[1] and proof['field_records'][path]['measured']['field']==d['field'] and
            row==dict(**small(d),document=path,sha256=sha256(raw).hexdigest()) and
            d['source_stationarity_pass']==all(v['all_three_stationarity_pass'] for v in d['source'].values()),
            'Different field, material parent or measured response')
    evidence={}
    for tag,n in (('G3',328),('G5',556)):
        readings=d['source'][tag]
        r=readings['archive']
        require(r['field_sha256']==x,'Different force field')
        if r.get('inherited_original_field'):
            old=received[tag]['field_records'][str(i)]
            require(received[tag]['completed_blocks']==n and old['field_sha256']==original[0] and
                    r['work_parent_contract']==identity['contract'] and x==d['initial_field_sha256'] and d['same_original_x'] and
                    r['joined_gradient_sha256']==old['joined_gradient_sha256'] and r['old_gradient_sha256']==old['old_gradient_sha256'] and
                    r['canonical_gradient_sha256']==old['canonical_gradient_at_original_field_sha256'],
                    'Different inherited Cartesian force at the actual coefficient field')
            archive=dict(embedded_force=received[tag]['source_npz_sha256'],source_contract=received[tag]['contract'])
        else:
            b=z.read(r['file'])
            require(sha256(b).hexdigest()==r['sha256'] and r['blocks']==n,'Different corrected source arrays')
            with np.load(BytesIO(b),allow_pickle=False) as f:
                require(str(f['signature'])==r['source_sha256'] and int(f['done'])==n and f['gradient'].shape==(3009,) and
                        sha256(np.ascontiguousarray(f['gradient']).tobytes()).hexdigest()==r['joined_gradient_sha256'] and
                        sha256(np.ascontiguousarray(f['canonical']).tobytes()).hexdigest()==r['canonical_gradient_sha256'],
                        'Different corrected full Cartesian or canonical first variation')
            archive=dict(member=r['file'],sha256=r['sha256'],source_contract=r['source_sha256'])
        evidence[tag]=dict(source=archive,blocks=n,joined_gradient=r['joined_gradient_sha256'],
                           constrained_gradient_inf=readings['projected_inf'],retained_inf=readings['legacy_L2_retained_projected_inf'],
                           canonical_inf=readings['canonical_fixed_projected_inf'],
                           stationary=readings['all_three_stationarity_pass'])
    return dict(i=i,contract=d['contract'],field=d['field'],parent=d['parent'],degree=30,controls=d['controls'],
                source=evidence,material=d['old_to_new_at_G5'],quadrature=d['source_rules_observables'],
                original_source_sha256=row['sha256'],reported=row)


def run(a,p):
    reg=document(p['producer_request'])
    plan=document(reg['physical_plan'])
    job=document(p['producer_job'])
    source.original(source.BASE/p['producer_entry'][0],p['producer_entry'][1])
    require(job['script']==Path(p['producer_entry'][0]).name and job['name']==p['archive']['case'] and
            p['producer_request'][1] in job['args'] and plan['degree']==30 and plan['h_mm']==.6 and
            len(set(plan['priority']))==23 and 12 not in plan['priority'] and 24 not in plan['priority'],
            'Different original 25-control calculation')
    small,intervals=original_summaries(p['original_solver'])
    require(sha256(Path(prior.__file__).read_bytes()).hexdigest()==p['archive_reader'][1],
            'Different original archive member checker')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        path=Path(folder)/'original_fields.zip'
        source.archive_download(p['archive'],path)
        with ZipFile(path) as z:
            proof=prior.collect(z,dict(archive=p['archive'],physical_plan=p['producer_request']),plan)
            result=dict(archive=p['archive'],material_h_mm=.6,angle_deg=30,physical_coordinates=3009,
                        fixed_C_S_directions=3001,original_stop=proof['original_stop'],field_records=proof['field_records'],
                        completed_setup=proof['completed_setup'],shared_source_shapes={},point_receipts={},pending=list(plan['priority']))
            for name,value in proof['source_cursors'].items():
                if name.endswith('.npz') or name.endswith('_cursor.json'):
                    result['shared_source_shapes'][name]=value
            summary='H060_30_full_fixed_curve_adjacent_material.json'
            if summary in z.namelist():
                original=json.loads(z.read(summary))
                identity=json.loads(z.read('curve_identity.json'))
                require(original['contract']==identity['contract'] and original['new_controls']==sorted(plan['priority']) and
                        original['existing_joint_midpoint']['i']==12 and original['original_zero']['i']==24,
                        'Different original joined material curve')
                received={}
                for tag,n in (('G3',328),('G5',556)):
                    name=f'embedded_sources/{tag}_received.json'
                    if name in proof['source_cursors']:
                        received[tag]=proof['source_cursors'][name]['record']
                        require(received[tag]['source_npz_sha256']==proof['source_cursors'][f'embedded_sources/{tag}.npz']['sha256'] and
                                received[tag]['completed_blocks']==n and len(received[tag]['field_records'])==23,
                                'Different original 23-field source accumulator')
                out=a.out/'measured_controls'
                out.mkdir(exist_ok=True)
                for key,row in original['results'].items():
                    i=int(key)
                    require(i in plan['priority'],'Unregistered numerical control')
                    payload=read_field(z,i,row,proof,identity,received,small)
                    path=out/(f'i{i:02d}.json')
                    source.save(path,payload)
                    result['point_receipts'][key]=dict(member=path.relative_to(a.out).as_posix(),
                          bytes=path.stat().st_size,sha256=sha256(path.read_bytes()).hexdigest(),
                          stationary=row['stationary'],field=row['x'],quadrature_passed=len(row['quadrature']['passing']),
                          material_passed=len(row['material']['passing']))
                pending=[i for i in plan['priority'] if str(i) not in original['results'] or not original['results'][str(i)]['stationary']]
                require(original['pending']==pending,'Different unfinished material points')
                result.update(contract=identity['contract'],summary_sha256=sha256(z.read(summary)).hexdigest(),pending=pending,
                              existing_midpoint=original['existing_joint_midpoint'],existing_zero=original['original_zero'],
                              accepted_adjacent_intervals=original.get('stationary_positive_adjacent_samples',[]),
                              corrected_continuation_established=original['corrected_path_continuation_between_distinct_C_established'])
                if result['accepted_adjacent_intervals']:
                    require(result['accepted_adjacent_intervals']==intervals(original,original['existing_joint_midpoint']['row']),
                            'Different accepted signed increments')
            source.save(a.out/'actual_H060_fixed30_joined_material_points_and_cursors.json',result)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    run(a,document([a.registration,a.sha256]))
