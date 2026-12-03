"""Advance the exact production solver from a verified monotone append to its original state bank."""
import argparse
import hashlib
from importlib.metadata import version
import json
import os
from pathlib import Path
import resource
import shutil
import subprocess
import sys
import tempfile
import time

import numpy as np
from amplitude_fold_resume_4f20805d import original_source, solver_args, SCRIPTS, INPUTS, REV, RUN, file_sha, recover


def run(a):
    out=a.out.resolve()
    proof=json.loads((out/'fold_restore.json').read_bytes())
    if file_sha(a.delta)!=a.delta_sha256:
        raise ValueError('Changed local delta')
    delta=json.loads(a.delta.read_bytes())
    if (proof['source_solver_revision']!=REV or proof['source_run']!=RUN or
        delta['restore_receipt_sha256']!=file_sha(out/'fold_restore.json') or
        delta['source_resources_sha256']!=file_sha(out/'local_resources.json') or
        delta['source_invocation_sha256']!=file_sha(out/'local_invocation.json') or
        delta['source_log_sha256']!=file_sha(out/'local_solver.log') or (out/'fold.json').exists()):
        raise ValueError('Incomplete or changed prior attempt identity')
    receipt_path=a.base/'results/runs'/RUN/('extension-1-'+proof['original_case'])/'run.json'
    receipt=json.loads(receipt_path.read_bytes())
    if file_sha(receipt_path)!=proof['source_receipt_sha256'] or proof['source_job']!=receipt['job']:
        raise ValueError('Changed original Actions receipt')
    a.archive_sha256=proof['source_archive_sha256']
    signature=proof['cache_directory_signature']
    prior=recover(a,signature,receipt,out)
    inherited=prior['verified_sections']
    if inherited!=delta['original_unchanged'] or inherited!=proof['verified_sections']:
        raise ValueError('Original bank changed')
    saved={str(p.relative_to(out)):p for p in (out/'states'/signature).glob('*.npz')}
    additional=set(saved)-set(receipt['outputs'])
    if additional!=set(delta['signed_local_delta']):
        raise ValueError('The recorded local append is incomplete')
    order=set()
    for member in additional:
        info=delta['signed_local_delta'][member]
        path=saved[member]
        if file_sha(path)!=info['npz_sha256']:
            raise ValueError(member)
        with np.load(path,allow_pickle=False) as z:
            hashes={k+'.npy':hashlib.sha256(z[k].tobytes()).hexdigest() for k in z.files}
            if (hashes!=info['raw_npy_payload_sha256'] or int(z['order'])!=info['order'] or
                json.loads(str(z['key']))!=info['key'] or not np.isfinite(z['x']).all()):
                raise ValueError(member)
            order.add(info['order'])
    total=len(saved)
    if total!=delta['local_total'] or order!=set(range(inherited+1,total+1)):
        raise ValueError('The appended serial history is incomplete')
    with tempfile.TemporaryDirectory(prefix='q151-original-K25-locally-appended-') as td, original_source(a.base,Path(td)) as pinned:
        req=pinned/'parameters/extension_jobs_4f20805d.json'
        job,=[v for v in json.loads(req.read_bytes())['jobs'] if v['name']==proof['original_case']]
        code={k:file_sha(pinned/'scripts'/k) for k in SCRIPTS}
        fields={k:file_sha(a.cache/k) for k in INPUTS}
        settings=solver_args(job['args'])
        identity=hashlib.sha256(json.dumps([settings,code,fields],sort_keys=True).encode()).hexdigest()[:20]
        if (identity!=signature or code!=proof['script_sha256'] or fields!=proof['source_inputs'] or
            job!=proof['source_job'] or file_sha(req)!=receipt['request_sha256'] or
            any(version(k)!=v for k,v in proof['numerical_environment'].items())):
            raise ValueError('Original arguments, code, inputs or packages differ')
        args=job['args']
        for key,value in {'{cache}':a.cache.resolve(),'{grid}':a.grid_dir.resolve(),'{out}':out}.items():
            args=[v.replace(key,str(value)) for v in args]
        for file in ('local_resources.json','local_invocation.json','local_solver.log'):
            shutil.copyfile(out/file,out/('attempt1_'+file))
        inv=dict(source=REV,original_grid=list(map(int,settings['grid'].split(','))),restore_adapter='54a317d9cef2bc794f034d27827a7c08e881df85',
                 local_delta_sha256=a.delta_sha256,verified_original=inherited,verified_local=total-inherited,
                 expected_restored=total,cache_identity=signature,replayer_sha256=file_sha(Path(__file__)),
                 argv=[str(pinned/'scripts'/job['script']),*args],n_rank_threads=1)
        (out/'local_invocation.json').write_text(json.dumps(inv,indent=2)+'\n')
        start=time.monotonic()
        with (out/'local_solver.log').open('w') as f:
            proc=subprocess.run([sys.executable,'-u',str(pinned/'scripts'/job['script']),*args],cwd=pinned,stdout=f,stderr=subprocess.STDOUT)
        stats=dict(returncode=proc.returncode,elapsed_seconds=time.monotonic()-start,
                   peak_child_rss_kib=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
        (out/'local_resources.json').write_text(json.dumps(stats,indent=2)+'\n')
        if proc.returncode: raise RuntimeError(f'Original numerical subprocess exited {proc.returncode}')
        result=json.loads((out/'fold.json').read_bytes())
        if result['restored_sections']!=total:
            raise ValueError('Original solver did not acknowledge every retained section')
        print(json.dumps(stats),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('base','cache','grid-dir','out','delta','archive'):
        p.add_argument('--'+arg,type=Path,required=True)
    p.add_argument('--delta-sha256',required=True)
    run(p.parse_args())
