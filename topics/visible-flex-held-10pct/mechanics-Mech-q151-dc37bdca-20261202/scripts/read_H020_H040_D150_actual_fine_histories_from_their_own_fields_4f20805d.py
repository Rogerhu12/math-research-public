"""Read the three own-geometry fine phase paths and their source-signed material fields."""
import argparse
import hashlib
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import traceback

import numpy as np
import read_H010_H080_actual_fine_free_phase_prefixes_4f20805d as reader

source, require = reader.source, reader.require


def bind(fn, before, after, **names):
    text=inspect.getsource(fn)
    require(text.count(before)==1,'Different original phase-history reader interface')
    scope=dict(fn.__globals__,**names)
    exec(compile(text.replace(before,after),reader.__file__+'::own_size','exec'),scope)
    return scope[fn.__name__]


def parameters(case):
    def read(spec):
        return json.loads(reader.pinned(spec[0],case['source_commit'],spec[1]))
    plan,job=read(case['request']),read(case['job'])
    reader.pinned(case['execution'][0],case['source_commit'],case['execution'][1])
    coarse=read(plan['coarse_physical'])
    inventory=read(plan['own_inventory'])
    references=read(plan['own_reference_inventory'])
    require(job['script']==Path(case['execution'][0]).name and case['request'][1] in job['args'] and
            case['archive_name'].endswith('-'+job['name']) and plan['size']==coarse['size']==inventory['size']==case['size'] and
            plan['h_mm']==coarse['h_mm']==inventory['h_mm']==case['h_mm'] and
            plan.get('scale',1.)==coarse.get('scale',1.)==case['scale'] and
            plan['phase_step_degrees']==2.5 and plan['scheduled_controls']==145 and
            plan['acceptance']['own_true_fine_parent_per_control'] and
            plan['acceptance']['original_stationarity_and_two_source_gates_unchanged'] and
            coarse['degrees']==reader.schedule(5.) and inventory['accepted_rows']==73 and
            inventory['cycle_complete'] and inventory['fields_with_two_gradients']==72 and
            inventory['producer']['archive_sha256']==plan['original_archive_sha256'] and
            inventory['local_originals']['physical']['sha256']==plan['coarse_physical'][1] and
            inventory['local_originals']['execution']['sha256']==plan['coarse_execution'][1],
            'Different fine execution, coarse source or model dimensions')
    cap=case['coarse_csv']
    require((inventory['source_csv']['bytes'],inventory['source_csv']['sha256'])==(cap['bytes'],cap['sha256']),
            'Different coarse comparison table')
    coarse_rows=reader.table(reader.pinned(cap['path'],cap['ref'],cap['sha256'],cap['bytes']))
    reader.check_rows(coarse_rows,reader.schedule(5.),36)
    require(len(references)==inventory['reference_document_count']==4,'Different coarse natural references')
    return plan,coarse,inventory,coarse_rows,references


def read_case(a,case,root):
    plan,physical,inv,coarse,refs=parameters(case)
    archive=root/'fine-fields.zip'
    source.archive.archive_download(case,archive)
    work=root/'original_tables'
    work.mkdir()
    out=a.out/case['label']
    out.mkdir(parents=True,exist_ok=True)
    accept=bind(reader.accepted,"(i,degree,p['h_mm'],3009,'H150',1.)","(i,degree,p['h_mm'],3009,p['size'],p['scale'])")
    inspect_own=bind(reader.inspect,"material['size']=='H150' and material['scale']==1.",
                     "material['size']==p['size'] and material['scale']==p['scale']",accepted=accept)
    with ZipFile(archive) as z:
        result=inspect_own(z,work,case,plan,physical,inv['producer'],coarse)
        result.update(body=case['label'],size=case['size'],scale=case['scale'],
                      coarse_inventory=plan['own_inventory'],own_reference_inventory=plan['own_reference_inventory'])
        if 'cache_driver.json' in z.namelist():
            driver=json.loads(z.read('cache_driver.json'))
            require(driver['own_coarse_inventory']==plan['own_inventory'] and
                    driver['own_reference_inventory']==plan['own_reference_inventory'],
                    'The fine worker used different original fields or natural coordinates')
        if case['size']=='D150' and 'source.json' in z.namelist():
            material=json.loads(z.read('source.json'))
            geo=material['D150_homothety']
            require(material['own_D150_natural_A_ancestry'] and 'D150_native/reference_cache/native_preconditioner/reference.json' in refs and
                    source.stored(z,geo['document'],geo['sha256'])[0],
                    'Different measured D150 geometry or native material reference')
            result.update(homothety=geo,D150_phase_coordinate_map=material['D150_phase_coordinate_map'])
    archive.unlink()
    result['historical_reference_headers']={n:v['sha256'] for n,v in refs.items()}
    dataset=work/'original_phase_history.csv'
    if dataset.exists():
        rows=reader.table(dataset.read_bytes())
        require(len(rows)==result['accepted_points'] and abs(float(rows[0]['C_mm'])-float(coarse[0]['C_mm']))<=1.e-9,
                'Different material equator or number of measured fine fields')
        (out/dataset.name).write_bytes(dataset.read_bytes())
    tables={}
    records={}
    for path in sorted(work.glob('*.csv')):
        raw=path.read_bytes()
        records[path.name]=dict(bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
        if path!=dataset:
            tables[path.name]=np.frombuffer(raw,dtype=np.uint8)
    if tables:
        np.savez_compressed(out/'original_field_and_comparison_tables.npz',**tables)
    result['tables']=records
    source.archive.save(out/'actual_fine_history.json',result)
    return dict(status=result['status'],accepted_points=result['accepted_points'],complete=result['cycle_complete'],
                actual_terminal=result['actual_terminal'],next_control=result['next_control'] and result['next_control']['index'],
                source_sha256=hashlib.sha256((out/'actual_fine_history.json').read_bytes()).hexdigest())


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--plan',type=Path,required=True)
    ap.add_argument('--plan-sha',required=True)
    ap.add_argument('--grid-dir',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args()
    p=json.loads(source.archive.original(a.plan,a.plan_sha))
    require(hashlib.sha256(Path(reader.__file__).read_bytes()).hexdigest()==p['previous_reader'][1] and
            [c['label'] for c in p['cases']]==['H020','H040','D150'],'Different three measured fine histories')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    results={}
    for case in p['cases']:
        try:
            with TemporaryDirectory(dir=a.grid_dir) as folder:
                results[case['label']]=read_case(a,case,Path(folder))
        except Exception as exc:
            results[case['label']]=dict(error=type(exc).__name__,reason=str(exc),trace=traceback.format_exc()[-2800:])
        source.archive.save(a.out/'actual_three_fine_histories.json',results)
    if any('error' in row for row in results.values()):
        raise RuntimeError('See the recorded original-history readback')


if __name__=='__main__':
    main()
