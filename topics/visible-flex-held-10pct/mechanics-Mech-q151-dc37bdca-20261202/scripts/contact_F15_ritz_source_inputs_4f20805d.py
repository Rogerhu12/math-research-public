"""Read the two signed G5x512 angular endpoints in their original K12 displacement chart."""
import hashlib
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE, check, digest, raw


def load_parents(plan_path, plan_sha, grid_dir):
    check(digest(plan_path)==plan_sha, 'Wrong angular-parent plan')
    plan=json.loads(plan_path.read_bytes())
    official=BASE/plan['receipt_path']
    check(digest(official)==plan['receipt_sha256'], 'The official angular receipt differs')
    run=json.loads(official.read_bytes())
    check(run['run_id']==str(plan['run']) and run['source_sha']==plan['source_sha']
          and run['case']==plan['case'] and run['solver_step']=='success'
          and run['job']['script']=='contact_F15_source_angular_recovery_4f20805d.py'
          and run['script_sha256']==plan['angular_wrapper_sha256'], 'Wrong angular source workflow')
    folder=grid_dir/'F15-signed-angular-parents'
    folder.mkdir(parents=True,exist_ok=True)
    archive=folder/(str(plan['artifact_id'])+'.zip')
    if not archive.is_file():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(folder),str(plan['artifact_id'])],check=True)
    check(archive.stat().st_size==plan['zip_bytes'] and digest(archive)==plan['zip_sha256'],
          'The angular ZIP size or SHA differs')
    states={}
    with ZipFile(archive) as zf:
        def member(name):
            b=zf.read(name)
            signed=run['outputs'][name]
            check(len(b)==signed['bytes'] and hashlib.sha256(b).hexdigest()==signed['sha256'],
                  'Angular member mismatch '+name)
            return b
        pair=json.loads(member('angular_pair_summary.json'))
        check(pair['plan_sha256']==plan['upstream_G5t256_plan_sha256']
              and pair['driver_sha256']==run['script_sha256']
              and pair['strict_physical_driver_sha256']==plan['angular_driver_sha256']
              and run['outputs']['angular_pair_summary.json']['sha256']==plan['pair_sha256'],
              'Unexpected recovered strict-pair provenance')
        for direction in ('increasing','decreasing'):
            signed=plan['parents'][direction]
            prefix=direction+'/'
            summary=json.loads(member(prefix+'summary.json'))
            detail=json.loads(member(prefix+'result.json'))
            status=pair['states'][direction]
            check(status['exit_code']==0 and status['stage']==summary['stage']==detail['stage']=='complete'
                  and status['summary_sha256']==run['outputs'][prefix+'summary.json']['sha256']==signed['summary_sha256']
                  and summary['detailed_result_sha256']==run['outputs'][prefix+'result.json']['sha256']
                  and detail['driver_sha256']==plan['angular_driver_sha256'], 'Different angular result')
            endpoint=summary['rules']['g5t512']
            path=prefix+endpoint['endpoint']
            result=detail['rules']['g5t512']
            check(signed['endpoint']==path and run['outputs'][path]['sha256']==signed['endpoint_sha256']
                  and endpoint['stationary_and_proper'] and endpoint['final']['projected_inf']<=2.e-5
                  and endpoint['final']['x_sha256']==signed['x_sha256'] and result['rule_endpoint_npz']==endpoint['endpoint'],
                  'Wrong physical G5x512 endpoint')
            with np.load(BytesIO(member(path)),allow_pickle=False) as data:
                hashes={k+'.npy':raw(data[k]) for k in data.files}
                check(hashes==run['outputs'][path]['npy_raw_payload_sha256'],'Angular NPZ array identity differs')
                x,d=data['x'].copy(),data['d'].copy()
                meta=json.loads(data['metadata'].item())
            check(meta['rule']=='g5t512' and meta['observed']==result['final']
                  and meta['x_sha256']==signed['x_sha256']==raw(x) and meta['d_sha256']==raw(d)
                  and x.shape==(627,) and d.shape==(2,) and np.all(d==0)
                  and meta['model_contract']==detail['model_contract'] and meta['origin']==detail['original']
                  and meta['origin']['direction']==direction and detail['actual_W_sha256']==detail['angular_parent']['W_raw_sha256'],
                  'Different original physical chart or controls')
            states[direction]=(x,d,meta,summary,detail)
    return plan,states
