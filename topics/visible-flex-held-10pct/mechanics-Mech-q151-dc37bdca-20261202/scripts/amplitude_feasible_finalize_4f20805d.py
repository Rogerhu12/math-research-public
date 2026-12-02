"""Finalize the already integrated F90 path from a signed, complete pair of spatial levels."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

import numpy as np

from amplitude_feasible_path_4f20805d import PATH_SHA,PARENT,verdict
from amplitude_grid_correct_4f20805d import save,sha


BASE=Path(__file__).resolve().parents[1]
PRODUCER='amplitude_feasible_path_4f20805d.py'
PHASE_SHA='12a629540698aae0c058220f24a614842cf926a8f05fb21e01b12b3be7e00071'


def original_document(a,record,tmp):
    name='feasible_path.json'
    if name not in record['outputs'] or record['outputs'][name]['sha256']!=a.document_sha256:
        raise ValueError('Official receipt does not sign the requested partial result')
    source=a.document or a.receipt.parent/'output'/name
    if source.is_file():
        data=source.read_bytes()
    else:
        if a.artifact_id is None or a.archive_sha256 is None:
            raise ValueError('The partial document needs its original artifact ID and archive digest')
        archive=a.archive or tmp/(str(a.artifact_id)+'.zip')
        if not archive.is_file():
            fetch=a.base.parent/'scripts/resume_a1252693/recover_artifacts.py'
            subprocess.run([sys.executable,str(fetch),'--out',str(archive.parent),str(a.artifact_id)],check=True)
        if sha(archive)!=a.archive_sha256:
            raise ValueError('The original result archive differs')
        with zipfile.ZipFile(archive) as z:
            if z.namelist().count(name)!=1:
                raise ValueError('The archive must have one original partial document')
            data=z.read(name)
    signed=record['outputs'][name]
    if len(data)!=signed['bytes'] or hashlib.sha256(data).hexdigest()!=a.document_sha256:
        raise ValueError('Original partial document differs')
    return json.loads(data)


def check_levels(data,official):
    if data.get('schema')!='q151-H060-F90-feasible-path-4f20805d-v1' or data.get('complete') is not False:
        raise ValueError('Expected a saved, unfinalized F90 calculation')
    src=data['source']
    impl=src['reader_provenance']
    if (src['source_revision']!=PARENT or src['source_document_sha256']!=PATH_SHA or src['reference_sha256']!=PHASE_SHA
        or impl['source_revision']!=official['source_sha'] or str(impl['run_id'])!=str(official['run_id'])
        or impl['script_sha256'][PRODUCER]!=official['script_sha256']):
        raise ValueError('The parent states or original integration implementation differ')
    if [s['index'] for s in src['states']]!=list(range(25)) or len(data['levels'])!=2:
        raise ValueError('Both finished levels and the complete signed F90 ray are required')
    if 'manufactured_checks' not in data:
        raise ValueError('Original manufactured derivative check record missing')
    args=official['job']['args']
    raw=args[args.index('--levels')+1] if '--levels' in args else '48,128,0;96,256,0'
    expected=[list(map(int,entry.split(','))) for entry in raw.split(';')]
    n=int(args[args.index('--t-intervals')+1]) if '--t-intervals' in args else 16
    files=set()
    for level,mesh in zip(data['levels'],expected,strict=True):
        if level['grid']!=mesh or level['column_order']!=['membrane_J','bending_J','d_membrane_dt_J','d_bending_dt_J']:
            raise ValueError('Integrated chart grid or differentiated quantities differ')
        samples=np.asarray(level['segment_samples'],dtype=float)
        if (samples.shape!=(25,n+1,4) or not np.isfinite(samples).all() or
            not np.array_equal(np.asarray(level['t']),np.linspace(0,1,n+1)) or
            [t['subdivisions'] for t in level['temporal']]!=[n//2,n] or
            len(level['absolute_d2E_dt2_bound_J'])!=25 or min(level['min_area_ratio_per_segment'])<=0):
            raise ValueError('Incomplete saved segment or time integration')
        for item in level['area_min_squared_npz']:
            name=item['path']
            if name in files or official['outputs'].get(name,{}).get('sha256')!=item['sha256']:
                raise ValueError('Stored per-node area-array metadata differs: '+name)
            files.add(name)
    if not files:
        raise ValueError('No original material-node area records')
    return len(files)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=BASE)
    p.add_argument('--run',required=True,type=int)
    p.add_argument('--case',default='read-F90-feasible-H060-K17')
    p.add_argument('--attempt',type=int,default=1)
    p.add_argument('--receipt-sha256',required=True)
    p.add_argument('--document-sha256',required=True)
    p.add_argument('--receipt',type=Path)
    p.add_argument('--document',type=Path)
    p.add_argument('--artifact-id',type=int)
    p.add_argument('--archive-sha256')
    p.add_argument('--archive',type=Path)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    if a.receipt is None:
        a.receipt=a.base/'results/runs'/str(a.run)/f'extension-{a.attempt}-{a.case}'/'run.json'
    if sha(a.receipt)!=a.receipt_sha256:
        raise ValueError('Original integration receipt digest differs')
    record=json.loads(a.receipt.read_bytes())
    if (str(record['run_id']),record['case'],int(record['attempt']),record['job']['script'])!=(
            str(a.run),a.case,a.attempt,PRODUCER):
        raise ValueError('Invalid original numerical run, attempt, case or script')
    if a.out.name=='feasible_path.json' or (a.document and a.out.resolve()==a.document.resolve()):
        raise ValueError('Write a separate finalization receipt')
    with tempfile.TemporaryDirectory(prefix='q151-feasible-finalize-') as tmp:
        data=original_document(a,record,Path(tmp))
    count=check_levels(data,record)
    result=dict(schema='q151-F90-signed-readonly-finalization-4f20805d-v1',original_run=a.run,original_case=a.case,
                original_attempt=a.attempt,original_solver_step=record['solver_step'],original_source_revision=record['source_sha'],
                original_integrator_sha256=record['script_sha256'],original_run_receipt_sha256=a.receipt_sha256,
                original_document_sha256=a.document_sha256,original_immutable_path_source_sha256=PATH_SHA,
                reference_sha256=PHASE_SHA,original_grids=[v['grid'] for v in data['levels']],
                verified_original_array_metadata=count,finalizer_sha256=sha(Path(__file__)),
                corrected_verdict_source_sha256=sha(Path(__file__).with_name(PRODUCER)),
                comparison=verdict(data['levels'],data['source']['source_F90_total_J']),
                new_spatial_integrations=0,new_time_integrations=0,new_equilibrium_solves=0,complete=True)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    save(a.out,result)


if __name__=='__main__':
    main()
