"""Read stored direction scalars from one signed completed reader archive."""
import argparse
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from io import BytesIO
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import numpy as np

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H040-return105-completed-total-scale-observation-v1'
DOWNLOAD=['scripts/receive_complete_JSON_outputs_of_registered_completed_jobs_4f20805d.py',
          '6d95206ab61bfdc66f497a287e39183982704b6636729c2dd8ba4485929ba8b4']
OUT='H040_return105_completed_total_direction_scale_observation.json'


def check(ok,message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def indexed(rows):
    check(type(rows) is list,'Missing actual record table')
    result={}
    for row in rows:
        i=row['i']
        check(type(i) is int and i not in result,'Duplicate actual direction')
        result[i]=row
    return result


def run(a):
    raw=a.plan.read_bytes()
    check(digest(raw)==a.plan_sha256,'Different observation request')
    p=json.loads(raw)
    check(p['schema']==SCHEMA and p['entry']==[str(HERE.relative_to(BASE)),digest(HERE.read_bytes())]
          and p['download']==DOWNLOAD and os.environ.get('CASE')==p['case'],
          'Different observer identity')
    source=p['archive'];execution=p['original_execution']
    check(all(source[k]==execution[k] for k in ('run_id','job_id','source_commit')) and
          source['archive_name']=='q151-extension-'+str(execution['run_id'])+'-'
          +str(execution['attempt'])+'-'+execution['case'] and p['indices']==list(range(43,51)),
          'Different source or indices')
    path=BASE/DOWNLOAD[0]
    check(digest(path.read_bytes())==DOWNLOAD[1],'Different signed download helper')
    spec=spec_from_file_location('_return105_completed_scalar_download',path)
    transport=module_from_spec(spec);spec.loader.exec_module(transport)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        archive=Path(folder)/'original.zip'
        actual_execution=transport.original_download(p,archive)
        data=archive.read_bytes()
        check(len(data)==source['archive_bytes'] and digest(data)==source['archive_sha256'],
              'Different original completed-reader ZIP')
        member=p['container']
        with ZipFile(BytesIO(data)) as z:
            check(z.namelist().count(member['member'])==1,'Missing/duplicate container')
            data=z.read(member['member'])
        check(len(data)==member['bytes'] and digest(data)==member['sha256'],
              'Different complete-evidence NPZ')
        with np.load(BytesIO(data),allow_pickle=False) as saved:
            payload=saved['document_utf8']
            check(payload.dtype==np.dtype('uint8') and payload.shape==(p['document']['bytes'],),
                  'Different UTF8 array')
            data=payload.tobytes()
        check(len(data)==p['document']['bytes'] and digest(data)==p['document']['sha256'],
              'Different original complete JSON')
        full=json.loads(data.decode('utf-8'))
    check(full['schema']==p['document_schema'] and full['entry']==p['original_reader']
          and full['request']==p['original_request'] and full['adapted_reader_returned'] is True
          and full['total_records_verified'] is True and full['error'] is None,
          'Incomplete/different record source')
    directions=indexed(full['total_direction_records'])
    models=indexed(full['total_model_checks'])
    trials=full['total_trial_records']
    check(type(trials) is list,'Missing actual trial table')
    rows=[]
    for i in p['indices']:
        d=directions.get(i);m=models.get(i)
        if d is None or m is None:
            rows.append(dict(i=i,present=False,direction_present=d is not None,model_present=m is not None))
            continue
        check(all(d[k]==m[k] for k in ('gamma','scale','curvature_Nmm')) and d['model']==m['model'],
              'Different recorded model')
        row=dict(i=i,present=True,
            **{k:d.get(k,m.get(k)) for k in
               ('gamma','scale','selected_norm','unscaled_norm','curvature_Nmm')},
            owner_radius=d['owner']['radius'],slope_Nmm=m['actual_slope_Nmm'],
            selected_pairs=m['selected_pairs'],trials=[])
        for t in trials:
            if t['i']!=i:
                continue
            q=t['model']
            row['trials'].append(dict(
                {k:t[k] for k in ('alpha','original_accepted','committed_in_history',
                                 'radius_before','radius_after','radius_reason')},
                rho=q['ratio'],**{k:q[k] for k in
                    ('actual_decrease_Nmm','predicted_decrease_Nmm','positive_finite_prediction')}))
        rows.append(row)
    result=dict(schema=SCHEMA,entry=p['entry'],
        request=[str(a.plan.resolve().relative_to(BASE)),a.plan_sha256],archive=source,
        original_execution=actual_execution,container=p['container'],document=p['document'],
        source_record_counts={k:len(full[k]) for k in
            ('total_direction_records','total_model_checks','total_trial_records')},
        directions=rows,missing_scalar_meaning='null: not stored; no norm inferred',
        rho_source='total_trial_records[].model.ratio',
        scalars_copied_without_recomputation=True,full_document_republished=False,
        original_reader_executions=0,new_integrations=0,new_equilibria=0)
    encoded=(json.dumps(result,separators=(',',':'),allow_nan=False)+'\n').encode('utf-8')
    check(len(encoded)<20000,'Large scalar observation')
    (a.out/OUT).write_bytes(encoded)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
